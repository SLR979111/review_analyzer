"""Translate text from English to Chinese using deep-translator."""

from concurrent.futures import ThreadPoolExecutor, as_completed

from deep_translator import GoogleTranslator

# Singleton translator instance, lazily initialized.
_translator: GoogleTranslator | None = None

# In-memory translation cache: original text -> translated text
_cache: dict[str, str] = {}


def clear_cache() -> None:
    """Clear the translation cache (useful for testing)."""
    global _cache
    _cache = {}


def _get_translator() -> GoogleTranslator:
    global _translator
    if _translator is None:
        _translator = GoogleTranslator(source='en', target='zh-CN')
    return _translator


def translate(text: str, max_length: int = 4500) -> str:
    """Translate English text to Chinese.

    Returns translated text, or the original text on failure.
    Text longer than max_length is truncated for the API call.
    Results are cached in-memory.
    """
    if not text or not text.strip():
        return text

    # Check cache first
    if text in _cache:
        return _cache[text]

    try:
        # Trim to Google Translate's practical limit
        chunk = text[:max_length]
        result = _get_translator().translate(chunk)
        translated = result if result else text
        _cache[text] = translated
        return translated
    except Exception:
        return text


def translate_batch(
    texts: list[str],
    max_length: int = 4500,
    max_workers: int = 5,
    timeout: float = 30.0,
    on_progress=None,
) -> dict[str, str]:
    """Translate multiple texts concurrently.

    Returns a dict mapping each original text to its translation.
    Empty/whitespace-only texts are returned as-is.
    Cached texts skip the API call.
    Duplicate texts are translated only once.

    timeout: max seconds per individual translation (default 30s).
    on_progress: optional callback(completed: int, total: int) after each translation.
    KeyboardInterrupt cancels pending futures immediately.
    """
    if not texts:
        return {}

    results: dict[str, str] = {}
    to_translate: list[str] = []

    # Separate: empty / cached / needing translation
    for t in texts:
        if not t or not t.strip():
            results[t] = t
        elif t in _cache:
            results[t] = _cache[t]
        else:
            to_translate.append(t)

    if not to_translate:
        if on_progress:
            on_progress(len(texts), len(texts))
        return results

    # Deduplicate so identical texts are only translated once
    unique_texts = list(set(to_translate))
    total = len(unique_texts)

    def _do_translate(t: str) -> tuple[str, str]:
        return t, translate(t, max_length)

    completed = 0
    executor = ThreadPoolExecutor(max_workers=max_workers)
    try:
        futures = {executor.submit(_do_translate, t): t for t in unique_texts}
        for future in as_completed(futures):
            try:
                original, translated = future.result(timeout=timeout)
                results[original] = translated
            except TimeoutError:
                original = futures[future]
                results[original] = original
            except Exception:
                original = futures[future]
                results[original] = original

            completed += 1
            if on_progress:
                on_progress(completed, total)
    except KeyboardInterrupt:
        # Cancel pending futures without waiting for running ones
        executor.shutdown(wait=False, cancel_futures=True)
        raise
    finally:
        executor.shutdown(wait=False, cancel_futures=True)

    return results

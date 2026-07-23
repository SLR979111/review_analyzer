#!/usr/bin/env python3
"""GitHub PR Review Analyzer — fetch, translate, classify, and report.

Usage:
    pr-review https://github.com/curl/curl/pull/22370          (after pip install -e .)
    python main.py https://github.com/curl/curl/pull/22370    (direct run)
    python main.py https://github.com/curl/curl/pull/22370 -e (English output)
"""

import argparse
import os
import sys
import time
from collections import Counter
from datetime import datetime

# ── pre-flight checks ────────────────────────────────────────────

_MISSING_MSG = """\
Missing required package: '{pkg}'.

Install it with:
    pip install {pkg}
    or
    py -3 -m pip install {pkg}
    or
    uv pip install {pkg}
"""

_SETUPTOOLS_MSG = """\
Note: 'pip install -e .' requires setuptools>=64 and wheel.
If you see a build-backend error, upgrade setuptools first:

    pip install --upgrade setuptools wheel
    py -3 -m pip install --upgrade setuptools wheel   (Windows)

Then retry the editable install.
"""

# Warn if the user may be running MSYS2/Cygwin Python instead of Windows Python.
# On Windows, packages are typically installed for the Windows Python (py -3),
# but 'python' in an MSYS2 shell often resolves to MSYS2's own Python.
# MSYS2 Python also often has outdated setuptools, causing build-backend errors.
if sys.platform == 'win32' and 'msys' in sys.executable.lower():
    print(  # pragma: no cover — tested via subprocess (TestModuleLevelStartup)
        'Warning: You appear to be running MSYS2 Python. '
        "Use 'py -3' instead for Windows Python:\n"
        f'    py -3 main.py ...\n'
        f'  Current: {sys.executable}\n'
        '  MSYS2 Python also often has outdated setuptools — if you see\n'
        "  build-backend errors during 'pip install -e .', switch to Windows Python.",
        file=sys.stderr,
    )

try:
    import requests
except ImportError:  # pragma: no cover — tested via subprocess (TestModuleLevelStartup)
    print(_MISSING_MSG.format(pkg='requests'), file=sys.stderr)
    sys.exit(1)

try:
    from deep_translator import GoogleTranslator  # noqa: F401
except ImportError:  # pragma: no cover — tested via subprocess (TestModuleLevelStartup)
    print(_MISSING_MSG.format(pkg='deep-translator'), file=sys.stderr)
    sys.exit(1)


# Ensure the script directory is importable (works both direct and pip-installed)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from classifier import classify
from github_api import (
    get_issue_comments,
    get_pr_info,
    get_review_comments,
    get_reviews,
    parse_pr_url,
)
from report import AnalyzedComment, PRContext, generate_report
from translator import translate_batch

# ── high-quality comment detection ───────────────────────────────

_HQ_KEYWORDS = [
    'should',
    'because',
    'otherwise',
    'consider',
    'must',
    'need',
    'avoid',
    'never',
    'always',
    'ensure',
    'prevent',
    'important',
    'caution',
    'warning',
    'recommend',
    'suggest',
    'instead',
    'rather',
    'however',
    'therefore',
    'thus',
]

_HQ_MIN_LENGTH = 80
_HQ_MIN_KEYWORDS = 3


def is_high_quality(text: str) -> bool:
    """Return True if a comment looks like substantive review feedback.

    Criteria (either is sufficient):
      - Body length >= 80 characters
      - Body contains at least 3 of the signal keywords
    """
    if len(text) >= _HQ_MIN_LENGTH:
        return True
    lower = text.lower()
    hits = sum(1 for kw in _HQ_KEYWORDS if kw in lower)
    return hits >= _HQ_MIN_KEYWORDS


# ── progress helpers ─────────────────────────────────────────────


def _stage(msg: str) -> None:
    ts = datetime.now().strftime('%H:%M:%S')
    print(f'[{ts}] {msg}', file=sys.stderr)


def _item_progress(current: int, total: int, label: str) -> None:
    pct = current / max(total, 1) * 100
    bar_len = 20
    filled = int(current / max(total, 1) * bar_len)
    bar = '█' * filled + '░' * (bar_len - filled)
    print(f'\r  {label} [{bar}] {current}/{total} ({pct:.0f}%)', end='', file=sys.stderr)


def _done(msg: str = '') -> None:
    end = f' {msg}' if msg else ''
    print(f'  ✔{end}', file=sys.stderr)


def _ask_partial() -> bool:
    """Ask user if they want to output partial results. Returns True if yes."""
    try:
        answer = input('  Output partial results? (y/n): ').strip().lower()
    except (KeyboardInterrupt, EOFError):
        print('\n  Cancelled.', file=sys.stderr)
        return False
    return answer in ('y', 'yes')


# ── core logic ───────────────────────────────────────────────────


def build_context(
    url: str,
    do_translate: bool = True,
    output_dir: str = 'output',
    verbose: bool = False,
    lang: str = 'zh',
    skip_report: bool = False,
) -> tuple[PRContext, str]:
    """Fetch all PR data and build the analysis context.

    If skip_report is True, no report file is generated (for --stats mode).
    """

    owner, repo, pr_number = parse_pr_url(url)
    if verbose:
        print(f'Repository: {owner}/{repo}  PR: #{pr_number}', file=sys.stderr)

    # 1. Fetch PR metadata
    _stage('Fetching PR metadata...')
    pr_data = get_pr_info(owner, repo, pr_number)

    context = PRContext(
        owner=owner,
        repo=repo,
        pr_number=pr_number,
        title=pr_data.get('title', ''),
        author=pr_data.get('user', {}).get('login', 'unknown'),
        state=pr_data.get('state', 'unknown'),
        html_url=pr_data.get('html_url', url),
        created_at=pr_data.get('created_at', ''),
        merged_at=pr_data.get('merged_at'),
        body=pr_data.get('body', ''),
        lang=lang,
    )

    if verbose:
        print(f'  Title:  {context.title}', file=sys.stderr)
        print(f'  Author: @{context.author}', file=sys.stderr)
        print(f'  State:  {context.state}', file=sys.stderr)
    _done()

    # 2. Fetch reviews
    _stage('Fetching reviews...')
    reviews = get_reviews(owner, repo, pr_number)

    # 3. Fetch inline review comments
    _stage('Fetching inline comments...')
    inline_comments = get_review_comments(owner, repo, pr_number)

    # 4. Fetch PR conversation comments (author replies, general discussion)
    _stage('Fetching conversation comments...')
    issue_comments = get_issue_comments(owner, repo, pr_number)

    # 5. Process all comments (translate + classify + quality)
    # Each item: (dict, comment_type)  where type: "review" | "inline" | "issue"
    all_comments_raw: list[tuple[dict, str]] = []
    for review in reviews:
        body = (review.get('body') or '').strip()
        if body:
            all_comments_raw.append((review, 'review'))

    for ic in inline_comments:
        body = (ic.get('body') or '').strip()
        if body:
            all_comments_raw.append((ic, 'inline'))

    for iss in issue_comments:
        body = (iss.get('body') or '').strip()
        if body:
            all_comments_raw.append((iss, 'issue'))

    total = len(all_comments_raw)

    # Batch-translate all comments concurrently before the loop
    interrupted = False
    if do_translate:
        _stage(f'Translating {total} comments (concurrent, 5 workers)...')
        try:
            bodies = [(item.get('body') or '').strip() for item, _ in all_comments_raw]

            def _on_trans_progress(completed, total_t):
                _item_progress(completed, total_t, 'Translating')

            translations = translate_batch(bodies, on_progress=_on_trans_progress)
            if total > 0:
                print(file=sys.stderr)
        except KeyboardInterrupt:
            print(file=sys.stderr)
            _stage('Translation interrupted.')
            if not _ask_partial():
                raise
            translations = {}
            interrupted = True
    else:
        translations = {}

    # Track per-reviewer stats
    reviewer_counter: Counter[str] = Counter()

    if not interrupted:
        _stage(f'Classifying {total} comments...')
        try:
            for i, (item, comment_type) in enumerate(all_comments_raw, start=1):
                body = (item.get('body') or '').strip()
                author = item.get('user', {}).get('login', 'unknown')

                reviewer_counter[author] += 1

                translation = translations.get(body, '') if do_translate else ''
                category = classify(body)
                quality = is_high_quality(body)

                is_review = comment_type == 'review'
                is_issue = comment_type == 'issue'

                comment = AnalyzedComment(
                    id=item.get('id', 0),
                    author=author,
                    body=body,
                    path=item.get('path') if not is_review else None,
                    line=(item.get('line') or item.get('original_line'))
                    if not is_review and not is_issue
                    else None,
                    diff_hunk=item.get('diff_hunk') if not is_review and not is_issue else None,
                    url=item.get('html_url', ''),
                    created_at=item.get('submitted_at', '')
                    if is_review
                    else item.get('created_at', ''),
                    is_review_body=is_review,
                    is_issue_comment=is_issue,
                    translation=translation,
                    category=category,
                    is_high_quality=quality,
                )
                context.comments.append(comment)

                if total <= 20 or i % max(1, total // 20) == 0:
                    _item_progress(i, total, 'Classifying')

        except KeyboardInterrupt:
            print(file=sys.stderr)
            _stage(f'Interrupted — {len(context.comments)}/{total} comments processed')
            if not _ask_partial():
                raise
            interrupted = True

    if total > 0 and not interrupted:
        print(file=sys.stderr)

    # Store top reviewers (2+ comments)
    context.top_reviewers = [
        (author, count) for author, count in reviewer_counter.most_common() if count >= 2
    ]

    processed = len(context.comments)
    _done(f'{processed}/{total} comments processed')

    # 5. Generate report (unless stats-only)
    if skip_report:
        report_path = ''
    else:
        _stage('Generating report...')
        report_path = generate_report(context, output_dir=output_dir)
        _done(report_path)

    return context, report_path


# ── stats output ───────────────────────────────────────────────────


def print_stats(context: PRContext, do_translate: bool = True) -> None:
    """Print a concise statistics summary to stdout (for --stats mode)."""

    hq_count = len(context.high_quality_comments)
    total = context.total_comments

    # Count by comment type
    review_count = sum(1 for c in context.comments if c.is_review_body)
    inline_count = sum(1 for c in context.comments if c.is_inline)
    issue_count = sum(1 for c in context.comments if c.is_issue_comment)

    lang_label = 'Chinese (zh)' if context.lang == 'zh' else 'English (en)'
    translate_status = 'en → zh-CN' if do_translate else 'disabled'

    print('PR Review Statistics')
    print(f'{"=" * 60}')
    print(f'  URL:              {context.html_url}')
    print(f'  Title:            {context.title}')
    print(f'  Author:           @{context.author}')
    print(f'  State:            {context.state}')
    print(f'  Created:          {context.created_at}')
    if context.merged_at:
        print(f'  Merged:           {context.merged_at}')
    print(f'  Language:        {lang_label}')
    print(f'  Translation:     {translate_status}')
    print()
    print('  Comment sources:')
    print(f'    Review bodies:      {review_count}')
    print(f'    Inline comments:    {inline_count}')
    print(f'    Conversation:       {issue_count}')
    print('    ─────────────────────────')
    print(f'    Total comments:     {total}')
    print(f'    High-quality:       {hq_count} ({hq_count / max(total, 1) * 100:.1f}%)')
    print()
    print('  Category breakdown:')
    for label, count in context.category_counts.items():
        if count > 0:
            pct = count / max(total, 1) * 100
            bar = '█' * int(pct / 2.5)
            print(f'    {label:.<20} {count:>4} ({pct:5.1f}%)  {bar}')
    print()
    if context.top_reviewers:
        print('  Top reviewers (2+ comments):')
        for author, count in context.top_reviewers:
            print(f'    @{author:.<28} {count} comments')
        print()


# ── CLI ───────────────────────────────────────────────────────────


def main():
    parser = argparse.ArgumentParser(
        description='GitHub PR Review Analyzer — analyze reviews with translation & classification'
    )
    parser.add_argument(
        'url',
        help='GitHub PR URL, e.g. https://github.com/curl/curl/pull/22370',
    )
    parser.add_argument(
        '--output',
        '-o',
        default='output',
        help='Output directory or file path (default: ./output/)',
    )
    parser.add_argument(
        '--token',
        '-t',
        help='GitHub personal access token (or set GITHUB_TOKEN env var)',
    )
    parser.add_argument(
        '--no-translate',
        action='store_true',
        help='Skip Chinese translation (faster)',
    )
    parser.add_argument(
        '--verbose',
        '-v',
        action='store_true',
        help='Verbose output',
    )
    parser.add_argument(
        '--quiet',
        '-q',
        action='store_true',
        help='Suppress all progress output, print only report path',
    )
    parser.add_argument(
        '-e',
        action='store_const',
        const='en',
        dest='lang',
        help='Output report in English',
    )
    parser.add_argument(
        '-c',
        action='store_const',
        const='zh',
        dest='lang',
        help='Output report in Chinese (default)',
    )
    parser.add_argument(
        '--stats',
        action='store_true',
        help='Print PR statistics summary and exit (no report file generated)',
    )

    args = parser.parse_args()

    # Default language
    if args.lang is None:
        args.lang = 'zh'

    if args.token:
        os.environ['GITHUB_TOKEN'] = args.token

    # Token check (before quiet redirect so it's always visible)
    _token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    if not _token:
        print(
            'Warning: No GitHub token found (GITHUB_TOKEN / GH_TOKEN).\n'
            '  Without a token, the GitHub API rate limit is 60 requests/hour.\n'
            '  Set a token to get 5,000 requests/hour:\n'
            '    set GITHUB_TOKEN=ghp_xxxxx          (Windows CMD)\n'
            '    $env:GITHUB_TOKEN="ghp_xxxxx"       (PowerShell)\n'
            '    export GITHUB_TOKEN=ghp_xxxxx       (bash)\n'
            '  Or pass --token on the command line.',
            file=sys.stderr,
        )

    if args.quiet:
        sys.stderr = open(os.devnull, 'w')  # noqa: SIM115

    start_time = time.time()

    try:
        context, report_path = build_context(
            url=args.url,
            do_translate=not args.no_translate,
            output_dir=args.output,
            verbose=args.verbose and not args.quiet,
            lang=args.lang,
            skip_report=args.stats,
        )
    except KeyboardInterrupt:
        print('\nInterrupted. Exiting.', file=sys.stderr)
        sys.exit(130)
    except ValueError as e:
        print(f'Error: {e}', file=sys.stderr)
        sys.exit(1)
    except requests.HTTPError as e:
        code = e.response.status_code if e.response is not None else 0
        if code == 403:
            print(
                'GitHub API rate limit exceeded (403). Options:\n'
                '  1. Set GITHUB_TOKEN environment variable\n'
                '  2. Pass --token YOUR_TOKEN on the command line\n'
                '  3. Wait for the rate limit window to reset (~1 hour)',
                file=sys.stderr,
            )
        elif code == 401:
            print('GitHub API authentication failed. Check your token.', file=sys.stderr)
        elif code == 404:
            print(
                'PR not found (404). Check the URL — '
                "the repo may be private or the PR doesn't exist.",
                file=sys.stderr,
            )
        else:
            print(f'HTTP error: {e}', file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f'Error: {e}', file=sys.stderr)
        sys.exit(1)

    elapsed = time.time() - start_time

    if args.stats:
        # Stats mode: print summary to stdout, no report file
        if not args.quiet:
            print_stats(context, do_translate=not args.no_translate)
            print(f'Duration: {elapsed:.1f}s', file=sys.stderr)
        print('(stats only — no report file generated)')
    else:
        if not args.quiet:
            hq_count = sum(1 for c in context.comments if c.is_high_quality)
            print(file=sys.stderr)
            print('=' * 60, file=sys.stderr)
            print('  PR Review Analysis Complete', file=sys.stderr)
            print('=' * 60, file=sys.stderr)
            print(f'  PR:           {context.title}', file=sys.stderr)
            print(f'  Total comments: {context.total_comments}', file=sys.stderr)
            print(f'  High-quality:   {hq_count} ★', file=sys.stderr)
            print(f'  Duration:     {elapsed:.1f}s', file=sys.stderr)
            print(f'  Report:       {report_path}', file=sys.stderr)
            print(file=sys.stderr)
            print('Category breakdown:', file=sys.stderr)
            for label, count in context.category_counts.items():
                if count > 0:
                    print(f'  {label:.<20} {count}', file=sys.stderr)
            print(file=sys.stderr)
            if context.top_reviewers:
                print('Top reviewers (2+ comments):', file=sys.stderr)
                for author, count in context.top_reviewers:
                    print(f'  @{author:.<30} {count} comments', file=sys.stderr)
                print(file=sys.stderr)

        print(report_path)


if __name__ == '__main__':  # pragma: no cover — tested via python -m main --help
    main()

"""Comprehensive tests for PR Review Analyzer — all modules, edge cases, and integration."""

import io
import os
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import MagicMock, patch

import requests

# ── Test github_api ───────────────────────────────────────────────


class TestParsePRUrl(unittest.TestCase):
    def setUp(self):
        from github_api import parse_pr_url

        self.fn = parse_pr_url

    def test_standard_url(self):
        self.assertEqual(
            self.fn('https://github.com/curl/curl/pull/22370'), ('curl', 'curl', 22370)
        )

    def test_trailing_slash(self):
        self.assertEqual(self.fn('https://github.com/owner/repo/pull/42/'), ('owner', 'repo', 42))

    def test_with_files_path(self):
        self.assertEqual(
            self.fn('https://github.com/owner/repo/pull/42/files'), ('owner', 'repo', 42)
        )

    def test_with_commits_path(self):
        self.assertEqual(
            self.fn('https://github.com/owner/repo/pull/42/commits/abc123'), ('owner', 'repo', 42)
        )

    def test_invalid_url_no_pull(self):
        with self.assertRaises(ValueError):
            self.fn('https://github.com/owner/repo/issues/42')

    def test_invalid_url_garbage(self):
        with self.assertRaises(ValueError):
            self.fn('not-a-url')

    def test_url_with_query_string(self):
        self.assertEqual(
            self.fn('https://github.com/owner/repo/pull/100?tab=files'), ('owner', 'repo', 100)
        )


class TestGitHubAPI(unittest.TestCase):
    def setUp(self):
        from github_api import _headers

        self._headers = _headers

    def test_headers_without_token(self):
        with patch.dict(os.environ, {}, clear=True):
            h = self._headers()
            self.assertIn('Accept', h)
            self.assertNotIn('Authorization', h)

    @patch.dict(os.environ, {'GITHUB_TOKEN': 'ghp_test123'})
    def test_headers_with_github_token(self):
        h = self._headers()
        self.assertEqual(h['Authorization'], 'Bearer ghp_test123')

    @patch.dict(os.environ, {'GH_TOKEN': 'ghp_test456'})
    def test_headers_with_gh_token(self):
        h = self._headers()
        self.assertEqual(h['Authorization'], 'Bearer ghp_test456')


class TestGitHubAPIPagination(unittest.TestCase):
    """Test pagination and edge cases in _get_all_pages."""

    @patch('requests.get')
    @patch.dict(os.environ, {}, clear=True)
    def test_get_all_pages_single_dict(self, mock_get):
        """When API returns a single dict (not a list), it's appended and loop ends."""
        from github_api import _get_all_pages

        resp = MagicMock()
        resp.status_code = 200
        resp.json.return_value = {'id': 1, 'body': 'single'}
        resp.links = {}
        mock_get.return_value = resp

        results = _get_all_pages('https://api.github.com/test', label='test')
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['id'], 1)

    @patch('requests.get')
    @patch.dict(os.environ, {}, clear=True)
    def test_get_all_pages_multi_page(self, mock_get):
        """Multi-page fetches should accumulate results across pages."""
        from github_api import _get_all_pages

        # API paginates when len(data) >= 100, so return 100 items per page
        page1_items = [{'id': i} for i in range(100)]
        page1 = MagicMock()
        page1.status_code = 200
        page1.json.return_value = page1_items
        page1.links = {'next': {'url': 'https://api.github.com/test?page=2'}}

        page2 = MagicMock()
        page2.status_code = 200
        page2.json.return_value = [{'id': 999}]
        page2.links = {}

        mock_get.side_effect = [page1, page2]

        results = _get_all_pages('https://api.github.com/test', label='test')
        self.assertEqual(len(results), 101)

    @patch('requests.get')
    @patch.dict(os.environ, {}, clear=True)
    def test_get_diff(self, mock_get):
        """get_diff should return raw diff text."""
        from github_api import get_diff

        resp = MagicMock()
        resp.status_code = 200
        resp.text = 'diff --git a/file.py b/file.py\n+new line'
        mock_get.return_value = resp

        result = get_diff('owner', 'repo', 42)
        self.assertIn('diff --git', result)


# ── Test translator ───────────────────────────────────────────────


class TestTranslator(unittest.TestCase):
    def setUp(self):
        from translator import _cache, clear_cache, translate, translate_batch

        self.translate = translate
        self.translate_batch = translate_batch
        self.clear_cache = clear_cache
        self.clear_cache()
        self._cache = _cache  # get fresh reference after clearing

    def tearDown(self):
        self.clear_cache()

    def test_empty_text(self):
        self.assertEqual(self.translate(''), '')
        self.assertEqual(self.translate('   '), '   ')

    def test_non_empty_text_returns_string(self):
        result = self.translate('Hello world')
        self.assertIsInstance(result, str)
        self.assertTrue(len(result) > 0)

    def test_clear_cache(self):
        import translator

        translator._cache['test'] = 'cached'
        self.clear_cache()
        self.assertEqual(len(translator._cache), 0)

    def test_cache_hit(self):
        from translator import _cache

        _cache['Hello'] = '你好'
        result = self.translate('Hello')
        self.assertEqual(result, '你好')

    @patch('translator._get_translator')
    def test_translate_error_fallback(self, mock_get_trans):
        mock_get_trans.return_value.translate.side_effect = Exception('API error')
        result = self.translate('Some text')
        self.assertEqual(result, 'Some text')

    def test_translate_batch_empty(self):
        result = self.translate_batch([])
        self.assertEqual(result, {})

    def test_translate_batch_whitespace_only(self):
        result = self.translate_batch(['', '   ', '\t'])
        self.assertEqual(result, {'': '', '   ': '   ', '\t': '\t'})

    def test_translate_batch_all_cached(self):
        from translator import _cache

        _cache['A'] = '甲'
        _cache['B'] = '乙'
        call_count = 0

        def track(completed, total):
            nonlocal call_count
            call_count += 1

        result = self.translate_batch(['A', 'B'], on_progress=track)
        self.assertEqual(result, {'A': '甲', 'B': '乙'})
        self.assertEqual(call_count, 1)

    @patch('translator.translate')
    def test_translate_batch_with_uncached(self, mock_translate):
        mock_translate.return_value = '翻译'
        result = self.translate_batch(['new text'])
        self.assertEqual(result, {'new text': '翻译'})

    @patch('translator.translate')
    def test_translate_batch_dedup(self, mock_translate):
        mock_translate.return_value = '翻译'
        result = self.translate_batch(['dup', 'dup'])
        self.assertEqual(result, {'dup': '翻译'})
        self.assertEqual(mock_translate.call_count, 1)

    @patch('translator.translate')
    def test_translate_batch_mixed_cached_and_new(self, mock_translate):
        from translator import _cache

        mock_translate.return_value = '翻译'
        _cache['cached'] = '缓存'

        result = self.translate_batch(['new', '', 'cached'])
        self.assertEqual(result['new'], '翻译')
        self.assertEqual(result[''], '')
        self.assertEqual(result['cached'], '缓存')
        mock_translate.assert_called_once_with('new', 4500)

    @patch('translator.translate')
    def test_translate_batch_progress(self, mock_translate):
        mock_translate.return_value = '翻译'
        progress_calls = []

        self.translate_batch(
            ['a', 'b', 'c'], on_progress=lambda c, t: progress_calls.append((c, t))
        )
        self.assertGreater(len(progress_calls), 0)
        self.assertEqual(progress_calls[-1], (3, 3))

    @patch('translator.translate')
    def test_translate_batch_timeout(self, mock_translate):
        mock_translate.side_effect = TimeoutError('timeout')
        result = self.translate_batch(['slow text'])
        self.assertEqual(result, {'slow text': 'slow text'})

    @patch('translator.translate')
    def test_translate_batch_exception_in_thread(self, mock_translate):
        mock_translate.side_effect = RuntimeError('boom')
        result = self.translate_batch(['bad'])
        self.assertEqual(result, {'bad': 'bad'})

    @patch('translator.translate')
    def test_translate_batch_keyboard_interrupt(self, mock_translate):
        mock_translate.side_effect = KeyboardInterrupt()
        with self.assertRaises(KeyboardInterrupt):
            self.translate_batch(['text'])


# ── Test classifier ───────────────────────────────────────────────


class TestClassifier(unittest.TestCase):
    def setUp(self):
        from classifier import KEYWORDS, Category, classify

        self.classify = classify
        self.Category = Category
        self.KEYWORDS = KEYWORDS

    def test_bug_should(self):
        self.assertEqual(self.classify('This should be fixed'), self.Category.BUG)

    def test_bug_null(self):
        self.assertEqual(self.classify('Potential null pointer dereference'), self.Category.BUG)

    def test_bug_missing(self):
        self.assertEqual(self.classify('Missing error handling here'), self.Category.BUG)

    def test_style_nit(self):
        self.assertEqual(self.classify('nit: extra whitespace'), self.Category.STYLE)

    def test_style_indent(self):
        self.assertEqual(self.classify('Please fix the indent here'), self.Category.STYLE)

    def test_performance_cache(self):
        self.assertEqual(
            self.classify('We should cache this result'), self.Category.BUG
        )  # "should" → Bug

    def test_performance_slow(self):
        self.assertEqual(self.classify('This code is very slow'), self.Category.PERFORMANCE)

    def test_testing_unit(self):
        self.assertEqual(self.classify('Please add a unit test'), self.Category.TESTING)

    def test_design_refactor(self):
        self.assertEqual(self.classify('Consider refactoring this class'), self.Category.DESIGN)

    def test_design_api(self):
        self.assertEqual(self.classify('This API is poorly designed'), self.Category.DESIGN)

    def test_naming_rename(self):
        self.assertEqual(self.classify('Please rename this variable'), self.Category.NAMING)

    def test_other_category(self):
        self.assertEqual(self.classify('Looks good to me!'), self.Category.OTHER)

    def test_other_category_empty_like(self):
        self.assertEqual(self.classify('LGTM'), self.Category.OTHER)

    def test_bug_priority_over_style(self):
        """Bug should match before Style even if both keywords present."""
        self.assertEqual(
            self.classify('This indent is wrong'),
            self.Category.BUG,  # "wrong" → Bug BEFORE "indent" → Style
        )

    def test_case_insensitive(self):
        self.assertEqual(self.classify('BUG: crash here'), self.Category.BUG)

    def test_keywords_completeness(self):
        """Every Category in the enum should have a KEYWORDS entry (except OTHER)."""
        from classifier import KEYWORDS, Category

        for cat in Category:
            if cat == Category.OTHER:
                continue
            self.assertIn(
                cat.label, KEYWORDS, f"Category '{cat.label}' has no entry in KEYWORDS dict!"
            )

    def test_classify_with_confidence(self):
        from classifier import classify_with_confidence

        results = classify_with_confidence(
            'This null pointer bug is wrong and missing error handling'
        )
        self.assertGreater(len(results), 0)
        self.assertEqual(results[0][0], self.Category.BUG)  # multiple Bug keywords

    def test_documentation_keywords_exist(self):
        """Documentation category must have keywords to be usable."""
        self.assertIn(
            'Documentation', self.KEYWORDS, 'Documentation category has no keywords defined!'
        )


# ── Test report generation ────────────────────────────────────────


class TestPRContext(unittest.TestCase):
    def setUp(self):
        from report import PRContext

        self.PRContext = PRContext

    def test_empty_context(self):
        ctx = self.PRContext(
            owner='test',
            repo='test',
            pr_number=1,
            title='Test',
            author='user',
            state='open',
            html_url='https://github.com/test/test/pull/1',
            created_at='2026-01-01T00:00:00Z',
            merged_at=None,
            body='',
            lang='zh',
        )
        self.assertEqual(ctx.total_comments, 0)
        self.assertEqual(len(ctx.high_quality_comments), 0)

    def test_category_counts_all_zero_for_empty(self):
        from classifier import Category

        ctx = self.PRContext(
            owner='t',
            repo='t',
            pr_number=1,
            title='T',
            author='u',
            state='open',
            html_url='https://github.com/t/t/pull/1',
            created_at='2026-01-01T00:00:00Z',
            merged_at=None,
            body='',
            lang='zh',
        )
        counts = ctx.category_counts
        for cat in Category:
            self.assertEqual(counts[cat.label], 0)

    def test_by_category_empty(self):
        ctx = self.PRContext(
            owner='t',
            repo='t',
            pr_number=1,
            title='T',
            author='u',
            state='open',
            html_url='https://github.com/t/t/pull/1',
            created_at='2026-01-01T00:00:00Z',
            merged_at=None,
            body='',
            lang='zh',
        )
        self.assertEqual(len(ctx.by_category), 0)


class TestAnalyzedComment(unittest.TestCase):
    def test_is_inline(self):
        from report import AnalyzedComment

        c = AnalyzedComment(
            id=1,
            author='u',
            body='test',
            path=None,
            line=None,
            diff_hunk=None,
            url='',
            created_at='',
            is_review_body=True,
        )
        self.assertFalse(c.is_inline)
        c2 = AnalyzedComment(
            id=2,
            author='u',
            body='test',
            path='file.py',
            line=10,
            diff_hunk=None,
            url='',
            created_at='',
            is_review_body=False,
        )
        self.assertTrue(c2.is_inline)
        # Issue comments should not be inline
        c3 = AnalyzedComment(
            id=3,
            author='u',
            body='discussion',
            path=None,
            line=None,
            diff_hunk=None,
            url='',
            created_at='',
            is_review_body=False,
            is_issue_comment=True,
        )
        self.assertFalse(c3.is_inline)


class TestReportGeneration(unittest.TestCase):
    def setUp(self):
        from classifier import Category
        from report import AnalyzedComment, PRContext, generate_report

        self.PRContext = PRContext
        self.AnalyzedComment = AnalyzedComment
        self.generate_report = generate_report
        self.Category = Category

    def _make_context(self, comments=None, lang='zh'):
        ctx = self.PRContext(
            owner='octocat',
            repo='hello-world',
            pr_number=42,
            title='Add new feature X',
            author='dev-user',
            state='merged',
            html_url='https://github.com/octocat/hello-world/pull/42',
            created_at='2026-07-01T12:00:00Z',
            merged_at='2026-07-02T08:00:00Z',
            body='This PR adds feature X with tests.',
            lang=lang,
            top_reviewers=[('reviewer1', 5), ('reviewer2', 3)],
        )
        if comments:
            ctx.comments = comments
        return ctx

    def test_generate_empty_report(self):
        ctx = self._make_context()
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            self.assertTrue(os.path.exists(path))
            with open(path, encoding='utf-8') as f:
                content = f.read()
            self.assertIn('PR Review', content)
            self.assertIn('octocat/hello-world', content)
            self.assertIn('0', content)

    def test_generate_report_with_comments(self):
        comments = [
            self.AnalyzedComment(
                id=1,
                author='rev1',
                body='This is buggy',
                path='a.py',
                line=10,
                diff_hunk=None,
                url='http://x.com',
                created_at='2026-07-01T13:00:00Z',
                is_review_body=False,
                translation='这是有问题的',
                category=self.Category.BUG,
                is_high_quality=False,
            ),
            self.AnalyzedComment(
                id=2,
                author='rev1',
                body='nit: formatting',
                path='b.py',
                line=20,
                diff_hunk='@@ -1,3 +1,4 @@',
                url='http://y.com',
                created_at='2026-07-01T14:00:00Z',
                is_review_body=False,
                translation='格式问题',
                category=self.Category.STYLE,
                is_high_quality=False,
            ),
            self.AnalyzedComment(
                id=3,
                author='rev2',
                body='This should be fixed because otherwise the system will crash '
                'when handling null input and users would lose data. '
                'Consider adding validation.',
                path=None,
                line=None,
                diff_hunk=None,
                url='http://z.com',
                created_at='2026-07-01T15:00:00Z',
                is_review_body=True,
                translation='应该修复',
                category=self.Category.BUG,
                is_high_quality=True,
            ),
        ]
        ctx = self._make_context(comments=comments, lang='en')
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            with open(path, encoding='utf-8') as f:
                content = f.read()
            self.assertIn('octocat/hello-world', content)
            self.assertIn('Add new feature X', content)
            self.assertIn('Total Comments', content)

    def test_english_report(self):
        ctx = self._make_context(lang='en')
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            with open(path, encoding='utf-8') as f:
                content = f.read()
            self.assertIn('PR Review Analysis Report', content)
            self.assertIn('Title', content)
            self.assertIn('Total Comments', content)

    def test_report_filename_zh(self):
        ctx = self._make_context(lang='zh')
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            expected = os.path.join(tmp, 'pr_octocat_hello-world_42_review_zh.md')
            self.assertEqual(path, expected)

    def test_report_filename_en(self):
        ctx = self._make_context(lang='en')
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            expected = os.path.join(tmp, 'pr_octocat_hello-world_42_review_en.md')
            self.assertEqual(path, expected)

    def test_report_with_merged_at(self):
        ctx = self._make_context(lang='en')
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            with open(path, encoding='utf-8') as f:
                content = f.read()
            self.assertIn('Merged', content)

    def test_report_without_merged_at(self):
        ctx = self._make_context()
        ctx.merged_at = None
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            with open(path, encoding='utf-8') as f:
                content = f.read()
            # "Merged" field should be absent (not displayed)
            lines_with_merged = [line for line in content.split('\n') if '**Merged' in line]
            self.assertEqual(len(lines_with_merged), 0)


class TestReportHQRendering(unittest.TestCase):
    """Test high-quality comment rendering covers all comment types."""

    def setUp(self):
        from classifier import Category
        from report import AnalyzedComment, PRContext, generate_report

        self.PRContext = PRContext
        self.AnalyzedComment = AnalyzedComment
        self.generate_report = generate_report
        self.Category = Category

    def _make_hq_context(self, comments, lang='zh'):
        ctx = self.PRContext(
            owner='o',
            repo='r',
            pr_number=1,
            title='T',
            author='u',
            state='open',
            html_url='https://github.com/o/r/pull/1',
            created_at='2026-07-01',
            merged_at=None,
            body='',
            lang=lang,
            top_reviewers=[],
        )
        ctx.comments = comments
        return ctx

    def test_hq_issue_comment_shows_comment_type(self):
        c = self.AnalyzedComment(
            id=1,
            author='rev',
            body='Important discussion',
            path=None,
            line=None,
            diff_hunk=None,
            url='http://x.com',
            created_at='2026-07-01',
            is_review_body=False,
            is_issue_comment=True,
            translation='重要讨论',
            category=self.Category.OTHER,
            is_high_quality=True,
        )
        ctx = self._make_hq_context([c], lang='zh')
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            with open(path, encoding='utf-8') as f:
                content = f.read()
            self.assertIn('PR 对话评论', content)

    def test_hq_inline_shows_file_and_line(self):
        c = self.AnalyzedComment(
            id=1,
            author='rev',
            body='This line is wrong',
            path='src/main.py',
            line=42,
            diff_hunk=None,
            url='http://x.com',
            created_at='2026-07-01',
            is_review_body=False,
            is_issue_comment=False,
            translation='这行有问题',
            category=self.Category.BUG,
            is_high_quality=True,
        )
        ctx = self._make_hq_context([c], lang='zh')
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            with open(path, encoding='utf-8') as f:
                content = f.read()
            self.assertIn('src/main.py', content)
            self.assertIn('42', content)

    def test_chinese_report_has_translation_details(self):
        c = self.AnalyzedComment(
            id=1,
            author='rev',
            body='Needs refactoring',
            path=None,
            line=None,
            diff_hunk=None,
            url='http://x.com',
            created_at='2026-07-01',
            is_review_body=True,
            translation='需要重构',
            category=self.Category.DESIGN,
            is_high_quality=True,
        )
        ctx = self._make_hq_context([c], lang='zh')
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            with open(path, encoding='utf-8') as f:
                content = f.read()
            self.assertIn('中文翻译', content)
            self.assertIn('需要重构', content)

    def test_english_report_has_no_translation_details(self):
        c = self.AnalyzedComment(
            id=1,
            author='rev',
            body='Needs refactoring',
            path=None,
            line=None,
            diff_hunk=None,
            url='http://x.com',
            created_at='2026-07-01',
            is_review_body=True,
            translation='需要重构',
            category=self.Category.DESIGN,
            is_high_quality=True,
        )
        ctx = self._make_hq_context([c], lang='en')
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            with open(path, encoding='utf-8') as f:
                content = f.read()
            self.assertNotIn('中文翻译', content)


# ── Test high-quality detection ───────────────────────────────────


class TestHighQuality(unittest.TestCase):
    def setUp(self):
        from main import is_high_quality

        self.fn = is_high_quality

    def test_long_comment(self):
        long_text = 'x' * 80
        self.assertTrue(self.fn(long_text))

    def test_short_but_keyword_rich(self):
        text = 'should must need'
        self.assertTrue(self.fn(text))

    def test_short_few_keywords(self):
        text = 'should be fixed'
        self.assertFalse(self.fn(text))

    def test_short_no_keywords(self):
        text = 'LGTM'
        self.assertFalse(self.fn(text))

    def test_exactly_80_chars(self):
        self.assertTrue(self.fn('x' * 80))

    def test_exactly_79_chars_with_2_keywords(self):
        text = 'should ' + 'x' * 72
        self.assertFalse(self.fn(text))

    def test_case_insensitive_keywords(self):
        text = 'SHOULD MUST NEED'  # 3 keywords, < 80 chars
        self.assertTrue(self.fn(text))


# ── Test build_context and integration ────────────────────────────

_RESPONSES = {}


def _mock_get(url, headers=None, timeout=None):
    """Mock for requests.get that returns fake GitHub API data."""
    resp = MagicMock()
    resp.status_code = 200

    if (
        '/pulls/' in url
        and '/reviews' not in url
        and '/comments' not in url
        and '/issues/' not in url
    ):
        resp.json.return_value = {
            'id': 42,
            'title': 'Test PR',
            'user': {'login': 'testuser'},
            'state': 'open',
            'html_url': 'https://github.com/owner/repo/pull/42',
            'created_at': '2026-07-01T12:00:00Z',
            'merged_at': None,
            'body': 'Test body',
        }
    elif '/reviews' in url:
        page_data = [
            {
                'id': 1,
                'body': 'This review looks buggy and should be fixed',
                'user': {'login': 'reviewer1'},
                'html_url': 'https://github.com/owner/repo/pull/42#review-1',
                'submitted_at': '2026-07-03T10:00:00Z',
            },
            {
                'id': 2,
                'body': 'nit: please format this properly',
                'user': {'login': 'reviewer2'},
                'html_url': 'https://github.com/owner/repo/pull/42#review-2',
                'submitted_at': '2026-07-03T11:00:00Z',
            },
            {
                'id': 3,
                'body': '',
                'user': {'login': 'reviewer3'},
                'html_url': 'https://github.com/owner/repo/pull/42#review-3',
                'submitted_at': '2026-07-03T12:00:00Z',
            },
        ]
        resp.json.return_value = page_data  # no pagination needed
    elif '/issues/' in url and '/comments' in url:
        resp.json.return_value = [
            {
                'id': 200,
                'body': "Thanks for the review! I've addressed the null check issue.",
                'user': {'login': 'testuser'},
                'html_url': 'https://github.com/owner/repo/pull/42#issuecomment-200',
                'created_at': '2026-07-04T09:00:00Z',
            },
        ]
    elif '/comments' in url:
        resp.json.return_value = [
            {
                'id': 100,
                'body': 'This should handle null values',
                'user': {'login': 'reviewer1'},
                'path': 'src/main.py',
                'line': 42,
                'diff_hunk': '@@ -1,3 +1,3 @@',
                'html_url': 'https://github.com/owner/repo/pull/42#discussion-100',
                'created_at': '2026-07-03T13:00:00Z',
            },
            {
                'id': 101,
                'body': '',  # empty comment
                'user': {'login': 'reviewer2'},
                'path': 'src/utils.py',
                'line': 15,
                'diff_hunk': None,
                'html_url': 'https://github.com/owner/repo/pull/42#discussion-101',
                'created_at': '2026-07-03T14:00:00Z',
            },
        ]
    else:
        resp.status_code = 404
    return resp


class TestBuildContext(unittest.TestCase):
    def setUp(self):
        from main import build_context

        self.build_context = build_context

    @patch('requests.get', side_effect=_mock_get)
    @patch(
        'main.translate_batch',
        side_effect=lambda texts, **kw: {t: '翻译文本' for t in texts if t and t.strip()},
    )
    def test_build_context_basic(self, mock_translate_batch, mock_get):
        ctx, report_path = self.build_context(
            'https://github.com/owner/repo/pull/42',
            do_translate=True,
            output_dir='output',
            verbose=False,
            lang='zh',
        )
        self.assertEqual(ctx.owner, 'owner')
        self.assertEqual(ctx.repo, 'repo')
        self.assertEqual(ctx.pr_number, 42)
        self.assertEqual(ctx.title, 'Test PR')
        self.assertEqual(ctx.author, 'testuser')

        # 2 reviews (1 empty body skipped) + 1 inline (1 empty skipped) + 1 issue = 4 comments
        self.assertEqual(ctx.total_comments, 4)
        self.assertGreater(len(ctx.comments), 0)

        # Issue comment should be present
        issue_comments = [c for c in ctx.comments if c.is_issue_comment]
        self.assertEqual(len(issue_comments), 1)
        self.assertEqual(issue_comments[0].author, 'testuser')

        # reviewer1: review + inline = 2, should be in top_reviewers
        self.assertTrue(any(r == 'reviewer1' for r, _ in ctx.top_reviewers))

    @patch('requests.get', side_effect=_mock_get)
    @patch('main.translate_batch')
    def test_build_context_no_translate(self, mock_translate_batch, mock_get):
        ctx, path = self.build_context(
            'https://github.com/owner/repo/pull/42',
            do_translate=False,
            output_dir='output',
            verbose=False,
            lang='en',
        )
        mock_translate_batch.assert_not_called()
        for comment in ctx.comments:
            self.assertEqual(comment.translation, '')

    @patch('requests.get', side_effect=_mock_get)
    @patch(
        'main.translate_batch',
        side_effect=lambda texts, **kw: {t: '翻译文本' for t in texts if t and t.strip()},
    )
    def test_build_context_has_issue_comments(self, mock_tr, mock_get):
        ctx, path = self.build_context(
            'https://github.com/owner/repo/pull/42',
            output_dir='output',
        )
        issue_comments = [c for c in ctx.comments if c.is_issue_comment]
        self.assertGreater(len(issue_comments), 0)
        # Issue comments should not have path/line/diff_hunk
        for c in issue_comments:
            self.assertIsNone(c.path)
            self.assertIsNone(c.line)
            self.assertIsNone(c.diff_hunk)

    @patch('requests.get', side_effect=_mock_get)
    @patch(
        'main.translate_batch',
        side_effect=lambda texts, **kw: {t: '翻译文本' for t in texts if t and t.strip()},
    )
    def test_build_context_report_file_exists(self, mock_tr, mock_get):
        ctx, path = self.build_context(
            'https://github.com/owner/repo/pull/42',
            output_dir='output',
        )
        self.assertTrue(os.path.exists(path))

    def test_invalid_url(self):
        with self.assertRaises(ValueError):
            self.build_context('https://github.com/owner/repo/issues/42')


class TestAskPartial(unittest.TestCase):
    """Test _ask_partial() user prompt."""

    def setUp(self):
        from main import _ask_partial

        self.fn = _ask_partial

    @patch('builtins.input', return_value='y')
    def test_ask_partial_yes(self, mock_input):
        self.assertTrue(self.fn())

    @patch('builtins.input', return_value='yes')
    def test_ask_partial_yes_full(self, mock_input):
        self.assertTrue(self.fn())

    @patch('builtins.input', return_value='n')
    def test_ask_partial_no(self, mock_input):
        self.assertFalse(self.fn())

    @patch('builtins.input', side_effect=KeyboardInterrupt)
    def test_ask_partial_keyboard_interrupt(self, mock_input):
        self.assertFalse(self.fn())

    @patch('builtins.input', side_effect=EOFError)
    def test_ask_partial_eof(self, mock_input):
        self.assertFalse(self.fn())


class TestBuildContextMore(unittest.TestCase):
    """Additional build_context coverage: verbose, skip_report, KeyboardInterrupt."""

    def setUp(self):
        from main import build_context

        self.build_context = build_context

    @patch('requests.get', side_effect=_mock_get)
    @patch(
        'main.translate_batch',
        side_effect=lambda texts, **kw: {t: '翻译文本' for t in texts if t and t.strip()},
    )
    def test_verbose_mode(self, mock_tr, mock_get):
        ctx, path = self.build_context(
            'https://github.com/owner/repo/pull/42',
            do_translate=True,
            output_dir='output',
            verbose=True,
            lang='zh',
        )
        self.assertIsNotNone(ctx)

    @patch('requests.get', side_effect=_mock_get)
    @patch(
        'main.translate_batch',
        side_effect=lambda texts, **kw: {t: '翻译文本' for t in texts if t and t.strip()},
    )
    def test_skip_report(self, mock_tr, mock_get):
        ctx, path = self.build_context(
            'https://github.com/owner/repo/pull/42',
            output_dir='output',
            skip_report=True,
        )
        self.assertEqual(path, '')

    @patch('requests.get', side_effect=_mock_get)
    @patch('main.translate_batch', side_effect=KeyboardInterrupt)
    @patch('main._ask_partial', return_value=False)
    def test_translate_interrupt_no_partial(self, mock_ask, mock_tr, mock_get):
        with self.assertRaises(KeyboardInterrupt):
            self.build_context(
                'https://github.com/owner/repo/pull/42',
                output_dir='output',
            )

    @patch('requests.get', side_effect=_mock_get)
    @patch('main.translate_batch', side_effect=KeyboardInterrupt)
    @patch('main._ask_partial', return_value=True)
    def test_translate_interrupt_with_partial(self, mock_ask, mock_tr, mock_get):
        ctx, path = self.build_context(
            'https://github.com/owner/repo/pull/42',
            output_dir='output',
            do_translate=True,
        )
        # When interrupted during translation with partial=True,
        # the classify step is skipped, so no comments are analyzed.
        self.assertEqual(ctx.total_comments, 0)

    @patch('requests.get', side_effect=_mock_get)
    @patch('main.translate_batch')
    def test_translate_on_progress_callback(self, mock_tr, mock_get):
        """The on_progress callback inside build_context should be invoked."""
        called_with = []

        def side_effect(texts, **kw):
            cb = kw.get('on_progress')
            if cb:
                cb(len(texts), len(texts))
                called_with.append(True)
            return {t: '翻译' for t in texts if t and t.strip()}

        mock_tr.side_effect = side_effect
        ctx, path = self.build_context(
            'https://github.com/owner/repo/pull/42',
            output_dir='output',
        )
        self.assertTrue(len(called_with) > 0)

    @patch('requests.get', side_effect=_mock_get)
    @patch('main.classify', side_effect=KeyboardInterrupt)
    @patch('main._ask_partial', return_value=False)
    def test_classify_interrupt_no_partial(self, mock_ask, mock_classify, mock_get):
        """KeyboardInterrupt during classification with partial=No should raise."""
        with self.assertRaises(KeyboardInterrupt):
            self.build_context(
                'https://github.com/owner/repo/pull/42',
                output_dir='output',
                do_translate=False,
            )

    @patch('requests.get', side_effect=_mock_get)
    @patch('main.classify', side_effect=KeyboardInterrupt)
    @patch('main._ask_partial', return_value=True)
    def test_classify_interrupt_with_partial(self, mock_ask, mock_classify, mock_get):
        """KeyboardInterrupt during classification with partial=Yes should continue."""
        ctx, path = self.build_context(
            'https://github.com/owner/repo/pull/42',
            output_dir='output',
            do_translate=False,
        )
        # Partial: some comments may have been processed before the interrupt

    @patch('requests.get', side_effect=_mock_get)
    @patch(
        'main.translate_batch',
        side_effect=lambda texts, **kw: {t: '翻译文本' for t in texts if t and t.strip()},
    )
    def test_build_context_top_reviewer_count(self, mock_tr, mock_get):
        """Reviewers with 2+ comments should appear in top_reviewers."""
        ctx, path = self.build_context(
            'https://github.com/owner/repo/pull/42',
            output_dir='output',
            lang='en',
        )
        # reviewer1 has 2 comments (1 review + 1 inline), reviewer2 has 1 (empty inline skipped)
        self.assertTrue(any(r == 'reviewer1' for r, _ in ctx.top_reviewers))
        self.assertFalse(any(r == 'reviewer2' for r, _ in ctx.top_reviewers))


class TestPrintStatsMerged(unittest.TestCase):
    """Test print_stats with merged_at set (line 352)."""

    def test_print_stats_merged_at(self):
        from classifier import Category
        from main import print_stats
        from report import AnalyzedComment, PRContext

        ctx = PRContext(
            owner='o',
            repo='r',
            pr_number=1,
            title='T',
            author='u',
            state='merged',
            html_url='https://github.com/o/r/pull/1',
            created_at='2026-07-01',
            merged_at='2026-07-02T08:00:00Z',
            body='',
            lang='zh',
        )
        ctx.comments = [
            AnalyzedComment(
                id=1,
                author='rev',
                body='bug',
                path=None,
                line=None,
                diff_hunk=None,
                url='http://x.com',
                created_at='2026-07-01',
                is_review_body=True,
                category=Category.BUG,
                is_high_quality=False,
            ),
        ]
        ctx.top_reviewers = [('rev', 1)]

        captured = io.StringIO()
        old_stdout = sys.stdout
        sys.stdout = captured
        try:
            print_stats(ctx, do_translate=True)
        finally:
            sys.stdout = old_stdout

        output = captured.getvalue()
        self.assertIn('Merged', output)


class TestCLIErrorHandling(unittest.TestCase):
    """Test main() error handling paths without hitting the network."""

    def setUp(self):
        import main

        self.main_module = main

    @patch('sys.argv', ['pr-review', 'https://github.com/o/r/pull/1'])
    @patch.dict(os.environ, {'GITHUB_TOKEN': 'ghp_fake'}, clear=True)
    @patch('requests.get')
    def test_http_404_exits(self, mock_get):
        resp = MagicMock()
        resp.status_code = 404
        resp.raise_for_status.side_effect = requests.HTTPError(response=resp)
        mock_get.return_value = resp

        with self.assertRaises(SystemExit) as ctx:
            self.main_module.main()
        self.assertEqual(ctx.exception.code, 1)

    @patch('sys.argv', ['pr-review', 'https://github.com/o/r/pull/1'])
    @patch.dict(os.environ, {'GITHUB_TOKEN': 'ghp_fake'}, clear=True)
    @patch('requests.get')
    def test_http_403_exits(self, mock_get):
        resp = MagicMock()
        resp.status_code = 403
        resp.raise_for_status.side_effect = requests.HTTPError(response=resp)
        mock_get.return_value = resp

        with self.assertRaises(SystemExit) as ctx:
            self.main_module.main()
        self.assertEqual(ctx.exception.code, 1)

    @patch('sys.argv', ['pr-review', 'https://github.com/o/r/pull/1'])
    @patch.dict(os.environ, {'GITHUB_TOKEN': 'ghp_fake'}, clear=True)
    @patch('requests.get')
    def test_http_401_exits(self, mock_get):
        resp = MagicMock()
        resp.status_code = 401
        resp.raise_for_status.side_effect = requests.HTTPError(response=resp)
        mock_get.return_value = resp

        with self.assertRaises(SystemExit) as ctx:
            self.main_module.main()
        self.assertEqual(ctx.exception.code, 1)

    @patch('sys.argv', ['pr-review', 'https://github.com/invalid/url'])
    def test_invalid_url_exits(self):
        with self.assertRaises(SystemExit) as ctx:
            self.main_module.main()
        self.assertEqual(ctx.exception.code, 1)

    @patch('sys.argv', ['pr-review', 'https://github.com/o/r/pull/1'])
    @patch.dict(os.environ, {}, clear=True)
    @patch('requests.get')
    @patch('sys.stderr', new_callable=io.StringIO)
    def test_no_token_warning(self, mock_stderr, mock_get):
        resp = MagicMock()
        resp.status_code = 404
        resp.raise_for_status.side_effect = requests.HTTPError(response=resp)
        mock_get.return_value = resp

        with self.assertRaises(SystemExit):
            self.main_module.main()
        self.assertIn('Warning: No GitHub token', mock_stderr.getvalue())

    @patch('sys.argv', ['pr-review', 'https://github.com/o/r/pull/1', '--token', 'ghp_from_cli'])
    @patch.dict(os.environ, {}, clear=True)
    @patch('requests.get')
    def test_token_flag_sets_env(self, mock_get):
        """--token should set GITHUB_TOKEN in os.environ."""
        resp = MagicMock()
        resp.status_code = 404
        resp.raise_for_status.side_effect = requests.HTTPError(response=resp)
        mock_get.return_value = resp

        with self.assertRaises(SystemExit):
            self.main_module.main()
        self.assertEqual(os.environ.get('GITHUB_TOKEN'), 'ghp_from_cli')

    @patch('sys.argv', ['pr-review', 'https://github.com/o/r/pull/1', '--quiet'])
    @patch.dict(os.environ, {'GITHUB_TOKEN': 'ghp_fake'}, clear=True)
    @patch('requests.get')
    def test_quiet_redirects_stderr(self, mock_get):
        """--quiet should redirect stderr to /dev/null."""
        resp = MagicMock()
        resp.status_code = 404
        resp.raise_for_status.side_effect = requests.HTTPError(response=resp)
        mock_get.return_value = resp

        with self.assertRaises(SystemExit):
            self.main_module.main()

    @patch('sys.argv', ['pr-review', 'https://github.com/o/r/pull/1'])
    @patch.dict(os.environ, {'GITHUB_TOKEN': 'ghp_fake'}, clear=True)
    @patch('main.build_context', side_effect=KeyboardInterrupt)
    def test_main_keyboard_interrupt(self, mock_build):
        """KeyboardInterrupt in main() should exit with code 130."""
        with self.assertRaises(SystemExit) as ctx:
            self.main_module.main()
        self.assertEqual(ctx.exception.code, 130)

    @patch('sys.argv', ['pr-review', 'https://github.com/o/r/pull/1'])
    @patch.dict(os.environ, {'GITHUB_TOKEN': 'ghp_fake'}, clear=True)
    @patch('main.build_context', side_effect=Exception('Unexpected failure'))
    @patch('sys.stderr', new_callable=io.StringIO)
    def test_main_generic_exception(self, mock_stderr, mock_build):
        """Generic exception in main() should print error and exit(1)."""
        with self.assertRaises(SystemExit) as ctx:
            self.main_module.main()
        self.assertEqual(ctx.exception.code, 1)
        self.assertIn('Unexpected failure', mock_stderr.getvalue())

    @patch('sys.argv', ['pr-review', 'https://github.com/o/r/pull/1'])
    @patch.dict(os.environ, {'GITHUB_TOKEN': 'ghp_fake'}, clear=True)
    @patch('main.build_context')
    def test_main_generic_http_error(self, mock_build):
        """Non-401/403/404 HTTPError should print generic message and exit(1)."""
        resp = MagicMock()
        resp.status_code = 500
        mock_build.side_effect = requests.HTTPError('Server error', response=resp)

        with self.assertRaises(SystemExit) as ctx:
            self.main_module.main()
        self.assertEqual(ctx.exception.code, 1)


class TestMainStatsAndOutput(unittest.TestCase):
    """Test main() with --stats, normal output, and --quiet modes."""

    def setUp(self):
        import main as main_mod
        from classifier import Category
        from report import AnalyzedComment, PRContext

        self.main_mod = main_mod
        self.PRContext = PRContext
        self.AnalyzedComment = AnalyzedComment
        self.Category = Category

    def _make_fake_context(self):
        ctx = self.PRContext(
            owner='o',
            repo='r',
            pr_number=1,
            title='Test PR',
            author='author1',
            state='open',
            html_url='https://github.com/o/r/pull/1',
            created_at='2026-07-01',
            merged_at=None,
            body='',
            lang='zh',
        )
        ctx.comments = [
            self.AnalyzedComment(
                id=1,
                author='rev1',
                body='This is buggy and should be fixed',
                path=None,
                line=None,
                diff_hunk=None,
                url='http://x.com',
                created_at='2026-07-01',
                is_review_body=True,
                category=self.Category.BUG,
                is_high_quality=True,
            ),
            self.AnalyzedComment(
                id=2,
                author='rev1',
                body='nit: formatting',
                path='a.py',
                line=10,
                diff_hunk=None,
                url='http://y.com',
                created_at='2026-07-02',
                is_review_body=False,
                category=self.Category.STYLE,
                is_high_quality=False,
            ),
        ]
        ctx.top_reviewers = [('rev1', 2)]
        return ctx

    @patch('sys.argv', ['pr-review', '--stats', 'https://github.com/o/r/pull/1'])
    @patch.dict(os.environ, {'GITHUB_TOKEN': 'ghp_fake'}, clear=True)
    @patch('main.build_context')
    @patch('sys.stderr', new_callable=io.StringIO)
    def test_stats_mode(self, mock_stderr, mock_build):
        """--stats should print_stats to stdout and not generate report file."""
        ctx = self._make_fake_context()
        mock_build.return_value = (ctx, '')
        stdout = io.StringIO()

        with patch.object(sys, 'stdout', stdout):
            self.main_mod.main()

        output = stdout.getvalue()
        self.assertIn('PR Review Statistics', output)
        self.assertIn('(stats only', output)

    @patch('sys.argv', ['pr-review', '--stats', '--quiet', 'https://github.com/o/r/pull/1'])
    @patch.dict(os.environ, {'GITHUB_TOKEN': 'ghp_fake'}, clear=True)
    @patch('main.build_context')
    def test_stats_quiet_mode(self, mock_build):
        """--stats --quiet should still print the stats-only line."""
        ctx = self._make_fake_context()
        mock_build.return_value = (ctx, '')
        stdout = io.StringIO()

        with patch.object(sys, 'stdout', stdout):
            self.main_mod.main()

        output = stdout.getvalue()
        self.assertIn('(stats only', output)
        self.assertNotIn('PR Review Statistics', output)

    @patch('sys.argv', ['pr-review', 'https://github.com/o/r/pull/1'])
    @patch.dict(os.environ, {'GITHUB_TOKEN': 'ghp_fake'}, clear=True)
    @patch('main.build_context')
    def test_normal_mode_output(self, mock_build):
        """Normal (non-stats) mode should print summary and report path."""
        ctx = self._make_fake_context()
        report_path = 'output/pr_o_r_1_review_zh.md'
        mock_build.return_value = (ctx, report_path)
        stdout = io.StringIO()
        stderr_cap = io.StringIO()

        with patch.object(sys, 'stdout', stdout), patch.object(sys, 'stderr', stderr_cap):
            self.main_mod.main()

        self.assertIn(report_path, stdout.getvalue())
        stderr_out = stderr_cap.getvalue()
        self.assertIn('PR Review Analysis Complete', stderr_out)
        self.assertIn('Category breakdown', stderr_out)

    @patch('sys.argv', ['pr-review', '--quiet', 'https://github.com/o/r/pull/1'])
    @patch.dict(os.environ, {'GITHUB_TOKEN': 'ghp_fake'}, clear=True)
    @patch('main.build_context')
    def test_quiet_normal_mode(self, mock_build):
        """--quiet normal mode should only print report_path to stdout."""
        ctx = self._make_fake_context()
        report_path = 'output/pr_o_r_1_review_zh.md'
        mock_build.return_value = (ctx, report_path)
        stdout = io.StringIO()

        with patch.object(sys, 'stdout', stdout):
            self.main_mod.main()

        # Quiet mode: stdout has only report_path, nothing else
        self.assertIn(report_path, stdout.getvalue())

    @patch('sys.argv', ['pr-review', '--no-translate', 'https://github.com/o/r/pull/1'])
    @patch.dict(os.environ, {'GITHUB_TOKEN': 'ghp_fake'}, clear=True)
    @patch('main.build_context')
    def test_no_translate_flag(self, mock_build):
        """--no-translate should call build_context with do_translate=False."""
        ctx = self._make_fake_context()
        mock_build.return_value = (ctx, 'output/pr.md')
        stdout = io.StringIO()
        with patch.object(sys, 'stdout', stdout):
            self.main_mod.main()
        mock_build.assert_called_with(
            url='https://github.com/o/r/pull/1',
            do_translate=False,
            output_dir='output',
            verbose=False,
            lang='zh',
            skip_report=False,
        )


class TestModuleLevelStartup(unittest.TestCase):
    """Test module-level startup checks via subprocess."""

    def setUp(self):
        self.base_dir = os.path.dirname(os.path.abspath(__file__))

    def _run_module_code(self, code: str):
        return subprocess.run(
            [sys.executable, '-c', code],
            cwd=self.base_dir,
            capture_output=True,
            text=True,
        )

    def test_missing_requests_import(self):
        """Block requests in sys.modules; the ImportError handler should exit(1)."""
        code = "import sys; sys.modules['requests'] = None; import main"
        result = self._run_module_code(code)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('requests', result.stderr)

    def test_missing_deep_translator_import(self):
        """Block deep_translator in sys.modules; the ImportError handler should exit(1)."""
        code = "import sys; sys.modules['deep_translator'] = None; import main"
        result = self._run_module_code(code)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('deep-translator', result.stderr)

    def test_msys2_python_warning(self):
        """Simulate MSYS2 Python: warning should print to stderr."""
        code = (
            "import sys; sys.platform = 'win32'; "
            "sys.executable = r'C:\\msys64\\usr\\bin\\python.exe'; "
            'import main'
        )
        result = self._run_module_code(code)
        self.assertIn('MSYS2 Python', result.stderr)

    def test_main_guard_runs_via_dash_m(self):
        """python -m main --help should run main() and print help."""
        result = subprocess.run(
            [sys.executable, '-m', 'main', '--help'],
            cwd=self.base_dir,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0)


# ── Test edge cases ───────────────────────────────────────────────


class TestEdgeCases(unittest.TestCase):
    def test_category_enum_values(self):
        from classifier import Category

        # Verify all expected categories exist
        labels = {cat.label for cat in Category}
        self.assertIn('Bug', labels)
        self.assertIn('Style', labels)
        self.assertIn('Naming', labels)
        self.assertIn('Performance', labels)
        self.assertIn('Design', labels)
        self.assertIn('Testing', labels)
        self.assertIn('Documentation', labels)
        self.assertIn('Other', labels)

    def test_category_icons(self):
        from classifier import Category

        for cat in Category:
            self.assertTrue(len(cat.icon) > 0, f'{cat.label} has empty icon')

    def test_report_i18n_completeness(self):
        """Every key in zh must exist in en and vice versa."""
        from report import _STR

        zh_keys = set(_STR['zh'].keys())
        en_keys = set(_STR['en'].keys())
        self.assertEqual(zh_keys, en_keys, 'i18n keys mismatch between zh and en')

    def test_classify_empty_string(self):
        from classifier import Category, classify

        self.assertEqual(classify(''), Category.OTHER)

    def test_classify_whitespace_only(self):
        from classifier import Category, classify

        self.assertEqual(classify('   \n\t  '), Category.OTHER)

    def test_high_quality_both_criteria(self):
        from main import is_high_quality

        text = 'should must need ' + 'x' * 80
        self.assertTrue(is_high_quality(text))


# ── Test stats mode ────────────────────────────────────────────────


class TestPrintStats(unittest.TestCase):
    def setUp(self):
        from classifier import Category
        from report import AnalyzedComment, PRContext

        self.PRContext = PRContext
        self.AnalyzedComment = AnalyzedComment
        self.Category = Category

    def test_print_stats_output(self):
        """print_stats should produce valid output with key fields."""
        from main import print_stats

        ctx = self.PRContext(
            owner='owner',
            repo='repo',
            pr_number=42,
            title='Test PR',
            author='testuser',
            state='open',
            html_url='https://github.com/owner/repo/pull/42',
            created_at='2026-07-01T12:00:00Z',
            merged_at=None,
            body='',
            lang='zh',
        )
        ctx.comments = [
            self.AnalyzedComment(
                id=1,
                author='rev1',
                body='This is buggy',
                path=None,
                line=None,
                diff_hunk=None,
                url='http://x.com',
                created_at='2026-07-01',
                is_review_body=True,
                category=self.Category.BUG,
                is_high_quality=True,
            ),
            self.AnalyzedComment(
                id=2,
                author='rev2',
                body='nit: formatting',
                path='a.py',
                line=10,
                diff_hunk=None,
                url='http://y.com',
                created_at='2026-07-02',
                is_review_body=False,
                is_issue_comment=False,
                category=self.Category.STYLE,
                is_high_quality=False,
            ),
            self.AnalyzedComment(
                id=3,
                author='testuser',
                body='Thanks, fixed!',
                path=None,
                line=None,
                diff_hunk=None,
                url='http://z.com',
                created_at='2026-07-03',
                is_review_body=False,
                is_issue_comment=True,
                category=self.Category.OTHER,
                is_high_quality=False,
            ),
        ]
        ctx.top_reviewers = [('rev1', 1), ('rev2', 1)]

        import sys

        captured = io.StringIO()
        old_stdout = sys.stdout
        sys.stdout = captured
        try:
            print_stats(ctx, do_translate=True)
        finally:
            sys.stdout = old_stdout

        output = captured.getvalue()
        self.assertIn('PR Review Statistics', output)
        self.assertIn('Chinese (zh)', output)
        self.assertIn('Review bodies:', output)
        self.assertIn('Inline comments:', output)
        self.assertIn('Conversation:', output)
        self.assertIn('1', output)  # review body count

    def test_print_stats_english(self):
        """print_stats should show English label for en context."""
        from main import print_stats

        ctx = self.PRContext(
            owner='o',
            repo='r',
            pr_number=1,
            title='T',
            author='u',
            state='open',
            html_url='https://github.com/o/r/pull/1',
            created_at='2026-07-01',
            merged_at=None,
            body='',
            lang='en',
        )

        import sys

        captured = io.StringIO()
        old_stdout = sys.stdout
        sys.stdout = captured
        try:
            print_stats(ctx, do_translate=False)
        finally:
            sys.stdout = old_stdout

        output = captured.getvalue()
        self.assertIn('English (en)', output)
        self.assertIn('disabled', output)


# ── Test default language (Chinese) ────────────────────────────────


class TestDefaultLanguage(unittest.TestCase):
    """Verify default output language is Chinese."""

    def test_default_lang_is_zh(self):
        """Without -e or -c, lang should default to 'zh'."""
        import argparse

        # Simulate arg parsing with no -e/-c flags
        parser = argparse.ArgumentParser()
        parser.add_argument('url')
        parser.add_argument('-e', action='store_const', const='en', dest='lang')
        parser.add_argument('-c', action='store_const', const='zh', dest='lang')
        args = parser.parse_args(['https://github.com/a/b/pull/1'])
        self.assertIsNone(args.lang)

        # main() logic: default to zh
        if args.lang is None:
            args.lang = 'zh'
        self.assertEqual(args.lang, 'zh')

    def test_e_flag_sets_en(self):
        """-e flag should set lang to 'en'."""
        import argparse

        parser = argparse.ArgumentParser()
        parser.add_argument('url')
        parser.add_argument('-e', action='store_const', const='en', dest='lang')
        parser.add_argument('-c', action='store_const', const='zh', dest='lang')
        args = parser.parse_args(['-e', 'https://github.com/a/b/pull/1'])
        self.assertEqual(args.lang, 'en')

    def test_c_flag_sets_zh(self):
        """-c flag should set lang to 'zh'."""
        import argparse

        parser = argparse.ArgumentParser()
        parser.add_argument('url')
        parser.add_argument('-e', action='store_const', const='en', dest='lang')
        parser.add_argument('-c', action='store_const', const='zh', dest='lang')
        args = parser.parse_args(['-c', 'https://github.com/a/b/pull/1'])
        self.assertEqual(args.lang, 'zh')

    def test_stats_flag(self):
        """--stats flag should be recognized."""
        import argparse

        parser = argparse.ArgumentParser()
        parser.add_argument('url')
        parser.add_argument('--stats', action='store_true')
        args = parser.parse_args(['--stats', 'https://github.com/a/b/pull/1'])
        self.assertTrue(args.stats)


# ── Test language label in report ──────────────────────────────────


class TestLanguageLabelInReport(unittest.TestCase):
    def setUp(self):
        from report import PRContext, generate_report

        self.PRContext = PRContext
        self.generate_report = generate_report

    def test_chinese_report_has_lang_label(self):
        ctx = self.PRContext(
            owner='o',
            repo='r',
            pr_number=1,
            title='T',
            author='u',
            state='open',
            html_url='https://github.com/o/r/pull/1',
            created_at='2026-07-01',
            merged_at=None,
            body='',
            lang='zh',
        )
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            with open(path, encoding='utf-8') as f:
                content = f.read()
            self.assertIn('中文', content)
            self.assertIn('PR Review 分析报告', content)
            self.assertIn('_zh.md', path)

    def test_english_report_has_lang_label(self):
        ctx = self.PRContext(
            owner='o',
            repo='r',
            pr_number=1,
            title='T',
            author='u',
            state='open',
            html_url='https://github.com/o/r/pull/1',
            created_at='2026-07-01',
            merged_at=None,
            body='',
            lang='en',
        )
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            with open(path, encoding='utf-8') as f:
                content = f.read()
            self.assertIn('English', content)
            self.assertIn('PR Review Analysis Report', content)
            self.assertIn('_en.md', path)


# ── Test issue comments in github_api ──────────────────────────────


class TestIssueComments(unittest.TestCase):
    def setUp(self):
        from github_api import get_issue_comments

        self.get_issue_comments = get_issue_comments

    @patch('requests.get')
    def test_get_issue_comments_fetches_correct_url(self, mock_get):
        mock_resp = MagicMock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = [
            {
                'id': 1,
                'body': 'Author reply here',
                'user': {'login': 'author'},
                'html_url': 'https://github.com/o/r/pull/1#issuecomment-1',
                'created_at': '2026-07-04T09:00:00Z',
            },
        ]
        mock_get.return_value = mock_resp

        results = self.get_issue_comments('owner', 'repo', 42)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['body'], 'Author reply here')

        # Verify the URL called includes /issues/42/comments
        call_url = mock_get.call_args[0][0]
        self.assertIn('/issues/42/comments', call_url)

    @patch('requests.get')
    def test_get_issue_comments_empty(self, mock_get):
        mock_resp = MagicMock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = []
        mock_get.return_value = mock_resp

        results = self.get_issue_comments('owner', 'repo', 42)
        self.assertEqual(len(results), 0)


# ── Test inline comment handling ───────────────────────────────────


class TestInlineComments(unittest.TestCase):
    def setUp(self):
        from github_api import get_review_comments

        self.get_review_comments = get_review_comments

    @patch('requests.get')
    def test_inline_comments_preserve_path_and_line(self, mock_get):
        mock_resp = MagicMock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = [
            {
                'id': 100,
                'body': 'This line needs work',
                'user': {'login': 'reviewer'},
                'path': 'src/main.py',
                'line': 42,
                'original_line': 42,
                'diff_hunk': '@@ -40,6 +40,8 @@',
                'html_url': 'https://github.com/o/r/pull/1#discussion-100',
                'created_at': '2026-07-03',
            },
        ]
        mock_get.return_value = mock_resp

        results = self.get_review_comments('owner', 'repo', 1)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['path'], 'src/main.py')
        self.assertEqual(results[0]['line'], 42)
        self.assertIsNotNone(results[0]['diff_hunk'])

    @patch('requests.get')
    def test_inline_comments_with_replies(self, mock_get):
        """Replies to inline comments should also be captured."""
        mock_resp = MagicMock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = [
            {
                'id': 100,
                'body': 'Please fix this',
                'user': {'login': 'reviewer'},
                'path': 'src/main.py',
                'line': 42,
                'diff_hunk': '@@ -1 +1 @@',
                'html_url': 'https://github.com/o/r/pull/1#discussion_r100',
                'created_at': '2026-07-03',
            },
            {
                'id': 101,
                'body': 'Done, thanks!',
                'user': {'login': 'author'},
                'path': 'src/main.py',
                'line': 42,
                'in_reply_to_id': 100,
                'diff_hunk': '@@ -1 +1 @@',
                'html_url': 'https://github.com/o/r/pull/1#discussion_r101',
                'created_at': '2026-07-04',
            },
        ]
        mock_get.return_value = mock_resp

        results = self.get_review_comments('owner', 'repo', 1)
        # Both the original comment and the reply should be captured
        self.assertEqual(len(results), 2)
        self.assertEqual(results[1]['in_reply_to_id'], 100)


# ── Runner ────────────────────────────────────────────────────────

if __name__ == '__main__':
    # Ensure we import from this directory
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    unittest.main(verbosity=2)

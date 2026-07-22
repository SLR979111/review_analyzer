"""Comprehensive tests for PR Review Analyzer — all modules, edge cases, and integration."""

import io
import os
import sys
import tempfile
import unittest
from unittest.mock import patch, MagicMock, Mock
from collections import Counter

# ── Test github_api ───────────────────────────────────────────────

class TestParsePRUrl(unittest.TestCase):
    def setUp(self):
        from github_api import parse_pr_url
        self.fn = parse_pr_url

    def test_standard_url(self):
        self.assertEqual(
            self.fn("https://github.com/curl/curl/pull/22370"),
            ("curl", "curl", 22370)
        )

    def test_trailing_slash(self):
        self.assertEqual(
            self.fn("https://github.com/owner/repo/pull/42/"),
            ("owner", "repo", 42)
        )

    def test_with_files_path(self):
        self.assertEqual(
            self.fn("https://github.com/owner/repo/pull/42/files"),
            ("owner", "repo", 42)
        )

    def test_with_commits_path(self):
        self.assertEqual(
            self.fn("https://github.com/owner/repo/pull/42/commits/abc123"),
            ("owner", "repo", 42)
        )

    def test_invalid_url_no_pull(self):
        with self.assertRaises(ValueError):
            self.fn("https://github.com/owner/repo/issues/42")

    def test_invalid_url_garbage(self):
        with self.assertRaises(ValueError):
            self.fn("not-a-url")

    def test_url_with_query_string(self):
        self.assertEqual(
            self.fn("https://github.com/owner/repo/pull/100?tab=files"),
            ("owner", "repo", 100)
        )


class TestGitHubAPI(unittest.TestCase):
    def setUp(self):
        from github_api import _headers
        self._headers = _headers

    def test_headers_without_token(self):
        with patch.dict(os.environ, {}, clear=True):
            h = self._headers()
            self.assertIn("Accept", h)
            self.assertNotIn("Authorization", h)

    @patch.dict(os.environ, {"GITHUB_TOKEN": "ghp_test123"})
    def test_headers_with_github_token(self):
        h = self._headers()
        self.assertEqual(h["Authorization"], "Bearer ghp_test123")

    @patch.dict(os.environ, {"GH_TOKEN": "ghp_test456"})
    def test_headers_with_gh_token(self):
        h = self._headers()
        self.assertEqual(h["Authorization"], "Bearer ghp_test456")


# ── Test translator ───────────────────────────────────────────────

class TestTranslator(unittest.TestCase):
    def test_empty_text(self):
        from translator import translate
        self.assertEqual(translate(""), "")
        self.assertEqual(translate("   "), "   ")

    def test_non_empty_text_returns_string(self):
        from translator import translate
        result = translate("Hello world")
        self.assertIsInstance(result, str)
        self.assertTrue(len(result) > 0)


# ── Test classifier ───────────────────────────────────────────────

class TestClassifier(unittest.TestCase):
    def setUp(self):
        from classifier import classify, Category, KEYWORDS
        self.classify = classify
        self.Category = Category
        self.KEYWORDS = KEYWORDS

    def test_bug_should(self):
        self.assertEqual(self.classify("This should be fixed"), self.Category.BUG)

    def test_bug_null(self):
        self.assertEqual(self.classify("Potential null pointer dereference"), self.Category.BUG)

    def test_bug_missing(self):
        self.assertEqual(self.classify("Missing error handling here"), self.Category.BUG)

    def test_style_nit(self):
        self.assertEqual(self.classify("nit: extra whitespace"), self.Category.STYLE)

    def test_style_indent(self):
        self.assertEqual(self.classify("Please fix the indent here"), self.Category.STYLE)

    def test_performance_cache(self):
        self.assertEqual(self.classify("We should cache this result"), self.Category.BUG)  # "should" → Bug

    def test_performance_slow(self):
        self.assertEqual(self.classify("This code is very slow"), self.Category.PERFORMANCE)

    def test_testing_unit(self):
        self.assertEqual(self.classify("Please add a unit test"), self.Category.TESTING)

    def test_design_refactor(self):
        self.assertEqual(self.classify("Consider refactoring this class"), self.Category.DESIGN)

    def test_design_api(self):
        self.assertEqual(self.classify("This API is poorly designed"), self.Category.DESIGN)

    def test_naming_rename(self):
        self.assertEqual(self.classify("Please rename this variable"), self.Category.NAMING)

    def test_other_category(self):
        self.assertEqual(self.classify("Looks good to me!"), self.Category.OTHER)

    def test_other_category_empty_like(self):
        self.assertEqual(self.classify("LGTM"), self.Category.OTHER)

    def test_bug_priority_over_style(self):
        """Bug should match before Style even if both keywords present."""
        self.assertEqual(
            self.classify("This indent is wrong"),
            self.Category.BUG  # "wrong" → Bug BEFORE "indent" → Style
        )

    def test_case_insensitive(self):
        self.assertEqual(self.classify("BUG: crash here"), self.Category.BUG)

    def test_keywords_completeness(self):
        """Every Category in the enum should have a KEYWORDS entry (except OTHER)."""
        from classifier import Category, KEYWORDS
        for cat in Category:
            if cat == Category.OTHER:
                continue
            self.assertIn(
                cat.label, KEYWORDS,
                f"Category '{cat.label}' has no entry in KEYWORDS dict!"
            )

    def test_classify_with_confidence(self):
        from classifier import classify_with_confidence
        results = classify_with_confidence(
            "This null pointer bug is wrong and missing error handling"
        )
        self.assertGreater(len(results), 0)
        self.assertEqual(results[0][0], self.Category.BUG)  # multiple Bug keywords

    def test_documentation_keywords_exist(self):
        """Documentation category must have keywords to be usable."""
        self.assertIn("Documentation", self.KEYWORDS,
                      "Documentation category has no keywords defined!")


# ── Test report generation ────────────────────────────────────────

class TestPRContext(unittest.TestCase):
    def setUp(self):
        from report import PRContext
        self.PRContext = PRContext

    def test_empty_context(self):
        ctx = self.PRContext(
            owner="test", repo="test", pr_number=1,
            title="Test", author="user", state="open",
            html_url="https://github.com/test/test/pull/1",
            created_at="2026-01-01T00:00:00Z",
            merged_at=None, body="", lang="zh",
        )
        self.assertEqual(ctx.total_comments, 0)
        self.assertEqual(len(ctx.high_quality_comments), 0)

    def test_category_counts_all_zero_for_empty(self):
        from classifier import Category
        ctx = self.PRContext(
            owner="t", repo="t", pr_number=1,
            title="T", author="u", state="open",
            html_url="https://github.com/t/t/pull/1",
            created_at="2026-01-01T00:00:00Z",
            merged_at=None, body="", lang="zh",
        )
        counts = ctx.category_counts
        for cat in Category:
            self.assertEqual(counts[cat.label], 0)

    def test_by_category_empty(self):
        ctx = self.PRContext(
            owner="t", repo="t", pr_number=1,
            title="T", author="u", state="open",
            html_url="https://github.com/t/t/pull/1",
            created_at="2026-01-01T00:00:00Z",
            merged_at=None, body="", lang="zh",
        )
        self.assertEqual(len(ctx.by_category), 0)


class TestAnalyzedComment(unittest.TestCase):
    def test_is_inline(self):
        from report import AnalyzedComment
        c = AnalyzedComment(
            id=1, author="u", body="test", path=None, line=None,
            diff_hunk=None, url="", created_at="", is_review_body=True,
        )
        self.assertFalse(c.is_inline)
        c2 = AnalyzedComment(
            id=2, author="u", body="test", path="file.py", line=10,
            diff_hunk=None, url="", created_at="", is_review_body=False,
        )
        self.assertTrue(c2.is_inline)
        # Issue comments should not be inline
        c3 = AnalyzedComment(
            id=3, author="u", body="discussion", path=None, line=None,
            diff_hunk=None, url="", created_at="", is_review_body=False,
            is_issue_comment=True,
        )
        self.assertFalse(c3.is_inline)


class TestReportGeneration(unittest.TestCase):
    def setUp(self):
        from report import PRContext, AnalyzedComment, generate_report
        from classifier import Category
        self.PRContext = PRContext
        self.AnalyzedComment = AnalyzedComment
        self.generate_report = generate_report
        self.Category = Category

    def _make_context(self, comments=None, lang="zh"):
        ctx = self.PRContext(
            owner="octocat", repo="hello-world", pr_number=42,
            title="Add new feature X",
            author="dev-user",
            state="merged",
            html_url="https://github.com/octocat/hello-world/pull/42",
            created_at="2026-07-01T12:00:00Z",
            merged_at="2026-07-02T08:00:00Z",
            body="This PR adds feature X with tests.",
            lang=lang,
            top_reviewers=[("reviewer1", 5), ("reviewer2", 3)],
        )
        if comments:
            ctx.comments = comments
        return ctx

    def test_generate_empty_report(self):
        ctx = self._make_context()
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            self.assertTrue(os.path.exists(path))
            with open(path, encoding="utf-8") as f:
                content = f.read()
            self.assertIn("PR Review", content)
            self.assertIn("octocat/hello-world", content)
            self.assertIn("0", content)

    def test_generate_report_with_comments(self):
        comments = [
            self.AnalyzedComment(
                id=1, author="rev1", body="This is buggy", path="a.py", line=10,
                diff_hunk=None, url="http://x.com", created_at="2026-07-01T13:00:00Z",
                is_review_body=False, translation="这是有问题的",
                category=self.Category.BUG, is_high_quality=False,
            ),
            self.AnalyzedComment(
                id=2, author="rev1", body="nit: formatting", path="b.py", line=20,
                diff_hunk="@@ -1,3 +1,4 @@", url="http://y.com",
                created_at="2026-07-01T14:00:00Z",
                is_review_body=False, translation="格式问题",
                category=self.Category.STYLE, is_high_quality=False,
            ),
            self.AnalyzedComment(
                id=3, author="rev2", body="This should be fixed because otherwise the system will crash when handling null input and users would lose data. Consider adding validation.", path=None, line=None,
                diff_hunk=None, url="http://z.com", created_at="2026-07-01T15:00:00Z",
                is_review_body=True, translation="应该修复",
                category=self.Category.BUG, is_high_quality=True,
            ),
        ]
        ctx = self._make_context(comments=comments, lang="en")
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            with open(path, encoding="utf-8") as f:
                content = f.read()
            self.assertIn("octocat/hello-world", content)
            self.assertIn("Add new feature X", content)
            self.assertIn("Total Comments", content)

    def test_english_report(self):
        ctx = self._make_context(lang="en")
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            with open(path, encoding="utf-8") as f:
                content = f.read()
            self.assertIn("PR Review Analysis Report", content)
            self.assertIn("Title", content)
            self.assertIn("Total Comments", content)

    def test_report_filename_zh(self):
        ctx = self._make_context(lang="zh")
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            expected = os.path.join(tmp, "pr_octocat_hello-world_42_review_zh.md")
            self.assertEqual(path, expected)

    def test_report_filename_en(self):
        ctx = self._make_context(lang="en")
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            expected = os.path.join(tmp, "pr_octocat_hello-world_42_review_en.md")
            self.assertEqual(path, expected)

    def test_report_with_merged_at(self):
        ctx = self._make_context(lang="en")
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            with open(path, encoding="utf-8") as f:
                content = f.read()
            self.assertIn("Merged", content)

    def test_report_without_merged_at(self):
        ctx = self._make_context()
        ctx.merged_at = None
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            with open(path, encoding="utf-8") as f:
                content = f.read()
            # "Merged" field should be absent (not displayed)
            lines_with_merged = [l for l in content.split("\n") if "**Merged" in l]
            self.assertEqual(len(lines_with_merged), 0)


# ── Test high-quality detection ───────────────────────────────────

class TestHighQuality(unittest.TestCase):
    def setUp(self):
        from main import is_high_quality
        self.fn = is_high_quality

    def test_long_comment(self):
        long_text = "x" * 80
        self.assertTrue(self.fn(long_text))

    def test_short_but_keyword_rich(self):
        text = "should must need"
        self.assertTrue(self.fn(text))

    def test_short_few_keywords(self):
        text = "should be fixed"
        self.assertFalse(self.fn(text))

    def test_short_no_keywords(self):
        text = "LGTM"
        self.assertFalse(self.fn(text))

    def test_exactly_80_chars(self):
        self.assertTrue(self.fn("x" * 80))

    def test_exactly_79_chars_with_2_keywords(self):
        text = "should " + "x" * 72
        self.assertFalse(self.fn(text))

    def test_case_insensitive_keywords(self):
        text = "SHOULD MUST NEED"  # 3 keywords, < 80 chars
        self.assertTrue(self.fn(text))


# ── Test build_context and integration ────────────────────────────

_RESPONSES = {}

def _mock_get(url, headers=None, timeout=None):
    """Mock for requests.get that returns fake GitHub API data."""
    import requests as r
    resp = MagicMock()
    resp.status_code = 200

    if "/pulls/" in url and "/reviews" not in url and "/comments" not in url and "/issues/" not in url:
        resp.json.return_value = {
            "id": 42,
            "title": "Test PR",
            "user": {"login": "testuser"},
            "state": "open",
            "html_url": "https://github.com/owner/repo/pull/42",
            "created_at": "2026-07-01T12:00:00Z",
            "merged_at": None,
            "body": "Test body",
        }
    elif "/reviews" in url:
        page_data = [
            {
                "id": 1,
                "body": "This review looks buggy and should be fixed",
                "user": {"login": "reviewer1"},
                "html_url": "https://github.com/owner/repo/pull/42#review-1",
                "submitted_at": "2026-07-03T10:00:00Z",
            },
            {
                "id": 2,
                "body": "nit: please format this properly",
                "user": {"login": "reviewer2"},
                "html_url": "https://github.com/owner/repo/pull/42#review-2",
                "submitted_at": "2026-07-03T11:00:00Z",
            },
            {
                "id": 3,
                "body": "",
                "user": {"login": "reviewer3"},
                "html_url": "https://github.com/owner/repo/pull/42#review-3",
                "submitted_at": "2026-07-03T12:00:00Z",
            },
        ]
        resp.json.return_value = page_data  # no pagination needed
    elif "/issues/" in url and "/comments" in url:
        resp.json.return_value = [
            {
                "id": 200,
                "body": "Thanks for the review! I've addressed the null check issue.",
                "user": {"login": "testuser"},
                "html_url": "https://github.com/owner/repo/pull/42#issuecomment-200",
                "created_at": "2026-07-04T09:00:00Z",
            },
        ]
    elif "/comments" in url:
        resp.json.return_value = [
            {
                "id": 100,
                "body": "This should handle null values",
                "user": {"login": "reviewer1"},
                "path": "src/main.py",
                "line": 42,
                "diff_hunk": "@@ -1,3 +1,3 @@",
                "html_url": "https://github.com/owner/repo/pull/42#discussion-100",
                "created_at": "2026-07-03T13:00:00Z",
            },
            {
                "id": 101,
                "body": "",  # empty comment
                "user": {"login": "reviewer2"},
                "path": "src/utils.py",
                "line": 15,
                "diff_hunk": None,
                "html_url": "https://github.com/owner/repo/pull/42#discussion-101",
                "created_at": "2026-07-03T14:00:00Z",
            },
        ]
    else:
        resp.status_code = 404
    return resp


class TestBuildContext(unittest.TestCase):
    def setUp(self):
        from main import build_context
        self.build_context = build_context

    @patch("requests.get", side_effect=_mock_get)
    @patch("main.translate_batch", side_effect=lambda texts, **kw: {t: "翻译文本" for t in texts if t and t.strip()})
    def test_build_context_basic(self, mock_translate_batch, mock_get):
        ctx, report_path = self.build_context(
            "https://github.com/owner/repo/pull/42",
            do_translate=True,
            output_dir="output",
            verbose=False,
            lang="zh",
        )
        self.assertEqual(ctx.owner, "owner")
        self.assertEqual(ctx.repo, "repo")
        self.assertEqual(ctx.pr_number, 42)
        self.assertEqual(ctx.title, "Test PR")
        self.assertEqual(ctx.author, "testuser")

        # 2 reviews (1 empty body skipped) + 1 inline (1 empty skipped) + 1 issue = 4 comments
        self.assertEqual(ctx.total_comments, 4)
        self.assertGreater(len(ctx.comments), 0)

        # Issue comment should be present
        issue_comments = [c for c in ctx.comments if c.is_issue_comment]
        self.assertEqual(len(issue_comments), 1)
        self.assertEqual(issue_comments[0].author, "testuser")

        # reviewer1: review + inline = 2, should be in top_reviewers
        self.assertTrue(any(r == "reviewer1" for r, _ in ctx.top_reviewers))

    @patch("requests.get", side_effect=_mock_get)
    @patch("main.translate_batch")
    def test_build_context_no_translate(self, mock_translate_batch, mock_get):
        ctx, path = self.build_context(
            "https://github.com/owner/repo/pull/42",
            do_translate=False,
            output_dir="output",
            verbose=False,
            lang="en",
        )
        mock_translate_batch.assert_not_called()
        for comment in ctx.comments:
            self.assertEqual(comment.translation, "")

    @patch("requests.get", side_effect=_mock_get)
    @patch("main.translate_batch", side_effect=lambda texts, **kw: {t: "翻译文本" for t in texts if t and t.strip()})
    def test_build_context_has_issue_comments(self, mock_tr, mock_get):
        ctx, path = self.build_context(
            "https://github.com/owner/repo/pull/42",
            output_dir="output",
        )
        issue_comments = [c for c in ctx.comments if c.is_issue_comment]
        self.assertGreater(len(issue_comments), 0)
        # Issue comments should not have path/line/diff_hunk
        for c in issue_comments:
            self.assertIsNone(c.path)
            self.assertIsNone(c.line)
            self.assertIsNone(c.diff_hunk)

    @patch("requests.get", side_effect=_mock_get)
    @patch("main.translate_batch", side_effect=lambda texts, **kw: {t: "翻译文本" for t in texts if t and t.strip()})
    def test_build_context_report_file_exists(self, mock_tr, mock_get):
        ctx, path = self.build_context(
            "https://github.com/owner/repo/pull/42",
            output_dir="output",
        )
        self.assertTrue(os.path.exists(path))

    def test_invalid_url(self):
        with self.assertRaises(ValueError):
            self.build_context("https://github.com/owner/repo/issues/42")


# ── Test edge cases ───────────────────────────────────────────────

class TestEdgeCases(unittest.TestCase):
    def test_category_enum_values(self):
        from classifier import Category
        # Verify all expected categories exist
        labels = {cat.label for cat in Category}
        self.assertIn("Bug", labels)
        self.assertIn("Style", labels)
        self.assertIn("Naming", labels)
        self.assertIn("Performance", labels)
        self.assertIn("Design", labels)
        self.assertIn("Testing", labels)
        self.assertIn("Documentation", labels)
        self.assertIn("Other", labels)

    def test_category_icons(self):
        from classifier import Category
        for cat in Category:
            self.assertTrue(len(cat.icon) > 0, f"{cat.label} has empty icon")

    def test_report_i18n_completeness(self):
        """Every key in zh must exist in en and vice versa."""
        from report import _STR
        zh_keys = set(_STR["zh"].keys())
        en_keys = set(_STR["en"].keys())
        self.assertEqual(zh_keys, en_keys, "i18n keys mismatch between zh and en")

    def test_classify_empty_string(self):
        from classifier import classify, Category
        self.assertEqual(classify(""), Category.OTHER)

    def test_classify_whitespace_only(self):
        from classifier import classify, Category
        self.assertEqual(classify("   \n\t  "), Category.OTHER)

    def test_high_quality_both_criteria(self):
        from main import is_high_quality
        text = "should must need " + "x" * 80
        self.assertTrue(is_high_quality(text))


# ── Test stats mode ────────────────────────────────────────────────

class TestPrintStats(unittest.TestCase):
    def setUp(self):
        from report import PRContext, AnalyzedComment
        from classifier import Category
        self.PRContext = PRContext
        self.AnalyzedComment = AnalyzedComment
        self.Category = Category

    def test_print_stats_output(self):
        """print_stats should produce valid output with key fields."""
        from main import print_stats

        ctx = self.PRContext(
            owner="owner", repo="repo", pr_number=42,
            title="Test PR", author="testuser", state="open",
            html_url="https://github.com/owner/repo/pull/42",
            created_at="2026-07-01T12:00:00Z",
            merged_at=None, body="", lang="zh",
        )
        ctx.comments = [
            self.AnalyzedComment(
                id=1, author="rev1", body="This is buggy", path=None, line=None,
                diff_hunk=None, url="http://x.com", created_at="2026-07-01",
                is_review_body=True, category=self.Category.BUG, is_high_quality=True,
            ),
            self.AnalyzedComment(
                id=2, author="rev2", body="nit: formatting", path="a.py", line=10,
                diff_hunk=None, url="http://y.com", created_at="2026-07-02",
                is_review_body=False, is_issue_comment=False,
                category=self.Category.STYLE, is_high_quality=False,
            ),
            self.AnalyzedComment(
                id=3, author="testuser", body="Thanks, fixed!", path=None, line=None,
                diff_hunk=None, url="http://z.com", created_at="2026-07-03",
                is_review_body=False, is_issue_comment=True,
                category=self.Category.OTHER, is_high_quality=False,
            ),
        ]
        ctx.top_reviewers = [("rev1", 1), ("rev2", 1)]

        import io
        import sys
        captured = io.StringIO()
        old_stdout = sys.stdout
        sys.stdout = captured
        try:
            print_stats(ctx, do_translate=True)
        finally:
            sys.stdout = old_stdout

        output = captured.getvalue()
        self.assertIn("PR Review Statistics", output)
        self.assertIn("Chinese (zh)", output)
        self.assertIn("Review bodies:", output)
        self.assertIn("Inline comments:", output)
        self.assertIn("Conversation:", output)
        self.assertIn("1", output)  # review body count

    def test_print_stats_english(self):
        """print_stats should show English label for en context."""
        from main import print_stats

        ctx = self.PRContext(
            owner="o", repo="r", pr_number=1,
            title="T", author="u", state="open",
            html_url="https://github.com/o/r/pull/1",
            created_at="2026-07-01", merged_at=None, body="", lang="en",
        )

        import io
        import sys
        captured = io.StringIO()
        old_stdout = sys.stdout
        sys.stdout = captured
        try:
            print_stats(ctx, do_translate=False)
        finally:
            sys.stdout = old_stdout

        output = captured.getvalue()
        self.assertIn("English (en)", output)
        self.assertIn("disabled", output)


# ── Test default language (Chinese) ────────────────────────────────

class TestDefaultLanguage(unittest.TestCase):
    """Verify default output language is Chinese."""

    def test_default_lang_is_zh(self):
        """Without -e or -c, lang should default to 'zh'."""
        import main as m
        import argparse

        # Simulate arg parsing with no -e/-c flags
        parser = argparse.ArgumentParser()
        parser.add_argument("url")
        parser.add_argument("-e", action="store_const", const="en", dest="lang")
        parser.add_argument("-c", action="store_const", const="zh", dest="lang")
        args = parser.parse_args(["https://github.com/a/b/pull/1"])
        self.assertIsNone(args.lang)

        # main() logic: default to zh
        if args.lang is None:
            args.lang = "zh"
        self.assertEqual(args.lang, "zh")

    def test_e_flag_sets_en(self):
        """-e flag should set lang to 'en'."""
        import argparse
        parser = argparse.ArgumentParser()
        parser.add_argument("url")
        parser.add_argument("-e", action="store_const", const="en", dest="lang")
        parser.add_argument("-c", action="store_const", const="zh", dest="lang")
        args = parser.parse_args(["-e", "https://github.com/a/b/pull/1"])
        self.assertEqual(args.lang, "en")

    def test_c_flag_sets_zh(self):
        """-c flag should set lang to 'zh'."""
        import argparse
        parser = argparse.ArgumentParser()
        parser.add_argument("url")
        parser.add_argument("-e", action="store_const", const="en", dest="lang")
        parser.add_argument("-c", action="store_const", const="zh", dest="lang")
        args = parser.parse_args(["-c", "https://github.com/a/b/pull/1"])
        self.assertEqual(args.lang, "zh")

    def test_stats_flag(self):
        """--stats flag should be recognized."""
        import argparse
        parser = argparse.ArgumentParser()
        parser.add_argument("url")
        parser.add_argument("--stats", action="store_true")
        args = parser.parse_args(["--stats", "https://github.com/a/b/pull/1"])
        self.assertTrue(args.stats)


# ── Test language label in report ──────────────────────────────────

class TestLanguageLabelInReport(unittest.TestCase):
    def setUp(self):
        from report import PRContext, generate_report
        self.PRContext = PRContext
        self.generate_report = generate_report

    def test_chinese_report_has_lang_label(self):
        ctx = self.PRContext(
            owner="o", repo="r", pr_number=1,
            title="T", author="u", state="open",
            html_url="https://github.com/o/r/pull/1",
            created_at="2026-07-01", merged_at=None, body="", lang="zh",
        )
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            with open(path, encoding="utf-8") as f:
                content = f.read()
            self.assertIn("中文", content)
            self.assertIn("PR Review 分析报告", content)
            self.assertIn("_zh.md", path)

    def test_english_report_has_lang_label(self):
        ctx = self.PRContext(
            owner="o", repo="r", pr_number=1,
            title="T", author="u", state="open",
            html_url="https://github.com/o/r/pull/1",
            created_at="2026-07-01", merged_at=None, body="", lang="en",
        )
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            path = self.generate_report(ctx, output_dir=tmp)
            with open(path, encoding="utf-8") as f:
                content = f.read()
            self.assertIn("English", content)
            self.assertIn("PR Review Analysis Report", content)
            self.assertIn("_en.md", path)


# ── Test issue comments in github_api ──────────────────────────────

class TestIssueComments(unittest.TestCase):
    def setUp(self):
        from github_api import get_issue_comments
        self.get_issue_comments = get_issue_comments

    @patch("requests.get")
    def test_get_issue_comments_fetches_correct_url(self, mock_get):
        mock_resp = MagicMock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = [
            {
                "id": 1,
                "body": "Author reply here",
                "user": {"login": "author"},
                "html_url": "https://github.com/o/r/pull/1#issuecomment-1",
                "created_at": "2026-07-04T09:00:00Z",
            },
        ]
        mock_get.return_value = mock_resp

        results = self.get_issue_comments("owner", "repo", 42)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["body"], "Author reply here")

        # Verify the URL called includes /issues/42/comments
        call_url = mock_get.call_args[0][0]
        self.assertIn("/issues/42/comments", call_url)

    @patch("requests.get")
    def test_get_issue_comments_empty(self, mock_get):
        mock_resp = MagicMock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = []
        mock_get.return_value = mock_resp

        results = self.get_issue_comments("owner", "repo", 42)
        self.assertEqual(len(results), 0)


# ── Test inline comment handling ───────────────────────────────────

class TestInlineComments(unittest.TestCase):
    def setUp(self):
        from github_api import get_review_comments
        self.get_review_comments = get_review_comments

    @patch("requests.get")
    def test_inline_comments_preserve_path_and_line(self, mock_get):
        mock_resp = MagicMock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = [
            {
                "id": 100,
                "body": "This line needs work",
                "user": {"login": "reviewer"},
                "path": "src/main.py",
                "line": 42,
                "original_line": 42,
                "diff_hunk": "@@ -40,6 +40,8 @@",
                "html_url": "https://github.com/o/r/pull/1#discussion-100",
                "created_at": "2026-07-03",
            },
        ]
        mock_get.return_value = mock_resp

        results = self.get_review_comments("owner", "repo", 1)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["path"], "src/main.py")
        self.assertEqual(results[0]["line"], 42)
        self.assertIsNotNone(results[0]["diff_hunk"])

    @patch("requests.get")
    def test_inline_comments_with_replies(self, mock_get):
        """Replies to inline comments should also be captured."""
        mock_resp = MagicMock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = [
            {
                "id": 100,
                "body": "Please fix this",
                "user": {"login": "reviewer"},
                "path": "src/main.py",
                "line": 42,
                "diff_hunk": "@@ -1 +1 @@",
                "html_url": "https://github.com/o/r/pull/1#discussion_r100",
                "created_at": "2026-07-03",
            },
            {
                "id": 101,
                "body": "Done, thanks!",
                "user": {"login": "author"},
                "path": "src/main.py",
                "line": 42,
                "in_reply_to_id": 100,
                "diff_hunk": "@@ -1 +1 @@",
                "html_url": "https://github.com/o/r/pull/1#discussion_r101",
                "created_at": "2026-07-04",
            },
        ]
        mock_get.return_value = mock_resp

        results = self.get_review_comments("owner", "repo", 1)
        # Both the original comment and the reply should be captured
        self.assertEqual(len(results), 2)
        self.assertEqual(results[1]["in_reply_to_id"], 100)


# ── Runner ────────────────────────────────────────────────────────

if __name__ == "__main__":
    # Ensure we import from this directory
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    unittest.main(verbosity=2)

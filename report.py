"""Generate Markdown report from analyzed PR data."""

import os
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import datetime

from classifier import KEYWORDS, Category


@dataclass
class AnalyzedComment:
    """A single comment with its translation and classification."""

    id: int
    author: str
    body: str
    path: str | None
    line: int | None
    diff_hunk: str | None
    url: str
    created_at: str
    is_review_body: bool = False
    is_issue_comment: bool = False
    translation: str = ''
    category: Category = Category.OTHER
    is_high_quality: bool = False

    @property
    def is_inline(self) -> bool:
        return not self.is_review_body and not self.is_issue_comment


@dataclass
class PRContext:
    """Aggregated PR data."""

    owner: str
    repo: str
    pr_number: int
    title: str
    author: str
    state: str
    html_url: str
    created_at: str
    merged_at: str | None
    body: str | None
    comments: list[AnalyzedComment] = field(default_factory=list)
    top_reviewers: list[tuple[str, int]] = field(default_factory=list)
    lang: str = 'zh'

    @property
    def total_comments(self) -> int:
        return len(self.comments)

    @property
    def category_counts(self) -> dict[str, int]:
        c = Counter(comment.category.label for comment in self.comments)
        for cat in Category:
            if cat.label not in c:
                c[cat.label] = 0
        return dict(c)

    @property
    def by_category(self) -> dict[str, list[AnalyzedComment]]:
        grouped: dict[str, list[AnalyzedComment]] = defaultdict(list)
        for comment in self.comments:
            grouped[comment.category.label].append(comment)
        return dict(sorted(grouped.items()))

    @property
    def high_quality_comments(self) -> list[AnalyzedComment]:
        return [c for c in self.comments if c.is_high_quality]


# ── i18n ─────────────────────────────────────────────────────────

_STR = {
    'zh': {
        'report_title': 'PR Review 分析报告',
        'lang_label': '中文',
        'generated': '生成时间',
        'pr_overview': 'PR 概览',
        'title': '标题',
        'author': '作者',
        'state': '状态',
        'created': '创建时间',
        'merged': '合并时间',
        'total_comments': '评论总数',
        'high_quality': '高质量评论',
        'description': 'PR 描述',
        'statistics': '评论统计',
        'category': '类别',
        'count': '数量',
        'percentage': '占比',
        'distribution': '分布',
        'comments_by_cat': '按类别分类的评论',
        'comments': '条评论',
        'reviewer_stats': '评论者统计',
        'reviewer': '评论者',
        'total': '总计',
        'review_url': 'Review URL',
        'comment_url': 'Comment URL',
        'file': '文件',
        'line': '行',
        'posted': '发布时间',
        'original_en': '英文原文',
        'translation_zh': '中文翻译',
        'diff_context': 'Diff 上下文',
        'high_quality_badge': '★ 高质量评论',
        'classification_criteria': '分类标准',
        'keyword_table_header': '| 类别 | 关键词 |',
        'how_to_modify': '如何修改分类标准',
        'modify_desc': (
            '编辑 `classifier.py` 中的 `KEYWORDS` 字典，添加或删除关键词即可。'
            '每个类别按优先级顺序检查，首个匹配的类别生效。'
        ),
        'footer': '报告由 PR Review Analyzer 生成',
        'no_comments': '无评论',
        'top_reviewers_title': '活跃评论者（2+ 条评论）',
        'issue_comment': 'PR 对话评论',
        'review_body': 'Review 正文',
        'inline_comment': '行内评论',
        'comment_type': '类型',
    },
    'en': {
        'report_title': 'PR Review Analysis Report',
        'lang_label': 'English',
        'generated': 'Generated',
        'pr_overview': 'PR Overview',
        'title': 'Title',
        'author': 'Author',
        'state': 'State',
        'created': 'Created',
        'merged': 'Merged',
        'total_comments': 'Total Comments',
        'high_quality': 'High-Quality',
        'description': 'Description',
        'statistics': 'Comment Statistics',
        'category': 'Category',
        'count': 'Count',
        'percentage': 'Percentage',
        'distribution': 'Distribution',
        'comments_by_cat': 'Review Comments by Category',
        'comments': 'comments',
        'reviewer_stats': 'Reviewer Statistics',
        'reviewer': 'Reviewer',
        'total': 'Total',
        'review_url': 'Review URL',
        'comment_url': 'Comment URL',
        'file': 'File',
        'line': 'Line',
        'posted': 'Posted',
        'original_en': 'Original (English)',
        'translation_zh': 'Chinese Translation',
        'diff_context': 'Diff Context',
        'high_quality_badge': '★ High-Quality',
        'classification_criteria': 'Classification Criteria',
        'keyword_table_header': '| Category | Keywords |',
        'how_to_modify': 'How to Modify Classification',
        'modify_desc': (
            'Edit the `KEYWORDS` dict in `classifier.py` to add or remove keywords. '
            'Categories are checked in priority order; the first match wins.'
        ),
        'footer': 'Report generated by PR Review Analyzer',
        'no_comments': 'No comments',
        'top_reviewers_title': 'Top Reviewers (2+ comments)',
        'issue_comment': 'PR Conversation',
        'review_body': 'Review Body',
        'inline_comment': 'Inline Comment',
        'comment_type': 'Type',
    },
}


def _t(lang: str, key: str) -> str:
    return _STR.get(lang, _STR['zh']).get(key, key)


# ── report generation ────────────────────────────────────────────


def generate_report(pr: PRContext, output_dir: str = 'output') -> str:
    """Generate a complete Markdown report and write it to disk.

    Returns the file path of the generated report.
    """
    os.makedirs(output_dir, exist_ok=True)

    lang = pr.lang
    filename = f'pr_{pr.owner}_{pr.repo}_{pr.pr_number}_review_{lang}.md'
    filepath = os.path.join(output_dir, filename)

    lines: list[str] = []
    counts = pr.category_counts

    # ── Header ───────────────────────────────────────────────
    lines.append(f'# {_t(lang, "report_title")}')
    lines.append('')
    lines.append(
        f'> **{_t(lang, "lang_label")}** | '
        f'{_t(lang, "generated")}: '
        f'{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}'
    )
    lines.append('')

    # ── PR Summary ───────────────────────────────────────────
    lines.append(f'## {_t(lang, "pr_overview")}')
    lines.append('')
    lines.append('| Field | Value |')
    lines.append('|-------|-------|')
    lines.append(f'| **{_t(lang, "title")}** | [{pr.title}]({pr.html_url}) |')
    lines.append(f'| **{_t(lang, "author")}** | @{pr.author} |')
    lines.append(f'| **{_t(lang, "state")}** | {pr.state} |')
    lines.append(f'| **{_t(lang, "created")}** | {pr.created_at} |')
    if pr.merged_at:
        lines.append(f'| **{_t(lang, "merged")}** | {pr.merged_at} |')
    lines.append(f'| **{_t(lang, "total_comments")}** | {pr.total_comments} |')
    hq_count = len(pr.high_quality_comments)
    lines.append(f'| **{_t(lang, "high_quality")}** | {hq_count} |')
    lines.append('')

    if pr.body:
        lines.append(f'### {_t(lang, "description")}')
        lines.append('')
        lines.append(pr.body)
        lines.append('')

    # ── Statistics ───────────────────────────────────────────
    lines.append(f'## {_t(lang, "statistics")}')
    lines.append('')
    lines.append(f'| {_t(lang, "category")} | {_t(lang, "count")} | {_t(lang, "percentage")} |')
    lines.append('|----------|-------|------------|')
    total = pr.total_comments or 1
    ordered_cats = [c for c in Category if c != Category.OTHER] + [Category.OTHER]
    for cat in ordered_cats:
        n = counts.get(cat.label, 0)
        pct = f'{n / total * 100:.1f}%'
        lines.append(f'| {cat.icon} {cat.label} | {n} | {pct} |')
    lines.append('')

    # ── Distribution bars ─────────────────────────────────────
    lines.append(f'### {_t(lang, "distribution")}')
    lines.append('')
    max_bar = 40
    for cat in ordered_cats:
        n = counts.get(cat.label, 0)
        if n == 0:
            continue
        bar_len = int(n / total * max_bar)
        bar = '█' * bar_len
        lines.append(f'{cat.icon} **{cat.label}** ({n}): {bar}')
    lines.append('')

    # ── Reviewer stats ───────────────────────────────────────
    if pr.top_reviewers:
        lines.append(f'## {_t(lang, "top_reviewers_title")}')
        lines.append('')
        lines.append(f'| {_t(lang, "reviewer")} | {_t(lang, "count")} |')
        lines.append('|------|-------|')
        for author, count in pr.top_reviewers:
            lines.append(f'| @{author} | {count} |')
        lines.append('')

    # ── Comments by Category ─────────────────────────────────
    lines.append(f'## {_t(lang, "comments_by_cat")}')
    lines.append('')

    toc_items: list[str] = []
    for cat in ordered_cats:
        n = counts.get(cat.label, 0)
        anchor = cat.label.lower().replace(' ', '-')
        toc_items.append(f'- [{cat.icon} {cat.label}](#{anchor}) ({n} {_t(lang, "comments")})')

    # High-quality shortcut
    if hq_count > 0:
        toc_items.append(
            f'- [★ {_t(lang, "high_quality")}](#high-quality) ({hq_count} {_t(lang, "comments")})'
        )

    for item in toc_items:
        lines.append(item)
    lines.append('')

    # ── Detailed comments ────────────────────────────────────
    comment_idx = 0
    by_cat = pr.by_category
    for cat in ordered_cats:
        cat_comments = by_cat.get(cat.label, [])
        if not cat_comments:
            continue

        lines.append(f'### {cat.icon} {cat.label}')
        lines.append('')
        lines.append(f'*{len(cat_comments)} {_t(lang, "comments")}*')
        lines.append('')

        for comment in cat_comments:
            comment_idx += 1
            lines.append('---')
            quality_badge = f' {_t(lang, "high_quality_badge")}' if comment.is_high_quality else ''
            lines.append(f'#### #{comment_idx} — @{comment.author}{quality_badge}')
            lines.append('')

            if comment.is_issue_comment:
                lines.append(f'- **{_t(lang, "comment_type")}:** {_t(lang, "issue_comment")}')
                lines.append(f'- **{_t(lang, "comment_url")}:** {comment.url}')
            elif comment.is_inline:
                lines.append(f'- **{_t(lang, "comment_type")}:** {_t(lang, "inline_comment")}')
                lines.append(f'- **{_t(lang, "file")}:** `{comment.path or "N/A"}`')
                if comment.line:
                    lines.append(f'- **{_t(lang, "line")}:** {comment.line}')
                lines.append(f'- **{_t(lang, "comment_url")}:** {comment.url}')
            else:
                lines.append(f'- **{_t(lang, "comment_type")}:** {_t(lang, "review_body")}')
                lines.append(f'- **{_t(lang, "review_url")}:** {comment.url}')

            lines.append(f'- **{_t(lang, "posted")}:** {comment.created_at}')
            lines.append('')

            # English original
            lines.append('<details open>')
            lines.append(f'<summary><b>{_t(lang, "original_en")}</b></summary>')
            lines.append('')
            lines.append(comment.body)
            lines.append('')
            lines.append('</details>')
            lines.append('')

            # Chinese translation (only if lang=zh and translation exists)
            if lang == 'zh' and comment.translation:
                lines.append('<details>')
                lines.append(f'<summary><b>{_t(lang, "translation_zh")}</b></summary>')
                lines.append('')
                lines.append(comment.translation)
                lines.append('')
                lines.append('</details>')
                lines.append('')

            # Diff context
            if comment.diff_hunk:
                lines.append('<details>')
                lines.append(f'<summary><b>{_t(lang, "diff_context")}</b></summary>')
                lines.append('')
                lines.append('```diff')
                lines.append(comment.diff_hunk)
                lines.append('```')
                lines.append('')
                lines.append('</details>')
                lines.append('')

        lines.append('')

    # ── High-quality section ─────────────────────────────────
    hq_comments = pr.high_quality_comments
    if hq_comments:
        lines.append(f'### ★ {_t(lang, "high_quality")}')
        lines.append('')
        lines.append(f'*{len(hq_comments)} {_t(lang, "comments")}*')
        lines.append('')
        lines.append('These comments are longer or contain substantive review keywords.')
        lines.append('')

        for i, comment in enumerate(hq_comments, start=1):
            cat_label = comment.category.label
            lines.append(f'#### HQ-{i} — @{comment.author} [{cat_label}]')
            lines.append('')
            if comment.is_issue_comment:
                lines.append(f'- {_t(lang, "comment_type")}: {_t(lang, "issue_comment")}')
            elif comment.is_inline:
                lines.append(f'- {_t(lang, "file")}: `{comment.path or "N/A"}`')
                if comment.line:
                    lines.append(f'- {_t(lang, "line")}: {comment.line}')
            lines.append(f'- {comment.url}')
            lines.append('')
            lines.append('<details open>')
            lines.append(f'<summary><b>{_t(lang, "original_en")}</b></summary>')
            lines.append('')
            lines.append(comment.body)
            lines.append('')
            lines.append('</details>')
            if lang == 'zh' and comment.translation:
                lines.append('')
                lines.append('<details>')
                lines.append(f'<summary><b>{_t(lang, "translation_zh")}</b></summary>')
                lines.append('')
                lines.append(comment.translation)
                lines.append('')
                lines.append('</details>')
            lines.append('')
            lines.append('')

    # ── Classification criteria reference ────────────────────
    lines.append('---')
    lines.append('')
    lines.append(f'## {_t(lang, "classification_criteria")}')
    lines.append('')
    lines.append(_t(lang, 'keyword_table_header'))
    lines.append('|------|----------|')
    for cat_name, keywords in KEYWORDS.items():
        kw_str = ', '.join(f'`{k}`' for k in keywords)
        cat = Category[cat_name.upper()] if cat_name.upper() in Category.__members__ else None
        icon = cat.icon if cat else ''
        lines.append(f'| {icon} {cat_name} | {kw_str} |')
    lines.append('| 💬 Other | (none matched) |')
    lines.append('')
    lines.append(f'### {_t(lang, "how_to_modify")}')
    lines.append('')
    lines.append(_t(lang, 'modify_desc'))
    lines.append('')

    # ── Footer ───────────────────────────────────────────────
    lines.append('---')
    lines.append('')
    lines.append(f'*{_t(lang, "footer")} • [{pr.owner}/{pr.repo}#{pr.pr_number}]({pr.html_url})*')
    lines.append('')

    content = '\n'.join(lines)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

    return filepath

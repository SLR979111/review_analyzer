"""Auto-update marked sections in README.md and CLAUDE.md from source code.

Sections are delimited by:
    <!-- AUTO-GEN: <name> START -->
    ... generated content ...
    <!-- AUTO-GEN: <name> END -->

Usage:
    py -3 update_docs.py
"""

import ast
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))


# ═══════════════════════════════════════════════════════════════════
# Data extraction
# ═══════════════════════════════════════════════════════════════════


def extract_classifier_data():
    """Extract Category enum members and KEYWORDS from classifier.py."""
    with open(os.path.join(BASE, 'classifier.py'), encoding='utf-8') as f:
        content = f.read()

    # Extract Category enum members: (name, label, icon) in order
    cat_match = re.search(r'class Category\(Enum\):\n((?:    .+\n)+)', content)
    categories = []
    if cat_match:
        for line in cat_match.group(1).split('\n'):
            m = re.match(r"    (\w+) = \('([^']+)', '([^']+)'\)", line)
            if m:
                categories.append(
                    {
                        'name': m.group(1),
                        'label': m.group(2),
                        'icon': m.group(3),
                    }
                )

    # Extract KEYWORDS dict
    kw_match = re.search(r'KEYWORDS: dict\[str, list\[str\]\] = \{([^}]+)\}', content, re.DOTALL)
    keywords = {}
    if kw_match:
        # Parse each 'Category': ['kw1', 'kw2', ...] entry
        raw = kw_match.group(1)
        for entry in re.finditer(r"'(\w[\w\s]*)':\s*\[([^\]]+)\]", raw):
            cat_name = entry.group(1)
            kw_list = re.findall(r"'([^']+)'", entry.group(2))
            keywords[cat_name] = kw_list

    return categories, keywords


def extract_hq_data():
    """Extract high-quality detection config from main.py."""
    with open(os.path.join(BASE, 'main.py'), encoding='utf-8') as f:
        content = f.read()

    # Extract _HQ_KEYWORDS list
    hq_match = re.search(r'_HQ_KEYWORDS = \[([^\]]+)\]', content, re.DOTALL)
    keywords = []
    if hq_match:
        keywords = re.findall(r"'([^']+)'", hq_match.group(1))

    # Extract _HQ_MIN_LENGTH and _HQ_MIN_KEYWORDS
    min_len_m = re.search(r'_HQ_MIN_LENGTH = (\d+)', content)
    min_kw_m = re.search(r'_HQ_MIN_KEYWORDS = (\d+)', content)

    return {
        'keywords': keywords,
        'min_length': int(min_len_m.group(1)) if min_len_m else 80,
        'min_keywords': int(min_kw_m.group(1)) if min_kw_m else 3,
    }


def extract_cli_args():
    """Extract argparse argument definitions from main.py using balanced-parens parsing."""
    with open(os.path.join(BASE, 'main.py'), encoding='utf-8') as f:
        content = f.read()

    args = []
    # Find each parser.add_argument( and extract until matching close-paren
    idx = 0
    while True:
        pos = content.find('parser.add_argument(', idx)
        if pos == -1:
            break
        start = pos + len('parser.add_argument(')
        # Find matching closing paren
        depth = 1
        end = start
        while end < len(content) and depth > 0:
            if content[end] == '(':
                depth += 1
            elif content[end] == ')':
                depth -= 1
            end += 1
        block = content[start : end - 1]

        # Extract the name/flags (first quoted strings — single or double)
        flags = re.findall(r'"(-{1,2}[\w-]+)"', block) + re.findall(r"'(-{1,2}[\w-]+)'", block)

        # Extract positional arg (first arg, no leading dash)
        if not flags or (flags and not flags[0].startswith('-')):
            pos_m = re.search(r"^\s*'(\w+)'", block)
            if not pos_m:
                pos_m = re.search(r'^\s*"(\w+)"', block)
            if pos_m:
                flags = [pos_m.group(1)]

        # Extract help string (single or double quoted)
        help_m = re.search(r"help\s*=\s*'([^']+)'", block)
        if not help_m:
            help_m = re.search(r'help\s*=\s*"([^"]+)"', block)
        help_text = help_m.group(1) if help_m else ''

        if flags:
            args.append(
                {
                    'flags': flags,
                    'help': help_text,
                }
            )

        idx = end

    return args


def extract_test_counts():
    """Use AST to count test classes and methods from test_all.py."""
    with open(os.path.join(BASE, 'test_all.py'), encoding='utf-8') as f:
        tree = ast.parse(f.read())

    classes = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            # Check if it inherits from TestCase
            bases = [b.id for b in node.bases if isinstance(b, ast.Name)]
            bases_attr = [b.attr for b in node.bases if isinstance(b, ast.Attribute)]
            if 'TestCase' in bases or 'TestCase' in bases_attr:
                test_methods = [
                    m.name
                    for m in node.body
                    if isinstance(m, ast.FunctionDef) and m.name.startswith('test')
                ]
                classes.append(
                    {
                        'name': node.name,
                        'count': len(test_methods),
                    }
                )

    return classes


def extract_dependencies():
    """Extract dependencies from pyproject.toml."""
    toml_path = os.path.join(BASE, 'pyproject.toml')
    deps = []
    python_req = ''

    with open(toml_path, encoding='utf-8') as f:
        content = f.read()

    # Parse requires-python
    m = re.search(r'requires-python\s*=\s*"([^"]+)"', content)
    if m:
        python_req = m.group(1)

    # Parse dependencies list
    in_deps = False
    for line in content.split('\n'):
        if line.strip().startswith('dependencies'):
            in_deps = True
            continue
        if in_deps:
            m = re.match(r'\s*"([^"]+)",?\s*$', line)
            if m:
                deps.append(m.group(1))
            elif line.strip().startswith('['):
                continue
            elif line.strip().endswith(']') or line.strip() == ']':
                break

    return deps, python_req


def list_project_files():
    """List all .py files in the project directory."""
    files = []
    for f in sorted(os.listdir(BASE)):
        if (
            f.endswith('.py')
            and not f.startswith('.')
            or f
            in (
                'README.md',
                'CLAUDE.md',
                'CHANGELOG.md',
                'DEVLOG.md',
                'pyproject.toml',
                'requirements.txt',
                '.pre-commit-config.yaml',
                '.gitignore',
            )
        ):
            files.append(f)
    return files


# ═══════════════════════════════════════════════════════════════════
# Extract latest entries from CHANGELOG.md / DEVLOG.md
# ═══════════════════════════════════════════════════════════════════


def extract_latest_changelog() -> str:
    """Extract the latest version section from CHANGELOG.md."""
    path = os.path.join(BASE, 'CHANGELOG.md')
    if not os.path.exists(path):
        return '_（CHANGELOG.md 文件不存在）_'

    with open(path, encoding='utf-8') as f:
        content = f.read()

    # Match the first ## [version] — date section
    m = re.search(r'^(## \[[\d.]+\].*?\n)(.*?)(?=^## \[|\Z)', content, re.MULTILINE | re.DOTALL)
    if not m:
        return '_（无法解析更新日志）_'
    return m.group(0).rstrip()


def extract_latest_devlog() -> str:
    """Extract the latest dated section from DEVLOG.md."""
    path = os.path.join(BASE, 'DEVLOG.md')
    if not os.path.exists(path):
        return '_（DEVLOG.md 文件不存在）_'

    with open(path, encoding='utf-8') as f:
        content = f.read()

    # Skip the title + description, find first ## section
    # Match from first "## " heading to next "---" or next "## " heading or EOF
    m = re.search(
        r'^(## \d{4}-\d{2}-\d{2}.*?)(?=^---$|^## \d{4}|\Z)', content, re.MULTILINE | re.DOTALL
    )
    if not m:
        return '_（无法解析开发日志）_'
    return m.group(0).rstrip()


# ═══════════════════════════════════════════════════════════════════
# Content generators (return markdown strings)
# ═══════════════════════════════════════════════════════════════════


def gen_classification_table(categories, keywords):
    """Generate classification table rows from Category + KEYWORDS data."""
    lines = [
        '| 类别 | 关键词 | 说明 |',
        '| --- | --- | --- |',
    ]
    for cat in categories:
        label = cat['label']
        icon = cat['icon']
        kw_list = keywords.get(label, [])
        kws = ', '.join(f'`{kw}`' for kw in kw_list)

        descriptions = {
            'Bug': '缺陷、逻辑错误、空指针、必须修复的问题',
            'Style': '代码风格、缩进、空格、格式化',
            'Naming': '变量/函数命名',
            'Performance': '性能优化、内存分配、缓存',
            'Design': '架构设计、接口、重构建议',
            'Testing': '测试相关、覆盖率',
            'Documentation': '文档、注释、README',
            'Other': '未归类的评论',
        }
        desc = descriptions.get(label, '')
        lines.append(f'| {icon} {label} | {kws} | {desc} |')

    return '\n'.join(lines)


def gen_cli_args_table(args):
    """Generate CLI argument table from argparse definitions."""
    lines = [
        '| 参数 | 说明 |',
        '| --- | --- |',
    ]
    for arg in args:
        names = ', '.join(f'`{f}`' for f in arg['flags'])
        help_text = arg['help']
        lines.append(f'| {names} | {help_text} |')
    return '\n'.join(lines)


def gen_hq_section(hq_data):
    """Generate the high-quality detection section (rule + keywords list)."""
    kws = hq_data['keywords']
    kw_list = '`, `'.join(kws)
    return (
        f'- 评论正文 **超过 {hq_data["min_length"]} 个字符**\n'
        f'- 评论中包含 **至少 {hq_data["min_keywords"]} 个** 信号关键词：'
        f'`{kw_list}`'
    )


def gen_project_structure(files):
    """Generate ASCII project structure tree."""
    lines = ['```']
    dirname = os.path.basename(BASE.rstrip('/').rstrip('\\'))
    lines.append(f'{dirname}/')

    py_files = sorted([f for f in files if f.endswith('.py')])
    other_files = sorted([f for f in files if not f.endswith('.py') and f != '.gitignore'])

    # Calculate padding for aligned comments
    max_len = max((len(f) for f in py_files), default=0)

    for i, f in enumerate(py_files):
        is_last = i == len(py_files) - 1 and not other_files
        prefix = '└── ' if is_last else '├── '
        comment = _file_comment(f)
        padding = ' ' * (max_len - len(f))
        lines.append(f'{prefix}{f}{padding}  {comment}' if comment else f'{prefix}{f}')

    for i, f in enumerate(other_files):
        prefix = '└── ' if i == len(other_files) - 1 else '├── '
        lines.append(f'{prefix}{f}')

    lines.append('```')
    return '\n'.join(lines)


def _file_comment(filename):
    comments = {
        'main.py': '# 入口，命令行解析，流程编排',
        'github_api.py': '# GitHub REST API 客户端',
        'translator.py': '# 英文 → 中文翻译',
        'classifier.py': '# 评论分类器（可自定义关键词）',
        'report.py': '# Markdown 报告生成（支持中/英双语，文件名含语言后缀）',
        'test_all.py': '# 单元测试',
        'run_tests.py': '# 测试运行器（支持 --watch）',
        '__init__.py': '# 包初始化',
        'update_docs.py': '# 自动更新 README/CLAUDE 文档',
        'CHANGELOG.md': '# 版本更新日志',
        'DEVLOG.md': '# 开发日志（技术决策记录）',
    }
    return comments.get(filename, '')


def gen_test_counts(classes):
    """Generate test count breakdown in the original one-line style."""
    module_map = {
        'TestParsePRUrl': 'github_api',
        'TestGitHubAPI': 'github_api',
        'TestTranslator': 'translator',
        'TestClassifier': 'classifier',
        'TestPRContext': 'report',
        'TestAnalyzedComment': 'report',
        'TestReportGeneration': 'report',
        'TestHighQuality': 'main',
        'TestBuildContext': 'main',
        'TestEdgeCases': 'edge cases',
        'TestPrintStats': 'main (stats)',
        'TestDefaultLanguage': 'main (CLI lang)',
        'TestLanguageLabelInReport': 'report (lang label)',
        'TestIssueComments': 'github_api',
        'TestInlineComments': 'github_api',
    }

    module_counts: dict[str, int] = {}
    for c in classes:
        mod = module_map.get(c['name'], 'other')
        module_counts[mod] = module_counts.get(mod, 0) + c['count']

    # Build original-style one-liner
    # Order: core modules first, then special groups
    core_order = ['github_api', 'translator', 'classifier', 'report', 'main']
    items = []
    for mod in core_order:
        if mod in module_counts:
            items.append(f'`{mod}`({module_counts[mod]})')
            del module_counts[mod]
    # Append remaining (special groups) alphabetically
    for mod in sorted(module_counts):
        items.append(f'`{mod}`({module_counts[mod]})')

    total = sum(c['count'] for c in classes)
    line = '测试覆盖模块：' + ' / '.join(items)
    return f'{line}\n\n> 总计: **{total}** 个测试', total


def gen_dependencies_table(deps, python_req):
    """Generate dependencies table."""
    lines = []
    lines.append('| 包 | 用途 | 版本要求 |')
    lines.append('|---|------|---------|')
    for dep in deps:
        pkg = dep.split('>=')[0] if '>=' in dep else dep
        version = dep.split('>=')[1] if '>=' in dep else ''
        uses = {
            'requests': 'HTTP 请求 GitHub API',
            'deep-translator': 'Google Translate 英→中',
        }.get(pkg, '')
        lines.append(f'| `{pkg}` | {uses} | >={version} |')

    if python_req:
        lines.append(f'| Python | 运行时 | {python_req} |')
    return '\n'.join(lines)


# ═══════════════════════════════════════════════════════════════════
# Section replacement
# ═══════════════════════════════════════════════════════════════════

_SECTION_RE = re.compile(
    r'<!-- AUTO-GEN: (\S+) START -->\n(?:.*?\n)?<!-- AUTO-GEN: \1 END -->',
    re.DOTALL,
)


def replace_section(content: str, name: str, new_body: str) -> str:
    """Replace a single AUTO-GEN section in `content`. Returns updated content."""
    marker_start = f'<!-- AUTO-GEN: {name} START -->'
    marker_end = f'<!-- AUTO-GEN: {name} END -->'
    replacement = f'{marker_start}\n{new_body}\n{marker_end}'

    pattern = re.compile(
        rf'{re.escape(marker_start)}\n(?:.*?\n)?{re.escape(marker_end)}',
        re.DOTALL,
    )
    if pattern.search(content):
        return pattern.sub(replacement.replace('\\', '\\\\'), content, count=1)
    else:
        # Section not found — warn
        print(f'  Warning: marker {name} not found in content, skipping.', file=sys.stderr)
        return content


def process_file(filename: str, sections: dict[str, str]):
    """Read `filename`, replace marked sections, and write back if changed."""
    path = os.path.join(BASE, filename)
    with open(path, encoding='utf-8') as f:
        original = f.read()

    content = original
    for name, body in sections.items():
        content = replace_section(content, name, body)

    if content != original:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False


# ═══════════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════════


def _check_logs_updated() -> bool:
    """Check if CHANGELOG.md / DEVLOG.md are updated when source files change.

    Uses ``git diff --cached`` to compare staged changes against HEAD.
    Returns True if everything is OK (no missing updates).
    """
    import subprocess

    # Get staged files (diff --cached against HEAD)
    try:
        result = subprocess.run(
            ['git', 'diff', '--cached', '--name-only', 'HEAD'],
            capture_output=True,
            text=True,
            cwd=BASE,
        )
        if result.returncode != 0:
            # Not a git repo or no HEAD commit — skip check
            return True
        staged = set(f.strip() for f in result.stdout.split('\n') if f.strip())
    except FileNotFoundError:
        return True  # git not available

    if not staged:
        return True  # nothing staged, nothing to check

    # Source files that warrant a changelog/devlog update
    source_patterns = (
        '.py',  # all Python files (including tests)
        '.toml',  # pyproject.toml
        '.yaml',  # pre-commit, CI
        '.yml',
    )
    source_files = {f for f in staged if any(f.endswith(ext) for ext in source_patterns)}

    if not source_files:
        return True  # no source files changed, logs update optional

    # Check specific log files
    missing = []
    for log_file, desc in [
        ('CHANGELOG.md', '更新日志'),
        ('DEVLOG.md', '开发日志'),
    ]:
        path = os.path.join(BASE, log_file)
        if not os.path.exists(path):
            missing.append(f'{log_file} ({desc}) 文件不存在')
        elif os.path.getsize(path) == 0:
            missing.append(f'{log_file} ({desc}) 文件为空')
        elif log_file not in staged:
            missing.append(f'{log_file} ({desc}) 未在本次提交中更新')

    if missing:
        print('  以下文件需要随代码变更同步更新：', file=sys.stderr)
        for m in missing:
            print(f'    - {m}', file=sys.stderr)
        return False
    return True


def main():
    check_mode = '--check' in sys.argv

    if check_mode:
        print('Checking docs are up-to-date...', file=sys.stderr)
    else:
        print('Updating docs from source...', file=sys.stderr)

    # ── Extract data ──
    categories, keywords = extract_classifier_data()
    hq_data = extract_hq_data()
    cli_args = extract_cli_args()
    test_classes = extract_test_counts()
    deps, python_req = extract_dependencies()
    files = list_project_files()

    # ── README.md sections ──
    readme_changed = process_file(
        'README.md',
        {
            'classification-table': gen_classification_table(categories, keywords),
            'cli-args': gen_cli_args_table(cli_args),
            'hq-detection': gen_hq_section(hq_data),
            'project-structure': gen_project_structure(files),
            'changelog-latest': extract_latest_changelog(),
            'devlog-latest': extract_latest_devlog(),
        },
    )

    # ── CLAUDE.md sections ──
    test_text, test_total = gen_test_counts(test_classes)
    claude_changed = process_file(
        'CLAUDE.md',
        {
            'test-counts': test_text,
            'dependencies': gen_dependencies_table(deps, python_req),
        },
    )

    if check_mode:
        all_ok = True
        if readme_changed:
            print(
                '  Error: README.md auto-gen sections are stale. Run `py -3 update_docs.py`.',
                file=sys.stderr,
            )
            all_ok = False
        if claude_changed:
            print(
                '  Error: CLAUDE.md auto-gen sections are stale. Run `py -3 update_docs.py`.',
                file=sys.stderr,
            )
            all_ok = False
        if not _check_logs_updated():
            all_ok = False
        if all_ok:
            print('  All docs up-to-date.', file=sys.stderr)
        sys.exit(0 if all_ok else 1)
    else:
        if readme_changed:
            print('  README.md updated.', file=sys.stderr)
        if claude_changed:
            print('  CLAUDE.md updated.', file=sys.stderr)
        if not readme_changed and not claude_changed:
            print('  No changes needed.', file=sys.stderr)


if __name__ == '__main__':
    main()

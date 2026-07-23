# CLAUDE.md — PR Review Analyzer

> 此文件为 AI 编程助手（Claude Code、Cursor、Copilot 等）提供项目上下文。
> 编辑任何文件前请先阅读。

## 项目概述

自动获取 GitHub PR 的 Review 评论 → 中文翻译 → 关键词分类 → 生成 Markdown 报告。

## 架构

```
用户输入 URL
    │
    ▼
main.py          ── CLI 入口，流程编排
    │
    ├── github_api.py   ── GitHub REST API v3，分页获取
    │       parse_pr_url()     URL → (owner, repo, number)
    │       get_pr_info()      单个请求
    │       get_reviews()      分页请求（PR reviews）
    │       get_review_comments() 分页请求（inline comments）
    │       get_issue_comments()  分页请求（PR 对话评论，含作者回复）
    │
    ├── translator.py   ── deep-translator (Google Translate)
    │       translate()  en → zh-CN，最大 4500 字符
    │       单例模式避免重复初始化
    │
    ├── classifier.py   ── 关键词匹配分类器
    │       Category 枚举 (Bug/Style/Naming/Performance/Design/Testing/Other)
    │       KEYWORDS 字典 ── 编辑此字典即可自定义分类规则
    │       按字典顺序匹配，首个命中生效
    │
    ├── report.py       ── Markdown 报告生成
    │       PRContext    数据容器（PR 元数据 + 评论列表 + 统计）
    │       AnalyzedComment 单条评论（原文 + 翻译 + 分类 + 质量标记 + 来源类型）
    │       generate_report() 中英双语文案，-e/-c 控制
    │       文件名含语言后缀：pr_{owner}_{repo}_{n}_review_{lang}.md
    │
    ├── main.py          ── CLI 入口，流程编排
    │       build_context() 数据获取 + 分类 + 报告生成
    │       print_stats()  --stats 模式统计摘要输出
    │       is_high_quality() 高质量评论判定
    │
    └── output/         ── 报告输出目录
```

## 数据流

1. `parse_pr_url()` 解析 URL，提取 owner/repo/number
2. `get_pr_info()` 获取 PR 标题、作者、状态、正文
3. `get_reviews()` + `get_review_comments()` + `get_issue_comments()` 获取三类评论：
   - Review 正文（批准/修改请求中附带的评论）
   - Inline comments（代码行上的注释，含回复）
   - Issue comments（PR 对话评论，含作者回复和一般讨论）
4. 每条评论依次：`translate()` → `classify()` → `is_high_quality()`
5. 统计：分类计数、评论者计数（2+ 条才上榜）
6. `generate_report()` 按模板写入 Markdown

## 关键设计决策

- **分类优先级硬编码**：Bug > Style > Performance > Testing > Design > Naming > Documentation → 由 `KEYWORDS` 字典顺序决定，不要重新排序除非明确要求
- **"should/must/need" 归入 Bug**：这些词通常表示"这里需要修复"，是缺陷信号
- **词边界匹配**：`classify()` 使用 `re.search(r'\b' + re.escape(kw), lower)` 进行关键词匹配，要求关键词从词边界开始（避免 "nit" 误匹配 "unit" 等）
- **新增分类需同步 KEYWORDS**：向 `Category` 枚举添加新成员时，必须在 `KEYWORDS` 字典中添加对应的关键词列表，否则该类别的评论计数始终为 0
- **单例翻译器**：`translator.py` 全局复用 `GoogleTranslator` 实例，避免重复初始化开销
- **无外部进度条库**：进度使用 `\r` + ASCII 字符实现，跨平台兼容
- **stderr 输出进度，stdout 输出报告路径**：`--quiet` 关闭 stderr，方便脚本管道
- **高质量评论 = 80 字符 OR 3 个信号词**：两个条件任一满足即可
- **三类评论来源**：Review 正文 + Inline 评论 + Issue 评论（PR 对话）。`AnalyzedComment` 通过 `is_review_body` / `is_issue_comment` 区分，`is_inline` 为两者皆非时生效
- **文件名含语言后缀**：`pr_{owner}_{repo}_{n}_review_{lang}.md`，如 `_zh.md` / `_en.md`，报告头部也有语言标记
- **`--stats` 模式**：抓取所有数据后输出统计摘要到 stdout，不生成报告文件。`build_context(skip_report=True)` 跳过文件写入

## 运行方式

```bash
# 直接运行（用正确的 Python）
python main.py <PR_URL>
py -3 main.py <PR_URL>                    # Windows 多版本

# 安装为系统命令（pip / uv 开发模式）
pip install -e .
uv pip install -e .

# 安装为系统命令（pipx 隔离环境，推荐）
pipx install .
pipx install git+https://github.com/slr/review_analyzer.git

pr-review <PR_URL>
pr-review <PR_URL> -e                     # 英文报告
pr-review <PR_URL> --no-translate         # 跳过翻译
pr-review <PR_URL> --stats                # 仅输出统计摘要，不生成报告

# 指定 GitHub token（避免 403 速率限制）
pr-review <PR_URL> --token ghp_xxxxx
# 或设置环境变量：GITHUB_TOKEN / GH_TOKEN
```

## 启动前检查

`main.py` 在启动时自动执行以下检查：
- **MSYS2 Python 警告**：在 Windows 上，检测是否误用了 MSYS2/Cygwin 自带的 Python（没有安装依赖包），提示用户改用 `py -3`
- **依赖包检查**：缺少 `requests` 或 `deep-translator` 时给出明确的安装指令后退出
- **Token 检查**：在 `main()` 中（`--quiet` 之前）检查 `GITHUB_TOKEN` / `GH_TOKEN` 和 `--token` 参数，未设置时给出警告和设置方法

## 依赖

<!-- AUTO-GEN: dependencies START -->
| 包 | 用途 | 版本要求 |
|---|------|---------|
| `requests` | HTTP 请求 GitHub API | >=2.28 |
| `deep-translator` | Google Translate 英→中 | >=1.11 |
| Python | 运行时 | >=3.10 |
<!-- AUTO-GEN: dependencies END -->

无其他依赖。不使用 rich/tqdm/click 等，保持轻量。

## 测试

```bash
py -3 -m unittest test_all -v              # 运行全部单元测试
py -3 run_tests.py                         # 同上，脚本封装
py -3 run_tests.py --watch                 # 监控文件变化，自动重跑
```

<!-- AUTO-GEN: test-counts START -->
测试覆盖模块：`github_api`(14) / `translator`(15) / `classifier`(18) / `report`(11) / `main`(12) / `edge cases`(6) / `main (CLI lang)`(4) / `main (stats)`(2) / `other`(40) / `report (lang label)`(2)

> 总计: **124** 个测试
<!-- AUTO-GEN: test-counts END -->

> **重要规则：每次修改 `.py` 文件后，必须立即运行 `py -3 -m unittest test_all -v` 确保全部测试通过。**

## 修改注意事项

### 修改分类规则
编辑 `classifier.py` 的 `KEYWORDS` 字典即可。如果新增类别，还需在 `Category` 枚举中添加对应成员（label + icon），**并在 `KEYWORDS` 中添加对应的关键词列表**。

### 修改报告格式
编辑 `report.py` 的 `generate_report()` 和 `_STR` 字典。`_STR` 是中英双语对照表，新增文案需要同时添加 `zh` 和 `en` 两个版本。

### 添加新的命令行参数
在 `main.py` 的 `main()` 中添加 `parser.add_argument()`，然后在 `build_context()` 或 `generate_report()` 中消费。

### 修改高质量评论判定
编辑 `main.py` 中的 `_HQ_KEYWORDS`、`_HQ_MIN_LENGTH`、`_HQ_MIN_KEYWORDS` 三个变量。

### 注意
- 不要引入 `github_api.py` 之外的网络请求库
- 不要移除 `main.py` 中 `import` 错误提示包装（对新手用户很重要）
- `report.py` 的 `Category` 枚举顺序影响报告中的表格和目录顺序
- Windows 用户用 `py -3` 不是 `python3`
- 添加分类关键词时，短关键词（2-3 字符）要注意 `\b` 词边界匹配可能导致无法匹配复合词中间的情况

### 修改分类/CLI/结构后更新文档

`update_docs.py` 从源码提取最新数据同步到 README.md 和 CLAUDE.md 的 auto-gen 段落。修改以下内容后需运行：

- 修改 `classifier.py` 的分类/关键词 → 更新分类表
- 修改 `main.py` 的 CLI 参数 → 更新命令行参数表
- 修改 `main.py` 的高质量检测变量 → 更新 HQ 检测规则
- 新增/删除模块文件 → 更新项目结构树
- 新增/删除测试 → 更新测试统计
- 修改 `pyproject.toml` 依赖 → 更新依赖表

```bash
py -3 update_docs.py           # 自动更新 README.md + CLAUDE.md
py -3 update_docs.py --check   # 仅检查是否过时（pre-commit 使用）
```

Pre-commit 钩子会在提交时运行 `--check` 检查，如果文档过时会阻止提交。

### 更新日志和开发日志

- `CHANGELOG.md` — 面向用户的版本更新日志（遵循 Keep a Changelog）
- `DEVLOG.md` — 面向开发者的技术决策记录（面向贡献者和 AI 助手）

两个文件均为手动维护，不在 auto-gen 范围内。每次发版或重大技术变更时需同步更新。

## 真实 PR 测试结果

### PR #8805 — IPFS protocols support (69 files, merged)
| 指标 | 数值 |
|------|------|
| 总评论 | 130 |
| 高质量 | 74 (57%) |
| Bug | 48 (37%) |
| Style | 7 (5%) |
| Documentation | 8 (6%) |
| Design | 1 |
| Naming | 2 |
| Testing | 1 |
| Other | 63 (48%) |
| 主要评论者 | @bagder (63), @markg85 (46), @lidel (10) |
| 耗时 | 16.5s |

### PR #11922 — ECH experimental (34 files, open)
| 指标 | 数值 |
|------|------|
| 总评论 | 156 |
| 高质量 | 61 (39%) |
| Bug | 23 (15%) |
| Style | 2 |
| Documentation | 4 |
| Design | 2 |
| Naming | 4 |
| Performance | 2 |
| Testing | 2 |
| Other | 117 (75%) |
| 主要评论者 | @bagder (77), @sftcd (77) |
| 耗时 | 18.3s |

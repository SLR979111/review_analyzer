# GitHub PR Review Analyzer

自动获取 GitHub Pull Request 的所有 Review 评论，翻译成中文，自动分类，标记高质量评论，并生成结构化 Markdown 报告。

> [更新日志](CHANGELOG.md) · [开发日志](DEVLOG.md) · [贡献指南](#贡献指南)

## 有什么用

```bash
# 运行后自动生成一份 Markdown 报告，包含：
pr-review https://github.com/curl/curl/pull/22370

# 报告内容：
#  ├─ PR 概览（标题、作者、状态、时间）
#  ├─ 评论来源拆分（Review 正文 / Inline 评论 / PR 对话评论）
#  ├─ 评论统计（分类数量 + 分布图）
#  ├─ 活跃评论者排行
#  ├─ 按类别分组的详细评论（英文原文 + 中文翻译 + Diff 上下文）
#  ├─ 高质量评论专区（自动识别深度 Review）
#  └─ 分类标准附录
```

适用于：

- **Code Review 复盘** — 快速了解 PR 被指出了哪些问题
- **技术文档编写** — 将 Review 讨论归档为可追溯的文档
- **团队学习** — 新人通过 Review 报告学习常见问题模式
- **开源贡献** — 分析大型开源项目的 Review 文化

## 快速开始

```bash
# 1. 安装依赖（三选一）
pip install -r requirements.txt              # 标准方式
uv pip install -r requirements.txt           # 使用 uv（更快）
uv add deep-translator && uv add requests    # uv 逐个安装

# 2. 运行（默认中文报告）
python main.py https://github.com/curl/curl/pull/22370

# 3. 查看报告
# 输出文件: ./output/pr_curl_curl_22370_review_zh.md
```

### 安装为系统命令（可选）

#### 方式一：pip / uv（开发模式）

```bash
# 在项目目录下执行，安装为系统级命令
pip install -e .
# 或使用 uv（推荐）
uv pip install -e .

# 之后可以在任意目录直接用：
pr-review https://github.com/curl/curl/pull/22370
pr-review https://github.com/curl/curl/pull/22370 -e          # 英文报告
pr-review https://github.com/curl/curl/pull/22370 --no-translate  # 跳过翻译
pr-review https://github.com/curl/curl/pull/22370 --stats         # 仅输出统计摘要
```

#### 方式二：pipx（推荐，隔离环境）

[pipx](https://pipx.pypa.io/) 将 Python 应用安装到独立环境中，不会与系统包冲突。

```bash
# 1. 安装 pipx（如果还没有）
pip install pipx
pipx ensurepath

# 2. 从本地项目安装
cd review_analyzer
pipx install .

# 3. 或直接从 GitHub 安装（无需克隆）
pipx install git+https://github.com/slr/review_analyzer.git

# 4. 使用
pr-review https://github.com/curl/curl/pull/22370
```

pipx 常用命令：

```bash
pipx list                    # 查看已安装的应用
pipx upgrade pr-review-analyzer  # 升级到最新版本
pipx uninstall pr-review-analyzer  # 卸载
```

> **注意：** 项目已迁移到 hatch 构建系统，不再需要 setuptools。如果 `pip install -e .` 遇到 build-backend 错误，请使用 pipx 或升级 pip：
> ```bash
> pip install --upgrade pip
> ```

## 命令行参数

<!-- AUTO-GEN: cli-args START -->
| 参数 | 说明 |
| --- | --- |
| `url` | GitHub PR URL, e.g. https://github.com/curl/curl/pull/22370 |
| `--output`, `-o` | Output directory or file path (default: ./output/) |
| `--token`, `-t` | GitHub personal access token (or set GITHUB_TOKEN env var) |
| `--no-translate` | Skip Chinese translation (faster) |
| `--verbose`, `-v` | Verbose output |
| `--quiet`, `-q` | Suppress all progress output, print only report path |
| `-e` | Output report in English |
| `-c` | Output report in Chinese (default) |
| `--stats` | Print PR statistics summary and exit (no report file generated) |
<!-- AUTO-GEN: cli-args END -->

## 分类标准

每条评论根据关键词匹配自动归类，**首个匹配的类别生效**（按优先级从上到下）：

<!-- AUTO-GEN: classification-table START -->
| 类别 | 关键词 | 说明 |
| --- | --- | --- |
| 🐛 Bug | `bug`, `crash`, `null`, `overflow`, `wrong`, `incorrect`, `missing`, `should`, `must`, `need` | 缺陷、逻辑错误、空指针、必须修复的问题 |
| 🎨 Style | `nit`, `indent`, `space`, `format`, `whitespace` | 代码风格、缩进、空格、格式化 |
| 🏷️ Naming | `rename`, `naming`, `name` | 变量/函数命名 |
| ⚡ Performance | `cache`, `slow`, `performance`, `alloc`, `memory` | 性能优化、内存分配、缓存 |
| 🏗️ Design | `refactor`, `interface`, `api`, `architecture` | 架构设计、接口、重构建议 |
| 🧪 Testing | `test`, `unit`, `coverage`, `verify` | 测试相关、覆盖率 |
| 📝 Documentation | `doc`, `document`, `readme`, `comment`, `manual`, `help text` | 文档、注释、README |
| 💬 Other |  | 未归类的评论 |
<!-- AUTO-GEN: classification-table END -->

### 如何修改分类标准

编辑 `classifier.py` 中的 `KEYWORDS` 字典：

```python
KEYWORDS: dict[str, list[str]] = {
    "Bug": [
        "bug", "crash", "null", "overflow",
        "wrong", "incorrect", "missing",
        "should", "must", "need",
    ],
    "Style": [
        "nit", "indent", "space",
        "format", "whitespace",
    ],
    # ... 添加/删除关键词，或新增类别
}
```

- **添加关键词**：在对应列表中加入新的英文小写单词
- **新增类别**：在 `KEYWORDS` 中新增一个键值对，同时在 `Category` 枚举中增加对应成员
- **调整优先级**：`KEYWORDS` 字典顺序即为匹配优先级（Bug 最先匹配，Naming 最后）

## 高质量评论检测

脚本自动标记高质量评论，符合以下**任一**条件即标记为 ★：

<!-- AUTO-GEN: hq-detection START -->
- 评论正文 **超过 80 个字符**
- 评论中包含 **至少 3 个** 信号关键词：`should`, `because`, `otherwise`, `consider`, `must`, `need`, `avoid`, `never`, `always`, `ensure`, `prevent`, `important`, `caution`, `warning`, `recommend`, `suggest`, `instead`, `rather`, `however`, `therefore`, `thus`
<!-- AUTO-GEN: hq-detection END -->

高质量评论在报告中有专门章节展示，并在详细列表中带有 `★ 高质量评论` 标记。

## 运行示例

```bash
$ python main.py https://github.com/curl/curl/pull/22370

[14:32:01] Fetching PR metadata...
  ✔
[14:32:01] Fetching reviews...
  Fetched 3 reviews.
[14:32:02] Fetching inline comments...
  Fetched 28 comments.
[14:32:02] Fetching conversation comments...
  Fetched 12 issue comments.
[14:32:02] Translating & classifying 43 comments...
  Processing [████████████████████] 43/43 (100%)
  ✔ 43 comments processed
[14:32:10] Generating report...
  ✔ output/pr_curl_curl_22370_review_zh.md

============================================================
  PR Review Analysis Complete
============================================================
  PR:              src: add schannel support for TLS 1.3
  Total comments:  43
  High-quality:    15 ★
  Duration:        9.3s
  Report:          output\pr_curl_curl_22370_review_zh.md

Category breakdown:
  Style............... 12
  Bug.................  5
  Testing.............  4
  Design..............  3
  Performance.........  2
  Naming..............  1
  Other...............  4

Top reviewers (2+ comments):
  @jschauma.................. 5 comments
  @icing..................... 3 comments
```

## 报告结构

生成的 Markdown 报告包含：

1. **报告标题** — 含语言标记（中文 / English）+ 生成时间
2. **PR 概览** — 标题、作者、状态、时间线
3. **评论来源拆分** — Review 正文 / Inline 评论 / PR 对话评论（含作者回复）
4. **评论统计** — 分类计数表格 + ASCII 分布图
5. **活跃评论者** — 发表 2 条以上评论的 Reviewer 排行
6. **按类别分组的评论** — 每条评论含：
   - 评论类型标记（Review 正文 / 行内评论 / PR 对话评论）
   - 英文原文
   - 中文翻译（可折叠）
   - Diff 上下文（内联评论）
   - ★ 高质量标记
7. **高质量评论专区** — 所有深度 Review 的聚合展示
8. **分类标准附录** — 当前使用的关键词表 + 修改说明

## 安装

### 环境要求

- Python 3.10+
- `setuptools>=64` + `wheel`（仅 `pip install -e .` 时需要）

### Windows

```powershell
cd C:\Users\slr\review_analyzer

# 安装依赖（三选一）
py -3 -m pip install -r requirements.txt
uv pip install -r requirements.txt           # 使用 uv
uv add deep-translator requests              # uv 逐个安装

# （可选）安装为系统命令
py -3 -m pip install -e .
# 或
uv pip install -e .
```

> 多 Python 环境时用 `py -3` 指定版本，或使用完整路径。
> 无法使用 pip 时，安装 [uv](https://docs.astral.sh/uv/) 后使用 `uv pip install` 代替。

### Linux / macOS

```bash
cd /path/to/review_analyzer

# 安装依赖（三选一）
pip install -r requirements.txt
pip3 install -r requirements.txt
uv pip install -r requirements.txt           # 使用 uv

# （可选）安装为系统命令
pip install -e .
# 或
uv pip install -e .
```

> 无法使用 pip 时，安装 [uv](https://docs.astral.sh/uv/) 后使用 `uv pip install` 代替。

## 使用 Token

公共仓库无需 Token，但每小时仅 60 次请求。设置 Token 后提升至 5000 次/小时。

**生成 Token：** [https://github.com/settings/tokens](https://github.com/settings/tokens) — 勾选 `public_repo`。

**Windows (PowerShell):**

```powershell
$env:GITHUB_TOKEN = "ghp_xxxxxxxxxxxx"
python main.py https://github.com/curl/curl/pull/22370
```

**Linux / macOS:**

```bash
export GITHUB_TOKEN=ghp_xxxxxxxxxxxx
python main.py https://github.com/curl/curl/pull/22370
```

或直接用命令行参数：

```bash
python main.py https://github.com/curl/curl/pull/22370 --token ghp_xxxxxxxxxxxx
```

## 项目结构

<!-- AUTO-GEN: project-structure START -->
```
review_analyzer/
├── __init__.py     # 包初始化
├── classifier.py   # 评论分类器（可自定义关键词）
├── github_api.py   # GitHub REST API 客户端
├── main.py         # 入口，命令行解析，流程编排
├── report.py       # Markdown 报告生成（支持中/英双语，文件名含语言后缀）
├── run_tests.py    # 测试运行器（支持 --watch）
├── test_all.py     # 单元测试
├── translator.py   # 英文 → 中文翻译
├── update_docs.py  # 自动更新 README/CLAUDE 文档
├── .pre-commit-config.yaml
├── CHANGELOG.md
├── CLAUDE.md
├── DEVLOG.md
├── README.md
├── pyproject.toml
└── requirements.txt
```
<!-- AUTO-GEN: project-structure END -->

## 最近更新

> 完整历史请见 [更新日志](CHANGELOG.md)。

<!-- AUTO-GEN: changelog-latest START -->
## [1.0.1] — 2026-07-23

### 新增
- pre-commit 钩子：ruff-format、ruff-check、check-merge-conflict、debug-statements、update-docs（`--check` 模式）、unit-tests-with-coverage
- `update_docs.py` 文档自动同步脚本，支持 `--check` 模式
- GitHub Actions CI 工作流（`.github/workflows/ci.yml`）
- 贡献指南（README.md 贡献者条目）
- 更新日志（CHANGELOG.md）和开发日志（DEVLOG.md）
- **pipx 安装支持**（推荐安装方式，隔离环境）
- README 自动展示最新更新日志和开发日志（auto-gen 段落）
- pre-commit 钩子检查暂存区日志文件是否随代码变更同步更新

### 变更
- 构建系统从 setuptools 迁移至 **hatchling**（Hatch）
- 代码格式化/lint 工具统一为 **Ruff**（替代 black + flake8 + isort）
- 测试覆盖率从 85% 提升至 **100%**（`# pragma: no cover` 标注子进程测试代码）
- 测试数量从 71 增至 **124**
- `.gitignore` 完善：添加 hatch、IDE、coverage 条目
- `run_tests.py` 新增 `--coverage` 标志，生成 HTML 报告至 `output/coverage_html/`
- `pyproject.toml` 完整重构：hatch 构建配置、ruff 规则、coverage 配置、hatch 脚本
- pre-commit `update-docs` 钩子改为 `--check` 模式（检查而非自动修改，避免未暂存变更）

### 修复
- `translator.py` `clear_cache()` 后引用失效问题
- `update_docs.py` 正则引号匹配（单引号 vs 双引号），auto-gen 段落现正确生成
<!-- AUTO-GEN: changelog-latest END -->

## 常见问题

| 问题                                                       | 解决                                                 |
| -------------------------------------------------------- | -------------------------------------------------- |
| `ModuleNotFoundError: No module named 'requests'`        | 使用了错误的 Python，用 `py -3` 或完整路径执行                    |
| `ModuleNotFoundError: No module named 'deep-translator'` | 运行 `pip install deep-translator` 或 `uv pip install deep-translator` |
| `build-backend` 错误（`pip install -e .` 时）               | setuptools 版本过旧，运行 `pip install --upgrade setuptools wheel` |
| `GitHub API rate limit exceeded`                         | 设置 `GITHUB_TOKEN` 或等待约 1 小时                        |
| `PR not found (404)`                                     | 检查仓库是否私有（需 Token），或 PR 号是否正确                       |
| 翻译失败 / 返回英文原文                                            | Google Translate 不可达，不影响报告生成                       |
| `pr-review` 命令不可用                                        | 确认 Python Scripts 目录在 PATH 中，或直接用 `python main.py` |

## 贡献指南

欢迎提交 Issue 和 Pull Request。以下汇总了项目中使用的开发者工具和工作流。

### 开发环境搭建

```bash
# 克隆项目
git clone <repo-url> && cd review_analyzer

# 安装依赖（三选一）
pip install -r requirements.txt              # 标准方式
uv pip install -r requirements.txt           # 使用 uv（更快）
hatch env create                             # 使用 hatch 创建隔离环境

# 安装 dev 依赖（linter、formatter、pre-commit、coverage）
pip install -e ".[dev]"
# 或
uv pip install -e ".[dev]"
```

### 构建系统：Hatch

项目使用 [Hatch](https://hatch.pypa.io/) / hatchling 作为构建后端（PEP 621），配置在 [`pyproject.toml`](pyproject.toml) 中。

```bash
hatch run test        # 运行测试
hatch run test-cov    # 运行测试 + 覆盖率 HTML 报告
hatch run lint        # ruff 检查
hatch run fmt         # ruff 格式化
hatch run fix         # ruff 自动修复 + 格式化
hatch run all         # fix + test-cov 一键执行
hatch build           # 构建 wheel + sdist 到 dist/
```

### 代码质量：Ruff

使用 [Ruff](https://docs.astral.sh/ruff/) 同时承担格式化和 lint 职责（替代 black + flake8 + isort）。

- **格式化**: `ruff format` — 单引号、100 字符行宽、Python 3.10 目标
- **Lint**: `ruff check` — 启用规则 E, F, I, N, UP, B, SIM, W

配置见 [`pyproject.toml`](pyproject.toml) 的 `[tool.ruff]` 段。

### Pre-commit 钩子

提交前自动执行检查和格式化，配置在 [`.pre-commit-config.yaml`](.pre-commit-config.yaml)：

| 钩子 | 说明 |
| --- | --- |
| `ruff-format` | 自动格式化 Python 代码 |
| `ruff-check` | 自动 lint 并修复 |
| `check-merge-conflict` | 检查是否有未解决的合并冲突标记 |
| `debug-statements` | 检查是否遗留 `breakpoint()` / `import pdb` |
| `update-docs` | 从源码自动同步 README.md 和 CLAUDE.md 中的 auto-gen 段落 |
| `unit-tests` | 运行全套单元测试 + 覆盖率报告 |

```bash
pre-commit install          # 安装钩子
pre-commit run --all-files  # 手动全量运行
```

### 测试

使用 Python 标准库 `unittest` + [`coverage.py`](https://coverage.readthedocs.io/) 生成覆盖率报告。

```bash
# 运行测试（三种方式等价）
py -3 -m unittest test_all -v
py -3 run_tests.py
hatch run test

# 运行测试 + 终端覆盖率报告 + HTML 报告
py -3 run_tests.py --coverage       # HTML → output/coverage_html/

# 文件监控模式（保存即自动重跑）
py -3 run_tests.py --watch
```

覆盖率配置在 [`pyproject.toml`](pyproject.toml) 的 `[tool.coverage]` 段。

### 文档自动生成

[`update_docs.py`](update_docs.py) 从源码中提取最新数据，自动更新 README.md 和 CLAUDE.md 中 `<!-- AUTO-GEN: ... -->` 标记的段落：

- **README.md**: 命令行参数表、分类标准表、高质量检测规则、项目结构树
- **CLAUDE.md**: 测试统计、依赖表

修改分类器关键词、CLI 参数或新增模块后，运行 `py -3 update_docs.py` 即可同步文档。此脚本已纳入 pre-commit 钩子，提交时自动执行。

### CI（GitHub Actions）

[`.github/workflows/ci.yml`](.github/workflows/ci.yml) 在 push 到 main 和 PR 时自动运行：

1. **ruff format --check** — 格式检查
2. **ruff check** — lint 检查
3. **pytest** — 运行测试

### 项目约定

- **修改分类规则**: 编辑 `classifier.py` 的 `KEYWORDS` 字典，新增类别需同步添加 `Category` 枚举成员
- **修改报告格式**: 编辑 `report.py` 的 `generate_report()` 和 `_STR` 字典，中英双语均需更新
- **修改高质量检测**: 编辑 `main.py` 的 `_HQ_*` 变量
- **Windows 用户**: 使用 `py -3` 而非 `python` / `python3`
- **AI 辅助开发**: 建议先阅读 [`CLAUDE.md`](CLAUDE.md) 了解项目结构和设计决策，以便 AI 工具更好理解上下文
- **每次修改 `.py` 文件后运行测试**: `py -3 -m unittest test_all -v` 确保全部通过

### 技术栈速览

| 工具 | 用途 |
| --- | --- |
| [Hatch](https://hatch.pypa.io/) | 构建系统、环境管理、脚本运行 |
| [Ruff](https://docs.astral.sh/ruff/) | 格式化 + Lint |
| [unittest](https://docs.python.org/3/library/unittest.html) | 测试框架 |
| [coverage.py](https://coverage.readthedocs.io/) | 代码覆盖率 |
| [pre-commit](https://pre-commit.com/) | Git 提交前钩子 |
| [GitHub Actions](https://github.com/features/actions) | CI/CD |
| Python 3.10+ | 运行时 |

### 最新开发动态

> 完整记录请见 [开发日志](DEVLOG.md)。

<!-- AUTO-GEN: devlog-latest START -->
## 2026-07-23（续二）— README 自动嵌入日志 + 暂存区检查

### README 自动展示最新更新/开发日志

- **需求**: README 中始终展示 CHANGELOG.md 和 DEVLOG.md 的最新条目，无需手动同步
- **实现** (`update_docs.py`):
  - `extract_latest_changelog()` — 正则提取 CHANGELOG.md 第一个 `## [version]` 章节
  - `extract_latest_devlog()` — 正则提取 DEVLOG.md 第一个 `## date` 章节
  - 新增 auto-gen 段落 `changelog-latest`（"最近更新"，位于项目结构之后）和 `devlog-latest`（"最新开发动态"，位于贡献指南末尾）
- **修复**: `replace_section()` 正则 `\n.*?\n` → `\n(?:.*?\n)?` 支持空段落（首次添加标记时无内容）
- 更新 `list_project_files()` 和 `_file_comment()` 纳入 CHANGELOG.md / DEVLOG.md

### Pre-commit 检查暂存区日志是否更新

- **原逻辑**: `_check_doc_exists()` 仅检查文件存在且非空
- **新逻辑**: `_check_logs_updated()` 执行 `git diff --cached --name-only HEAD`
  - 检测暂存区是否包含 `.py` / `.toml` / `.yaml` / `.yml` 文件
  - 若有源码变更，检查 `CHANGELOG.md` 和 `DEVLOG.md` 是否也在暂存区
  - 缺失则阻止提交并列出未更新的文件
- **边界情况**: git 不可用 / 非 git 仓库 / 无 HEAD 提交时跳过检查

### `update_docs.py` 正则修复

- **分类表为空**: `extract_classifier_data()` 正则期望双引号，实际代码用单引号 → 改为匹配单引号 `'([^']+)'`
- **CLI 参数 help 为空**: `extract_cli_args()` 同样双引号问题，且 positional arg 未被识别 → 修复为同时匹配单双引号
- **HQ 关键词为空**: `extract_hq_data()` 用 `"` 提取列表元素，实际用 `'` → 改单引号
<!-- AUTO-GEN: devlog-latest END -->

## AI 使用声明

本项目部分代码由 AI 辅助生成（Claude Code / Anthropic Claude），包括但不限于：

- 评论分类器（`classifier.py`）的关键词匹配逻辑
- 报告生成器（`report.py`）的 Markdown 模板
- GitHub API 客户端（`github_api.py`）的分页请求
- 翻译模块（`translator.py`）的封装

所有 AI 生成代码均已经过测试验证。如需修改本项目，建议先阅读 `CLAUDE.md` 了解项目结构和设计决策，以便 AI 工具更好地理解上下文。

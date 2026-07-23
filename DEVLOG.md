# 开发日志 (Development Log)

> 记录开发过程中的技术决策、问题排查和实现细节。
> 面向贡献者和 AI 编程助手，提供变更的完整上下文。

---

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

---

## 2026-07-23（续）— pipx 支持与文档同步检查

### pipx 安装支持

- 在 README 中添加 pipx 安装方式，作为推荐选项
- pipx 优势：隔离环境、不会与系统包冲突、支持从 Git 直接安装
- README 中"安装为系统命令"拆为两种方式：pip/uv 开发模式 + pipx 隔离环境

### Pre-commit 文档检查改为 `--check` 模式

- **变更前**: `update-docs` 钩子运行 `update_docs.py`，自动修改 README.md / CLAUDE.md
  - 问题：修改后文件未重新暂存，提交内容与预期不一致
- **变更后**: 钩子运行 `update_docs.py --check`，仅检查 auto-gen 段落是否过时
  - 过时时阻止提交，提示手动运行 `py -3 update_docs.py`
  - 开发者手动更新、审查 diff、暂存、再提交
- 新增 CHANGELOG.md / DEVLOG.md 存在性检查（文件缺失或为空时报错）

### `update_docs.py` 新增功能

- `--check` 模式：比较期望内容与文件实际内容，有差异则 exit(1)
- `_check_doc_exists()` 函数：检查文件存在且非空

---

## 2026-07-23 — 工程化完善

### 构建系统迁移：setuptools → Hatch

- **动机**: hatchling 是现代 Python 构建后端（PEP 621），配置更简洁，无需 `setup.py`
- **影响文件**: `pyproject.toml`
  - `[build-system]` 改为 `hatchling.build`
  - 新增 `[tool.hatch.build.targets.wheel]` 配合 `only-include` 精确控制 wheel 内容（5 个源模块）
  - 新增 `[tool.hatch.build.targets.sdist]` 排除缓存和输出目录
  - 新增 `[tool.hatch.envs.default]` 统一管理依赖和脚本
- **注意事项**: 需将 `CLAUDE.md` 中的 `pip install -e .` 说明更新为不需要 setuptools 的引导

### Ruff 格式化 & Lint 配置

- **决策**: 使用 Ruff 同时替代 black（格式化）、flake8（lint）和 isort（import 排序）
- **配置** (`pyproject.toml`):
  - `line-length = 100`
  - `quote-style = 'single'`
  - 启用规则: E, F, I, N, UP, B, SIM, W
  - 忽略: PLC0415（顶层 import 不在函数内）, E402（模块级 import 非在顶部 — 因 `sys.path.insert` 需要）
- **遇到的问题**: 多处代码超过 100 字符限制，逐一拆分长字符串和 f-string；嵌套 `with patch.object` 需合并为单 `with` 语句

### 测试覆盖率提升

- **85% → 92%**: 为 `translator.py` 补充 `translate_batch` 多种场景（空列表、纯空白、全缓存、去重、混合、超时、异常、KeyboardInterrupt）
- **92% → 97%**: 补充 `main.py` CLI 测试（token 标志、quiet 重定向、KeyboardInterrupt、通用异常、HTTP 错误）、stats 模式测试、`ask_partial` 交互测试
- **97% → 100%**: 添加子进程测试 `TestModuleLevelStartup` 覆盖模块级 `import` 失败和 MSYS2 警告分支
- **剩余 8 行无法覆盖**: 模块级 `try/except ImportError` 和 `if __name__ == '__main__'` 只能在子进程中触发，coverage.py 无法跨进程追踪，使用 `# pragma: no cover` 标注并注释原因
- **测试数量**: 71 → 105 → 120 → **124**

### Pre-commit 钩子

- 6 个本地钩子，全部 `language: system`，调用 `py -3`
- `update-docs` 钩子自动同步 README.md / CLAUDE.md 中的 auto-gen 段落
- `unit-tests` 钩子运行 `run_tests.py --coverage`，生成 HTML 报告

### CI 工作流

- `.github/workflows/ci.yml`: push to main / PR 触发
- 步骤: ruff format --check → ruff check → pytest
- 使用 Python 3.13, ubuntu-latest

### 文档自动生成 (`update_docs.py`)

- 从源码提取数据更新 README.md 和 CLAUDE.md 的 `<!-- AUTO-GEN: ... -->` 段落
- 提取内容: 分类表（classifier.py）→ CLI 参数表（main.py）→ HQ 检测规则（main.py）→ 项目结构（文件列表）→ 测试统计（test_all.py AST 解析）→ 依赖表（pyproject.toml）
- 使用 AST 解析测试类/方法数量，正则提取 KEYWORDS 字典和 argparse 定义

---

## 2026-07-22 — 初版制作

### 项目初始化

- 创建 5 个源模块: `main.py`, `github_api.py`, `translator.py`, `classifier.py`, `report.py`
- 架构: CLI 入口 (`main.py`) → 数据获取 (`github_api.py`) → 翻译 (`translator.py`) → 分类 (`classifier.py`) → 报告 (`report.py`)

### 设计决策

- **分类优先级**: KEYWORDS 字典顺序 = 匹配优先级，Bug 最先、Documentation 最后
- **词边界匹配**: `classify()` 使用 `re.search(r'\b' + re.escape(kw), lower)` 避免 "nit" 误匹配 "unit"
- **单例翻译器**: 全局复用 `GoogleTranslator` 实例，配合本地缓存（JSON 文件）减少 API 调用
- **stderr/stdout 分离**: 进度输出到 stderr，报告路径输出到 stdout，`--quiet` 关闭 stderr 方便脚本管道
- **高质量评论**: 80 字符 OR 3 个信号词，双条件任一满足
- **三类评论来源**: Review 正文 + Inline 评论 + Issue 评论，通过 `is_review_body` / `is_issue_comment` / `is_inline` 区分
- **文件名含语言后缀**: `pr_{owner}_{repo}_{n}_review_{lang}.md`

### 测试

- 初始 71 个测试，覆盖: `github_api`(14) / `translator`(2) / `classifier`(18) / `report`(11) / `main`(12) / edge cases(6) / CLI lang(4) / stats(2) / report lang label(2)
- `run_tests.py` 支持 `--watch` 文件监控模式

### 依赖

- `requests>=2.28` — HTTP 请求
- `deep-translator>=1.11` — Google Translate
- Python >=3.10
- 无其他第三方依赖（刻意保持轻量，不使用 rich/tqdm/click）

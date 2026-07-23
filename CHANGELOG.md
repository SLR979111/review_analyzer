# 更新日志 (Changelog)

本文档记录项目的所有重要变更，遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 格式。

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

## [1.0.0] — 2026-07-22

### 新增
- 首次发布：GitHub PR Review Analyzer
- GitHub REST API v3 客户端（`github_api.py`），支持分页获取 reviews / inline comments / issue comments
- Google Translate 英→中翻译模块（`translator.py`），含本地缓存
- 关键词分类器（`classifier.py`），7 个类别（Bug / Style / Naming / Performance / Design / Testing / Other）
- Markdown 报告生成（`report.py`），中英双语支持
- CLI 入口（`main.py`），含进度显示、`--stats` 模式、高质量评论检测
- 单元测试 71 个，覆盖所有模块
- `run_tests.py` 测试运行器，支持 `--watch` 文件监控模式

[1.0.1]: https://github.com/slr/review_analyzer/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/slr/review_analyzer/releases/tag/v1.0.0

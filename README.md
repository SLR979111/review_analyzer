# GitHub PR Review Analyzer

自动获取 GitHub Pull Request 的所有 Review 评论，翻译成中文，自动分类，标记高质量评论，并生成结构化 Markdown 报告。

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

> **注意：** `pip install -e .` 需要 `setuptools>=64` 和 `wheel`。如果安装失败，先升级 setuptools：
> ```bash
> pip install --upgrade setuptools wheel
> ```

**Windows 用户：** 如果 `pr-review` 命令不可用，确认 Python Scripts 目录在 PATH 中：

```powershell
# 检查
echo $env:PATH

# 通常在这个路径（需要加入 PATH）：
# C:\Users\<用户名>\AppData\Local\Programs\Python\Python313\Scripts
```

## 命令行参数

| 参数               | 说明                                   |
| ---------------- | ------------------------------------ |
| `url`            | （必填）GitHub PR URL                    |
| `-e`             | 输出英文报告                               |
| `-c`             | 输出中文报告（**默认**）                       |
| `--output, -o`   | 输出目录，默认 `./output/`                  |
| `--token, -t`    | GitHub Token，也可用 `GITHUB_TOKEN` 环境变量 |
| `--no-translate` | 跳过中文翻译，加速执行                          |
| `--verbose, -v`  | 显示详细获取过程                             |
| `--quiet, -q`    | 静默模式，仅输出报告路径（stdout）                   |
| `--stats`        | 统计模式，输出统计摘要至 stdout，不生成报告文件             |

## 分类标准

每条评论根据关键词匹配自动归类，**首个匹配的类别生效**（按优先级从上到下）：

| 类别          | 关键词                                                                                           | 说明                  |
| ----------- | --------------------------------------------------------------------------------------------- | ------------------- |
| Bug         | `bug`, `crash`, `null`, `overflow`, `wrong`, `incorrect`, `missing`, `should`, `must`, `need` | 缺陷、逻辑错误、空指针、必须修复的问题 |
| Style       | `nit`, `indent`, `space`, `format`, `whitespace`                                              | 代码风格、缩进、空格、格式化      |
| Performance | `cache`, `slow`, `performance`, `alloc`, `memory`                                             | 性能优化、内存分配、缓存        |
| Testing     | `test`, `unit`, `coverage`, `verify`                                                          | 测试相关、覆盖率            |
| Design      | `refactor`, `interface`, `api`, `architecture`                                                | 架构设计、接口、重构建议        |
| Naming      | `rename`, `naming`, `name`                                                                    | 变量/函数命名             |
| Other       | （无匹配）                                                                                         | 未归类的评论              |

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

- 评论正文 **超过 80 个字符**
- 评论中包含 **至少 3 个** 信号关键词：`should`, `because`, `otherwise`, `consider`, `must`, `need`, `avoid`, `never`, `always`, `ensure`, `prevent`, `recommend`, `suggest`, `instead`, `however`, `therefore`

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

```
review_analyzer/
├── main.py           # 入口，命令行解析，流程编排
├── github_api.py     # GitHub REST API 客户端
├── translator.py     # 英文 → 中文翻译
├── classifier.py     # 评论分类器（可自定义关键词）
├── report.py         # Markdown 报告生成（支持中/英双语，文件名含语言后缀）
├── test_all.py       # 单元测试（71 个）
├── requirements.txt  # 依赖声明
├── pyproject.toml    # pip install -e 配置
├── output/           # 报告输出目录
└── README.md
```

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

## AI 使用声明

本项目部分代码由 AI 辅助生成（Claude Code / Anthropic Claude），包括但不限于：

- 评论分类器（`classifier.py`）的关键词匹配逻辑
- 报告生成器（`report.py`）的 Markdown 模板
- GitHub API 客户端（`github_api.py`）的分页请求
- 翻译模块（`translator.py`）的封装

所有 AI 生成代码均已经过测试验证。如需修改本项目，建议先阅读 `CLAUDE.md` 了解项目结构和设计决策，以便 AI 工具更好地理解上下文。

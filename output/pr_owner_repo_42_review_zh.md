# PR Review 分析报告

> **中文** | 生成时间: 2026-07-22 16:32:42

## PR 概览

| Field | Value |
|-------|-------|
| **标题** | [Test PR](https://github.com/owner/repo/pull/42) |
| **作者** | @testuser |
| **状态** | open |
| **创建时间** | 2026-07-01T12:00:00Z |
| **评论总数** | 4 |
| **高质量评论** | 0 |

### PR 描述

Test body

## 评论统计

| 类别 | 数量 | 占比 |
|----------|-------|------------|
| 🐛 Bug | 3 | 75.0% |
| 🎨 Style | 1 | 25.0% |
| 🏷️ Naming | 0 | 0.0% |
| ⚡ Performance | 0 | 0.0% |
| 🏗️ Design | 0 | 0.0% |
| 🧪 Testing | 0 | 0.0% |
| 📝 Documentation | 0 | 0.0% |
| 💬 Other | 0 | 0.0% |

### 分布

🐛 **Bug** (3): ██████████████████████████████
🎨 **Style** (1): ██████████

## 活跃评论者（2+ 条评论）

| 评论者 | 数量 |
|------|-------|
| @reviewer1 | 2 |

## 按类别分类的评论

- [🐛 Bug](#bug) (3 条评论)
- [🎨 Style](#style) (1 条评论)
- [🏷️ Naming](#naming) (0 条评论)
- [⚡ Performance](#performance) (0 条评论)
- [🏗️ Design](#design) (0 条评论)
- [🧪 Testing](#testing) (0 条评论)
- [📝 Documentation](#documentation) (0 条评论)
- [💬 Other](#other) (0 条评论)

### 🐛 Bug

*3 条评论*

---
#### #1 — @reviewer1

- **类型:** Review 正文
- **Review URL:** https://github.com/owner/repo/pull/42#review-1
- **发布时间:** 2026-07-03T10:00:00Z

<details open>
<summary><b>英文原文</b></summary>

This review looks buggy and should be fixed

</details>

<details>
<summary><b>中文翻译</b></summary>

翻译文本

</details>

---
#### #2 — @reviewer1

- **类型:** 行内评论
- **文件:** `src/main.py`
- **行:** 42
- **Comment URL:** https://github.com/owner/repo/pull/42#discussion-100
- **发布时间:** 2026-07-03T13:00:00Z

<details open>
<summary><b>英文原文</b></summary>

This should handle null values

</details>

<details>
<summary><b>中文翻译</b></summary>

翻译文本

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -1,3 +1,3 @@
```

</details>

---
#### #3 — @testuser

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/owner/repo/pull/42#issuecomment-200
- **发布时间:** 2026-07-04T09:00:00Z

<details open>
<summary><b>英文原文</b></summary>

Thanks for the review! I've addressed the null check issue.

</details>

<details>
<summary><b>中文翻译</b></summary>

翻译文本

</details>


### 🎨 Style

*1 条评论*

---
#### #4 — @reviewer2

- **类型:** Review 正文
- **Review URL:** https://github.com/owner/repo/pull/42#review-2
- **发布时间:** 2026-07-03T11:00:00Z

<details open>
<summary><b>英文原文</b></summary>

nit: please format this properly

</details>

<details>
<summary><b>中文翻译</b></summary>

翻译文本

</details>


---

## 分类标准

| 类别 | 关键词 |
|------|----------|
| 🐛 Bug | `bug`, `crash`, `null`, `overflow`, `wrong`, `incorrect`, `missing`, `should`, `must`, `need` |
| 🎨 Style | `nit`, `indent`, `space`, `format`, `whitespace` |
| ⚡ Performance | `cache`, `slow`, `performance`, `alloc`, `memory` |
| 🧪 Testing | `test`, `unit`, `coverage`, `verify` |
| 🏗️ Design | `refactor`, `interface`, `api`, `architecture` |
| 🏷️ Naming | `rename`, `naming`, `name` |
| 📝 Documentation | `doc`, `document`, `readme`, `comment`, `manual`, `help text` |
| 💬 Other | (none matched) |

### 如何修改分类标准

编辑 `classifier.py` 中的 `KEYWORDS` 字典，添加或删除关键词即可。每个类别按优先级顺序检查，首个匹配的类别生效。

---

*报告由 PR Review Analyzer 生成 • [owner/repo#42](https://github.com/owner/repo/pull/42)*

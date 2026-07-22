# PR Review 分析报告

> **中文** | 生成时间: 2026-07-22 16:36:21

## PR 概览

| Field | Value |
|-------|-------|
| **标题** | [Adds support for the IPFS protocols:](https://github.com/curl/curl/pull/8805) |
| **作者** | @markg85 |
| **状态** | closed |
| **创建时间** | 2022-05-05T16:47:01Z |
| **评论总数** | 285 |
| **高质量评论** | 220 |

### PR 描述

This is definitely a **WIP** branch.
It adds support for the IPFS protocols (`ipfs://` and `ipns://`).

This code seems to be working already so now i'm looking for feedback to tidy it up for the eventual merger in curl.

## 评论统计

| 类别 | 数量 | 占比 |
|----------|-------|------------|
| 🐛 Bug | 114 | 40.0% |
| 🎨 Style | 9 | 3.2% |
| 🏷️ Naming | 2 | 0.7% |
| ⚡ Performance | 10 | 3.5% |
| 🏗️ Design | 1 | 0.4% |
| 🧪 Testing | 36 | 12.6% |
| 📝 Documentation | 17 | 6.0% |
| 💬 Other | 96 | 33.7% |

### 分布

🐛 **Bug** (114): ████████████████
🎨 **Style** (9): █
🏷️ **Naming** (2): 
⚡ **Performance** (10): █
🏗️ **Design** (1): 
🧪 **Testing** (36): █████
📝 **Documentation** (17): ██
💬 **Other** (96): █████████████

## 活跃评论者（2+ 条评论）

| 评论者 | 数量 |
|------|-------|
| @markg85 | 128 |
| @bagder | 113 |
| @lidel | 11 |
| @jzakrzewski | 6 |
| @dfandrich | 6 |
| @github-advanced-security[bot] | 4 |
| @sonatype-lift[bot] | 3 |
| @ShadowJonathan | 2 |
| @anka-213 | 2 |
| @DemiMarie | 2 |
| @monnerat | 2 |
| @bitplane | 2 |
| @marek22k | 2 |

## 按类别分类的评论

- [🐛 Bug](#bug) (114 条评论)
- [🎨 Style](#style) (9 条评论)
- [🏷️ Naming](#naming) (2 条评论)
- [⚡ Performance](#performance) (10 条评论)
- [🏗️ Design](#design) (1 条评论)
- [🧪 Testing](#testing) (36 条评论)
- [📝 Documentation](#documentation) (17 条评论)
- [💬 Other](#other) (96 条评论)
- [★ 高质量评论](#high-quality) (220 条评论)

### 🐛 Bug

*114 条评论*

---
#### #1 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 707
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866513238
- **发布时间:** 2022-05-06T06:04:23Z

<details open>
<summary><b>英文原文</b></summary>

Note that this returns allocated memory that needs to be freed.

</details>

<details>
<summary><b>中文翻译</b></summary>

请注意，这会返回需要释放的已分配内存。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
```

</details>

---
#### #2 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 701
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866513363
- **发布时间:** 2022-05-06T06:04:42Z

<details open>
<summary><b>英文原文</b></summary>

This can return NULL on failure that you need to handle.

</details>

<details>
<summary><b>中文翻译</b></summary>

如果您需要处理失败，这可能会返回 NULL。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
```

</details>

---
#### #3 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 710
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866513495
- **发布时间:** 2022-05-06T06:05:00Z

<details open>
<summary><b>英文原文</b></summary>

This might return NULL.

Also, finding home via HOME only seems too naive, see how we use `findfile()` for this elsewhere. Shouldn't this be similar?

</details>

<details>
<summary><b>中文翻译</b></summary>

这可能会返回 NULL。

另外，仅通过 HOME 找到家似乎太天真了，看看我们在其他地方如何使用“findfile()”。这不应该是类似的吗？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
```

</details>

---
#### #4 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 684
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866513604
- **发布时间:** 2022-05-06T06:05:15Z

<details open>
<summary><b>英文原文</b></summary>

This might return NULL

</details>

<details>
<summary><b>中文翻译</b></summary>

这可能会返回 NULL

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
```

</details>

---
#### #5 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 728
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866515965
- **发布时间:** 2022-05-06T06:10:48Z

<details open>
<summary><b>英文原文</b></summary>

You already checked the scheme when this function is invoked, do you really need to add an extra (inferior because you shouldn't assume URL syntax) check here?

</details>

<details>
<summary><b>中文翻译</b></summary>

当调用此函数时，您已经检查了方案，是否真的需要在此处添加额外的（较差的，因为您不应该假设 URL 语法）检查？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
```

</details>

---
#### #6 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866516455
- **发布时间:** 2022-05-06T06:11:50Z

<details open>
<summary><b>英文原文</b></summary>

You should not assume that the URL starts with 7 bytes. Think a URL with a "bad" number of slashes. You must properly parse the URL or use already parsed/extracted components.

</details>

<details>
<summary><b>中文翻译</b></summary>

您不应假设 URL 以 7 个字节开头。想象一个带有“错误”数量斜杠的 URL。您必须正确解析 URL 或使用已解析/提取的组件。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
```

</details>

---
#### #7 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 753
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866517250
- **发布时间:** 2022-05-06T06:13:40Z

<details open>
<summary><b>英文原文</b></summary>

Why is IPFS so magic that it needs followlocation explicitly set? What if the user wants to check the first response only?

</details>

<details>
<summary><b>中文翻译</b></summary>

为什么 IPFS 如此神奇，需要显式设置 followlocation？如果用户只想检查第一个响应怎么办？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
+  urlbuffer = aprintf("%s%s/%s", gateway, protocol, everything_after_scheme);
+
+  *url = urlbuffer; /* use our new URL instead! */
+}
+
 /*
  * Return the proto bit for the scheme used in the given URL
  */
-static long url_proto(char *url)
+static long url_proto(char **url, struct OperationConfig *config)
 {
   CURLU *uh = curl_url();
   long proto = 0;
+
+  /* Before we do anything, see if we need to reqrite the URL.*/
+  if(curl_strnequal(*url, "ipfs", 4) || curl_strnequal(*url, "ipns", 4)) {
+    ipfs_url_rewrite(url);
+    config->followlocation = TRUE;
```

</details>

---
#### #8 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 757
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866518233
- **发布时间:** 2022-05-06T06:15:50Z

<details open>
<summary><b>英文原文</b></summary>

Shouldn't this now check `*url` ?

</details>

<details>
<summary><b>中文翻译</b></summary>

现在不应该检查 `*url` 吗？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
+  urlbuffer = aprintf("%s%s/%s", gateway, protocol, everything_after_scheme);
+
+  *url = urlbuffer; /* use our new URL instead! */
+}
+
 /*
  * Return the proto bit for the scheme used in the given URL
  */
-static long url_proto(char *url)
+static long url_proto(char **url, struct OperationConfig *config)
 {
   CURLU *uh = curl_url();
   long proto = 0;
+
+  /* Before we do anything, see if we need to reqrite the URL.*/
+  if(curl_strnequal(*url, "ipfs", 4) || curl_strnequal(*url, "ipns", 4)) {
+    ipfs_url_rewrite(url);
+    config->followlocation = TRUE;
+  }
+
   if(uh) {
     if(url) {
```

</details>

---
#### #9 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 740
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r930153218
- **发布时间:** 2022-07-26T16:05:03Z

<details open>
<summary><b>英文原文</b></summary>

The "spec" is here: https://github.com/ipfs/kubo/issues/8847
To be fair here, the IPFS reference implementation (kubo) doesn't implement this yet. It will soon as other applications are already reliant on this and it follows the same logic as the IPFS API file, which is described here https://github.com/ipfs/specs/blob/main/REPO_FS.md#api

This file will always be generated. If there's white-space it's a bug or a user error.

</details>

<details>
<summary><b>中文翻译</b></summary>

“规范”在这里：https://github.com/ipfs/kubo/issues/8847
公平地说，IPFS 参考实现 (kubo) 尚未实现此功能。当其他应用程序已经依赖于此并且它遵循与 IPFS API 文件相同的逻辑时，它很快就会出现，如下所述 https://github.com/ipfs/specs/blob/main/REPO_FS.md#api

该文件将始终生成。如果存在空格，则表明存在错误或用户错误。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
```

</details>

---
#### #10 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r930165829
- **发布时间:** 2022-07-26T16:12:40Z

<details open>
<summary><b>英文原文</b></summary>

Right, this is where tooling and library logic really overlap. If the curl library were to be adjusted to recognize the ipfs and ipns protocols properly then i could've just used that logic to determine a proper url.

We - sorta - decided this stuff should be in the tooling side for IPFS by which i assume i need to rewrite a (small) part of the url parsing logic to make sure it's a "valid enough" url. Aka, starts with ipfs://<something> or ipns://<something>

</details>

<details>
<summary><b>中文翻译</b></summary>

是的，这就是工具和库逻辑真正重叠的地方。如果要调整curl库以正确识别ipfs和ipns协议，那么我可以使用该逻辑来确定正确的url。

我们 - 有点 - 决定这个东西应该在 IPFS 的工具方面，我认为我需要重写 url 解析逻辑的（小）部分，以确保它是一个“足够有效”的 url。又名，以 ipfs://<something> 或 ipns://<something> 开头

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
```

</details>

---
#### #11 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 728
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r930166555
- **发布时间:** 2022-07-26T16:13:25Z

<details open>
<summary><b>英文原文</b></summary>

Agreed. I do need some checks but this one is perhaps a bit too "loose".

</details>

<details>
<summary><b>中文翻译</b></summary>

同意。我确实需要一些检查，但这个可能有点太“宽松”。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
```

</details>

---
#### #12 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r930476626
- **发布时间:** 2022-07-26T22:56:11Z

<details open>
<summary><b>英文原文</b></summary>

Feel free to give me a hint at which function i should look ;)

</details>

<details>
<summary><b>中文翻译</b></summary>

请随意给我一个提示，告诉我应该查看哪个函数；）

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
```

</details>

---
#### #13 — @sonatype-lift[bot] ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 782
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r931488585
- **发布时间:** 2022-07-27T19:02:38Z

<details open>
<summary><b>英文原文</b></summary>

*no_goto_after_target_label:*  Goto is immediately followed by the target label

---

Reply with *"**@sonatype-lift help**"* for info about LiftBot commands.
Reply with *"**@sonatype-lift ignore**"* to tell LiftBot to leave out the above finding from this PR.
Reply with *"**@sonatype-lift ignoreall**"* to tell LiftBot to leave out all the findings from this PR and from the status bar in Github.

When talking to LiftBot, you need to **refresh** the page to see its response. [Click here](https://help.sonatype.com/lift/talking-to-lift) to get to know more about LiftBot commands.

---

Was this a good recommendation?
[ [🙁 Not relevant](https://www.sonatype.com/lift-comment-rating?comment=305584958&lift_comment_rating=1) ] - [ [😕 Won't fix](https://www.sonatype.com/lift-comment-rating?comment=305584958&lift_comment_rating=2) ] - [ [😑 Not critical, will fix](https://www.sonatype.com/lift-comment-rating?comment=305584958&lift_comment_rating=3) ] - [ [🙂 Critical, will fix](https://www.sonatype.com/lift-comment-rating?comment=305584958&lift_comment_rating=4) ] - [ [😊 Critical, fixing now](https://www.sonatype.com/lift-comment-rating?comment=305584958&lift_comment_rating=5) ]

</details>

<details>
<summary><b>中文翻译</b></summary>

*no_goto_after_target_label:* Goto 后面紧跟着目标标签

---

请回复 *"**@sonatype-lift help**"* 以获取有关 LiftBot 命令的信息。
回复 *"**@sonatype-liftignore**"* 告诉 LiftBot 从此 PR 中删除上述发现。
回复 *"**@sonatype-liftignoreall**"* 告诉 LiftBot 忽略此 PR 和 Github 状态栏中的所有发现结果。

与 LiftBot 对话时，您需要**刷新**页面才能看到其响应。 [单击此处](https://help.sonatype.com/lift/talking-to-lift) 了解有关 LiftBot 命令的更多信息。

---

这是一个好的建议吗？
[ [🙁 不相关](https://www.sonatype.com/lift-comment- rating?comment=305584958&lift_comment_ rating=1) ] - [ [😕 不会修复](https://www.sonatype.com/lift-comment- rating?comment=305584958&lift_comment_ rating=2) ] - [ [😑 不重要，将修复](https://www.sonatype.com/lift-comment- rating?comment=305584958&lift_comment_ rating=3) ] - [ [🙂 严重，将修复](https://www.sonatype.com/lift-comment- rating?comment=305584958&lift_comment_ rating=4) ] - [[😊 严重，修复现在](https://www.sonatype.com/lift-comment- rating?comment=305584958&lift_comment_ rating=5) ]

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,21 +656,172 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char **protocol, char **url)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  gateway = ipfs_gateway();
+  if(!gateway) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+     | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+    goto clean;
+  }
+
+  pathbuffer = aprintf("%s/%s", *protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+     != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, &*url, CURLU_URLENCODE)
+     != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_SCHEME, &*protocol, CURLU_DEFAULT_SCHEME)
+     != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+  goto clean;
```

</details>

---
#### #14 — @lidel ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 753
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r933311917
- **发布时间:** 2022-07-29T14:08:31Z

<details open>
<summary><b>英文原文</b></summary>

@bagder there are two types of public gateways that can be used here: 
- [path gateway](https://docs.ipfs.tech/how-to/address-ipfs-on-web/#path-gateway) 
  - `GET https://ipfs.io/ipfs/<cid>/path/to/file.jpg` returns the data
- [subdomain gateway](https://docs.ipfs.tech/how-to/address-ipfs-on-web/#subdomain-gateway)
  - `GET https://dweb.link/ipfs/<cid>/path/to/file.jpg` returns HTTP 301 to a subdomain  `https://<cid>.ipfs.dweb.link/path/to/file.jpg`
    - This is why we suggest following redirects by default: it allows a subdomain gateway to be used as a drop-in replacement for path one, making client implementations less complex.
  

In my mind, following the redirect here can be seen as an UX feature: the curl user should be able to use any of the gateways from  [public gateway list](https://ipfs.github.io/public-gateway-checker/), no matter what the "Origin" column shows (it has no meaning outside web browsers).

If we don't redirect by default, then it is not the end of the world, but every tutorial and document will have to use `curl -L ipfs://<cid>` to avoid issues with subdomain gateways.

</details>

<details>
<summary><b>中文翻译</b></summary>

@bagder 这里可以使用两种类型的公共网关： 
- [路径网关](https://docs.ipfs.tech/how-to/address-ipfs-on-web/#path-gateway) 
  - `GET https://ipfs.io/ipfs/<cid>/path/to/file.jpg` 返回数据
- [子域网关](https://docs.ipfs.tech/how-to/address-ipfs-on-web/#subdomain-gateway)
  - `GET https://dweb.link/ipfs/<cid>/path/to/file.jpg` 将 HTTP 301 返回到子域 `https://<cid>.ipfs.dweb.link/path/to/file.jpg`
    - 这就是为什么我们建议默认遵循重定向：它允许使用子域网关作为路径一的直接替代品，从而使客户端实现不那么复杂。
  

在我看来，遵循这里的重定向可以被视为一个用户体验功能：curl 用户应该能够使用[公共网关列表](https://ipfs.github.io/public-gateway-checker/)中的任何网关，无论“Origin”列显示什么（它在网络浏览器之外没有任何意义）。

如果我们默认不重定向，那么这并不是世界末日，但每个教程和文档都必须使用“curl -L ipfs://<cid>”来避免子域网关出现问题。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
+  urlbuffer = aprintf("%s%s/%s", gateway, protocol, everything_after_scheme);
+
+  *url = urlbuffer; /* use our new URL instead! */
+}
+
 /*
  * Return the proto bit for the scheme used in the given URL
  */
-static long url_proto(char *url)
+static long url_proto(char **url, struct OperationConfig *config)
 {
   CURLU *uh = curl_url();
   long proto = 0;
+
+  /* Before we do anything, see if we need to reqrite the URL.*/
+  if(curl_strnequal(*url, "ipfs", 4) || curl_strnequal(*url, "ipns", 4)) {
+    ipfs_url_rewrite(url);
+    config->followlocation = TRUE;
```

</details>

---
#### #15 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 753
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r935670749
- **发布时间:** 2022-08-02T14:30:46Z

<details open>
<summary><b>英文原文</b></summary>

The redirect example above is another way for the default gateway to snoop and tamper with IPFS traffic and I would imagine that users would not like that as a default behavior and I do not want to push innocent users into that without big warning signs. I don't think examples should use `-L`, they should recommend not using redirect gateways as they make users lose their privacy and more.

</details>

<details>
<summary><b>中文翻译</b></summary>

上面的重定向示例是默认网关窥探和篡改 IPFS 流量的另一种方式，我想用户不会喜欢这种默认行为，而且我不想在没有大警告信号的情况下将无辜的用户推入这种行为。我认为示例不应该使用“-L”，他们应该建议不要使用重定向网关，因为它们会使用户失去隐私等。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
+  urlbuffer = aprintf("%s%s/%s", gateway, protocol, everything_after_scheme);
+
+  *url = urlbuffer; /* use our new URL instead! */
+}
+
 /*
  * Return the proto bit for the scheme used in the given URL
  */
-static long url_proto(char *url)
+static long url_proto(char **url, struct OperationConfig *config)
 {
   CURLU *uh = curl_url();
   long proto = 0;
+
+  /* Before we do anything, see if we need to reqrite the URL.*/
+  if(curl_strnequal(*url, "ipfs", 4) || curl_strnequal(*url, "ipns", 4)) {
+    ipfs_url_rewrite(url);
+    config->followlocation = TRUE;
```

</details>

---
#### #16 — @lidel ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 753
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r943468392
- **发布时间:** 2022-08-11T13:12:18Z

<details open>
<summary><b>英文原文</b></summary>

Thank you, this is a good mental model to follow.  Our examples won't have `-L`.

We can't do much about public gateway snooping on users (yet), but when it comes to tampering (MITM), the need for trusting gateway can be eliminated by requesting verifiable response types:   (https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless)

### Verifiable retrieval with curl

In case of `curl`, trustless retrieval of a directory is possible by requesting CID as a CAR stream and piping it into a tool that verifies content hashes.  Does not need to be a full IPFS node, could be CLI util like  [`ipfs-car`](https://www.npmjs.com/package/ipfs-car):

```console
$ curl "https://ipfs.io/ipfs/bafybeidd2gyhagleh47qeg77xqndy2qy3yzn4vkxmk775bg2t5lpuy7pcu?format=car" | ipfs-car
$ cd bafybeidd2gyhagleh47qeg77xqndy2qy3yzn4vkxmk775bg2t5lpuy7pcu
```

</details>

<details>
<summary><b>中文翻译</b></summary>

谢谢，这是一个值得遵循的良好心理模型。  我们的示例不会有“-L”。

我们目前还不能对用户的公共网关窥探做太多事情，但是当涉及到篡改（MITM）时，可以通过请求可验证的响应类型来消除对信任网关的需求：（https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless）

### 使用curl进行可验证的检索

在“curl”的情况下，通过请求 CID 作为 CAR 流并将其传输到验证内容哈希的工具中，可以对目录进行不信任检索。  不需要是完整的 IPFS 节点，可以是像 [`ipfs-car`](https://www.npmjs.com/package/ipfs-car) 这样的 CLI 实用程序：

``控制台
$curl“https://ipfs.io/ipfs/bafybeidd2gyhagleh47qeg77xqndy2qy3yzn4vkxmk775bg2t5lpuy7pcu?format=car”| ipfs汽车
$ cd bafybeidd2gyhagleh47qeg77xqndy2qy3yzn4vkxmk775bg2t5lpuy7pcu
````

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
+  urlbuffer = aprintf("%s%s/%s", gateway, protocol, everything_after_scheme);
+
+  *url = urlbuffer; /* use our new URL instead! */
+}
+
 /*
  * Return the proto bit for the scheme used in the given URL
  */
-static long url_proto(char *url)
+static long url_proto(char **url, struct OperationConfig *config)
 {
   CURLU *uh = curl_url();
   long proto = 0;
+
+  /* Before we do anything, see if we need to reqrite the URL.*/
+  if(curl_strnequal(*url, "ipfs", 4) || curl_strnequal(*url, "ipns", 4)) {
+    ipfs_url_rewrite(url);
+    config->followlocation = TRUE;
```

</details>

---
#### #17 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 757
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r943525262
- **发布时间:** 2022-08-11T14:03:35Z

<details open>
<summary><b>英文原文</b></summary>

Note that we indent the "line after" to the level of the open parentheses, so the `|` there should be under the 'i' in the line above.

</details>

<details>
<summary><b>中文翻译</b></summary>

请注意，我们将“后面的行”缩进到左括号的水平，因此“|”应该位于上一行中“i”的下方。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,21 +656,171 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char **protocol, char **url)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  gateway = ipfs_gateway();
+  if(!gateway) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+     | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
```

</details>

---
#### #18 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 2
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984035118
- **发布时间:** 2022-09-29T21:25:10Z

<details open>
<summary><b>英文原文</b></summary>

You will need to extend `.github/scripts/spellcheck.words` with IPFS and IPNS at least, to please the spellchecker.

</details>

<details>
<summary><b>中文翻译</b></summary>

您需要至少使用 IPFS 和 IPNS 扩展 `.github/scripts/spellcheck.words`，以满足拼写检查器的要求。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
```

</details>

---
#### #19 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 14
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984037590
- **发布时间:** 2022-09-29T21:29:02Z

<details open>
<summary><b>英文原文</b></summary>

The gateway should be specified as a URL, preferably with a `https://` prefix, right? Maybe that should be made clearer?

Not sure if it needs to, but since that then makes a HTTPS request under the hood curl is subject to the regular certificate checks and handling, treating the gateway as a server, which also might help users to understand how to work with this.

</details>

<details>
<summary><b>中文翻译</b></summary>

网关应该指定为 URL，最好带有 `https://` 前缀，对吗？也许应该说得更清楚？

不确定是否需要，但因为那样会在幕后发出 HTTPS 请求，curl 会受到定期证书检查和处理，将网关视为服务器，这也可能有助于用户了解如何使用它。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,13 @@
+c: Copyright (C) 2022, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 7.86.0
+See-also: help manual
+Category: ipfs
+Example: --ipfs-gateway http://localhost:8080 $URL
+---
+Specifies which gateway to use for resolving ipfs:// and ipns://.
+Not specifying this argument will let cURL try to automatically
+find a local gateway in your homefolder in ~/.ipfs/gateway.
```

</details>

---
#### #20 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 9
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984073597
- **发布时间:** 2022-09-29T22:38:52Z

<details open>
<summary><b>英文原文</b></summary>

? There is no backtick in the section/line you comment on. The only one i saw (and removed locally) is the one on line 4.

Or do you mean that all "code blocks" that have \``` and end with \``` should all be removed?

</details>

<details>
<summary><b>中文翻译</b></summary>

？您评论的部分/行中没有反引号。我看到的唯一一个（并在本地删除了）是第 4 行上的那个。

或者您的意思是所有具有 \``` 并以 \``` 结尾的“代码块”都应该被删除？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
+
+In IPFS there are two protocols. IPFS and IPNS (their workings are explained in detail [here](https://docs.ipfs.tech/concepts/)). The ideal way to access data on the IPFS network is trough those protocols. For example to access the Big Buck Bunny video the ideal way to access it is like: `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+## IPFS and IPNS protocol handling
+There are various ways to access data from the IPFS network. One such way is through the concept of public "[gateways](https://docs.ipfs.tech/concepts/ipfs-gateway/#overview)". The short version is that entities can offer gateway services. An example here that is hosted by Protocol Labs (who also makes IPFS) is dweb.link and ipfs.io. Both sites expose gateway functionality. Getting a file through ipfs.io looks like this: https://ipfs.io/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+
+If you were to be [running your own IPFS node](https://docs.ipfs.tech/how-to/command-line-quick-start/) then you, by default, also have a [local gateway](https://docs.ipfs.tech/concepts/ipfs-gateway/#gateway-providers) running. In it's default configuration the earlier example would then also work in this link: http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
```

</details>

---
#### #21 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 9
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984250588
- **发布时间:** 2022-09-30T06:29:44Z

<details open>
<summary><b>英文原文</b></summary>

I mean you should write the URL within backticks:
`http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`

</details>

<details>
<summary><b>中文翻译</b></summary>

我的意思是你应该在反引号内写下 URL：
`http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
+
+In IPFS there are two protocols. IPFS and IPNS (their workings are explained in detail [here](https://docs.ipfs.tech/concepts/)). The ideal way to access data on the IPFS network is trough those protocols. For example to access the Big Buck Bunny video the ideal way to access it is like: `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+## IPFS and IPNS protocol handling
+There are various ways to access data from the IPFS network. One such way is through the concept of public "[gateways](https://docs.ipfs.tech/concepts/ipfs-gateway/#overview)". The short version is that entities can offer gateway services. An example here that is hosted by Protocol Labs (who also makes IPFS) is dweb.link and ipfs.io. Both sites expose gateway functionality. Getting a file through ipfs.io looks like this: https://ipfs.io/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+
+If you were to be [running your own IPFS node](https://docs.ipfs.tech/how-to/command-line-quick-start/) then you, by default, also have a [local gateway](https://docs.ipfs.tech/concepts/ipfs-gateway/#gateway-providers) running. In it's default configuration the earlier example would then also work in this link: http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
```

</details>

---
#### #22 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `.github/scripts/spellcheck.words`
- **行:** 174
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985455351
- **发布时间:** 2022-10-03T07:31:04Z

<details open>
<summary><b>英文原文</b></summary>

This does not seem right. It is not a word to accept I think. You should probably rather quote this correctly in the documentation.

</details>

<details>
<summary><b>中文翻译</b></summary>

这似乎不对。我认为这不是接受这个词。您可能应该在文档中正确引用这一点。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -171,6 +171,7 @@ doxygen
 drftpd
 dsa
 Dudka
+dweb
```

</details>

---
#### #23 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 867
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985470615
- **发布时间:** 2022-10-03T07:43:34Z

<details open>
<summary><b>英文原文</b></summary>

This would also match the schemes `ipfsXXXX://` and `ipnsYYYYY://`, right? I think this should use `curl_strequal()` instead.

</details>

<details>
<summary><b>中文翻译</b></summary>

这也将匹配方案“ipfsXXXX://”和“ipnsYYYYY://”，对吗？我认为这应该使用“curl_strequal()”代替。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -686,19 +686,210 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
+                    == CURLUE_OK) {
+        gateway = config->ipfs_gateway;
+    }
+    else {
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      goto clean;
+    }
+  }
+  else {
+    gateway = ipfs_gateway();
+    if(!gateway) {
+      result = CURLE_FILE_COULDNT_READ_FILE;
+      goto clean;
+    }
+
+    if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+                    | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+      goto clean;
+    }
+  }
+
+  pathbuffer = aprintf("%s/%s", protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, url, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_SCHEME, &protocol, CURLU_DEFAULT_SCHEME)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+
+clean:
+  if(gateway) {
+    curl_free(gateway);
+  }
+  if(cid) {
+    curl_free(cid);
+  }
+  if(pathbuffer) {
+    curl_free(pathbuffer);
+  }
+  if(ipfsurl) {
+    curl_url_cleanup(ipfsurl);
+  }
+
+  return result;
+}
+
 /*
  * Return the protocol token for the scheme used in the given URL
  */
-static const char *url_proto(char *url)
+static const char *url_proto(char **url,
+                             struct OperationConfig *config,
+                             struct GlobalConfig *global)
 {
   CURLU *uh = curl_url();
   const char *proto = NULL;
 
   if(uh) {
-    if(url) {
-      if(!curl_url_set(uh, CURLUPART_URL, url,
-                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)) {
+    if(*url) {
+      if(curl_url_set(uh, CURLUPART_URL, *url,
+                      CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)
+         == CURLUE_OK) {
         char *schemep = NULL;
+
+        if(curl_url_get(uh, CURLUPART_SCHEME, &schemep,
+                         CURLU_DEFAULT_SCHEME) == CURLUE_OK
+           && schemep) {
+          if(curl_strnequal(schemep, "ipfs", 4)
+             || curl_strnequal(schemep, "ipns", 4)) {
```

</details>

---
#### #24 — @lidel ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 67
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r986979571
- **发布时间:** 2022-10-04T14:55:09Z

<details open>
<summary><b>英文原文</b></summary>

@markg85 docs should mention verifiable responses, so users are aware it is a possibility:

````suggestion

## Verifiable retrieval

HTTP clients can decide how much trust and work is delegated to the gateway.  Verifying hashes locally removes the need for trusting gateway with data integrity checks, removing the surface for MITM attacks.

To enable verifiable responses, request [application/vnd.ipld.raw](https://www.iana.org/assignments/media-types/application/vnd.ipld.raw)  (raw block) or [application/vnd.ipld.car](https://www.iana.org/assignments/media-types/application/vnd.ipld.car) (multiple blocks in CAR format), and always ask for CIDs directly (`/ipfs/CID`).

[Content Addressable aRchives (CAR / .car)](https://ipld.io/specs/transport/car/) can be verified with `ipfs dag import` or a standalone  tools like [ipfs-car](https://www.npmjs.com/package/ipfs-car):

```
export IPFS_GATEWAY="https://ipfs.io" 
export CID=bafybeicklkqcnlvtiscr2hzkubjwnwjinvskffn4xorqeduft3wq7vm5u4
curl "ipfs://${CID}?format=car" | ipfs-car --root $CID --output image.jpg
```

For more information and examples, see [HTTP Gateway reference: Trustless, verifiable retrieval](https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless).

````

</details>

<details>
<summary><b>中文翻译</b></summary>

@markg85 文档应该提及可验证的响应，以便用户知道这是一种可能性：

````建议

## 可验证的检索

HTTP 客户端可以决定将多少信任和工作委托给网关。  在本地验证哈希值消除了对具有数据完整性检查的信任网关的需要，从而消除了 MITM 攻击的表面。

要启用可验证的响应，请请求 [application/vnd.ipld.raw](https://www.iana.org/assignments/media-types/application/vnd.ipld.raw)（原始块）或 [application/vnd.ipld.car](https://www.iana.org/assignments/media-types/application/vnd.ipld.car)（CAR 格式的多个块），并始终直接请求 CID (`/ipfs/CID`)。

[内容可寻址存档 (CAR / .car)](https://ipld.io/specs/transport/car/) 可以使用 `ipfs dag import` 或 [ipfs-car](https://www.npmjs.com/package/ipfs-car) 等独立工具进行验证：

````
导出 IPFS_GATEWAY="https://ipfs.io" 
导出 CID=bafybeicklkqcnlvtiscr2hzkubjwnwjinvskffn4xorqeduft3wq7vm5u4
卷曲“ipfs://${CID}?format=car”| ipfs-car --root $CID --输出 image.jpg
````

有关更多信息和示例，请参阅 [HTTP 网关参考：无需信任、可验证的检索](https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless)。

````

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
+
+In IPFS there are two protocols. IPFS and IPNS (their workings are explained in detail [here](https://docs.ipfs.tech/concepts/)). The ideal way to access data on the IPFS network is trough those protocols. For example to access the Big Buck Bunny video the ideal way to access it is like: `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+## IPFS and IPNS protocol handling
+There are various ways to access data from the IPFS network. One such way is through the concept of public "[gateways](https://docs.ipfs.tech/concepts/ipfs-gateway/#overview)". The short version is that entities can offer gateway services. An example here that is hosted by Protocol Labs (who also makes IPFS) is `dweb.link` and `ipfs.io`. Both sites expose gateway functionality. Getting a file through `ipfs.io` looks like this: `https://ipfs.io/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+If you were to be [running your own IPFS node](https://docs.ipfs.tech/how-to/command-line-quick-start/) then you, by default, also have a [local gateway](https://docs.ipfs.tech/concepts/ipfs-gateway/#gateway-providers) running. In it's default configuration the earlier example would then also work in this link: `http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+## cURL handling of the IPFS protocols
+The IPFS integration in cURL hides this gateway logic for you. So instead of providing a full url to a file on IPFS like this:
+```
+curl http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+```
+
+You can provide it with the IPFS protocol instead:
+```
+curl ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+```
+
+With the IPFS protocol way of asking a file, cURL still needs to know the gateway. cURL essentially just rewrites the IPFS based URL to a gateway URL.
+
+### IPFS_GATEWAY environment variable
+If the `IPFS_GATEWAY` environment variable is found, it's value is used as gateway.
+
+### Automatic gateway detection
+When you provide no additional details to cURL then cURL will:
+
+1. First look for the `IPFS_GATEWAY` environment variable and use that if it's set.
+2. Look for the file: `~/.ipfs/gateway`. If it can find that file then it means that you have a local gateway running and that file contains the URL to your local gateway.
+
+If cURL fails you'll be presented with an error message and a link to this page to the option most applicable to solving the issue.
+
+### --ipfs-gateway argument
+You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. cURL won't fallback to the other options if the provided gateway didn't work.
+
+## Gateway redirects
+A gateway could redirect to another place. For example, `dweb.link` redirects [path based](https://docs.ipfs.tech/how-to/address-ipfs-on-web/#path-gateway) requests to [subdomain based](https://docs.ipfs.tech/how-to/address-ipfs-on-web/#subdomain-gateway) ones. So a request to:
+```
+curl ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi --ipfs-gateway https://dweb.link
+```
+Which would be translated to:
+```
+https://dweb.link/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+```
+Will redirect to:
+```
+https://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi.ipfs.dweb.link
+```
+If you thrust this behavior from your gateway of choice then passing the `-L` option will follow the redirect.
+
```

</details>

---
#### #25 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 9
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r992016434
- **发布时间:** 2022-10-11T08:40:21Z

<details open>
<summary><b>英文原文</b></summary>

This is not a complete example. Even if we want to keep it short, shouldn't the `ipfs://` part at least get a few hash-looking letters to the right of the double-slashes?

</details>

<details>
<summary><b>中文翻译</b></summary>

这不是一个完整的示例。即使我们想保持简短，“ipfs://”部分不应该至少在双斜杠右侧添加一些看起来像散列的字母吗？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,36 @@
+c: Copyright (C) 2022, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 7.87.0
+See-also: help manual
+Category: ipfs
+Example: --ipfs-gateway $URL ipfs://
```

</details>

---
#### #26 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 7
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r992237474
- **发布时间:** 2022-10-11T12:05:38Z

<details open>
<summary><b>英文原文</b></summary>

"See-also" makes 0 sense. It's only there because it must be there. I'm fine changing it to whatever is acceptable, anything you put there won't be useful at all.

</details>

<details>
<summary><b>中文翻译</b></summary>

“另请参阅”的意义为 0。它之所以存在只是因为它必须存在。我可以把它改成任何可以接受的东西，你放在那里的任何东西都不会有用。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,36 @@
+c: Copyright (C) 2022, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 7.87.0
+See-also: help manual
```

</details>

---
#### #27 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 9
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r992239625
- **发布时间:** 2022-10-11T12:07:25Z

<details open>
<summary><b>英文原文</b></summary>

I'll add the big buck bunny hash as an example. It's open source, non affiliated and should even work when a user wants to try it out.

</details>

<details>
<summary><b>中文翻译</b></summary>

我将添加大兔子哈希作为示例。它是开源的、非附属的，甚至在用户想要尝试时也应该可以工作。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,36 @@
+c: Copyright (C) 2022, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 7.87.0
+See-also: help manual
+Category: ipfs
+Example: --ipfs-gateway $URL ipfs://
```

</details>

---
#### #28 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 36
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001969642
- **发布时间:** 2022-10-21T16:15:05Z

<details open>
<summary><b>英文原文</b></summary>

That fails your checks. A line must start with a capital letter. I'm fine calling it Curl, curl, cURL or even a mixture thereof. As long as it doesn't fail compilation.

</details>

<details>
<summary><b>中文翻译</b></summary>

那你的检查就失败了。一行必须以大写字母开头。我可以将其称为“Curl”、“curl”、“cURL”，甚至是它们的组合。只要不编译失败就可以。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -33,7 +33,7 @@ When you provide no additional details to cURL then cURL will:
 If cURL fails you'll be presented with an error message and a link to this page to the option most applicable to solving the issue.
 
 ### --ipfs-gateway argument
-You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. cURL won't fallback to the other options if the provided gateway didn't work.
+You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. CURL won't fallback to the other options if the provided gateway didn't work.
```

</details>

---
#### #29 — @github-advanced-security[bot] ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 789
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001971315
- **发布时间:** 2022-10-21T16:17:11Z

<details open>
<summary><b>英文原文</b></summary>

## Possibly wrong buffer size in string copy

Potentially unsafe call to strncpy; third argument should be size of destination.

[Show more details](https://github.com/curl/curl/security/code-scanning/163)

</details>

<details>
<summary><b>中文翻译</b></summary>

## 字符串复制中的缓冲区大小可能错误

对 strncpy 的潜在不安全调用；第三个参数应该是目的地的大小。

[显示更多详细信息](https://github.com/curl/curl/security/code-scanning/163)

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -686,22 +686,215 @@
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
+                    == CURLUE_OK) {
+        gateway = malloc(strlen(config->ipfs_gateway) + 1);
+        strncpy(gateway, config->ipfs_gateway, strlen(config->ipfs_gateway));
```

</details>

---
#### #30 — @bagder

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 36
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001975100
- **发布时间:** 2022-10-21T16:21:28Z

<details open>
<summary><b>英文原文</b></summary>

If not, the test is buggy.

</details>

<details>
<summary><b>中文翻译</b></summary>

如果没有，测试就有问题。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -33,7 +33,7 @@ When you provide no additional details to cURL then cURL will:
 If cURL fails you'll be presented with an error message and a link to this page to the option most applicable to solving the issue.
 
 ### --ipfs-gateway argument
-You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. cURL won't fallback to the other options if the provided gateway didn't work.
+You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. CURL won't fallback to the other options if the provided gateway didn't work.
```

</details>

---
#### #31 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 788
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001976642
- **发布时间:** 2022-10-21T16:23:18Z

<details open>
<summary><b>英文原文</b></summary>

malloc() can return NULL and curl needs to deal with it nicely.

</details>

<details>
<summary><b>中文翻译</b></summary>

malloc() 可以返回 NULL，curl 需要很好地处理它。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -686,22 +686,215 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
+                    == CURLUE_OK) {
+        gateway = malloc(strlen(config->ipfs_gateway) + 1);
```

</details>

---
#### #32 — @sonatype-lift[bot] ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 789
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001984603
- **发布时间:** 2022-10-21T16:33:10Z

<details open>
<summary><b>英文原文</b></summary>

*NULL_DEREFERENCE:*  pointer `gateway` last assigned on line 788 could be null and is dereferenced by call to `strncpy()` at line 789, column 9.

---

<details><summary><b>ℹ️ Learn about @sonatype-lift commands</b></summary>

You can reply with the following commands. For example, reply with ***@sonatype-lift ignoreall*** to leave out all findings.
| **Command** | **Usage** |
| ------------- | ------------- |
| `@sonatype-lift ignore` | Leave out the above finding from this PR |
| `@sonatype-lift ignoreall` | Leave out all the existing findings from this PR |
| `@sonatype-lift exclude <file\|issue\|path\|tool>` | Exclude specified `file\|issue\|path\|tool` from Lift findings by updating your config.toml file |

**Note:** When talking to LiftBot, you need to **refresh** the page to see its response.
<sub>[Click here](https://github.com/apps/sonatype-lift/installations/new) to add LiftBot to another repo.</sub></details>



---

Was this a good recommendation?
[ [🙁 Not relevant](https://www.sonatype.com/lift-comment-rating?comment=347233852&lift_comment_rating=1) ] - [ [😕 Won't fix](https://www.sonatype.com/lift-comment-rating?comment=347233852&lift_comment_rating=2) ] - [ [😑 Not critical, will fix](https://www.sonatype.com/lift-comment-rating?comment=347233852&lift_comment_rating=3) ] - [ [🙂 Critical, will fix](https://www.sonatype.com/lift-comment-rating?comment=347233852&lift_comment_rating=4) ] - [ [😊 Critical, fixing now](https://www.sonatype.com/lift-comment-rating?comment=347233852&lift_comment_rating=5) ]

</details>

<details>
<summary><b>中文翻译</b></summary>

*NULL_DEREFERENCE:* 最后在第 788 行分配的指针“gateway”可能为 null，并通过调用第 789 行第 9 列的“strncpy()”取消引用。

---

<details><summary><b>ℹ️了解@sonatype-lift命令</b></summary>

您可以使用以下命令进行回复。例如，回复 ***@sonatype-liftignoreall*** 以忽略所有结果。
| **命令** | **使用** |
| ------------- | ------------- |
| `@sonatype-lift 忽略` |忽略此 PR 中的上述发现 |
| `@sonatype-lift 忽略所有` |忽略此 PR 中的所有现有发现 |
| `@sonatype-lift 排除 <文件\|问题\|路径\|工具>` |通过更新您的 config.toml 文件，从 Lift 结果中排除指定的“file\|issue\|path\|tool” |

**注意：**与 LiftBot 对话时，您需要**刷新**页面才能看到其响应。
<sub>[单击此处](https://github.com/apps/sonatype-lift/installations/new) 将 LiftBot 添加到另一个存储库。</sub></details>



---

这是一个好的建议吗？
[🙁 不相关](https://www.sonatype.com/lift-comment- rating?comment=347233852&lift_comment_ rating=1) ] - [ [😕 不会修复](https://www.sonatype.com/lift-comment- rating?comment=347233852&lift_comment_ rating=2) ] - [ [😑 不重要，将修复](https://www.sonatype.com/lift-comment- rating?comment=347233852&lift_comment_ rating=3) ] - [ [🙂 严重，将修复](https://www.sonatype.com/lift-comment- rating?comment=347233852&lift_comment_ rating=4) ] - [[😊 严重，修复现在](https://www.sonatype.com/lift-comment- rating?comment=347233852&lift_comment_ rating=5)]

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -686,22 +686,215 @@
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
+                    == CURLUE_OK) {
+        gateway = malloc(strlen(config->ipfs_gateway) + 1);
+        strncpy(gateway, config->ipfs_gateway, strlen(config->ipfs_gateway));
```

</details>

---
#### #33 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 789
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001987196
- **发布时间:** 2022-10-21T16:35:55Z

<details open>
<summary><b>英文原文</b></summary>

For the record, disagreed. The destination is a pointer, not a buffer.
Stackoverflow thinks so too, so it must be right ;) (i'm missing a +1 though)
https://stackoverflow.com/questions/9593798/proper-way-to-copy-c-strings

</details>

<details>
<summary><b>中文翻译</b></summary>

根据记录，不同意。目标是指针，而不是缓冲区。
Stackoverflow 也这么认为，所以它一定是正确的;)（不过我错过了 +1）
https://stackoverflow.com/questions/9593798/proper-way-to-copy-c-strings

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -686,22 +686,215 @@
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
+                    == CURLUE_OK) {
+        gateway = malloc(strlen(config->ipfs_gateway) + 1);
+        strncpy(gateway, config->ipfs_gateway, strlen(config->ipfs_gateway));
```

</details>

---
#### #34 — @github-advanced-security[bot] ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 794
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001994876
- **发布时间:** 2022-10-21T16:44:32Z

<details open>
<summary><b>英文原文</b></summary>

## Possibly wrong buffer size in string copy

Potentially unsafe call to strncpy; third argument should be size of destination.

[Show more details](https://github.com/curl/curl/security/code-scanning/164)

</details>

<details>
<summary><b>中文翻译</b></summary>

## 字符串复制中的缓冲区大小可能错误

对 strncpy 的潜在不安全调用；第三个参数应该是目的地的大小。

[显示更多详细信息](https://github.com/curl/curl/security/code-scanning/164)

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -686,22 +686,220 @@
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
+                    == CURLUE_OK) {
+        gateway = malloc(strlen(config->ipfs_gateway) + 1);
+        if (!gateway) {
+          result = CURLE_BAD_FUNCTION_ARGUMENT;
+          goto clean;
+        }
+
+        strncpy(gateway, config->ipfs_gateway, strlen(config->ipfs_gateway) + 1);
```

</details>

---
#### #35 — @github-advanced-security[bot] ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 794
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1002013230
- **发布时间:** 2022-10-21T17:07:50Z

<details open>
<summary><b>英文原文</b></summary>

## Possibly wrong buffer size in string copy

Potentially unsafe call to strncpy; third argument should be size of destination.

[Show more details](https://github.com/curl/curl/security/code-scanning/165)

</details>

<details>
<summary><b>中文翻译</b></summary>

## 字符串复制中的缓冲区大小可能错误

对 strncpy 的潜在不安全调用；第三个参数应该是目的地的大小。

[显示更多详细信息](https://github.com/curl/curl/security/code-scanning/165)

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -686,22 +686,221 @@
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
+                    == CURLUE_OK) {
+        gateway = malloc(strlen(config->ipfs_gateway) + 1);
+        if (!gateway) {
+          result = CURLE_BAD_FUNCTION_ARGUMENT;
+          goto clean;
+        }
+
+        strncpy(gateway, config->ipfs_gateway,
```

</details>

---
#### #36 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 848
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1024121991
- **发布时间:** 2022-11-16T15:00:38Z

<details open>
<summary><b>英文原文</b></summary>

No need to check for NULL before calling `curl_free()`. It deals with NULL fine.

</details>

<details>
<summary><b>中文翻译</b></summary>

在调用“curl_free()”之前无需检查 NULL。它处理 NULL 很好。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -687,22 +687,222 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway,
+                    CURLU_GUESS_SCHEME)
+                    == CURLUE_OK) {
+        gateway = malloc(strlen(config->ipfs_gateway) + 1);
+        if(!gateway) {
+          result = CURLE_BAD_FUNCTION_ARGUMENT;
+          goto clean;
+        }
+
+        strncpy(gateway, config->ipfs_gateway,
+                strlen(config->ipfs_gateway) + 1);
+    }
+    else {
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      goto clean;
+    }
+  }
+  else {
+    gateway = ipfs_gateway();
+    if(!gateway) {
+      result = CURLE_FILE_COULDNT_READ_FILE;
+      goto clean;
+    }
+
+    if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+                    | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+      goto clean;
+    }
+  }
+
+  pathbuffer = aprintf("%s/%s", protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, url, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_SCHEME, &protocol, CURLU_DEFAULT_SCHEME)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+
+clean:
+  if(gateway) {
+    curl_free(gateway);
+  }
+  if(cid) {
+    curl_free(cid);
+  }
+  if(pathbuffer) {
+    curl_free(pathbuffer);
+  }
```

</details>

---
#### #37 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 712
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1030731330
- **发布时间:** 2022-11-23T17:43:25Z

<details open>
<summary><b>英文原文</b></summary>

@jzakrzewski I see. Any hint on what a proper fix is there? I can't do the strlen earlier as that will crash if `gateway` = `null` (tried it). Sure, i can put it in a scoped variable, but then i'm wondering what's better. one extra strlen or another if checking for length?

</details>

<details>
<summary><b>中文翻译</b></summary>

@jzakrzewski 我明白了。关于什么是正确的修复有任何提示吗？我不能提前执行 strlen ，因为如果 `gateway` = `null` （尝试过）就会崩溃。当然，我可以将它放在作用域变量中，但我想知道什么更好。如果检查长度，需要一个额外的 strlen 或另一个？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -687,22 +687,222 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
```

</details>

---
#### #38 — @bagder

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 6
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1280165900
- **发布时间:** 2023-08-01T06:34:17Z

<details open>
<summary><b>英文原文</b></summary>

This version number needs updating

</details>

<details>
<summary><b>中文翻译</b></summary>

该版本号需要更新

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,37 @@
+c: Copyright (C) 2023, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 8.1.3
```

</details>

---
#### #39 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 791
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1280171225
- **发布时间:** 2023-08-01T06:41:08Z

<details open>
<summary><b>英文原文</b></summary>

what if this returns NULL?

</details>

<details>
<summary><b>中文翻译</b></summary>

如果返回 NULL 怎么办？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -693,30 +693,231 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway = NULL;
+  char *ipfs_path = NULL;
+  char *gateway_composed_file_path = NULL;
+  FILE *gateway_file = NULL;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway && strlen(gateway)) {
+    char *composed_gateway = NULL;
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    composed_gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    Curl_safefree(gateway);
+    gateway = aprintf("%s", composed_gateway);
+    Curl_safefree(composed_gateway);
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    char *home = NULL;
+    home = curlx_getenv("HOME");
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", home);
+    Curl_safefree(home);
+  }
+
+  if(!ipfs_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  Curl_safefree(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char *gateway_buffer = NULL;
+
+    if((PARAM_OK == file2string(&gateway_buffer, gateway_file)) &&
+       gateway_buffer) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      Curl_safefree(gateway_buffer);
+    }
+
+    if(gateway_file)
+      fclose(gateway_file);
+
+    if(!gateway) {
+      Curl_safefree(gateway);
+      Curl_safefree(ipfs_path);
+      return NULL;
+    }
+
+    Curl_safefree(ipfs_path);
+    return gateway;
+  }
+
+  Curl_safefree(gateway);
+  Curl_safefree(ipfs_path);
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, const char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
```

</details>

---
#### #40 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 791
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1285262155
- **发布时间:** 2023-08-06T21:04:01Z

<details open>
<summary><b>英文原文</b></summary>

fireworks :)

I get it though it would be hypothetical and beyond unlikely imho. The function gets called from url_proto which itself also make such an object and only proceeds if that works.

Anyhow, guarded against it. As it should.

</details>

<details>
<summary><b>中文翻译</b></summary>

烟花:)

我明白了，尽管这只是假设，而且恕我直言，这不太可能。该函数从 url_proto 调用，它本身也生成这样一个对象，并且只有在有效时才会继续。

无论如何，还是要防备一下。正如它应该的那样。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -693,30 +693,231 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway = NULL;
+  char *ipfs_path = NULL;
+  char *gateway_composed_file_path = NULL;
+  FILE *gateway_file = NULL;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway && strlen(gateway)) {
+    char *composed_gateway = NULL;
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    composed_gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    Curl_safefree(gateway);
+    gateway = aprintf("%s", composed_gateway);
+    Curl_safefree(composed_gateway);
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    char *home = NULL;
+    home = curlx_getenv("HOME");
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", home);
+    Curl_safefree(home);
+  }
+
+  if(!ipfs_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  Curl_safefree(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char *gateway_buffer = NULL;
+
+    if((PARAM_OK == file2string(&gateway_buffer, gateway_file)) &&
+       gateway_buffer) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      Curl_safefree(gateway_buffer);
+    }
+
+    if(gateway_file)
+      fclose(gateway_file);
+
+    if(!gateway) {
+      Curl_safefree(gateway);
+      Curl_safefree(ipfs_path);
+      return NULL;
+    }
+
+    Curl_safefree(ipfs_path);
+    return gateway;
+  }
+
+  Curl_safefree(gateway);
+  Curl_safefree(ipfs_path);
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, const char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
```

</details>

---
#### #41 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `.github/scripts/spellcheck.words`
- **行:** 350
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1295516304
- **发布时间:** 2023-08-16T07:54:40Z

<details open>
<summary><b>英文原文</b></summary>

For most acronyms we decide on a single way to write them and then try to be consistent. Thanks to them being considered bad spelling when done wrong. Should we not stick to one casing for these IPFS acronyms as well?

</details>

<details>
<summary><b>中文翻译</b></summary>

对于大多数首字母缩略词，我们决定采用单一的方式来编写它们，然后尝试保持一致。感谢他们在错误时被认为是错误的拼写。我们不应该对这些 IPFS 首字母缩略词也坚持使用一种大小写吗？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -344,6 +344,12 @@ interoperable
 interoperates
 IoT
 ipadOS
+IPFS
+ipfs
+IPNS
+ipns
```

</details>

---
#### #42 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `.github/scripts/spellcheck.words`
- **行:** 352
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1295517014
- **发布时间:** 2023-08-16T07:55:16Z

<details open>
<summary><b>英文原文</b></summary>

This is clearly not a correctly spelled word! We need to find another way to not mark this as a misspell.

</details>

<details>
<summary><b>中文翻译</b></summary>

这显然不是一个正确拼写的单词！我们需要找到另一种方法来不将其标记为拼写错误。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -344,6 +344,12 @@ interoperable
 interoperates
 IoT
 ipadOS
+IPFS
+ipfs
+IPNS
+ipns
+trustless
+bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
```

</details>

---
#### #43 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `.github/scripts/spellcheck.words`
- **行:** 387
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1295555398
- **发布时间:** 2023-08-16T08:26:15Z

<details open>
<summary><b>英文原文</b></summary>

KUBO (used to be called go-ipfs) is the software name implementing the IPFS protocol stack. I thought the docs as-written had this name in it thus it made sense adding it here. But that's no longer the case in the docs so this one should go.

</details>

<details>
<summary><b>中文翻译</b></summary>

KUBO（以前称为go-ipfs）是实现IPFS协议栈的软件名称。我认为所写的文档中有这个名称，因此在这里添加它是有意义的。但文档中不再是这种情况，所以这个应该消失。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -378,6 +384,7 @@ kqueue
 Krb
 krb
 Kubernetes
+KUBO
```

</details>

---
#### #44 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 1514
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1299240805
- **发布时间:** 2023-08-19T18:56:10Z

<details open>
<summary><b>英文原文</b></summary>

Since we already check that `proto` is non-NULL three lines up, there is no need for "safe" versions here...

</details>

<details>
<summary><b>中文翻译</b></summary>

由于我们已经检查了 `proto` 是否为非 NULL 三行，因此这里不需要“安全”版本......

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -1265,7 +1503,17 @@ static CURLcode single_transfer(struct GlobalConfig *global,
         if(result)
           break;
 
-        use_proto = url_proto(per->this_url);
+
+        /* it might have a result from a previous iteration, free proto */
+        Curl_safefree(proto);
+
+        /* result is only used when for ipfs and ipns, ignored otherwise */
+        result = url_proto(&per->this_url, config, &proto);
+        if(result && proto) {
+          if(Tool_safecmp(proto, (char *) "ipfs") ||
+              Tool_safecmp(proto, (char *) "ipns"))
```

</details>

---
#### #45 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 1774
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1299240991
- **发布时间:** 2023-08-19T18:58:32Z

<details open>
<summary><b>英文原文</b></summary>

Again you first check `proto` so there is no need for "safe" checks.

</details>

<details>
<summary><b>中文翻译</b></summary>

同样，您首先检查“proto”，因此不需要“安全”检查。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -1521,27 +1769,30 @@ static CURLcode single_transfer(struct GlobalConfig *global,
         my_setopt_str(curl, CURLOPT_KEYPASSWD, config->key_passwd);
         my_setopt_str(curl, CURLOPT_PROXY_KEYPASSWD, config->proxy_key_passwd);
 
-        if(use_proto == proto_scp || use_proto == proto_sftp) {
-
-          /* SSH and SSL private key uses same command-line option */
-          /* new in libcurl 7.16.1 */
-          my_setopt_str(curl, CURLOPT_SSH_PRIVATE_KEYFILE, config->key);
-          /* new in libcurl 7.16.1 */
-          my_setopt_str(curl, CURLOPT_SSH_PUBLIC_KEYFILE, config->pubkey);
-
-          /* new in libcurl 7.17.1: SSH host key md5 checking allows us
-             to fail if we are not talking to who we think we should */
-          my_setopt_str(curl, CURLOPT_SSH_HOST_PUBLIC_KEY_MD5,
-                        config->hostpubmd5);
-
-          /* new in libcurl 7.80.0: SSH host key sha256 checking allows us
-             to fail if we are not talking to who we think we should */
-          my_setopt_str(curl, CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256,
-              config->hostpubsha256);
-
-          /* new in libcurl 7.56.0 */
-          if(config->ssh_compression)
-            my_setopt(curl, CURLOPT_SSH_COMPRESSION, 1L);
+        if(proto) {
+          if(Tool_safecmp(proto, (char *) proto_scp) ||
+              Tool_safecmp(proto, (char *) proto_sftp)) {
```

</details>

---
#### #46 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 6
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1328392082
- **发布时间:** 2023-09-18T08:25:14Z

<details open>
<summary><b>英文原文</b></summary>

You can probably bump this top `8.4.0` now, as it looks like it should merge there.

</details>

<details>
<summary><b>中文翻译</b></summary>

您现在可能可以突破这个顶部的“8.4.0”，因为它看起来应该合并到那里。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,43 @@
+c: Copyright (C) 2023, Mark Gaiser, <markg85@gmail.com>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 8.3.0
```

</details>

---
#### #47 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 888
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1328393163
- **发布时间:** 2023-09-18T08:26:09Z

<details open>
<summary><b>英文原文</b></summary>

TODO: we need to make sure the ipfs docs appear on the site on this URL. It's a job for me once this has merged.

</details>

<details>
<summary><b>中文翻译</b></summary>

TODO：我们需要确保 ipfs 文档出现在该 URL 的网站上。一旦合并，这对我来说就是一份工作。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -699,30 +697,245 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway = NULL;
+  char *ipfs_path = NULL;
+  char *gateway_composed_file_path = NULL;
+  FILE *gateway_file = NULL;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway && strlen(gateway)) {
+    char *composed_gateway = NULL;
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    composed_gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    Curl_safefree(gateway);
+    gateway = aprintf("%s", composed_gateway);
+    Curl_safefree(composed_gateway);
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    char *home = NULL;
+    home = curlx_getenv("HOME");
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", home);
+    Curl_safefree(home);
+  }
+
+  if(!ipfs_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  Curl_safefree(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char *gateway_buffer = NULL;
+
+    if((PARAM_OK == file2string(&gateway_buffer, gateway_file)) &&
+       gateway_buffer) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      Curl_safefree(gateway_buffer);
+    }
+
+    if(gateway_file)
+      fclose(gateway_file);
+
+    if(!gateway) {
+      Curl_safefree(gateway);
+      Curl_safefree(ipfs_path);
+      return NULL;
+    }
+
+    Curl_safefree(ipfs_path);
+    return gateway;
+  }
+
+  Curl_safefree(gateway);
+  Curl_safefree(ipfs_path);
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to a HTTP(S)
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, const char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  CURLUcode urlGetResult;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  if(!ipfsurl) {
+    result = CURLE_FAILED_INIT;
+    goto clean;
+  }
+
+  urlGetResult = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+
+  if(urlGetResult) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway,
+                    CURLU_GUESS_SCHEME)
+                    == CURLUE_OK) {
+      gateway = strdup(config->ipfs_gateway);
+      if(!gateway) {
+        result = CURLE_URL_MALFORMAT;
+        goto clean;
+      }
+
+    }
+    else {
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      goto clean;
+    }
+  }
+  else {
+    gateway = ipfs_gateway();
+    if(!gateway) {
+      result = CURLE_FILE_COULDNT_READ_FILE;
+      goto clean;
+    }
+
+    if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+                    | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+      goto clean;
+    }
+  }
+
+  pathbuffer = aprintf("%s/%s", protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  /* Free whatever it has now, rewriting is next */
+  Curl_safefree(*url);
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, url, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+
+clean:
+  curl_free(gateway);
+  curl_free(cid);
+  curl_free(pathbuffer);
+
+  if(ipfsurl) {
+    curl_url_cleanup(ipfsurl);
+  }
+
+  switch(result) {
+  case CURLE_URL_MALFORMAT:
+    helpf(stderr, "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Gateway-file-and-"
+          "environment-variable for more "
+          "information for more information");
+    break;
+  case CURLE_FILE_COULDNT_READ_FILE:
+    helpf(stderr, "IPFS automatic gateway detection "
+          "failure. Visit https://curl.se/docs/"
+          "ipfs.html#Malformed-gateway-URL for "
+          "more information for more "
+          "information");
+    break;
+  case CURLE_BAD_FUNCTION_ARGUMENT:
+    helpf(stderr, "--ipfs-gateway argument results in "
+          "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Malformed-gateway-URL "
+          "for more information for more "
+          "information");
```

</details>

---
#### #48 — @lidel ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 5
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1333235559
- **发布时间:** 2023-09-21T15:15:47Z

<details open>
<summary><b>英文原文</b></summary>

@bagder @markg85 this was not the case when this PR started, but we now have the majority of HTTP2IPFS semantics documented  at https://specs.ipfs.tech/http-gateways/, and we have two important content types registered at IANA.

It would be good to add this section, to convey two ways a gateway can be used (feel free to rephrase as needed):

```suggestion

## IPFS Gateways

IPFS Gateway acts as a bridge between traditional HTTP clients and IPFS.
IPFS Gateway specifications of HTTP semantics can be found [here](https://specs.ipfs.tech/http-gateways/).

### Deserialized responses

By default, a gateway acts as a bridge between traditional HTTP clients and IPFS and performs necessary hash verification and deserialization. Through such gateway, users can download files, directories, and other content-addressed data stored with IPFS or IPNS as if they were stored in a traditional web server.

### Verifiable responses

By explicitly requesting [application/vnd.ipld.raw](https://www.iana.org/assignments/media-types/application/vnd.ipld.raw) or [application/vnd.ipld.car](https://www.iana.org/assignments/media-types/application/vnd.ipld.car) responses, by means defined in [Trustless Gateway Specification](https://specs.ipfs.tech/http-gateways/trustless-gateway/), the user is able to fetch raw content-addressed data and [perform hash verification themselves](https://docs.ipfs.tech/reference/http/gateway/#trustless-verifiable-retrieval).

This enables users to use untrusted, public gateways without worrying they might return invalid/malicious bytes.

```

</details>

<details>
<summary><b>中文翻译</b></summary>

@bagder @markg85 此 PR 开始时情况并非如此，但我们现在在 https://specs.ipfs.tech/http-gateways/ 上记录了大部分 HTTP2IPFS 语义，并且我们在 IANA 注册了两种重要的内容类型。

最好添加此部分，以传达网关的两种使用方式（请根据需要随意改写）：

``建议

## IPFS 网关

IPFS网关充当传统HTTP客户端和IPFS之间的桥梁。
HTTP 语义的 IPFS 网关规范可以在[此处](https://specs.ipfs.tech/http-gateways/)找到。

### 反序列化响应

默认情况下，网关充当传统 HTTP 客户端和 IPFS 之间的桥梁，并执行必要的哈希验证和反序列化。通过这样的网关，用户可以下载使用 IPFS 或 IPNS 存储的文件、目录和其他内容寻址数据，就像存储在传统的 Web 服务器中一样。

### 可验证的响应

通过 [Trustless Gateway] 中定义的方式明确请求 [application/vnd.ipld.raw](https://www.iana.org/assignments/media-types/application/vnd.ipld.raw) 或 [application/vnd.ipld.car](https://www.iana.org/assignments/media-types/application/vnd.ipld.car) 响应规范](https://specs.ipfs.tech/http-gateways/trustless-gateway/)，用户能够获取原始内容寻址数据并[自己执行哈希验证](https://docs.ipfs.tech/reference/http/gateway/#trustless-verifying-retrieval)。

这使用户能够使用不受信任的公共网关，而不必担心它们可能返回无效/恶意字节。

````

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
+
+In IPFS there are two protocols. IPFS and IPNS (their workings are explained in detail [here](https://docs.ipfs.tech/concepts/)). The ideal way to access data on the IPFS network is trough those protocols. For example to access the Big Buck Bunny video the ideal way to access it is like: `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
```

</details>

---
#### #49 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1119952977
- **发布时间:** 2022-05-06T19:36:00Z

<details open>
<summary><b>英文原文</b></summary>

> Until we have docs and a few test cases for it, it is hard to judge if this works 100% correctly.

Sure thing!
But i do think i need a little guidance as to what you'd like to see documented and what you'd like to see tested.

For the testing, i suggest that the tests would only validate that - say - `ipfs://QmbGtJg23skhvFmu9mJiePVByhfzu5rwo74MEkVDYAmF5T` translates into the http gateway url that's detected. That could be localhost, could be a custom one, could be dweb.link. Say it's localhost that it should translate to: `http://127.0.0.1:8080/ipfs/QmbGtJg23skhvFmu9mJiePVByhfzu5rwo74MEkVDYAmF5T`

I don't think the tests should actually execute the web request!

Regarding the documentation, what exactly do you think should be documented and where would be the best place for that? I can for example document the logic in detecting the gateway.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 在我们拥有文档和一些测试用例之前，很难判断这是否 100% 正确。

当然可以！
但我确实认为我需要一些指导来了解您希望看到什么记录以及您希望看到什么进行测试。

对于测试，我建议测试仅验证 - 例如 - `ipfs://QmbGtJg23skhvFmu9mJiePVByhfzu5rwo74MEkVDYAmF5T` 转换为检测到的 http 网关 url。这可能是 localhost，可能是自定义的，也可能是 dweb.link。假设它是本地主机，它应该翻译为：`http://127.0.0.1:8080/ipfs/QmbGtJg23skhvFmu9mJiePVByhfzu5rwo74MEkVDYAmF5T`

我认为测试不应该实际执行网络请求！

关于文档，您认为应该记录哪些内容以及记录的最佳位置在哪里？例如，我可以记录检测网关的逻辑。

</details>

---
#### #50 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1197277495
- **发布时间:** 2022-07-27T19:32:05Z

<details open>
<summary><b>英文原文</b></summary>

Feel free to have a new fresh look at the latest patch.

I rewrote the url rewriting part completely to make use of curl API methods. There is now no custom parsing anymore besides the check to see if the parsed protocol is ipfs or ipns to even enter this code path to begin with.

What's still missing in the gateway detection part is a default fallback (when no gateway is found) to dweb.link. Just for reference, that site is maintained by ProtocolLabs (the creators of IPFS) and is allowed to be the fallback. Same is done on the ffmpeg side of things.

</details>

<details>
<summary><b>中文翻译</b></summary>

请随意查看最新补丁以焕然一新。

我完全重写了url重写部分以利用curl API方法。现在，除了检查解析的协议是否是 ipfs 或 ipns 之外，不再进行自定义解析，甚至可以输入此代码路径来开始。

网关检测部分仍然缺少的是 dweb.link 的默认回退（当未找到网关时）。仅供参考，该站点由 ProtocolLabs（IPFS 的创建者）维护，并且可以作为后备站点。 ffmpeg 方面也做了同样的事情。

</details>

---
#### #51 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1197435091
- **发布时间:** 2022-07-27T22:24:18Z

<details open>
<summary><b>英文原文</b></summary>

> dweb.link. ... is allowed to be the fallback

The IPFS gateway gets to see all the IPFS traffic as there is no extra security layer on top of this. Using an IPFS gateway means you blindly trust that server and its operators and allow them to see and possibly even tamper with the data (and you can't tell). It's a really big deal. I don't think we should have any "random" site out there as a default gateway without very huge warning letters and flashing alarms going off.

</details>

<details>
<summary><b>中文翻译</b></summary>

> dweb.link。 ...可以作为后备

IPFS 网关可以查看所有 IPFS 流量，因为在此之上没有额外的安全层。使用 IPFS 网关意味着您盲目信任该服务器及其运营商，并允许他们查看甚至可能篡改数据（而您无法辨别）。这确实是一件大事。我认为我们不应该有任何“随机”站点作为默认网关，除非有非常大的警告信和闪烁的警报。

</details>

---
#### #52 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1197438970
- **发布时间:** 2022-07-27T22:29:41Z

<details open>
<summary><b>英文原文</b></summary>

> I don't think we should have any "random" site out there as a default gateway without very huge warning letters and flashing alarms going off.

The intent of having this is to give an "ipfs always works" idea. As it first will want to find a local gateway and then uses dweb.link as fallback. On the ffmpeg side this concern is sort of mitigated by just printing a chunk of text as warning notifying the user that dweb.link is used and that the user really should set up a local node instead. Is such a solution acceptable for curl too?

</details>

<details>
<summary><b>中文翻译</b></summary>

> 我认为我们不应该有任何“随机”站点作为默认网关，除非有非常大的警告信和闪烁的警报。

这样做的目的是为了传达“ipfs 始终有效”的想法。因为它首先想要找到本地网关，然后使用 dweb.link 作为后备。在 ffmpeg 方面，通过打印一大块文本作为警告，通知用户使用了 dweb.link 并且用户确实应该设置本地节点，可以缓解这种担忧。这样的解决方案对于curl来说也可以接受吗？

</details>

---
#### #53 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1197477205
- **发布时间:** 2022-07-27T23:15:50Z

<details open>
<summary><b>英文原文</b></summary>

It makes me uncomfortable. The admins of that single gateway gets super powers and control over so many users' potential traffic when someone convinces ordinary users out there to run a curl command line using ipfs.

I understand the point of why someone might want to do this. I'm just not sure I agree that the method is a very good one for users ultimately. Using a gateway to access ipfs in the first place is a shaky thing, and you really should trust the gateway before you use it. I don't see how we can tell the world to trust dweb.link by default.

</details>

<details>
<summary><b>中文翻译</b></summary>

这让我很不舒服。当有人说服普通用户使用 ipfs 运行 curl 命令行时，该网关的管理员就获得了超级权力并控制了如此多用户的潜在流量。

我理解为什么有人可能想这样做的意义。我只是不确定我是否同意该方法最终对用户来说是一种非常好的方法。首先使用网关访问 ipfs 是一件不稳定的事情，在使用网关之前你确实应该信任它。我不明白我们如何告诉世界默认信任 dweb.link。

</details>

---
#### #54 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1198033672
- **发布时间:** 2022-07-28T11:46:51Z

<details open>
<summary><b>英文原文</b></summary>

I was thinking about something like that too @jzakrzewski 
When no gateway is detected curl should then probably spit out some text telling the user what to do to make it work. In there could be an example with dweb.link. It could look as simple as:
 `# IPGS_GATEWAY=https://dweb.link curl ipfs://<cid>`

What are your thoughts on that?

</details>

<details>
<summary><b>中文翻译</b></summary>

我也在想类似的事情@jzakrzewski 
当没有检测到网关时，curl 可能会吐出一些文本，告诉用户该怎么做才能使其工作。其中可能有一个 dweb.link 的示例。它可能看起来很简单：
 `# IPGS_GATEWAY=https://dweb.link curl ipfs://<cid>`

您对此有何看法？

</details>

---
#### #55 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1202538486
- **发布时间:** 2022-08-02T13:18:19Z

<details open>
<summary><b>英文原文</b></summary>

Any update here?
I'd like to finalize this patch and like to know what still needs to be done to get it in that shape.

The things i know i'm waiting on:
- How/if a fallback is done. If not at all (option a [from this post](https://github.com/curl/curl/pull/8805#issuecomment-1199427911)) then the current patch reflects this. I prefer to go for option b though.
- If the redirect option as-is in the current patch is OK?

I probably do still have to make some test cases. Not exactly sure how that's supposed to work but i'll figure that out of the functionality is agreed upon.

Is there anything i'm missing?

</details>

<details>
<summary><b>中文翻译</b></summary>

这里有更新吗？
我想完成这个补丁，并想知道还需要做什么才能使其达到这种状态。

我知道我正在等待的事情：
- 如何/是否完成后备。如果根本没有（选项a [来自这篇文章](https://github.com/curl/curl/pull/8805#issuecomment-1199427911)），那么当前的补丁反映了这一点。不过我更喜欢选择 b 选项。
- 当前补丁中的重定向选项是否可以？

我可能仍然需要做一些测试用例。不太确定它应该如何工作，但我会认为功能已达成一致。

我有什么遗漏的吗？

</details>

---
#### #56 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1202723029
- **发布时间:** 2022-08-02T14:42:47Z

<details open>
<summary><b>英文原文</b></summary>

>     * How/if a fallback is done. If not at all (option a [from this post](https://github.com/curl/curl/pull/8805#issuecomment-1199427911)) then the current patch reflects this. I prefer to go for option b though.

I would like any URLs mentioned for further documentation to go to curl.se rather than an externally controlled site/domain. That page may then refer to other sites etc, as then we can update accordingly in the future when we feel the need to.

>     * If the redirect option as-is in the current patch is OK?

I don't understand why you (as in the IPFS community) consider a simple HTTP 30x-redirect a "gateway" at all. That's just a bounce-off away to another host (that runs the real gateway), and doing that without users being fully aware of it feels borderline disingenuous. 

So no, I don't think curl should follow such redirects by default. It is almost exactly the same situation as with other HTTP redirects.

> I probably do still have to make some test cases. Not exactly sure how that's supposed to work but i'll figure that out of the functionality is agreed upon.
> 
> Is there anything i'm missing?

Docs. I think maybe `docs/URL-SYNTAX.md` could use an IPFS section that describes how it works.

</details>

<details>
<summary><b>中文翻译</b></summary>

> * 如何/是否完成后备。如果根本没有（选项a [来自这篇文章](https://github.com/curl/curl/pull/8805#issuecomment-1199427911)），那么当前的补丁反映了这一点。不过我更喜欢选择 b 选项。

我希望进一步文档中提到的任何 URL 都转到curl.se，而不是外部控制的站点/域。该页面可能会引用其他网站等，这样我们就可以在将来当我们认为有需要时进行相应更新。

> * 当前补丁中的重定向选项是否可以？

我根本不明白为什么您（如在 IPFS 社区中）将简单的 HTTP 30x 重定向视为“网关”。这只是反弹到另一台主机（运行真正的网关），在用户没有完全意识到的情况下这样做感觉有点不诚实。 

所以不，我认为curl 不应该默认遵循这样的重定向。这与其他 HTTP 重定向的情况几乎完全相同。

> 我可能还需要做一些测试用例。不太确定它应该如何工作，但我会认为功能已达成一致。
> 
> 我有什么遗漏的吗？

文档。我认为也许 `docs/URL-SYNTAX.md` 可以使用 IPFS 部分来描述它的工作原理。

</details>

---
#### #57 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1236215429
- **发布时间:** 2022-09-03T23:59:51Z

<details open>
<summary><b>英文原文</b></summary>

Getting there. I'm about to push an update here covering most things discussed thus far (tests are still missing though). What i'm working on now is the documentation part.

Earlier we said/concluded that error messages could refer to a web link on the cURL site. But while creating this it might be fine pointing to the future `docs/IPFS.md` readme file here on github?

What are your thoughts on this @bagder? On the cURL site is definitely fine by me too, but for that i would need a bit of an example of how where you want to include such information?

</details>

<details>
<summary><b>中文翻译</b></summary>

到达那里。我将在这里推送更新，涵盖迄今为止讨论的大多数内容（尽管仍然缺少测试）。我现在正在做的是文档部分。

之前我们说过/得出结论，错误消息可能引用 cURL 站点上的 Web 链接。但是，在创建此文件时，指向 github 上未来的“docs/IPFS.md”自述文件可能会更好？

你对这个@bagder 有什么看法？在 cURL 网站上我也绝对没问题，但为此我需要一些示例来说明如何在何处包含此类信息？

</details>

---
#### #58 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1236387190
- **发布时间:** 2022-09-04T17:49:19Z

<details open>
<summary><b>英文原文</b></summary>

Nice, thank you!
I'll follow that approach (curl.se/docs/ipfs.html) and thus a `docs/IPFS.md`.

I will try to keep the docs "to the point" with regards to cURL. Like explaining the gateway fallback logic should probably refer to the spec link on IPFS and not be explained on curl too as that would effectively be docs duplication between curl and IPFS.

</details>

<details>
<summary><b>中文翻译</b></summary>

很好，谢谢！
我将遵循这种方法（curl.se/docs/ipfs.html），从而创建“docs/IPFS.md”。

关于 cURL，我将尽力使文档“切中要害”。就像解释网关回退逻辑一样，应该参考 IPFS 上的规范链接，而不是在curl 上进行解释，因为这实际上是curl 和IPFS 之间的文档重复。

</details>

---
#### #59 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1258557269
- **发布时间:** 2022-09-26T20:06:32Z

<details open>
<summary><b>英文原文</b></summary>

> This PR fails many CI jobs, it has git conflicts, it lacks tests.

I missed the conflict completely.. The tests here, while thorough, are so many mails that it's easy to miss the actual issue.
Looks like the failed tests are in docs tests.

Sidenote, i could really use your input on those open questions i have. Specifically about detecting a malformed URL.

I want to update this patch asap but missing that info is kinda blocking me.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 这个 PR 失败了许多 CI 作业，它有 git 冲突，它缺乏测试。

我完全错过了冲突。这里的测试虽然彻底，但邮件太多，很容易错过实际问题。
看起来失败的测试在文档测试中。

旁注，我真的可以利用你的意见来解决我的那些悬而未决的问题。特别是关于检测格式错误的 URL。

我想尽快更新此补丁，但缺少该信息有点阻碍我。

</details>

---
#### #60 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1260520537
- **发布时间:** 2022-09-28T07:49:10Z

<details open>
<summary><b>英文原文</b></summary>

> The log is massive

Yes, that's to help us analyze what went wrong if something fails. It is the curl test suite running in a VM somewhere. You could also run that locally on your machine and then you would have caught these mistakes yourself before the CI jobs got involved.

If you have suggestions on how to improve the CI system, then please bring them!

> How do i detect a malformed url?

If the URL parser accepts the URL I think that's enough. It might still fail the transfer later of course.

> Currently a gateway that for example has https://ipfs,io/ (note the intentional comma) passes just fine. I want those kind of semantic url errors to be detected as CURLE_URL_MALFORMAT, or that was the intention.

You'll appreciate #9608 that was just merged.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 日志量很大

是的，这是为了帮助我们在出现故障时分析出了什么问题。它是在某处虚拟机中运行的curl 测试套件。您也可以在您的机器上本地运行它，然后在 CI 作业介入之前您自己就会发现这些错误。

如果您对如何改进 CI 系统有建议，请提出来！

> 如何检测格式错误的网址？

如果 URL 解析器接受 URL，我认为这就足够了。当然，稍后传输仍然可能失败。

> 当前，例如具有 https://ipfs,io/（注意有意的逗号）的网关可以正常通过。我希望将此类语义 url 错误检测为 CURLE_URL_MALFORMAT，或者这就是意图。

您会欣赏刚刚合并的#9608。

</details>

---
#### #61 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1260643323
- **发布时间:** 2022-09-28T09:32:59Z

<details open>
<summary><b>英文原文</b></summary>

> > The log is massive
> 
> Yes, that's to help us analyze what went wrong if something fails. It is the curl test suite running in a VM somewhere. You could also run that locally on your machine and then you would have caught these mistakes yourself before the CI jobs got involved.
> 
> If you have suggestions on how to improve the CI system, then please bring them!

Nope. But i'll run them locally from now on. That might improve my experience ;)

> You'll appreciate #9608 that was just merged.

Yup! Exactly what i was looking for! Thanx for the pointer.

</details>

<details>
<summary><b>中文翻译</b></summary>

>> 日志海量
> 
> 是的，这是为了帮助我们在出现故障时分析出了什么问题。它是在某处虚拟机中运行的curl 测试套件。您也可以在您的机器上本地运行它，然后在 CI 作业介入之前您自己就会发现这些错误。
> 
> 如果您对如何改进 CI 系统有建议，请提出来！

没有。但从现在开始我将在本地运行它们。这可能会改善我的体验；）

> 你会欣赏刚刚合并的#9608。

是的！正是我正在寻找的！谢谢指点。

</details>

---
#### #62 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1262765900
- **发布时间:** 2022-09-29T20:16:03Z

<details open>
<summary><b>英文原文</b></summary>

@bagder could you re-re-re-re-review it :)

The code should be about done now.
Last thing - as far as i know - is testcases.

As for the 2 breaking testcases.. No clue how to fix those. Any hint there?

</details>

<details>
<summary><b>中文翻译</b></summary>

@bagder 你能重新重新重新审查它吗:)

代码现在应该已经完成了。
最后一件事 - 据我所知 - 是测试用例。

至于两个破坏测试用例..不知道如何修复它们。有什么提示吗？

</details>

---
#### #63 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1262773283
- **发布时间:** 2022-09-29T20:21:33Z

<details open>
<summary><b>英文原文</b></summary>

... oh, perhaps i do know how to fix 1 of the 2 errors:
`docs/IPFS.md:33:76: weasel_words.very Substitute 'damn' every time you're inclined to write 'very'; your editor will delete it and the writing will be just as it should be.`

Seriously?
... please just say what is supposed to happen. This is a form of cryptic description that really doesn't help at all when going through the already super painful CI.

**edit**
To amend, i had the word "very" in there which caused this to fail. Removing it fixed it. The error let me to believe i had a "damn" in there. But it was the word "very". **Just say that**.

</details>

<details>
<summary><b>中文翻译</b></summary>

...哦，也许我确实知道如何修复 2 个错误中的 1 个：
`docs/IPFS.md:33:76: weasel_words.very 每当你想写“very”时就用“damn”代替；你的编辑会删除它，写作就会像它应该的那样。

认真的吗？
...请说出应该发生什么。这是一种神秘的描述形式，在经历已经非常痛苦的 CI 时实际上没有任何帮助。

**编辑**
要修改的是，我在那里使用了“非常”一词，导致此操作失败。删除它修复了它。这个错误让我相信我里面有一个“该死的”。但就是一个“非常”字。 **就这么说吧**。

</details>

---
#### #64 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1263402444
- **发布时间:** 2022-09-30T10:32:48Z

<details open>
<summary><b>英文原文</b></summary>

Any hint on how to get the spellcheck to swallow `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`?

I did edit cleanspell.pl to add ipfs and ipns hoping that it would be used for url regular expression stuff (which looks like it) and get through it that way. But looks like cleanspell.pl either isn't used for the docs files or my change isn't working properly?

Should i revert the change in cleanspell.pl? Or is it fine to have it in there too?

</details>

<details>
<summary><b>中文翻译</b></summary>

有关如何让拼写检查吞掉“ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi”的任何提示？

我确实编辑了 cleanspell.pl 以添加 ipfs 和 ipns 希望它将用于 url 正则表达式内容（看起来像它）并以这种方式完成它。但看起来 cleanspell.pl 要么没有用于文档文件，要么我的更改无法正常工作？

我应该恢复 cleanspell.pl 中的更改吗？或者也可以把它放在那里吗？

</details>

---
#### #65 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1264353675
- **发布时间:** 2022-10-01T12:43:44Z

<details open>
<summary><b>英文原文</b></summary>

**Yes!** I finally managed to silence the spell checker. More backticks were needed.

@bagder could you have another look at the files where you had comments on, just to see if it's ok as-is.

Only thing left for me is making some testcases, right?

</details>

<details>
<summary><b>中文翻译</b></summary>

**是的！** 我终于设法让拼写检查器静音。需要更多的反引号。

@bagder你可以再看一下你有评论的文件，看看它是否可以按原样。

我唯一剩下的就是制作一些测试用例，对吧？

</details>

---
#### #66 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1274575013
- **发布时间:** 2022-10-11T12:03:51Z

<details open>
<summary><b>英文原文</b></summary>

> Also, look how this fails almost all CI jobs. `make test` locally will most likely reproduce them.

Please do enlighten me how to see what's wrong!
These test results make 0 sense to me.
Let's take testcase 371 for example from any of the build nodes. It's "error" is this:

```
2022-10-03T11:56:45.1622386Z test 0371...[using more -o than URLs in the command line]
2022-10-03T11:56:45.1793310Z 
2022-10-03T11:56:45.1793974Z  371: stderr FAILED:
2022-10-03T11:56:45.1814569Z --- log/check-expected	2022-10-03 11:56:45.174385077 +0000
2022-10-03T11:56:45.1815253Z +++ log/check-generated	2022-10-03 11:56:45.174385077 +0000
2022-10-03T11:56:45.1815758Z @@ -1 +1,3 @@
2022-10-03T11:56:45.1816598Z +curl: IPFS automatic gateway detection failure. Visit https://curl.se/docs/ipfs.html#Malformed-gateway-URL for more information for more information[LF]
2022-10-03T11:56:45.1817322Z +curl: try 'curl --help' or 'curl --manual' for more information[LF]
2022-10-03T11:56:45.1817766Z  Warning: Got more output options than URLs[LF]
2022-10-03T11:56:45.1818178Z == Contents of files in the log/ dir after test 371
2022-10-03T11:56:45.1818588Z === Start of file check-expected
2022-10-03T11:56:45.1818926Z  Warning: Got more output options than URLs[LF]
2022-10-03T11:56:45.1819306Z === End of file check-expected
2022-10-03T11:56:45.1819669Z === Start of file check-generated
2022-10-03T11:56:45.1820303Z  curl: IPFS automatic gateway detection failure. Visit https://curl.se/docs/ipfs.html#Malformed-gateway-URL for more information for more information[LF]
2022-10-03T11:56:45.1820924Z  curl: try 'curl --help' or 'curl --manual' for more information[LF]
2022-10-03T11:56:45.1821317Z  Warning: Got more output options than URLs[LF]
2022-10-03T11:56:45.1821679Z === End of file check-generated
2022-10-03T11:56:45.1821986Z === Start of file commands.log
2022-10-03T11:56:45.1822707Z  ../src/curl --output log/curl371.out  --include --trace-ascii log/trace371 --trace-time http://127.0.0.1:35911/371 -o log/dump -o log/dump2 --no-progress-meter >log/stdout371 2>log/stderr371
2022-10-03T11:56:45.1823195Z === End of file commands.log
2022-10-03T11:56:45.1823489Z === Start of file curl371.out
2022-10-03T11:56:45.1823769Z  HTTP/1.1 200 OK
2022-10-03T11:56:45.1824050Z  Date: Tue, 09 Nov 2010 14:49:00 GMT
2022-10-03T11:56:45.1824392Z  Server: test-server/fake
2022-10-03T11:56:45.1824783Z  Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT
2022-10-03T11:56:45.1825143Z  ETag: "21025-dc7-39462498"
2022-10-03T11:56:45.1825634Z  Accept-Ranges: bytes
2022-10-03T11:56:45.1825966Z  Content-Length: 6
2022-10-03T11:56:45.1826234Z  Connection: close
2022-10-03T11:56:45.1826578Z  Content-Type: text/html
2022-10-03T11:56:45.1826912Z  Funny-head: yesyes
2022-10-03T11:56:45.1827209Z  -foo-
2022-10-03T11:56:45.1827485Z === End of file curl371.out
2022-10-03T11:56:45.1827794Z === Start of file ftpserver.cmd
2022-10-03T11:56:45.1828171Z  Testnum 371
2022-10-03T11:56:45.1828461Z === End of file ftpserver.cmd
2022-10-03T11:56:45.1828770Z === Start of file http_server.log
2022-10-03T11:56:45.1829131Z  11:56:45.406198 ====> Client connect
2022-10-03T11:56:45.1829442Z  11:56:45.406233 accept_connection 3 returned 4
2022-10-03T11:56:45.1829771Z  11:56:45.406249 accept_connection 3 returned 0
2022-10-03T11:56:45.1830068Z  11:56:45.406266 Read 86 bytes
2022-10-03T11:56:45.1830363Z  11:56:45.406277 Process 86 bytes request
2022-10-03T11:56:45.1830672Z  11:56:45.406292 Got request: GET /371 HTTP/1.1
2022-10-03T11:56:45.1830985Z  11:56:45.406303 Serve test number 371 part 0
2022-10-03T11:56:45.1831412Z  11:56:45.406333 - request found to be complete (371)
2022-10-03T11:56:45.1831795Z  11:56:45.406367 Wrote request (86 bytes) input to log/server.input
2022-10-03T11:56:45.1832158Z  11:56:45.406385 Send response test371 section <data>
2022-10-03T11:56:45.1832541Z  11:56:45.406542 Response sent (256 bytes) and written to log/server.response
2022-10-03T11:56:45.1832957Z  11:56:45.406555 => persistent connection request ended, awaits new request
2022-10-03T11:56:45.1833328Z  11:56:45.406693 Connection closed by client
2022-10-03T11:56:45.1833686Z  11:56:45.406705 ====> Client disconnect 0
2022-10-03T11:56:45.1833994Z === End of file http_server.log
2022-10-03T11:56:45.1834287Z === Start of file server.input
2022-10-03T11:56:45.1834573Z  GET /371 HTTP/1.1
2022-10-03T11:56:45.1834852Z  Host: 127.0.0.1:35911
2022-10-03T11:56:45.1835185Z  User-Agent: curl/7.86.0-DEV
2022-10-03T11:56:45.1835471Z  Accept: */*
2022-10-03T11:56:45.1835744Z === End of file server.input
2022-10-03T11:56:45.1836046Z === Start of file server.response
2022-10-03T11:56:45.1836320Z  HTTP/1.1 200 OK
2022-10-03T11:56:45.1836604Z  Date: Tue, 09 Nov 2010 14:49:00 GMT
2022-10-03T11:56:45.1836955Z  Server: test-server/fake
2022-10-03T11:56:45.1837354Z  Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT
2022-10-03T11:56:45.1837720Z  ETag: "21025-dc7-39462498"
2022-10-03T11:56:45.1838057Z  Accept-Ranges: bytes
2022-10-03T11:56:45.1838383Z  Content-Length: 6
2022-10-03T11:56:45.1838671Z  Connection: close
2022-10-03T11:56:45.1839005Z  Content-Type: text/html
2022-10-03T11:56:45.1839334Z  Funny-head: yesyes
2022-10-03T11:56:45.1839623Z  -foo-
2022-10-03T11:56:45.1839902Z === End of file server.response
2022-10-03T11:56:45.1840205Z === Start of file stderr371
2022-10-03T11:56:45.1840822Z  curl: IPFS automatic gateway detection failure. Visit https://curl.se/docs/ipfs.html#Malformed-gateway-URL for more information for more information
2022-10-03T11:56:45.1841415Z  curl: try 'curl --help' or 'curl --manual' for more information
2022-10-03T11:56:45.1841788Z  Warning: Got more output options than URLs
2022-10-03T11:56:45.1842106Z === End of file stderr371
2022-10-03T11:56:45.1842391Z === Start of file trace371
2022-10-03T11:56:45.1842889Z  11:56:45.405934 == Info: STATE: INIT => CONNECT handle 0x5581b30c52b8; line 1880 (connection #-5000)
2022-10-03T11:56:45.1843321Z  11:56:45.406029 == Info: Added connection 0. The cache now contains 1 members
2022-10-03T11:56:45.1843694Z  11:56:45.406056 == Info: family0 == v4, family1 == v6
2022-10-03T11:56:45.1844037Z  11:56:45.406071 == Info:   Trying 127.0.0.1:35911...
2022-10-03T11:56:45.1844422Z  11:56:45.406155 == Info: STATE: CONNECT => CONNECTING handle 0x5581b30c52b8; line 1941 (connection #0)
2022-10-03T11:56:45.1844837Z  11:56:45.406171 == Info: Connected to 127.0.0.1 (127.0.0.1) port 35911 (#0)
2022-10-03T11:56:45.1845254Z  11:56:45.406176 == Info: STATE: CONNECTING => PROTOCONNECT handle 0x5581b30c52b8; line 2073 (connection #0)
2022-10-03T11:56:45.1845787Z  11:56:45.406181 == Info: STATE: PROTOCONNECT => DO handle 0x5581b30c52b8; line 2096 (connection #0)
2022-10-03T11:56:45.1846150Z  11:56:45.406222 => Send header, 86 bytes (0x56)
2022-10-03T11:56:45.1846456Z  0000: GET /371 HTTP/1.1
2022-10-03T11:56:45.1846737Z  0013: Host: 127.0.0.1:35911
2022-10-03T11:56:45.1847094Z  002a: User-Agent: curl/7.86.0-DEV
2022-10-03T11:56:45.1847394Z  0047: Accept: */*
2022-10-03T11:56:45.1848042Z  0054: 
2022-10-03T11:56:45.1848616Z  11:56:45.406245 == Info: STATE: DO => DID handle 0x5581b30c52b8; line 2192 (connection #0)
2022-10-03T11:56:45.1848976Z  11:56:45.406251 == Info: STATE: DID => PERFORMING handle 0x5581b30c52b8; line 2311 (connection #0)
2022-10-03T11:56:45.1849307Z  11:56:45.406476 == Info: Mark bundle as not supporting multiuse
2022-10-03T11:56:45.1849618Z  11:56:45.406481 == Info: HTTP 1.1 or later with persistent connection
2022-10-03T11:56:45.1849887Z  11:56:45.406485 <= Recv header, 16 bytes (0x10)
2022-10-03T11:56:45.1850104Z  0000: HTTP/1.1 200 OK.
2022-10-03T11:56:45.1850340Z  11:56:45.406542 <= Recv header, 36 bytes (0x24)
2022-10-03T11:56:45.1850566Z  0000: Date: Tue, 09 Nov 2010 14:49:00 GMT.
2022-10-03T11:56:45.1850799Z  11:56:45.406554 <= Recv header, 25 bytes (0x19)
2022-10-03T11:56:45.1851201Z  0000: Server: test-server/fake.
2022-10-03T11:56:45.1851428Z  11:56:45.406563 <= Recv header, 45 bytes (0x2d)
2022-10-03T11:56:45.1851763Z  0000: Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT.
2022-10-03T11:56:45.1852019Z  11:56:45.406573 <= Recv header, 27 bytes (0x1b)
2022-10-03T11:56:45.1852293Z  0000: ETag: "21025-dc7-39462498".
2022-10-03T11:56:45.1852511Z  11:56:45.406582 <= Recv header, 21 bytes (0x15)
2022-10-03T11:56:45.1852784Z  0000: Accept-Ranges: bytes.
2022-10-03T11:56:45.1853013Z  11:56:45.406590 <= Recv header, 18 bytes (0x12)
2022-10-03T11:56:45.1853293Z  0000: Content-Length: 6.
2022-10-03T11:56:45.1853521Z  11:56:45.406599 <= Recv header, 18 bytes (0x12)
2022-10-03T11:56:45.1853732Z  0000: Connection: close.
2022-10-03T11:56:45.1853944Z  11:56:45.406608 <= Recv header, 24 bytes (0x18)
2022-10-03T11:56:45.1854223Z  0000: Content-Type: text/html.
2022-10-03T11:56:45.1854455Z  11:56:45.406624 <= Recv header, 19 bytes (0x13)
2022-10-03T11:56:45.1854709Z  0000: Funny-head: yesyes.
2022-10-03T11:56:45.1854936Z  11:56:45.406633 <= Recv header, 1 bytes (0x1)
2022-10-03T11:56:45.1855136Z  0000: .
2022-10-03T11:56:45.1855330Z  11:56:45.406639 <= Recv data, 6 bytes (0x6)
2022-10-03T11:56:45.1855566Z  0000: -foo-.
2022-10-03T11:56:45.1855842Z  11:56:45.406648 == Info: STATE: PERFORMING => DONE handle 0x5581b30c52b8; line 2510 (connection #0)
2022-10-03T11:56:45.1856167Z  11:56:45.406652 == Info: multi_done: status: 0 prem: 0 done: 0
2022-10-03T11:56:45.1856472Z  11:56:45.406662 == Info: The cache now contains 0 members
2022-10-03T11:56:45.1856735Z  11:56:45.406667 == Info: Closing connection 0
2022-10-03T11:56:45.1857002Z  11:56:45.406702 == Info: Expire cleared (transfer 0x5581b30c52b8)
2022-10-03T11:56:45.1857238Z === End of file trace371
```

What is the error?
I really don't see it.
Same with all errors. I can't even accurately find what the errors are! All i can find is that some tests are failing but the reason why is obscured in so much additional garbage output that it's very difficult to know why something failed.

Or at least to me it is. To you this might be natural as you've been developing curl for so long.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 另外，看看这如何导致几乎所有 CI 作业失败。在本地“make test”很可能会重现它们。

请告诉我如何看出问题所在！
这些测试结果对我来说毫无意义。
让我们以任意构建节点中的测试用例 371 为例。它的“错误”是这样的：

````
2022-10-03T11:56:45.1622386Z 测试 0371...[在命令行中使用的 -o 多于 URL]
2022-10-03T11:56:45.1793310Z 
2022-10-03T11：56：45.1793974Z 371：标准错误失败：
2022-10-03T11:56:45.1814569Z --- 记录/检查预计 2022-10-03 11:56:45.174385077 +0000
2022-10-03T11:56:45.1815253Z +++ 日志/检查生成 2022-10-03 11:56:45.174385077 +0000
2022-10-03T11:56:45.1815758Z @@ -1 +1,3 @@
2022-10-03T11:56:45.1816598Z +curl：IPFS自动网关检测失败。访问 https://curl.se/docs/ipfs.html#Malformed-gateway-URL 了解更多信息[LF]
2022-10-03T11：56：45.1817322Z +curl：尝试“curl --help”或“curl --manual”以获取更多信息[LF]
2022-10-03T11:56:45.1817766Z 警告：输出选项多于 URL[LF]
2022-10-03T11:56:45.1818178Z == 测试 371 后日志/目录中的文件内容
2022-10-03T11:56:45.1818588Z === 预计文件检查开始
2022-10-03T11:56:45.1818926Z 警告：输出选项多于 URL[LF]
2022-10-03T11:56:45.1819306Z === 预计文件结尾
2022-10-03T11:56:45.1819669Z === 文件开头检查生成
2022-10-03T11:56:45.1820303Zcurl：IPFS自动网关检测失败。访问 https://curl.se/docs/ipfs.html#Malformed-gateway-URL 了解更多信息[LF]
2022-10-03T11:56:45.1820924Z curl：尝试“curl --help”或“curl --manual”以获取更多信息[LF]
2022-10-03T11:56:45.1821317Z 警告：输出选项多于 URL[LF]
2022-10-03T11:56:45.1821679Z === 文件结尾检查生成
2022-10-03T11:56:45.1821986Z === 文件commands.log 的开头
2022-10-03T11：56：45.1822707Z ../src/curl --output log/curl371.out --include --trace-ascii log/trace371 --trace-time http://127.0.0.1:35911/371 -o log/dump -o log/dump2 --no-progress-meter >日志/stdout371 2>日志/stderr371
2022-10-03T11:56:45.1823195Z === 文件commands.log 结尾
2022-10-03T11:56:45.1823489Z === 文件curl371.out 的开头
2022-10-03T11:56:45.1823769Z HTTP/1.1 200 好
2022-10-03T11:56:45.1824050Z 日期：2010 年 11 月 9 日星期二 14:49:00 GMT
2022-10-03T11:56:45.1824392Z 服务器：测试服务器/假
2022-10-03T11:56:45.1824783Z 最后修改时间：2000 年 6 月 13 日星期二 12:10:00 GMT
2022-10-03T11:56:45.1825143Z ETag:“21025-dc7-39462498”
2022-10-03T11:56:45.1825634Z 接受范围：字节
2022-10-03T11:56:45.1825966Z 内容长度：6
2022-10-03T11:56:45.1826234Z 连接：关闭
2022-10-03T11:56:45.1826578Z 内容类型：text/html
2022-10-03T11:56:45.1826912Z 搞笑头：是的
2022-10-03T11:56:45.1827209Z-foo-
2022-10-03T11:56:45.1827485Z === 文件结束curl371.out
2022-10-03T11:56:45.1827794Z === 文件 ftpserver.cmd 的开头
2022-10-03T11:56:45.1828171Z 测试号 371
2022-10-03T11:56:45.1828461Z === 文件结尾 ftpserver.cmd
2022-10-03T11:56:45.1828770Z === 文件 http_server.log 的开头
2022-10-03T11:56:45.1829131Z 11:56:45.406198 ====> 客户端连接
2022-10-03T11：56：45.1829442Z 11：56：45.406233接受_连接3返回4
2022-10-03T11：56：45.1829771Z 11：56：45.406249接受_连接3返回0
2022-10-03T11:56:45.1830068Z 11:56:45.406266 读取 86 字节
2022-10-03T11:56:45.1830363Z 11:56:45.406277 处理 86 字节请求
2022-10-03T11:56:45.1830672Z 11:56:45.406292 得到请求：GET /371 HTTP/1.1
2022-10-03T11:56:45.1830985Z 11:56:45.406303 提供测试编号 371 第 0 部分
2022-10-03T11:56:45.1831412Z 11:56:45.406333 - 请求已完成 (371)
2022-10-03T11:56:45.1831795Z 11:56:45.406367 将请求（86 字节）输入写入 log/server.input
2022-10-03T11:56:45.1832158Z 11:56:45.406385 发送响应 test371 部分 <data>
2022-10-03T11:56:45.1832541Z 11:56:45.406542 响应已发送（256 字节）并写入 log/server.response
2022-10-03T11:56:45.1832957Z 11:56:45.406555 => 持久连接请求结束，等待新请求
2022-10-03T11:56:45.1833328Z 11:56:45.406693 连接被客户端关闭
2022-10-03T11:56:45.1833686Z 11:56:45.406705 ====> 客户端断开连接 0
2022-10-03T11:56:45.1833994Z === 文件 http_server.log 结尾
2022-10-03T11:56:45.1834287Z === 文件 server.input 的开头
2022-10-03T11:56:45.1834573Z GET /371 HTTP/1.1
2022-10-03T11:56:45.1834852Z 主机:127.0.0.1:35911
2022-10-03T11:56:45.1835185Z 用户年龄

</details>

---
#### #67 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1274628389
- **发布时间:** 2022-10-11T12:42:03Z

<details open>
<summary><b>英文原文</b></summary>

When the CI job fails an error case, it also provides a lot of extra information to help diagnosing and understanding what went wrong - since you then don't have the logs locally. If you instead run it locally, you can check local logs instead.

So test 371:
~~~
$ cd tests
$ ./runtests.pl 371
...
test 0371...[using more -o than URLs in the command line]

 371: stderr FAILED:
--- log/check-expected  2022-10-11 14:39:08.505489247 +0200
+++ log/check-generated 2022-10-11 14:39:08.505489247 +0200
@@ -1 +1,3 @@
+curl: IPFS automatic gateway detection failure. Visit https://curl.se/docs/ipfs.html#Malformed-gateway-URL for more information for more information[LF]
+curl: try 'curl --help' or 'curl --manual' for more information[LF]
 Warning: Got more output options than URLs[LF]

 - abort tests
TESTDONE: 1 tests were considered during 2 seconds.
TESTDONE: 0 tests out of 1 reported OK: 0%

TESTFAIL: These test cases failed: 371 
~~~

The **stderr FAILED** means that the verification of the stderr output failed. It then shows a diff between what was expected and what was actually generated.

There you can see that there is IPFS related texts when there is no such text to be expected.

</details>

<details>
<summary><b>中文翻译</b></summary>

当 CI 作业因错误情况而失败时，它还会提供大量额外信息来帮助诊断和理解出了什么问题 - 因为此时您在本地没有日志。如果您在本地运行它，则可以检查本地日志。

所以测试 371：
~~~
$ CD 测试
$ ./runtests.pl 371
...
测试 0371...[在命令行中使用的 -o 多于 URL]

 371：标准错误失败：
--- 日志/检查预计 2022-10-11 14:39:08.505489247 +0200
+++ 日志/检查生成 2022-10-11 14:39:08.505489247 +0200
@@ -1 +1,3 @@
+curl：IPFS自动网关检测失败。访问 https://curl.se/docs/ipfs.html#Malformed-gateway-URL 了解更多信息 [LF]
+curl：尝试“curl --help”或“curl --manual”以获取更多信息[LF]
 警告：输出选项多于 URL[LF]

 - 中止测试
TESTDONE：2 秒内考虑了 1 项测试。
已测试：1 次测试中有 0 次报告正常：0%

TESTFAIL：这些测试用例失败：371 
~~~

**stderr FAILED** 表示 stderr 输出的验证失败。然后它会显示预期结果与实际生成结果之间的差异。

在那里您可以看到有 IPFS 相关文本，而预期没有此类文本。

</details>

---
#### #68 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1279046320
- **发布时间:** 2022-10-14T13:57:05Z

<details open>
<summary><b>英文原文</b></summary>

Questions for writing testcases.
I sort of understand "how" te write a case but i kinda miss some details.

The testcases now - obviously - don't have a gateway yet. Should i update the documentation and code to add a `%IPFSGATEWAY` variable? And if so, where should i point that variable to for IPFS tests? The tests i can imagine are:

1. verify a `ipfs://<cid>` returns the expected data (this would require a working gateway url)
2. verify `ipfs://<cid>` returns the expected error without a gateway defined
3. verify that `ipfs://<cid>` is translated to `<gateway>/ipfs/<cid>`
4. same as above but for IPNS

I suppose my questions are:
1. Do i need to make a test with a working gateway. As if i do then we need to decide on which gateway we can use for that.
2. Are there more tests not mentioned above that i should write?

</details>

<details>
<summary><b>中文翻译</b></summary>

编写测试用例的问题。
我有点理解“如何”写一个案例，但我有点错过一些细节。

显然，现在的测试用例还没有网关。我应该更新文档和代码以添加“%IPFSGATEWAY”变量吗？如果是这样，我应该将该变量指向哪里以进行 IPFS 测试？我能想象的测试是：

1. 验证 `ipfs://<cid>` 返回预期数据（这需要一个有效的网关 URL）
2. 验证 `ipfs://<cid>` 在没有定义网关的情况下返回预期错误
3. 验证 `ipfs://<cid>` 是否已转换为 `<gateway>/ipfs/<cid>`
4. 与上面相同，但对于 IPNS

我想我的问题是：
1. 我需要使用工作网关进行测试吗？就像我这样做一样，我们需要决定我们可以使用哪个网关。
2.还有上面没有提到的更多测试我应该写吗？

</details>

---
#### #69 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1279737570
- **发布时间:** 2022-10-15T12:38:58Z

<details open>
<summary><b>英文原文</b></summary>

Is that IPFS enabled?

What's the expectation with that gateway then?
This kinda matters for the test as the results will be different.

My guess is the server isn't IPFS enabled so i should be expecting one of the error messages i added.

Am i correct in assuming that i should only test the error cases (aka, the ones where an IPFS server is provided via arguments but not working)?

</details>

<details>
<summary><b>中文翻译</b></summary>

IPFS 启用了吗？

那么对该网关的期望是什么？
这对于测试来说很重要，因为结果会有所不同。

我的猜测是服务器未启用 IPFS，因此我应该期待我添加的错误消息之一。

我是否正确地假设我应该只测试错误情况（也就是通过参数提供 IPFS 服务器但不起作用的情况）？

</details>

---
#### #70 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1279747276
- **发布时间:** 2022-10-15T13:35:31Z

<details open>
<summary><b>英文原文</b></summary>

> Is that IPFS enabled?

The whole point with this way of doing IPFS support is that curl doesn't speak IPFS at all. It speaks HTTP. The test server speaks HTTP and thus it can appear and work exactly like an IPFS gateway appears and works to curl. It can respond to HTTP requests, such as those that are sent to an IPFS gateway.

> What's the expectation with that gateway then? This kinda matters for the test as the results will be different.

The gateway speaks HTTP.

> My guess is the server isn't IPFS enabled so i should be expecting one of the error messages i added.

You can make the gateway (test server) respond exactly what you want. That's described in the test case.

> Am i correct in assuming that i should only test the error cases (aka, the ones where an IPFS server is provided via arguments but not working)?

No, it can respond with a perfectly fine 200 response with the requested content.

</details>

<details>
<summary><b>中文翻译</b></summary>

> IPFS 启用了吗？

这种支持 IPFS 的方式的要点在于，curl 根本不支持 IPFS。它使用 HTTP。测试服务器使用 HTTP，因此它的出现和工作方式与 IPFS 网关的出现和工作方式完全相同。它可以响应 HTTP 请求，例如发送到 IPFS 网关的请求。

> 那么对该网关的期望是什么？这对于测试来说很重要，因为结果会有所不同。

网关使用 HTTP。

> 我的猜测是服务器未启用 IPFS，因此我应该期待我添加的错误消息之一。

您可以让网关（测试服务器）准确地响应您想要的内容。测试用例中对此进行了描述。

> 我是否正确地假设我应该只测试错误情况（也就是通过参数提供 IPFS 服务器但不起作用的情况）？

不，它可以用完美的 200 响应来响应所请求的内容。

</details>

---
#### #71 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1279779013
- **发布时间:** 2022-10-15T16:34:25Z

<details open>
<summary><b>英文原文</b></summary>

> No, it can respond with a perfectly fine 200 response with the requested content.

Could you please explain how?
Unless that test node knows how to resolve `http://%HOSTIP:%HTTPPORT/ipfs/<CID>`, a response would never be 200.

Specifying `--ipfs-gateway http://%HOSTIP:%HTTPPORT` isn't magically going to turn that test node into a working IPFS Gateway. You need a gateway running on that `%HOSTIP:%HTTPPORT` to resolve the data behind `<cid>`.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 不，它可以用完美的 200 响应来响应所请求的内容。

你能解释一下怎么做吗？
除非该测试节点知道如何解析“http://%HOSTIP:%HTTPPORT/ipfs/<CID>”，否则响应永远不会是 200。

指定 `--ipfs-gateway http://%HOSTIP:%HTTPPORT` 并不会神奇地将测试节点变成工作的 IPFS 网关。您需要一个在“%HOSTIP:%HTTPPORT”上运行的网关来解析“<cid>”后面的数据。

</details>

---
#### #72 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1286941293
- **发布时间:** 2022-10-21T13:09:48Z

<details open>
<summary><b>英文原文</b></summary>

I'm probably doing something stupidly wrong all of a sudden but running tests doesn't seem to be working for me anymore (not on this branch nor master). What i'm doing:
```
git clone ... curl
cd curl
autoreconf -fi
mkdir build
cd build
../configure --with-openssl
make -j 65
make test
```

That gives me:
```
test 0071...
 71: protocol FAILED!
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1
test 0072...
 72: protocol FAILED!
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1
test 0073...
 73: protocol FAILED!
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1
```
For every test.
Any clue what i'm doing wrong?

</details>

<details>
<summary><b>中文翻译</b></summary>

我可能突然做了一些愚蠢的错误，但运行测试似乎不再对我有用（不在这个分支上，也不在主分支上）。我在做什么：
````
git 克隆 ... 卷曲
光盘卷曲
自动重新配置-fi
mkdir 构建
光盘构建
../配置--with-openssl
使-j 65
进行测试
````

这给了我：
````
测试0071...
 71：协议失败！
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1
测试0072...
 72：协议失败！
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1
测试0073...
 73：协议失败！
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1
````
对于每一次测试。
知道我做错了什么吗？

</details>

---
#### #73 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1286976010
- **发布时间:** 2022-10-21T13:39:22Z

<details open>
<summary><b>英文原文</b></summary>

~~~
$ cd tests
$ make
$ ./runtests.pl 71
~~~

If/when that fails, check the `log/` dir to figure out if the logs help to diagnose what happened. Alternatively, run the test again with more verbose and debug output:

~~~
$ ./runtests.pl -d -v 71
~~~

Sometimes it helps to run it with gdb (especially if it crashes):
~~~
$ ./runtests.pl -g 71
...
For help, type "help".
Type "apropos word" to search for commands related to "word"...
Reading symbols from ../src/curl...
Argument list to give program being debugged when it is started is "--output log/curl71.out  --include --trace-ascii log/trace71 --trace-time http://127.0.0.1:35467/we/want/71 -K - <log/stdin-for-71".
(gdb) run
~~~

</details>

<details>
<summary><b>中文翻译</b></summary>

~~~
$ CD 测试
$ 制作
$ ./runtests.pl 71
~~~

如果/当失败时，请检查“log/”目录以确定日志是否有助于诊断发生的情况。或者，使用更详细的调试输出再次运行测试：

~~~
$ ./runtests.pl -d -v 71
~~~

有时使用 gdb 运行它会有所帮助（特别是当它崩溃时）：
~~~
$ ./runtests.pl -g 71
...
如需帮助，请输入“帮助”。
输入“apropos word”来搜索与“word”相关的命令...
从 ../src/curl... 读取符号
程序启动时被调试的参数列表是“--output log/curl71.out --include --trace-ascii log/trace71 --trace-time http://127.0.0.1:35467/we/want/71 -K - <log/stdin-for-71”。
（gdb）运行
~~~

</details>

---
#### #74 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1287156414
- **发布时间:** 2022-10-21T15:59:05Z

<details open>
<summary><b>英文原文</b></summary>

> -rw-r--r-- 1 mark mark 1.4K Oct 21 15:42 valgrind71

You should look in that file. It will tell you a lot.

>  I had valgrind installed. That broke everything. 

The file above rather suggests that valgrind did exactly what it is supposed to do: identify problems.

</details>

<details>
<summary><b>中文翻译</b></summary>

> -rw-r--r-- 1 标记 1.4K 10 月 21 日 15:42 valgrind71

您应该查看该文件。它会告诉你很多。

> 我安装了 valgrind。那打破了一切。 

上面的文件表明 valgrind 确实做了它应该做的事情：识别问题。

</details>

---
#### #75 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1287232608
- **发布时间:** 2022-10-21T17:13:00Z

<details open>
<summary><b>英文原文</b></summary>

Could you help with writing getting a test running? I'm trying to get one working but it seems i just lack some knowledge in the way of curl testcases to make something work.

I currently have:
```
<testcase>
<info>
<keywords>
IPFS
HTTP
HTTP GET
</keywords>
</info>

#
# Server-side
<reply>
<data>
HTTP/1.1 200 OK
Date: Fri, 21 Oct 2022 14:48:00 GMT
Server: test-server/fake
Content-Length: 32

Hello from IPFS Gateway Checker
</data>
</reply>

#
# Client-side
<client>
<server>
http
</server>
<name>
Get content from IPFS
</name>
<command>
--ipfs-gateway %HOSTIP:%HTTPPORT ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m
</command>
<features>
http
</features>
</client>

#
# Verify data after the test has been "shot"
<verify>
<protocol>
GET /ipfs/bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m HTTP/1.1
Host: %HOSTIP:%HTTPPORT
User-Agent: curl/%VERSION
Accept: */*

</protocol>
</verify>
</testcase>
```

I get the verify part (you can ignore that), but i don't get how to get the `client` and `server` to work nicely.
A test output for this one says:
```
CMD (256): valgrind >/dev/null 2>&1
CMD (0): valgrind --help 2>&1 | grep -- --tool > /dev/null 2>&1
CMD (0): ../src/curl --version 1>log/curlverout.log 2>log/curlvererr.log
********* System characteristics ******** 
* curl 7.86.0-DEV (x86_64-pc-linux-gnu) 
* libcurl/7.86.0-DEV OpenSSL/1.1.1q zlib/1.2.13 brotli/1.0.9 zstd/1.5.2 libidn2/2.3.3 libpsl/0.21.1 (+libidn2/2.3.0) nghttp2/1.50.0 librtmp/2.3
* Features: alt-svc AsynchDNS brotli HSTS HTTP2 HTTPS-proxy IDN IPv6 Largefile libz NTLM NTLM_WB PSL SSL threadsafe TLS-SRP UnixSockets zstd
* Disabled: 
* Host: newphobos
* System: Linux newphobos 6.0.2-arch1-1 #1 SMP PREEMPT_DYNAMIC Sat, 15 Oct 2022 14:00:49 +0000 x86_64 GNU/Linux
* OS: linux
* Servers: HTTP-IPv6 HTTP-unix FTP-IPv6 
* Env: Valgrind 
* Seed: 204287
* Unix socket paths:
*   HTTP-Unix:http2930.sock
*   Socks-Unix:/home/mark/GitProjects/curl/build/tests/socks2930.sock
***************************************** 
DISABLED: test 323
DISABLED: test 594
DISABLED: test 836
DISABLED: test 882
DISABLED: test 938
DISABLED: test 1182
DISABLED: test 1184
DISABLED: test 1209
DISABLED: test 1211
DISABLED: test 1307
DISABLED: test 1316
DISABLED: test 1510
DISABLED: test 1512
DISABLED: test 1801
DISABLED: test 2086
DISABLED: test 2043
startnew: perl -I../../tests ../../tests/httpserver.pl --pidfile ".http_server.pid" --logfile "log/http_server.log" --portfile .http_server.port --ipv4 --port 0 --srcdir "../../tests/data/.."
RUN: ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:35123/verifiedserver" 2>log/http_verify.log
CMD (0): ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:35123/verifiedserver" 2>log/http_verify.log
RUN: HTTP server is on PID 2989 port 35123
* pid http => 2989 2989
]est 3028...[Get content from IPFS
../libtool --mode=execute /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=../../tests/valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --output log/curl3 >log/stdout3028 2>log/stderr3028log/trace3028 --trace-time --ipfs-gateway 127.0.0.1:35123 ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m
CMD (256): ../libtool --mode=execute /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=../../tests/valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --outpu >log/stdout3028 2>log/stderr3028race-ascii log/trace3028 --trace-time --ipfs-gateway 127.0.0.1:35123 ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m

 3028: protocol FAILED!
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1

 - abort tests
* kill pid for http => 2989
RUN: Process with pid 2989 signalled to die
RUN: Process with pid 2989 forced to die with SIGKILL
TESTDONE: 1 tests were considered during 1 seconds.
TESTDONE: 0 tests out of 1 reported OK: 0%

TESTFAIL: These test cases failed: 3028 
```
A working example would get me going to make a couple tests.

I keep getting errors like (in the log/trace file):
```
19:59:20.615485 == Info: Protocol "ipfs" not supported or disabled in libcurl
19:59:20.615506 == Info: Closing connection -1
```
and (in log/stderr)
```
curl: --ipfs-gateway argument results in malformed URL. Visit https://curl.se/docs/ipfs.html#Malformed-gateway-URL for more information for more information
curl: try 'curl --help' or 'curl --manual' for more information
curl: (1) Protocol "ipfs" not supported or disabled in libcurl
```
The error shows text i added in the code so the right binary is being run. If i copy the **exact** arguments it runs into my debug run it can see it just working normally as expected.

</details>

<details>
<summary><b>中文翻译</b></summary>

您能帮忙编写并运行测试吗？我正在尝试让一个工作正常工作，但似乎我只是缺乏一些有关卷曲测试用例的知识来使某些工作正常工作。

我目前有：
````
<测试用例>
<信息>
<关键字>
IPFS
HTTP协议
HTTP 获取
</关键字>
</信息>

#
# 服务器端
<回复>
<数据>
HTTP/1.1 200 好
日期：2022 年 10 月 21 日星期五 14:48:00 GMT
服务器：测试服务器/假的
内容长度：32

来自 IPFS 网关检查器的您好
</数据>
</回复>

#
# 客户端
<客户端>
<服务器>
http
</服务器>
<名字>
从 IPFS 获取内容
</名称>
<命令>
--ipfs-gateway %HOSTIP:%HTTPPORT ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m
</命令>
<特点>
http
</特征>
</客户端>

#
# 测试“射击”后验证数据
<验证>
<协议>
获取 /ipfs/bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m HTTP/1.1
主机：%HOSTIP:%HTTPPORT
用户代理：curl/%VERSION
接受：*/*

</协议>
</验证>
</测试用例>
````

我得到了验证部分（你可以忽略它），但我不知道如何让“客户端”和“服务器”正常工作。
该测试的输出显示：
````
CMD (256): valgrind >/dev/null 2>&1
CMD (0): valgrind --帮助 2>&1 | grep -- --tool > /dev/null 2>&1
CMD (0): ../src/curl --version 1>log/curlverout.log 2>log/curlvererr.log
*********系统特点******** 
* 卷曲 7.86.0-DEV (x86_64-pc-linux-gnu) 
* libcurl/7.86.0-DEV OpenSSL/1.1.1q zlib/1.2.13 brotli/1.0.9 zstd/1.5.2 libidn2/2.3.3 libpsl/0.21.1 (+libidn2/2.3.0) nghttp2/1.50.0 librtmp/2.3
* 功能： alt-svc AsynchDNS brotli HSTS HTTP2 HTTPS 代理 IDN IPv6 Largefile libz NTLM NTLM_WB PSL SSL 线程安全 TLS-SRP UnixSockets zstd
* 禁用： 
* 主持人：newphobos
* 系统：Linux newphobos 6.0.2-arch1-1 #1 SMP PREEMPT_DYNAMIC 2022 年 10 月 15 日星期六 14:00:49 +0000 x86_64 GNU/Linux
* 操作系统：Linux
* 服务器：HTTP-IPv6 HTTP-unix FTP-IPv6 
* 环境：Valgrind 
* 种子：204287
* Unix 套接字路径：
* HTTP-Unix:http2930.sock
* Socks-Unix:/home/mark/GitProjects/curl/build/tests/socks2930.sock
********************************************** 
已禁用：测试 323
已禁用：测试 594
已禁用：测试 836
已禁用：测试 882
禁用：测试 938
已禁用：测试 1182
已禁用：测试 1184
已禁用：测试 1209
已禁用：测试 1211
已禁用：测试 1307
已禁用：测试 1316
禁用：测试 1510
已禁用：测试 1512
已禁用：测试 1801
已禁用：测试 2086
已禁用：测试 2043
开始新：perl -I ../../tests ../../tests/httpserver.pl --pidfile“.http_server.pid”--logfile“log/http_server.log”--portfile .http_server.port --ipv4 --port 0 --srcdir“../../tests/data/..”
运行：../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:35123/verifiedserver" 2>log/http_verify.log
CMD (0): ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:35123/verifiedserver" 2>log/http_verify.log
RUN：HTTP 服务器位于 PID 2989 端口 35123
* pid http => 2989 2989
]est 3028...[从 IPFS 获取内容
../libtool --mode=execute /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=../../tests/valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --output log/curl3 >log/stdout3028 2>日志/stderr3028log/trace3028 --trace-time --ipfs-gateway 127.0.0.1:35123 ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m
CMD（256）：../libtool --mode=execute /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=../../tests/valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --outpu >log/stdout3028 2>日志/stderr3028race-ascii日志/trace3028 --trace-time --ipfs-gateway 127.0.0.1:35123 ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m

 3028：协议失败！
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1

 - 中止测试
* 杀死 http => 2989 的 pid
RUN：pid 2989 的进程发出死亡信号
RUN: pid 2989 的进程被 SIGKILL 强制终止
TESTDONE：1 秒内考虑了 1 项测试。
已测试：1 次测试中有 0 次报告正常：0%

TESTFAIL：这些测试用例失败：3028 
````
一个有效的例子会让我进行一些测试。

我不断收到类似错误（在日志/跟踪文件中）：
````
19:59:20.615485 == 信息：libcurl 中不支持或禁用协议“ipfs”
19:59:20.615506 == 信息：关闭连接 -1
````
和（在日志/stderr 中）
````
卷曲：--ipfs-gateway ar

</details>

---
#### #76 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1287486201
- **发布时间:** 2022-10-21T22:12:39Z

<details open>
<summary><b>英文原文</b></summary>

> .... and if you want to single-step through the code, runtests' -g option is there.

Your output is not at all what i'm getting.

```
❯ PATH=~/GitProjects/curl/build/src:$PATH srcdir=../../tests /usr/bin/perl -I../../tests ../../tests/runtests.pl 3028
********* System characteristics ******** 
* curl 7.86.0-DEV (x86_64-pc-linux-gnu) 
* libcurl/7.86.0-DEV OpenSSL/1.1.1q zlib/1.2.13 brotli/1.0.9 zstd/1.5.2 libidn2/2.3.3 libpsl/0.21.1 (+libidn2/2.3.0) nghttp2/1.50.0 librtmp/2.3
* Features: alt-svc AsynchDNS brotli HSTS HTTP2 HTTPS-proxy IDN IPv6 Largefile libz NTLM NTLM_WB PSL SSL threadsafe TLS-SRP UnixSockets zstd
* Disabled: 
* Host: newphobos
* System: Linux newphobos 6.0.2-arch1-1 #1 SMP PREEMPT_DYNAMIC Sat, 15 Oct 2022 14:00:49 +0000 x86_64 GNU/Linux
* OS: linux
* Servers: HTTP-IPv6 HTTP-unix FTP-IPv6 
* Env: Valgrind 
* Seed: 204287
***************************************** 
]est 3028...[Get content from IPFS

 3028: protocol FAILED!
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1

 - abort tests
TESTDONE: 1 tests were considered during 1 seconds.
TESTDONE: 0 tests out of 1 reported OK: 0%

TESTFAIL: These test cases failed: 3028 
```
What i'm noticing here is my `]est 3028...[Get content from IPFS` where yours reads as `test 3028...[Get content from IPFS]`. That could be a shell difference thingy. I'm using `zsh`.

```
cat log/stderr3028
```
Yep, empty.

```
❯ cat log/commands.log
../libtool --mode=execute /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=../../tests/valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --output log/curl3028.out  --include --trace-ascii log/trace3028 --trace-time ipfs://bafybe >log/stdout3028 2>log/stderr3028rykms3ygqic223w5sk3m/3028 --ipfs-gateway http://127.0.0.1:36381
```
Now this is just different in a lot of ways.
Why do i have "libtool"?
If i run it, it says: 
```
❯ ../libtool --mode=execute /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=../../tests/valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --output log/curl3028.out  --include --trace-ascii log/trace3028 --trace-time ipfs://bafybe >log/stdout3028 2>log/stderr3028rykms3ygqic223w5sk3m/3028 --ipfs-gateway http://127.0.0.1:36381
zsh: no such file or directory: log/stderr3028rykms3ygqic223w5sk3m/3028
```
**Some help please.**
Just referring to gdb and stepping through the code isn't really helpful. Also, i'm beginning to get this distinct feeling that the code isn't the problem. Somehow somewhere the use of tooling isn't working properly on my end, i'm not doing anything special here. Just **ArchLinux** with the latest updates and i did re-install valgrind again

Incase you're wondering about valgrind. Yes, i do have that file still in my log. It says:
```
valgrind:  Fatal error at startup: a function redirection
valgrind:  which is mandatory for this platform-tool combination
valgrind:  cannot be set up.  Details of the redirection are:
valgrind:
valgrind:  A must-be-redirected function
valgrind:  whose name matches the pattern:      strlen
valgrind:  in an object with soname matching:   ld-linux-x86-64.so.2
valgrind:  was not found whilst processing
valgrind:  symbols from the object with soname: ld-linux-x86-64.so.2
valgrind:
valgrind:  Possible fixes: (1, short term): install glibc's debuginfo
valgrind:  package on this machine.  (2, longer term): ask the packagers
valgrind:  for your Linux distribution to please in future ship a non-
valgrind:  stripped ld.so (or whatever the dynamic linker .so is called)
valgrind:  that exports the above-named function using the standard
valgrind:  calling conventions for this platform.  The package you need
valgrind:  to install for fix (1) is called
valgrind:
valgrind:    On Debian, Ubuntu:                 libc6-dbg
valgrind:    On SuSE, openSuSE, Fedora, RHEL:   glibc-debuginfo
valgrind:
valgrind:  Note that if you are debugging a 32 bit process on a
valgrind:  64 bit system, you will need a corresponding 32 bit debuginfo
valgrind:  package (e.g. libc6-dbg:i386).
valgrind:
valgrind:  Cannot continue -- exiting now.  Sorry.
```
Looking at it further, it seems a common Arch problem since a short while: https://bbs.archlinux.org/viewtopic.php?id=276422
An actual fix for that seems to be to recompile glibc with debug symbols as arch doesn't seem to provide a package for that. **I won't do that** because glibc is really vital to your pc. IF anything goes wrong then i could seriously brick my pc and have a much harder time still to get it all working again.

</details>

<details>
<summary><b>中文翻译</b></summary>

> ....如果您想单步执行代码，可以使用 runtests 的 -g 选项。

你的输出根本不是我得到的。

````
❯ PATH=~/GitProjects/curl/build/src:$PATH srcdir=../../tests /usr/bin/perl -I../../tests ../../tests/runtests.pl 3028
*********系统特点******** 
* 卷曲 7.86.0-DEV (x86_64-pc-linux-gnu) 
* libcurl/7.86.0-DEV OpenSSL/1.1.1q zlib/1.2.13 brotli/1.0.9 zstd/1.5.2 libidn2/2.3.3 libpsl/0.21.1 (+libidn2/2.3.0) nghttp2/1.50.0 librtmp/2.3
* 功能： alt-svc AsynchDNS brotli HSTS HTTP2 HTTPS 代理 IDN IPv6 Largefile libz NTLM NTLM_WB PSL SSL 线程安全 TLS-SRP UnixSockets zstd
* 禁用： 
* 主持人：newphobos
* 系统：Linux newphobos 6.0.2-arch1-1 #1 SMP PREEMPT_DYNAMIC 2022 年 10 月 15 日星期六 14:00:49 +0000 x86_64 GNU/Linux
* 操作系统：Linux
* 服务器：HTTP-IPv6 HTTP-unix FTP-IPv6 
* 环境：Valgrind 
* 种子：204287
********************************************** 
]est 3028...[从 IPFS 获取内容

 3028：协议失败！
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1

 - 中止测试
TESTDONE：1 秒内考虑了 1 项测试。
已测试：1 次测试中有 0 次报告正常：0%

TESTFAIL：这些测试用例失败：3028 
````
我在这里注意到的是我的“]est 3028...[从 IPFS 获取内容”，而你的则为“test 3028...[从 IPFS 获取内容]”。这可能是一个外壳差异。我正在使用“zsh”。

````
猫日志/stderr3028
````
是的，空的。

````
❯ cat log/commands.log
../libtool --mode=execute /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=../../tests/valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --output log/curl3028.out --include --trace-ascii日志/trace3028 --trace-time ipfs://bafybe >log/stdout3028 2>log/stderr3028rykms3ygqic223w5sk3m/3028 --ipfs-gateway http://127.0.0.1:36381
````
现在这在很多方面都有所不同。
为什么我有“libtool”？
如果我运行它，它会说： 
````
❯ ../libtool --mode=execute /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=../../tests/valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --output log/curl3028.out --include --trace-ascii日志/trace3028 --trace-time ipfs://bafybe >log/stdout3028 2>log/stderr3028rykms3ygqic223w5sk3m/3028 --ipfs-gateway http://127.0.0.1:36381
zsh：没有这样的文件或目录：log/stderr3028rykms3ygqic223w5sk3m/3028
````
**请提供一些帮助。**
仅仅参考 gdb 并单步执行代码并没有多大帮助。另外，我开始明显感觉到代码不是问题。不知何故，在我这边工具的使用无法正常工作，我在这里没有做任何特别的事情。只是 **ArchLinux** 具有最新的更新，我确实再次重新安装了 valgrind

如果您想了解 valgrind。是的，我的日志中仍然有该文件。它说：
````
valgrind：启动时发生致命错误：函数重定向
valgrind：对于该平台工具组合是必需的
valgrind：无法设置。  重定向的详细信息是：
瓦尔格林德：
valgrind：必须重定向的函数
valgrind：其名称与模式匹配：strlen
valgrind：在 soname 匹配的对象中：ld-linux-x86-64.so.2
valgrind：处理时未找到
valgrind：来自具有 soname 的对象的符号：ld-linux-x86-64.so.2
瓦尔格林德：
valgrind：可能的修复：（1，短期）：安装 glibc 的 debuginfo
valgrind：本机上的软件包。  （2、长期）：询问包装商
valgrind：请让您的 Linux 发行版在未来发布一个非
valgrind：剥离 ld.so （或任何动态链接器 .so 的名称）
valgrind：使用标准导出上述函数
valgrind：该平台的调用约定。  您需要的包
valgrind：安装修复（1）被调用
瓦尔格林德：
valgrind：在 Debian、Ubuntu 上：libc6-dbg
valgrind：在 SuSE、openSuSE、Fedora、RHEL 上：glibc-debuginfo
瓦尔格林德：
valgrind：请注意，如果您正在调试 32 位进程
valgrind：64位系统，需要对应的32位debuginfo
valgrind：软件包（例如 libc6-dbg:i386）。
瓦尔格林德：
valgrind：无法继续——现在退出。  对不起。
````
进一步观察，这似乎是一个很常见的 Arch 问题：https://bbs.archlinux.org/viewtopic.php?id=276422
一个实际的修复似乎是用调试符号重新编译 glibc，因为 arch 似乎没有提供

</details>

---
#### #77 — @anka-213 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1288192927
- **发布时间:** 2022-10-23T20:21:03Z

<details open>
<summary><b>英文原文</b></summary>

> The IPFS gateway gets to see all the IPFS traffic as there is no extra security layer on top of this. Using an IPFS gateway means you blindly trust that server and its operators and allow them to see and possibly even **tamper with the data (and you can't tell)**. It's a really big deal. I don't think we should have any "random" site out there as a default gateway without very huge warning letters and flashing alarms going off.

Isn't one of the major selling points of IPFS that the url is a hash, so it should in principle be possible to verify that the data is untampered with, even when using an external untrusted gateway? I guess that is not true when using `ipns` or even a subdirectory (unless the directory traversal is done locally instead of on the gateway) though, so maybe the cases where is possible to verify are too few for it to be worth the effort of reimplementing the hashing function? It would also prevent streaming, since you can't calculate the hash before the whole file has been downloaded.

So yeah, even if it's in principle possible to verify the data, it certainly doesn't buy much for the effort, especially compared to just running an actual local node which would also allow streaming of verified data.

</details>

<details>
<summary><b>中文翻译</b></summary>

> IPFS 网关可以查看所有 IPFS 流量，因为在此之上没有额外的安全层。使用 IPFS 网关意味着您盲目信任该服务器及其运营商，并允许他们查看甚至可能**篡改数据（而且您无法辨别）**。这确实是一件大事。我认为我们不应该有任何“随机”站点作为默认网关，除非有非常大的警告信和闪烁的警报。

IPFS 的主要卖点之一不是 URL 是哈希值，因此原则上应该可以验证数据是否未被篡改，即使使用外部不受信任的网关也是如此？我想当使用“ipns”甚至子目录时情况并非如此（除非目录遍历是在本地而不是在网关上完成的），所以也许可以验证的情况太少，不值得重新实现哈希函数？它还会阻止流式传输，因为在下载整个文件之前无法计算哈希值。

所以，是的，即使原则上可以验证数据，但它肯定不会带来太多的努力，特别是与仅运行一个实际的本地节点（也允许流式传输已验证的数据）相比。

</details>

---
#### #78 — @DemiMarie ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1291713043
- **发布时间:** 2022-10-26T08:53:30Z

<details open>
<summary><b>英文原文</b></summary>

> > The IPFS gateway gets to see all the IPFS traffic as there is no extra security layer on top of this. Using an IPFS gateway means you blindly trust that server and its operators and allow them to see and possibly even **tamper with the data (and you can't tell)**. It's a really big deal. I don't think we should have any "random" site out there as a default gateway without very huge warning letters and flashing alarms going off.
> 
> Isn't one of the major selling points of IPFS that the url is a hash, so it should in principle be possible to verify that the data is untampered with, even when using an external untrusted gateway? I guess that is not true when using ipns or even a subdirectory (unless the directory traversal is done locally instead of on the gateway) though, so maybe the cases where is possible to verify are too few for it to be worth the effort of reimplementing the hashing function? It would also prevent streaming, since you can't calculate the hash before the whole file has been downloaded.
> 
> So yeah, even if it's in principle possible to verify the data, it certainly doesn't buy much for the effort, especially compared to just running an actual local node which would also allow streaming of verified data.

Verifying it with a hash should be possible and would still be a big win.  Directory traversal should be handled locally.

</details>

<details>
<summary><b>中文翻译</b></summary>

>> IPFS 网关可以查看所有 IPFS 流量，因为在此之上没有额外的安全层。使用 IPFS 网关意味着您盲目信任该服务器及其运营商，并允许他们查看甚至可能**篡改数据（而且您无法辨别）**。这确实是一件大事。我认为我们不应该有任何“随机”站点作为默认网关，除非有非常大的警告信和闪烁的警报。
> 
> IPFS 的主要卖点之一不是 URL 是哈希值，因此原则上应该可以验证数据是否未被篡改，即使使用外部不受信任的网关也是如此？我想当使用 ipns 甚至子目录时情况并非如此（除非目录遍历是在本地而不是在网关上完成的），所以也许可以验证的情况太少，不值得重新实现哈希函数？它还会阻止流式传输，因为在下载整个文件之前无法计算哈希值。
> 
> 所以，是的，即使原则上可以验证数据，它肯定不会带来太多的努力，特别是与仅运行一个实际的本地节点（也允许流式传输已验证的数据）相比。

用哈希值验证它应该是可能的，并且仍然是一个巨大的胜利。  目录遍历应该在本地处理。

</details>

---
#### #79 — @anka-213 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1291721303
- **发布时间:** 2022-10-26T09:00:02Z

<details open>
<summary><b>英文原文</b></summary>

> @DemiMarie: Verifying it with a hash should be possible and would still be a big win. Directory traversal should be handled locally.

On the other hand, if you're using a local node, it is still verified and handled locally even if curl doesn't do any of it, so in those cases it may just be an extra cost for nothing

</details>

<details>
<summary><b>中文翻译</b></summary>

> @DemiMarie：用哈希值验证它应该是可能的，并且仍然是一个巨大的胜利。目录遍历应该在本地处理。

另一方面，如果您使用本地节点，即使curl 不执行任何操作，它仍然会在本地进行验证和处理，因此在这些情况下，它可能只是无偿的额外成本

</details>

---
#### #80 — @DemiMarie ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1292389623
- **发布时间:** 2022-10-26T17:42:14Z

<details open>
<summary><b>英文原文</b></summary>

> > Verifying it with a hash should be possible and would still be a big win. Directory traversal should be handled locally.
> 
> On the other hand, if you're using a local node, it is still verified and handled locally even if curl doesn't do any of it, so in those cases it may just be an extra cost for nothing

Expecting everyone to run a local node is not reasonable, unless there is a library implementation that could be linked into libcurl itself and which works behind strict firewalls.

</details>

<details>
<summary><b>中文翻译</b></summary>

>> 用哈希值验证它应该是可能的，并且仍然是一个巨大的胜利。目录遍历应该在本地处理。
> 
> 另一方面，如果您使用本地节点，即使curl 不执行任何操作，它仍然会在本地进行验证和处理，因此在这些情况下，它可能只是无偿的额外成本

期望每个人都运行本地节点是不合理的，除非有一个库实现可以链接到 libcurl 本身并且在严格的防火墙后面工作。

</details>

---
#### #81 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1316835088
- **发布时间:** 2022-11-16T11:19:59Z

<details open>
<summary><b>英文原文</b></summary>

@bagder This isn't working.

I keep getting failures that don't want to go "green" with make test. Like every single test.
I'm assuming this is an arch thing + curl specifics that make it not like the testsuite.

I see 3 possible options going forward.
1. Could you provide the **exact** build settings i need locally to have a normally functioning curl test suite? For Arch linux specifically!
2. Is there a distribution image (docker would work too) with the curl development environment working?
3. Could you help write the tests?

Either option would work for me.

</details>

<details>
<summary><b>中文翻译</b></summary>

@bagder 这不起作用。

我不断遇到不想通过 make test 进行“绿色”测试的失败。就像每一次测试一样。
我假设这是一个拱门+卷曲细节，使其不像测试套件。

我认为未来有 3 种可能的选择。
1. 您能否提供我在本地需要的**准确**构建设置，以拥有正常运行的curl 测试套件？专门针对 Arch linux！
2. 是否有一个可以运行curl开发环境的发行版镜像（docker也可以）？
3. 你能帮忙写测试吗？

任何一种选择都适合我。

</details>

---
#### #82 — @dfandrich ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1317141845
- **发布时间:** 2022-11-16T14:50:06Z

<details open>
<summary><b>英文原文</b></summary>

The test suite is fairly auto-configuring and should only run tests where the
prerequisites are available on the system.  However, there are a few basic
prerequisites (like perl) that aren't checked that you must do manually (see
tests/README.md). Those are things like diff that are available in any desktop
environment, but might not be in a stripped-down build container. You can use
the -v and -d options to runtests.pl to get more logging about what's
happening in your case.

</details>

<details>
<summary><b>中文翻译</b></summary>

测试套件是相当自动配置的，并且应该只在以下位置运行测试：
系统上已具备先决条件。  不过，有一些基本的
未检查的先决条件（如 perl），您必须手动执行（请参阅
测试/README.md）。这些是诸如 diff 之类的东西，可以在任何桌面上使用
环境，但可能不在精简的构建容器中。您可以使用
runtests.pl 的 -v 和 -d 选项可获取有关内容的更多日志记录
发生在你的情况下。

</details>

---
#### #83 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318364145
- **发布时间:** 2022-11-17T09:47:49Z

<details open>
<summary><b>英文原文</b></summary>

@dfandrich 
> You can use the -v and -d options to runtests.pl to get more logging about what's happening in your case.

I appreciate the attempt at helping, but it's just not as clearcut as that.
As i said before, the test results - of all tests - are different with and without valgrind installed.

Initially i wanted to ignore valgrind because of the error. But @bagder kinda hinted at it potentially being important so i tried to get the tests running with valgrind. The error valgrind gives (see https://github.com/curl/curl/pull/8805#issuecomment-1287486201) initially lead me to think that arch + valgrind wasn't a good mix anymore. I did make a bug report for that on the Arch side just a couple days ago: https://bugs.archlinux.org/task/76598 but it was closed rather quickly claiming it's a solved issue using https://archlinux.org/news/debug-packages-and-debuginfod/

I have installed a whole second machine with archlinux. Clean and from scratch. Now i needed it for other purposes but it also served as a test to see if running the curl test suite works there. **It doesn't**.

Upon much further inspection i can confirm that debug symbols (with gdb and valgrind) do in fact work just fine with **other** applications. Yet in the curl test case i do keep having this error. I'm out of options or reasoning why this happens.

So again and to be clear: Running the tests on archlinux with valgrind installed **does not work (all error out)**.

@bagder 
> I doubt that very much. The test suite is highly portable and lots of people using arch have run it many times as well.

I'm all ears to hear what a proper solution is to get them working with valgrind included. If there are lots, surely there is someone here reading that can point me into a direction to solve this?

Without valgrind the tests do seem to run.
I am now continuing without it. I am, and hopefully understandable, done debugging my system and the curl test suite when there is no clear way of solving it. I've spend many many many days by now  trying to fix that. I will just go for "what works" now, not for "what's best". Unless someone can provide **clear** guidance on getting it working. What i'm doing really isn't anything weird here. On Arch, just install the developer tools (best is probably to grab the curl [PKGBUILD](https://github.com/archlinux/svntogit-packages/blob/packages/curl/trunk/PKGBUILD) and try to rebuild that with `makepkg -si`, the PKGBUILD file must be in the same folder). This is only to get all the build dependencies in order, you can cancel the actual build. Do also install valgrind with `pacman -S valgrind`. Next it's just a matter of cloning/building/testing curl how you're used to and you'll see all tests fail.

Having said that. I am - reluctantly - willing to setup a arch dev box somewhere that can reproduce this **for someone else** to debug it and make up a real fix. Just give me your public key ed25519 ssh key and i'll give you ssh access. Don't just say yes to this, really consider it! I haven't setup that box yet and i'm not looking forward to spending another day or so to get that up and running. But if it helps improve things it's probably worth it.

</details>

<details>
<summary><b>中文翻译</b></summary>

@dfandrich 
> 您可以使用 runtests.pl 的 -v 和 -d 选项来获取有关您的案例中发生的情况的更多日志记录。

我很欣赏您提供帮助的尝试，但事情并不那么明确。
正如我之前所说，安装和不安装 valgrind 时，所有测试的测试结果都是不同的。

最初我想因为错误而忽略 valgrind。但 @bagder 有点暗示它可能很重要，所以我尝试使用 valgrind 运行测试。 valgrind 给出的错误（参见 https://github.com/curl/curl/pull/8805#issuecomment-1287486201）最初让我认为 arch + valgrind 不再是一个好的组合。几天前，我确实在 Arch 方面为此做了一份错误报告：https://bugs.archlinux.org/task/76598，但它很快就关闭了，声称这是一个使用 https://archlinux.org/news/debug-packages-and-debuginfod/ 解决的问题

我已经在第二台机器上安装了 archlinux。干净，从头开始。现在我需要它用于其他目的，但它也可以作为测试来查看运行curl 测试套件是否可以在那里工作。 **事实并非如此**。

经过进一步检查，我可以确认调试符号（使用 gdb 和 valgrind）实际上与 **其他** 应用程序一起工作得很好。然而在卷曲测试用例中我确实不断遇到这个错误。我没有选择或推理为什么会发生这种情况。

再次强调一下：在安装了 valgrind 的 archlinux 上运行测试**不起作用（全部错误）**。

@巴格德 
> 我对此非常怀疑。该测试套件具有高度可移植性，许多使用 arch 的人也运行过它很多次。

我很想听听什么是让他们与 valgrind 一起工作的正确解决方案。如果有很多，肯定有人在这里阅读可以指出我解决这个问题的方向吗？

如果没有 valgrind，测试似乎确实可以运行。
我现在继续没有它。当没有明确的解决方法时，我已经完成了对我的系统和curl测试套件的调试，希望这是可以理解的。到目前为止，我已经花了很多很多天来尝试解决这个问题。我现在只会追求“有效的”，而不是“最好的”。除非有人可以提供**明确**的指导来使其正常工作。我在这里所做的事情其实并不奇怪。在 Arch 上，只需安装开发人员工具（最好的方法可能是获取curl [PKGBUILD]（https://github.com/archlinux/svntogit-packages/blob/packages/curl/trunk/PKGBUILD）并尝试使用“makepkg -si”重建它，PKGBUILD 文件必须位于同一文件夹中）。这只是为了按顺序获取所有构建依赖项，您可以取消实际构建。还请使用“pacman -S valgrind”安装 valgrind。接下来，只需按照您习惯的方式克隆/构建/测试curl，您就会看到所有测试都失败。

话虽如此。我很不情愿地愿意在某个地方设置一个拱形开发盒，可以为其他人重现此内容以调试它并进行真正的修复。只需给我您的公钥 ed25519 ssh 密钥，我就会为您提供 ssh 访问权限。不要只是说“是”，而是要认真考虑一下！我还没有设置那个盒子，我不希望再花一天左右的时间来启动并运行它。但如果它有助于改善事情，那可能是值得的。

</details>

---
#### #84 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318467535
- **发布时间:** 2022-11-17T11:06:05Z

<details open>
<summary><b>英文原文</b></summary>

> You refer to problems but you do not clearly specify what they are so its hard to understand how we can help.
> 
> What happens when you run `make test` ?

First, generic errors with `impacket` (occurs 10 times). These happen regardless of valgrind.
```
Python package impacket needs to be installed!
Use pip or your package manager to install it.
```

I have `impacket` and i have python:
```
❯ which python
/usr/bin/python
❯ which python3
/usr/bin/python3

❯ python --version
Python 3.10.8
❯ python3 --version
Python 3.10.8

❯ pip list | grep impacket
impacket                      0.10.0
```

Only thing i can imagine here is a python 2 thing?

Here is a full `make test` log **without** valgrind (all tests pass)
[make_test_no_valgrind.txt](https://github.com/curl/curl/files/10030760/make_test_no_valgrind.txt)

And a full `make test` log **with** valgrind (all but 17 tests fail)
[make_test_with_valgrind.txt](https://github.com/curl/curl/files/10030768/make_test_with_valgrind.txt)

Edit:
Thank you for your test shot :)
And now i also remember why i'm completely stuck.
Memory leak requires valgrind to debug which breaks all tests...

</details>

<details>
<summary><b>中文翻译</b></summary>

> 您提到了问题，但没有明确说明问题是什么，因此很难理解我们如何提供帮助。
> 
> 当你运行 `make test` 时会发生什么？

首先，“impacket”的一般错误（出现 10 次）。无论 valgrind 如何，这些都会发生。
````
需要安装Python包包！
使用 pip 或包管理器来安装它。
````

我有 `impacket` 并且我有 python：
````
❯ 哪种蟒蛇
/usr/bin/python
❯ python3
/usr/bin/python3

❯ python --版本
Python 3.10.8
❯ python3 --版本
Python 3.10.8

❯ 点列表 | grep 冲击包
冲击0.10.0
````

我在这里唯一能想象的是 python 2 的东西？

这是完整的“make test”日志**没有** valgrind（所有测试都通过）
[make_test_no_valgrind.txt](https://github.com/curl/curl/files/10030760/make_test_no_valgrind.txt)

以及完整的 `make test` 日志 **with** valgrind （除了 17 个测试之外，所有测试都失败）
[make_test_with_valgrind.txt](https://github.com/curl/curl/files/10030768/make_test_with_valgrind.txt)

编辑：
感谢您的测试：）
现在我也记得为什么我完全陷入困境。
内存泄漏需要 valgrind 进行调试，这会破坏所有测试......

</details>

---
#### #85 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318779030
- **发布时间:** 2022-11-17T15:11:10Z

<details open>
<summary><b>英文原文</b></summary>

You help is very much appreciated @bagder :)

> ./runtests.pl -d -v -p 1

```
❯ ./runtests.pl -d -v -p 1
CMD (256): valgrind >/dev/null 2>&1
CMD (0): valgrind --help 2>&1 | grep -- --tool > /dev/null 2>&1
CMD (0): ../src/curl --version 1>log/curlverout.log 2>log/curlvererr.log
********* System characteristics ******** 
* curl 7.87.0-DEV (x86_64-pc-linux-gnu) 
* libcurl/7.87.0-DEV OpenSSL/3.0.7 zlib/1.2.13 brotli/1.0.9 zstd/1.5.2 libidn2/2.3.4 libpsl/0.21.1 (+libidn2/2.3.4) nghttp2/1.50.0 librtmp/2.3
* Features: alt-svc AsynchDNS brotli Debug HSTS HTTP2 HTTPS-proxy IDN IPv6 Largefile libz NTLM NTLM_WB PSL SSL threadsafe TLS-SRP TrackMemory UnixSockets zstd
* Disabled: 
* Host: mobilemars
* System: Linux mobilemars 6.0.8-zen1-1-zen #1 ZEN SMP PREEMPT_DYNAMIC Thu, 10 Nov 2022 21:14:22 +0000 x86_64 GNU/Linux
* OS: linux
*
*** DISABLES memory tracking when using threaded resolver
*
* Servers: HTTP-IPv6 HTTP-unix FTP-IPv6 
* Env: Valgrind 
* Seed: 233425
* Unix socket paths:
*   HTTP-Unix:http288885.sock
*   Socks-Unix:/home/mark/GitProjects/curl/tests/socks288885.sock
***************************************** 
DISABLED: test 323
DISABLED: test 594
DISABLED: test 836
DISABLED: test 882
DISABLED: test 938
DISABLED: test 1182
DISABLED: test 1184
DISABLED: test 1209
DISABLED: test 1211
DISABLED: test 1307
DISABLED: test 1316
DISABLED: test 1510
DISABLED: test 1512
DISABLED: test 1801
DISABLED: test 2086
DISABLED: test 2043
startnew: perl -I. ./httpserver.pl --verbose --pidfile ".http_server.pid" --logfile "log/http_server.log" --portfile .http_server.port --ipv4 --port 0 --srcdir "./data/.."
RUN: server/sws --pidfile ".http_server.pid" --logfile "log/http_server.log" --portfile ".http_server.port" --ipv4 --port 0 --srcdir "./data/.."
RUN: ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:40791/verifiedserver" 2>log/http_verify.log
CMD (0): ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:40791/verifiedserver" 2>log/http_verify.log
RUN: HTTP server is on PID 288905 port 40791
* pid http => 288905 288905
test 0001...[HTTP GET]
/usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out  --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >log/stdout1 2>log/stderr1
CMD (256): /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out  --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >log/stdout1 2>log/stderr1

 1: protocol FAILED!
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1
== Contents of files in the log/ dir after test 1
=== Start of file commands.log
 /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out  --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >log/stdout1 2>log/stderr1
=== End of file commands.log
=== Start of file ftpserver.cmd
 Testnum 1
=== End of file ftpserver.cmd
=== Start of file http_server.log
 16:07:25.391749 Running HTTP IPv4 version on port 40791
 16:07:25.391836 Wrote pid 288905 to .http_server.pid
 16:07:25.391854 Wrote port 40791 to .http_server.port
 16:07:26.394239 ====> Client connect
 16:07:26.394278 accept_connection 3 returned 4
 16:07:26.394302 accept_connection 3 returned 0
 16:07:26.394333 Read 97 bytes
 16:07:26.394350 Process 97 bytes request
 16:07:26.394380 Got request: GET /verifiedserver HTTP/1.1
 16:07:26.394397 Are-we-friendly question received
 16:07:26.394429 Wrote request (97 bytes) input to log/server.input
 16:07:26.394464 Identifying ourselves as friends
 16:07:26.394564 Response sent (57 bytes) and written to log/server.response
 16:07:26.394582 special request received, no persistency
 16:07:26.394597 ====> Client disconnect 0
=== End of file http_server.log
=== Start of file http_verify.log
 * STATE: INIT => CONNECT handle 0x55ffcbd58968; line 1824 (connection #-5000)
 * Added connection 0. The cache now contains 1 members
 * Curl_cfilter_setup(conn #0, index=0)
 * Curl_cfilter_add(conn=0, index=0, filter=SOCKET)
 * socket_cf_setup(handle=0x55ffcbd58968, remotehost=127.0.0.1)
 * family0 == v4, family1 == v6
 *   Trying 127.0.0.1:40791...
 * socket_cf_connect(handle=0x55ffcbd58968, index=0) -> connecthost() -> 0, done=0
 * Curl_cfilter_setup(handle=0x55ffcbd58968, cfilter0=[SOCKET]) -> 0
 * STATE: CONNECT => CONNECTING handle 0x55ffcbd58968; line 1880 (connection #0)
 * Connected to 127.0.0.1 (127.0.0.1) port 40791 (#0)
 * socket_cf_connect(handle=0x55ffcbd58968, index=0) -> is_connected() -> 0, done=1
 * Curl_cfilter_connect(handle=0x55ffcbd58968, index=0, block=0) -> 0, done=1
 * STATE: CONNECTING => PROTOCONNECT handle 0x55ffcbd58968; line 1989 (connection #0)
 * Curl_cfilter_connect(handle=0x55ffcbd58968, index=0, block=0) -> 0, done=1
 * STATE: PROTOCONNECT => DO handle 0x55ffcbd58968; line 2015 (connection #0)
 > GET /verifiedserver HTTP/1.1
 > Host: 127.0.0.1:40791
 > User-Agent: curl/7.87.0-DEV
 > Accept: */*
 > 
 * STATE: DO => DID handle 0x55ffcbd58968; line 2111 (connection #0)
 * STATE: DID => PERFORMING handle 0x55ffcbd58968; line 2230 (connection #0)
 * Curl_readwrite(handle=0x55ffcbd58968) -> 0
 * Mark bundle as not supporting multiuse
 * HTTP 1.1 or later with persistent connection
 < HTTP/1.1 200 OK
 < Content-Length: 18
 < 
 { [18 bytes data]
 * readwrite_data: we're done
 * nread <= 0, server closed connection, bailing
 * readwrite_data(handle=0x55ffcbd58968) -> 0
 * Curl_readwrite(handle=0x55ffcbd58968) -> 0
 * STATE: PERFORMING => DONE handle 0x55ffcbd58968; line 2429 (connection #0)
 * multi_done: status: 0 prem: 0 done: 0
 * Curl_cfilter_detach(handle=0x55ffcbd58968, connection=0, index=0)
 * Connection #0 to host 127.0.0.1 left intact
 * Expire cleared (transfer 0x55ffcbd58968)
=== End of file http_verify.log
=== Start of file http_verify.out
 WE ROOLZ: 288905
=== End of file http_verify.out
=== Start of file server.response
 HTTP/1.1 200 OK
 Content-Length: 18
 WE ROOLZ: 288905
=== End of file server.response
=== Start of file valgrind1
 valgrind:  Fatal error at startup: a function redirection
 valgrind:  which is mandatory for this platform-tool combination
 valgrind:  cannot be set up.  Details of the redirection are:
 valgrind:  
 valgrind:  A must-be-redirected function
 valgrind:  whose name matches the pattern:      strlen
 valgrind:  in an object with soname matching:   ld-linux-x86-64.so.2
 valgrind:  was not found whilst processing
 valgrind:  symbols from the object with soname: ld-linux-x86-64.so.2
 valgrind:  
 valgrind:  Possible fixes: (1, short term): install glibc's debuginfo
 valgrind:  package on this machine.  (2, longer term): ask the packagers
 valgrind:  for your Linux distribution to please in future ship a non-
 valgrind:  stripped ld.so (or whatever the dynamic linker .so is called)
 valgrind:  that exports the above-named function using the standard
 valgrind:  calling conventions for this platform.  The package you need
 valgrind:  to install for fix (1) is called
 valgrind:  
 valgrind:    On Debian, Ubuntu:                 libc6-dbg
 valgrind:    On SuSE, openSuSE, Fedora, RHEL:   glibc-debuginfo
 valgrind:  
 valgrind:  Note that if you are debugging a 32 bit process on a
 valgrind:  64 bit system, you will need a corresponding 32 bit debuginfo
 valgrind:  package (e.g. libc6-dbg:i386).
 valgrind:  
 valgrind:  Cannot continue -- exiting now.  Sorry.
=== End of file valgrind1

 - abort tests
* kill pid for http => 288905
RUN: Process with pid 288905 signalled to die
RUN: Process with pid 288905 forced to die with SIGKILL
TESTDONE: 1 tests were considered during 1 seconds.
TESTDONE: 0 tests out of 1 reported OK: 0%

TESTFAIL: These test cases failed: 1 
```

Do note, i was "shadow building" before. So `mkdir build` (in the source tree) and calling `../configure ...`. In that logic a `./runtests.pl -d -v -p 1` doesn't work. `runtests.pl` isn't in the build folder. This is something you might want to consider looking into to improve the build process. It's of no issue for this whole thread though. I did an in-source build which makes the command run.

</details>

<details>
<summary><b>中文翻译</b></summary>

非常感谢你的帮助@bagder:)

> ./runtests.pl -d -v -p 1

````
❯ ./runtests.pl -d -v -p 1
CMD (256): valgrind >/dev/null 2>&1
CMD (0): valgrind --帮助 2>&1 | grep -- --tool > /dev/null 2>&1
CMD (0): ../src/curl --version 1>log/curlverout.log 2>log/curlvererr.log
*********系统特点******** 
* 卷曲 7.87.0-DEV (x86_64-pc-linux-gnu) 
* libcurl/7.87.0-DEV OpenSSL/3.0.7 zlib/1.2.13 brotli/1.0.9 zstd/1.5.2 libidn2/2.3.4 libpsl/0.21.1 (+libidn2/2.3.4) nghttp2/1.50.0 librtmp/2.3
* 功能： alt-svc AsynchDNS brotli 调试 HSTS HTTP2 HTTPS 代理 IDN IPv6 Largefile libz NTLM NTLM_WB PSL SSL 线程安全 TLS-SRP TrackMemory UnixSockets zstd
* 禁用： 
* 主办方：mobilemars
* 系统：Linux mobilemars 6.0.8-zen1-1-zen #1 ZEN SMP PREEMPT_DYNAMIC 2022 年 11 月 10 日星期四 21:14:22 +0000 x86_64 GNU/Linux
* 操作系统：Linux
*
*** 使用线程解析器时禁用内存跟踪
*
* 服务器：HTTP-IPv6 HTTP-unix FTP-IPv6 
* 环境：Valgrind 
* 种子：233425
* Unix 套接字路径：
* HTTP-Unix:http288885.sock
* Socks-Unix:/home/mark/GitProjects/curl/tests/socks288885.sock
********************************************** 
已禁用：测试 323
已禁用：测试 594
已禁用：测试 836
已禁用：测试 882
禁用：测试 938
已禁用：测试 1182
已禁用：测试 1184
已禁用：测试 1209
已禁用：测试 1211
已禁用：测试 1307
已禁用：测试 1316
禁用：测试 1510
已禁用：测试 1512
已禁用：测试 1801
已禁用：测试 2086
已禁用：测试 2043
开始新的：perl -I。 ./httpserver.pl --verbose --pidfile ".http_server.pid" --logfile "log/http_server.log" --portfile .http_server.port --ipv4 --port 0 --srcdir "./data/.."
运行： server/sws --pidfile ".http_server.pid" --logfile "log/http_server.log" --portfile ".http_server.port" --ipv4 --port 0 --srcdir "./data/.."
运行：../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:40791/verifiedserver" 2>log/http_verify.log
CMD (0): ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:40791/verifiedserver" 2>log/http_verify.log
RUN：HTTP 服务器位于 PID 288905 端口 40791
* pid http => 288905 288905
测试 0001...[HTTP GET]
/usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >日志/stdout1 2>日志/stderr1
CMD（256）：/usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >log/stdout1 2>log/stderr1

 1：协议失败！
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1
== 测试 1 后日志/目录中的文件内容
=== 文件commands.log 的开头
 /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >日志/stdout1 2>日志/stderr1
=== 命令.log 文件结尾
=== 文件 ftpserver.cmd 的开头
 测试编号 1
=== 文件结尾 ftpserver.cmd
=== 文件 http_server.log 的开头
 16:07:25.391749 在端口 40791 上运行 HTTP IPv4 版本
 16:07:25.391836 将 pid 288905 写入 .http_server.pid
 16:07:25.391854 将端口 40791 写入 .http_server.port
 16:07:26.394239 ====> 客户端连接
 16:07:26.394278 接受连接 3 返回 4
 16:07:26.394302accept_connection 3返回0
 16:07:26.394333 读取 97 字节
 16:07:26.394350 处理 97 字节请求
 16:07:26.394380 收到请求：GET /verifiedserver HTTP/1.1
 16:07:26.394397 收到“我们是否友好”的问题
 16:07:26.394429 将请求（97 字节）输入写入 log/server.input
 16:07:26.394464 将自己视为朋友
 16:07:26.394564 响应已发送（57 字节）并写入 log/server.response
 16:07:26.394582 收到特殊请求，无持久性
 16:07:26.394597 ====> 客户端断开连接 0
=== http_server.log 文件结尾
=== 文件 http_verify.log 的开头
 *状态：初始化=>连接句柄0x55ffcbd58968； 1824 行（连接#-5000）
 * 添加了连接 0。缓存现在包含 1 个成员
 * Curl_cfilter_setup(conn #0, 索引=0)
 * Curl_cfilter_add(conn=0, 索引=0, 过滤器=SOCKET)
 * socket_cf_setup(句柄

</details>

---
#### #86 — @jzakrzewski ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318936969
- **发布时间:** 2022-11-17T17:02:28Z

<details open>
<summary><b>英文原文</b></summary>

> Now i'm curious why i haven't had the bright thought of looking at the source of `runtests.pl`.

That's a good question.



> Not Arch, eh, hehe

Seems to work virtually anywhere else, so it seems only Arch really needs that.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 现在我很好奇为什么我没有想到查看“runtests.pl”的来源。

这是个好问题。



> 不是Arch，呃，呵呵

似乎几乎在其他任何地方都可以工作，所以似乎只有 Arch 真正需要它。

</details>

---
#### #87 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318953534
- **发布时间:** 2022-11-17T17:14:48Z

<details open>
<summary><b>英文原文</b></summary>

> Seems to work virtually anywhere else, so it seems only Arch really needs that.

I'm guessing the other places rely on you installing the debug packages. Ach now relies on downloading them from some repository (the debug info daemon aka DEBUGINFOD along with DEBUGINFOD_URLS)

Removing that variable indeed make valgrind spit out the error.
I do now question how other arch devs run tests before. I'm assuming with valgrind removed given these findings.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 似乎几乎在其他任何地方都可以工作，所以似乎只有 Arch 真正需要它。

我猜其他地方依赖于你安装调试包。 Ach 现在依赖于从某个存储库下载它们（调试信息守护进程又名 DEBUGINFOD 以及 DEBUGINFOD_URLS）

删除该变量确实会使 valgrind 吐出错误。
我现在确实质疑其他架构开发人员之前是如何运行测试的。鉴于这些发现，我假设 valgrind 已被删除。

</details>

---
#### #88 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1319852021
- **发布时间:** 2022-11-18T11:04:17Z

<details open>
<summary><b>英文原文</b></summary>

> > [Debuginfod](https://sourceware.org/elfutils/Debuginfod.html) is a service providing debug information over an HTTP API.
> 
> Yikes, that sounds horribly slow and that's why #8291 undef'ed the variable, merged in [52826d3](https://github.com/curl/curl/commit/52826d3b791e0436a2338ed36e38a2f7e1f4e9a6)

Could you revert that change please?
If that being slow is an issue then it probably needs to be looked at in "debuginfod", not in curl.

In my case i can now just remove that one line and **finally** continue.
But a future dev might run into this very same issue and not be as persistent as me and just give up.... ;)

</details>

<details>
<summary><b>中文翻译</b></summary>

>> [Debuginfod](https://sourceware.org/elftils/Debuginfod.html) 是一项通过 HTTP API 提供调试信息的服务。
> 
> 哎呀，这听起来非常慢，这就是为什么 #8291 undef'ed 变量，合并在 [52826d3](https://github.com/curl/curl/commit/52826d3b791e0436a2338ed36e38a2f7e1f4e9a6)

您能恢复该更改吗？
如果速度慢是一个问题，那么可能需要在“debuginfod”中查看，而不是在curl中查看。

就我而言，我现在可以删除这一行并**最终**继续。
但未来的开发人员可能会遇到同样的问题，并且不会像我一样坚持下去，然后放弃......;)

</details>

---
#### #89 — @monnerat ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1320045256
- **发布时间:** 2022-11-18T14:11:47Z

<details open>
<summary><b>英文原文</b></summary>

> do you remember what triggered you to make https://github.com/curl/curl/pull/8291

Yes, this was https://curl.se/mail/lib-2022-01/0019.html
The delays introduced were mainly because I have a slow intternet line (~1M/s), and debuginfod data was not yet cached. Most of the time was taken by the first test that had to download the files (with an obvious risk of timeout in the test), but subsequent tests were also slowed.

I don't see alternatives. The environment variable is the only option to enable/disable it. Valgrind should work without debug info.

May be add a runtest.pl option to keep this variable for manual testing ?

</details>

<details>
<summary><b>中文翻译</b></summary>

> 你还记得是什么促使你做出 https://github.com/curl/curl/pull/8291

是的，这是 https://curl.se/mail/lib-2022-01/0019.html
引入的延迟主要是因为我的互联网线路很慢（~1M/s），并且 debuginfod 数据尚未缓存。大部分时间都花在了第一个必须下载文件的测试上（测试中存在明显的超时风险），但后续测试也变慢了。

我没有看到替代方案。环境变量是启用/禁用它的唯一选项。 Valgrind 应该在没有调试信息的情况下工作。

可以添加一个 runtest.pl 选项来保留此变量以进行手动测试吗？

</details>

---
#### #90 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1320900773
- **发布时间:** 2022-11-19T14:48:39Z

<details open>
<summary><b>英文原文</b></summary>

> If that can help: debuginfod data is dowloaded using the curl API. Can we be sure in our test context that the libray used for that is the stock library, not the target one ?

If that happens, which i seriously doubt, then there's much more wrong.
What you describe "can" happen if you:
- Fiddle with the PATH variable in a way that other tools can see. This on it's own would be wrong.
- Copy the compiled binaries to a central place where the OS finds all binaries (/usr/lib, /usr/bin, ...). Would be very wrong too.

Your concerns, while possible, are hypothetical and just don't easily happen.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 如果这有帮助：使用curl API 下载debuginfod 数据。我们能否在测试上下文中确定用于该目的的库是库存库，而不是目标库？

如果发生这种情况（我对此深表怀疑），那么问题就更大了。
如果您满足以下条件，您所描述的“可能”会发生：
- 以其他工具可以看到的方式修改 PATH 变量。这本身就是错误的。
- 将编译的二进制文件复制到操作系统找到所有二进制文件的中心位置（/usr/lib、/usr/bin、...）。也会大错特错。

您的担忧虽然有可能，但只是假设，而且不会轻易发生。

</details>

---
#### #91 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1325435451
- **发布时间:** 2022-11-23T17:36:13Z

<details open>
<summary><b>英文原文</b></summary>

New question though.
That example test, while no mem leaks anymore, does still fail. How do i make it pass?
```
=== Start of file stderr722
   % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                  Dload  Upload   Total   Spent    Left  Speed
 
   0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
 100     6  100     6    0     0     51      0 --:--:-- --:--:-- --:--:--   109
 100     6  100     6    0     0     49      0 --:--:-- --:--:-- --:--:--   100
=== End of file stderr722
=== Start of file trace722
 18:27:49.904592 == Info: STATE: INIT => CONNECT handle 0x5b21e58; line 1824 (connection #-5000)
 18:27:49.942536 == Info: Added connection 0. The cache now contains 1 members
 18:27:49.951534 == Info: [CONN-0-0] setup, init filter chain
 18:27:49.952307 == Info: [CONN-0-0] cf_add(filter=SOCKET)
 18:27:49.953269 == Info: [CONN-0-0][CF-SOCKET] setup(remotehost=127.0.0.1)
 18:27:49.954720 == Info: family0 == v4, family1 == v6
 18:27:49.960108 == Info:   Trying 127.0.0.1:35639...
 18:27:49.963624 == Info: [CONN-0-0][CF-SOCKET] connect(INIT) -> 0, done=0
 18:27:49.964400 == Info: STATE: CONNECT => CONNECTING handle 0x5b21e58; line 1880 (connection #0)
 18:27:49.973912 == Info: Connected to 127.0.0.1 (127.0.0.1) port 35639 (#0)
 18:27:49.974209 == Info: [CONN-0-0][CF-SOCKET] connect(WAIT) -> 0, done=1
 18:27:49.974438 == Info: [CONN-0-0] connect(block=0)-> 0, done=1
 18:27:49.974709 == Info: STATE: CONNECTING => PROTOCONNECT handle 0x5b21e58; line 1988 (connection #0)
 18:27:49.975569 == Info: [CONN-0-0] connect(block=0)-> 0, done=1
 18:27:49.975918 == Info: STATE: PROTOCONNECT => DO handle 0x5b21e58; line 2014 (connection #0)
 18:27:49.985702 == Info: [CONN-0-0][CF-SOCKET] send(len=93) -> 93, err=0
 18:27:49.986105 => Send header, 93 bytes (0x5d)
 0000: GET /ipfs/hello HTTP/1.1
 001a: Host: 127.0.0.1:35639
 0031: User-Agent: curl/7.87.0-DEV
 004e: Accept: */*
 005b: 
 18:27:49.990232 == Info: STATE: DO => DID handle 0x5b21e58; line 2110 (connection #0)
 18:27:49.990704 == Info: STATE: DID => PERFORMING handle 0x5b21e58; line 2229 (connection #0)
 18:27:49.993643 == Info: [CONN-0-0][CF-SOCKET] recv() -> 256
 18:27:49.999800 == Info: Mark bundle as not supporting multiuse
 18:27:50.000350 == Info: HTTP 1.1 or later with persistent connection
 18:27:50.002990 <= Recv header, 16 bytes (0x10)
 0000: HTTP/1.1 200 OK.
 18:27:50.006669 <= Recv header, 36 bytes (0x24)
 0000: Date: Tue, 09 Nov 2010 14:49:00 GMT.
 18:27:50.008436 <= Recv header, 25 bytes (0x19)
 0000: Server: test-server/fake.
 18:27:50.008670 <= Recv header, 45 bytes (0x2d)
 0000: Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT.
 18:27:50.008833 <= Recv header, 27 bytes (0x1b)
 0000: ETag: "21025-dc7-39462498".
 18:27:50.008954 <= Recv header, 21 bytes (0x15)
 0000: Accept-Ranges: bytes.
 18:27:50.009800 <= Recv header, 18 bytes (0x12)
 0000: Content-Length: 6.
 18:27:50.010612 <= Recv header, 18 bytes (0x12)
 0000: Connection: close.
 18:27:50.011846 <= Recv header, 24 bytes (0x18)
 0000: Content-Type: text/html.
 18:27:50.011977 <= Recv header, 19 bytes (0x13)
 0000: Funny-head: yesyes.
 18:27:50.014512 <= Recv header, 1 bytes (0x1)
 0000: .
 18:27:50.015369 <= Recv data, 6 bytes (0x6)
 0000: -foo-.
 18:27:50.018526 == Info: readwrite_data(handle=0x5b21e58) -> 0
 18:27:50.020687 == Info: Curl_readwrite(handle=0x5b21e58) -> 0
 18:27:50.021588 == Info: STATE: PERFORMING => DONE handle 0x5b21e58; line 2428 (connection #0)
 18:27:50.021923 == Info: multi_done: status: 0 prem: 0 done: 0
 18:27:50.024720 == Info: [CONN-0-0] detach_data()
 18:27:50.027249 == Info: multi_done, not re-using connection=0, forbid=0, close=1, premature=0, stream=0
 18:27:50.029913 == Info: The cache now contains 0 members
 18:27:50.030429 == Info: Curl_disconnect(conn #0, dead=0)
 18:27:50.031820 == Info: [CONN-0-0] attach_data()
 18:27:50.032170 == Info: Closing connection 0
 18:27:50.032576 == Info: [CONN-0-0] close()
 18:27:50.033981 == Info: [CONN-0-0] detach_data()
 18:27:50.034317 == Info: [CONN-0-0] Curl_conn_cf_discard_all()
 18:27:50.034598 == Info: [CONN-0-0][CF-SOCKET] destroy()
 18:27:50.039467 == Info: Expire cleared (transfer 0x5b21e58)
=== End of file trace722

 - abort tests
* kill pid for http => 96641
RUN: Process with pid 96641 signalled to die
RUN: Process with pid 96641 forced to die with SIGKILL
TESTDONE: 1 tests were considered during 2 seconds.
TESTDONE: 0 tests out of 1 reported OK: 0%

TESTFAIL: These test cases failed: 722 
```

I'm not sure what i'm supposed to do to make it pass?

Also, just to align testcases. Should i have the following?:
1. test with gateway (succeeding, proper gateway url and as if it all works fine)
2. test with gateway (failing, broken gateway url) 
3. test without gateway argument but with gateway found in user dir (repeat of 1 and 2)
4. test without any gateway (failing)

Should anything else be tested?

</details>

<details>
<summary><b>中文翻译</b></summary>

不过是新问题。
该示例测试虽然不再内存泄漏，但仍然失败。我怎样才能让它通过？
````
=== 文件开头 stderr722
   % 总计 % 已接收 % Xferd 平均速度 时间 时间 时间 当前
                                  Dload 上传总花费左速度
 
   0 0 0 0 0 0 0 0 --:--:-- --:--:-- --:--:-- 0
 100 6 100 6 0 0 51 0 --:--:-- --:--:-- --:--:-- 109
 100 6 100 6 0 0 49 0 --:--:-- --:--:-- --:--:-- 100
=== 文件结尾 stderr722
=== 文件trace722 的开头
 18:27:49.904592 == 信息：状态：初始化 => 连接句柄 0x5b21e58； 1824 行（连接#-5000）
 18:27:49.942536 == 信息：已添加连接 0。缓存现在包含 1 个成员
 18:27:49.951534 == 信息：[CONN-0-0] 设置，初始化过滤器链
 18:27:49.952307 == 信息: [CONN-0-0] cf_add(filter=SOCKET)
 18:27:49.953269 == 信息: [CONN-0-0][CF-SOCKET] 设置(remotehost=127.0.0.1)
 18:27:49.954720 == 信息：family0 == v4，family1 == v6
 18:27:49.960108 == 信息：尝试 127.0.0.1:35639...
 18:27:49.963624 == 信息: [CONN-0-0][CF-SOCKET] 连接(INIT) -> 0, 完成=0
 18:27:49.964400 == 信息：状态：连接 => 连接句柄 0x5b21e58；第 1880 行（连接 #0）
 18:27:49.973912 == 信息：已连接到 127.0.0.1 (127.0.0.1) 端口 35639 (#0)
 18:27:49.974209 == 信息: [CONN-0-0][CF-SOCKET] 连接(等待) -> 0, 完成=1
 18:27:49.974438 == 信息: [CONN-0-0] 连接(块=0)-> 0, 完成=1
 18:27:49.974709 == 信息：状态：连接 => 协议连接句柄 0x5b21e58； 1988 号线（连接 #0）
 18:27:49.975569 == 信息: [CONN-0-0] 连接(块=0)-> 0, 完成=1
 18:27:49.975918 == 信息：状态：PROTOCONNECT => DO 句柄 0x5b21e58； 2014 号线（连接 #0）
 18:27:49.985702 == 信息: [CONN-0-0][CF-SOCKET] 发送(len=93) -> 93, err=0
 18:27:49.986105 => 发送标头，93 字节 (0x5d)
 0000：获取/ipfs/hello HTTP/1.1
 001a：主机：127.0.0.1:35639
 0031：用户代理：curl/7.87.0-DEV
 004e：接受：*/*
 005b： 
 18:27:49.990232 == 信息：状态：DO => DID 句柄 0x5b21e58；第 2110 行（连接 #0）
 18:27:49.990704 == 信息：状态：DID => 正在执行句柄 0x5b21e58；第 2229 行（连接 #0）
 18:27:49.993643 == 信息: [CONN-0-0][CF-SOCKET] recv() -> 256
 18:27:49.999800 == 信息：将捆绑包标记为不支持多用途
 18:27:50.000350 == 信息：具有持久连接的 HTTP 1.1 或更高版本
 18:27:50.002990 <= Recv 标头，16 字节 (0x10)
 0000：HTTP/1.1 200 好的。
 18:27:50.006669 <= Recv 标头，36 字节 (0x24)
 0000：日期：2010 年 11 月 9 日星期二 14:49:00 GMT。
 18:27:50.008436 <= Recv 标头，25 字节 (0x19)
 0000：服务器：测试服务器/假。
 18:27:50.008670 <= Recv 标头，45 字节 (0x2d)
 0000：最后修改时间：2000 年 6 月 13 日星期二 12:10:00 GMT。
 18:27:50.008833 <= Recv 标头，27 字节 (0x1b)
 0000：ETag：“21025-dc7-39462498”。
 18:27:50.008954 <= Recv 标头，21 字节 (0x15)
 0000：接受范围：字节。
 18:27:50.009800 <= Recv 标头，18 字节 (0x12)
 0000：内容长度：6。
 18:27:50.010612 <= Recv 标头，18 字节 (0x12)
 0000：连接：关闭。
 18:27:50.011846 <= Recv 标头，24 字节 (0x18)
 0000：内容类型：text/html。
 18:27:50.011977 <= Recv 标头，19 字节 (0x13)
 0000：搞笑头：是的。
 18:27:50.014512 <= Recv 标头，1 字节 (0x1)
 0000：。
 18:27:50.015369 <= 接收数据，6 字节 (0x6)
 0000：-foo-。
 18:27:50.018526 == 信息: readwrite_data(handle=0x5b21e58) -> 0
 18:27:50.020687 == 信息: Curl_readwrite(handle=0x5b21e58) -> 0
 18:27:50.021588 == 信息：状态：正在执行 => 完成句柄 0x5b21e58；第 2428 行（连接 #0）
 18:27:50.021923 == 信息: multi_done: 状态: 0 prem: 0 完成: 0
 18:27:50.024720 == 信息: [CONN-0-0] detach_data()
 18:27:50.027249 == 信息：multi_done，不重用连接=0，禁止=0，关闭=1，过早=0，流=0
 18:27:50.029913 == 信息：缓存现在包含 0 个成员
 18:27:50.030429 == 信息: Curl_disconnect(conn #0, dead=0)
 18:27:50.031820 == 信息: [CONN-0-0] Attach_data()
 18:27:50.032170 == 信息: 关闭连接 0
 18:27:50.032576 == 信息: [CONN-0-0] 关闭()
 18:27:50.033981 == 信息: [CONN-0-0] detach_data()
 18:27:50.034317 == 信息: [CONN-0-0] Curl_conn_cf_discard_all()
 18:27:50.034598 == 信息: [CONN-0-0][CF-SOCKET] destroy()
 18:27:50.039467 == 信息：过期已清除（传输 0x5b21e58）
=== 文件结尾trace722

 - 中止测试
* 杀死 http => 96641 的 pid
RUN：pid 96641 的进程发出死亡信号
RUN：进程 pid 96641 被迫通过 SIGKILL 终止
测试完成：

</details>

---
#### #92 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1367900220
- **发布时间:** 2022-12-30T12:43:51Z

<details open>
<summary><b>英文原文</b></summary>

> I'm not sure what i'm supposed to do to make it pass?

I don't know what to answer to this since you have not included this test in the PR. If you provide the test you have problem with maybe I could try and assist from my end?

> Also, just to align testcases. Should i have the following?:
> 
>     1. test with gateway (succeeding, proper gateway url and as if it all works fine)
>     2. test with gateway (failing, broken gateway url)
>     3. test without gateway argument but with gateway found in user dir (repeat of 1 and 2)
>     4. test without any gateway (failing)

If you get all that in, it would be awesome!

</details>

<details>
<summary><b>中文翻译</b></summary>

> 我不确定我应该做什么才能让它通过？

我不知道该怎么回答这个问题，因为您没有将此测试包含在 PR 中。如果您提供您遇到问题的测试，也许我可以尝试从我这边提供帮助？

> 另外，只是为了对齐测试用例。我应该有以下内容吗？：
> 
> 1. 使用网关进行测试（成功，正确的网关 url，并且一切正常）
> 2. 使用网关进行测试（失败，网关 URL 损坏）
> 3. 不使用网关参数但使用在用户目录中找到的网关进行测试（重复 1 和 2）
> 4.没有任何网关的情况下测试（失败）

如果你把所有这些都包含在内，那就太棒了！

</details>

---
#### #93 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1369676835
- **发布时间:** 2023-01-03T11:46:20Z

<details open>
<summary><b>英文原文</b></summary>

Interesting!

Thank you so much! Though i still have no clue how i could've spotted that one myself?
Would you mind spoiling how you discovered the need to add that?

</details>

<details>
<summary><b>中文翻译</b></summary>

有趣的！

太感谢了！尽管我仍然不知道我自己是如何发现那个人的？
你介意破坏你是如何发现需要添加它的吗？

</details>

---
#### #94 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1383179515
- **发布时间:** 2023-01-15T15:25:09Z

<details open>
<summary><b>英文原文</b></summary>

I have a very interesting challenge now!
![image](https://user-images.githubusercontent.com/49061/212547878-1cf2b107-1e59-4471-b769-dae31ed1b466.png)

In the case of a malformed url, I don't see a way to return that to the `operate` function. Error codes returned from the operate function end up in main as application exit codes.

As you can see in the stack trace, determining if a gateway is valid is done quite a few steps deeper. The exact code is triggered from `url_proto` (which calls `ipfs_url_rewrite`). `url_proto` knows the error code (like `CURLE_URL_MALFORMAT`) but that knowledge is lost after that point. `url_proto` only return the url protocol. That on it's own doesn't seem wrong to me but leaves me wondering how to pass that error code back.

Right now I can think of 2 possible ways to solve this.

1. Split gateway validation logic in it's own function (call it `ipfs_validate_gateway_url`) that returns `CURLUE_OK` if the gateway is - semantically - correct or the error cases currently in `url_proto`. This still doesn't solve the problem of how the error code propagates back to main but it does provide a nice single-entry-point to validate a gateway. With this function i could then keep `url_proto` mostly as-is (it would call `ipfs_validate_gateway_url` internally). In the function `single_transfer` right after the current line: `use_proto = url_proto(&per->this_url, config, global);` i'd add a call to this validate function to have the return code and pass that back up the chain if it's not `CURLUE_OK`. This approach does do gateway validation twice which is a bit of a shame.
2. Move ipfs gateway validation from `url_proto` to `single_transfer` (to right before this line `use_proto = url_proto(&per->this_url, config, global);`). Additionally add a bool to `OperationConfig` named `has_valid_ipfs_gateway`. This bool would be set to true/false within `single_transfer` and would be checked for in `url_proto`. When `has_valid_ipfs_gateway` is true then `url_proto` will trigger url rewriting (`ipfs://...` to `http://...`) as is done currently in the patch, just without all the gateway validation as that would already be done at this point.

Both approaches don't quite feel "right". I'm fine implementing either of them but i love you hear your opinion and perhaps another approach better suited to solving the issue.

</details>

<details>
<summary><b>中文翻译</b></summary>

我现在有一个非常有趣的挑战！
![图片](https://user-images.githubusercontent.com/49061/212547878-1cf2b107-1e59-4471-b769-dae31ed1b466.png)

对于格式错误的 url，我看不到将其返回到“operate”函数的方法。从操作函数返回的错误代码最终在 main 中作为应用程序退出代码。

正如您在堆栈跟踪中看到的那样，确定网关是否有效需要深入几个步骤。确切的代码是从“url_proto”（调用“ipfs_url_rewrite”）触发的。 `url_proto` 知道错误代码（如 `CURLE_URL_MALFORMAT`），但此后该知识就会丢失。 `url_proto` 仅返回 url 协议。这本身对我来说似乎并没有错，但让我想知道如何将错误代码传递回来。

现在我可以想到两种可能的方法来解决这个问题。

1. 将网关验证逻辑拆分到其自己的函数中（称为“ipfs_validate_gateway_url”），如果网关在语义上正确或当前在“url_proto”中存在错误情况，则返回“CURLUE_OK”。这仍然不能解决错误代码如何传播回主程序的问题，但它确实提供了一个很好的单入口点来验证网关。有了这个函数，我就可以保持“url_proto”大部分原样（它会在内部调用“ipfs_validate_gateway_url”）。在当前行之后的函数“single_transfer”中：“use_proto = url_proto(&per->this_url, config, global);”我将添加对此验证函数的调用以获取返回代码，如果不是“CURLUE_OK”，则将其传递回链。这种方法确实进行了两次网关验证，这有点遗憾。
2. 将 ipfs 网关验证从 `url_proto` 移至 `single_transfer`（位于此行 `use_proto = url_proto(&per->this_url, config, global);` 之前）。另外，向“OperationConfig”添加一个名为“has_valid_ipfs_gateway”的布尔值。该布尔值将在“single_transfer”中设置为 true/false，并在“url_proto”中进行检查。当“has_valid_ipfs_gateway”为 true 时，“url_proto”将触发 url 重写（“ipfs://...”到“http://...”），就像补丁中当前所做的那样，只是没有所有网关验证，因为此时已经完成了。

这两种方法都不太“正确”。我可以很好地实现其中任何一个，但我喜欢您听到您的意见，也许还有另一种更适合解决问题的方法。

</details>

---
#### #95 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1556975188
- **发布时间:** 2023-05-22T10:33:15Z

<details open>
<summary><b>英文原文</b></summary>

What's the current status here? It looks like we just need a few more tests or is there anything else left?

</details>

<details>
<summary><b>中文翻译</b></summary>

这里目前的状况如何？看起来我们只需要再进行一些测试，或者还剩下什么吗？

</details>

---
#### #96 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1580833761
- **发布时间:** 2023-06-07T13:32:44Z

<details open>
<summary><b>英文原文</b></summary>

Hi @bagder, sorry for the very late response and lack of anything done here. I needed some time for different things.

I'm back though :)
I had an open question, see my previous post. Beyond that some more test + the fixes for those test is indeed all that's left to do.

I'll push an update in a few days that hopefully implements the tests + fixes the issues found during testing. Realistically that's probably going to be 10+ commit attempts before the plethora of tests pass again ;)

</details>

<details>
<summary><b>中文翻译</b></summary>

嗨@bagder，很抱歉这么晚才回复并且这里没有做任何事情。我需要一些时间来做不同的事情。

不过我回来了:)
我有一个悬而未决的问题，请参阅我之前的帖子。除此之外，还有更多的测试+这些测试的修复确实是剩下要做的事情。

我将在几天内推送更新，希望能够实现测试并修复测试期间发现的问题。实际上，在大量测试再次通过之前，可能需要 10 次以上的提交尝试；）

</details>

---
#### #97 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1605944829
- **发布时间:** 2023-06-25T08:41:09Z

<details open>
<summary><b>英文原文</b></summary>

1. The test 1268 fail looks real as you get an extra `Warning: Couldn't find a known_hosts file` output there
2. Please rebase, squash your commit set into the least number of commits you think are sensible then force-push. No need to complicate the life of reviewers and mergers by having almost 50 commits here.
3. I will personally be away for the next two weeks so expect me to take a while to give my next round of reviews

</details>

<details>
<summary><b>中文翻译</b></summary>

1. 测试 1268 失败看起来很真实，因为您会在那里得到额外的“警告：找不到已知主机文件”输出
2. 请变基，将您的提交集压缩为您认为合理的最少提交数量，然后强制推送。没有必要因为这里有近 50 次提交而使审阅者和合并的工作变得复杂。
3. 我个人将在接下来的两周内离开，所以预计我会花一些时间来进行下一轮评论

</details>

---
#### #98 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1612922797
- **发布时间:** 2023-06-29T11:13:44Z

<details open>
<summary><b>英文原文</b></summary>

@bagder

- Squashed it into 1 commit. It would've been one commit if i didn't have the steep curl learning curve ;)
- Any feedback on top of this will be commits on their own.
- Let's handle https://github.com/curl/curl/pull/11386 before this one. The fix for that PR is needed here, provided that `url_proto` is going to get a more detailed return value.

</details>

<details>
<summary><b>中文翻译</b></summary>

@巴格德

- 将其压缩为 1 次提交。如果我没有陡峭的卷曲学习曲线，这将是一项承诺；）
- 除此之外的任何反馈都将由他们自己提交。
- 让我们在此之前处理 https://github.com/curl/curl/pull/11386 。这里需要修复该 PR，前提是“url_proto”将获得更详细的返回值。

</details>

---
#### #99 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1671551149
- **发布时间:** 2023-08-09T14:48:44Z

<details open>
<summary><b>英文原文</b></summary>

Oke, wtf.

Testcase 722 (that i added)
It fails in multiple ways.

1. First version, whole file is unix line ending, protocol section is CRLF line ending. That fails on some specific nodes because the protocol section had unix line endings and you tell the testsuite it's crlf/dos.
2. So i changed it to all unix line endings (and removing the `crlf="yes"` tag. That fails on many nodes.
3. Then i changed it all to CRLF line endings and added `crlf="yes"` back in too. That **also** fails on many nodes.

After inspecting some other test files (notably `test718`) i see that it's `file test718` output is:
```
test718: ASCII text, with CRLF, LF line terminators
```

Inspecting that file with `cat -e test718` shows that the file is "mostly" with unix line endings (marked by a `$` in the cat output). The protocol part is in CRLF output (marked by a `^M$`). The notable difference there is that it lacks the `crlf="yes"` tag in the `protocol` element. I presume that's why it passes and my original version (point 1 from the above listing) failed.

This seems very wrong to me. Having different line endings in the same file is just asking for trouble. Also, i know of no editor (is there one?) that allows to manually change line endings on specific lines (again, case 1 from above)

I'm setting the line endings on the files i added all to UNIX style but i have no clue on how to make these tests pass now. 
Any suggestions @bagder ?

Sidenote, i assume that if you flip the line endings on `test718` to unix that it will fail too on some nodes.

</details>

<details>
<summary><b>中文翻译</b></summary>

好吧，wtf。

测试用例 722（我添加的）
它以多种方式失败。

1. 第一个版本，整个文件是unix行结尾，协议部分是CRLF行结尾。这在某些特定节点上失败，因为协议部分有 unix 行结尾，并且您告诉测试套件它是 crlf/dos。
2.所以我将其更改为所有unix行结尾（并删除了`crlf =“yes”`标签。这在许多节点上失败了。
3. 然后我将其全部更改为 CRLF 行结尾，并添加了 `crlf="yes"` 。这**也**在许多节点上失败。

在检查了一些其他测试文件（特别是“test718”）后，我发现它的“file test718”输出是：
````
test718：ASCII 文本，带有 CRLF、LF 行终止符
````

使用“cat -e test718”检查该文件表明该文件“大部分”以 unix 行结尾（在 cat 输出中由“$”标记）。协议部分位于 CRLF 输出中（用“^M$”标记）。显着的区别是它在 `protocol` 元素中缺少 `crlf="yes"` 标签。我想这就是它通过而我的原始版本（上面列表中的第 1 点）失败的原因。

这对我来说似乎非常错误。在同一个文件中使用不同的行结尾只会带来麻烦。另外，我知道没有编辑器（有吗？）允许手动更改特定行上的行结尾（同样，上面的情况 1）

我正在为所有添加到 UNIX 样式的文件设置行结尾，但我现在不知道如何让这些测试通过。 
有什么建议@bagder吗？

旁注，我假设如果你将 `test718` 上的行结尾翻转为 unix，它在某些节点上也会失败。

</details>

---
#### #100 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1680895705
- **发布时间:** 2023-08-16T16:10:31Z

<details open>
<summary><b>英文原文</b></summary>

Yay, spellcheck is happy now. Turns out the errors came form `docs/cmdline-opts/ipfs-gateway.d`. Apparently URL's intended as examples should have a little more space around it to trigger the example view and exclude them from spellchecking. And it had a couple more words needing attention.

Will look at the other bots that have failing tests. Not sure what's wrong there though..

</details>

<details>
<summary><b>中文翻译</b></summary>

是的，拼写检查现在很高兴。事实证明，错误来自“docs/cmdline-opts/ipfs-gateway.d”。显然，作为示例的 URL 周围应该有更多的空间，以触发示例视图并将它们排除在拼写检查之外。其中还有几个词需要注意。

将查看其他测试失败的机器人。但不确定那里出了什么问题..

</details>

---
#### #101 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1683537874
- **发布时间:** 2023-08-18T08:13:40Z

<details open>
<summary><b>英文原文</b></summary>

I propose the following patch. It simplifies and cleans up a little, and it seems to fix the torture tests as well:

~~~diff
From 4f5606861a21f59e4b231ebc4b0ce7ce34eae589 Mon Sep 17 00:00:00 2001
From: Daniel Stenberg <daniel@haxx.se>
Date: Fri, 18 Aug 2023 10:12:20 +0200
Subject: [PATCH] simplify, fix the torture test errors

---
 src/tool_cfgable.h |   5 --
 src/tool_operate.c | 152 +++++++++++++++++++++------------------------
 2 files changed, 72 insertions(+), 85 deletions(-)

diff --git a/src/tool_cfgable.h b/src/tool_cfgable.h
index 3f06bf3d5..57e8fce52 100644
--- a/src/tool_cfgable.h
+++ b/src/tool_cfgable.h
@@ -328,14 +328,9 @@ struct GlobalConfig {
   struct OperationConfig *first;
   struct OperationConfig *current;
   struct OperationConfig *last;   /* Always last in the struct */
 };
 
-struct URLProtoResult {
-  char *proto;                    /* The protocol as discovered by url_proto */
-  CURLcode result;                /* The result of protocol parsing */
-};
-
 void config_init(struct OperationConfig *config);
 void config_free(struct OperationConfig *config);
 
 #endif /* HEADER_CURL_TOOL_CFGABLE_H */
diff --git a/src/tool_operate.c b/src/tool_operate.c
index 531304918..561bfec48 100644
--- a/src/tool_operate.c
+++ b/src/tool_operate.c
@@ -866,91 +866,93 @@ clean:
 
   if(ipfsurl) {
     curl_url_cleanup(ipfsurl);
   }
 
+  switch(result) {
+  case CURLE_URL_MALFORMAT:
+    helpf(stderr, "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Gateway-file-and-"
+          "environment-variable for more "
+          "information for more information");
+    break;
+  case CURLE_FILE_COULDNT_READ_FILE:
+    helpf(stderr, "IPFS automatic gateway detection "
+          "failure. Visit https://curl.se/docs/"
+          "ipfs.html#Malformed-gateway-URL for "
+          "more information for more "
+          "information");
+    break;
+  case CURLE_BAD_FUNCTION_ARGUMENT:
+    helpf(stderr, "--ipfs-gateway argument results in "
+          "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Malformed-gateway-URL "
+          "for more information for more "
+          "information");
+    break;
+  default:
+    break;
+  }
+
   return result;
 }
 
 /*
  * Return the protocol token for the scheme used in the given URL
  */
-static struct URLProtoResult url_proto(char **url,
-                             struct OperationConfig *config)
+static CURLcode url_proto(char **url,
+                          struct OperationConfig *config,
+                          char **scheme)
 {
-  struct URLProtoResult res;
+  CURLcode result = CURLE_OK;
   CURLU *uh = curl_url();
-
-  res.proto = NULL;
-  res.result = CURLE_OK;
+  char *proto;
+  char *schemep = NULL;
+  *scheme = NULL;
 
   if(uh) {
     if(*url) {
-      if(curl_url_set(uh, CURLUPART_URL, *url,
-                      CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)
-         == CURLUE_OK) {
-        char *schemep = NULL;
-        if(curl_url_get(uh, CURLUPART_SCHEME, &schemep,
-                         CURLU_DEFAULT_SCHEME) == CURLUE_OK
-           && schemep) {
-          if(curl_strequal(schemep, "ipfs")
-             || curl_strequal(schemep, "ipns")) {
-              res.result = ipfs_url_rewrite(uh, schemep, url, config);
-            if(res.result != CURLE_OK) {
-              switch(res.result) {
-              case CURLE_URL_MALFORMAT:
-                helpf(stderr, "malformed URL. Visit https://curl.se/"
-                              "docs/ipfs.html#Gateway-file-and-"
-                              "environment-variable for more "
-                              "information for more information");
-                break;
-              case CURLE_FILE_COULDNT_READ_FILE:
-                helpf(stderr, "IPFS automatic gateway detection "
-                              "failure. Visit https://curl.se/docs/"
-                              "ipfs.html#Malformed-gateway-URL for "
-                              "more information for more "
-                              "information");
-                break;
-              case CURLE_BAD_FUNCTION_ARGUMENT:
-                helpf(stderr, "--ipfs-gateway argument results in "
-                              "malformed URL. Visit https://curl.se/"
-                              "docs/ipfs.html#Malformed-gateway-URL "
-                              "for more information for more "
-                              "information");
-                break;
-              default:
-                break;
-              }
-            }
-
-            res.proto = strdup(schemep);
+      if(!curl_url_set(uh, CURLUPART_URL, *url,
+                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME) &&
+         !curl_url_get(uh, CURLUPART_SCHEME, &schemep,
+                       CURLU_DEFAULT_SCHEME)) {
+        if(curl_strequal(schemep, "ipfs") ||
+           curl_strequal(schemep, "ipns")) {
+          result = ipfs_url_rewrite(uh, schemep, url, config);
+          if(!result) {
+            proto = strdup(schemep);
+            if(!proto)
+              goto nomem;
           }
-          else {
-            const char *proto = proto_token(schemep);
-
-            if(proto)
-              res.proto = strdup(proto);
-
-            if(!res.proto) {
-              res.result = CURLE_UNSUPPORTED_PROTOCOL;
-            }
-            else
-              res.result = CURLE_OK;
+        }
+        else {
+          const char *p = proto_token(schemep);
+          if(p) {
+            proto = strdup(p);
+            if(!proto)
+              goto nomem;
           }
+          else
+            result = CURLE_UNSUPPORTED_PROTOCOL;
         }
-
-        if(schemep)
-          curl_free(schemep);
       }
     }
     curl_url_cleanup(uh);
+    curl_free(schemep);
   }
 
-  if(!res.proto)
-    res.proto = strdup("???");
-
-  return res;
+  if(!proto) {
+    proto = strdup("unknown");
+    if(!proto)
+      result = CURLE_OUT_OF_MEMORY;
+  }
+  *scheme = proto;
+  return result;
+nomem:
+  curl_url_cleanup(uh);
+  curl_free(schemep);
+  return CURLE_OUT_OF_MEMORY;
 }
 
 /* create the next (singular) transfer */
 static CURLcode single_transfer(struct GlobalConfig *global,
                                 struct OperationConfig *config,
@@ -962,13 +964,11 @@ static CURLcode single_transfer(struct GlobalConfig *global,
   struct getout *urlnode;
   bool orig_noprogress = global->noprogress;
   bool orig_isatty = global->isatty;
   struct State *state = &config->state;
   char *httpgetfields = state->httpgetfields;
-  struct URLProtoResult use_proto;
-  use_proto.proto = NULL;
-  use_proto.result = CURLE_OK;
+  char *proto = NULL;
 
   *added = FALSE; /* not yet */
 
   if(config->postfields) {
     if(config->use_httpget) {
@@ -1494,23 +1494,15 @@ static CURLcode single_transfer(struct GlobalConfig *global,
         if(result)
           break;
 
 
         /* it might have a result from a previous iteration, free proto */
-        if(use_proto.proto) {
-          Curl_safefree(use_proto.proto);
-          use_proto.result = CURLE_OK;
-        }
-
-        use_proto = url_proto(&per->this_url, config);
+        Curl_safefree(proto);
 
-        if((!strcmp(use_proto.proto, "ipfs") ||
-            !strcmp(use_proto.proto, "ipns")) &&
-           use_proto.result) {
-          result = use_proto.result;
+        result = url_proto(&per->this_url, config, &proto);
+        if(result)
           break;
-        }
 
         /* On most modern OSes, exiting works thoroughly,
            we'll clean everything up via exit(), so don't bother with
            slow cleanups. Crappy ones might need to skip this.
            Note: avoid having this setopt added to the --libcurl source
@@ -1762,11 +1754,11 @@ static CURLcode single_transfer(struct GlobalConfig *global,
           my_setopt(curl, CURLOPT_RESUME_FROM_LARGE, CURL_OFF_T_C(0));
 
         my_setopt_str(curl, CURLOPT_KEYPASSWD, config->key_passwd);
         my_setopt_str(curl, CURLOPT_PROXY_KEYPASSWD, config->proxy_key_passwd);
 
-        if(use_proto.proto == proto_scp || use_proto.proto == proto_sftp) {
+        if(proto == proto_scp || proto == proto_sftp) {
 
           /* SSH and SSL private key uses same command-line option */
           /* new in libcurl 7.16.1 */
           my_setopt_str(curl, CURLOPT_SSH_PRIVATE_KEYFILE, config->key);
           /* new in libcurl 7.16.1 */
@@ -2038,11 +2030,11 @@ static CURLcode single_transfer(struct GlobalConfig *global,
         }
 
         if(config->path_as_is)
           my_setopt(curl, CURLOPT_PATH_AS_IS, 1L);
 
-        if((use_proto.proto == proto_scp || use_proto.proto == proto_sftp) &&
+        if((proto == proto_scp || proto == proto_sftp) &&
            !config->insecure_ok) {
           char *known = findfile(".ssh/known_hosts", FALSE);
           if(known) {
             /* new in curl 7.19.6 */
             result = res_setopt_str(curl, CURLOPT_SSH_KNOWNHOSTS, known);
@@ -2466,12 +2458,12 @@ static CURLcode single_transfer(struct GlobalConfig *global,
     }
     break;
   }
   Curl_safefree(state->outfiles);
 
-  if(use_proto.proto)
-    Curl_safefree(use_proto.proto);
+  if(proto)
+    Curl_safefree(proto);
 
   if(!*added || result) {
     *added = FALSE;
     single_transfer_cleanup(config);
   }
-- 
2.40.1

</details>

<details>
<summary><b>中文翻译</b></summary>

我建议使用以下补丁。它简化并清理了一些，并且似乎还修复了酷刑测试：

~~~差异
来自 4f5606861a21f59e4b231ebc4b0ce7ce34eae589 2001 年 9 月 17 日星期一 00:00:00
来自：丹尼尔·斯坦伯格 <daniel@haxx.se>
日期：2023 年 8 月 18 日星期五 10:12:20 +0200
主题：[PATCH]简化，修复酷刑测试错误

---
 src/tool_cfgable.h |   5——
 src/tool_operate.c | src/tool_operate.c | 152 +++++++++++++++++++++++------------------------
 更改了 2 个文件，插入了 72 个（+），删除了 85 个（-）

diff --git a/src/tool_cfgable.h b/src/tool_cfgable.h
索引 3f06bf3d5..57e8fce52 100644
---a/src/tool_cfgable.h
+++ b/src/tool_cfgable.h
@@ -328,14 +328,9 @@ 结构 GlobalConfig {
   结构操作配置*第一；
   结构操作配置*当前；
   结构操作配置*最后；   /* 始终位于结构体的最后 */
 };
 
-struct URLProtoResult {
- 字符*原型；                    /* url_proto 发现的协议 */
- CURLcode结果；                /* 协议解析结果 */
-}；
-
 无效 config_init(struct OperationConfig *config);
 void config_free(struct OperationConfig *config);
 
 #endif /* HEADER_CURL_TOOL_CFGABLE_H */
diff --git a/src/tool_operate.c b/src/tool_operate.c
索引 531304918..561bfec48 100644
---a/src/tool_operate.c
+++ b/src/tool_operate.c
@@ -866,91 +866,93 @@ 干净：
 
   如果（ipfsurl）{
     curl_url_cleanup(ipfsurl);
   }
 
+ 开关（结果）{
+ 案例 CURLE_URL_MALFORMAT：
+ helpf(stderr, "URL 格式错误。访问 https://curl.se/"
+“docs/ipfs.html#Gateway-file-and-”
+“更多环境变量”
+“了解更多信息”）；
+ 中断；
+ 案例 CURLE_FILE_COULDNT_READ_FILE:
+ helpf(stderr, "IPFS自动网关检测"
+“失败。访问 https://curl.se/docs/”
+“ipfs.html#Malformed-gateway-URL for”
+“更多信息了解更多”
+“信息”）；
+ 中断；
+ 案例 CURLE_BAD_FUNCTION_ARGUMENT：
+ helpf(stderr, "--ipfs-gateway 参数结果为 "
+“URL 格式错误。访问 https://curl.se/”
+“docs/ipfs.html#Malformed-gateway-URL”
+“了解更多信息了解更多”
+“信息”）；
+ 中断；
+ 默认：
+ 中断；
+ }
+
   返回结果；
 }
 
 /*
  * 返回给定 URL 中使用的方案的协议令牌
  */
-静态结构 URLProtoResult url_proto(char **url,
- 结构操作配置*配置）
+静态CURLcode url_proto(char **url,
+ 结构操作配置 *config,
+ 字符 **方案）
 {
- 结构 URLProtoResult res；
+ CURLcode 结果 = CURLE_OK;
   CURLU *呃=curl_url();
-
- res.proto = NULL;
- res.result = CURLE_OK;
+ char *原型；
+ char *schemep = NULL;
+ *方案= NULL;
 
   如果（呃）{
     如果（*网址）{
- if(curl_url_set(呃，CURLUPART_URL，*url，
- CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME）
- == CURLUE_OK) {
- char *schemep = NULL;
- if(curl_url_get(呃，CURLUPART_SCHEME，&schemep，
- CURLU_DEFAULT_SCHEME) == CURLUE_OK
- && 方案p) {
- if(curl_strequal(schemep,“ipfs”)
- || curl_strequal（schemep，“ipns”））{
- res.result = ipfs_url_rewrite(呃,schemep,url,config);
- if(res.result != CURLE_OK) {
- 开关（res.结果）{
- 案例 CURLE_URL_MALFORMAT：
- helpf(stderr,“URL 格式错误。访问 https://curl.se/”
- “docs/ipfs.html#Gateway-file-and-”
- “环境变量更多”
- “了解更多信息”）；
-                休息;
- 案例CURLE_FILE_COULDNT_READ_FILE：
- helpf(stderr, "IPFS自动网关检测"
- “失败。访问 https://curl.se/docs/”
- “ipfs.html#Malformed-gateway-URL 为”
- “更多信息了解更多”
- “信息”）；
-                休息;
- CURLE_BAD_FUNCTION_ARGUMENT 情况：
- helpf(stderr, "--ipfs-gateway 参数结果为 "
- “URL 格式错误。访问 https://curl.se/”
- “docs/ipfs.html#Malformed-gateway-URL ”
-“欲了解更多信息

</details>

---
#### #102 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1683942724
- **发布时间:** 2023-08-18T13:43:42Z

<details open>
<summary><b>英文原文</b></summary>

Thank you for that patch @bagder!
Nice of you to offer a helping hand like that. That's much appreciated!

I like the alternative cleaner approach! Pushed that patch + a couple initialize fixes.

**edit.**
Ha :)
I see you made the exact same mistake i did.

1. url_proto, when it detects ipfs/ipns, should always set the protocol.
2. when checking for the url_proto return, only do so for ipfs/ipns. In any other case - even if it's wrong - ignore it's output.

I fixed it up to do just that, tests are in progress now.

Sidenote, this logic does feel very counter intuitive. It's what's required to get it working in the current flow of the tool and without breaking a ton of tests. That's not ideal. It works, for now, but perhaps rethinking this approach later could be beneficial to curl's codebase. It's way out of scope for here and now though.

</details>

<details>
<summary><b>中文翻译</b></summary>

谢谢你的补丁@bagder！
你能提供这样的帮助真是太好了。非常感谢！

我喜欢另一种更清洁的方法！推送了该补丁+一些初始化修复。

**编辑。**
哈:)
我发现你犯了和我一模一样的错误。

1. url_proto，当它检测到ipfs/ipns时，应该始终设置协议。
2. 检查 url_proto 返回时，仅对 ipfs/ipns 进行检查。在任何其他情况下 - 即使它是错误的 - 忽略它的输出。

我已修复它来做到这一点，测试正在进行中。

旁注，这个逻辑确实感觉非常违反直觉。这是让它在工具的当前流程中工作并且不破坏大量测试所需要的。这并不理想。目前它是有效的，但也许稍后重新考虑这种方法可能对curl 的代码库有益。不过，这超出了此时此地的范围。

</details>

---
#### #103 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1685116818
- **发布时间:** 2023-08-19T21:38:51Z

<details open>
<summary><b>英文原文</b></summary>

Edit: Rewrote post.

@bagder I just spend another full day on this. Not the first full day on curl this week, this really must **stop**! 99% of the time i spend on this is just downright annoying grunt work to get the build bots to flip green. Perhaps unsurprisingly, I've had it. We need to change approaches here cause this is just is not going to work anymore. Don't give me the reasoning that i can ask someone else. The issue isn't the IPFS side of things (that works and was working fairly quick after starting this, well over a **year** ago! The curl specifics are blocking me hard now, that's where i need help.

I've added IPFS as protocol, that works and looks better. Yay for that.
But it pulls open a can of issues that i just can't solve anymore, nor should you expect me to. This goes into the depths of adding a new protocol which already lead me through the realm of curlopt, --protocols, curl-config, cmake and configure, and now proto deny options. And i'm sure something else will pop up once i fix that. This does feel like i'm slowly inching towards library-side implementation which you **explicitly** told me **not** to do, it's a tool-side only implementation!

I see two options going forward. Which path would be best in your opinion?

1. Revert back to the state where it was nearly fully working. This is including the string based checks. IPFS and IPNS would be magically supported protocols without curl exposing those protocols as supported. Consequently and option specific to protocols (like disabling) would have no effect on those. I can do this and can finish this patch.

2. We go the full on protocol supported route. It's the best and cleanest way! But it's also the most complex way that i simply won't do anymore. It's a tour throughout the deep corners of curl which really should be left to those knowing best what those curl places are about. In this case i'm reliant on you to help implement the curl tool specifics to get in a acceptable shape.

</details>

<details>
<summary><b>中文翻译</b></summary>

编辑：重写帖子。

@bagder我又花了一整天的时间来处理这个问题。这不是本周第一整天的curl，这真的必须**停止**！我花在这上面的 99% 的时间只是为了让构建机器人变成绿色而进行彻底烦人的繁重工作。也许毫不奇怪，我已经拥有了它。我们需要改变这里的方法，因为这不再起作用了。不要给我理由让我可以问别人。问题不在于 IPFS 方面（在一年多前），它可以工作，并且在启动后运行得相当快！curl 的具体细节现在阻碍了我，这就是我需要帮助的地方。

我添加了 IPFS 作为协议，它工作起来而且看起来更好。是的。
但这打开了一系列我无法解决的问题，你也不应该指望我能解决。这深入到添加一个新协议，它已经引导我完成了curlopt、--protocols、curl-config、cmake 和configure 的领域，现在又介绍了proto Deny 选项。我确信一旦我解决了这个问题，就会出现其他问题。这确实感觉我正在慢慢走向库端实现，你**明确**告诉我**不要**这样做，它只是工具端实现！

我认为未来有两种选择。您认为哪条路最好？

1. 恢复到几乎完全工作的状态。这包括基于字符串的检查。 IPFS 和 IPNS 将成为神奇支持的协议，而无需curl 公开这些协议的支持。因此，特定于协议的选项（例如禁用）不会对这些协议产生影响。我可以做到这一点并且可以完成这个补丁。

2. 我们采用完整的协议支持路线。这是最好、最干净的方法！但这也是最复杂的方法，我根本不会再这样做了。这是一次穿越卷曲深角的游览，真正应该留给那些最了解这些卷曲地方的人。在这种情况下，我依靠您来帮助实现卷曲工具的细节，以获得可接受的形状。

</details>

---
#### #104 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1685406335
- **发布时间:** 2023-08-20T21:55:59Z

<details open>
<summary><b>英文原文</b></summary>

Don't touch code in `lib/` since this is src-only. And we don't consider it a "built-in" protocol, as that means a protocol that the library supports.

~~~diff
From bada73355e84c9fc48c5f1e45ae32f7ceb2e4786 Mon Sep 17 00:00:00 2001
From: Daniel Stenberg <daniel@haxx.se>
Date: Sun, 20 Aug 2023 23:54:50 +0200
Subject: [PATCH] make tests work again

---
 lib/version.c      | 3 +--
 src/tool_libinfo.c | 6 ++----
 2 files changed, 3 insertions(+), 6 deletions(-)

diff --git a/lib/version.c b/lib/version.c
index ac892adce..47304259e 100644
--- a/lib/version.c
+++ b/lib/version.c
@@ -387,12 +387,11 @@ static const char * const supported_protocols[] = {
   "ws",
 #endif
 #if defined(USE_SSL) && defined(USE_WEBSOCKETS)
   "wss",
 #endif
-  "ipfs",
-  "ipns",
+
   NULL
 };
 
 /*
  * Feature presence run-time check functions.
diff --git a/src/tool_libinfo.c b/src/tool_libinfo.c
index c4b57401a..0bf3a90bf 100644
--- a/src/tool_libinfo.c
+++ b/src/tool_libinfo.c
@@ -49,12 +49,12 @@ const char *proto_http = NULL;
 const char *proto_https = NULL;
 const char *proto_rtsp = NULL;
 const char *proto_scp = NULL;
 const char *proto_sftp = NULL;
 const char *proto_tftp = NULL;
-const char *proto_ipfs = NULL;
-const char *proto_ipns = NULL;
+const char *proto_ipfs = "ipfs";
+const char *proto_ipns = "ipns";
 
 static struct proto_name_tokenp {
   const char   *proto_name;
   const char  **proto_tokenp;
 } const possibly_built_in[] = {
@@ -65,12 +65,10 @@ static struct proto_name_tokenp {
   { "https",    &proto_https },
   { "rtsp",     &proto_rtsp  },
   { "scp",      &proto_scp   },
   { "sftp",     &proto_sftp  },
   { "tftp",     &proto_tftp  },
-  { "ipfs",     &proto_ipfs  },
-  { "ipns",     &proto_ipns  },
   {  NULL,      NULL         }
 };
 
 bool feature_altsvc = FALSE;
 bool feature_brotli = FALSE;
-- 
2.40.1

</details>

<details>
<summary><b>中文翻译</b></summary>

不要触摸 `lib/` 中的代码，因为这是仅限 src 的。我们不认为它是“内置”协议，因为这意味着该库支持的协议。

~~~差异
来自 bada73355e84c9fc48c5f1e45ae32f7ceb2e4786 2001 年 9 月 17 日星期一 00:00:00
来自：丹尼尔·斯坦伯格 <daniel@haxx.se>
日期：2023年8月20日星期日23:54:50 +0200
主题：[PATCH] 让测试再次工作

---
 lib/版本.c | 3+--
 src/tool_libinfo.c | src/tool_libinfo.c | 6++----
 更改了 2 个文件，插入了 3 个（+），删除了 6 个（-）

diff --git a/lib/version.c b/lib/version.c
索引 ac892adce..47304259e 100644
---a/lib/version.c
+++ b/lib/version.c
@@ -387,12 +387,11 @@ static const char * constsupported_protocols[] = {
   “ws”，
 #endif
 #如果已定义(USE_SSL) && 已定义(USE_WEBSOCKETS)
   “wss”，
 #endif
-“ipfs”，
-“IPNS”，
+
   空值
 };
 
 /*
  * 具有运行时检查功能。
diff --git a/src/tool_libinfo.c b/src/tool_libinfo.c
索引 c4b57401a..0bf3a90bf 100644
---a/src/tool_libinfo.c
+++ b/src/tool_libinfo.c
@@ -49,12 +49,12 @@ const char *proto_http = NULL;
 const char *proto_https = NULL;
 const char *proto_rtsp = NULL;
 const char *proto_scp = NULL;
 const char *proto_sftp = NULL;
 const char *proto_tftp = NULL;
-const char *proto_ipfs = NULL;
-const char *proto_ipns = NULL;
+const char *proto_ipfs = "ipfs";
+const char *proto_ipns = "ipns";
 
 静态结构 proto_name_tokenp {
   const char *proto_name;
   const char **proto_tokenp;
 } const 可能内置[] = {
@@ -65,12 +65,10 @@ 静态结构 proto_name_tokenp {
   {“https”，&proto_https }，
   {“rtsp”，&proto_rtsp}，
   {“scp”，&proto_scp}，
   { “sftp”, &proto_sftp },
   {“tftp”，&proto_tftp}，
- {“ipfs”，&proto_ipfs}，
- { "ipns", &proto_ipns },
   { 空，空 }
 };
 
 布尔feature_altsvc = FALSE；
 布尔feature_brotli = FALSE;
-- 
2.40.1

</details>

---
#### #105 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1685725728
- **发布时间:** 2023-08-21T06:27:26Z

<details open>
<summary><b>英文原文</b></summary>

I forgot a little piece. It also made me realize there is no test case using `ipns://`...

~~~diff
From 377c1dd7b34a9d33d133e9d34a3b316469ada9b6 Mon Sep 17 00:00:00 2001
From: Daniel Stenberg <daniel@haxx.se>
Date: Mon, 21 Aug 2023 08:26:17 +0200
Subject: [PATCH] oops

---
 src/tool_libinfo.c | 6 ++++++
 1 file changed, 6 insertions(+)

diff --git a/src/tool_libinfo.c b/src/tool_libinfo.c
index 0bf3a90bf..c0c60ba8c 100644
--- a/src/tool_libinfo.c
+++ b/src/tool_libinfo.c
@@ -202,7 +202,13 @@ const char *proto_token(const char *proto)
   if(!proto)
     return NULL;
   for(builtin = built_in_protos; *builtin; builtin++)
     if(curl_strequal(*builtin, proto))
       break;
+  if(!*builtin) {
+    if(curl_strequal("ipfs", proto))
+      return proto_ipfs;
+    else if(curl_strequal("ipns", proto))
+      return proto_ipns;
+  }
   return *builtin;
 }
-- 
2.40.1

</details>

<details>
<summary><b>中文翻译</b></summary>

我忘记了一小块。这也让我意识到没有使用“ipns://”的测试用例......

~~~差异
来自 377c1dd7b34a9d33d133e9d34a3b316469ada9b6 2001 年 9 月 17 日星期一 00:00:00
来自：丹尼尔·斯坦伯格 <daniel@haxx.se>
日期：2023 年 8 月 21 日星期一 08:26:17 +0200
主题：[补丁] 哎呀

---
 src/tool_libinfo.c | src/tool_libinfo.c | 6 ++++++
 更改了 1 个文件，插入了 6 次(+)

diff --git a/src/tool_libinfo.c b/src/tool_libinfo.c
索引 0bf3a90bf..c0c60ba8c 100644
---a/src/tool_libinfo.c
+++ b/src/tool_libinfo.c
@@ -202,7 +202,13 @@ const char *proto_token(const char *proto)
   如果（！原型）
     返回空值；
   for(内置=built_in_protos; *内置;内置++)
     if(curl_strequal(*内置, 原型))
       打破；
+ if(!*内置) {
+ if(curl_strequal("ipfs", 原型))
+ 返回 proto_ipfs；
+ else if(curl_strequal("ipns", 原型))
+返回proto_ipns；
+ }
   返回*内置；
 }
-- 
2.40.1

</details>

---
#### #106 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1685742791
- **发布时间:** 2023-08-21T06:43:41Z

<details open>
<summary><b>英文原文</b></summary>

> I forgot a little piece. 

Yup, the build nodes discovered that ;)
I just changed it but in url_proto instead. It seems cleaner there imho as all the info is already there, just need to prevent proto_token form running and doing my own. It also keeps proto_token dedicated to build-in tokens. See the [diff](https://github.com/curl/curl/pull/8805/commits/f337ed5a56fd3d46bc9563f3a07def4fb7be5f50).

> It also made me realize there is no test case using ipns://...

Not one more test is added by me till this thing is green with all that there currently is w.r.t. tests.
Adding ipns after that is easy as it's literally repeating a test but string-replace ipfs with ipns. From a curl point of view nothing is different besides the name.
Also a solution for the line endings still needs to be found.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 我忘记了一小部分。 

是的，构建节点发现了这一点；）
我只是改变了它，但是在 url_proto 中。恕我直言，它看起来更干净，因为所有信息都已经在那里，只需要防止 proto_token 表单运行并执行我自己的操作。它还使 proto_token 专用于内置令牌。请参阅[差异](https://github.com/curl/curl/pull/8805/commits/f337ed5a56fd3d46bc9563f3a07def4fb7be5f50)。

> 这也让我意识到没有使用 ipns:// 的测试用例...

在这个东西变成绿色并包含当前所有内容之前，我不会再添加任何测试。测试。
之后添加 ipns 很容易，因为它实际上是重复测试，但用 ipns 字符串替换 ipfs。从卷曲的角度来看，除了名称之外没有什么不同。
此外，仍然需要找到行结尾的解决方案。

</details>

---
#### #107 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1688293195
- **发布时间:** 2023-08-22T14:24:59Z

<details open>
<summary><b>英文原文</b></summary>

@bagder I'm stuck on the testcases.

There's 6 failing checks.
2 of which are freebsd install failures. Ignoring them, nothing i can do there.
Then there are 2 AppVeyor nodes:
[Failing on test 1056](https://ci.appveyor.com/project/curlorg/curl/builds/47839297/job/96of2d4y2knjynbk)
[Failing on test 2600](https://ci.appveyor.com/project/curlorg/curl/builds/47839297/job/a2xr4m8r4cnisq9t)
Neither of those seem related to this change. Can you confirm that?

Lastly there is 1 node [failing on test 722 and 724](https://github.com/curl/curl/actions/runs/5922827107/job/16057395885?pr=8805), this is the line endings issue i **can't solve**, it needs mixed line endings which i can't make. How can we proceed with that one?

Those are 5 nodes, not 6. [Number 6 is the AppVoyor CI page itself](https://ci.appveyor.com/project/curlorg/curl/builds/47839297) listing the failed nodes.

Do you agree that those 6 failing nodes are of no concern and i can consider them as green or non-existent?
If so then i'll add 1 or 2 tests for IPNS.

</details>

<details>
<summary><b>中文翻译</b></summary>

@bagder我被困在测试用例上。

有6项检查不合格。
其中2个是freebsd安装失败。忽略他们，我无能为力。
然后有2个AppVeyor节点：
[测试 1056 失败](https://ci.appveyor.com/project/curlorg/curl/builds/47839297/job/96of2d4y2knjynbk)
[测试 2600 失败](https://ci.appveyor.com/project/curlorg/curl/builds/47839297/job/a2xr4m8r4cnisq9t)
这些似乎都与此更改无关。你能证实吗？

最后有1个节点[测试722和724失败](https://github.com/curl/curl/actions/runs/5922827107/job/16057395885?pr=8805)，这是我**无法解决**的行结尾问题，它需要我无法制作的混合行结尾。我们该如何继续呢？

这些是 5 个节点，而不是 6 个。[数字 6 是 AppVoyor CI 页面本身](https://ci.appveyor.com/project/curlorg/curl/builds/47839297) 列出了失败的节点。

您是否同意这 6 个故障节点无关紧要，我可以将它们视为绿色或不存在？
如果是这样，那么我将为 IPNS 添加 1 或 2 个测试。

</details>

---
#### #108 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1688852829
- **发布时间:** 2023-08-22T20:07:50Z

<details open>
<summary><b>英文原文</b></summary>

Thank you @dfandrich and @vszakats for the details!
Good to know the line endings are in fact the sole case needing fixing.

I give up though.

**I JUST DON'T KNOW IT ANYMORE!**

I just pushed a `test722` with mixed line endings and `crlf="yes"`, it had CRLF in the protocol section. That failed.
So now i reverted to just unix and `crlf="no"`. In both cases it gives me this exact same output.
```
=== Start of file check-expected
 HTTP/1.1 200 OK[LF]
 Date: Tue, 09 Nov 2010 14:49:00 GMT[LF]
 Server: test-server/fake[LF]
 Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT[LF]
 ETag: "21025-dc7-39462498"[LF]
 Accept-Ranges: bytes[LF]
 Content-Length: 21[LF]
 Connection: close[LF]
 Content-Type: text/plain[LF]
 Funny-head: yesyes[LF]
 [LF]
 Hello curl from IPFS[LF]
=== End of file check-expected
=== Start of file check-generated
 HTTP/1.1 200 OK[CR][LF]
 Date: Tue, 09 Nov 2010 14:49:00 GMT[CR][LF]
 Server: test-server/fake[CR][LF]
 Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT[CR][LF]
 ETag: "21025-dc7-39462498"[CR][LF]
 Accept-Ranges: bytes[CR][LF]
 Content-Length: 21[CR][LF]
 Connection: close[CR][LF]
 Content-Type: text/plain[CR][LF]
 Funny-head: yesyes[CR][LF]
 [CR][LF]
 Hello curl from IPFS[LF]
=== End of file check-generated
```

The test file is unix (LF) so why is this damned test so freaking persistent in not doing what i tell it to do.

I'm out of solutions to fix. Stuck.
If anyone has a solution, i'd be happy to try it otherwise this pr falls apart because of stupid line endings.

</details>

<details>
<summary><b>中文翻译</b></summary>

感谢@dfandrich 和@vszakats 提供详细信息！
很高兴知道行尾实际上是唯一需要修复的情况。

不过我还是放弃了。

**我只是不再知道了！**

我刚刚推送了一个带有混合行结尾和 crlf="yes"` 的 `test722`，它在协议部分有 CRLF。那失败了。
所以现在我恢复到只有unix和`crlf =“no”`。在这两种情况下，它都给了我完全相同的输出。
````
=== 需要检查文件开头
 HTTP/1.1 200 正常[LF]
 日期： 2010 年 11 月 9 日，星期二 14:49:00 GMT[LF]
 服务器：测试服务器/假[LF]
 最后修改时间：2000 年 6 月 13 日星期二 12:10:00 GMT[LF]
 ETag：“21025-dc7-39462498”[LF]
 接受范围：字节[LF]
 内容长度：21[LF]
 连接：关闭[LF]
 内容类型：文本/纯文本[LF]
 搞笑头：yeyes[LF]
 [低频]
 你好，来自 IPFS 的卷曲[LF]
=== 需要检查文件结尾
=== 文件开头检查生成
 HTTP/1.1 200 正常[CR][LF]
 日期： 2010 年 11 月 9 日，星期二 14:49:00 GMT[CR][LF]
 服务器：测试服务器/假[CR][LF]
 最后修改时间：2000 年 6 月 13 日星期二 12:10:00 GMT[CR][LF]
 ETag：“21025-dc7-39462498”[CR][LF]
 接受范围：字节[CR][LF]
 内容长度：21[CR][LF]
 连接：关闭[CR][LF]
 内容类型：文本/纯文本[CR][LF]
 搞笑头： yesyes[CR][LF]
 [CR][LF]
 你好，来自 IPFS 的卷曲[LF]
=== 文件结尾检查生成
````

测试文件是unix（LF），所以为什么这个该死的测试如此顽固地不做我告诉它做的事情。

我没有解决方案来解决。卡住。
如果有人有解决方案，我很乐意尝试，否则这个公关会因为愚蠢的行结尾而崩溃。

</details>

---
#### #109 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1688978262
- **发布时间:** 2023-08-22T21:51:27Z

<details open>
<summary><b>英文原文</b></summary>

This is a all-green build (in my books).
I added a new test for IPNS (test 727), it's a copy of test 722. As both protocols work - for curl - in exactly the same way, all we need to test is if the protocol works. It does. Any specifics it can fail on would be in relation to the gateway but those would fail for IPFS too so i didn't see a need to duplicate all these tests.

I added the test 722, 724 and 727 to the disable list for hyper. I'm out of ideas and not going to work on getting it fixed on there anymore. If anyone else feels strongly about fixing it, step up, else this will be it.

Depending on feedback, i'll wait for at most a day or 2 before rebasing this branch and merging it all in 1 commit.

</details>

<details>
<summary><b>中文翻译</b></summary>

这是一个全绿色构建（在我的书中）。
我为 IPNS 添加了一个新的测试（测试 727），它是测试 722 的副本。由于两种协议都以完全相同的方式工作（对于curl），我们需要测试的是协议是否工作。确实如此。它可能失败的任何细节都与网关有关，但对于 IPFS 来说这些也会失败，所以我认为没有必要重复所有这些测试。

我将测试 722、724 和 727 添加到 hyper 的禁用列表中。我已经没有主意了，不再致力于将其修复在那里。如果其他人强烈想要修复它，请站出来，否则就这样了。

根据反馈，我最多会等待一两天，然后再重新调整该分支并将其全部合并到一次提交中。

</details>

---
#### #110 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1697575675
- **发布时间:** 2023-08-29T14:37:51Z

<details open>
<summary><b>英文原文</b></summary>

This is a new feature so it needs the feature window to be open to be allowed merge. It opens again on September 23 if things go as planned.

</details>

<details>
<summary><b>中文翻译</b></summary>

这是一项新功能，因此需要打开功能窗口才能允许合并。如果一切按计划进行，将于 9 月 23 日再次开放。

</details>

---
#### #111 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1697598366
- **发布时间:** 2023-08-29T14:50:20Z

<details open>
<summary><b>英文原文</b></summary>

Anything i need to do to make this ready-to-merge once the feature window is open?
All i can think of is potentially the version number? Would that be 8.2.3 or 8.3.0?
Anything else?

</details>

<details>
<summary><b>中文翻译</b></summary>

一旦功能窗口打开，我需要做什么才能使其准备好合并？
我能想到的可能就是版本号？是 8.2.3 还是 8.3.0？
还要别的吗？

</details>

---
#### #112 — @bitplane ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1745557474
- **发布时间:** 2023-10-03T19:04:42Z

<details open>
<summary><b>英文原文</b></summary>

Sorry! I was on my phone and find in page mustn't have been working. This is a great addition to curl, kudos! Next step wget, requests, http.client? :)

</details>

<details>
<summary><b>中文翻译</b></summary>

对不起！我在手机上发现页面一定不起作用。这是对curl 的一个很好的补充，值得称赞！下一步 wget、请求、http.client？ :)

</details>

---
#### #113 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1747201344
- **发布时间:** 2023-10-04T15:57:18Z

<details open>
<summary><b>英文原文</b></summary>

> It is said that the authenticity of the response can be verified by a hash. Does curl do this as well?

No.

Curl just gets the data from IPFS (through a gateway).
If you use a local gateway then that data is already "automatically verified" just by how a local gateway gets the data.

If you use a public gateway then you don't have this guarantee because you don't know what's running behind the gateway. Then you're in [CAR](https://ipld.io/docs/motivation/benefits-of-content-addressing/) land where you can verify the data is as you'd expect it to be, [this](https://web3.storage/docs/how-tos/work-with-car-files/) explains it.

**You should use a local gateway!**

</details>

<details>
<summary><b>中文翻译</b></summary>

> 据说可以通过哈希来验证响应的真实性。卷曲也能做到这一点吗？

不。

Curl 只是从 IPFS 获取数据（通过网关）。
如果您使用本地网关，那么该数据已经通过本地网关获取数据的方式“自动验证”。

如果您使用公共网关，则您没有此保证，因为您不知道网关后面正在运行什么。然后你就在[CAR](https://ipld.io/docs/motivation/benefits-of-content-addressing/)土地上，你可以验证数据是否符合你的预期，[this](https://web3.storage/docs/how-tos/work-with-car-files/)对此进行了解释。

**您应该使用本地网关！**

</details>

---
#### #114 — @marek22k ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1747228277
- **发布时间:** 2023-10-04T16:13:04Z

<details open>
<summary><b>英文原文</b></summary>

Then why is there a "Verifiable responses" section? That sounds a lot like curl verifying that for more. Maybe you should write that clearly there?

</details>

<details>
<summary><b>中文翻译</b></summary>

那么为什么会有“可验证的响应”部分呢？这听起来很像curl 验证更多内容。也许你应该在那里写清楚？

</details>


### 🎨 Style

*9 条评论*

---
#### #115 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 740
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866514968
- **发布时间:** 2022-05-06T06:08:40Z

<details open>
<summary><b>英文原文</b></summary>

This seems very strict. What if the file has no CR and only LF or neither? What if there's a whitespace? Where's the spec for this new file format you add support for here?

</details>

<details>
<summary><b>中文翻译</b></summary>

这看起来非常严格。如果文件没有 CR 只有 LF 或两者都没有怎么办？如果有空格怎么办？您在此处添加支持的新文件格式的规范在哪里？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
```

</details>

---
#### #116 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 873
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r981273781
- **发布时间:** 2022-09-27T13:50:04Z

<details open>
<summary><b>英文原文</b></summary>

I think it is better to leave out the anchor part of the URL. It seems a little fragile as that might change over time while the path is likely to remain working. That goes for the other messages too.

Another minor nit could perhaps be that we indent following lines with the open parenthesis on the line above, not with the string above.

</details>

<details>
<summary><b>中文翻译</b></summary>

我认为最好省略 URL 的锚点部分。它似乎有点脆弱，因为随着时间的推移，情况可能会发生变化，而路径可能仍然有效。这也适用于其他消息。

另一个小问题可能是我们用上面一行的左括号缩进下面的行，而不是上面的字符串。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,21 +656,213 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
+                    == CURLUE_OK) {
+        gateway = config->ipfs_gateway;
+    }
+    else {
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      goto clean;
+    }
+  }
+  else {
+    gateway = ipfs_gateway();
+    if(!gateway) {
+      result = CURLE_FILE_COULDNT_READ_FILE;
+      goto clean;
+    }
+
+    if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+                    | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+      goto clean;
+    }
+  }
+
+  pathbuffer = aprintf("%s/%s", protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, url, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_SCHEME, &protocol, CURLU_DEFAULT_SCHEME)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+
+clean:
+  if(gateway) {
+    curl_free(gateway);
+  }
+  if(cid) {
+    curl_free(cid);
+  }
+  if(pathbuffer) {
+    curl_free(pathbuffer);
+  }
+  if(ipfsurl) {
+    curl_url_cleanup(ipfsurl);
+  }
+
+  return result;
+}
+
 /*
  * Return the proto bit for the scheme used in the given URL
  */
-static long url_proto(char *url)
+static long url_proto(char **url,
+                      struct OperationConfig *config,
+                      struct GlobalConfig *global)
 {
   CURLU *uh = curl_url();
   long proto = 0;
+
   if(uh) {
-    if(url) {
-      if(!curl_url_set(uh, CURLUPART_URL, url,
-                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)) {
+    if(*url) {
+      if(curl_url_set(uh, CURLUPART_URL, *url,
+                      CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)
+         == CURLUE_OK) {
         char *schemep = NULL;
-        if(!curl_url_get(uh, CURLUPART_SCHEME, &schemep,
-                         CURLU_DEFAULT_SCHEME) &&
-           schemep) {
+        if(curl_url_get(uh, CURLUPART_SCHEME, &schemep,
+                         CURLU_DEFAULT_SCHEME) == CURLUE_OK
+           && schemep) {
+          if(curl_strnequal(schemep, "ipfs", 4)
+             || curl_strnequal(schemep, "ipns", 4)) {
+              CURLcode ret = ipfs_url_rewrite(uh, schemep, url, config);
+            if(ret != CURLE_OK) {
+              switch(ret) {
+              case CURLE_URL_MALFORMAT:
+                helpf(global->errors, "malformed URL. Visit https://curl.se/"
+                                      "docs/ipfs.html#Gateway-file-and-envir"
```

</details>

---
#### #117 — @lidel ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 43
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r986988312
- **发布时间:** 2022-10-04T15:00:35Z

<details open>
<summary><b>英文原文</b></summary>

```suggestion
A mitigation could be to request response in a verifiable format, allowing you
to locally verify the data integrity. Consult the docs page on delegating trust
and verifiable retrieval of content-addressed data:
https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless
```

</details>

<details>
<summary><b>中文翻译</b></summary>

``建议
缓解措施可能是以可验证的格式请求响应，从而允许您
本地验证数据完整性。请参阅有关委托信任的文档页面
以及内容寻址数据的可验证检索：
https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless
````

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,36 @@
+c: Copyright (C) 2022, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 7.87.0
+See-also: help manual
+Category: ipfs
+Example: --ipfs-gateway $URL ipfs://
+---
+Specifies which gateway to use for resolving ipfs:// and ipns://.
+Not specifying this argument will let cURL try to automatically
+find a local gateway in your homefolder in ~/.ipfs/gateway.
+
+If you run a local IPFS node, this gateway is by default
+available under http://localhost:8080. A full example URL would
+look like:
+curl --ipfs-gateway http://localhost:8080 ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+
+You can also specify publicly available gateways. One such
+gateway is https://ipfs.io. A full example url would look like:
+curl --ipfs-gateway https://ipfs.io ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+
+There are many public IPFS gateways. As a starting point to find
+one that works for your case, consult this page:
+https://ipfs.github.io/public-gateway-checker/
+
+A word of caution! When you opt to go for a remote gateway you should
+be aware that you completely trust the gateway. This is fine in local gateways
+as you host it yourself. With remote gateways there could potentially be
+a malicious actor returning you data that doesn't match the request you made,
+inspect or even interfere with the request. You won't notice this when using cURL.
+A mitigation could be to go for a "trustless" gateway. This means you
+locally verify that the data. Consult the docs page on trusted vs trustless:
+https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless
```

</details>

---
#### #118 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 804
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1280170010
- **发布时间:** 2023-08-01T06:39:35Z

<details open>
<summary><b>英文原文</b></summary>

4-space indent level instead of 2.

</details>

<details>
<summary><b>中文翻译</b></summary>

4 个空格的缩进级别而不是 2 个。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -693,30 +693,231 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway = NULL;
+  char *ipfs_path = NULL;
+  char *gateway_composed_file_path = NULL;
+  FILE *gateway_file = NULL;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway && strlen(gateway)) {
+    char *composed_gateway = NULL;
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    composed_gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    Curl_safefree(gateway);
+    gateway = aprintf("%s", composed_gateway);
+    Curl_safefree(composed_gateway);
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    char *home = NULL;
+    home = curlx_getenv("HOME");
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", home);
+    Curl_safefree(home);
+  }
+
+  if(!ipfs_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  Curl_safefree(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char *gateway_buffer = NULL;
+
+    if((PARAM_OK == file2string(&gateway_buffer, gateway_file)) &&
+       gateway_buffer) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      Curl_safefree(gateway_buffer);
+    }
+
+    if(gateway_file)
+      fclose(gateway_file);
+
+    if(!gateway) {
+      Curl_safefree(gateway);
+      Curl_safefree(ipfs_path);
+      return NULL;
+    }
+
+    Curl_safefree(ipfs_path);
+    return gateway;
+  }
+
+  Curl_safefree(gateway);
+  Curl_safefree(ipfs_path);
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, const char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway,
+                    CURLU_GUESS_SCHEME)
+                    == CURLUE_OK) {
+        gateway = strdup(config->ipfs_gateway);
```

</details>

---
#### #119 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 1508
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1295527873
- **发布时间:** 2023-08-16T08:04:52Z

<details open>
<summary><b>英文原文</b></summary>

```suggestion
        if((!strcmp(use_proto.proto, "ipfs") ||
            !strcmp(use_proto.proto, "ipns")) &&
           use_proto.result) {
```

We usually put the operands at the end of the line and indent the following line 
according to the open paren in the previous line.

</details>

<details>
<summary><b>中文翻译</b></summary>

``建议
        if((!strcmp(use_proto.proto, "ipfs") ||
            !strcmp(use_proto.proto, "ipns")) &&
           use_proto.result) {
````

我们通常将操作数放在行尾，并缩进下一行 
根据上一行中的左括号。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -1265,7 +1494,21 @@ static CURLcode single_transfer(struct GlobalConfig *global,
         if(result)
           break;
 
-        use_proto = url_proto(per->this_url);
+
+        /* it might have a result from a previous iteration, free proto */
+        if(use_proto.proto) {
+          Curl_safefree(use_proto.proto);
+          use_proto.result = CURLE_OK;
+        }
+
+        use_proto = url_proto(&per->this_url, config);
+
+        if((!strcmp(use_proto.proto, "ipfs")
+             || !strcmp(use_proto.proto, "ipns"))
+            && use_proto.result) {
```

</details>

---
#### #120 — @lidel ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 9
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1333264671
- **发布时间:** 2023-09-21T15:35:29Z

<details open>
<summary><b>英文原文</b></summary>

nit: 
- Kubo is one of many implementations of IPFS Gateway (like Nginx and Caddy for HTTP), let's make it more obvious
- linking to specs may be more future-proof and useful for someone trying to understand how compatible endpoint looks like

```suggestion
If you were to be [running your own IPFS node (like Kubo)](https://docs.ipfs.tech/how-to/command-line-quick-start/) then you, by default, also have a [local gateway](https://specs.ipfs.tech/http-gateways/) running. In it's default configuration the earlier example would then also work in this link: `http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
```

</details>

<details>
<summary><b>中文翻译</b></summary>

尼特： 
- Kubo 是 IPFS 网关的众多实现之一（如 Nginx 和 Caddy for HTTP），让我们让它更明显
- 链接到规格对于试图了解兼容端点的外观的人来说可能更具前瞻性和有用性

``建议
如果您要[运行自己的 IPFS 节点（如 Kubo）](https://docs.ipfs.tech/how-to/command-line-quick-start/)，那么默认情况下，您还会运行一个[本地网关](https://specs.ipfs.tech/http-gateways/)。在默认配置中，前面的示例也可以在此链接中工作：“http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi”
````

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
+
+In IPFS there are two protocols. IPFS and IPNS (their workings are explained in detail [here](https://docs.ipfs.tech/concepts/)). The ideal way to access data on the IPFS network is trough those protocols. For example to access the Big Buck Bunny video the ideal way to access it is like: `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+## IPFS and IPNS protocol handling
+There are various ways to access data from the IPFS network. One such way is through the concept of public "[gateways](https://docs.ipfs.tech/concepts/ipfs-gateway/#overview)". The short version is that entities can offer gateway services. An example here that is hosted by Protocol Labs (who also makes IPFS) is `dweb.link` and `ipfs.io`. Both sites expose gateway functionality. Getting a file through `ipfs.io` looks like this: `https://ipfs.io/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+If you were to be [running your own IPFS node](https://docs.ipfs.tech/how-to/command-line-quick-start/) then you, by default, also have a [local gateway](https://docs.ipfs.tech/concepts/ipfs-gateway/#gateway-providers) running. In it's default configuration the earlier example would then also work in this link: `http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
```

</details>

---
#### #121 — @lidel ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 14
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1333275311
- **发布时间:** 2023-09-21T15:42:35Z

<details open>
<summary><b>英文原文</b></summary>

nit: this seems outdated, IPFS_GATEWAY is checked first, let's mention it
```suggestion
check if IPFS_GATEWAY environment variable is set,
or if ~/.ipfs/gateway plain text file exists.
```

</details>

<details>
<summary><b>中文翻译</b></summary>

nit：这似乎已经过时了，首先检查 IPFS_GATEWAY，让我们提一下
``建议
检查是否设置了 IPFS_GATEWAY 环境变量，
或者如果 ~/.ipfs/gateway 纯文本文件存在。
````

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,43 @@
+c: Copyright (C) 2023, Mark Gaiser, <markg85@gmail.com>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 8.4.0
+See-also: help manual
+Category: ipfs
+Example: --ipfs-gateway $URL ipfs://
+Multi: single
+---
+Specifies which gateway to use for IPFS and IPNS URLs.
+Not specifying this argument will let cURL try to automatically
+find a local gateway in your homefolder in ~/.ipfs/gateway.
```

</details>

---
#### #122 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1242019018
- **发布时间:** 2022-09-09T14:05:40Z

<details open>
<summary><b>英文原文</b></summary>

Large commit, many changes!

A couple open questions:
1. The references to the docs and the docs themselves. If you could check if that's done properly? Also, @lidel, if you have some time. Could you perhaps look at those same docs too?
2. How do i detect a malformed url? Currently a gateway that for example has `https://ipfs,io` (note the intentional comma) passes just fine. I want those kind of semantic url errors to be detected as `CURLE_URL_MALFORMAT`, or that was the intention.

Looking forward to the comments! :)

Edit.
If you want to see the IPFS.md in formatted form, here's the hackmd link for that: https://hackmd.io/@markg85/rkLIZqOeo

</details>

<details>
<summary><b>中文翻译</b></summary>

大承诺，多变化！

几个悬而未决的问题：
1. 对文档的引用以及文档本身。您是否可以检查一下是否正确完成？另外，@lidel，如果你有时间的话。您也可以看看这些相同的文档吗？
2. 如何检测格式错误的网址？目前，例如具有“https://ipfs,io”（注意有意的逗号）的网关可以正常通过。我希望将此类语义 URL 错误检测为“CURLE_URL_MALFORMAT”，或者这就是意图。

期待评论！ ：）

编辑。
如果您想查看格式化形式的 IPFS.md，请参阅以下 hackmd 链接：https://hackmd.io/@markg85/rkLIZqOeo

</details>

---
#### #123 — @ShadowJonathan ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1402046078
- **发布时间:** 2023-01-24T14:32:31Z

<details open>
<summary><b>英文原文</b></summary>

FWIW - though this may be a lot more work - endorsing/trusting a specific gateway being a problem can be solved by retrying a few of them, and then downloading the file through the [`car` format](https://car.ipfs.io/), validating that the gateway sent the right file.

However, this introduces an entire dependency on IPFS's schemes, such as validation of multihashes, CIDs, and block formats, to validate the final result, and then reassembling it all into a result file.

However, supporting this would also open the way to "properly" support the likes of `unixfs` directories in IPFS, as then they wouldn't be downloaded as a `index.html`-like file, but instead `curl` could do the "right thing" and 1. Download to `.tar`, 2. Display a stable file list interface, 3. Fall back, and error when it detects the downloaded CID is such a directory, prompting for "better" options to define (download/stream to tar, display listing, download to local directory, etc.)

One other thing to note is that some gateways will not be extremely responsive or finish downloading a `.car` format in time, and I have not yet seen positive recognition that the download format is stable for re-tries, so this may not be a useful endeavour,

</details>

<details>
<summary><b>中文翻译</b></summary>

FWIW - 虽然这可能需要更多的工作 - 认可/信任特定网关是一个问题，可以通过重试其中一些来解决，然后通过 [`car` 格式](https://car.ipfs.io/) 下载文件，验证网关发送了正确的文件。

然而，这引入了对 IPFS 方案的完全依赖，例如多重哈希、CID 和块格式的验证，以验证最终结果，然后将其全部重新组装到结果文件中。

然而，支持这一点也将为“正确”支持 IPFS 中的 `unixfs` 目录等打开方式，因为这样它们就不会被下载为类似 `index.html` 的文件，而是 `curl` 可以做“正确的事情”，1. 下载到 `.tar`，2. 显示稳定的文件列表界面，3. 回退，当它检测到下载的 CID 是这样一个目录时会出错，提示定义“更好”的选项（下载/流式传输到 tar、显示列表、下载到本地目录等）

另一件需要注意的事情是，某些网关不会非常响应或及时完成“.car”格式的下载，而且我还没有看到下载格式对于重试是稳定的积极认识，所以这可能不是一个有用的努力，

</details>


### 🏷️ Naming

*2 条评论*

---
#### #124 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r931176203
- **发布时间:** 2022-07-27T15:02:12Z

<details open>
<summary><b>英文原文</b></summary>

That call eventually ends up in the `seturl` method (in urlapi.c). If i let that function parse an ipfs "url" like this: "ipfs://QmbGtJg23skhvFmu9mJiePVByhfzu5rwo74MEkVDYAmF5T" then the parser kinda goes bananas on it.

It recognizes the scheme as ipfs (good)
It considers the `Qm...` as "host"

In the IPFS world a thing called "host" doesn't exist which makes this naming weird at best but understandable as it has never been created with IPFS in mind. If we can consider the "host" to be the "cid" in IPFS terminology then it all makes sense again. Personally i'd be more inclined to consider the host as "path" when the scheme is ipfs or ipns.

I see a couple possible ways to go with this:
1. Go with the parsed data and ignore the - for ipfs - less ideal naming.
2. Patch that seturl to change the host to be the path when ipfs or ipns is the scheme. The host just stays there as name but it's content would be copied to the path part and host be cleared.
3. Manually do some parsing like i did in the current version of this patch

</details>

<details>
<summary><b>中文翻译</b></summary>

该调用最终以“seturl”方法结束（在 urlapi.c 中）。如果我让该函数像这样解析 ipfs“url”：“ipfs://QmbGtJg23skhvFmu9mJiePVByhfzu5rwo74MEkVDYAmF5T”，那么解析器会有点疯狂。

它将该方案识别为 ipfs（好）
它将“Qm...”视为“主机”

在 IPFS 世界中，不存在称为“主机”的东西，这使得这个命名充其量是奇怪的，但可以理解，因为它从未在创建时考虑到 IPFS。如果我们可以将“主机”视为 IPFS 术语中的“cid”，那么这一切又有意义了。就我个人而言，当方案是 ipfs 或 ipns 时，我更倾向于将主机视为“路径”。

我看到了几种可能的方法：
1. 使用解析的数据并忽略 - for ipfs - 不太理想的命名。
2. 修补 seturl 以将主机更改为 ipfs 或 ipns 为方案时的路径。主机只是作为名称保留在那里，但其内容将被复制到路径部分，并且主机将被清除。
3.像我在这个补丁的当前版本中所做的那样手动进行一些解析

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
```

</details>

---
#### #125 — @jzakrzewski ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r931185772
- **发布时间:** 2022-07-27T15:10:30Z

<details open>
<summary><b>英文原文</b></summary>

I'd really go with 1. Just slap a comment on it, immediately assign to a better named-variable and you're done.

</details>

<details>
<summary><b>中文翻译</b></summary>

我真的会选择 1。只需对其进行评论，立即分配给一个更好的命名变量，然后就完成了。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
```

</details>


### ⚡ Performance

*10 条评论*

---
#### #126 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1260050990
- **发布时间:** 2022-09-27T21:03:14Z

<details open>
<summary><b>英文原文</b></summary>

> At the end of the test run it says which tests that failed: 971 and 1139
> 
> If you check their outputs they explain pretty well what they found:
> 
> Test 971
> 
> ```
> --ipfs-gateway is in the option directory but not in ./../docs/options-in-versions!
> ```
> 
> Test 1139
> 
> ```
> --ipfs-gateway is not in curl.1 tool_listhelp.c (but in tool_getparam.c)
> ```

I did find them too, just some comments on the CI system that's **really** annoying. You can't help it, seems a github thing. The log is massive! So what would you do, CTRL+F on error or fatal. That doesn't work because the log has some weird "loading what you see" logic. Meaning you won't even find something that's a couple "pages downs" because that text isn't loaded... So next, you search with the search function on that page. And that already is soooooo incredibly slow that i'm getting a browser popup to kill the page due to stalled js.

Again, i found it but yeah it's an annoying system.

> 
> > i could really use your input on those open questions i have. Specifically about detecting a malformed URL.
> 
> What about them?

To quote myself:
**>How do i detect a malformed url? Currently a gateway that for example has https://ipfs,io (note the intentional comma) passes just fine. I want those kind of semantic url errors to be detected as CURLE_URL_MALFORMAT, or that was the intention.**

I have no clue how to do that. Knowing if a URL is semantically valid would help - a lot - in some error cases.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 在测试运行结束时，它会显示哪些测试失败：971 和 1139
> 
> 如果你检查他们的输出，他们会很好地解释他们的发现：
> 
> 测试 971
> 
> ```
> --ipfs-gateway 位于选项目录中，但不在 ./../docs/options-in-versions 中！
> ```
> 
> 测试 1139
> 
> ```
> --ipfs-gateway 不在curl.1 tool_listhelp.c 中（但在tool_getparam.c 中）
> ```

我也确实找到了它们，只是一些关于 CI 系统的评论，这真的很烦人。你无法帮助它，似乎是 github 的事情。日志很大！那么你会怎么做，出现错误或致命时按 CTRL+F。这不起作用，因为日志有一些奇怪的“加载你所看到的”逻辑。这意味着您甚至找不到一些“向下几页”的内容，因为该文本未加载......所以接下来，您使用该页面上的搜索功能进行搜索。这已经太慢了，我因为 js 停滞而弹出浏览器来终止页面。

我再次找到了它，但这是一个烦人的系统。

> 
>> 我真的可以利用你的意见来解决我的那些悬而未决的问题。特别是关于检测格式错误的 URL。
> 
> 他们呢？

引用我自己的话：
**>如何检测格式错误的网址？目前，例如具有 https://ipfs,io（注意有意的逗号）的网关可以正常通过。我希望将此类语义 url 错误检测为 CURLE_URL_MALFORMAT，或者这就是意图。**

我不知道该怎么做。在某些错误情况下，了解 URL 在语义上是否有效会很有帮助。

</details>

---
#### #127 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318404679
- **发布时间:** 2022-11-17T10:16:56Z

<details open>
<summary><b>英文原文</b></summary>

Here's a basic IPFS test shot, number 722 that seems to work for me. It points out two memory leaks.

[test722.gz](https://github.com/curl/curl/files/10030377/test722.gz)

Gzipped, in an attempt to preserve the CRLF line endings  in the <protocol> section.

</details>

<details>
<summary><b>中文翻译</b></summary>

这是一个基本的 IPFS 测试镜头，编号 722 似乎对我有用。它指出了两个内存泄漏。

[test722.gz](https://github.com/curl/curl/files/10030377/test722.gz)

Gzipped，试图保留 <protocol> 部分中的 CRLF 行结尾。

</details>

---
#### #128 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318569343
- **发布时间:** 2022-11-17T12:31:38Z

<details open>
<summary><b>英文原文</b></summary>

>  Memory leak requires valgrind to debug which breaks all tests...

Many people over a long time and many CI jobs run the tests with valgrind fine. I would urge you to debug your valgrind setup/situation.

So start with test 1. Why does it fail with valgrind?

What happens if you run curl regularly with it? `valgrind [newly built curl] http://neverssl.com`  ? If that fails, then something is bad with your valgrind installation. If it doesn't fail, what makes test 1 fail?

> Memory leak requires valgrind to debug

It doesn't *require* it, but it certainly makes it a lot easier.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 内存泄漏需要 valgrind 进行调试，这会破坏所有测试......

许多人在很长一段时间内和许多 CI 工作都使用 valgrind 很好地运行测试。我强烈建议您调试您的 valgrind 设置/情况。

那么从测试 1 开始。为什么 valgrind 会失败？

如果你经常用它运行curl会发生什么？ `valgrind [新建的curl] http://neverssl.com` ？如果失败，则说明您的 valgrind 安装有问题。如果没有失败，那么是什么导致测试 1 失败呢？

> 内存泄漏需要valgrind来调试

它并不*需要*它，但它确实使它变得容易得多。

</details>

---
#### #129 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318799728
- **发布时间:** 2022-11-17T15:25:19Z

<details open>
<summary><b>英文原文</b></summary>

> So it is a problem with your valgrind. [Lots of other arch users](https://bbs.archlinux.org/viewtopic.php?id=276422) seem to have experienced it as well.

I thought so too. But that doesn't seem to be the case.
I've verified that valgrind can get debug symbols just fine.
See [this post](https://github.com/curl/curl/pull/8805#issuecomment-1318364145) from a couple hours ago where i explained that.

And to re-verify.
`valgrind -v /usr/bin/gzip` outputs:
```
==290003== Memcheck, a memory error detector
==290003== Copyright (C) 2002-2022, and GNU GPL'd, by Julian Seward et al.
==290003== Using Valgrind-3.19.0-8d3c8034b8-20220411 and LibVEX; rerun with -h for copyright info
==290003== Command: /usr/bin/gzip
==290003== 
--290003-- Valgrind options:
--290003--    -v
--290003-- Contents of /proc/version:
--290003--   Linux version 6.0.8-zen1-1-zen (linux-zen@archlinux) (gcc (GCC) 12.2.0, GNU ld (GNU Binutils) 2.39.0) #1 ZEN SMP PREEMPT_DYNAMIC Thu, 10 Nov 2022 21:14:22 +0000
--290003-- 
--290003-- Arch and hwcaps: AMD64, LittleEndian, amd64-cx16-lzcnt-rdtscp-sse3-ssse3-avx-avx2-bmi-f16c-rdrand-rdseed
--290003-- Page sizes: currently 4096, max supported 4096
--290003-- Valgrind library directory: /usr/lib/valgrind
--290003-- Reading syms from /usr/bin/gzip
==290003== Downloading debug info for /usr/bin/gzip...
==290003== Server query failed: No such file or directory
--290003--    object doesn't have a symbol table
--290003-- Reading syms from /usr/lib/ld-linux-x86-64.so.2
==290003== Downloading debug info for /usr/lib/ld-linux-x86-64.so.2...
--290003--   Considering /home/mark/.cache/debuginfod_client/22bd7a2c03d8cfc05ef7092bfae5932223189bc1/debuginfo ..
--290003--   .. CRC is valid
==290003== Successfully downloaded debug file for /usr/lib/ld-linux-x86-64.so.2
--290003-- Reading syms from /usr/lib/valgrind/memcheck-amd64-linux
==290003== Downloading debug info for /usr/lib/valgrind/memcheck-amd64-linux...
==290003== Server query failed: No such file or directory
--290003--    object doesn't have a symbol table
--290003--    object doesn't have a dynamic symbol table
--290003-- Scheduler: using generic scheduler lock implementation.
--290003-- Reading suppressions file: /usr/lib/valgrind/default.supp
==290003== embedded gdbserver: reading from /tmp/vgdb-pipe-from-vgdb-to-290003-by-mark-on-???
==290003== embedded gdbserver: writing to   /tmp/vgdb-pipe-to-vgdb-from-290003-by-mark-on-???
==290003== embedded gdbserver: shared mem   /tmp/vgdb-pipe-shared-mem-vgdb-290003-by-mark-on-???
==290003== 
==290003== TO CONTROL THIS PROCESS USING vgdb (which you probably
==290003== don't want to do, unless you know exactly what you're doing,
==290003== or are doing some strange experiment):
==290003==   /usr/lib/valgrind/../../bin/vgdb --pid=290003 ...command...
==290003== 
==290003== TO DEBUG THIS PROCESS USING GDB: start GDB like this
==290003==   /path/to/gdb /usr/bin/gzip
==290003== and then give GDB the following command
==290003==   target remote | /usr/lib/valgrind/../../bin/vgdb --pid=290003
==290003== --pid is optional if only one valgrind process is running
==290003== 
--290003-- REDIR: 0x40248f0 (ld-linux-x86-64.so.2:strlen) redirected to 0x580bd382 (???)
--290003-- REDIR: 0x40230a0 (ld-linux-x86-64.so.2:index) redirected to 0x580bd39c (???)
--290003-- Reading syms from /usr/lib/valgrind/vgpreload_core-amd64-linux.so
==290003== Downloading debug info for /usr/lib/valgrind/vgpreload_core-amd64-linux.so...
==290003== Server query failed: No such file or directory
--290003--    object doesn't have a symbol table
--290003-- Reading syms from /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so
==290003== Downloading debug info for /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so...
==290003== Server query failed: No such file or directory
--290003--    object doesn't have a symbol table
==290003== WARNING: new redirection conflicts with existing -- ignoring it
--290003--     old: 0x040248f0 (strlen              ) R-> (0000.0) 0x580bd382 ???
--290003--     new: 0x040248f0 (strlen              ) R-> (2007.0) 0x04847e20 strlen
--290003-- REDIR: 0x40232d0 (ld-linux-x86-64.so.2:strcmp) redirected to 0x4848d40 (strcmp)
--290003-- REDIR: 0x40224f0 (ld-linux-x86-64.so.2:mempcpy) redirected to 0x484c810 (mempcpy)
--290003-- Reading syms from /usr/lib/libc.so.6
==290003== Downloading debug info for /usr/lib/libc.so.6...
--290003--   Considering /home/mark/.cache/debuginfod_client/1e94beb079e278ac4f2c8bce1f53091548ea1584/debuginfo ..
--290003--   .. CRC is valid
==290003== Successfully downloaded debug file for /usr/lib/libc.so.6
==290003== WARNING: new redirection conflicts with existing -- ignoring it
--290003--     old: 0x04920270 (memalign            ) R-> (1011.0) 0x04847070 memalign
--290003--     new: 0x04920270 (memalign            ) R-> (1017.0) 0x04847040 aligned_alloc
==290003== WARNING: new redirection conflicts with existing -- ignoring it
--290003--     old: 0x04920270 (memalign            ) R-> (1011.0) 0x04847070 memalign
--290003--     new: 0x04920270 (memalign            ) R-> (1017.0) 0x04847010 aligned_alloc
--290003-- REDIR: 0x4926110 (libc.so.6:strncasecmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49244d0 (libc.so.6:strchrnul) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49235f0 (libc.so.6:memrchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4922c70 (libc.so.6:memcpy@@GLIBC_2.14) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4937f70 (libc.so.6:wcslen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4939720 (libc.so.6:wcsnlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4926420 (libc.so.6:strnlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49264b0 (libc.so.6:strpbrk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4924560 (libc.so.6:strcmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4923680 (libc.so.6:memset) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4937d80 (libc.so.6:wcschr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4924450 (libc.so.6:index) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49264e0 (libc.so.6:rindex) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4937e10 (libc.so.6:wcscmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49238d0 (libc.so.6:stpncpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49383d0 (libc.so.6:wmemchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49262c0 (libc.so.6:strncmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4923940 (libc.so.6:strcasecmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49257d0 (libc.so.6:strcspn) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4937ea0 (libc.so.6:wcscpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49243d0 (libc.so.6:strcat) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49261b0 (libc.so.6:strncasecmp_l) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4922b70 (libc.so.6:bcmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4925750 (libc.so.6:strcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49239e0 (libc.so.6:strcasecmp_l) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4926080 (libc.so.6:strlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4926360 (libc.so.6:strncpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4923850 (libc.so.6:stpcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49233b0 (libc.so.6:memmove) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
==290003== Preferring higher priority redirection:
--290003--     old: 0x049dc840 (__memcpy_avx_unalign) R-> (2018.0) 0x0484a040 __memcpy_avx_unaligned_erms
--290003--     new: 0x049dc840 (__memcpy_avx_unalign) R-> (2018.1) 0x0484b910 memmove
--290003-- REDIR: 0x4922ae0 (libc.so.6:memchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49266a0 (libc.so.6:strspn) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49234d0 (libc.so.6:mempcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4923780 (libc.so.6:rawmemchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x499e7a0 (libc.so.6:__memmove_chk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x499e680 (libc.so.6:__memcpy_chk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
==290003== WARNING: new redirection conflicts with existing -- ignoring it
--290003--     old: 0x049dc810 (__memcpy_chk_avx_una) R-> (2024.0) 0x0484c290 __memmove_chk
--290003--     new: 0x049dc810 (__memcpy_chk_avx_una) R-> (2030.0) 0x0484c910 __memcpy_chk
--290003-- REDIR: 0x49e2930 (libc.so.6:__strrchr_avx2) redirected to 0x4847800 (rindex)
--290003-- REDIR: 0x49dffe0 (libc.so.6:__strlen_avx2) redirected to 0x4847d00 (strlen)
--290003-- REDIR: 0x49df500 (libc.so.6:__strchrnul_avx2) redirected to 0x484c300 (strchrnul)
--290003-- REDIR: 0x49dc840 (libc.so.6:__memcpy_avx_unaligned_erms) redirected to 0x484b910 (memmove)
gzip: compressed data not written to a terminal. Use -f to force compression.
For help, type: gzip -h
--290003-- REDIR: 0x491fb30 (libc.so.6:free) redirected to 0x4844200 (free)
==290003== 
==290003== HEAP SUMMARY:
==290003==     in use at exit: 0 bytes in 0 blocks
==290003==   total heap usage: 0 allocs, 0 frees, 0 bytes allocated
==290003== 
==290003== All heap blocks were freed -- no leaks are possible
==290003== 
==290003== ERROR SUMMARY: 0 errors from 0 contexts (suppressed: 0 from 0)
```

or with `curl`
```
❯ valgrind -v /usr/bin/curl
==290141== Memcheck, a memory error detector
==290141== Copyright (C) 2002-2022, and GNU GPL'd, by Julian Seward et al.
==290141== Using Valgrind-3.19.0-8d3c8034b8-20220411 and LibVEX; rerun with -h for copyright info
==290141== Command: /usr/bin/curl
==290141== 
--290141-- Valgrind options:
--290141--    -v
--290141-- Contents of /proc/version:
--290141--   Linux version 6.0.8-zen1-1-zen (linux-zen@archlinux) (gcc (GCC) 12.2.0, GNU ld (GNU Binutils) 2.39.0) #1 ZEN SMP PREEMPT_DYNAMIC Thu, 10 Nov 2022 21:14:22 +0000
--290141-- 
--290141-- Arch and hwcaps: AMD64, LittleEndian, amd64-cx16-lzcnt-rdtscp-sse3-ssse3-avx-avx2-bmi-f16c-rdrand-rdseed
--290141-- Page sizes: currently 4096, max supported 4096
--290141-- Valgrind library directory: /usr/lib/valgrind
--290141-- Reading syms from /usr/bin/curl
==290141== Downloading debug info for /usr/bin/curl...
--290141--   Considering /home/mark/.cache/debuginfod_client/d411b51b51f20abcb3a6fbe321651db4e8c528fe/debuginfo ..
--290141--   .. CRC is valid
==290141== Successfully downloaded debug file for /usr/bin/curl
--290141-- Warning: cross-CU LIMITATION: some inlined fn names
--290141-- might be shown as UnknownInlinedFun
--290141-- Reading syms from /usr/lib/ld-linux-x86-64.so.2
==290141== Downloading debug info for /usr/lib/ld-linux-x86-64.so.2...
--290141--   Considering /home/mark/.cache/debuginfod_client/22bd7a2c03d8cfc05ef7092bfae5932223189bc1/debuginfo ..
--290141--   .. CRC is valid
==290141== Successfully downloaded debug file for /usr/lib/ld-linux-x86-64.so.2
--290141-- Reading syms from /usr/lib/valgrind/memcheck-amd64-linux
==290141== Downloading debug info for /usr/lib/valgrind/memcheck-amd64-linux...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141--    object doesn't have a dynamic symbol table
--290141-- Scheduler: using generic scheduler lock implementation.
--290141-- Reading suppressions file: /usr/lib/valgrind/default.supp
==290141== embedded gdbserver: reading from /tmp/vgdb-pipe-from-vgdb-to-290141-by-mark-on-???
==290141== embedded gdbserver: writing to   /tmp/vgdb-pipe-to-vgdb-from-290141-by-mark-on-???
==290141== embedded gdbserver: shared mem   /tmp/vgdb-pipe-shared-mem-vgdb-290141-by-mark-on-???
==290141== 
==290141== TO CONTROL THIS PROCESS USING vgdb (which you probably
==290141== don't want to do, unless you know exactly what you're doing,
==290141== or are doing some strange experiment):
==290141==   /usr/lib/valgrind/../../bin/vgdb --pid=290141 ...command...
==290141== 
==290141== TO DEBUG THIS PROCESS USING GDB: start GDB like this
==290141==   /path/to/gdb /usr/bin/curl
==290141== and then give GDB the following command
==290141==   target remote | /usr/lib/valgrind/../../bin/vgdb --pid=290141
==290141== --pid is optional if only one valgrind process is running
==290141== 
--290141-- REDIR: 0x40248f0 (ld-linux-x86-64.so.2:strlen) redirected to 0x580bd382 (???)
--290141-- REDIR: 0x40230a0 (ld-linux-x86-64.so.2:index) redirected to 0x580bd39c (???)
--290141-- Reading syms from /usr/lib/valgrind/vgpreload_core-amd64-linux.so
==290141== Downloading debug info for /usr/lib/valgrind/vgpreload_core-amd64-linux.so...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so
==290141== Downloading debug info for /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
==290141== WARNING: new redirection conflicts with existing -- ignoring it
--290141--     old: 0x040248f0 (strlen              ) R-> (0000.0) 0x580bd382 ???
--290141--     new: 0x040248f0 (strlen              ) R-> (2007.0) 0x04847e20 strlen
--290141-- REDIR: 0x40232d0 (ld-linux-x86-64.so.2:strcmp) redirected to 0x4848d40 (strcmp)
--290141-- REDIR: 0x40224f0 (ld-linux-x86-64.so.2:mempcpy) redirected to 0x484c810 (mempcpy)
--290141-- Reading syms from /usr/lib/libcurl.so.4.8.0
==290141== Downloading debug info for /usr/lib/libcurl.so.4.8.0...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libc.so.6
==290141== Downloading debug info for /usr/lib/libc.so.6...
--290141--   Considering /home/mark/.cache/debuginfod_client/1e94beb079e278ac4f2c8bce1f53091548ea1584/debuginfo ..
--290141--   .. CRC is valid
==290141== Successfully downloaded debug file for /usr/lib/libc.so.6
==290141== WARNING: new redirection conflicts with existing -- ignoring it
--290141--     old: 0x049c8270 (memalign            ) R-> (1011.0) 0x04847070 memalign
--290141--     new: 0x049c8270 (memalign            ) R-> (1017.0) 0x04847040 aligned_alloc
==290141== WARNING: new redirection conflicts with existing -- ignoring it
--290141--     old: 0x049c8270 (memalign            ) R-> (1011.0) 0x04847070 memalign
--290141--     new: 0x049c8270 (memalign            ) R-> (1017.0) 0x04847010 aligned_alloc
--290141-- Reading syms from /usr/lib/libnghttp2.so.14.24.0
==290141== Downloading debug info for /usr/lib/libnghttp2.so.14.24.0...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libidn2.so.0.3.8
==290141== Downloading debug info for /usr/lib/libidn2.so.0.3.8...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libssh2.so.1.0.1
==290141== Downloading debug info for /usr/lib/libssh2.so.1.0.1...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libpsl.so.5.3.3
==290141== Downloading debug info for /usr/lib/libpsl.so.5.3.3...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libssl.so.3
==290141== Downloading debug info for /usr/lib/libssl.so.3...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libcrypto.so.3
==290141== Downloading debug info for /usr/lib/libcrypto.so.3...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libgssapi_krb5.so.2.2
==290141== Downloading debug info for /usr/lib/libgssapi_krb5.so.2.2...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libzstd.so.1.5.2
==290141== Downloading debug info for /usr/lib/libzstd.so.1.5.2...
--290141--   Considering /home/mark/.cache/debuginfod_client/ab54c2881f53ab314e134f3e08c76d504376dd5d/debuginfo ..
--290141--   .. CRC is valid
==290141== Successfully downloaded debug file for /usr/lib/libzstd.so.1.5.2
--290141-- Reading syms from /usr/lib/libbrotlidec.so.1.0.9
==290141== Downloading debug info for /usr/lib/libbrotlidec.so.1.0.9...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libz.so.1.2.13
==290141== Downloading debug info for /usr/lib/libz.so.1.2.13...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libunistring.so.5.0.0
==290141== Downloading debug info for /usr/lib/libunistring.so.5.0.0...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libkrb5.so.3.3
==290141== Downloading debug info for /usr/lib/libkrb5.so.3.3...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libk5crypto.so.3.1
==290141== Downloading debug info for /usr/lib/libk5crypto.so.3.1...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libcom_err.so.2.1
==290141== Downloading debug info for /usr/lib/libcom_err.so.2.1...
--290141--   Considering /home/mark/.cache/debuginfod_client/3360a28740ffbbd5a5c0c21d09072445908707e5/debuginfo ..
--290141--   .. CRC is valid
==290141== Successfully downloaded debug file for /usr/lib/libcom_err.so.2.1
--290141-- Reading syms from /usr/lib/libkrb5support.so.0.1
==290141== Downloading debug info for /usr/lib/libkrb5support.so.0.1...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libkeyutils.so.1.10
==290141== Downloading debug info for /usr/lib/libkeyutils.so.1.10...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libresolv.so.2
==290141== Downloading debug info for /usr/lib/libresolv.so.2...
--290141--   Considering /home/mark/.cache/debuginfod_client/2e70cfe9f2972fb13487eeefcb10e4afafed6157/debuginfo ..
--290141--   .. CRC is valid
==290141== Successfully downloaded debug file for /usr/lib/libresolv.so.2
--290141-- Reading syms from /usr/lib/libbrotlicommon.so.1.0.9
==290141== Downloading debug info for /usr/lib/libbrotlicommon.so.1.0.9...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- REDIR: 0x49ce110 (libc.so.6:strncasecmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cc4d0 (libc.so.6:strchrnul) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb5f0 (libc.so.6:memrchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cac70 (libc.so.6:memcpy@@GLIBC_2.14) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49dff70 (libc.so.6:wcslen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49e1720 (libc.so.6:wcsnlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce420 (libc.so.6:strnlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce4b0 (libc.so.6:strpbrk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cc560 (libc.so.6:strcmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb680 (libc.so.6:memset) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49dfd80 (libc.so.6:wcschr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cc450 (libc.so.6:index) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce4e0 (libc.so.6:rindex) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49dfe10 (libc.so.6:wcscmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb8d0 (libc.so.6:stpncpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49e03d0 (libc.so.6:wmemchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce2c0 (libc.so.6:strncmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb940 (libc.so.6:strcasecmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cd7d0 (libc.so.6:strcspn) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49dfea0 (libc.so.6:wcscpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cc3d0 (libc.so.6:strcat) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce1b0 (libc.so.6:strncasecmp_l) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cab70 (libc.so.6:bcmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cd750 (libc.so.6:strcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb9e0 (libc.so.6:strcasecmp_l) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce080 (libc.so.6:strlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce360 (libc.so.6:strncpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb850 (libc.so.6:stpcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb3b0 (libc.so.6:memmove) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
==290141== Preferring higher priority redirection:
--290141--     old: 0x04a84840 (__memcpy_avx_unalign) R-> (2018.0) 0x0484a040 __memcpy_avx_unaligned_erms
--290141--     new: 0x04a84840 (__memcpy_avx_unalign) R-> (2018.1) 0x0484b910 memmove
--290141-- REDIR: 0x49caae0 (libc.so.6:memchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce6a0 (libc.so.6:strspn) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb4d0 (libc.so.6:mempcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb780 (libc.so.6:rawmemchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x4a46680 (libc.so.6:__memcpy_chk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cee50 (libc.so.6:strstr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce250 (libc.so.6:strncat) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x4a467a0 (libc.so.6:__memmove_chk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
==290141== WARNING: new redirection conflicts with existing -- ignoring it
--290141--     old: 0x04a84810 (__memcpy_chk_avx_una) R-> (2030.0) 0x0484c910 __memcpy_chk
--290141--     new: 0x04a84810 (__memcpy_chk_avx_una) R-> (2024.0) 0x0484c290 __memmove_chk
--290141-- REDIR: 0x4a8a930 (libc.so.6:__strrchr_avx2) redirected to 0x4847800 (rindex)
--290141-- REDIR: 0x4a87fe0 (libc.so.6:__strlen_avx2) redirected to 0x4847d00 (strlen)
--290141-- REDIR: 0x49c7590 (libc.so.6:malloc) redirected to 0x4841810 (malloc)
--290141-- REDIR: 0x4a85240 (libc.so.6:__memset_avx2_unaligned_erms) redirected to 0x484b810 (memset)
--290141-- REDIR: 0x49c7b30 (libc.so.6:free) redirected to 0x4844200 (free)
--290141-- REDIR: 0x49c7d70 (libc.so.6:realloc) redirected to 0x4846c40 (realloc)
--290141-- REDIR: 0x4a872c0 (libc.so.6:__strchr_avx2) redirected to 0x48479e0 (index)
--290141-- REDIR: 0x4a84840 (libc.so.6:__memcpy_avx_unaligned_erms) redirected to 0x484b910 (memmove)
--290141-- REDIR: 0x4a87c50 (libc.so.6:__strcpy_avx2) redirected to 0x4847e50 (strcpy)
--290141-- REDIR: 0x4a83e40 (libc.so.6:__memchr_avx2) redirected to 0x4848dc0 (memchr)
--290141-- REDIR: 0x4a896b0 (libc.so.6:__strncmp_avx2) redirected to 0x4848450 (strncmp)
--290141-- REDIR: 0x4a876f0 (libc.so.6:__strcmp_avx2) redirected to 0x4848c40 (strcmp)
--290141-- REDIR: 0x4a87500 (libc.so.6:__strchrnul_avx2) redirected to 0x484c300 (strchrnul)
--290141-- REDIR: 0x4a84800 (libc.so.6:__mempcpy_avx_unaligned_erms) redirected to 0x484c410 (mempcpy)
--290141-- REDIR: 0x4a854f0 (libc.so.6:__stpcpy_avx2) redirected to 0x484b1a0 (stpcpy)
--290141-- REDIR: 0x4a88160 (libc.so.6:__strncasecmp_avx2) redirected to 0x48486b0 (strncasecmp)
curl: try 'curl --help' for more information
==290141== 
==290141== HEAP SUMMARY:
==290141==     in use at exit: 0 bytes in 0 blocks
==290141==   total heap usage: 3,052 allocs, 3,052 frees, 127,315 bytes allocated
==290141== 
==290141== All heap blocks were freed -- no leaks are possible
==290141== 
==290141== ERROR SUMMARY: 0 errors from 0 contexts (suppressed: 0 from 0)
```

Or with the just build curl version:
```
==290269== Memcheck, a memory error detector
==290269== Copyright (C) 2002-2022, and GNU GPL'd, by Julian Seward et al.
==290269== Using Valgrind-3.19.0-8d3c8034b8-20220411 and LibVEX; rerun with -h for copyright info
==290269== Command: ./curl
==290269== 
--290269-- Valgrind options:
--290269--    -v
--290269-- Contents of /proc/version:
--290269--   Linux version 6.0.8-zen1-1-zen (linux-zen@archlinux) (gcc (GCC) 12.2.0, GNU ld (GNU Binutils) 2.39.0) #1 ZEN SMP PREEMPT_DYNAMIC Thu, 10 Nov 2022 21:14:22 +0000
--290269-- 
--290269-- Arch and hwcaps: AMD64, LittleEndian, amd64-cx16-lzcnt-rdtscp-sse3-ssse3-avx-avx2-bmi-f16c-rdrand-rdseed
--290269-- Page sizes: currently 4096, max supported 4096
--290269-- Valgrind library directory: /usr/lib/valgrind
--290269-- Reading syms from /home/mark/GitProjects/curl/src/curl
--290269-- Reading syms from /usr/lib/ld-linux-x86-64.so.2
==290269== Downloading debug info for /usr/lib/ld-linux-x86-64.so.2...
--290269--   Considering /home/mark/.cache/debuginfod_client/22bd7a2c03d8cfc05ef7092bfae5932223189bc1/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/ld-linux-x86-64.so.2
--290269-- Reading syms from /usr/lib/valgrind/memcheck-amd64-linux
==290269== Downloading debug info for /usr/lib/valgrind/memcheck-amd64-linux...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269--    object doesn't have a dynamic symbol table
--290269-- Scheduler: using generic scheduler lock implementation.
--290269-- Reading suppressions file: /usr/lib/valgrind/default.supp
==290269== embedded gdbserver: reading from /tmp/vgdb-pipe-from-vgdb-to-290269-by-mark-on-???
==290269== embedded gdbserver: writing to   /tmp/vgdb-pipe-to-vgdb-from-290269-by-mark-on-???
==290269== embedded gdbserver: shared mem   /tmp/vgdb-pipe-shared-mem-vgdb-290269-by-mark-on-???
==290269== 
==290269== TO CONTROL THIS PROCESS USING vgdb (which you probably
==290269== don't want to do, unless you know exactly what you're doing,
==290269== or are doing some strange experiment):
==290269==   /usr/lib/valgrind/../../bin/vgdb --pid=290269 ...command...
==290269== 
==290269== TO DEBUG THIS PROCESS USING GDB: start GDB like this
==290269==   /path/to/gdb ./curl
==290269== and then give GDB the following command
==290269==   target remote | /usr/lib/valgrind/../../bin/vgdb --pid=290269
==290269== --pid is optional if only one valgrind process is running
==290269== 
--290269-- REDIR: 0x40248f0 (ld-linux-x86-64.so.2:strlen) redirected to 0x580bd382 (???)
--290269-- REDIR: 0x40230a0 (ld-linux-x86-64.so.2:index) redirected to 0x580bd39c (???)
--290269-- Reading syms from /usr/lib/valgrind/vgpreload_core-amd64-linux.so
==290269== Downloading debug info for /usr/lib/valgrind/vgpreload_core-amd64-linux.so...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so
==290269== Downloading debug info for /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
==290269== WARNING: new redirection conflicts with existing -- ignoring it
--290269--     old: 0x040248f0 (strlen              ) R-> (0000.0) 0x580bd382 ???
--290269--     new: 0x040248f0 (strlen              ) R-> (2007.0) 0x04847e20 strlen
--290269-- REDIR: 0x40232d0 (ld-linux-x86-64.so.2:strcmp) redirected to 0x4848d40 (strcmp)
--290269-- REDIR: 0x40224f0 (ld-linux-x86-64.so.2:mempcpy) redirected to 0x484c810 (mempcpy)
--290269-- Reading syms from /usr/lib/libnghttp2.so.14.24.0
==290269== Downloading debug info for /usr/lib/libnghttp2.so.14.24.0...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libidn2.so.0.3.8
==290269== Downloading debug info for /usr/lib/libidn2.so.0.3.8...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/librtmp.so.1
==290269== Downloading debug info for /usr/lib/librtmp.so.1...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libpsl.so.5.3.3
==290269== Downloading debug info for /usr/lib/libpsl.so.5.3.3...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libssl.so.3
==290269== Downloading debug info for /usr/lib/libssl.so.3...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libcrypto.so.3
==290269== Downloading debug info for /usr/lib/libcrypto.so.3...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libldap.so.2.0.200
==290269== Downloading debug info for /usr/lib/libldap.so.2.0.200...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/liblber.so.2.0.200
==290269== Downloading debug info for /usr/lib/liblber.so.2.0.200...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libzstd.so.1.5.2
==290269== Downloading debug info for /usr/lib/libzstd.so.1.5.2...
--290269--   Considering /home/mark/.cache/debuginfod_client/ab54c2881f53ab314e134f3e08c76d504376dd5d/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libzstd.so.1.5.2
--290269-- Warning: cross-CU LIMITATION: some inlined fn names
--290269-- might be shown as UnknownInlinedFun
--290269-- Reading syms from /usr/lib/libbrotlidec.so.1.0.9
==290269== Downloading debug info for /usr/lib/libbrotlidec.so.1.0.9...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libz.so.1.2.13
==290269== Downloading debug info for /usr/lib/libz.so.1.2.13...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libc.so.6
==290269== Downloading debug info for /usr/lib/libc.so.6...
--290269--   Considering /home/mark/.cache/debuginfod_client/1e94beb079e278ac4f2c8bce1f53091548ea1584/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libc.so.6
==290269== WARNING: new redirection conflicts with existing -- ignoring it
--290269--     old: 0x04fd2270 (memalign            ) R-> (1011.0) 0x04847070 memalign
--290269--     new: 0x04fd2270 (memalign            ) R-> (1017.0) 0x04847040 aligned_alloc
==290269== WARNING: new redirection conflicts with existing -- ignoring it
--290269--     old: 0x04fd2270 (memalign            ) R-> (1011.0) 0x04847070 memalign
--290269--     new: 0x04fd2270 (memalign            ) R-> (1017.0) 0x04847010 aligned_alloc
--290269-- Reading syms from /usr/lib/libunistring.so.5.0.0
==290269== Downloading debug info for /usr/lib/libunistring.so.5.0.0...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libgnutls.so.30.34.2
==290269== Downloading debug info for /usr/lib/libgnutls.so.30.34.2...
--290269--   Considering /home/mark/.cache/debuginfod_client/56c1039cf89f3df0e50b97fa9ce61b26c9c066ce/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libgnutls.so.30.34.2
--290269-- Reading syms from /usr/lib/libhogweed.so.6.6
==290269== Downloading debug info for /usr/lib/libhogweed.so.6.6...
--290269--   Considering /home/mark/.cache/debuginfod_client/5c4a99ad0aabe13bd9b517f92ab339436a2bc1f2/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libhogweed.so.6.6
--290269-- Reading syms from /usr/lib/libnettle.so.8.6
==290269== Downloading debug info for /usr/lib/libnettle.so.8.6...
--290269--   Considering /home/mark/.cache/debuginfod_client/6a26cbe6819abc8c57668f80ca8c8160fd85e29e/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libnettle.so.8.6
--290269-- Reading syms from /usr/lib/libgmp.so.10.4.1
==290269== Downloading debug info for /usr/lib/libgmp.so.10.4.1...
--290269--   Considering /home/mark/.cache/debuginfod_client/26cec2ebe94cc5c4cb99e6988717347222b324fd/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libgmp.so.10.4.1
--290269-- Reading syms from /usr/lib/libsasl2.so.3.0.0
==290269== Downloading debug info for /usr/lib/libsasl2.so.3.0.0...
--290269--   Considering /home/mark/.cache/debuginfod_client/73952de7af055642f9191f25ae3f0448472d2f79/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libsasl2.so.3.0.0
--290269-- Reading syms from /usr/lib/libbrotlicommon.so.1.0.9
==290269== Downloading debug info for /usr/lib/libbrotlicommon.so.1.0.9...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libp11-kit.so.0.3.0
==290269== Downloading debug info for /usr/lib/libp11-kit.so.0.3.0...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libbrotlienc.so.1.0.9
==290269== Downloading debug info for /usr/lib/libbrotlienc.so.1.0.9...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libtasn1.so.6.6.3
==290269== Downloading debug info for /usr/lib/libtasn1.so.6.6.3...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libffi.so.8.1.2
==290269== Downloading debug info for /usr/lib/libffi.so.8.1.2...
--290269--   Considering /home/mark/.cache/debuginfod_client/5c6b22b6624dd486a0783dfe74fee085b626b573/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libffi.so.8.1.2
--290269-- Reading syms from /usr/lib/libdl.so.2
==290269== Downloading debug info for /usr/lib/libdl.so.2...
--290269--   Considering /home/mark/.cache/debuginfod_client/414d1d630bc04818a150b9c73e4493f3395e8869/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libdl.so.2
--290269-- Reading syms from /usr/lib/libpthread.so.0
==290269== Downloading debug info for /usr/lib/libpthread.so.0...
--290269--   Considering /home/mark/.cache/debuginfod_client/3954d7fd57fa4db438d0ccdd8e2c6f7cc97c2e46/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libpthread.so.0
--290269-- Reading syms from /usr/lib/libm.so.6
==290269== Downloading debug info for /usr/lib/libm.so.6...
--290269--   Considering /home/mark/.cache/debuginfod_client/2c8ff1d29b255da5b7371efd5caf57444d622838/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libm.so.6
--290269-- REDIR: 0x4fd8110 (libc.so.6:strncasecmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd64d0 (libc.so.6:strchrnul) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd55f0 (libc.so.6:memrchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd4c70 (libc.so.6:memcpy@@GLIBC_2.14) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fe9f70 (libc.so.6:wcslen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4feb720 (libc.so.6:wcsnlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd8420 (libc.so.6:strnlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd84b0 (libc.so.6:strpbrk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd6560 (libc.so.6:strcmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd5680 (libc.so.6:memset) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fe9d80 (libc.so.6:wcschr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd6450 (libc.so.6:index) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd84e0 (libc.so.6:rindex) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fe9e10 (libc.so.6:wcscmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd58d0 (libc.so.6:stpncpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fea3d0 (libc.so.6:wmemchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd82c0 (libc.so.6:strncmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd5940 (libc.so.6:strcasecmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd77d0 (libc.so.6:strcspn) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fe9ea0 (libc.so.6:wcscpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd63d0 (libc.so.6:strcat) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd81b0 (libc.so.6:strncasecmp_l) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd4b70 (libc.so.6:bcmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd7750 (libc.so.6:strcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd59e0 (libc.so.6:strcasecmp_l) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd8080 (libc.so.6:strlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd8360 (libc.so.6:strncpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd5850 (libc.so.6:stpcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd53b0 (libc.so.6:memmove) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
==290269== Preferring higher priority redirection:
--290269--     old: 0x0508e840 (__memcpy_avx_unalign) R-> (2018.0) 0x0484a040 __memcpy_avx_unaligned_erms
--290269--     new: 0x0508e840 (__memcpy_avx_unalign) R-> (2018.1) 0x0484b910 memmove
--290269-- REDIR: 0x4fd4ae0 (libc.so.6:memchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd86a0 (libc.so.6:strspn) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd54d0 (libc.so.6:mempcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd5780 (libc.so.6:rawmemchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd8250 (libc.so.6:strncat) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x5050680 (libc.so.6:__memcpy_chk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd8e50 (libc.so.6:strstr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x50507a0 (libc.so.6:__memmove_chk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
==290269== WARNING: new redirection conflicts with existing -- ignoring it
--290269--     old: 0x0508e810 (__memcpy_chk_avx_una) R-> (2030.0) 0x0484c910 __memcpy_chk
--290269--     new: 0x0508e810 (__memcpy_chk_avx_una) R-> (2024.0) 0x0484c290 __memmove_chk
==290269== WARNING: new redirection conflicts with existing -- ignoring it
--290269--     old: 0x0508e810 (__memcpy_chk_avx_una) R-> (2030.0) 0x0484c910 __memcpy_chk
--290269--     new: 0x0508e810 (__memcpy_chk_avx_una) R-> (2024.0) 0x0484c290 __memmove_chk
--290269-- REDIR: 0x5094930 (libc.so.6:__strrchr_avx2) redirected to 0x4847800 (rindex)
--290269-- REDIR: 0x5091fe0 (libc.so.6:__strlen_avx2) redirected to 0x4847d00 (strlen)
--290269-- REDIR: 0x50936b0 (libc.so.6:__strncmp_avx2) redirected to 0x4848450 (strncmp)
--290269-- REDIR: 0x50912c0 (libc.so.6:__strchr_avx2) redirected to 0x48479e0 (index)
--290269-- REDIR: 0x50916f0 (libc.so.6:__strcmp_avx2) redirected to 0x4848c40 (strcmp)
--290269-- REDIR: 0x4fd1590 (libc.so.6:malloc) redirected to 0x4841810 (malloc)
--290269-- REDIR: 0x508e0e0 (libc.so.6:__memcmp_avx2_movbe) redirected to 0x484b0c0 (bcmp)
--290269-- REDIR: 0x508e840 (libc.so.6:__memcpy_avx_unaligned_erms) redirected to 0x484b910 (memmove)
--290269-- REDIR: 0x4fd2340 (libc.so.6:calloc) redirected to 0x48469c0 (calloc)
--290269-- REDIR: 0x508e810 (libc.so.6:__memcpy_chk_avx_unaligned_erms) redirected to 0x484c910 (__memcpy_chk)
--290269-- REDIR: 0x4fd1b30 (libc.so.6:free) redirected to 0x4844200 (free)
--290269-- REDIR: 0x508f240 (libc.so.6:__memset_avx2_unaligned_erms) redirected to 0x484b810 (memset)
--290269-- REDIR: 0x4fd1d70 (libc.so.6:realloc) redirected to 0x4846c40 (realloc)
--290269-- REDIR: 0x5091c50 (libc.so.6:__strcpy_avx2) redirected to 0x4847e50 (strcpy)
--290269-- REDIR: 0x508de40 (libc.so.6:__memchr_avx2) redirected to 0x4848dc0 (memchr)
--290269-- REDIR: 0x5091500 (libc.so.6:__strchrnul_avx2) redirected to 0x484c300 (strchrnul)
--290269-- REDIR: 0x508e800 (libc.so.6:__mempcpy_avx_unaligned_erms) redirected to 0x484c410 (mempcpy)
--290269-- REDIR: 0x508f4f0 (libc.so.6:__stpcpy_avx2) redirected to 0x484b1a0 (stpcpy)
--290269-- REDIR: 0x5092160 (libc.so.6:__strncasecmp_avx2) redirected to 0x48486b0 (strncasecmp)
curl: try 'curl --help' or 'curl --manual' for more information
==290269== 
==290269== HEAP SUMMARY:
==290269==     in use at exit: 0 bytes in 0 blocks
==290269==   total heap usage: 4,292 allocs, 4,292 frees, 225,948 bytes allocated
==290269== 
==290269== All heap blocks were freed -- no leaks are possible
==290269== 
==290269== ERROR SUMMARY: 0 errors from 0 contexts (suppressed: 0 from 0)
```

This does look very much like valgrind works just fine.
Again, just with the test suite in the mix it breaks.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 所以这是你的 valgrind 的问题。 [很多其他 arch 用户](https://bbs.archlinux.org/viewtopic.php?id=276422) 似乎也经历过。

我也是这么想的。但事实似乎并非如此。
我已经验证 valgrind 可以很好地获取调试符号。
请参阅几个小时前的[这篇文章](https://github.com/curl/curl/pull/8805#issuecomment-1318364145)，我对此进行了解释。

并重新验证。
`valgrind -v /usr/bin/gzip` 输出：
````
==290003== Memcheck，内存错误检测器
==290003== 版权所有 (C) 2002-2022，和 GNU GPL，作者：Julian Seward 等人。
==290003== 使用 Valgrind-3.19.0-8d3c8034b8-20220411 和 LibVEX；使用 -h 重新运行以获取版权信息
==290003== 命令：/usr/bin/gzip
==290003== 
--290003-- Valgrind 选项：
--290003-- -v
--290003-- /proc/version 的内容：
--290003-- Linux 版本 6.0.8-zen1-1-zen (linux-zen@archlinux) (gcc (GCC) 12.2.0, GNU ld (GNU Binutils) 2.39.0) #1 ZEN SMP PREEMPT_DYNAMIC 星期四, 2022 年 11 月 10 日 21:14:22 +0000
--290003-- 
--290003-- Arch 和 hwcaps：AMD64、LittleEndian、amd64-cx16-lzcnt-rdtscp-sse3-ssse3-avx-avx2-bmi-f16c-rdrand-rdseed
--290003-- 页面大小：当前4096，最大支持4096
--290003-- Valgrind库目录：/usr/lib/valgrind
--290003-- 从 /usr/bin/gzip 读取符号
==290003== 正在下载 /usr/bin/gzip 的调试信息...
==290003== 服务器查询失败：没有这样的文件或目录
--290003--对象没有符号表
--290003-- 从 /usr/lib/ld-linux-x86-64.so.2 读取符号
==290003== 正在下载 /usr/lib/ld-linux-x86-64.so.2 的调试信息...
--290003--考虑/home/mark/.cache/debuginfod_client/22bd7a2c03d8cfc05ef7092bfae5932223189bc1/debuginfo ..
--290003-- .. CRC 有效
==290003== 已成功下载 /usr/lib/ld-linux-x86-64.so.2 的调试文件
--290003-- 从 /usr/lib/valgrind/memcheck-amd64-linux 读取符号
==290003== 正在下载 /usr/lib/valgrind/memcheck-amd64-linux 的调试信息...
==290003== 服务器查询失败：没有这样的文件或目录
--290003--对象没有符号表
--290003--对象没有动态符号表
--290003-- 调度程序：使用通用调度程序锁实现。
--290003-- 读取抑制文件：/usr/lib/valgrind/default.supp
==290003==嵌入式gdbserver：从/tmp/vgdb-pipe-from-vgdb-to-290003-by-mark-on-读取
==290003==嵌入式gdbserver：写入/tmp/vgdb-pipe-to-vgdb-from-290003-by-mark-on-???
==290003==嵌入式gdbserver：共享mem /tmp/vgdb-pipe-shared-mem-vgdb-290003-by-mark-on-???
==290003== 
==290003== 使用 vgdb 控制这个过程（你可能
==290003== 不想做，除非你确切地知道你在做什么，
==290003==或者正在做一些奇怪的实验）：
==290003== /usr/lib/valgrind/../../bin/vgdb --pid=290003 ...命令...
==290003== 
==290003== 使用 GDB 调试此过程：像这样启动 GDB
==290003== /path/to/gdb /usr/bin/gzip
==290003== 然后给GDB以下命令
==290003== 目标远程 | /usr/lib/valgrind/../../bin/vgdb --pid=290003
==290003== --pid 是可选的，如果只有一个 valgrind 进程正在运行
==290003== 
--290003-- REDIR: 0x40248f0 (ld-linux-x86-64.so.2:strlen) 重定向到 0x580bd382 (？？？)
--290003-- REDIR: 0x40230a0 (ld-linux-x86-64.so.2:index) 重定向到 0x580bd39c (？？？)
--290003-- 从 /usr/lib/valgrind/vgpreload_core-amd64-linux.so 读取符号
==290003== 正在下载 /usr/lib/valgrind/vgpreload_core-amd64-linux.so 的调试信息...
==290003== 服务器查询失败：没有这样的文件或目录
--290003--对象没有符号表
--290003-- 从 /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so 读取符号
==290003== 正在下载 /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so 的调试信息...
==290003== 服务器查询失败：没有这样的文件或目录
--290003--对象没有符号表
==290003== 警告：新的重定向与现有的重定向冲突 - 忽略它
--290003-- 旧：0x040248f0 (strlen) R-> (0000.0) 0x580bd382 ???
--290003-- 新: 0x040248f0 (strlen) R-> (2007.0) 0x04847e20 strlen
--290003-- REDIR: 0x40232d0 (ld-linux-x86-64.so.2:strcmp) 重定向到 0x4848d40 (strcmp)
--290003-- REDIR: 0x40224f0 (ld-linux-x86-64.so.2:mempcpy) 重定向到 0x484c810 (mempcpy)
--290003-- 从 /usr/lib/libc.so.6 读取符号
==290003== 正在下载 /usr/lib/libc.so.6 的调试信息...
--290003-- 考虑/home/mark/.cache/debugin

</details>

---
#### #130 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318874410
- **发布时间:** 2022-11-17T16:15:47Z

<details open>
<summary><b>英文原文</b></summary>

> If it works, then how do you explain the huge error blob it shows when you run the curl test suite? It's hardly something curl adds in there.

No clue.

> /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >log/stdout1 2>log/stderr1

No error it seems. Not in `log/valgrind1`.
Only `log/trace1` contains something (understandable)
```
17:11:51.554477 == Info: STATE: INIT => CONNECT handle 0x59dc678; line 1824 (connection #-5000)
17:11:51.600793 == Info: Added connection 0. The cache now contains 1 members
17:11:51.611091 == Info: Curl_cfilter_setup(conn #0, index=0)
17:11:51.611972 == Info: Curl_cfilter_add(conn=0, index=0, filter=SOCKET)
17:11:51.612929 == Info: socket_cf_setup(handle=0x59dc678, remotehost=127.0.0.1)
17:11:51.614507 == Info: family0 == v4, family1 == v6
17:11:51.621122 == Info:   Trying 127.0.0.1:40791...
17:11:51.624981 == Info: socket_cf_connect(handle=0x59dc678, index=0) -> connecthost() -> 0, done=0
17:11:51.625834 == Info: Curl_cfilter_setup(handle=0x59dc678, cfilter0=[SOCKET]) -> 0
17:11:51.626697 == Info: STATE: CONNECT => CONNECTING handle 0x59dc678; line 1880 (connection #0)
17:11:51.654922 == Info: connect to 127.0.0.1 port 40791 failed: Connection refused
17:11:51.656282 == Info: Curl_closesocket(conn #0, sock=7), fclosesocket=(nil)
17:11:51.659602 == Info: Failed to connect to 127.0.0.1 port 40791 after 61 ms: Couldn't connect to server
17:11:51.660121 == Info: socket_cf_connect(handle=0x59dc678, index=0) -> is_connected() -> 7, done=0
17:11:51.660424 == Info: Curl_cfilter_connect(handle=0x59dc678, index=0, block=0) -> 7, done=0
17:11:51.660896 == Info: multi_done: status: 7 prem: 1 done: 0
17:11:51.664927 == Info: Curl_cfilter_detach(handle=0x59dc678, connection=0, index=0)
17:11:51.668133 == Info: multi_done, not re-using connection=0, forbid=0, close=1, premature=1, stream=0
17:11:51.671296 == Info: The cache now contains 0 members
17:11:51.671901 == Info: Curl_disconnect(conn #0, dead=1)
17:11:51.673061 == Info: Curl_cfilter_attach(handle=0x59dc678, connection=0, index=0)
17:11:51.673500 == Info: Closing connection 0
17:11:51.673959 == Info: Curl_cfilter_close(handle=0x59dc678, index=0)
17:11:51.674454 == Info: Curl_cfilter_detach(handle=0x59dc678, connection=0, index=0)
17:11:51.674842 == Info: Curl_cfilter_destroy(handle=0x59dc678, connection=0, index=0)
17:11:51.675163 == Info: socket_cf_destroy(conn #0, index=0
17:11:51.680649 == Info: Expire cleared (transfer 0x59dc678)
```

</details>

<details>
<summary><b>中文翻译</b></summary>

> 如果它有效，那么您如何解释运行curl 测试套件时显示的巨大错误斑点？这几乎不是curl 添加的东西。

没有任何线索。

> /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >日志/stdout1 2>日志/stderr1

看起来没有错误。不在“log/valgrind1”中。
只有“log/trace1”包含一些内容（可以理解）
````
17:11:51.554477 == 信息：状态：初始化 => 连接句柄 0x59dc678； 1824 行（连接#-5000）
17:11:51.600793 == 信息：已添加连接 0。缓存现在包含 1 个成员
17:11:51.611091 == 信息：Curl_cfilter_setup(conn #0，索引=0)
17：11：51.611972 ==信息：Curl_cfilter_add（conn = 0，索引= 0，过滤器= SOCKET）
17：11：51.612929 ==信息：socket_cf_setup（句柄= 0x59dc678，remotehost = 127.0.0.1）
17:11:51.614507 == 信息：family0 == v4，family1 == v6
17:11:51.621122 == 信息：尝试 127.0.0.1:40791...
17：11：51.624981 ==信息：socket_cf_connect（句柄= 0x59dc678，索引= 0）-> connecthost（）-> 0，完成= 0
17:11:51.625834 == 信息: Curl_cfilter_setup(handle=0x59dc678, cfilter0=[SOCKET]) -> 0
17:11:51.626697 == 信息：状态：连接 => 连接句柄 0x59dc678；第 1880 行（连接 #0）
17:11:51.654922 == 信息：连接到 127.0.0.1 端口 40791 失败：连接被拒绝
17:11:51.656282 == 信息: Curl_closesocket(conn #0, sock=7), fclosesocket=(nil)
17:11:51.659602 == 信息：61 毫秒后无法连接到 127.0.0.1 端口 40791：无法连接到服务器
17：11：51.660121 ==信息：socket_cf_connect（句柄= 0x59dc678，索引= 0）-> is_connected（）-> 7，完成= 0
17：11：51.660424 ==信息：Curl_cfilter_connect（句柄= 0x59dc678，索引= 0，块= 0）-> 7，完成= 0
17:11:51.660896 == 信息: multi_done: 状态: 7 prem: 1 完成: 0
17：11：51.664927 ==信息：Curl_cfilter_detach（句柄= 0x59dc678，连接= 0，索引= 0）
17:11:51.668133 == 信息：multi_done，不重用连接=0，禁止=0，关闭=1，过早=1，流=0
17:11:51.671296 == 信息：缓存现在包含 0 个成员
17:11:51.671901 == 信息: Curl_disconnect(conn #0, dead=1)
17：11：51.673061 ==信息：Curl_cfilter_attach（句柄= 0x59dc678，连接= 0，索引= 0）
17:11:51.673500 == 信息: 关闭连接 0
17:11:51.673959 == 信息：Curl_cfilter_close（句柄=0x59dc678，索引=0）
17：11：51.674454 ==信息：Curl_cfilter_detach（句柄= 0x59dc678，连接= 0，索引= 0）
17：11：51.674842 ==信息：Curl_cfilter_destroy（句柄= 0x59dc678，连接= 0，索引= 0）
17:11:51.675163 == 信息：socket_cf_destroy(conn #0，索引=0
17:11:51.680649 == 信息：过期已清除（传输 0x59dc678）
````

</details>

---
#### #131 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1319323786
- **发布时间:** 2022-11-17T23:05:14Z

<details open>
<summary><b>英文原文</b></summary>

> [Debuginfod](https://sourceware.org/elfutils/Debuginfod.html) is a service providing debug information over an HTTP API.

Yikes, that sounds horribly slow and that's why #8291 undef'ed the variable, merged in 52826d3b791e0436

</details>

<details>
<summary><b>中文翻译</b></summary>

> [Debuginfod](https://sourceware.org/elftils/Debuginfod.html) 是一项通过 HTTP API 提供调试信息的服务。

哎呀，这听起来非常慢，这就是为什么 #8291 取消定义变量，合并到 52826d3b791e0436

</details>

---
#### #132 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1325409927
- **发布时间:** 2022-11-23T17:14:41Z

<details open>
<summary><b>英文原文</b></summary>

@bagder I took your test as starting point (nothing changed). I had 3 leaks of which I fixed 2.
Last one is:
```
=== Start of file valgrind722
 ==92369== 30 bytes in 1 blocks are definitely lost in loss record 1 of 1
 ==92369==    at 0x4841888: malloc (in /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so)
 ==92369==    by 0x151335: curl_dbg_malloc (memdebug.c:146)
 ==92369==    by 0x15157A: curl_dbg_strdup (memdebug.c:200)
 ==92369==    by 0x1429F0: glob_next_url (tool_urlglob.c:606)
 ==92369==    by 0x134997: single_transfer (tool_operate.c:1184)
 ==92369==    by 0x13B924: transfer_per_config (tool_operate.c:2749)
 ==92369==    by 0x13B980: create_transfer (tool_operate.c:2765)
 ==92369==    by 0x13B392: serial_transfers (tool_operate.c:2576)
 ==92369==    by 0x13BA39: run_all_transfers (tool_operate.c:2790)
 ==92369==    by 0x13BDB9: operate (tool_operate.c:2902)
 ==92369==    by 0x131AFA: main (tool_main.c:283)
 ==92369== 
=== End of file valgrind722
```
I'm not sure what's going on there? It doesn't seem to be hitting code i changed. Though it could well be an indirect effect which i don't see yet.

Any idea?

edit.
Scratch that.

Url rewriting allocates new data. Just had to free before rewriting.

</details>

<details>
<summary><b>中文翻译</b></summary>

@bagder我以你的测试为起点（没有改变）。我发现了 3 处泄漏，修复了其中 2 处。
最后一张是：
````
=== 文件开头 valgrind722
 ==92369== 1个块中的30个字节肯定在丢失记录1 of 1中丢失
 ==92369==在0x4841888：malloc（在/usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so中）
 ==92369==由0x151335：curl_dbg_malloc（memdebug.c：146）
 ==92369== 0x15157A：curl_dbg_strdup（memdebug.c：200）
 ==92369== 0x1429F0: glob_next_url (tool_urlglob.c:606)
 ==92369== 0x134997：single_transfer（tool_operate.c：1184）
 ==92369== 0x13B924：transfer_per_config（tool_operate.c：2749）
 ==92369==由0x13B980：create_transfer（tool_operate.c：2765）
 ==92369== 0x13B392：serial_transfers（tool_operate.c：2576）
 ==92369== 0x13BA39：run_all_transfers（tool_operate.c：2790）
 ==92369== by 0x13BDB9：操作（tool_operate.c:2902）
 ==92369== 通过 0x131AFA：主要（tool_main.c：283）
 ==92369== 
=== 文件结尾 valgrind722
````
我不确定那里发生了什么？它似乎没有击中我更改的代码。虽然这很可能是一种间接影响，但我还没有看到。

有什么想法吗？

编辑。
刮掉那个。

URL 重写会分配新数据。只是必须在重写之前释放。

</details>

---
#### #133 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1381988231
- **发布时间:** 2023-01-13T15:03:22Z

<details open>
<summary><b>英文原文</b></summary>

I have to give a big compliment here @bagder !

While writing tests i'm hitting multiple new issues. Probably all small things to fix but just the fact that your test suite uncovers them is really impressive!

The things I found thus far:
- When I have a malformed gateway URL, curl returns 1 instead of 3.
- A memory leak in any case where no `--gateway-url` is provided.

So yeah, this is awesome!

</details>

<details>
<summary><b>中文翻译</b></summary>

我必须在这里给@bagder一个大大的赞美！

在编写测试时，我遇到了多个新问题。可能所有的小问题都需要修复，但您的测试套件发现这些问题的事实确实令人印象深刻！

到目前为止我发现的东西：
- 当我的网关 URL 格式错误时，curl 返回 1 而不是 3。
- 在任何没有提供 `--gateway-url` 的情况下都会发生内存泄漏。

所以是的，这太棒了！

</details>

---
#### #134 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1680647566
- **发布时间:** 2023-08-16T13:48:52Z

<details open>
<summary><b>英文原文</b></summary>

> I'm dependent on you in this case

You're not. A) you can solve this yourself or get your friends to help out B) this is a team effort - there are lots of others who *can* answer. So however slow you think I am, I am still the fastest to respond apparently.

When it comes to line endings and Windows, we all suffer. I don't have magic answers to those problems.

When I look at the current Windows CI test fails such as the [msys2 ones](https://dev.azure.com/daniel0244/curl/_build/results?buildId=16885&view=logs&jobId=685797a1-fc92-54ef-6678-a6610b21db22&j=685797a1-fc92-54ef-6678-a6610b21db22&t=10212625-a433-555e-73e5-cd9aabf17aa9) they seem to be about something else than newlines.

You also still have other test failures in the CI [Linux torture / torture](https://github.com/curl/curl/actions/runs/5876518248/job/15934839880?pr=8805)

</details>

<details>
<summary><b>中文翻译</b></summary>

> 在这种情况下我依赖你

你不是。 A）您可以自己解决这个问题或让您的朋友帮忙 B）这是一个团队的努力 - 还有很多其他人*可以*回答。所以无论你认为我有多慢，我显然仍然是反应最快的。

当涉及到行结尾和 Windows 时，我们都会受到影响。我对这些问题没有神奇的答案。

当我查看当前的 Windows CI 测试失败时，例如 [msys2个](https://dev.azure.com/daniel0244/curl/_build/results?buildId=16885&view=logs&jobId=685797a1-fc92 -54ef-6678-a6610b21db22&j=685797a1-fc92-54ef-6678-a6610b21db22&t=10212625-a433-555e-73e5-cd9aabf17aa9)它们似乎与换行符无关。

你在 CI 中还有其他测试失败 [Linux 折磨/折磨](https://github.com/curl/curl/actions/runs/5876518248/job/15934839880?pr=8805)

</details>

---
#### #135 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1680807128
- **发布时间:** 2023-08-16T15:15:57Z

<details open>
<summary><b>英文原文</b></summary>

> I suspect you get this warning because of the ## --ipfs-gateway... subtitle where the option is not within backticks.

I had the same thought. Tried it and that fixed it.
Still leaves the whole `bafy... bla...bla...` that is an error on `curl.md` which doesn't exist in the source tree so i assume it's generated.

> You're not. A) you can solve this yourself or get your friends to help out B) this is a team effort - there are lots of others who can answer. So however slow you think I am, I am still the fastest to respond apparently.

I like the open source mentality :)
In reality It's a two-men-show though, you and me.  We'll get there, eventually.

> When it comes to line endings and Windows, we all suffer. I don't have magic answers to those problems.

Perhaps this suggestion might just work and ease the work.
The runtest.pl script could be modified to convert the line endings - ex. in the protocol section - to the endings that you expect. So if it says `crlf="yes"` than it just converts the line endings in that section to the expected endings and runs the test with that.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 我怀疑您收到此警告是因为 ## --ipfs-gateway... 副标题中的选项不在反引号内。

我也有同样的想法。尝试了一下，就解决了。
仍然留下整个“bafy...bla...bla...”，这是“curl.md”上的一个错误，它在源树中不存在，所以我假设它是生成的。

> 你不是。 A）你可以自己解决这个问题，或者让你的朋友帮忙 B）这是一个团队的努力 - 有很多其他人可以回答。所以无论你认为我有多慢，我显然仍然是反应最快的。

我喜欢开源心态:)
事实上，这是一场两个人的表演，你和我。  我们最终会到达那里。

> 当涉及到行结尾和 Windows 时，我们都会受苦。我对这些问题没有神奇的答案。

也许这个建议可能会起作用并减轻工作负担。
可以修改 runtest.pl 脚本以转换行结尾 - 例如。在协议部分 - 到您期望的结局。因此，如果它说“crlf =“yes””，那么它只是将该部分中的行结尾转换为预期的结尾，并用它运行测试。

</details>


### 🏗️ Design

*1 条评论*

---
#### #136 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r930460935
- **发布时间:** 2022-07-26T22:24:43Z

<details open>
<summary><b>英文原文</b></summary>

libcurl has a URL parser API sitting just waiting to be used...

</details>

<details>
<summary><b>中文翻译</b></summary>

libcurl 有一个 URL 解析器 API 等待使用......

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
```

</details>


### 🧪 Testing

*36 条评论*

---
#### #137 — @bagder ★ 高质量评论

- **类型:** Review 正文
- **Review URL:** https://github.com/curl/curl/pull/8805#pullrequestreview-1127911220
- **发布时间:** 2022-10-03T07:46:06Z

<details open>
<summary><b>英文原文</b></summary>

Yes, a few test cases would be good now.

But this also still has merge conflicts: rebase on top of master and force-push.

</details>

<details>
<summary><b>中文翻译</b></summary>

是的，现在几个测试用例就可以了。

但这仍然存在合并冲突：在 master 和强制推送之上重新建立基础。

</details>

---
#### #138 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1119293619
- **发布时间:** 2022-05-06T06:18:22Z

<details open>
<summary><b>英文原文</b></summary>

Until we have docs and a few test cases for it, it is hard to judge if this works 100% correctly.

</details>

<details>
<summary><b>中文翻译</b></summary>

在我们拥有文档和一些测试用例之前，很难判断这是否 100% 正确。

</details>

---
#### #139 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1120489700
- **发布时间:** 2022-05-08T21:26:18Z

<details open>
<summary><b>英文原文</b></summary>

I think a fair test would be to use an `ipfs`-using command line and make sure it gets sent off like a proper request based on what the gateway is set to.

Is the gateway supposed to be *anything* ? I mean it accepts all protocols now and right now the code doesn't even check that it is a URL.

</details>

<details>
<summary><b>中文翻译</b></summary>

我认为一个公平的测试是使用“ipfs”命令行，并确保它根据网关的设置像正确的请求一样被发送出去。

网关应该是*任何东西*吗？我的意思是它现在接受所有协议，并且现在代码甚至不检查它是否是 URL。

</details>

---
#### #140 — @bagder

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1257157574
- **发布时间:** 2022-09-25T09:45:51Z

<details open>
<summary><b>英文原文</b></summary>

This PR fails many CI jobs, it has git conflicts, it lacks tests.

</details>

<details>
<summary><b>中文翻译</b></summary>

这个 PR 失败了许多 CI 作业，它有 git 冲突，它缺乏测试。

</details>

---
#### #141 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1259546290
- **发布时间:** 2022-09-27T13:54:06Z

<details open>
<summary><b>英文原文</b></summary>

At the end of the test run it says which tests that failed: 971 and 1139

If you check their outputs they explain pretty well what they found:

Test 971
~~~
--ipfs-gateway is in the option directory but not in ./../docs/options-in-versions!
~~~

Test 1139
~~~
--ipfs-gateway is not in curl.1 tool_listhelp.c (but in tool_getparam.c)
~~~

>  i could really use your input on those open questions i have. Specifically about detecting a malformed URL.

What about them?

</details>

<details>
<summary><b>中文翻译</b></summary>

在测试运行结束时，它会显示哪些测试失败：971 和 1139

如果你检查他们的输出，他们很好地解释了他们的发现：

测试971
~~~
--ipfs-gateway 位于选项目录中，但不在 ./../docs/options-in-versions 中！
~~~

测试 1139
~~~
--ipfs-gateway 不在curl.1 tool_listhelp.c 中（但在tool_getparam.c 中）
~~~

> 我真的可以利用你的意见来解决我的那些悬而未决的问题。特别是关于检测格式错误的 URL。

他们呢？

</details>

---
#### #142 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1274324159
- **发布时间:** 2022-10-11T08:43:07Z

<details open>
<summary><b>英文原文</b></summary>

Also, look how this fails almost all CI jobs. `make test` locally will most likely reproduce them.

</details>

<details>
<summary><b>中文翻译</b></summary>

另外，看看这如何导致几乎所有 CI 作业失败。在本地“make test”很可能会重现它们。

</details>

---
#### #143 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1279723560
- **发布时间:** 2022-10-15T11:16:13Z

<details open>
<summary><b>英文原文</b></summary>

You can just make the regular test HTTP server be the gateway:
~~~
curl --ipfs-gateway http://%HOSTIP:%HTTPPORT ipfs://anythinggoes

</details>

<details>
<summary><b>中文翻译</b></summary>

您可以将常规测试 HTTP 服务器设为网关：
~~~
curl --ipfs-gateway http://%HOSTIP:%HTTPPORT ipfs://anythinggoes

</details>

---
#### #144 — @dfandrich ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1279780654
- **发布时间:** 2022-10-15T16:43:24Z

<details open>
<summary><b>英文原文</b></summary>

This is only a test—it's not testing against a real IPFS gateway, only a
simulation. As far as the code knows, the host *is* an IPFS gateway but we
clever people know that under the hood it's completely fake. Yes, the test
server can return data from a URL http://%HOSTIP:%HTTPPORT/ipfs/<CID>  The data
will come from the test file, though, and not via IPFS.

</details>

<details>
<summary><b>中文翻译</b></summary>

这只是一个测试 - 它不是针对真正的 IPFS 网关进行测试，只是针对
模拟。据代码所知，主机*是*一个IPFS网关，但我们
聪明的人都知道，在幕后它完全是假的。是的，测试
服务器可以从 URL http://%HOSTIP:%HTTPPORT/ipfs/<CID> 返回数据
不过，将来自测试文件，而不是通过 IPFS。

</details>

---
#### #145 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1279781764
- **发布时间:** 2022-10-15T16:49:59Z

<details open>
<summary><b>英文原文</b></summary>

@dfandrich Ohh!

It didn't click for me yet, till you just said it. I also control what the "server" returns via that test file. Oke, got it.
fancy test suite ;) Really smart!

</details>

<details>
<summary><b>中文翻译</b></summary>

@dfandrich哦！

直到你刚刚这么说，我才明白。我还控制“服务器”通过该测试文件返回的内容。好的，明白了。
奇特的测试套件；）真的很聪明！

</details>

---
#### #146 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1286990875
- **发布时间:** 2022-10-21T13:49:16Z

<details open>
<summary><b>英文原文</b></summary>

> ./runtests.pl -d -v 71

```
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1
```
Inspecting the log dir gives me:
```
❯ cd log
❯ ll
total 40K
-rw-r--r-- 1 mark mark  331 Oct 21 15:42 commands.log
-rw-r--r-- 1 mark mark   11 Oct 21 15:42 ftpserver.cmd
-rw-r--r-- 1 mark mark  920 Oct 21 15:42 http_server.log
-rw-r--r-- 1 mark mark  340 Oct 21 15:42 http_verify.log
-rw-r--r-- 1 mark mark   18 Oct 21 15:42 http_verify.out
-rw-r--r-- 1 mark mark   57 Oct 21 15:42 server.response
-rw-r--r-- 1 mark mark    0 Oct 21 15:42 stderr71
-rw-r--r-- 1 mark mark   68 Oct 21 15:42 stdin-for-71
-rw-r--r-- 1 mark mark    0 Oct 21 15:42 stdout71
-rw-r--r-- 1 mark mark 1.4K Oct 21 15:42 test71
-rw-r--r-- 1 mark mark   24 Oct 21 15:42 test71.txt
-rw-r--r-- 1 mark mark 1.4K Oct 21 15:42 valgrind71
```

Somehow there is no `server.input` file at all. 
This is for all testcases, i just took 71 as that's the point where i killed it this time.

</details>

<details>
<summary><b>中文翻译</b></summary>

> ./runtests.pl -d -v 71

````
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1
````
检查日志目录给我：
````
❯ 光盘日志
❯ll
总计 40K
-rw-r--r-- 1 标记 331 十月 21 15:42 命令.log
-rw-r--r-- 1 标记 11 Oct 21 15:42 ftpserver.cmd
-rw-r--r-- 1 标记 920 十月 21 15:42 http_server.log
-rw-r--r-- 1 标记 340 十月 21 15:42 http_verify.log
-rw-r--r-- 1 标记 18 Oct 21 15:42 http_verify.out
-rw-r--r-- 1 标记 10 月 21 日 57 15:42 server.response
-rw-r--r-- 1 标记 0 十月 21 15:42 stderr71
-rw-r--r-- 1 标记 68 十月 21 15:42 stdin-for-71
-rw-r--r-- 1 标记 0 十月 21 15:42 stdout71
-rw-r--r-- 1 标记 1.4K 10 月 21 日 15:42 test71
-rw-r--r-- 1 标记 24 Oct 21 15:42 test71.txt
-rw-r--r-- 1 标记 1.4K 十月 21 15:42 valgrind71
````

不知何故，根本没有“server.input”文件。 
这是针对所有测试用例的，我只取了 71，因为这就是我这次杀死它的点。

</details>

---
#### #147 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1287022346
- **发布时间:** 2022-10-21T14:11:02Z

<details open>
<summary><b>英文原文</b></summary>

@bagder You might want to look into this. I had `vallgrind` installed. That broke everything. I specified nothing whatsoever about it but just noticed "Env: vallgrind" when starting `make test`.

Removing vallgrind (and recompiling curl) made it all work again.

</details>

<details>
<summary><b>中文翻译</b></summary>

@bagder你可能想研究一下这个。我安装了“vallgrind”。那打破了一切。我没有指定任何内容，但在启动 `make test` 时注意到“Env: vallgrind”。

删除 valgrind （并重新编译curl）使其再次工作。

</details>

---
#### #148 — @dfandrich ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1287378448
- **发布时间:** 2022-10-21T19:56:14Z

<details open>
<summary><b>英文原文</b></summary>

The server uses the URL to determine what test it's running. Can you change the
URL to something like
ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m/3028 ?
Is that a valid IPFS URL? How about
ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m.3028 ?
See the "Command line to run" section of tests/FILEFORMAT.md for a discussion
of how this works.

</details>

<details>
<summary><b>中文翻译</b></summary>

服务器使用 URL 来确定它正在运行什么测试。你能改变
类似的网址
ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m/3028？
这是有效的 IPFS URL 吗？怎么样
ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m.3028？
请参阅tests/FILEFORMAT.md 的“要运行的命令行”部分进行讨论
这是如何运作的。

</details>

---
#### #149 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1287396558
- **发布时间:** 2022-10-21T20:18:19Z

<details open>
<summary><b>英文原文</b></summary>

`ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m/3028` is valid ipfs too. I just tried your suggestion, didn't seem to affect the results ar all though.

```
❯ PATH=~/GitProjects/curl/build/src:$PATH srcdir=../../tests /usr/bin/perl -I../../tests ../../tests/runtests.pl -v 3028
CMD (0): ../src/curl --version 1>log/curlverout.log 2>log/curlvererr.log
********* System characteristics ******** 
* curl 7.86.0-DEV (x86_64-pc-linux-gnu) 
* libcurl/7.86.0-DEV OpenSSL/1.1.1q zlib/1.2.13 brotli/1.0.9 zstd/1.5.2 libidn2/2.3.3 libpsl/0.21.1 (+libidn2/2.3.0) nghttp2/1.50.0 librtmp/2.3
* Features: alt-svc AsynchDNS brotli HSTS HTTP2 HTTPS-proxy IDN IPv6 Largefile libz NTLM NTLM_WB PSL SSL threadsafe TLS-SRP UnixSockets zstd
* Disabled: 
* Host: newphobos
* System: Linux newphobos 6.0.2-arch1-1 #1 SMP PREEMPT_DYNAMIC Sat, 15 Oct 2022 14:00:49 +0000 x86_64 GNU/Linux
* OS: linux
* Servers: HTTP-IPv6 HTTP-unix FTP-IPv6 
* Env: 
* Seed: 204287
* Unix socket paths:
*   HTTP-Unix:http51932.sock
*   Socks-Unix:/home/mark/GitProjects/curl/build/tests/socks51932.sock
***************************************** 
DISABLED: test 323
DISABLED: test 594
DISABLED: test 836
DISABLED: test 882
DISABLED: test 938
DISABLED: test 1182
DISABLED: test 1184
DISABLED: test 1209
DISABLED: test 1211
DISABLED: test 1307
DISABLED: test 1316
DISABLED: test 1510
DISABLED: test 1512
DISABLED: test 1801
DISABLED: test 2086
DISABLED: test 2043
startnew: perl -I../../tests ../../tests/httpserver.pl --pidfile ".http_server.pid" --logfile "log/http_server.log" --portfile .http_server.port --ipv4 --port 0 --srcdir "../../tests/data/.."
RUN: ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:35385/verifiedserver" 2>log/http_verify.log
CMD (0): ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:35385/verifiedserver" 2>log/http_verify.log
RUN: HTTP server is on PID 51985 port 35385
* pid http => 51985 51985
]est 3028...[Get content from IPFS
 >log/stdout3028 2>log/stderr3028.out  --include --trace-ascii log/trace3028 --trace-time ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m/3028 --ipfs-gateway http://127.0.0.1:35385
CMD (256): ../src/curl --output log/curl3028.out  --include --trace-ascii log/trace3028 --trace-time ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m/3028 --ipfs-gateway http://127.0. >log/stdout3028 2>log/stderr3028

 3028: protocol FAILED!
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1

 - abort tests
* kill pid for http => 51985
RUN: Process with pid 51985 signalled to die
RUN: Process with pid 51985 forced to die with SIGKILL
TESTDONE: 1 tests were considered during 1 seconds.
TESTDONE: 0 tests out of 1 reported OK: 0%

TESTFAIL: These test cases failed: 3028 
```

Just a note as the executable path might look weird.
I compiled curl as wrote a couple posts up. I'm running the test from within the `<git clone>/build/tests` folder. I verified that with the command i'm using (`PATH=~/GitProjects/curl/build/src:$PATH srcdir=../../tests /usr/bin/perl -I../../tests ../../tests/runtests.pl -v 3028`) the curl executable is indeed the curl i build in that tree.

</details>

<details>
<summary><b>中文翻译</b></summary>

`ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m/3028` 也是有效的 ipfs。我刚刚尝试了你的建议，但似乎并没有影响结果。

````
❯ PATH=~/GitProjects/curl/build/src:$PATH srcdir=../../tests /usr/bin/perl -I../../tests ../../tests/runtests.pl -v 3028
CMD (0): ../src/curl --version 1>log/curlverout.log 2>log/curlvererr.log
*********系统特点******** 
* 卷曲 7.86.0-DEV (x86_64-pc-linux-gnu) 
* libcurl/7.86.0-DEV OpenSSL/1.1.1q zlib/1.2.13 brotli/1.0.9 zstd/1.5.2 libidn2/2.3.3 libpsl/0.21.1 (+libidn2/2.3.0) nghttp2/1.50.0 librtmp/2.3
* 功能： alt-svc AsynchDNS brotli HSTS HTTP2 HTTPS 代理 IDN IPv6 Largefile libz NTLM NTLM_WB PSL SSL 线程安全 TLS-SRP UnixSockets zstd
* 禁用： 
* 主持人：newphobos
* 系统：Linux newphobos 6.0.2-arch1-1 #1 SMP PREEMPT_DYNAMIC 2022 年 10 月 15 日星期六 14:00:49 +0000 x86_64 GNU/Linux
* 操作系统：Linux
* 服务器：HTTP-IPv6 HTTP-unix FTP-IPv6 
* 环境： 
* 种子：204287
* Unix 套接字路径：
* HTTP-Unix:http51932.sock
* Socks-Unix:/home/mark/GitProjects/curl/build/tests/socks51932.sock
********************************************** 
已禁用：测试 323
已禁用：测试 594
已禁用：测试 836
已禁用：测试 882
禁用：测试 938
已禁用：测试 1182
已禁用：测试 1184
已禁用：测试 1209
已禁用：测试 1211
已禁用：测试 1307
已禁用：测试 1316
禁用：测试 1510
已禁用：测试 1512
已禁用：测试 1801
已禁用：测试 2086
已禁用：测试 2043
开始新：perl -I ../../tests ../../tests/httpserver.pl --pidfile“.http_server.pid”--logfile“log/http_server.log”--portfile .http_server.port --ipv4 --port 0 --srcdir“../../tests/data/..”
运行：../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:35385/verifiedserver" 2>log/http_verify.log
CMD (0): ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:35385/verifiedserver" 2>log/http_verify.log
RUN：HTTP 服务器位于 PID 51985 端口 35385
* pid http => 51985 51985
]est 3028...[从 IPFS 获取内容
 >log/stdout3028 2>log/stderr3028.out --include --trace-ascii log/trace3028 --trace-time ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m/3028 --ipfs-gateway http://127.0.0.1:35385
CMD（256）：../src/curl --output log/curl3028.out --include --trace-ascii log/trace3028 --trace-time ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m/3028 --ipfs-gateway http://127.0.0。 >日志/stdout3028 2>日志/stderr3028

 3028：协议失败！
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1

 - 中止测试
* 杀死 http => 51985 的 pid
RUN：pid 51985 的进程发出死亡信号
RUN: pid 51985 的进程被 SIGKILL 强制终止
TESTDONE：1 秒内考虑了 1 项测试。
已测试：1 次测试中有 0 次报告正常：0%

TESTFAIL：这些测试用例失败：3028 
````

请注意，可执行路径可能看起来很奇怪。
我编译了curl，就像写了几篇文章一样。我正在 `<git clone>/build/tests` 文件夹中运行测试。我用我正在使用的命令（`PATH=~/GitProjects/curl/build/src:$PATH srcdir=../../tests /usr/bin/perl -I../../tests ../../tests/runtests.pl -v 3028`）验证了curl可执行文件确实是我在该树中构建的curl。

</details>

---
#### #150 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1287450067
- **发布时间:** 2022-10-21T21:25:23Z

<details open>
<summary><b>英文原文</b></summary>

~~~
$ ./runtests.pl 3028
...
test 3028...[Get content from IPFS]

 3028: protocol FAILED!
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1

 - abort tests
TESTDONE: 1 tests were considered during 2 seconds.
TESTDONE: 0 tests out of 1 reported OK: 0%

TESTFAIL: These test cases failed: 3028 

$ cat log/stderr3028 
curl: --ipfs-gateway argument results in malformed URL. Visit https://curl.se/docs/ipfs.html#Malformed-gateway-URL for more information for more information
curl: try 'curl --help' or 'curl --manual' for more information
curl: (1) Protocol "ipfs" not supported or disabled in libcurl

$ cat log/commands.log 
/usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --output log/curl3028.out  --include --trace-ascii log/trace3028 --trace-time --ipfs-gateway 127.0.0.1:44915 ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m >log/stdout3028 2>log/stderr3028
~~~
.... and if you want to single-step through the code, runtests' `-g` option is there.

</details>

<details>
<summary><b>中文翻译</b></summary>

~~~
$ ./runtests.pl 3028
...
测试3028...[从IPFS获取内容]

 3028：协议失败！
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1

 - 中止测试
TESTDONE：2 秒内考虑了 1 项测试。
已测试：1 次测试中有 0 次报告正常：0%

TESTFAIL：这些测试用例失败：3028 

$ 猫日志/stderr3028 
curl: --ipfs-gateway 参数导致 URL 格式错误。访问 https://curl.se/docs/ipfs.html#Malformed-gateway-URL 了解更多信息
卷曲：尝试“curl --help”或“curl --manual”以获取更多信息
curl：(1) libcurl 中不支持或禁用协议“ipfs”

$ 猫日志/commands.log 
/usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --output log/curl3028.out --include --trace-ascii log/trace3028 --trace-time --ipfs-gateway 127.0.0.1:44915 ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m >log/stdout3028 2>log/stderr3028
~~~
....如果您想单步执行代码，可以使用 runtests 的 `-g` 选项。

</details>

---
#### #151 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1317163109
- **发布时间:** 2022-11-16T15:03:32Z

<details open>
<summary><b>英文原文</b></summary>

> I keep getting failures that don't want to go "green" with make test. Like every single test.

Maybe show us what you've tried to so far?

> I'm assuming this is an arch thing + curl specifics that make it not like the testsuite.

I doubt that very much. The test suite is highly portable and lots of people using arch have run it many times as well.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 我不断遇到失败，这些失败不想通过 make test 变得“绿色”。就像每一次测试一样。

也许可以告诉我们您到目前为止已经尝试过什么？

> 我假设这是一个拱门+curl 细节，使其不像测试套件。

我对此非常怀疑。该测试套件具有高度可移植性，许多使用 arch 的人也运行过它很多次。

</details>

---
#### #152 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318407086
- **发布时间:** 2022-11-17T10:18:41Z

<details open>
<summary><b>英文原文</b></summary>

You refer to problems but you do not clearly specify what they are so its hard to understand how we can help.

What happens when you run `make test` ?

</details>

<details>
<summary><b>中文翻译</b></summary>

您提到了问题，但没有明确说明问题是什么，因此很难理解我们如何提供帮助。

当你运行“make test”时会发生什么？

</details>

---
#### #153 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318572406
- **发布时间:** 2022-11-17T12:34:31Z

<details open>
<summary><b>英文原文</b></summary>

This is btw what valgrind shows me for test 772, when I have your commits rebased on master:
~~~
==3474223== 21 bytes in 1 blocks are definitely lost in loss record 1 of 2
==3474223==    at 0x48407B4: malloc (vg_replace_malloc.c:381)
==3474223==    by 0x1756EF: curl_dbg_malloc (memdebug.c:146)
==3474223==    by 0x193BEF: Curl_memdup (strdup.c:93)
==3474223==    by 0x1A4581: curl_url_get (urlapi.c:1580)
==3474223==    by 0x159233: ipfs_url_rewrite (tool_operate.c:832)
==3474223==    by 0x159392: url_proto (tool_operate.c:877)
==3474223==    by 0x15AC7B: single_transfer (tool_operate.c:1438)
==3474223==    by 0x160CD0: transfer_per_config (tool_operate.c:2760)
==3474223==    by 0x160D18: create_transfer (tool_operate.c:2776)
==3474223==    by 0x160761: serial_transfers (tool_operate.c:2587)
==3474223==    by 0x160DC2: run_all_transfers (tool_operate.c:2801)
==3474223==    by 0x161138: operate (tool_operate.c:2913)
==3474223==    by 0x157469: main (tool_main.c:284)
==3474223== 
==3474223== 30 bytes in 1 blocks are definitely lost in loss record 2 of 2
==3474223==    at 0x48407B4: malloc (vg_replace_malloc.c:381)
==3474223==    by 0x1756EF: curl_dbg_malloc (memdebug.c:146)
==3474223==    by 0x175934: curl_dbg_strdup (memdebug.c:200)
==3474223==    by 0x1679B2: glob_next_url (tool_urlglob.c:606)
==3474223==    by 0x15A1DF: single_transfer (tool_operate.c:1204)
==3474223==    by 0x160CD0: transfer_per_config (tool_operate.c:2760)
==3474223==    by 0x160D18: create_transfer (tool_operate.c:2776)
==3474223==    by 0x160761: serial_transfers (tool_operate.c:2587)
==3474223==    by 0x160DC2: run_all_transfers (tool_operate.c:2801)
==3474223==    by 0x161138: operate (tool_operate.c:2913)
==3474223==    by 0x157469: main (tool_main.c:284)
==3474223==

</details>

<details>
<summary><b>中文翻译</b></summary>

顺便说一句，这是 valgrind 在测试 772 中向我展示的内容，当我将您的提交重新基于 master 时：
~~~
==3474223== 1个块中的21个字节肯定在丢失记录1 of 2中丢失
==3474223==位于0x48407B4：malloc（vg_replace_malloc.c：381）
==3474223==由0x1756EF：curl_dbg_malloc（memdebug.c：146）
==3474223==由0x193BEF：Curl_memdup（strdup.c：93）
==3474223==由0x1A4581：curl_url_get（urlapi.c：1580）
==3474223==由0x159233：ipfs_url_rewrite（tool_operate.c：832）
==3474223==由0x159392：url_proto（tool_operate.c：877）
==3474223==由0x15AC7B：single_transfer（tool_operate.c：1438）
==3474223==通过0x160CD0：transfer_per_config（tool_operate.c：2760）
==3474223==由0x160D18：create_transfer（tool_operate.c：2776）
==3474223==由0x160761：serial_transfers（tool_operate.c：2587）
==3474223==由0x160DC2：run_all_transfers（tool_operate.c：2801）
==3474223== by 0x161138：操作（tool_operate.c:2913）
==3474223==由0x157469：主要（tool_main.c：284）
==3474223== 
==3474223== 1个块中的30个字节肯定在丢失记录2 of 2中丢失
==3474223==位于0x48407B4：malloc（vg_replace_malloc.c：381）
==3474223==由0x1756EF：curl_dbg_malloc（memdebug.c：146）
==3474223==由0x175934：curl_dbg_strdup（memdebug.c：200）
==3474223==由0x1679B2：glob_next_url（tool_urlglob.c：606）
==3474223==由0x15A1DF：single_transfer（tool_operate.c：1204）
==3474223==通过0x160CD0：transfer_per_config（tool_operate.c：2760）
==3474223==由0x160D18：create_transfer（tool_operate.c：2776）
==3474223==由0x160761：serial_transfers（tool_operate.c：2587）
==3474223==由0x160DC2：run_all_transfers（tool_operate.c：2801）
==3474223== by 0x161138：操作（tool_operate.c:2913）
==3474223==由0x157469：主要（tool_main.c：284）
==3474223==

</details>

---
#### #154 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318617347
- **发布时间:** 2022-11-17T13:14:09Z

<details open>
<summary><b>英文原文</b></summary>

> What happens if you run curl regularly with it? valgrind [newly built curl] http://neverssl.com ? If that fails, then something is bad with your valgrind installation. If it doesn't fail, what makes test 1 fail?

That works just fine.
[valgrind_curl.txt](https://github.com/curl/curl/files/10031805/valgrind_curl.txt)

Running the test suite with valgrind "somewhere" triggers all the tests to fail. 
Running just curl or just any application with valgrind is no problem. It's curl + test suite + valgrind that is.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 如果你经常用它运行curl 会发生什么？ valgrind [新建的curl] http://neverssl.com ？如果失败，则说明您的 valgrind 安装有问题。如果没有失败，那么是什么导致测试 1 失败呢？

效果很好。
[valgrind_curl.txt](https://github.com/curl/curl/files/10031805/valgrind_curl.txt)

在“某处”使用 valgrind 运行测试套件会触发所有测试失败。 
使用 valgrind 运行curl 或任何应用程序是没有问题的。这就是curl + 测试套件+ valgrind。

</details>

---
#### #155 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318628860
- **发布时间:** 2022-11-17T13:22:07Z

<details open>
<summary><b>英文原文</b></summary>

> Many people over a long time and many CI jobs run the tests with valgrind fine. I would urge you to debug your valgrind setup/situation.

> So start with test 1. Why does it fail with valgrind?

As i said [before](https://github.com/curl/curl/pull/8805#issuecomment-1318364145), I've wasted too much time on this and got nowhere.
I've already verified that valgrind on it's own (and the debug symbols) work just fine as-is.
I'm not going to debug this further on my own without help.

I do feel like we're going in circles now. We've been at this point before which is where you asked me to provide the details of how i run things. I did (again [here](https://github.com/curl/curl/pull/8805#issuecomment-1318364145) and as a followup [here](https://github.com/curl/curl/pull/8805#issuecomment-1318467535)). 

I'm fine trying things out **with help**. I'm not "just going to debug it" and waste another week getting nowhere.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 许多人在很长一段时间内和许多 CI 工作都使用 valgrind 很好地运行测试。我强烈建议您调试您的 valgrind 设置/情况。

> 那么从测试 1 开始。为什么 valgrind 会失败？

正如我之前所说（https://github.com/curl/curl/pull/8805#issuecomment-1318364145），我在这上面浪费了太多时间却一无所获。
我已经验证了 valgrind 本身（和调试符号）可以正常工作。
如果没有帮助，我不会自己进一步调试。

我确实觉得我们现在正在兜圈子。我们之前已经经历过这一点，您要求我提供我如何运行事物的详细信息。我再次这样做了（[此处]（https://github.com/curl/curl/pull/8805#issuecomment-1318364145）并作为后续[此处]（https://github.com/curl/curl/pull/8805#issuecomment-1318467535））。 

我很乐意在**的帮助下**尝试一些事情。我不会“只是去调试它”，然后再浪费一个星期却一事无成。

</details>

---
#### #156 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318666611
- **发布时间:** 2022-11-17T13:49:16Z

<details open>
<summary><b>英文原文</b></summary>

In case you didn't notice: this is help. Show us the full output of this:

~~~
cd tests
./runtests.pl -d -v -p 1
~~~

</details>

<details>
<summary><b>中文翻译</b></summary>

如果您没有注意到：这是帮助。向我们展示完整的输出：

~~~
光盘测试
./runtests.pl -d -v -p 1
~~~

</details>

---
#### #157 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318807623
- **发布时间:** 2022-11-17T15:30:20Z

<details open>
<summary><b>英文原文</b></summary>

If it works, then how do you explain the huge error blob it shows when you run the curl test suite? It's hardly something curl adds in there.

Maybe it helps if you try running the exact command line used there, maybe just edited to use a URL that works outside of the tests:

 /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out  --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >log/stdout1 2>log/stderr1

</details>

<details>
<summary><b>中文翻译</b></summary>

如果它有效，那么您如何解释运行curl测试套件时显示的巨大错误斑点？这几乎不是curl 添加的东西。

如果您尝试运行那里使用的确切命令行，可能会有所帮助，也许只是编辑为使用在测试之外工作的 URL：

 /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >日志/stdout1 2>日志/stderr1

</details>

---
#### #158 — @jzakrzewski ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318917091
- **发布时间:** 2022-11-17T16:47:40Z

<details open>
<summary><b>英文原文</b></summary>

Reading all of that and the linked arch forum thread - maybe this is your problem?
https://github.com/curl/curl/blob/0fef73ea4ac850304766be42383ed22fa7da6363/tests/runtests.pl#L438

</details>

<details>
<summary><b>中文翻译</b></summary>

阅读所有这些内容以及链接的拱门论坛主题 - 也许这是您的问题？
https://github.com/curl/curl/blob/0fef73ea4ac850304766be42383ed22fa7da6363/tests/runtests.pl#L438

</details>

---
#### #159 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318926153
- **发布时间:** 2022-11-17T16:54:23Z

<details open>
<summary><b>英文原文</b></summary>

> Reading all of that and the linked arch forum thread - maybe this is your problem?
> 
> https://github.com/curl/curl/blob/0fef73ea4ac850304766be42383ed22fa7da6363/tests/runtests.pl#L438

Nicely found!!!
Now i'm curious why i haven't had the bright thought of looking at the source of `runtests.pl`.

@bagder ... soo.... ehhh? :)
Not Arch, eh, hehe

</details>

<details>
<summary><b>中文翻译</b></summary>

> 阅读所有内容以及链接的拱门论坛主题 - 也许这是您的问题？
> 
> https://github.com/curl/curl/blob/0fef73ea4ac850304766be42383ed22fa7da6363/tests/runtests.pl#L438

很好找到了！！！
现在我很好奇为什么我没有想到查看“runtests.pl”的来源。

@bagder ... soo .... 呃？ :)
不是Arch，呃，呵呵

</details>

---
#### #160 — @monnerat ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1320059986
- **发布时间:** 2022-11-18T14:21:53Z

<details open>
<summary><b>英文原文</b></summary>

If that can help:
debuginfod data is dowloaded using the curl API. Can we be sure in our test context that the libray used for that is the stock library, not the target one ?

</details>

<details>
<summary><b>中文翻译</b></summary>

如果这可以帮助：
debuginfod 数据是使用curl API 下载的。我们能否在测试上下文中确定用于该目的的库是库存库，而不是目标库？

</details>

---
#### #161 — @markg85

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1369272592
- **发布时间:** 2023-01-02T23:38:53Z

<details open>
<summary><b>英文原文</b></summary>

It's in the git repo now. test 722.
Any clue?

</details>

<details>
<summary><b>中文翻译</b></summary>

它现在在 git 仓库中。测试722。
有什么线索吗？

</details>

---
#### #162 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1369645071
- **发布时间:** 2023-01-03T11:10:35Z

<details open>
<summary><b>英文原文</b></summary>

Fix:
~~~diff
diff --git a/tests/data/test722 b/tests/data/test722
index f74753c89..5a581b19d 100644
--- a/tests/data/test722
+++ b/tests/data/test722
@@ -39,11 +39,11 @@ IPFS
 </client>
 
 #
 # Verify data after the test has been "shot"
 <verify>
-<protocol>
+<protocol crlf="yes">
 GET /ipfs/hello HTTP/1.1
 Host: %HOSTIP:%HTTPPORT
 User-Agent: curl/%VERSION
 Accept: */*

</details>

<details>
<summary><b>中文翻译</b></summary>

修复：
~~~差异
diff --git a/测试/数据/test722 b/测试/数据/test722
索引 f74753c89..5a581b19d 100644
---a/测试/数据/test722
+++ b/测试/数据/test722
@@ -39,11 +39,11 @@ IPFS
 </客户端>
 
 #
 # 测试“射击”后验证数据
 <验证>
-<协议>
+<协议 crlf="是">
 获取 /ipfs/hello HTTP/1.1
 主机：%HOSTIP:%HTTPPORT
 用户代理：curl/%VERSION
 接受：*/*

</details>

---
#### #163 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1369683720
- **发布时间:** 2023-01-03T11:54:58Z

<details open>
<summary><b>英文原文</b></summary>

It told me to my face:
~~~
$ cd tests
$ ./runtests.pl 722
...
 722: protocol FAILED:
--- log/check-expected  2023-01-03 12:50:09.681074986 +0100
+++ log/check-generated 2023-01-03 12:50:09.681074986 +0100
@@ -1,5 +1,5 @@
-GET /ipfs/hello HTTP/1.1[LF]
-Host: 127.0.0.1:41649[LF]
-User-Agent: curl/7.87.1-DEV[LF]
-Accept: */*[LF]
-[LF]
+GET /ipfs/hello HTTP/1.1[CR][LF]
+Host: 127.0.0.1:41649[CR][LF]
+User-Agent: curl/7.87.1-DEV[CR][LF]
+Accept: */*[CR][LF]
+[CR][LF]

 - abort tests
~~~

This told me that the **protocol** check failed, and then it shows a diff between what was expected and what was received. They are identical except for the line endings. The `[LF]` and `[CR][LF]` are convenience-markers the test tool outputs. They are actually the byte sequences `\n` and `\r\n`.

 Then I loaded the test case into my editor and saw that test 722 expects to the HTTP request and headers without CRLF and I know that is not how HTTP works, so I added the tag option for this and reran the test to verify.

Done! :tada:

</details>

<details>
<summary><b>中文翻译</b></summary>

它当面告诉我：
~~~
$ CD 测试
$ ./runtests.pl 722
...
 722：协议失败：
--- 日志/检查预期 2023-01-03 12:50:09.681074986 +0100
+++ 日志/检查生成 2023-01-03 12:50:09.681074986 +0100
@@ -1,5 +1,5 @@
-GET /ipfs/hello HTTP/1.1[LF]
-主机：127.0.0.1:41649[LF]
-用户代理：curl/7.87.1-DEV[LF]
-接受：*/*[LF]
-[低频]
+GET /ipfs/hello HTTP/1.1[CR][LF]
+主机：127.0.0.1:41649[CR][LF]
+用户代理：curl/7.87.1-DEV[CR][LF]
+接受：*/*[CR][LF]
+[CR][LF]

 - 中止测试
~~~

这告诉我**协议**检查失败，然后它显示了预期内容和收到内容之间的差异。除了行结尾之外，它们是相同的。 “[LF]”和“[CR][LF]”是测试工具输出的方便标记。它们实际上是字节序列“\n”和“\r\n”。

 然后我将测试用例加载到编辑器中，看到测试 722 期望 HTTP 请求和没有 CRLF 的标头，我知道这不是 HTTP 的工作方式，因此我为此添加了标记选项并重新运行测试以进行验证。

完毕！ ：田田：

</details>

---
#### #164 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1382544368
- **发布时间:** 2023-01-13T22:48:36Z

<details open>
<summary><b>英文原文</b></summary>

Thanks @markg85. I'm pretty happy with the powers our test suite provide us and yeah, it shows why having a set of tests for a new feature is so valuable.

</details>

<details>
<summary><b>中文翻译</b></summary>

谢谢@markg85。我对我们的测试套件为我们提供的功能感到非常满意，是的，它说明了为什么对新功能进行一组测试如此有价值。

</details>

---
#### #165 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1605820352
- **发布时间:** 2023-06-25T02:04:21Z

<details open>
<summary><b>英文原文</b></summary>

- Leaks are fixed. (hopefully all?)
- All testcases from a couple posts ago are added and passing.

All that's left now - finally? - is fixing whatever these ~120 or so build drones find for me to fix.

</details>

<details>
<summary><b>中文翻译</b></summary>

- 泄漏已修复。 （希望全部？）
- 前几篇文章中的所有测试用例均已添加并通过。

现在剩下的一切——最后？ - 正在修复这些约 120 个左右的构建无人机找到的需要我修复的内容。

</details>

---
#### #166 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1674589614
- **发布时间:** 2023-08-11T11:20:57Z

<details open>
<summary><b>英文原文</b></summary>

Like this?
~~~diff
diff --git a/tests/data/test722 b/tests/data/test722
index 2fd32afb6..25fdbe161 100644
--- a/tests/data/test722
+++ b/tests/data/test722
@@ -39,11 +39,11 @@ IPFS
 </client>
 
 #
 # Verify data after the test has been "shot"
 <verify>
-<protocol>
+<protocol crlf="yes">
 GET /ipfs/QmV5JejrpgUxnkZeFZYMxVCqAbKy3KdPXWXyuEDiMNZwUx HTTP/1.1
 Host: %HOSTIP:%HTTPPORT
 User-Agent: curl/%VERSION
 Accept: */*
 
diff --git a/tests/data/test724 b/tests/data/test724
index 179869b16..be295ac46 100644
--- a/tests/data/test724
+++ b/tests/data/test724
@@ -45,11 +45,11 @@ http://%HOSTIP:%HTTPPORT/%TESTNUMBER
 </client>
 
 #
 # Verify data after the test has been "shot"
 <verify>
-<protocol>
+<protocol crlf="yes">
 GET /ipfs/QmV5JejrpgUxnkZeFZYMxVCqAbKy3KdPXWXyuEDiMNZwUx HTTP/1.1
 Host: %HOSTIP:%HTTPPORT
 User-Agent: curl/%VERSION
 Accept: */*

</details>

<details>
<summary><b>中文翻译</b></summary>

像这样？
~~~差异
diff --git a/测试/数据/test722 b/测试/数据/test722
索引 2fd32afb6..25fdbe161 100644
---a/测试/数据/test722
+++ b/测试/数据/test722
@@ -39,11 +39,11 @@ IPFS
 </客户端>
 
 #
 # 测试“射击”后验证数据
 <验证>
-<协议>
+<协议 crlf="是">
 获取 /ipfs/QmV5JejrpgUxnkZeFZYMxVCqAbKy3KdPXWXyuEDiMNZwUx HTTP/1.1
 主机：%HOSTIP:%HTTPPORT
 用户代理：curl/%VERSION
 接受：*/*
 
diff --git a/测试/数据/test724 b/测试/数据/test724
索引 179869b16..be295ac46 100644
---a/测试/数据/test724
+++ b/测试/数据/test724
@@ -45,11 +45,11 @@ http://%HOSTIP:%HTTPPORT/%TESTNUMBER
 </客户端>
 
 #
 # 测试“射击”后验证数据
 <验证>
-<协议>
+<协议 crlf="是">
 获取 /ipfs/QmV5JejrpgUxnkZeFZYMxVCqAbKy3KdPXWXyuEDiMNZwUx HTTP/1.1
 主机：%HOSTIP:%HTTPPORT
 用户代理：curl/%VERSION
 接受：*/*

</details>

---
#### #167 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1674611417
- **发布时间:** 2023-08-11T11:42:37Z

<details open>
<summary><b>英文原文</b></summary>

I've changed it to that now and it's running. I'm expecting it to fail on some nodes. If it doesn't then i don't understand why.

If i understood correctly then adding `crlf="yes"` just tells the test suite "interpret the response - which you define right there in the test data - as crlf".
In it's current form that file (and thus response too response) is:
```
❯ cat -e test722
<testcase>$
<info>$
<keywords>$
IPFS$
</keywords>$
</info>$
$
#$
# Server-side$
<reply>$
<data>$
HTTP/1.1 200 OK$
Date: Tue, 09 Nov 2010 14:49:00 GMT$
Server: test-server/fake$
Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT$
ETag: "21025-dc7-39462498"$
Accept-Ranges: bytes$
Content-Length: 21$
Connection: close$
Content-Type: text/plain$
Funny-head: yesyes$
$
Hello curl from IPFS$
</data>$
</reply>$
$
#$
# Client-side$
<client>$
<server>$
http$
</server>$
 <name>$
IPFS$
 </name>$
 <command>$
--ipfs-gateway http://%HOSTIP:%HTTPPORT/%TESTNUMBER ipfs://QmV5JejrpgUxnkZeFZYMxVCqAbKy3KdPXWXyuEDiMNZwUx$
</command>$
</client>$
$
#$
# Verify data after the test has been "shot"$
<verify>$
<protocol crlf="yes">$
GET /ipfs/QmV5JejrpgUxnkZeFZYMxVCqAbKy3KdPXWXyuEDiMNZwUx HTTP/1.1$
Host: %HOSTIP:%HTTPPORT$
User-Agent: curl/%VERSION$
Accept: */*$
$
</protocol>$
</verify>$
</testcase>$
```
Note the `$` at the end of each line, UNIX line endings.
Thus telling it `crlf="yes"` is weird to me as it's just not CRLF.

Again, converting the whole file to CRLF line endings **also** doesn't work.
The only thing that does work is **mixed** line endings where the protocol section is `CRLF` and the rest is unix. Look at test718 for example:
```
❯ cat -e test718
<testcase>$
<info>$
<keywords>$
HTTP$
HTTP GET$
HTTP CONNECT$
HTTP proxy$
proxytunnel$
HTTP proxy Digest auth$
</keywords>$
</info>$
$
# Server-side$
<reply>$
$
# this is returned first since we get no proxy-auth$
<connect>$
HTTP/1.1 407 Authorization Required to proxy me swsclose^M$
Proxy-Authenticate: Digest realm="weirdorealm", nonce="12345"^M$
^M$
</connect>$
$
<datacheck>$
HTTP/1.1 407 Authorization Required to proxy me swsclose^M$
Proxy-Authenticate: Digest realm="weirdorealm", nonce="12345"^M$
^M$
</datacheck>$
</reply>$
$
# Client-side$
<client>$
<server>$
http$
</server>$
<features>$
!SSPI$
crypto$
proxy$
</features>$
 <name>$
HTTP proxy CONNECT (no auth) with proxy returning 407 and closing$
 </name>$
 <command>$
http://test.remote.haxx.se.%TESTNUMBER:8990/path/%TESTNUMBER0002 --proxy http://%HOSTIP:%HTTPPORT --proxytunnel$
</command>$
</client>$
$
# Verify data after the test has been "shot"$
<verify>$
<protocol>$
CONNECT test.remote.haxx.se.%TESTNUMBER:8990 HTTP/1.1^M$
Host: test.remote.haxx.se.%TESTNUMBER:8990^M$
User-Agent: curl/%VERSION^M$
Proxy-Connection: Keep-Alive^M$
^M$
</protocol>$
<errorcode>$
56$
</errorcode>$
</verify>$
</testcase>$
```
Note the protocol section (along with datacheck and connect) is `^M$`, aka CRLF.

</details>

<details>
<summary><b>中文翻译</b></summary>

我现在已经将其更改为它并且正在运行。我预计它会在某些节点上失败。如果没有，那么我不明白为什么。

如果我理解正确，那么添加 `crlf="yes"` 只是告诉测试套件“解释响应 - 您在测试数据中定义的响应 - 作为 crlf”。
在当前的形式中，该文件（以及因此响应也是响应）是：
````
❯ cat -e test722
<测试用例>$
<信息>$
<关键字>$
IPFS$
</关键字>$
</信息>$
$
#$
# 服务器端$
<回复>$
<数据>$
HTTP/1.1 200 好$
日期：2010 年 11 月 9 日，星期二 14:49:00 GMT$
服务器：测试服务器/假$
最后修改时间：2000 年 6 月 13 日星期二 12:10:00 GMT$
ETag：“21025-dc7-39462498”$
接受范围：字节$
内容长度：21$
连接：关闭$
内容类型：文本/纯文本$
搞笑头：是的$
$
你好，来自 IPFS$ 的curl
</数据>$
</回复>$
$
#$
# 客户端$
<客户>$
<服务器>$
http$
</服务器>$
 <名称>$
IPFS$
 </名称>$
 <命令>$
--ipfs-gateway http://%HOSTIP:%HTTPPORT/%TESTNUMBER ipfs://QmV5JejrpgUxnkZeFZYMxVCqAbKy3KdPXWXyuEDiMNZwUx$
</命令>$
</客户>$
$
#$
# 测试“射击”后验证数据$
<验证>$
<协议 crlf="是">$
获取 /ipfs/QmV5JejrpgUxnkZeFZYMxVCqAbKy3KdPXWXyuEDiMNZwUx HTTP/1.1$
主机：%HOSTIP:%HTTPPORT$
用户代理：curl/%VERSION$
接受：*/*$
$
</协议>$
</验证>$
</测试用例>$
````
请注意每行末尾的“$”，UNIX 行结尾。
因此告诉它 `crlf="yes"` 对我来说很奇怪，因为它不是 CRLF。

同样，将整个文件转换为 CRLF 行结尾**也**不起作用。
唯一有效的是**混合**行结尾，其中协议部分是“CRLF”，其余部分是unix。以 test718 为例：
````
❯ cat -e test718
<测试用例>$
<信息>$
<关键字>$
HTTP$
HTTP 获取 $
HTTP 连接$
HTTP 代理$
代理隧道$
HTTP 代理摘要身份验证$
</关键字>$
</信息>$
$
# 服务器端$
<回复>$
$
# 这是首先返回的，因为我们没有得到 proxy-auth$
<连接>$
HTTP/1.1 407 需要授权才能代理我 swsclose^M$
代理验证：摘要领域 =“weirdorealm”，随机数 =“12345”^M$
^M$
</连接>$
$
<数据检查>$
HTTP/1.1 407 需要授权才能代理我 swsclose^M$
代理验证：摘要领域 =“weirdorealm”，随机数 =“12345”^M$
^M$
</数据检查>$
</回复>$
$
# 客户端$
<客户>$
<服务器>$
http$
</服务器>$
<功能>$
!SSPI$
加密$
代理$
</特征>$
 <名称>$
HTTP 代理 CONNECT（无身份验证），代理返回 407 并关闭$
 </名称>$
 <命令>$
http://test.remote.haxx.se.%TESTNUMBER:8990/path/%TESTNUMBER0002 --proxy http://%HOSTIP:%HTTPPORT --proxytunnel$
</命令>$
</客户>$
$
# 测试“射击”后验证数据$
<验证>$
<协议>$
连接 test.remote.haxx.se.%TESTNUMBER:8990 HTTP/1.1^M$
主机：test.remote.haxx.se.%TESTNUMBER:8990^M$
用户代理：curl/%VERSION^M$
代理连接：保持活动^M$
^M$
</协议>$
<错误代码>$
56$
</错误代码>$
</验证>$
</测试用例>$
````
请注意，协议部分（以及数据检查和连接）是“^M$”，又名 CRLF。

</details>

---
#### #168 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1674786699
- **发布时间:** 2023-08-11T13:20:44Z

<details open>
<summary><b>英文原文</b></summary>

And it has failed on a couple nodes (still running), as expected.
```
2023-08-11T11:41:17.2268915Z  722: data FAILED:
2023-08-11T11:41:17.2300477Z --- log/check-expected	2023-08-11 11:41:17.223047940 +0000
2023-08-11T11:41:17.2301125Z +++ log/check-generated	2023-08-11 11:41:17.223047940 +0000
2023-08-11T11:41:17.2301564Z @@ -1,12 +1,12 @@
2023-08-11T11:41:17.2301944Z -HTTP/1.1 200 OK[LF]
2023-08-11T11:41:17.2302405Z -Date: Tue, 09 Nov 2010 14:49:00 GMT[LF]
2023-08-11T11:41:17.2302866Z -Server: test-server/fake[LF]
2023-08-11T11:41:17.2303658Z -Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT[LF]
2023-08-11T11:41:17.2304671Z -ETag: "21025-dc7-39462498"[LF]
2023-08-11T11:41:17.2305135Z -Accept-Ranges: bytes[LF]
2023-08-11T11:41:17.2305568Z -Content-Length: 21[LF]
2023-08-11T11:41:17.2305948Z -Connection: close[LF]
2023-08-11T11:41:17.2306356Z -Content-Type: text/plain[LF]
2023-08-11T11:41:17.2306764Z -Funny-head: yesyes[LF]
2023-08-11T11:41:17.2307214Z -[LF]
2023-08-11T11:41:17.2307540Z +HTTP/1.1 200 OK[CR][LF]
2023-08-11T11:41:17.2307889Z +Date: Tue, 09 Nov 2010 14:49:00 GMT[CR][LF]
2023-08-11T11:41:17.2308310Z +Server: test-server/fake[CR][LF]
2023-08-11T11:41:17.2309072Z +Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT[CR][LF]
2023-08-11T11:41:17.2309618Z +ETag: "21025-dc7-39462498"[CR][LF]
2023-08-11T11:41:17.2310029Z +Accept-Ranges: bytes[CR][LF]
2023-08-11T11:41:17.2310427Z +Content-Length: 21[CR][LF]
2023-08-11T11:41:17.2310787Z +Connection: close[CR][LF]
2023-08-11T11:41:17.2311195Z +Content-Type: text/plain[CR][LF]
2023-08-11T11:41:17.2311608Z +Funny-head: yesyes[CR][LF]
2023-08-11T11:41:17.2311927Z +[CR][LF]
```

</details>

<details>
<summary><b>中文翻译</b></summary>

正如预期的那样，它在几个节点（仍在运行）上失败了。
````
2023-08-11T11：41：17.2268915Z 722：数据失败：
2023-08-11T11:41:17.2300477Z --- 记录/检查预计 2023-08-11 11:41:17.223047940 +0000
2023-08-11T11:41:17.2301125Z +++ 日志/检查生成 2023-08-11 11:41:17.223047940 +0000
2023-08-11T11:41:17.2301564Z @@ -1,12 +1,12 @@
2023-08-11T11:41:17.2301944Z-HTTP/1.1 200 确定[LF]
2023-08-11T11:41:17.2302405Z -日期：2010 年 11 月 9 日星期二 14:49:00 GMT[LF]
2023-08-11T11:41:17.2302866Z -服务器：测试服务器/假[LF]
2023-08-11T11:41:17.2303658Z -最后修改时间：2000 年 6 月 13 日星期二 12:10:00 GMT[LF]
2023-08-11T11：41：17.2304671Z -ETag：“21025-dc7-39462498”[LF]
2023-08-11T11：41：17.2305135Z-接受范围：字节[LF]
2023-08-11T11:41:17.2305568Z-内容长度：21[LF]
2023-08-11T11:41:17.2305948Z -连接：关闭[LF]
2023-08-11T11:41:17.2306356Z -内容类型：文本/纯文本[LF]
2023-08-11T11:41:17.2306764Z -Funny-head: yesyes[LF]
2023-08-11T11:41:17.2307214Z-[LF]
2023-08-11T11:41:17.2307540Z +HTTP/1.1 200 确定[CR][LF]
2023-08-11T11:41:17.2307889Z +日期：2010 年 11 月 9 日星期二 14:49:00 GMT[CR][LF]
2023-08-11T11:41:17.2308310Z +服务器：测试服务器/假[CR][LF]
2023-08-11T11:41:17.2309072Z +最后修改时间：2000 年 6 月 13 日星期二 12:10:00 GMT[CR][LF]
2023-08-11T11:41:17.2309618Z +ETag:“21025-dc7-39462498”[CR][LF]
2023-08-11T11:41:17.2310029Z +接受范围：字节[CR][LF]
2023-08-11T11:41:17.2310427Z +内容长度：21[CR][LF]
2023-08-11T11:41:17.2310787Z +连接：关闭[CR][LF]
2023-08-11T11:41:17.2311195Z +内容类型：文本/纯文本[CR][LF]
2023-08-11T11:41:17.2311608Z +搞笑头：yesyes[CR][LF]
2023-08-11T11:41:17.2311927Z +[CR][LF]
````

</details>

---
#### #169 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1679556953
- **发布时间:** 2023-08-15T20:23:04Z

<details open>
<summary><b>英文原文</b></summary>

@bagder Could we pick up the pace in reply/response? I'd love to have this merged this month! I promise within 24h responses :)

Questions:

1. As you can see with the above and the failed test cases. The only way to make this pass is mixed line endings. How do i fix this in a proper way? (mixed line endings doesn't feel proper).
2. Spellcheck now fails on some IPFS terminology that was fixed in the past but now apparently breaks again. How do i fix that this time around? For example, I added `bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi` to the words list but even that doesn't work.

Any other open issues besides these two?

</details>

<details>
<summary><b>中文翻译</b></summary>

@bagder 我们可以加快回复/响应的步伐吗？我很想在这个月将其合并！我保证 24 小时内回复:)

问题：

1. 正如您在上面和失败的测试用例中看到的。完成此传递的唯一方法是混合行结尾。我该如何以正确的方式解决这个问题？ （混合行结尾感觉不合适）。
2. 一些 IPFS 术语的拼写检查现在失败了，这些术语过去已修复，但现在显然再次中断。这次我该如何解决这个问题？例如，我将 `bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi` 添加到单词列表中，但即使这样也不起作用。

除了这两个问题之外，还有其他未解决的问题吗？

</details>

---
#### #170 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1680192414
- **发布时间:** 2023-08-16T08:35:10Z

<details open>
<summary><b>英文原文</b></summary>

> You're free to do this however fast you want.

I'm dependent on you in this case. The breaking test cases w.r.t. line endings for example. I can't fix them without your input.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 您可以随意执行此操作，无论速度有多快。

在这种情况下我依赖你。破坏测试用例 w.r.t.例如行结尾。如果没有您的意见，我无法修复它们。

</details>

---
#### #171 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1684121011
- **发布时间:** 2023-08-18T15:58:42Z

<details open>
<summary><b>英文原文</b></summary>

After spending many hours on the damned line endings again, I just **cannot** fix the cases where tests 722 and 724 fail (like https://github.com/curl/curl/actions/runs/5904391835/job/16016374849?pr=8805).

I tried many different editors to make this (flawed by default!) mixed line ending file possible. But none seem to be able to do this. Not even VI/VIM.
I propose to change runtest to gracefully handle this instead.

</details>

<details>
<summary><b>中文翻译</b></summary>

在再次花了很多时间在该死的行结尾之后，我只是 **无法** 修复测试 722 和 724 失败的情况（例如 https://github.com/curl/curl/actions/runs/5904391835/job/16016374849?pr=8805）。

我尝试了许多不同的编辑器来使这个（默认情况下有缺陷！）混合行结束文件成为可能。但似乎没有人能够做到这一点。甚至 VI/VIM 也没有。
我建议更改 runtest 以优雅地处理此问题。

</details>

---
#### #172 — @dfandrich ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1688727924
- **发布时间:** 2023-08-22T18:40:53Z

<details open>
<summary><b>英文原文</b></summary>

Test 1056 is known to fail on many Appveyor builds, but the failure is normally marked to be hidden. Test 2600 is known to be flaky, but commit 86274163 was just submitted yesterday to fix that.

Here's a [summary](https://htmlpreview.github.io/?https://gist.githubusercontent.com/dfandrich/59469e98ead6d538443a47d1c6f3428f/raw/f54765acf770f8f12618e644c4ecf09c3f3f9a36/pr8805-analysis.html) of the latest PR generated with an experimental tool I wrote. The first of the two status columns shows the current status of tests on master, the second one shows results of your PR. That shows that the *autotools, msys2, Debug, no SSL* test is already failing in builds on master, so it can be ignored. The *CMake, VS2010, Debug x64, no SSL, Static* build isn't showing in my summary; I'll have to figure out why. But, it's test 2600 so likely to be a known failure of that (now formerly?) flaky test. The FreeBSD failures are unrelated.

I don't see anything else other than the Hyper failures you've already identified. Those might be trickier than the others if Hyper is involved since it short-circuits many of the normal code paths in curl.

</details>

<details>
<summary><b>中文翻译</b></summary>

已知测试 1056 在许多 Appveyor 版本上都会失败，但该失败通常被标记为隐藏。已知测试 2600 不稳定，但昨天刚刚提交了提交 86274163 来修复该问题。

这是一个[摘要](https://htmlpreview.github.io/?https://gist.githubusercontent.com/dfandrich/59469e98ead6d538443a47d1c6f3428f/raw/f54765acf770f8f12618e644c4ecf09c3f3f9a36/pr8805-analysis.html)使用我编写的实验工具生成的最新 PR。两个状态列中的第一个显示 master 上测试的当前状态，第二个显示 PR 的结果。这表明 *autotools、msys2、Debug、no SSL* 测试在 master 上的构建中已经失败，因此可以忽略它。 *CMake、VS2010、调试 x64、无 SSL、静态* 构建未显示在我的摘要中；我得找出原因。但是，测试 2600 很可能是该（现在以前？）不稳定测试的已知失败。 FreeBSD 的故障与此无关。

除了您已经确定的 Hyper 故障之外，我没有看到任何其他内容。如果涉及到 Hyper，这些可能会比其他更棘手，因为它会短路curl 中的许多正常代码路径。

</details>


### 📝 Documentation

*17 条评论*

---
#### #173 — @sonatype-lift[bot] ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 731
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866365037
- **发布时间:** 2022-05-05T22:41:22Z

<details open>
<summary><b>英文原文</b></summary>

*RESOURCE_LEAK:*  resource of type `_IO_FILE` acquired to `return` by call to `fopen()` at line 685, column 18 is not released after line 690, column 7.

(at-me [in a reply](https://help.sonatype.com/lift/talking-to-lift) with `help` or `ignore`)

---

Was this a good recommendation?
[ [🙁 Not relevant](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=1) ] - [ [😕 Won't fix](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=2) ] - [ [😑 Not critical, will fix](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=3) ] - [ [🙂 Critical, will fix](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=4) ] - [ [😊 Critical, fixing now](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=5) ]

</details>

<details>
<summary><b>中文翻译</b></summary>

*RESOURCE_LEAK:* 通过在第 685 行第 18 列调用“fopen()”获取“return”类型的“_IO_FILE”资源，在第 690 行第 7 列之后不会释放。

（at-me [回复](https://help.sonatype.com/lift/talking-to-lift) 带有“help”或“ignore”）

---

这是一个好的建议吗？
[[🙁 不相关](https://www.sonatype.com/lift-comment- rating?comment=204943970&lift_comment_ rating=1) ] - [[😕 不会修复](https://www.sonatype.com/lift-comment- rating?comment=204943970&lift_comment_ rating=2) ] - [[😑 不重要，将修复](https://www.sonatype.com/lift-comment- rating?comment=204943970&lift_comment_ rating=3) ] - [ [🙂 严重，将修复](https://www.sonatype.com/lift-comment- rating?comment=204943970&lift_comment_ rating=4) ] - [[😊 严重，修复现在](https://www.sonatype.com/lift-comment- rating?comment=204943970&lift_comment_ rating=5) ]

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,105 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      return NULL;
```

</details>

---
#### #174 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_getparam.c`
- **行:** 916
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985665772
- **发布时间:** 2022-10-03T11:13:55Z

<details open>
<summary><b>英文原文</b></summary>

Note to self.. ;)
Fix the comment.

</details>

<details>
<summary><b>中文翻译</b></summary>

自我注意..;)
修复评论。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -912,6 +913,10 @@ ParameterError getparameter(const char *flag, /* f or -long-flag */
           return PARAM_BAD_NUMERIC;
         break;
 
+      case 'S': /* doh-url */
```

</details>

---
#### #175 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 27
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985680831
- **发布时间:** 2022-10-03T11:33:30Z

<details open>
<summary><b>英文原文</b></summary>

Very good point! Fixed in next push (also refers to https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless)

</details>

<details>
<summary><b>中文翻译</b></summary>

非常好的一点！在下一次推送中修复（另请参阅https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless）

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,26 @@
+c: Copyright (C) 2022, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 7.87.0
+See-also: help manual
+Category: ipfs
+Example: --ipfs-gateway $URL ipfs://
+---
+Specifies which gateway to use for resolving ipfs:// and ipns://.
+Not specifying this argument will let cURL try to automatically
+find a local gateway in your homefolder in ~/.ipfs/gateway.
+
+If you run a local IPFS node, this gateway is by default
+available under http://localhost:8080. A full example URL would
+look like:
+curl --ipfs-gateway http://localhost:8080 ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+
+You can also specify publicly available gateways. One such
+gateway is https://ipfs.io. A full example url would look like:
+curl --ipfs-gateway https://ipfs.io ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+
+There are many public IPFS gateways. As a starting point to find
+one that works for your case, consult this page:
+https://ipfs.github.io/public-gateway-checker/
```

</details>

---
#### #176 — @lidel ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 4
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r986831220
- **发布时间:** 2022-10-04T12:56:25Z

<details open>
<summary><b>英文原文</b></summary>

This intro could benefit from additional references to docs:

```suggestion
In IPFS there are two protocols. [IPFS](https://docs.ipfs.tech/concepts/what-is-ipfs/) (immutable data) and [IPNS](https://docs.ipfs.tech/concepts/ipns/) (mutable pointers to immutable data). Their workings are explained in detail [here](https://docs.ipfs.tech/concepts/). The ideal way to access data on the IPFS network is trough those protocols, ensuring the address is not tied to a specific location (HTTP server). For example,  the Big Buck Bunny video can be found by its content-addressing identifier ([CID](https://docs.ipfs.tech/concepts/glossary/#cid)) : `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
```

</details>

<details>
<summary><b>中文翻译</b></summary>

本介绍可以受益于对文档的其他参考：

``建议
IPFS 有两种协议。 [IPFS](https://docs.ipfs.tech/concepts/what-is-ipfs/)（不可变数据）和[IPNS](https://docs.ipfs.tech/concepts/ipns/)（指向不可变数据的可变指针）。 [此处](https://docs.ipfs.tech/concepts/) 详细解释了它们的工作原理。访问 IPFS 网络上的数据的理想方式是通过这些协议，确保地址不绑定到特定位置（HTTP 服务器）。例如，Big Buck Bunny 视频可以通过其内容寻址标识符 ([CID](https://docs.ipfs.tech/concepts/glossary/#cid)) 找到：`ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
````

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
+
+In IPFS there are two protocols. IPFS and IPNS (their workings are explained in detail [here](https://docs.ipfs.tech/concepts/)). The ideal way to access data on the IPFS network is trough those protocols. For example to access the Big Buck Bunny video the ideal way to access it is like: `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
```

</details>

---
#### #177 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 7
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r992278233
- **发布时间:** 2022-10-11T12:44:14Z

<details open>
<summary><b>英文原文</b></summary>

What do you mean with it makes no sense? This is documentation. We help users by mentioning and referring to other options that the user *might* also (or sometimes rather) want to take a look at when they read about this option. This helps users find what they look for. We want to help our users.

Sure, it's sometimes hard to imagine what the best reference is, but saying that it makes no sense scares me.

</details>

<details>
<summary><b>中文翻译</b></summary>

你说这毫无意义是什么意思？这是文档。我们通过提及和引用用户在阅读此选项时“可能”也（或有时更愿意）查看的其他选项来帮助用户。这可以帮助用户找到他们想要的东西。我们想帮助我们的用户。

当然，有时很难想象最好的参考是什么，但说它毫无意义让我感到害怕。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,36 @@
+c: Copyright (C) 2022, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 7.87.0
+See-also: help manual
```

</details>

---
#### #178 — @lidel

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 7
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r995139511
- **发布时间:** 2022-10-13T21:29:14Z

<details open>
<summary><b>英文原文</b></summary>

How about https://curl.se/docs/mqtt.html ? It is an example of non-http scheme.

</details>

<details>
<summary><b>中文翻译</b></summary>

https://curl.se/docs/mqtt.html 怎么样？这是一个非http方案的例子。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,36 @@
+c: Copyright (C) 2022, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 7.87.0
+See-also: help manual
```

</details>

---
#### #179 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 7
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r995737654
- **发布时间:** 2022-10-14T13:04:08Z

<details open>
<summary><b>英文原文</b></summary>

Say i'm referring to proxy (the current commit) or mqtt. Both would serve as "examples" of letting curl point to something that isn't http directly. In that mindset they are "relatable" to IPFS.

But it still has nothing to do with IPFS in my opinion.

If we take another example, say http/3, the see-also makes sense with "http1.1 http2". They refer to protocols/pages that very much relate to what you're trying to achieve.

There's just no precedence for IPFS which makes me think any see-also is just not useful.
It would be different if there is another doc (which there isn't) with for example [zeronet](https://zeronet.io/), that is conceptually very relatable to IPFS so a see-also to that would make a lot of sense.

</details>

<details>
<summary><b>中文翻译</b></summary>

- 泄漏已修复。 （希望全部？）
- 前几篇文章中的所有测试用例均已添加并通过。

现在剩下的一切——最后？ - 正在修复这些约 120 个左右的构建无人机找到的需要我修复的内容。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,36 @@
+c: Copyright (C) 2022, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 7.87.0
+See-also: help manual
```

</details>

---
#### #180 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `.github/scripts/spellcheck.words`
- **行:** 350
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1295559876
- **发布时间:** 2023-08-16T08:30:00Z

<details open>
<summary><b>英文原文</b></summary>

In the IPFS world terminology when we talk about IPFS/IPNS it's written in the capital sense. When it's part of a url it's in the lowercase. I will remove the lowercases and change the docs accordingly. There might be a few places left where different wording could fix it.

</details>

<details>
<summary><b>中文翻译</b></summary>

在 IPFS 世界术语中，当我们谈论 IPFS/IPNS 时，它是大写的。当它是 url 的一部分时，它是小写的。我将删除小写字母并相应地更改文档。可能还有一些地方可以用不同的措辞来解决它。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -344,6 +344,12 @@ interoperable
 interoperates
 IoT
 ipadOS
+IPFS
+ipfs
+IPNS
+ipns
```

</details>

---
#### #181 — @lidel ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1199427911
- **发布时间:** 2022-07-29T14:42:19Z

<details open>
<summary><b>英文原文</b></summary>

To be honest, hardcoding a specific gateway in a low level tool like `curl` makes me uncomfortable  too.
Technical users lose the opportunity to learn more about the ease of switching between gateways, and that they can run their own. 

@bagder thoughts on opt-in options below? 
"no gateway set" error is a good opportunity to educate

### (A) No endpoint endorsement at all

```console
$ curl ipfs://bafkreicysg23kiwv34eg2d7qweipxwosdo2py4ldv42nbauguluen5v6am
Error: local gateway not found and/or IPFS_GATEWAY is not set
Learn how to run one: https://docs.ipfs.tech/install/command-line/

$ IPFS_GATEWAY=https://ipfs.io curl ipfs://bafkreicysg23kiwv34eg2d7qweipxwosdo2py4ldv42nbauguluen5v6am
hello
```

### (B) Small  endorsement of ipfs.io

If we want to show people "quick fix" option:

```console
$ curl ipfs://bafkreicysg23kiwv34eg2d7qweipxwosdo2py4ldv42nbauguluen5v6am
Error: local gateway not found and/or IPFS_GATEWAY is not set. 
Try: IPFS_GATEWAY=https://ipfs.io
or run your own: https://docs.ipfs.tech/install/command-line/
```

</details>

<details>
<summary><b>中文翻译</b></summary>

老实说，在像“curl”这样的低级工具中对特定网关进行硬编码也让我感到不舒服。
技术用户失去了更多了解网关之间切换的便利性以及他们可以运行自己的网关的机会。 

@bagder 对下面的选择加入选项有何看法？ 
“未设置网关”错误是一个很好的教育机会

### (A) 根本没有端点认可

``控制台
$ 卷曲 ipfs://bafkreicysg23kiwv34eg2d7qweipxwosdo2py4ldv42nbauguluen5v6am
错误：未找到本地网关和/或未设置 IPFS_GATEWAY
了解如何运行：https://docs.ipfs.tech/install/command-line/

$ IPFS_GATEWAY=https://ipfs.io 卷曲 ipfs://bafkreicysg23kiwv34eg2d7qweipxwosdo2py4ldv42nbauguluen5v6am
你好
````

### (B) ipfs.io 的小背书

如果我们想向人们展示“快速修复”选项：

``控制台
$ 卷曲 ipfs://bafkreicysg23kiwv34eg2d7qweipxwosdo2py4ldv42nbauguluen5v6am
错误：未找到本地网关和/或未设置 IPFS_GATEWAY。 
尝试：IPFS_GATEWAY=https://ipfs.io
或运行您自己的：https://docs.ipfs.tech/install/command-line/
````

</details>

---
#### #182 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1207495383
- **发布时间:** 2022-08-07T22:17:59Z

<details open>
<summary><b>英文原文</b></summary>

Sure, I didn't say anything else. As long as the details are documented of course!

</details>

<details>
<summary><b>中文翻译</b></summary>

当然，我没说别的。当然，只要记录详细信息即可！

</details>

---
#### #183 — @dfandrich ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1236238682
- **发布时间:** 2022-09-04T02:50:53Z

<details open>
<summary><b>英文原文</b></summary>

On Sat, Sep 03, 2022 at 05:00:04PM -0700, Mark Gaiser wrote:
> Earlier we said/concluded that error messages could refer to a web link on the
> cURL site. But while creating this it might be fine pointing to the future docs
> /IPFS.md readme file here on github?

My preference would be to point to curl.se.  If Microsoft goes rogue and we have
to move away from Github, the link will still be valid.

Dan

</details>

<details>
<summary><b>中文翻译</b></summary>

2022 年 9 月 3 日星期六下午 05:00:04 -0700，Mark Gaiser 写道：
> 早些时候我们说过/得出结论，错误消息可能引用了网站上的网络链接
> 卷曲站点。但是在创建这个时，指向未来的文档可能会很好
> /IPFS.md 自述文件在 github 上吗？

我的偏好是指向curl.se。  如果微软变得流氓，我们就有了
如果离开 Github，该链接仍然有效。

担

</details>

---
#### #184 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1236347127
- **发布时间:** 2022-09-04T13:54:40Z

<details open>
<summary><b>英文原文</b></summary>

Our standard procedure is to make a markdown document in `docs/`, then have that rendered as a web page on the web site and that version on the website is what we link to. We do it for http2, http3, cookies and more.

</details>

<details>
<summary><b>中文翻译</b></summary>

我们的标准程序是在“docs/”中制作一个 Markdown 文档，然后将其呈现为网站上的网页，网站上的版本就是我们链接到的版本。我们为 http2、http3、cookie 等执行此操作。

</details>

---
#### #185 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1680203628
- **发布时间:** 2023-08-16T08:43:04Z

<details open>
<summary><b>英文原文</b></summary>

Like now spellcheck says:
```
Misspelled words:
<htmlcontent> docs/IPFS.md: html>body>h3
--------------------------------------------------------------------------------
ipfs
--------------------------------------------------------------------------------
```

But in the `IPFS.md` doc there is nothing like it.
Besides perhaps this line:
```
### --ipfs-gateway argument
You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. curl won't fallback to the other options if the provided gateway didn't work.
```

Any idea?

</details>

<details>
<summary><b>中文翻译</b></summary>

就像现在拼写检查说的：
````
拼写错误的单词：
<htmlcontent> docs/IPFS.md: html>body>h3
------------------------------------------------------------------------------------------------
ipfs
------------------------------------------------------------------------------------------------
````

但在“IPFS.md”文档中没有类似的内容。
除了这一行之外：
````
### --ipfs-网关参数
您还可以向 cURL 提供“--ipfs-gateway”参数。这会否决任何其他网关设置。如果提供的网关不起作用，curl 不会回退到其他选项。
````

有什么想法吗？

</details>

---
#### #186 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1680635610
- **发布时间:** 2023-08-16T13:42:53Z

<details open>
<summary><b>英文原文</b></summary>

> `Misspelled words: <htmlcontent> docs/IPFS.md: html>body>h3 -------------------------------------------------------------------------------- ipfs`

This not showing line numbers or identifying the whole line certainly is most annoying.

I *suspect* you get this warning because of the `## --ipfs-gateway`... subtitle where the option is not within backticks.

</details>

<details>
<summary><b>中文翻译</b></summary>

> `拼写错误的单词： <htmlcontent> docs/IPFS.md: html>body>h3 -------------------------------------------------------------------------------- ipfs`

不显示行号或识别整行肯定是最烦人的。

我*怀疑*您收到此警告是因为“## --ipfs-gateway”...副标题，其中该选项不在反引号内。

</details>

---
#### #187 — @bitplane ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1744110598
- **发布时间:** 2023-10-03T03:34:12Z

<details open>
<summary><b>英文原文</b></summary>

Does this make use of an env variable for the gateway URL? I couldn't see it on the docs site. If it did then it'd be useable in all the tools and scripts that use curl under the hood by simply setting the variable beforehand, and as there's 2 million commits on GitHub that reference curl so that's IPFS in a lot of places. Is there a standard variable for the IPFS gateway?

</details>

<details>
<summary><b>中文翻译</b></summary>

完毕。我过去曾这样做过，但失败了，因为我找不到定义支持协议的实际列表的位置。现在发现，我们将尽可能地用这种方法修复构建。干净多了。

</details>

---
#### #188 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1744679817
- **发布时间:** 2023-10-03T10:28:06Z

<details open>
<summary><b>英文原文</b></summary>

> Does this make use of an env variable for the gateway URL? I couldn't see it on the docs site. If it did then it'd be useable in all the tools and scripts that use curl under the hood by simply setting the variable beforehand, and as there's 2 million commits on GitHub that reference curl so that's IPFS in a lot of places. Is there a standard variable for the IPFS gateway?

Yes!
See https://curl.se/docs/ipfs.html Anything containing `IPFS_GATEWAY` is what you're looking for. Set that environment variable to a gateway and you're good to go.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 这是否使用网关 URL 的环境变量？我在文档网站上看不到它。如果确实如此，那么只需预先设置变量，它就可以在所有使用curl的工具和脚本中使用，并且由于GitHub上有200万次提交引用了curl，所以很多地方都是IPFS。 IPFS网关有标准变量吗？

是的！
请参阅 https://curl.se/docs/ipfs.html 任何包含“IPFS_GATEWAY”的内容都是您要寻找的内容。将该环境变量设置为网关，然后就可以开始了。

</details>

---
#### #189 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1747238063
- **发布时间:** 2023-10-04T16:18:49Z

<details open>
<summary><b>英文原文</b></summary>

> Then why is there a "Verifiable responses" section? 

It literally says: 
> the user is able to fetch raw content-addressed data and [perform hash verification themselves](https://docs.ipfs.tech/reference/http/gateway/#trustless-verifiable-retrieval).

With that clickable link included to explain how to do just that. Care to elaborate what's not clear about that?

</details>

<details>
<summary><b>中文翻译</b></summary>

> 那么为什么会有“可验证的响应”部分呢？ 

它的字面意思是： 
> 用户能够获取原始内容寻址数据并[自己执行哈希验证](https://docs.ipfs.tech/reference/http/gateway/#trustless-verABLE-retrieval)。

包含可点击的链接来解释如何做到这一点。介意详细说明一下不清楚的地方吗？

</details>


### 💬 Other

*96 条评论*

---
#### #190 — @bagder ★ 高质量评论

- **类型:** Review 正文
- **Review URL:** https://github.com/curl/curl/pull/8805#pullrequestreview-1556254126
- **发布时间:** 2023-08-01T06:44:24Z

<details open>
<summary><b>英文原文</b></summary>

What do you think about showing a warning for using a non-https gateway that is not `localhost` ?

</details>

<details>
<summary><b>中文翻译</b></summary>

对于使用不是 `localhost` 的非 https 网关显示警告，您有何看法？

</details>

---
#### #191 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 731
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866372588
- **发布时间:** 2022-05-05T22:59:33Z

<details open>
<summary><b>英文原文</b></summary>

Resolved locally. Will be here in the next push.

</details>

<details>
<summary><b>中文翻译</b></summary>

本地解决。下次推送会在这里。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,105 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      return NULL;
```

</details>

---
#### #192 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 757
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866515588
- **发布时间:** 2022-05-06T06:10:02Z

<details open>
<summary><b>英文原文</b></summary>

This is fallible.

</details>

<details>
<summary><b>中文翻译</b></summary>

这是容易犯错的。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
```

</details>

---
#### #193 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 737
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866516882
- **发布时间:** 2022-05-06T06:12:44Z

<details open>
<summary><b>英文原文</b></summary>

This can fail.

</details>

<details>
<summary><b>中文翻译</b></summary>

这可能会失败。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
+  urlbuffer = aprintf("%s%s/%s", gateway, protocol, everything_after_scheme);
```

</details>

---
#### #194 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 752
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866517691
- **发布时间:** 2022-05-06T06:14:40Z

<details open>
<summary><b>英文原文</b></summary>

ipfs_url_rewrite() can fail...

</details>

<details>
<summary><b>中文翻译</b></summary>

ipfs_url_rewrite() 可能会失败...

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
+  urlbuffer = aprintf("%s%s/%s", gateway, protocol, everything_after_scheme);
+
+  *url = urlbuffer; /* use our new URL instead! */
+}
+
 /*
  * Return the proto bit for the scheme used in the given URL
  */
-static long url_proto(char *url)
+static long url_proto(char **url, struct OperationConfig *config)
 {
   CURLU *uh = curl_url();
   long proto = 0;
+
+  /* Before we do anything, see if we need to reqrite the URL.*/
+  if(curl_strnequal(*url, "ipfs", 4) || curl_strnequal(*url, "ipns", 4)) {
+    ipfs_url_rewrite(url);
```

</details>

---
#### #195 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 753
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r930168862
- **发布时间:** 2022-07-26T16:15:33Z

<details open>
<summary><b>英文原文</b></summary>

@lidel, could you help a bit on this one? I roughly know why it redirects and how to make it work, but not the details and why it would be required for curl to follow these by default.

</details>

<details>
<summary><b>中文翻译</b></summary>

@lidel，你能帮忙解决一下这个问题吗？我大致知道它为什么重定向以及如何使其工作，但不知道细节以及为什么默认情况下卷曲需要遵循这些内容。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
+  urlbuffer = aprintf("%s%s/%s", gateway, protocol, everything_after_scheme);
+
+  *url = urlbuffer; /* use our new URL instead! */
+}
+
 /*
  * Return the proto bit for the scheme used in the given URL
  */
-static long url_proto(char *url)
+static long url_proto(char **url, struct OperationConfig *config)
 {
   CURLU *uh = curl_url();
   long proto = 0;
+
+  /* Before we do anything, see if we need to reqrite the URL.*/
+  if(curl_strnequal(*url, "ipfs", 4) || curl_strnequal(*url, "ipns", 4)) {
+    ipfs_url_rewrite(url);
+    config->followlocation = TRUE;
```

</details>

---
#### #196 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r930975413
- **发布时间:** 2022-07-27T12:00:45Z

<details open>
<summary><b>英文原文</b></summary>

[curl_url_set](https://curl.se/libcurl/c/curl_url_set.html)

</details>

<details>
<summary><b>中文翻译</b></summary>

[curl_url_set](https://curl.se/libcurl/c/curl_url_set.html)

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
```

</details>

---
#### #197 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r931330783
- **发布时间:** 2022-07-27T17:36:53Z

<details open>
<summary><b>英文原文</b></summary>

Done @jzakrzewski 
And it all works wonderfully :)

I'll update the PR later on.. Probably have to solve half a dozen code style things that a normal compile won't see but the curl CI does... sigh..

</details>

<details>
<summary><b>中文翻译</b></summary>

完成@jzakrzewski 
这一切都很顺利:)

我稍后会更新 PR.. 可能需要解决六种代码风格的问题，这些问题是正常编译不会看到的，但curl CI 会看到...叹息..

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
```

</details>

---
#### #198 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 782
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r931495186
- **发布时间:** 2022-07-27T19:11:24Z

<details open>
<summary><b>英文原文</b></summary>

Grr.. Fixed.

</details>

<details>
<summary><b>中文翻译</b></summary>

呃..修复了。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,21 +656,172 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char **protocol, char **url)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  gateway = ipfs_gateway();
+  if(!gateway) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+     | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+    goto clean;
+  }
+
+  pathbuffer = aprintf("%s/%s", *protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+     != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, &*url, CURLU_URLENCODE)
+     != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_SCHEME, &*protocol, CURLU_DEFAULT_SCHEME)
+     != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+  goto clean;
```

</details>

---
#### #199 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r931626370
- **发布时间:** 2022-07-27T22:19:18Z

<details open>
<summary><b>英文原文</b></summary>

`make checksrc` checks code style

</details>

<details>
<summary><b>中文翻译</b></summary>

`make checksrc` 检查代码风格

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
```

</details>

---
#### #200 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r931627551
- **发布时间:** 2022-07-27T22:21:46Z

<details open>
<summary><b>英文原文</b></summary>

Good to know, that will save some force pushes next time ;)

</details>

<details>
<summary><b>中文翻译</b></summary>

很高兴知道，这会节省下一次的推力；）

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,16 +656,106 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  gateway_file_path = aprintf("%sgateway", ipfs_path);
+  gateway_file = fopen(gateway_file_path, FOPEN_READTEXT);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static void ipfs_url_rewrite(char **url)
+{
+  char *inner = *url;
+  char *gateway;
+  const char *protocol;
+  char *everything_after_scheme;
+  char *urlbuffer;
+
+  /* 7 is "ipfs://" and "ipns://", it needs o be at least 7 characters*/
+  if(strlen(inner) < 7) {
+    return;
+  }
+
+  /* Get IPFS gateway from environment variable */
+  gateway = ipfs_gateway();
+  protocol = (curl_strnequal(inner, "ipfs", 4)) ? "ipfs" : "ipns";
+
+  everything_after_scheme = &inner[7];
```

</details>

---
#### #201 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 771
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r943524123
- **发布时间:** 2022-08-11T14:02:34Z

<details open>
<summary><b>英文原文</b></summary>

Wait, why `&*` here?

</details>

<details>
<summary><b>中文翻译</b></summary>

等等，为什么这里有“&*”？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,21 +656,171 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char **protocol, char **url)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  gateway = ipfs_gateway();
+  if(!gateway) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+     | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+    goto clean;
+  }
+
+  pathbuffer = aprintf("%s/%s", *protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+     != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, &*url, CURLU_URLENCODE)
```

</details>

---
#### #202 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 776
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r943524292
- **发布时间:** 2022-08-11T14:02:43Z

<details open>
<summary><b>英文原文</b></summary>

and here?

</details>

<details>
<summary><b>中文翻译</b></summary>

在这里呢？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,21 +656,171 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char **protocol, char **url)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  gateway = ipfs_gateway();
+  if(!gateway) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+     | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+    goto clean;
+  }
+
+  pathbuffer = aprintf("%s/%s", *protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+     != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, &*url, CURLU_URLENCODE)
+     != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_SCHEME, &*protocol, CURLU_DEFAULT_SCHEME)
```

</details>

---
#### #203 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 873
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r981711684
- **发布时间:** 2022-09-27T21:02:00Z

<details open>
<summary><b>英文原文</b></summary>

I do think keeping the anchor point will give a more easy way for the user to discover the right section. As there is quite some information on that page.

Is there a way to perhaps better anchor it?

</details>

<details>
<summary><b>中文翻译</b></summary>

我确实认为保留锚点将为用户提供更轻松的方式来发现正确的部分。因为该页面上有很多信息。

有没有办法更好地锚定它？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -656,21 +656,213 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
+                    == CURLUE_OK) {
+        gateway = config->ipfs_gateway;
+    }
+    else {
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      goto clean;
+    }
+  }
+  else {
+    gateway = ipfs_gateway();
+    if(!gateway) {
+      result = CURLE_FILE_COULDNT_READ_FILE;
+      goto clean;
+    }
+
+    if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+                    | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+      goto clean;
+    }
+  }
+
+  pathbuffer = aprintf("%s/%s", protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, url, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_SCHEME, &protocol, CURLU_DEFAULT_SCHEME)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+
+clean:
+  if(gateway) {
+    curl_free(gateway);
+  }
+  if(cid) {
+    curl_free(cid);
+  }
+  if(pathbuffer) {
+    curl_free(pathbuffer);
+  }
+  if(ipfsurl) {
+    curl_url_cleanup(ipfsurl);
+  }
+
+  return result;
+}
+
 /*
  * Return the proto bit for the scheme used in the given URL
  */
-static long url_proto(char *url)
+static long url_proto(char **url,
+                      struct OperationConfig *config,
+                      struct GlobalConfig *global)
 {
   CURLU *uh = curl_url();
   long proto = 0;
+
   if(uh) {
-    if(url) {
-      if(!curl_url_set(uh, CURLUPART_URL, url,
-                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)) {
+    if(*url) {
+      if(curl_url_set(uh, CURLUPART_URL, *url,
+                      CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)
+         == CURLUE_OK) {
         char *schemep = NULL;
-        if(!curl_url_get(uh, CURLUPART_SCHEME, &schemep,
-                         CURLU_DEFAULT_SCHEME) &&
-           schemep) {
+        if(curl_url_get(uh, CURLUPART_SCHEME, &schemep,
+                         CURLU_DEFAULT_SCHEME) == CURLUE_OK
+           && schemep) {
+          if(curl_strnequal(schemep, "ipfs", 4)
+             || curl_strnequal(schemep, "ipns", 4)) {
+              CURLcode ret = ipfs_url_rewrite(uh, schemep, url, config);
+            if(ret != CURLE_OK) {
+              switch(ret) {
+              case CURLE_URL_MALFORMAT:
+                helpf(global->errors, "malformed URL. Visit https://curl.se/"
+                                      "docs/ipfs.html#Gateway-file-and-envir"
```

</details>

---
#### #204 — @bagder

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 7
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984034329
- **发布时间:** 2022-09-29T21:23:55Z

<details open>
<summary><b>英文原文</b></summary>

No backticks around the URL

</details>

<details>
<summary><b>中文翻译</b></summary>

URL 周围没有反引号

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
+
+In IPFS there are two protocols. IPFS and IPNS (their workings are explained in detail [here](https://docs.ipfs.tech/concepts/)). The ideal way to access data on the IPFS network is trough those protocols. For example to access the Big Buck Bunny video the ideal way to access it is like: `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+## IPFS and IPNS protocol handling
+There are various ways to access data from the IPFS network. One such way is through the concept of public "[gateways](https://docs.ipfs.tech/concepts/ipfs-gateway/#overview)". The short version is that entities can offer gateway services. An example here that is hosted by Protocol Labs (who also makes IPFS) is dweb.link and ipfs.io. Both sites expose gateway functionality. Getting a file through ipfs.io looks like this: https://ipfs.io/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
```

</details>

---
#### #205 — @bagder

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 9
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984034452
- **发布时间:** 2022-09-29T21:24:06Z

<details open>
<summary><b>英文原文</b></summary>

no backticks

</details>

<details>
<summary><b>中文翻译</b></summary>

没有反引号

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
+
+In IPFS there are two protocols. IPFS and IPNS (their workings are explained in detail [here](https://docs.ipfs.tech/concepts/)). The ideal way to access data on the IPFS network is trough those protocols. For example to access the Big Buck Bunny video the ideal way to access it is like: `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+## IPFS and IPNS protocol handling
+There are various ways to access data from the IPFS network. One such way is through the concept of public "[gateways](https://docs.ipfs.tech/concepts/ipfs-gateway/#overview)". The short version is that entities can offer gateway services. An example here that is hosted by Protocol Labs (who also makes IPFS) is dweb.link and ipfs.io. Both sites expose gateway functionality. Getting a file through ipfs.io looks like this: https://ipfs.io/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+
+If you were to be [running your own IPFS node](https://docs.ipfs.tech/how-to/command-line-quick-start/) then you, by default, also have a [local gateway](https://docs.ipfs.tech/concepts/ipfs-gateway/#gateway-providers) running. In it's default configuration the earlier example would then also work in this link: http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
```

</details>

---
#### #206 — @bagder

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 6
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984037980
- **发布时间:** 2022-09-29T21:29:39Z

<details open>
<summary><b>英文原文</b></summary>

We missed the 7.86.0 train, the next chance is 7.87.0.

</details>

<details>
<summary><b>中文翻译</b></summary>

我们错过了7.86.0的火车，下一趟机会是7.87.0。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,13 @@
+c: Copyright (C) 2022, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 7.86.0
```

</details>

---
#### #207 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 14
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984073549
- **发布时间:** 2022-09-29T22:38:44Z

<details open>
<summary><b>英文原文</b></summary>

We do prefer a local node and that is http.

I've updated this locally to include an example for local gateway usage, an ipfs.io example and a reference to a link of public gateways. You'll see it in the next update.

</details>

<details>
<summary><b>中文翻译</b></summary>

我们确实更喜欢本地节点，那就是 http。

我已在本地更新了此内容，以包含本地网关使用的示例、ipfs.io 示例以及对公共网关链接的引用。您将在下次更新中看到它。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,13 @@
+c: Copyright (C) 2022, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 7.86.0
+See-also: help manual
+Category: ipfs
+Example: --ipfs-gateway http://localhost:8080 $URL
+---
+Specifies which gateway to use for resolving ipfs:// and ipns://.
+Not specifying this argument will let cURL try to automatically
+find a local gateway in your homefolder in ~/.ipfs/gateway.
```

</details>

---
#### #208 — @markg85

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 2
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984073872
- **发布时间:** 2022-09-29T22:39:27Z

<details open>
<summary><b>英文原文</b></summary>

Thanx for that pointer, will update that one too.

</details>

<details>
<summary><b>中文翻译</b></summary>

感谢该指针，也将更新该指针。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
```

</details>

---
#### #209 — @markg85

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 9
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985093474
- **发布时间:** 2022-10-01T12:24:44Z

<details open>
<summary><b>英文原文</b></summary>

Right, fixed all of them.

</details>

<details>
<summary><b>中文翻译</b></summary>

对了，全部修好了。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
+
+In IPFS there are two protocols. IPFS and IPNS (their workings are explained in detail [here](https://docs.ipfs.tech/concepts/)). The ideal way to access data on the IPFS network is trough those protocols. For example to access the Big Buck Bunny video the ideal way to access it is like: `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+## IPFS and IPNS protocol handling
+There are various ways to access data from the IPFS network. One such way is through the concept of public "[gateways](https://docs.ipfs.tech/concepts/ipfs-gateway/#overview)". The short version is that entities can offer gateway services. An example here that is hosted by Protocol Labs (who also makes IPFS) is dweb.link and ipfs.io. Both sites expose gateway functionality. Getting a file through ipfs.io looks like this: https://ipfs.io/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+
+If you were to be [running your own IPFS node](https://docs.ipfs.tech/how-to/command-line-quick-start/) then you, by default, also have a [local gateway](https://docs.ipfs.tech/concepts/ipfs-gateway/#gateway-providers) running. In it's default configuration the earlier example would then also work in this link: http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
```

</details>

---
#### #210 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 59
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985463075
- **发布时间:** 2022-10-03T07:36:45Z

<details open>
<summary><b>英文原文</b></summary>

This feels like recommendations that will grow old very fast. Can you rephrase this without mentioning any specific product or version number? The advice is to run an IPFS gateway of your own isn't it? It is not 100% clear to me that "KUBO" and "IPFS Desktop" are examples of such.

But also: just because curl doesn't find the file or the environment variable does not mean that there is no gateway running. It is more like forgetting to put the sign up where to find it. Isn't it?

</details>

<details>
<summary><b>中文翻译</b></summary>

这感觉就像是很快就会过时的建议。您能否在不提及任何特定产品或版本号的情况下重新表述一下？建议运行您自己的 IPFS 网关，不是吗？我并不是 100% 清楚“KUBO”和“IPFS Desktop”就是这样的例子。

而且：仅仅因为curl找不到文件或环境变量并不意味着没有网关在运行。这更像是忘记把标牌放在可以找到它的地方。不是吗？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
+
+In IPFS there are two protocols. IPFS and IPNS (their workings are explained in detail [here](https://docs.ipfs.tech/concepts/)). The ideal way to access data on the IPFS network is trough those protocols. For example to access the Big Buck Bunny video the ideal way to access it is like: `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+## IPFS and IPNS protocol handling
+There are various ways to access data from the IPFS network. One such way is through the concept of public "[gateways](https://docs.ipfs.tech/concepts/ipfs-gateway/#overview)". The short version is that entities can offer gateway services. An example here that is hosted by Protocol Labs (who also makes IPFS) is `dweb.link` and `ipfs.io`. Both sites expose gateway functionality. Getting a file through `ipfs.io` looks like this: `https://ipfs.io/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+If you were to be [running your own IPFS node](https://docs.ipfs.tech/how-to/command-line-quick-start/) then you, by default, also have a [local gateway](https://docs.ipfs.tech/concepts/ipfs-gateway/#gateway-providers) running. In it's default configuration the earlier example would then also work in this link: `http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+## cURL handling of the IPFS protocols
+The IPFS integration in cURL hides this gateway logic for you. So instead of providing a full url to a file on IPFS like this:
+```
+curl http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+```
+
+You can provide it with the IPFS protocol instead:
+```
+curl ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+```
+
+With the IPFS protocol way of asking a file, cURL still needs to know the gateway. cURL essentially just rewrites the IPFS based URL to a gateway URL.
+
+### IPFS_GATEWAY environment variable
+If the `IPFS_GATEWAY` environment variable is found, it's value is used as gateway.
+
+### Automatic gateway detection
+When you provide no additional details to cURL then cURL will:
+
+1. First look for the `IPFS_GATEWAY` environment variable and use that if it's set.
+2. Look for the file: `~/.ipfs/gateway`. If it can find that file then it means that you have a local gateway running and that file contains the URL to your local gateway.
+
+If cURL fails you'll be presented with an error message and a link to this page to the option most applicable to solving the issue.
+
+### --ipfs-gateway argument
+You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. cURL won't fallback to the other options if the provided gateway didn't work.
+
+## Gateway redirects
+A gateway could redirect to another place. For example, dweb.link redirects [path based](https://docs.ipfs.tech/how-to/address-ipfs-on-web/#path-gateway) requests to [subdomain based](https://docs.ipfs.tech/how-to/address-ipfs-on-web/#subdomain-gateway) ones. So a request to:
+```
+curl ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi --ipfs-gateway https://dweb.link
+```
+Which would be translated to:
+```
+https://dweb.link/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+```
+Will redirect to:
+```
+https://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi.ipfs.dweb.link
+```
+If you thrust this behavior from your gateway of choice then passing the `-L` option will follow the redirect.
+
+## Error messages and hints
+Depending on the arguments, cURL could present the user with an error.
+
+### Gateway file and environment variable
+cURL tried to look for the file: `~/.ipfs/gateway` but couldn't find it. It also tried to look for the `IPFS_GATEWAY` environment variable but couldn't find that either. This happens when no extra arguments are passed to cURL and letting it try to figure it out [automatically](#Automatic-gateway-detection).
+
+You could fix this a couple different ways. The easiest is to run a [KUBO node](https://github.com/ipfs/kubo/releases) of version 0.15.0 or higher. Running an up to date version of [IPFS Desktop](https://github.com/ipfs/ipfs-desktop/releases) should fix it too.
```

</details>

---
#### #211 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 27
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985468594
- **发布时间:** 2022-10-03T07:41:12Z

<details open>
<summary><b>英文原文</b></summary>

I would also like a caution added that mentions that gateways can inspect and interfere with traffic without curl noticing. I don't think users will be aware otherwise.

</details>

<details>
<summary><b>中文翻译</b></summary>

我还想添加一个警告，提到网关可以检查和干扰流量而不会卷曲注意到。我认为用户不会意识到这一点。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,26 @@
+c: Copyright (C) 2022, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 7.87.0
+See-also: help manual
+Category: ipfs
+Example: --ipfs-gateway $URL ipfs://
+---
+Specifies which gateway to use for resolving ipfs:// and ipns://.
+Not specifying this argument will let cURL try to automatically
+find a local gateway in your homefolder in ~/.ipfs/gateway.
+
+If you run a local IPFS node, this gateway is by default
+available under http://localhost:8080. A full example URL would
+look like:
+curl --ipfs-gateway http://localhost:8080 ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+
+You can also specify publicly available gateways. One such
+gateway is https://ipfs.io. A full example url would look like:
+curl --ipfs-gateway https://ipfs.io ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+
+There are many public IPFS gateways. As a starting point to find
+one that works for your case, consult this page:
+https://ipfs.github.io/public-gateway-checker/
```

</details>

---
#### #212 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 884
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985471069
- **发布时间:** 2022-10-03T07:44:11Z

<details open>
<summary><b>英文原文</b></summary>

please wrap the lines at word boundaries

</details>

<details>
<summary><b>中文翻译</b></summary>

请在单词边界处换行

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -686,19 +686,210 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
+                    == CURLUE_OK) {
+        gateway = config->ipfs_gateway;
+    }
+    else {
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      goto clean;
+    }
+  }
+  else {
+    gateway = ipfs_gateway();
+    if(!gateway) {
+      result = CURLE_FILE_COULDNT_READ_FILE;
+      goto clean;
+    }
+
+    if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+                    | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+      goto clean;
+    }
+  }
+
+  pathbuffer = aprintf("%s/%s", protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, url, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_SCHEME, &protocol, CURLU_DEFAULT_SCHEME)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+
+clean:
+  if(gateway) {
+    curl_free(gateway);
+  }
+  if(cid) {
+    curl_free(cid);
+  }
+  if(pathbuffer) {
+    curl_free(pathbuffer);
+  }
+  if(ipfsurl) {
+    curl_url_cleanup(ipfsurl);
+  }
+
+  return result;
+}
+
 /*
  * Return the protocol token for the scheme used in the given URL
  */
-static const char *url_proto(char *url)
+static const char *url_proto(char **url,
+                             struct OperationConfig *config,
+                             struct GlobalConfig *global)
 {
   CURLU *uh = curl_url();
   const char *proto = NULL;
 
   if(uh) {
-    if(url) {
-      if(!curl_url_set(uh, CURLUPART_URL, url,
-                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)) {
+    if(*url) {
+      if(curl_url_set(uh, CURLUPART_URL, *url,
+                      CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)
+         == CURLUE_OK) {
         char *schemep = NULL;
+
+        if(curl_url_get(uh, CURLUPART_SCHEME, &schemep,
+                         CURLU_DEFAULT_SCHEME) == CURLUE_OK
+           && schemep) {
+          if(curl_strnequal(schemep, "ipfs", 4)
+             || curl_strnequal(schemep, "ipns", 4)) {
+              CURLcode ret = ipfs_url_rewrite(uh, schemep, url, config);
+            if(ret != CURLE_OK) {
+              switch(ret) {
+              case CURLE_URL_MALFORMAT:
+                helpf(global->errors, "malformed URL. Visit https://curl.se/"
+                      "docs/ipfs.html for more information\n");
+                break;
+              case CURLE_FILE_COULDNT_READ_FILE:
+                helpf(global->errors, "IPFS automatic gateway detection fail"
+                      "ure. Visit https://curl.se/docs/ipfs.html for more in"
+                      "formation\n");
+                break;
+              case CURLE_BAD_FUNCTION_ARGUMENT:
+                helpf(global->errors, "--ipfs-gateway argument results in mal"
+                      "formed URL. Visit https://curl.se/docs/ipfs.html for m"
+                      "ore information\n");
```

</details>

---
#### #213 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `.github/scripts/cleanspell.pl`
- **行:** 73
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985471742
- **发布时间:** 2022-10-03T07:45:01Z

<details open>
<summary><b>英文原文</b></summary>

this isn't necessary, the cleanspell script only runs for libcurl man pages and IPFS is not a libcurl feature at this point

</details>

<details>
<summary><b>中文翻译</b></summary>

这不是必需的，cleanspell 脚本仅针对 libcurl 手册页运行，并且 IPFS 目前不是 libcurl 功能

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -70,7 +70,7 @@
         $_ =~ s/curl_ws_(send|recv|meta)//g;
         $_ =~ s/curl_url_(dup)//g;
         $_ =~ s/libcurl-env//g;
-        $_ =~ s/(^|\W)((tftp|https|http|ftp):\/\/[a-z0-9\-._~%:\/?\#\[\]\@!\$&'()*+,;=]+)//gi;
+        $_ =~ s/(^|\W)((tftp|https|http|ftp|ipfs|ipns):\/\/[a-z0-9\-._~%:\/?\#\[\]\@!\$&'()*+,;=]+)//gi;
```

</details>

---
#### #214 — @markg85

- **类型:** 行内评论
- **文件:** `.github/scripts/cleanspell.pl`
- **行:** 73
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985639194
- **发布时间:** 2022-10-03T10:41:21Z

<details open>
<summary><b>英文原文</b></summary>

Reverted.

</details>

<details>
<summary><b>中文翻译</b></summary>

恢复了。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -70,7 +70,7 @@
         $_ =~ s/curl_ws_(send|recv|meta)//g;
         $_ =~ s/curl_url_(dup)//g;
         $_ =~ s/libcurl-env//g;
-        $_ =~ s/(^|\W)((tftp|https|http|ftp):\/\/[a-z0-9\-._~%:\/?\#\[\]\@!\$&'()*+,;=]+)//gi;
+        $_ =~ s/(^|\W)((tftp|https|http|ftp|ipfs|ipns):\/\/[a-z0-9\-._~%:\/?\#\[\]\@!\$&'()*+,;=]+)//gi;
```

</details>

---
#### #215 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `.github/scripts/spellcheck.words`
- **行:** 174
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985639861
- **发布时间:** 2022-10-03T10:42:12Z

<details open>
<summary><b>英文原文</b></summary>

Reverted. I think adding backticks around all urls (not all had it) solved the reason for adding this.

</details>

<details>
<summary><b>中文翻译</b></summary>

恢复了。我认为在所有网址周围添加反引号（并非所有网址都有）解决了添加此内容的原因。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -171,6 +171,7 @@ doxygen
 drftpd
 dsa
 Dudka
+dweb
```

</details>

---
#### #216 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 867
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985684068
- **发布时间:** 2022-10-03T11:37:39Z

<details open>
<summary><b>英文原文</b></summary>

Yes, `curl_strequal` would be a better fit. Thanx, fixed.

</details>

<details>
<summary><b>中文翻译</b></summary>

是的，“curl_strequal”会更合适。谢谢，已修复。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -686,19 +686,210 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
+                    == CURLUE_OK) {
+        gateway = config->ipfs_gateway;
+    }
+    else {
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      goto clean;
+    }
+  }
+  else {
+    gateway = ipfs_gateway();
+    if(!gateway) {
+      result = CURLE_FILE_COULDNT_READ_FILE;
+      goto clean;
+    }
+
+    if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+                    | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+      goto clean;
+    }
+  }
+
+  pathbuffer = aprintf("%s/%s", protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, url, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_SCHEME, &protocol, CURLU_DEFAULT_SCHEME)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+
+clean:
+  if(gateway) {
+    curl_free(gateway);
+  }
+  if(cid) {
+    curl_free(cid);
+  }
+  if(pathbuffer) {
+    curl_free(pathbuffer);
+  }
+  if(ipfsurl) {
+    curl_url_cleanup(ipfsurl);
+  }
+
+  return result;
+}
+
 /*
  * Return the protocol token for the scheme used in the given URL
  */
-static const char *url_proto(char *url)
+static const char *url_proto(char **url,
+                             struct OperationConfig *config,
+                             struct GlobalConfig *global)
 {
   CURLU *uh = curl_url();
   const char *proto = NULL;
 
   if(uh) {
-    if(url) {
-      if(!curl_url_set(uh, CURLUPART_URL, url,
-                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)) {
+    if(*url) {
+      if(curl_url_set(uh, CURLUPART_URL, *url,
+                      CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)
+         == CURLUE_OK) {
         char *schemep = NULL;
+
+        if(curl_url_get(uh, CURLUPART_SCHEME, &schemep,
+                         CURLU_DEFAULT_SCHEME) == CURLUE_OK
+           && schemep) {
+          if(curl_strnequal(schemep, "ipfs", 4)
+             || curl_strnequal(schemep, "ipns", 4)) {
```

</details>

---
#### #217 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 884
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985686714
- **发布时间:** 2022-10-03T11:41:03Z

<details open>
<summary><b>英文原文</b></summary>

:)

</details>

<details>
<summary><b>中文翻译</b></summary>

:)

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -686,19 +686,210 @@ static void single_transfer_cleanup(struct OperationConfig *config)
   }
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
+                    == CURLUE_OK) {
+        gateway = config->ipfs_gateway;
+    }
+    else {
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      goto clean;
+    }
+  }
+  else {
+    gateway = ipfs_gateway();
+    if(!gateway) {
+      result = CURLE_FILE_COULDNT_READ_FILE;
+      goto clean;
+    }
+
+    if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+                    | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+      goto clean;
+    }
+  }
+
+  pathbuffer = aprintf("%s/%s", protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, url, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_SCHEME, &protocol, CURLU_DEFAULT_SCHEME)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+
+clean:
+  if(gateway) {
+    curl_free(gateway);
+  }
+  if(cid) {
+    curl_free(cid);
+  }
+  if(pathbuffer) {
+    curl_free(pathbuffer);
+  }
+  if(ipfsurl) {
+    curl_url_cleanup(ipfsurl);
+  }
+
+  return result;
+}
+
 /*
  * Return the protocol token for the scheme used in the given URL
  */
-static const char *url_proto(char *url)
+static const char *url_proto(char **url,
+                             struct OperationConfig *config,
+                             struct GlobalConfig *global)
 {
   CURLU *uh = curl_url();
   const char *proto = NULL;
 
   if(uh) {
-    if(url) {
-      if(!curl_url_set(uh, CURLUPART_URL, url,
-                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)) {
+    if(*url) {
+      if(curl_url_set(uh, CURLUPART_URL, *url,
+                      CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)
+         == CURLUE_OK) {
         char *schemep = NULL;
+
+        if(curl_url_get(uh, CURLUPART_SCHEME, &schemep,
+                         CURLU_DEFAULT_SCHEME) == CURLUE_OK
+           && schemep) {
+          if(curl_strnequal(schemep, "ipfs", 4)
+             || curl_strnequal(schemep, "ipns", 4)) {
+              CURLcode ret = ipfs_url_rewrite(uh, schemep, url, config);
+            if(ret != CURLE_OK) {
+              switch(ret) {
+              case CURLE_URL_MALFORMAT:
+                helpf(global->errors, "malformed URL. Visit https://curl.se/"
+                      "docs/ipfs.html for more information\n");
+                break;
+              case CURLE_FILE_COULDNT_READ_FILE:
+                helpf(global->errors, "IPFS automatic gateway detection fail"
+                      "ure. Visit https://curl.se/docs/ipfs.html for more in"
+                      "formation\n");
+                break;
+              case CURLE_BAD_FUNCTION_ARGUMENT:
+                helpf(global->errors, "--ipfs-gateway argument results in mal"
+                      "formed URL. Visit https://curl.se/docs/ipfs.html for m"
+                      "ore information\n");
```

</details>

---
#### #218 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 7
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r992024430
- **发布时间:** 2022-10-11T08:46:13Z

<details open>
<summary><b>英文原文</b></summary>

I don't think either of these two options seem related to this. I think maybe `proxy` is one that is closest in functionality, even if it isn't for ipfs.

(Although of course, curl *can* do this IPFS handling over proxy)

</details>

<details>
<summary><b>中文翻译</b></summary>

我认为这两个选项似乎与此无关。我认为“代理”可能是功能最接近的一种，即使它不适用于 ipfs。

（当然，curl *可以*通过代理进行 IPFS 处理）

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,36 @@
+c: Copyright (C) 2022, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 7.87.0
+See-also: help manual
```

</details>

---
#### #219 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 7
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r992315153
- **发布时间:** 2022-10-11T13:17:28Z

<details open>
<summary><b>英文原文</b></summary>

I don't think there's any "see-also" applicable here. But if you think proxy does then i'll happily change it to that.

</details>

<details>
<summary><b>中文翻译</b></summary>

我认为这里不存在任何适用的“另见”。但如果您认为代理可以，那么我很乐意将其更改为代理。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,36 @@
+c: Copyright (C) 2022, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 7.87.0
+See-also: help manual
```

</details>

---
#### #220 — @bagder

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 36
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001959702
- **发布时间:** 2022-10-21T16:03:39Z

<details open>
<summary><b>英文原文</b></summary>

We call it "curl".

</details>

<details>
<summary><b>中文翻译</b></summary>

我们称之为“卷曲”。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -33,7 +33,7 @@ When you provide no additional details to cURL then cURL will:
 If cURL fails you'll be presented with an error message and a link to this page to the option most applicable to solving the issue.
 
 ### --ipfs-gateway argument
-You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. cURL won't fallback to the other options if the provided gateway didn't work.
+You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. CURL won't fallback to the other options if the provided gateway didn't work.
```

</details>

---
#### #221 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 789
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001971970
- **发布时间:** 2022-10-21T16:17:54Z

<details open>
<summary><b>英文原文</b></summary>

ohh bloody..... right

</details>

<details>
<summary><b>中文翻译</b></summary>

哦该死……对了

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -686,22 +686,215 @@
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
+                    == CURLUE_OK) {
+        gateway = malloc(strlen(config->ipfs_gateway) + 1);
+        strncpy(gateway, config->ipfs_gateway, strlen(config->ipfs_gateway));
```

</details>

---
#### #222 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 36
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001974374
- **发布时间:** 2022-10-21T16:20:40Z

<details open>
<summary><b>英文原文</b></summary>

No, because `curl` and `libcurl` are accepted as-is after periods in markdown files.

</details>

<details>
<summary><b>中文翻译</b></summary>

不，因为 `curl` 和 `libcurl` 在 Markdown 文件中的句点之后被按原样接受。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -33,7 +33,7 @@ When you provide no additional details to cURL then cURL will:
 If cURL fails you'll be presented with an error message and a link to this page to the option most applicable to solving the issue.
 
 ### --ipfs-gateway argument
-You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. cURL won't fallback to the other options if the provided gateway didn't work.
+You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. CURL won't fallback to the other options if the provided gateway didn't work.
```

</details>

---
#### #223 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 789
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001990490
- **发布时间:** 2022-10-21T16:39:51Z

<details open>
<summary><b>英文原文</b></summary>

why don't you `strdup()` instead and avoid (the risk of) this mistake?

</details>

<details>
<summary><b>中文翻译</b></summary>

为什么不使用“strdup()”来避免这个错误（的风险）？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -686,22 +686,215 @@
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
+                    == CURLUE_OK) {
+        gateway = malloc(strlen(config->ipfs_gateway) + 1);
+        strncpy(gateway, config->ipfs_gateway, strlen(config->ipfs_gateway));
```

</details>

---
#### #224 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 788
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001991410
- **发布时间:** 2022-10-21T16:40:52Z

<details open>
<summary><b>英文原文</b></summary>

Yup, fixed.

</details>

<details>
<summary><b>中文翻译</b></summary>

是的，固定了。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -686,22 +686,215 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
+                    == CURLUE_OK) {
+        gateway = malloc(strlen(config->ipfs_gateway) + 1);
```

</details>

---
#### #225 — @markg85

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 36
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1002006781
- **发布时间:** 2022-10-21T16:59:12Z

<details open>
<summary><b>英文原文</b></summary>

Ohh sweet! Will change then :)

</details>

<details>
<summary><b>中文翻译</b></summary>

哦，甜甜的！然后会改变:)

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -33,7 +33,7 @@ When you provide no additional details to cURL then cURL will:
 If cURL fails you'll be presented with an error message and a link to this page to the option most applicable to solving the issue.
 
 ### --ipfs-gateway argument
-You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. cURL won't fallback to the other options if the provided gateway didn't work.
+You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. CURL won't fallback to the other options if the provided gateway didn't work.
```

</details>

---
#### #226 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 786
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1002199367
- **发布时间:** 2022-10-21T21:30:48Z

<details open>
<summary><b>英文原文</b></summary>

You might want `CURLU_GUESS_SCHEME` as a flag in the fourth argument, as that allows the URL to be specified without scheme and curl will then "guess" it. Like if you only provide an IP address without a leading `http://`.

</details>

<details>
<summary><b>中文翻译</b></summary>

您可能希望将“CURLU_GUESS_SCHEME”作为第四个参数中的标志，因为这允许在没有方案的情况下指定 URL，然后curl 将“猜测”它。就像您只提供一个不带前导“http://”的 IP 地址一样。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -686,22 +686,221 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
```

</details>

---
#### #227 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 786
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1002220165
- **发布时间:** 2022-10-21T22:20:38Z

<details open>
<summary><b>英文原文</b></summary>

Neat! Fixed! Thanks for the hint.

</details>

<details>
<summary><b>中文翻译</b></summary>

整洁的！固定的！谢谢你的提示。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -686,22 +686,221 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway, 0)
```

</details>

---
#### #228 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 712
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1024112153
- **发布时间:** 2022-11-16T14:54:32Z

<details open>
<summary><b>英文原文</b></summary>

if the environment variable is just a `""`, this line will access the buffer on index -1 == not good.

</details>

<details>
<summary><b>中文翻译</b></summary>

如果环境变量只是一个 `""`，则此行将访问索引 -1 == 上的缓冲区，这不好。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -687,22 +687,222 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
```

</details>

---
#### #229 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 730
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1024116538
- **发布时间:** 2022-11-16T14:57:00Z

<details open>
<summary><b>英文原文</b></summary>

Maybe using `file2string()` instead would make sense here?

</details>

<details>
<summary><b>中文翻译</b></summary>

也许在这里使用“file2string()”更有意义？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -687,22 +687,222 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
```

</details>

---
#### #230 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 797
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1024119676
- **发布时间:** 2022-11-16T14:58:49Z

<details open>
<summary><b>英文原文</b></summary>

why not just `strdup()` if that is what you want?

</details>

<details>
<summary><b>中文翻译</b></summary>

如果您想要的话，为什么不直接使用“strdup()”呢？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -687,22 +687,222 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway,
+                    CURLU_GUESS_SCHEME)
+                    == CURLUE_OK) {
+        gateway = malloc(strlen(config->ipfs_gateway) + 1);
+        if(!gateway) {
+          result = CURLE_BAD_FUNCTION_ARGUMENT;
+          goto clean;
+        }
+
+        strncpy(gateway, config->ipfs_gateway,
+                strlen(config->ipfs_gateway) + 1);
```

</details>

---
#### #231 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 797
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1030523759
- **发布时间:** 2022-11-23T14:38:07Z

<details open>
<summary><b>英文原文</b></summary>

Much better indeed! Thanx for the hint!

</details>

<details>
<summary><b>中文翻译</b></summary>

确实好多了！感谢您的提示！

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -687,22 +687,222 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway,
+                    CURLU_GUESS_SCHEME)
+                    == CURLUE_OK) {
+        gateway = malloc(strlen(config->ipfs_gateway) + 1);
+        if(!gateway) {
+          result = CURLE_BAD_FUNCTION_ARGUMENT;
+          goto clean;
+        }
+
+        strncpy(gateway, config->ipfs_gateway,
+                strlen(config->ipfs_gateway) + 1);
```

</details>

---
#### #232 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 848
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1030524177
- **发布时间:** 2022-11-23T14:38:30Z

<details open>
<summary><b>英文原文</b></summary>

Fixed. Neat!

</details>

<details>
<summary><b>中文翻译</b></summary>

固定的。整洁的！

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -687,22 +687,222 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
+      fclose(gateway_file);
+      return NULL;
+    }
+    fclose(gateway_file);
+
+    /* Replace the last char with \0 */
+    gateway_buffer[sizeof(gateway_buffer) - 1] = 0;
+
+    /* Replace first occurence of end of line with \0 */
+    gateway_buffer[strcspn(gateway_buffer, "\r")] = 0;
+    gateway_buffer[strcspn(gateway_buffer, "\n")] = 0;
+
+    if(strlen(gateway_buffer) > 1) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+
+      if(!gateway) {
+        return NULL;
+      }
+
+      return gateway;
+    }
+  }
+
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway,
+                    CURLU_GUESS_SCHEME)
+                    == CURLUE_OK) {
+        gateway = malloc(strlen(config->ipfs_gateway) + 1);
+        if(!gateway) {
+          result = CURLE_BAD_FUNCTION_ARGUMENT;
+          goto clean;
+        }
+
+        strncpy(gateway, config->ipfs_gateway,
+                strlen(config->ipfs_gateway) + 1);
+    }
+    else {
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      goto clean;
+    }
+  }
+  else {
+    gateway = ipfs_gateway();
+    if(!gateway) {
+      result = CURLE_FILE_COULDNT_READ_FILE;
+      goto clean;
+    }
+
+    if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+                    | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+      goto clean;
+    }
+  }
+
+  pathbuffer = aprintf("%s/%s", protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, url, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  if(curl_url_get(ipfsurl, CURLUPART_SCHEME, &protocol, CURLU_DEFAULT_SCHEME)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+
+clean:
+  if(gateway) {
+    curl_free(gateway);
+  }
+  if(cid) {
+    curl_free(cid);
+  }
+  if(pathbuffer) {
+    curl_free(pathbuffer);
+  }
```

</details>

---
#### #233 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 730
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1030532927
- **发布时间:** 2022-11-23T14:46:08Z

<details open>
<summary><b>英文原文</b></summary>

Interesting! I'll rewrite that part to use file2string. Thanx fore the hint (and the function)!

</details>

<details>
<summary><b>中文翻译</b></summary>

有趣的！我将重写该部分以使用 file2string。感谢前面的提示（和函数）！

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -687,22 +687,222 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", curlx_getenv("HOME"));
+  }
+
+  if(!ipfs_path) {
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    curl_free(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  curl_free(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char gateway_buffer[255];
+    if(!fgets(gateway_buffer, sizeof(gateway_buffer) - 1, gateway_file)) {
```

</details>

---
#### #234 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 712
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1030572161
- **发布时间:** 2022-11-23T15:19:37Z

<details open>
<summary><b>英文原文</b></summary>

Fixed (by changing it to `if(gateway && strlen(gateway)) {`)

</details>

<details>
<summary><b>中文翻译</b></summary>

已修复（将其更改为 `if(gateway && strlen(gateway)) {`）

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -687,22 +687,222 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
```

</details>

---
#### #235 — @jzakrzewski

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 712
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1030583056
- **发布时间:** 2022-11-23T15:28:30Z

<details open>
<summary><b>英文原文</b></summary>

That makes unnecessarily 2 `strlen` calls...

</details>

<details>
<summary><b>中文翻译</b></summary>

这使得不必要的 2 个“strlen”调用......

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -687,22 +687,222 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
```

</details>

---
#### #236 — @jzakrzewski ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 712
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1031204730
- **发布时间:** 2022-11-24T08:51:17Z

<details open>
<summary><b>英文原文</b></summary>

I'm not sure what curl style guide says, but `if(gateway && *gateway)` is one option. Otherwise there's also "the long option":
```c
if(gateway) {
  size_t len = strlen(gateway);
  bool add_slash = ((len > 0) && (gateway[len - 1] == '/')) ? FALSE : TRUE;
```
or some other similar combination.
In fact, hiere is a pre-existing example of something similar:
https://github.com/curl/curl/blob/c97ec984fb2bc919a3aa863e0476dffa377b184c/lib/curl_get_line.c#L43-L47

</details>

<details>
<summary><b>中文翻译</b></summary>

我不确定卷曲风格指南说什么，但“if(gateway && *gateway)”是一种选择。否则还有“长选项”：
````c
如果（网关）{
  size_t len = strlen(网关);
  bool add_slash = ((len > 0) && (gateway[len - 1] == '/')) ?假：真；
````
或其他一些类似的组合。
事实上，hiere 是一个预先存在的类似例子：
https://github.com/curl/curl/blob/c97ec984fb2bc919a3aa863e0476dffa377b184c/lib/curl_get_line.c#L43-L47

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -687,22 +687,222 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway;
+  char *ipfs_path;
+  char *gateway_composed_file_path;
+  FILE *gateway_file;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway) {
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
```

</details>

---
#### #237 — @ShadowJonathan ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 51
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1085410489
- **发布时间:** 2023-01-24T14:34:47Z

<details open>
<summary><b>英文原文</b></summary>

```suggestion
If you trust this behavior from your gateway of choice then passing the `-L` option will follow the redirect.
```

</details>

<details>
<summary><b>中文翻译</b></summary>

``建议
如果您信任所选网关的此行为，则传递“-L”选项将遵循重定向。
````

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
+
+In IPFS there are two protocols. IPFS and IPNS (their workings are explained in detail [here](https://docs.ipfs.tech/concepts/)). The ideal way to access data on the IPFS network is trough those protocols. For example to access the Big Buck Bunny video the ideal way to access it is like: `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+## IPFS and IPNS protocol handling
+There are various ways to access data from the IPFS network. One such way is through the concept of public "[gateways](https://docs.ipfs.tech/concepts/ipfs-gateway/#overview)". The short version is that entities can offer gateway services. An example here that is hosted by Protocol Labs (who also makes IPFS) is `dweb.link` and `ipfs.io`. Both sites expose gateway functionality. Getting a file through `ipfs.io` looks like this: `https://ipfs.io/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+If you were to be [running your own IPFS node](https://docs.ipfs.tech/how-to/command-line-quick-start/) then you, by default, also have a [local gateway](https://docs.ipfs.tech/concepts/ipfs-gateway/#gateway-providers) running. In it's default configuration the earlier example would then also work in this link: `http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+## cURL handling of the IPFS protocols
+The IPFS integration in cURL hides this gateway logic for you. So instead of providing a full url to a file on IPFS like this:
+```
+curl http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+```
+
+You can provide it with the IPFS protocol instead:
+```
+curl ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+```
+
+With the IPFS protocol way of asking a file, cURL still needs to know the gateway. curl essentially just rewrites the IPFS based URL to a gateway URL.
+
+### IPFS_GATEWAY environment variable
+If the `IPFS_GATEWAY` environment variable is found, it's value is used as gateway.
+
+### Automatic gateway detection
+When you provide no additional details to cURL then cURL will:
+
+1. First look for the `IPFS_GATEWAY` environment variable and use that if it's set.
+2. Look for the file: `~/.ipfs/gateway`. If it can find that file then it means that you have a local gateway running and that file contains the URL to your local gateway.
+
+If cURL fails you'll be presented with an error message and a link to this page to the option most applicable to solving the issue.
+
+### --ipfs-gateway argument
+You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. curl won't fallback to the other options if the provided gateway didn't work.
+
+## Gateway redirects
+A gateway could redirect to another place. For example, `dweb.link` redirects [path based](https://docs.ipfs.tech/how-to/address-ipfs-on-web/#path-gateway) requests to [subdomain based](https://docs.ipfs.tech/how-to/address-ipfs-on-web/#subdomain-gateway) ones. So a request to:
+```
+curl ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi --ipfs-gateway https://dweb.link
+```
+Which would be translated to:
+```
+https://dweb.link/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
+```
+Will redirect to:
+```
+https://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi.ipfs.dweb.link
+```
+If you thrust this behavior from your gateway of choice then passing the `-L` option will follow the redirect.
```

</details>

---
#### #238 — @bagder

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 12
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1280166890
- **发布时间:** 2023-08-01T06:35:29Z

<details open>
<summary><b>英文原文</b></summary>

```suggestion
Specifies which gateway to use for ipfs and ipns URLs.
```

</details>

<details>
<summary><b>中文翻译</b></summary>

``建议
指定 ipfs 和 ipns URL 使用哪个网关。
````

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,37 @@
+c: Copyright (C) 2023, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 8.1.3
+See-also: help manual
+Category: ipfs
+Example: --ipfs-gateway $URL ipfs://
+Multi: single
+---
+Specifies which gateway to use for resolving ipfs:// and ipns://.
```

</details>

---
#### #239 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 776
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1280169191
- **发布时间:** 2023-08-01T06:38:36Z

<details open>
<summary><b>英文原文</b></summary>

```suggestion
 * Rewrite ipfs://<cid> and ipns://<cid> to a HTTP(S)
```

</details>

<details>
<summary><b>中文翻译</b></summary>

``建议
 * 将 ipfs://<cid> 和 ipns://<cid> 重写为 HTTP(S)
````

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -693,30 +693,231 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway = NULL;
+  char *ipfs_path = NULL;
+  char *gateway_composed_file_path = NULL;
+  FILE *gateway_file = NULL;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway && strlen(gateway)) {
+    char *composed_gateway = NULL;
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    composed_gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    Curl_safefree(gateway);
+    gateway = aprintf("%s", composed_gateway);
+    Curl_safefree(composed_gateway);
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    char *home = NULL;
+    home = curlx_getenv("HOME");
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", home);
+    Curl_safefree(home);
+  }
+
+  if(!ipfs_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  Curl_safefree(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char *gateway_buffer = NULL;
+
+    if((PARAM_OK == file2string(&gateway_buffer, gateway_file)) &&
+       gateway_buffer) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      Curl_safefree(gateway_buffer);
+    }
+
+    if(gateway_file)
+      fclose(gateway_file);
+
+    if(!gateway) {
+      Curl_safefree(gateway);
+      Curl_safefree(ipfs_path);
+      return NULL;
+    }
+
+    Curl_safefree(ipfs_path);
+    return gateway;
+  }
+
+  Curl_safefree(gateway);
+  Curl_safefree(ipfs_path);
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
```

</details>

---
#### #240 — @bagder

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 789
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1280171758
- **发布时间:** 2023-08-01T06:41:49Z

<details open>
<summary><b>英文原文</b></summary>

if normally just do `if(ret)` for error condition checks.

</details>

<details>
<summary><b>中文翻译</b></summary>

if 通常只执行 `if(ret)` 来检查错误条件。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -693,30 +693,231 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway = NULL;
+  char *ipfs_path = NULL;
+  char *gateway_composed_file_path = NULL;
+  FILE *gateway_file = NULL;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway && strlen(gateway)) {
+    char *composed_gateway = NULL;
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    composed_gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    Curl_safefree(gateway);
+    gateway = aprintf("%s", composed_gateway);
+    Curl_safefree(composed_gateway);
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    char *home = NULL;
+    home = curlx_getenv("HOME");
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", home);
+    Curl_safefree(home);
+  }
+
+  if(!ipfs_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  Curl_safefree(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char *gateway_buffer = NULL;
+
+    if((PARAM_OK == file2string(&gateway_buffer, gateway_file)) &&
+       gateway_buffer) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      Curl_safefree(gateway_buffer);
+    }
+
+    if(gateway_file)
+      fclose(gateway_file);
+
+    if(!gateway) {
+      Curl_safefree(gateway);
+      Curl_safefree(ipfs_path);
+      return NULL;
+    }
+
+    Curl_safefree(ipfs_path);
+    return gateway;
+  }
+
+  Curl_safefree(gateway);
+  Curl_safefree(ipfs_path);
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to be a normal
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, const char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  CURLUcode ret = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+  if(ret != CURLUE_OK) {
```

</details>

---
#### #241 — @markg85

- **类型:** 行内评论
- **文件:** `docs/cmdline-opts/ipfs-gateway.d`
- **行:** 6
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1285244035
- **发布时间:** 2023-08-06T17:29:36Z

<details open>
<summary><b>英文原文</b></summary>

8.3.0?

</details>

<details>
<summary><b>中文翻译</b></summary>

8.3.0？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,37 @@
+c: Copyright (C) 2023, Mark Gaiser, <mark.gaiser@protocol.ai>
+SPDX-License-Identifier: curl
+Long: ipfs-gateway
+Arg: <URL>
+Help: Defines the gateway to handle IPFS protocol requests.
+Added: 8.1.3
```

</details>

---
#### #242 — @bagder

- **类型:** 行内评论
- **文件:** `.github/scripts/spellcheck.words`
- **行:** 387
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1295518052
- **发布时间:** 2023-08-16T07:56:11Z

<details open>
<summary><b>英文原文</b></summary>

What is this for?

</details>

<details>
<summary><b>中文翻译</b></summary>

这是做什么用的？

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -378,6 +384,7 @@ kqueue
 Krb
 krb
 Kubernetes
+KUBO
```

</details>

---
#### #243 — @markg85

- **类型:** 行内评论
- **文件:** `.github/scripts/spellcheck.words`
- **行:** 352
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1295556519
- **发布时间:** 2023-08-16T08:27:11Z

<details open>
<summary><b>英文原文</b></summary>

I'm all ears. No clue anymore on how to get the CI/CD to not choke on this one.

</details>

<details>
<summary><b>中文翻译</b></summary>

我洗耳恭听。不知道如何让 CI/CD 不被这个问题噎住。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -344,6 +344,12 @@ interoperable
 interoperates
 IoT
 ipadOS
+IPFS
+ipfs
+IPNS
+ipns
+trustless
+bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi
```

</details>

---
#### #244 — @github-advanced-security[bot] ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 943
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1298458881
- **发布时间:** 2023-08-18T13:33:09Z

<details open>
<summary><b>英文原文</b></summary>

## Potentially uninitialized local variable

The variable [proto](1) may not be initialized at this access.

[Show more details](https://github.com/curl/curl/security/code-scanning/276)

</details>

<details>
<summary><b>中文翻译</b></summary>

## 可能未初始化的局部变量

变量[proto](1) 在此访问时可能不会被初始化。

[显示更多详细信息](https://github.com/curl/curl/security/code-scanning/276)

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -699,30 +699,258 @@
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway = NULL;
+  char *ipfs_path = NULL;
+  char *gateway_composed_file_path = NULL;
+  FILE *gateway_file = NULL;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway && strlen(gateway)) {
+    char *composed_gateway = NULL;
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    composed_gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    Curl_safefree(gateway);
+    gateway = aprintf("%s", composed_gateway);
+    Curl_safefree(composed_gateway);
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    char *home = NULL;
+    home = curlx_getenv("HOME");
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", home);
+    Curl_safefree(home);
+  }
+
+  if(!ipfs_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  Curl_safefree(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char *gateway_buffer = NULL;
+
+    if((PARAM_OK == file2string(&gateway_buffer, gateway_file)) &&
+       gateway_buffer) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      Curl_safefree(gateway_buffer);
+    }
+
+    if(gateway_file)
+      fclose(gateway_file);
+
+    if(!gateway) {
+      Curl_safefree(gateway);
+      Curl_safefree(ipfs_path);
+      return NULL;
+    }
+
+    Curl_safefree(ipfs_path);
+    return gateway;
+  }
+
+  Curl_safefree(gateway);
+  Curl_safefree(ipfs_path);
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to a HTTP(S)
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, const char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  CURLUcode urlGetResult;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  if(!ipfsurl) {
+    result = CURLE_FAILED_INIT;
+    goto clean;
+  }
+
+  urlGetResult = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+
+  if(urlGetResult) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway,
+                    CURLU_GUESS_SCHEME)
+                    == CURLUE_OK) {
+      gateway = strdup(config->ipfs_gateway);
+      if(!gateway) {
+        result = CURLE_URL_MALFORMAT;
+        goto clean;
+      }
+
+    }
+    else {
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      goto clean;
+    }
+  }
+  else {
+    gateway = ipfs_gateway();
+    if(!gateway) {
+      result = CURLE_FILE_COULDNT_READ_FILE;
+      goto clean;
+    }
+
+    if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+                    | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+      goto clean;
+    }
+  }
+
+  pathbuffer = aprintf("%s/%s", protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  /* Free whatever it has now, rewriting is next */
+  Curl_safefree(*url);
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, url, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+
+clean:
+  curl_free(gateway);
+  curl_free(cid);
+  curl_free(pathbuffer);
+
+  if(ipfsurl) {
+    curl_url_cleanup(ipfsurl);
+  }
+
+  switch(result) {
+  case CURLE_URL_MALFORMAT:
+    helpf(stderr, "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Gateway-file-and-"
+          "environment-variable for more "
+          "information for more information");
+    break;
+  case CURLE_FILE_COULDNT_READ_FILE:
+    helpf(stderr, "IPFS automatic gateway detection "
+          "failure. Visit https://curl.se/docs/"
+          "ipfs.html#Malformed-gateway-URL for "
+          "more information for more "
+          "information");
+    break;
+  case CURLE_BAD_FUNCTION_ARGUMENT:
+    helpf(stderr, "--ipfs-gateway argument results in "
+          "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Malformed-gateway-URL "
+          "for more information for more "
+          "information");
+    break;
+  default:
+    break;
+  }
+
+  return result;
+}
+
 /*
  * Return the protocol token for the scheme used in the given URL
  */
-static const char *url_proto(char *url)
+static CURLcode url_proto(char **url,
+                          struct OperationConfig *config,
+                          char **scheme)
 {
+  CURLcode result = CURLE_OK;
   CURLU *uh = curl_url();
-  const char *proto = NULL;
+  char *proto;
+  char *schemep = NULL;
+  *scheme = NULL;
 
   if(uh) {
-    if(url) {
-      if(!curl_url_set(uh, CURLUPART_URL, url,
-                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)) {
-        char *schemep = NULL;
-        if(!curl_url_get(uh, CURLUPART_SCHEME, &schemep,
-                         CURLU_DEFAULT_SCHEME) &&
-           schemep) {
-          proto = proto_token(schemep);
-          curl_free(schemep);
+    if(*url) {
+      if(!curl_url_set(uh, CURLUPART_URL, *url,
+                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME) &&
+         !curl_url_get(uh, CURLUPART_SCHEME, &schemep,
+                       CURLU_DEFAULT_SCHEME)) {
+        if(curl_strequal(schemep, "ipfs") ||
+           curl_strequal(schemep, "ipns")) {
+          result = ipfs_url_rewrite(uh, schemep, url, config);
+          if(!result) {
+            proto = strdup(schemep);
+            if(!proto)
+              goto nomem;
+          }
+        }
+        else {
+          const char *p = proto_token(schemep);
+          if(p) {
+            proto = strdup(p);
+            if(!proto)
+              goto nomem;
+          }
+          else
+            result = CURLE_UNSUPPORTED_PROTOCOL;
         }
       }
     }
     curl_url_cleanup(uh);
+    curl_free(schemep);
   }
-  return proto? proto: "???";   /* Never match if not found. */
+
+  if(!proto) {
```

</details>

---
#### #245 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 943
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1298464201
- **发布时间:** 2023-08-18T13:38:10Z

<details open>
<summary><b>英文原文</b></summary>

Ha :) I fixed another one of those but missed the second one. Fixed.

</details>

<details>
<summary><b>中文翻译</b></summary>

哈:)我修复了其中的另一个，但错过了第二个。固定的。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -699,30 +699,258 @@
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway = NULL;
+  char *ipfs_path = NULL;
+  char *gateway_composed_file_path = NULL;
+  FILE *gateway_file = NULL;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway && strlen(gateway)) {
+    char *composed_gateway = NULL;
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    composed_gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    Curl_safefree(gateway);
+    gateway = aprintf("%s", composed_gateway);
+    Curl_safefree(composed_gateway);
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    char *home = NULL;
+    home = curlx_getenv("HOME");
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", home);
+    Curl_safefree(home);
+  }
+
+  if(!ipfs_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  Curl_safefree(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char *gateway_buffer = NULL;
+
+    if((PARAM_OK == file2string(&gateway_buffer, gateway_file)) &&
+       gateway_buffer) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      Curl_safefree(gateway_buffer);
+    }
+
+    if(gateway_file)
+      fclose(gateway_file);
+
+    if(!gateway) {
+      Curl_safefree(gateway);
+      Curl_safefree(ipfs_path);
+      return NULL;
+    }
+
+    Curl_safefree(ipfs_path);
+    return gateway;
+  }
+
+  Curl_safefree(gateway);
+  Curl_safefree(ipfs_path);
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to a HTTP(S)
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, const char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  CURLUcode urlGetResult;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  if(!ipfsurl) {
+    result = CURLE_FAILED_INIT;
+    goto clean;
+  }
+
+  urlGetResult = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+
+  if(urlGetResult) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway,
+                    CURLU_GUESS_SCHEME)
+                    == CURLUE_OK) {
+      gateway = strdup(config->ipfs_gateway);
+      if(!gateway) {
+        result = CURLE_URL_MALFORMAT;
+        goto clean;
+      }
+
+    }
+    else {
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      goto clean;
+    }
+  }
+  else {
+    gateway = ipfs_gateway();
+    if(!gateway) {
+      result = CURLE_FILE_COULDNT_READ_FILE;
+      goto clean;
+    }
+
+    if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+                    | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+      goto clean;
+    }
+  }
+
+  pathbuffer = aprintf("%s/%s", protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  /* Free whatever it has now, rewriting is next */
+  Curl_safefree(*url);
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, url, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+
+clean:
+  curl_free(gateway);
+  curl_free(cid);
+  curl_free(pathbuffer);
+
+  if(ipfsurl) {
+    curl_url_cleanup(ipfsurl);
+  }
+
+  switch(result) {
+  case CURLE_URL_MALFORMAT:
+    helpf(stderr, "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Gateway-file-and-"
+          "environment-variable for more "
+          "information for more information");
+    break;
+  case CURLE_FILE_COULDNT_READ_FILE:
+    helpf(stderr, "IPFS automatic gateway detection "
+          "failure. Visit https://curl.se/docs/"
+          "ipfs.html#Malformed-gateway-URL for "
+          "more information for more "
+          "information");
+    break;
+  case CURLE_BAD_FUNCTION_ARGUMENT:
+    helpf(stderr, "--ipfs-gateway argument results in "
+          "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Malformed-gateway-URL "
+          "for more information for more "
+          "information");
+    break;
+  default:
+    break;
+  }
+
+  return result;
+}
+
 /*
  * Return the protocol token for the scheme used in the given URL
  */
-static const char *url_proto(char *url)
+static CURLcode url_proto(char **url,
+                          struct OperationConfig *config,
+                          char **scheme)
 {
+  CURLcode result = CURLE_OK;
   CURLU *uh = curl_url();
-  const char *proto = NULL;
+  char *proto;
+  char *schemep = NULL;
+  *scheme = NULL;
 
   if(uh) {
-    if(url) {
-      if(!curl_url_set(uh, CURLUPART_URL, url,
-                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)) {
-        char *schemep = NULL;
-        if(!curl_url_get(uh, CURLUPART_SCHEME, &schemep,
-                         CURLU_DEFAULT_SCHEME) &&
-           schemep) {
-          proto = proto_token(schemep);
-          curl_free(schemep);
+    if(*url) {
+      if(!curl_url_set(uh, CURLUPART_URL, *url,
+                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME) &&
+         !curl_url_get(uh, CURLUPART_SCHEME, &schemep,
+                       CURLU_DEFAULT_SCHEME)) {
+        if(curl_strequal(schemep, "ipfs") ||
+           curl_strequal(schemep, "ipns")) {
+          result = ipfs_url_rewrite(uh, schemep, url, config);
+          if(!result) {
+            proto = strdup(schemep);
+            if(!proto)
+              goto nomem;
+          }
+        }
+        else {
+          const char *p = proto_token(schemep);
+          if(p) {
+            proto = strdup(p);
+            if(!proto)
+              goto nomem;
+          }
+          else
+            result = CURLE_UNSUPPORTED_PROTOCOL;
         }
       }
     }
     curl_url_cleanup(uh);
+    curl_free(schemep);
   }
-  return proto? proto: "???";   /* Never match if not found. */
+
+  if(!proto) {
```

</details>

---
#### #246 — @bagder ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 936
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1299241653
- **发布时间:** 2023-08-19T19:05:24Z

<details open>
<summary><b>英文原文</b></summary>

To me, it seems nicer to return a token for these new schemes as well. Then you can keep the token approach elsewhere and avoid going back to (safe) string compares everywhere.

</details>

<details>
<summary><b>中文翻译</b></summary>

对我来说，为这些新方案返回一个令牌似乎更好。然后，您可以在其他地方保留令牌方法，并避免在任何地方返回（安全）字符串比较。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -699,30 +709,257 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway = NULL;
+  char *ipfs_path = NULL;
+  char *gateway_composed_file_path = NULL;
+  FILE *gateway_file = NULL;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway && strlen(gateway)) {
+    char *composed_gateway = NULL;
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    composed_gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    Curl_safefree(gateway);
+    gateway = aprintf("%s", composed_gateway);
+    Curl_safefree(composed_gateway);
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    char *home = NULL;
+    home = curlx_getenv("HOME");
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", home);
+    Curl_safefree(home);
+  }
+
+  if(!ipfs_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  Curl_safefree(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char *gateway_buffer = NULL;
+
+    if((PARAM_OK == file2string(&gateway_buffer, gateway_file)) &&
+       gateway_buffer) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      Curl_safefree(gateway_buffer);
+    }
+
+    if(gateway_file)
+      fclose(gateway_file);
+
+    if(!gateway) {
+      Curl_safefree(gateway);
+      Curl_safefree(ipfs_path);
+      return NULL;
+    }
+
+    Curl_safefree(ipfs_path);
+    return gateway;
+  }
+
+  Curl_safefree(gateway);
+  Curl_safefree(ipfs_path);
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to a HTTP(S)
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, const char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  CURLUcode urlGetResult;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  if(!ipfsurl) {
+    result = CURLE_FAILED_INIT;
+    goto clean;
+  }
+
+  urlGetResult = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+
+  if(urlGetResult) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway,
+                    CURLU_GUESS_SCHEME)
+                    == CURLUE_OK) {
+      gateway = strdup(config->ipfs_gateway);
+      if(!gateway) {
+        result = CURLE_URL_MALFORMAT;
+        goto clean;
+      }
+
+    }
+    else {
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      goto clean;
+    }
+  }
+  else {
+    gateway = ipfs_gateway();
+    if(!gateway) {
+      result = CURLE_FILE_COULDNT_READ_FILE;
+      goto clean;
+    }
+
+    if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+                    | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+      goto clean;
+    }
+  }
+
+  pathbuffer = aprintf("%s/%s", protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  /* Free whatever it has now, rewriting is next */
+  Curl_safefree(*url);
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, url, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+
+clean:
+  curl_free(gateway);
+  curl_free(cid);
+  curl_free(pathbuffer);
+
+  if(ipfsurl) {
+    curl_url_cleanup(ipfsurl);
+  }
+
+  switch(result) {
+  case CURLE_URL_MALFORMAT:
+    helpf(stderr, "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Gateway-file-and-"
+          "environment-variable for more "
+          "information for more information");
+    break;
+  case CURLE_FILE_COULDNT_READ_FILE:
+    helpf(stderr, "IPFS automatic gateway detection "
+          "failure. Visit https://curl.se/docs/"
+          "ipfs.html#Malformed-gateway-URL for "
+          "more information for more "
+          "information");
+    break;
+  case CURLE_BAD_FUNCTION_ARGUMENT:
+    helpf(stderr, "--ipfs-gateway argument results in "
+          "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Malformed-gateway-URL "
+          "for more information for more "
+          "information");
+    break;
+  default:
+    break;
+  }
+
+  return result;
+}
+
 /*
  * Return the protocol token for the scheme used in the given URL
  */
-static const char *url_proto(char *url)
+static CURLcode url_proto(char **url,
+                          struct OperationConfig *config,
+                          char **scheme)
 {
+  CURLcode result = CURLE_OK;
   CURLU *uh = curl_url();
-  const char *proto = NULL;
+  char *proto = NULL;
+  char *schemep = NULL;
+  *scheme = NULL;
 
   if(uh) {
-    if(url) {
-      if(!curl_url_set(uh, CURLUPART_URL, url,
-                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)) {
-        char *schemep = NULL;
-        if(!curl_url_get(uh, CURLUPART_SCHEME, &schemep,
-                         CURLU_DEFAULT_SCHEME) &&
-           schemep) {
-          proto = proto_token(schemep);
-          curl_free(schemep);
+    if(*url) {
+      if(!curl_url_set(uh, CURLUPART_URL, *url,
+                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME) &&
+         !curl_url_get(uh, CURLUPART_SCHEME, &schemep,
+                       CURLU_DEFAULT_SCHEME)) {
+        if(curl_strequal(schemep, "ipfs") ||
+           curl_strequal(schemep, "ipns")) {
+          result = ipfs_url_rewrite(uh, schemep, url, config);
+          proto = strdup(schemep);
+          if(!proto)
+            goto nomem;
+        }
+        else {
+          const char *p = proto_token(schemep);
```

</details>

---
#### #247 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 1774
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1299242655
- **发布时间:** 2023-08-19T19:16:46Z

<details open>
<summary><b>英文原文</b></summary>

Yeah, that was my assumption too. That turned out false.
There are some build nodes in one of the many previous buids from today that just fail on that. Believe me, i'm not making these changes for fun anymore.

</details>

<details>
<summary><b>中文翻译</b></summary>

是的，这也是我的假设。结果证明这是错误的。
今天的许多先前构建之一中的一些构建节点只是失败了。相信我，我不再为了好玩而做出这些改变。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -1521,27 +1769,30 @@ static CURLcode single_transfer(struct GlobalConfig *global,
         my_setopt_str(curl, CURLOPT_KEYPASSWD, config->key_passwd);
         my_setopt_str(curl, CURLOPT_PROXY_KEYPASSWD, config->proxy_key_passwd);
 
-        if(use_proto == proto_scp || use_proto == proto_sftp) {
-
-          /* SSH and SSL private key uses same command-line option */
-          /* new in libcurl 7.16.1 */
-          my_setopt_str(curl, CURLOPT_SSH_PRIVATE_KEYFILE, config->key);
-          /* new in libcurl 7.16.1 */
-          my_setopt_str(curl, CURLOPT_SSH_PUBLIC_KEYFILE, config->pubkey);
-
-          /* new in libcurl 7.17.1: SSH host key md5 checking allows us
-             to fail if we are not talking to who we think we should */
-          my_setopt_str(curl, CURLOPT_SSH_HOST_PUBLIC_KEY_MD5,
-                        config->hostpubmd5);
-
-          /* new in libcurl 7.80.0: SSH host key sha256 checking allows us
-             to fail if we are not talking to who we think we should */
-          my_setopt_str(curl, CURLOPT_SSH_HOST_PUBLIC_KEY_SHA256,
-              config->hostpubsha256);
-
-          /* new in libcurl 7.56.0 */
-          if(config->ssh_compression)
-            my_setopt(curl, CURLOPT_SSH_COMPRESSION, 1L);
+        if(proto) {
+          if(Tool_safecmp(proto, (char *) proto_scp) ||
+              Tool_safecmp(proto, (char *) proto_sftp)) {
```

</details>

---
#### #248 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 936
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1299242964
- **发布时间:** 2023-08-19T19:20:45Z

<details open>
<summary><b>英文原文</b></summary>

Will try that, it would be cleaner.

</details>

<details>
<summary><b>中文翻译</b></summary>

会尝试一下，它会更干净。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -699,30 +709,257 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway = NULL;
+  char *ipfs_path = NULL;
+  char *gateway_composed_file_path = NULL;
+  FILE *gateway_file = NULL;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway && strlen(gateway)) {
+    char *composed_gateway = NULL;
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    composed_gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    Curl_safefree(gateway);
+    gateway = aprintf("%s", composed_gateway);
+    Curl_safefree(composed_gateway);
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    char *home = NULL;
+    home = curlx_getenv("HOME");
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", home);
+    Curl_safefree(home);
+  }
+
+  if(!ipfs_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  Curl_safefree(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char *gateway_buffer = NULL;
+
+    if((PARAM_OK == file2string(&gateway_buffer, gateway_file)) &&
+       gateway_buffer) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      Curl_safefree(gateway_buffer);
+    }
+
+    if(gateway_file)
+      fclose(gateway_file);
+
+    if(!gateway) {
+      Curl_safefree(gateway);
+      Curl_safefree(ipfs_path);
+      return NULL;
+    }
+
+    Curl_safefree(ipfs_path);
+    return gateway;
+  }
+
+  Curl_safefree(gateway);
+  Curl_safefree(ipfs_path);
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to a HTTP(S)
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, const char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  CURLUcode urlGetResult;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  if(!ipfsurl) {
+    result = CURLE_FAILED_INIT;
+    goto clean;
+  }
+
+  urlGetResult = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+
+  if(urlGetResult) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway,
+                    CURLU_GUESS_SCHEME)
+                    == CURLUE_OK) {
+      gateway = strdup(config->ipfs_gateway);
+      if(!gateway) {
+        result = CURLE_URL_MALFORMAT;
+        goto clean;
+      }
+
+    }
+    else {
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      goto clean;
+    }
+  }
+  else {
+    gateway = ipfs_gateway();
+    if(!gateway) {
+      result = CURLE_FILE_COULDNT_READ_FILE;
+      goto clean;
+    }
+
+    if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+                    | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+      goto clean;
+    }
+  }
+
+  pathbuffer = aprintf("%s/%s", protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  /* Free whatever it has now, rewriting is next */
+  Curl_safefree(*url);
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, url, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+
+clean:
+  curl_free(gateway);
+  curl_free(cid);
+  curl_free(pathbuffer);
+
+  if(ipfsurl) {
+    curl_url_cleanup(ipfsurl);
+  }
+
+  switch(result) {
+  case CURLE_URL_MALFORMAT:
+    helpf(stderr, "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Gateway-file-and-"
+          "environment-variable for more "
+          "information for more information");
+    break;
+  case CURLE_FILE_COULDNT_READ_FILE:
+    helpf(stderr, "IPFS automatic gateway detection "
+          "failure. Visit https://curl.se/docs/"
+          "ipfs.html#Malformed-gateway-URL for "
+          "more information for more "
+          "information");
+    break;
+  case CURLE_BAD_FUNCTION_ARGUMENT:
+    helpf(stderr, "--ipfs-gateway argument results in "
+          "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Malformed-gateway-URL "
+          "for more information for more "
+          "information");
+    break;
+  default:
+    break;
+  }
+
+  return result;
+}
+
 /*
  * Return the protocol token for the scheme used in the given URL
  */
-static const char *url_proto(char *url)
+static CURLcode url_proto(char **url,
+                          struct OperationConfig *config,
+                          char **scheme)
 {
+  CURLcode result = CURLE_OK;
   CURLU *uh = curl_url();
-  const char *proto = NULL;
+  char *proto = NULL;
+  char *schemep = NULL;
+  *scheme = NULL;
 
   if(uh) {
-    if(url) {
-      if(!curl_url_set(uh, CURLUPART_URL, url,
-                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)) {
-        char *schemep = NULL;
-        if(!curl_url_get(uh, CURLUPART_SCHEME, &schemep,
-                         CURLU_DEFAULT_SCHEME) &&
-           schemep) {
-          proto = proto_token(schemep);
-          curl_free(schemep);
+    if(*url) {
+      if(!curl_url_set(uh, CURLUPART_URL, *url,
+                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME) &&
+         !curl_url_get(uh, CURLUPART_SCHEME, &schemep,
+                       CURLU_DEFAULT_SCHEME)) {
+        if(curl_strequal(schemep, "ipfs") ||
+           curl_strequal(schemep, "ipns")) {
+          result = ipfs_url_rewrite(uh, schemep, url, config);
+          proto = strdup(schemep);
+          if(!proto)
+            goto nomem;
+        }
+        else {
+          const char *p = proto_token(schemep);
```

</details>

---
#### #249 — @markg85 ★ 高质量评论

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 936
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1299255734
- **发布时间:** 2023-08-19T20:26:21Z

<details open>
<summary><b>英文原文</b></summary>

Done. I did this in the past but failed because i couldn't find where you define the actual list of supported protocols. Found that now, we'll fix the build as much as possible on this approach instead. Much cleaner.

</details>

<details>
<summary><b>中文翻译</b></summary>

很高兴知道，这会节省下一次的推力；）

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -699,30 +709,257 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway = NULL;
+  char *ipfs_path = NULL;
+  char *gateway_composed_file_path = NULL;
+  FILE *gateway_file = NULL;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway && strlen(gateway)) {
+    char *composed_gateway = NULL;
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    composed_gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    Curl_safefree(gateway);
+    gateway = aprintf("%s", composed_gateway);
+    Curl_safefree(composed_gateway);
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    char *home = NULL;
+    home = curlx_getenv("HOME");
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", home);
+    Curl_safefree(home);
+  }
+
+  if(!ipfs_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  Curl_safefree(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char *gateway_buffer = NULL;
+
+    if((PARAM_OK == file2string(&gateway_buffer, gateway_file)) &&
+       gateway_buffer) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      Curl_safefree(gateway_buffer);
+    }
+
+    if(gateway_file)
+      fclose(gateway_file);
+
+    if(!gateway) {
+      Curl_safefree(gateway);
+      Curl_safefree(ipfs_path);
+      return NULL;
+    }
+
+    Curl_safefree(ipfs_path);
+    return gateway;
+  }
+
+  Curl_safefree(gateway);
+  Curl_safefree(ipfs_path);
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to a HTTP(S)
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, const char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  CURLUcode urlGetResult;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  if(!ipfsurl) {
+    result = CURLE_FAILED_INIT;
+    goto clean;
+  }
+
+  urlGetResult = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+
+  if(urlGetResult) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway,
+                    CURLU_GUESS_SCHEME)
+                    == CURLUE_OK) {
+      gateway = strdup(config->ipfs_gateway);
+      if(!gateway) {
+        result = CURLE_URL_MALFORMAT;
+        goto clean;
+      }
+
+    }
+    else {
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      goto clean;
+    }
+  }
+  else {
+    gateway = ipfs_gateway();
+    if(!gateway) {
+      result = CURLE_FILE_COULDNT_READ_FILE;
+      goto clean;
+    }
+
+    if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+                    | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+      goto clean;
+    }
+  }
+
+  pathbuffer = aprintf("%s/%s", protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  /* Free whatever it has now, rewriting is next */
+  Curl_safefree(*url);
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, url, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+
+clean:
+  curl_free(gateway);
+  curl_free(cid);
+  curl_free(pathbuffer);
+
+  if(ipfsurl) {
+    curl_url_cleanup(ipfsurl);
+  }
+
+  switch(result) {
+  case CURLE_URL_MALFORMAT:
+    helpf(stderr, "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Gateway-file-and-"
+          "environment-variable for more "
+          "information for more information");
+    break;
+  case CURLE_FILE_COULDNT_READ_FILE:
+    helpf(stderr, "IPFS automatic gateway detection "
+          "failure. Visit https://curl.se/docs/"
+          "ipfs.html#Malformed-gateway-URL for "
+          "more information for more "
+          "information");
+    break;
+  case CURLE_BAD_FUNCTION_ARGUMENT:
+    helpf(stderr, "--ipfs-gateway argument results in "
+          "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Malformed-gateway-URL "
+          "for more information for more "
+          "information");
+    break;
+  default:
+    break;
+  }
+
+  return result;
+}
+
 /*
  * Return the protocol token for the scheme used in the given URL
  */
-static const char *url_proto(char *url)
+static CURLcode url_proto(char **url,
+                          struct OperationConfig *config,
+                          char **scheme)
 {
+  CURLcode result = CURLE_OK;
   CURLU *uh = curl_url();
-  const char *proto = NULL;
+  char *proto = NULL;
+  char *schemep = NULL;
+  *scheme = NULL;
 
   if(uh) {
-    if(url) {
-      if(!curl_url_set(uh, CURLUPART_URL, url,
-                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)) {
-        char *schemep = NULL;
-        if(!curl_url_get(uh, CURLUPART_SCHEME, &schemep,
-                         CURLU_DEFAULT_SCHEME) &&
-           schemep) {
-          proto = proto_token(schemep);
-          curl_free(schemep);
+    if(*url) {
+      if(!curl_url_set(uh, CURLUPART_URL, *url,
+                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME) &&
+         !curl_url_get(uh, CURLUPART_SCHEME, &schemep,
+                       CURLU_DEFAULT_SCHEME)) {
+        if(curl_strequal(schemep, "ipfs") ||
+           curl_strequal(schemep, "ipns")) {
+          result = ipfs_url_rewrite(uh, schemep, url, config);
+          proto = strdup(schemep);
+          if(!proto)
+            goto nomem;
+        }
+        else {
+          const char *p = proto_token(schemep);
```

</details>

---
#### #250 — @bagder

- **类型:** 行内评论
- **文件:** `docs/options-in-versions`
- **行:** 100
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1328392310
- **发布时间:** 2023-09-18T08:25:26Z

<details open>
<summary><b>英文原文</b></summary>

8.4.0 here as well.

</details>

<details>
<summary><b>中文翻译</b></summary>

8.4.0 也在这里。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -97,6 +97,7 @@
 --http3                              7.66.0
 --http3-only                         7.88.0
 --ignore-content-length              7.14.1
+--ipfs-gateway                       8.3.0
```

</details>

---
#### #251 — @markg85

- **类型:** 行内评论
- **文件:** `src/tool_operate.c`
- **行:** 888
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1331255308
- **发布时间:** 2023-09-20T08:41:43Z

<details open>
<summary><b>英文原文</b></summary>

Ok, marking it as resolved. Nothing I can do there.

</details>

<details>
<summary><b>中文翻译</b></summary>

好的，将其标记为已解决。我在那里无能为力。

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -699,30 +697,245 @@ static CURLcode post_per_transfer(struct GlobalConfig *global,
   return result;
 }
 
+static char *ipfs_gateway(void)
+{
+  char *gateway = NULL;
+  char *ipfs_path = NULL;
+  char *gateway_composed_file_path = NULL;
+  FILE *gateway_file = NULL;
+
+  gateway = curlx_getenv("IPFS_GATEWAY");
+
+  /* Gateway is found from environment variable. */
+  if(gateway && strlen(gateway)) {
+    char *composed_gateway = NULL;
+    bool add_slash = (gateway[strlen(gateway) - 1] == '/') ? FALSE : TRUE;
+    composed_gateway = aprintf("%s%s", gateway, (add_slash) ? "/" : "");
+    Curl_safefree(gateway);
+    gateway = aprintf("%s", composed_gateway);
+    Curl_safefree(composed_gateway);
+    return gateway;
+  }
+
+  /* Try to find the gateway in the IPFS data folder. */
+  ipfs_path = curlx_getenv("IPFS_PATH");
+
+  if(!ipfs_path) {
+    char *home = NULL;
+    home = curlx_getenv("HOME");
+    /* Empty path, fallback to "~/.ipfs", as that's the default location. */
+    ipfs_path = aprintf("%s/.ipfs/", home);
+    Curl_safefree(home);
+  }
+
+  if(!ipfs_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_composed_file_path = aprintf("%sgateway", ipfs_path);
+
+  if(!gateway_composed_file_path) {
+    Curl_safefree(gateway);
+    Curl_safefree(ipfs_path);
+    return NULL;
+  }
+
+  gateway_file = fopen(gateway_composed_file_path, FOPEN_READTEXT);
+  Curl_safefree(gateway_composed_file_path);
+
+  if(gateway_file) {
+    char *gateway_buffer = NULL;
+
+    if((PARAM_OK == file2string(&gateway_buffer, gateway_file)) &&
+       gateway_buffer) {
+      bool add_slash = (gateway_buffer[strlen(gateway_buffer) - 1] == '/')
+        ? FALSE
+        : TRUE;
+
+      gateway = aprintf("%s%s", gateway_buffer, (add_slash) ? "/" : "");
+      Curl_safefree(gateway_buffer);
+    }
+
+    if(gateway_file)
+      fclose(gateway_file);
+
+    if(!gateway) {
+      Curl_safefree(gateway);
+      Curl_safefree(ipfs_path);
+      return NULL;
+    }
+
+    Curl_safefree(ipfs_path);
+    return gateway;
+  }
+
+  Curl_safefree(gateway);
+  Curl_safefree(ipfs_path);
+  return NULL;
+}
+
+/*
+ * Rewrite ipfs://<cid> and ipns://<cid> to a HTTP(S)
+ * URL that can be handled by an IPFS gateway.
+ */
+static CURLcode ipfs_url_rewrite(CURLU *uh, const char *protocol, char **url,
+                                 struct OperationConfig *config)
+{
+  CURLcode result = CURLE_URL_MALFORMAT;
+  CURLUcode urlGetResult;
+  char *gateway = NULL;
+  char *cid = NULL;
+  char *pathbuffer = NULL;
+  CURLU *ipfsurl = curl_url();
+
+  if(!ipfsurl) {
+    result = CURLE_FAILED_INIT;
+    goto clean;
+  }
+
+  urlGetResult = curl_url_get(uh, CURLUPART_HOST, &cid, CURLU_URLDECODE);
+
+  if(urlGetResult) {
+    goto clean;
+  }
+
+  if(!cid) {
+    goto clean;
+  }
+
+  /* We might have a --ipfs-gateway argument. Check it first and use it. Error
+   * if we do have something but if it's an invalid url.
+   */
+  if(config->ipfs_gateway) {
+    if(curl_url_set(ipfsurl, CURLUPART_URL, config->ipfs_gateway,
+                    CURLU_GUESS_SCHEME)
+                    == CURLUE_OK) {
+      gateway = strdup(config->ipfs_gateway);
+      if(!gateway) {
+        result = CURLE_URL_MALFORMAT;
+        goto clean;
+      }
+
+    }
+    else {
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      goto clean;
+    }
+  }
+  else {
+    gateway = ipfs_gateway();
+    if(!gateway) {
+      result = CURLE_FILE_COULDNT_READ_FILE;
+      goto clean;
+    }
+
+    if(curl_url_set(ipfsurl, CURLUPART_URL, gateway, CURLU_GUESS_SCHEME
+                    | CURLU_NON_SUPPORT_SCHEME) != CURLUE_OK) {
+      goto clean;
+    }
+  }
+
+  pathbuffer = aprintf("%s/%s", protocol, cid);
+  if(!pathbuffer) {
+    goto clean;
+  }
+
+  if(curl_url_set(ipfsurl, CURLUPART_PATH, pathbuffer, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  /* Free whatever it has now, rewriting is next */
+  Curl_safefree(*url);
+
+  if(curl_url_get(ipfsurl, CURLUPART_URL, url, CURLU_URLENCODE)
+                  != CURLUE_OK) {
+    goto clean;
+  }
+
+  result = CURLE_OK;
+
+clean:
+  curl_free(gateway);
+  curl_free(cid);
+  curl_free(pathbuffer);
+
+  if(ipfsurl) {
+    curl_url_cleanup(ipfsurl);
+  }
+
+  switch(result) {
+  case CURLE_URL_MALFORMAT:
+    helpf(stderr, "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Gateway-file-and-"
+          "environment-variable for more "
+          "information for more information");
+    break;
+  case CURLE_FILE_COULDNT_READ_FILE:
+    helpf(stderr, "IPFS automatic gateway detection "
+          "failure. Visit https://curl.se/docs/"
+          "ipfs.html#Malformed-gateway-URL for "
+          "more information for more "
+          "information");
+    break;
+  case CURLE_BAD_FUNCTION_ARGUMENT:
+    helpf(stderr, "--ipfs-gateway argument results in "
+          "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Malformed-gateway-URL "
+          "for more information for more "
+          "information");
```

</details>

---
#### #252 — @lidel ★ 高质量评论

- **类型:** 行内评论
- **文件:** `docs/IPFS.md`
- **行:** 12
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1333266269
- **发布时间:** 2023-09-21T15:36:23Z

<details open>
<summary><b>英文原文</b></summary>

```suggestion
The IPFS integration in cURL hides this gateway logic for you. So instead of providing a full URL to a file on IPFS like this:
```

</details>

<details>
<summary><b>中文翻译</b></summary>

``建议
cURL 中的 IPFS 集成为您隐藏了此网关逻辑。因此，不要像这样提供 IPFS 上文件的完整 URL：
````

</details>

<details>
<summary><b>Diff 上下文</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
+
+In IPFS there are two protocols. IPFS and IPNS (their workings are explained in detail [here](https://docs.ipfs.tech/concepts/)). The ideal way to access data on the IPFS network is trough those protocols. For example to access the Big Buck Bunny video the ideal way to access it is like: `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+## IPFS and IPNS protocol handling
+There are various ways to access data from the IPFS network. One such way is through the concept of public "[gateways](https://docs.ipfs.tech/concepts/ipfs-gateway/#overview)". The short version is that entities can offer gateway services. An example here that is hosted by Protocol Labs (who also makes IPFS) is `dweb.link` and `ipfs.io`. Both sites expose gateway functionality. Getting a file through `ipfs.io` looks like this: `https://ipfs.io/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+If you were to be [running your own IPFS node](https://docs.ipfs.tech/how-to/command-line-quick-start/) then you, by default, also have a [local gateway](https://docs.ipfs.tech/concepts/ipfs-gateway/#gateway-providers) running. In it's default configuration the earlier example would then also work in this link: `http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
+## cURL handling of the IPFS protocols
+The IPFS integration in cURL hides this gateway logic for you. So instead of providing a full url to a file on IPFS like this:
```

</details>

---
#### #253 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1179758610
- **发布时间:** 2022-07-10T16:26:32Z

<details open>
<summary><b>英文原文</b></summary>

Closed after two months with no feedback or action. Feel free to reopen when things move again.

</details>

<details>
<summary><b>中文翻译</b></summary>

两个月后关闭，没有任何反馈或行动。当事情再次发生变化时，请随时重新开放。

</details>

---
#### #254 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1186518586
- **发布时间:** 2022-07-17T13:28:31Z

<details open>
<summary><b>英文原文</b></summary>

Hi @bagder, sorry for not being active! This is definitely on my list of things to work on further and complete this implementation. I'll update this pr soon. Definitely still this month!

</details>

<details>
<summary><b>中文翻译</b></summary>

嗨@bagder，很抱歉没有活跃！这绝对是我需要进一步努力并完成此实施的事情清单。我会尽快更新这个公关。这个月肯定还是这样！

</details>

---
#### #255 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1195711450
- **发布时间:** 2022-07-26T16:31:59Z

<details open>
<summary><b>英文原文</b></summary>

Could you re-open this PR? I apparently don't have the permission for it.
I pushed a new commit (https://github.com/markg85/curl) with lots of fixed based on your review.

</details>

<details>
<summary><b>中文翻译</b></summary>

你能重新打开这个 PR 吗？我显然没有这个权限。
我推送了一个新的提交（https://github.com/markg85/curl），根据您的评论进行了很多修复。

</details>

---
#### #256 — @jzakrzewski ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1197666108
- **发布时间:** 2022-07-28T05:03:45Z

<details open>
<summary><b>英文原文</b></summary>

A wild idea - fail if no local node can be detected but point users to "dweb.link" that they can enable if they trust them. It could still be seen as an "endorsement" from curl though and I don't know if it's desired.
What y'all think?

</details>

<details>
<summary><b>中文翻译</b></summary>

一个疯狂的想法 - 如果无法检测到本地节点，则失败，但将用户指向“dweb.link”，如果他们信任他们，他们就可以启用该链接。不过，它仍然可以被视为来自curl的“认可”，我不知道它是否是需要的。
大家觉得怎么样？

</details>

---
#### #257 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1207399304
- **发布时间:** 2022-08-07T12:38:40Z

<details open>
<summary><b>英文原文</b></summary>

Wouldn't it make sense to provide a `--ipfs-gateway` option to allow users to set/override the dedicated gateway for that particular URL/command line? Then a single command line could use separate gateways and users can decide to overwrite what's in the file system or env variables.

</details>

<details>
<summary><b>中文翻译</b></summary>

提供一个“--ipfs-gateway”选项来允许用户设置/覆盖该特定 URL/命令行的专用网关难道没有意义吗？然后，单个命令行可以使用单独的网关，并且用户可以决定覆盖文件系统或环境变量中的内容。

</details>

---
#### #258 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1207407724
- **发布时间:** 2022-08-07T13:23:01Z

<details open>
<summary><b>英文原文</b></summary>

Hi @bagder 

I'm actually doing the same in ffmpeg (there is a `-gateway` option provided that you already use `ffplay ipfs://...`).

Adding such an option to cURL seems fine by me. But... i would still insist on cURL handling the IPFS_GATEWAY environment variable too. The decision flow would be like this (the same flow is used in ffmpeg):

![image](https://user-images.githubusercontent.com/49061/183292677-c161cd7d-793a-4ec4-989d-b7576b0f9a49.png)

The only exception here is to not fall back on dweb.link.
Looking forward to hearing your thoughts on this!

</details>

<details>
<summary><b>中文翻译</b></summary>

嗨@bagder 

我实际上在 ffmpeg 中做了同样的事情（如果您已经使用“ffplay ipfs://...”，则有一个“-gateway”选项）。

在 cURL 中添加这样的选项对我来说似乎没问题。但是...我仍然坚持 cURL 也处理 IPFS_GATEWAY 环境变量。决策流程如下（ffmpeg 中使用相同的流程）：

![图片](https://user-images.githubusercontent.com/49061/183292677-c161cd7d-793a-4ec4-989d-b7576b0f9a49.png)

这里唯一的例外是不要依赖 dweb.link。
期待听到您对此的想法！

</details>

---
#### #259 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1207497736
- **发布时间:** 2022-08-07T22:32:34Z

<details open>
<summary><b>英文原文</b></summary>

Awesome! I'll update this patch in the next few days with everything that was discussed.

</details>

<details>
<summary><b>中文翻译</b></summary>

惊人的！我将在接下来的几天内更新此补丁，其中包含讨论的所有内容。

</details>

---
#### #260 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1215735331
- **发布时间:** 2022-08-15T20:05:59Z

<details open>
<summary><b>英文原文</b></summary>

> Awesome! I'll update this patch in the next few days with everything that was discussed.

To quote myself here.
This is going to take a little longer as it's slightly more complex then anticipated.

I'll persist, this will land in one form or another. We'll get there.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 太棒了！我将在接下来的几天内更新此补丁，其中包含讨论的所有内容。

在这里引用我自己的话。
这将需要更长的时间，因为它比预期的稍微复杂一些。

我会坚持下去，这将以一种或另一种形式实现。我们会到达那里。

</details>

---
#### #261 — @dfandrich

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1274313885
- **发布时间:** 2022-10-11T08:36:28Z

<details open>
<summary><b>英文原文</b></summary>

Start with https://curl.se/libcurl/c/curl_url.html

</details>

<details>
<summary><b>中文翻译</b></summary>

从 https://curl.se/libcurl/c/curl_url.html 开始

</details>

---
#### #262 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1274581508
- **发布时间:** 2022-10-11T12:09:04Z

<details open>
<summary><b>英文原文</b></summary>

> Start with https://curl.se/libcurl/c/curl_url.html

@dfandrich Could you elaborate on that?

</details>

<details>
<summary><b>中文翻译</b></summary>

> 从 https://curl.se/libcurl/c/curl_url.html 开始

@dfandrich 你能详细说明一下吗？

</details>

---
#### #263 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1287924765
- **发布时间:** 2022-10-22T21:30:28Z

<details open>
<summary><b>英文原文</b></summary>

I can recommend using `--disable-shared --enable-debug --enable-maintainer-mode` with configure. Without shared and with debug enabled, I find debugging easier. With maintainer mode, it rebuilds things better when code is changed.

</details>

<details>
<summary><b>中文翻译</b></summary>

我建议在配置中使用“--disable-shared --enable-debug --enable-maintainer-mode”。如果没有共享并且启用了调试，我发现调试更容易。使用维护者模式，当代码发生更改时，它可以更好地重建内容。

</details>

---
#### #264 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318789059
- **发布时间:** 2022-11-17T15:18:19Z

<details open>
<summary><b>英文原文</b></summary>

So it is a problem with your valgrind. [Lots of other arch users](https://bbs.archlinux.org/viewtopic.php?id=276422) seem to have experienced it as well.

</details>

<details>
<summary><b>中文翻译</b></summary>

所以这是你的valgrind的问题。 [很多其他 arch 用户](https://bbs.archlinux.org/viewtopic.php?id=276422) 似乎也经历过。

</details>

---
#### #265 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1318795806
- **发布时间:** 2022-11-17T15:22:37Z

<details open>
<summary><b>英文原文</b></summary>

> This is something you might want to consider looking into to improve the build process

Improve how? It works, doesn't it?

</details>

<details>
<summary><b>中文翻译</b></summary>

> 这是您可能需要考虑改进构建过程的事情

怎么改善？它有效，不是吗？

</details>

---
#### #266 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1319886736
- **发布时间:** 2022-11-18T11:38:15Z

<details open>
<summary><b>英文原文</b></summary>

@monnerat do you remember what triggered you to make #8291 and if so, any thoughts on alternative approaches?

</details>

<details>
<summary><b>中文翻译</b></summary>

@monnerat，你还记得是什么促使你做出#8291吗？如果是的话，对替代方法有什么想法吗？

</details>

---
#### #267 — @bagder

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1320903145
- **发布时间:** 2022-11-19T15:00:59Z

<details open>
<summary><b>英文原文</b></summary>

#9950

</details>

<details>
<summary><b>中文翻译</b></summary>

第9950章

</details>

---
#### #268 — @markg85

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1335752729
- **发布时间:** 2022-12-02T19:48:31Z

<details open>
<summary><b>英文原文</b></summary>

?

</details>

<details>
<summary><b>中文翻译</b></summary>

？

</details>

---
#### #269 — @markg85

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1366262693
- **发布时间:** 2022-12-27T23:42:13Z

<details open>
<summary><b>英文原文</b></summary>

I'd appreciate a little help here on proceeding. I'm blocked on the above.

</details>

<details>
<summary><b>中文翻译</b></summary>

如果您能在继续过程中得到一些帮助，我将不胜感激。我被上面的内容屏蔽了。

</details>

---
#### #270 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1605948392
- **发布时间:** 2023-06-25T08:49:43Z

<details open>
<summary><b>英文原文</b></summary>

Will do @bagder!
I'll post a message here when it's all done and ready to re-re-re-re-re-re-review :)

</details>

<details>
<summary><b>中文翻译</b></summary>

会做@bagder！
当一切都完成并准备好重新审查时，我会在这里发布一条消息:)

</details>

---
#### #271 — @bagder

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1659655422
- **发布时间:** 2023-08-01T06:33:25Z

<details open>
<summary><b>英文原文</b></summary>

61 failing CI jobs

</details>

<details>
<summary><b>中文翻译</b></summary>

61 个失败的 CI 工作

</details>

---
#### #272 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1665500879
- **发布时间:** 2023-08-04T12:03:55Z

<details open>
<summary><b>英文原文</b></summary>

Thanx for the review. Will update the PR with the changes + the refined logic of https://github.com/curl/curl/pull/11386 this weekend.

> What do you think about showing a warning for using a non-https gateway that is not localhost ?

Depends. Is there a way in the curl library to detect localhosts? By that i mean anything that qualifies as local (localhost, 127...., 10....., 192.168..., and a couple others). If there is no way to detect that on the tool side then i prefer to not try to handle this.

</details>

<details>
<summary><b>中文翻译</b></summary>

感谢您的评论。本周末将用 https://github.com/curl/curl/pull/11386 的更改和精炼逻辑更新 PR。

> 对于使用非 localhost 的非 https 网关显示警告，您有何看法？

视情况而定。 curl 库中有没有办法检测本地主机？我的意思是任何符合本地条件的东西（localhost、127....、10.....、192.168...以及其他一些）。如果无法在工具方面检测到这一点，那么我宁愿不尝试处理这个问题。

</details>

---
#### #273 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1680151874
- **发布时间:** 2023-08-16T08:06:02Z

<details open>
<summary><b>英文原文</b></summary>

> Could we pick up the pace in reply/response

You're free to do this however fast you want.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 我们可以加快回复/回应的速度吗

您可以随意执行此操作，无论速度有多快。

</details>

---
#### #274 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1685406083
- **发布时间:** 2023-08-20T21:54:46Z

<details open>
<summary><b>英文原文</b></summary>

> I see two options going forward. Which path would be best in your opinion?

My opinion: neither.

1 - it was never "fully working". It has been in a state of gradual development for a long time and I believe the current state is much better than it ever was before.

2 - "full on protocol supported route". That's a completely different and level of effort than this, so that would not take this PR forward at all. That would mean a whole different take.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 我认为未来有两种选择。您认为哪条路最好？

我的意见：都不是。

1 - 它从来没有“完全正常工作”。它长期以来一直处于逐步发展的状态，我相信现在的状态比以前要好得多。

2 - “完全协议支持的路由”。这是与此完全不同的努力水平，因此根本不会推动此 PR 的发展。这将意味着完全不同的看法。

</details>

---
#### #275 — @vszakats ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1688745602
- **发布时间:** 2023-08-22T18:54:32Z

<details open>
<summary><b>英文原文</b></summary>

Commit 862741637bd31f7c621a988e47c5452ebbb58cb4 introduced a regression for AppVeyor msys/cygwin Debug builds, so those 2600 failures can be safely ignored for now. Ref: https://github.com/curl/curl/pull/11690#issuecomment-1687228076

</details>

<details>
<summary><b>中文翻译</b></summary>

Commit 862741637bd31f7c621a988e47c5452ebbb58cb4 引入了 AppVeyor msys/cygwin 调试版本的回归，因此现在可以安全地忽略这 2600 个失败。参考：https://github.com/curl/curl/pull/11690#issuecomment-1687228076

</details>

---
#### #276 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1691567772
- **发布时间:** 2023-08-24T12:17:07Z

<details open>
<summary><b>英文原文</b></summary>

Pulled changes, rebased and flattened to 1 commit.
Ready to get pulled into upstream.

</details>

<details>
<summary><b>中文翻译</b></summary>

拉取更改、重新调整基础并扁平化为 1 次提交。
准备好被拉入上游。

</details>

---
#### #277 — @markg85

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1695645207
- **发布时间:** 2023-08-28T12:51:13Z

<details open>
<summary><b>英文原文</b></summary>

re-synced with master.
@bagder Any remaining feedback? Feel free to merge it.

</details>

<details>
<summary><b>中文翻译</b></summary>

与master重新同步。
@bagder 还有剩余反馈吗？随意合并它。

</details>

---
#### #278 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1717446600
- **发布时间:** 2023-09-13T11:27:57Z

<details open>
<summary><b>英文原文</b></summary>

**Anything?**

I don't want to end up in the situation where the merge window opens and a little bit of feedback at that point causing it to be delayed. Please review it with an "is it ready to merge?" hat on.

</details>

<details>
<summary><b>中文翻译</b></summary>

**有什么吗？**

我不想最终陷入合并窗口打开并且当时有一点反馈导致其延迟的情况。请用“准备好合并了吗？”来检查它。戴上帽子。

</details>

---
#### #279 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1731552071
- **发布时间:** 2023-09-22T14:47:59Z

<details open>
<summary><b>英文原文</b></summary>

Thank you for the feedback @lidel Will get that spell bot to play nice on it too ;)

</details>

<details>
<summary><b>中文翻译</b></summary>

感谢您的反馈@lidel 也会让拼写机器人发挥出色;)

</details>

---
#### #280 — @bagder

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1732260385
- **发布时间:** 2023-09-23T09:04:23Z

<details open>
<summary><b>英文原文</b></summary>

:tada: it is merged! Thanks for your hard work @markg85

</details>

<details>
<summary><b>中文翻译</b></summary>

:tada: 合并了！感谢您的辛勤工作@markg85

</details>

---
#### #281 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1732287142
- **发布时间:** 2023-09-23T11:24:34Z

<details open>
<summary><b>英文原文</b></summary>

That's so awesome @bagder ! :D Thank you!
Can't wait for that that next curl release, that's gonna be a good one :)

</details>

<details>
<summary><b>中文翻译</b></summary>

太棒了@bagder！谢谢！
等不及下一个卷曲版本了，那将是一个很好的版本:)

</details>

---
#### #282 — @markg85 ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1745782422
- **发布时间:** 2023-10-03T21:50:56Z

<details open>
<summary><b>英文原文</b></summary>

@bitplane One of these: https://github.com/ipfs/integrations/issues
If you have others applications where you think IPFS support makes sense, add an issue there.

</details>

<details>
<summary><b>中文翻译</b></summary>

@bitplane 其中之一：https://github.com/ipfs/integrations/issues
如果您认为 IPFS 支持有意义的其他应用程序，请在那里添加问题。

</details>

---
#### #283 — @marek22k ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-1747054360
- **发布时间:** 2023-10-04T14:59:00Z

<details open>
<summary><b>英文原文</b></summary>

It is said that the authenticity of the response can be verified by a hash. Does curl do this as well?

</details>

<details>
<summary><b>中文翻译</b></summary>

据说可以通过哈希来验证响应的真实性。卷曲也能做到这一点吗？

</details>

---
#### #284 — @reardonia ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-2335354190
- **发布时间:** 2024-09-07T14:58:03Z

<details open>
<summary><b>英文原文</b></summary>

Is there a reason this is not under the control of enable/disable switches?  Not sure I've ever seen a protocol added to curl that is forced into build.

</details>

<details>
<summary><b>中文翻译</b></summary>

这是否不受启用/禁用开关的控制？  不确定我是否见过添加到curl 中并强制构建的协议。

</details>

---
#### #285 — @bagder ★ 高质量评论

- **类型:** PR 对话评论
- **Comment URL:** https://github.com/curl/curl/pull/8805#issuecomment-2335365120
- **发布时间:** 2024-09-07T15:00:48Z

<details open>
<summary><b>英文原文</b></summary>

No particular reason no, other than that this is a "protocol" only supported by the command line tool and special in the way how it is just a "translation" into HTTP(S).

</details>

<details>
<summary><b>中文翻译</b></summary>

没有什么特别的原因，除了这是一个仅受命令行工具支持的“协议”，并且其特殊之处在于它只是“翻译”到 HTTP(S) 的方式。

</details>


### ★ 高质量评论

*220 条评论*

These comments are longer or contain substantive review keywords.

#### HQ-1 — @bagder [Testing]

- https://github.com/curl/curl/pull/8805#pullrequestreview-1127911220

<details open>
<summary><b>英文原文</b></summary>

Yes, a few test cases would be good now.

But this also still has merge conflicts: rebase on top of master and force-push.

</details>

<details>
<summary><b>中文翻译</b></summary>

是的，现在几个测试用例就可以了。

但这仍然存在合并冲突：在 master 和强制推送之上重新建立基础。

</details>


#### HQ-2 — @bagder [Other]

- https://github.com/curl/curl/pull/8805#pullrequestreview-1556254126

<details open>
<summary><b>英文原文</b></summary>

What do you think about showing a warning for using a non-https gateway that is not `localhost` ?

</details>

<details>
<summary><b>中文翻译</b></summary>

对于使用不是 `localhost` 的非 https 网关显示警告，您有何看法？

</details>


#### HQ-3 — @sonatype-lift[bot] [Documentation]

- 文件: `src/tool_operate.c`
- 行: 731
- https://github.com/curl/curl/pull/8805#discussion_r866365037

<details open>
<summary><b>英文原文</b></summary>

*RESOURCE_LEAK:*  resource of type `_IO_FILE` acquired to `return` by call to `fopen()` at line 685, column 18 is not released after line 690, column 7.

(at-me [in a reply](https://help.sonatype.com/lift/talking-to-lift) with `help` or `ignore`)

---

Was this a good recommendation?
[ [🙁 Not relevant](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=1) ] - [ [😕 Won't fix](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=2) ] - [ [😑 Not critical, will fix](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=3) ] - [ [🙂 Critical, will fix](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=4) ] - [ [😊 Critical, fixing now](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=5) ]

</details>

<details>
<summary><b>中文翻译</b></summary>

*RESOURCE_LEAK:* 通过在第 685 行第 18 列调用“fopen()”获取“return”类型的“_IO_FILE”资源，在第 690 行第 7 列之后不会释放。

（at-me [回复](https://help.sonatype.com/lift/talking-to-lift) 带有“help”或“ignore”）

---

这是一个好的建议吗？
[[🙁 不相关](https://www.sonatype.com/lift-comment- rating?comment=204943970&lift_comment_ rating=1) ] - [[😕 不会修复](https://www.sonatype.com/lift-comment- rating?comment=204943970&lift_comment_ rating=2) ] - [[😑 不重要，将修复](https://www.sonatype.com/lift-comment- rating?comment=204943970&lift_comment_ rating=3) ] - [ [🙂 严重，将修复](https://www.sonatype.com/lift-comment- rating?comment=204943970&lift_comment_ rating=4) ] - [[😊 严重，修复现在](https://www.sonatype.com/lift-comment- rating?comment=204943970&lift_comment_ rating=5) ]

</details>


#### HQ-4 — @bagder [Bug]

- 文件: `src/tool_operate.c`
- 行: 710
- https://github.com/curl/curl/pull/8805#discussion_r866513495

<details open>
<summary><b>英文原文</b></summary>

This might return NULL.

Also, finding home via HOME only seems too naive, see how we use `findfile()` for this elsewhere. Shouldn't this be similar?

</details>

<details>
<summary><b>中文翻译</b></summary>

这可能会返回 NULL。

另外，仅通过 HOME 找到家似乎太天真了，看看我们在其他地方如何使用“findfile()”。这不应该是类似的吗？

</details>


#### HQ-5 — @bagder [Style]

- 文件: `src/tool_operate.c`
- 行: 740
- https://github.com/curl/curl/pull/8805#discussion_r866514968

<details open>
<summary><b>英文原文</b></summary>

This seems very strict. What if the file has no CR and only LF or neither? What if there's a whitespace? Where's the spec for this new file format you add support for here?

</details>

<details>
<summary><b>中文翻译</b></summary>

这看起来非常严格。如果文件没有 CR 只有 LF 或两者都没有怎么办？如果有空格怎么办？您在此处添加支持的新文件格式的规范在哪里？

</details>


#### HQ-6 — @bagder [Bug]

- 文件: `src/tool_operate.c`
- 行: 728
- https://github.com/curl/curl/pull/8805#discussion_r866515965

<details open>
<summary><b>英文原文</b></summary>

You already checked the scheme when this function is invoked, do you really need to add an extra (inferior because you shouldn't assume URL syntax) check here?

</details>

<details>
<summary><b>中文翻译</b></summary>

当调用此函数时，您已经检查了方案，是否真的需要在此处添加额外的（较差的，因为您不应该假设 URL 语法）检查？

</details>


#### HQ-7 — @bagder [Bug]

- 文件: `src/tool_operate.c`
- 行: 736
- https://github.com/curl/curl/pull/8805#discussion_r866516455

<details open>
<summary><b>英文原文</b></summary>

You should not assume that the URL starts with 7 bytes. Think a URL with a "bad" number of slashes. You must properly parse the URL or use already parsed/extracted components.

</details>

<details>
<summary><b>中文翻译</b></summary>

您不应假设 URL 以 7 个字节开头。想象一个带有“错误”数量斜杠的 URL。您必须正确解析 URL 或使用已解析/提取的组件。

</details>


#### HQ-8 — @bagder [Bug]

- 文件: `src/tool_operate.c`
- 行: 753
- https://github.com/curl/curl/pull/8805#discussion_r866517250

<details open>
<summary><b>英文原文</b></summary>

Why is IPFS so magic that it needs followlocation explicitly set? What if the user wants to check the first response only?

</details>

<details>
<summary><b>中文翻译</b></summary>

为什么 IPFS 如此神奇，需要显式设置 followlocation？如果用户只想检查第一个响应怎么办？

</details>


#### HQ-9 — @markg85 [Bug]

- 文件: `src/tool_operate.c`
- 行: 740
- https://github.com/curl/curl/pull/8805#discussion_r930153218

<details open>
<summary><b>英文原文</b></summary>

The "spec" is here: https://github.com/ipfs/kubo/issues/8847
To be fair here, the IPFS reference implementation (kubo) doesn't implement this yet. It will soon as other applications are already reliant on this and it follows the same logic as the IPFS API file, which is described here https://github.com/ipfs/specs/blob/main/REPO_FS.md#api

This file will always be generated. If there's white-space it's a bug or a user error.

</details>

<details>
<summary><b>中文翻译</b></summary>

“规范”在这里：https://github.com/ipfs/kubo/issues/8847
公平地说，IPFS 参考实现 (kubo) 尚未实现此功能。当其他应用程序已经依赖于此并且它遵循与 IPFS API 文件相同的逻辑时，它很快就会出现，如下所述 https://github.com/ipfs/specs/blob/main/REPO_FS.md#api

该文件将始终生成。如果存在空格，则表明存在错误或用户错误。

</details>


#### HQ-10 — @markg85 [Bug]

- 文件: `src/tool_operate.c`
- 行: 736
- https://github.com/curl/curl/pull/8805#discussion_r930165829

<details open>
<summary><b>英文原文</b></summary>

Right, this is where tooling and library logic really overlap. If the curl library were to be adjusted to recognize the ipfs and ipns protocols properly then i could've just used that logic to determine a proper url.

We - sorta - decided this stuff should be in the tooling side for IPFS by which i assume i need to rewrite a (small) part of the url parsing logic to make sure it's a "valid enough" url. Aka, starts with ipfs://<something> or ipns://<something>

</details>

<details>
<summary><b>中文翻译</b></summary>

是的，这就是工具和库逻辑真正重叠的地方。如果要调整curl库以正确识别ipfs和ipns协议，那么我可以使用该逻辑来确定正确的url。

我们 - 有点 - 决定这个东西应该在 IPFS 的工具方面，我认为我需要重写 url 解析逻辑的（小）部分，以确保它是一个“足够有效”的 url。又名，以 ipfs://<something> 或 ipns://<something> 开头

</details>


#### HQ-11 — @markg85 [Other]

- 文件: `src/tool_operate.c`
- 行: 753
- https://github.com/curl/curl/pull/8805#discussion_r930168862

<details open>
<summary><b>英文原文</b></summary>

@lidel, could you help a bit on this one? I roughly know why it redirects and how to make it work, but not the details and why it would be required for curl to follow these by default.

</details>

<details>
<summary><b>中文翻译</b></summary>

@lidel，你能帮忙解决一下这个问题吗？我大致知道它为什么重定向以及如何使其工作，但不知道细节以及为什么默认情况下卷曲需要遵循这些内容。

</details>


#### HQ-12 — @markg85 [Naming]

- 文件: `src/tool_operate.c`
- 行: 736
- https://github.com/curl/curl/pull/8805#discussion_r931176203

<details open>
<summary><b>英文原文</b></summary>

That call eventually ends up in the `seturl` method (in urlapi.c). If i let that function parse an ipfs "url" like this: "ipfs://QmbGtJg23skhvFmu9mJiePVByhfzu5rwo74MEkVDYAmF5T" then the parser kinda goes bananas on it.

It recognizes the scheme as ipfs (good)
It considers the `Qm...` as "host"

In the IPFS world a thing called "host" doesn't exist which makes this naming weird at best but understandable as it has never been created with IPFS in mind. If we can consider the "host" to be the "cid" in IPFS terminology then it all makes sense again. Personally i'd be more inclined to consider the host as "path" when the scheme is ipfs or ipns.

I see a couple possible ways to go with this:
1. Go with the parsed data and ignore the - for ipfs - less ideal naming.
2. Patch that seturl to change the host to be the path when ipfs or ipns is the scheme. The host just stays there as name but it's content would be copied to the path part and host be cleared.
3. Manually do some parsing like i did in the current version of this patch

</details>

<details>
<summary><b>中文翻译</b></summary>

该调用最终以“seturl”方法结束（在 urlapi.c 中）。如果我让该函数像这样解析 ipfs“url”：“ipfs://QmbGtJg23skhvFmu9mJiePVByhfzu5rwo74MEkVDYAmF5T”，那么解析器会有点疯狂。

它将该方案识别为 ipfs（好）
它将“Qm...”视为“主机”

在 IPFS 世界中，不存在称为“主机”的东西，这使得这个命名充其量是奇怪的，但可以理解，因为它从未在创建时考虑到 IPFS。如果我们可以将“主机”视为 IPFS 术语中的“cid”，那么这一切又有意义了。就我个人而言，当方案是 ipfs 或 ipns 时，我更倾向于将主机视为“路径”。

我看到了几种可能的方法：
1. 使用解析的数据并忽略 - for ipfs - 不太理想的命名。
2. 修补 seturl 以将主机更改为 ipfs 或 ipns 为方案时的路径。主机只是作为名称保留在那里，但其内容将被复制到路径部分，并且主机将被清除。
3.像我在这个补丁的当前版本中所做的那样手动进行一些解析

</details>


#### HQ-13 — @jzakrzewski [Naming]

- 文件: `src/tool_operate.c`
- 行: 736
- https://github.com/curl/curl/pull/8805#discussion_r931185772

<details open>
<summary><b>英文原文</b></summary>

I'd really go with 1. Just slap a comment on it, immediately assign to a better named-variable and you're done.

</details>

<details>
<summary><b>中文翻译</b></summary>

我真的会选择 1。只需对其进行评论，立即分配给一个更好的命名变量，然后就完成了。

</details>


#### HQ-14 — @markg85 [Other]

- 文件: `src/tool_operate.c`
- 行: 736
- https://github.com/curl/curl/pull/8805#discussion_r931330783

<details open>
<summary><b>英文原文</b></summary>

Done @jzakrzewski 
And it all works wonderfully :)

I'll update the PR later on.. Probably have to solve half a dozen code style things that a normal compile won't see but the curl CI does... sigh..

</details>

<details>
<summary><b>中文翻译</b></summary>

完成@jzakrzewski 
这一切都很顺利:)

我稍后会更新 PR.. 可能需要解决六种代码风格的问题，这些问题是正常编译不会看到的，但curl CI 会看到...叹息..

</details>


#### HQ-15 — @sonatype-lift[bot] [Bug]

- 文件: `src/tool_operate.c`
- 行: 782
- https://github.com/curl/curl/pull/8805#discussion_r931488585

<details open>
<summary><b>英文原文</b></summary>

*no_goto_after_target_label:*  Goto is immediately followed by the target label

---

Reply with *"**@sonatype-lift help**"* for info about LiftBot commands.
Reply with *"**@sonatype-lift ignore**"* to tell LiftBot to leave out the above finding from this PR.
Reply with *"**@sonatype-lift ignoreall**"* to tell LiftBot to leave out all the findings from this PR and from the status bar in Github.

When talking to LiftBot, you need to **refresh** the page to see its response. [Click here](https://help.sonatype.com/lift/talking-to-lift) to get to know more about LiftBot commands.

---

Was this a good recommendation?
[ [🙁 Not relevant](https://www.sonatype.com/lift-comment-rating?comment=305584958&lift_comment_rating=1) ] - [ [😕 Won't fix](https://www.sonatype.com/lift-comment-rating?comment=305584958&lift_comment_rating=2) ] - [ [😑 Not critical, will fix](https://www.sonatype.com/lift-comment-rating?comment=305584958&lift_comment_rating=3) ] - [ [🙂 Critical, will fix](https://www.sonatype.com/lift-comment-rating?comment=305584958&lift_comment_rating=4) ] - [ [😊 Critical, fixing now](https://www.sonatype.com/lift-comment-rating?comment=305584958&lift_comment_rating=5) ]

</details>

<details>
<summary><b>中文翻译</b></summary>

*no_goto_after_target_label:* Goto 后面紧跟着目标标签

---

请回复 *"**@sonatype-lift help**"* 以获取有关 LiftBot 命令的信息。
回复 *"**@sonatype-liftignore**"* 告诉 LiftBot 从此 PR 中删除上述发现。
回复 *"**@sonatype-liftignoreall**"* 告诉 LiftBot 忽略此 PR 和 Github 状态栏中的所有发现结果。

与 LiftBot 对话时，您需要**刷新**页面才能看到其响应。 [单击此处](https://help.sonatype.com/lift/talking-to-lift) 了解有关 LiftBot 命令的更多信息。

---

这是一个好的建议吗？
[ [🙁 不相关](https://www.sonatype.com/lift-comment- rating?comment=305584958&lift_comment_ rating=1) ] - [ [😕 不会修复](https://www.sonatype.com/lift-comment- rating?comment=305584958&lift_comment_ rating=2) ] - [ [😑 不重要，将修复](https://www.sonatype.com/lift-comment- rating?comment=305584958&lift_comment_ rating=3) ] - [ [🙂 严重，将修复](https://www.sonatype.com/lift-comment- rating?comment=305584958&lift_comment_ rating=4) ] - [[😊 严重，修复现在](https://www.sonatype.com/lift-comment- rating?comment=305584958&lift_comment_ rating=5) ]

</details>


#### HQ-16 — @lidel [Bug]

- 文件: `src/tool_operate.c`
- 行: 753
- https://github.com/curl/curl/pull/8805#discussion_r933311917

<details open>
<summary><b>英文原文</b></summary>

@bagder there are two types of public gateways that can be used here: 
- [path gateway](https://docs.ipfs.tech/how-to/address-ipfs-on-web/#path-gateway) 
  - `GET https://ipfs.io/ipfs/<cid>/path/to/file.jpg` returns the data
- [subdomain gateway](https://docs.ipfs.tech/how-to/address-ipfs-on-web/#subdomain-gateway)
  - `GET https://dweb.link/ipfs/<cid>/path/to/file.jpg` returns HTTP 301 to a subdomain  `https://<cid>.ipfs.dweb.link/path/to/file.jpg`
    - This is why we suggest following redirects by default: it allows a subdomain gateway to be used as a drop-in replacement for path one, making client implementations less complex.
  

In my mind, following the redirect here can be seen as an UX feature: the curl user should be able to use any of the gateways from  [public gateway list](https://ipfs.github.io/public-gateway-checker/), no matter what the "Origin" column shows (it has no meaning outside web browsers).

If we don't redirect by default, then it is not the end of the world, but every tutorial and document will have to use `curl -L ipfs://<cid>` to avoid issues with subdomain gateways.

</details>

<details>
<summary><b>中文翻译</b></summary>

@bagder 这里可以使用两种类型的公共网关： 
- [路径网关](https://docs.ipfs.tech/how-to/address-ipfs-on-web/#path-gateway) 
  - `GET https://ipfs.io/ipfs/<cid>/path/to/file.jpg` 返回数据
- [子域网关](https://docs.ipfs.tech/how-to/address-ipfs-on-web/#subdomain-gateway)
  - `GET https://dweb.link/ipfs/<cid>/path/to/file.jpg` 将 HTTP 301 返回到子域 `https://<cid>.ipfs.dweb.link/path/to/file.jpg`
    - 这就是为什么我们建议默认遵循重定向：它允许使用子域网关作为路径一的直接替代品，从而使客户端实现不那么复杂。
  

在我看来，遵循这里的重定向可以被视为一个用户体验功能：curl 用户应该能够使用[公共网关列表](https://ipfs.github.io/public-gateway-checker/)中的任何网关，无论“Origin”列显示什么（它在网络浏览器之外没有任何意义）。

如果我们默认不重定向，那么这并不是世界末日，但每个教程和文档都必须使用“curl -L ipfs://<cid>”来避免子域网关出现问题。

</details>


#### HQ-17 — @bagder [Bug]

- 文件: `src/tool_operate.c`
- 行: 753
- https://github.com/curl/curl/pull/8805#discussion_r935670749

<details open>
<summary><b>英文原文</b></summary>

The redirect example above is another way for the default gateway to snoop and tamper with IPFS traffic and I would imagine that users would not like that as a default behavior and I do not want to push innocent users into that without big warning signs. I don't think examples should use `-L`, they should recommend not using redirect gateways as they make users lose their privacy and more.

</details>

<details>
<summary><b>中文翻译</b></summary>

上面的重定向示例是默认网关窥探和篡改 IPFS 流量的另一种方式，我想用户不会喜欢这种默认行为，而且我不想在没有大警告信号的情况下将无辜的用户推入这种行为。我认为示例不应该使用“-L”，他们应该建议不要使用重定向网关，因为它们会使用户失去隐私等。

</details>


#### HQ-18 — @lidel [Bug]

- 文件: `src/tool_operate.c`
- 行: 753
- https://github.com/curl/curl/pull/8805#discussion_r943468392

<details open>
<summary><b>英文原文</b></summary>

Thank you, this is a good mental model to follow.  Our examples won't have `-L`.

We can't do much about public gateway snooping on users (yet), but when it comes to tampering (MITM), the need for trusting gateway can be eliminated by requesting verifiable response types:   (https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless)

### Verifiable retrieval with curl

In case of `curl`, trustless retrieval of a directory is possible by requesting CID as a CAR stream and piping it into a tool that verifies content hashes.  Does not need to be a full IPFS node, could be CLI util like  [`ipfs-car`](https://www.npmjs.com/package/ipfs-car):

```console
$ curl "https://ipfs.io/ipfs/bafybeidd2gyhagleh47qeg77xqndy2qy3yzn4vkxmk775bg2t5lpuy7pcu?format=car" | ipfs-car
$ cd bafybeidd2gyhagleh47qeg77xqndy2qy3yzn4vkxmk775bg2t5lpuy7pcu
```

</details>

<details>
<summary><b>中文翻译</b></summary>

谢谢，这是一个值得遵循的良好心理模型。  我们的示例不会有“-L”。

我们目前还不能对用户的公共网关窥探做太多事情，但是当涉及到篡改（MITM）时，可以通过请求可验证的响应类型来消除对信任网关的需求：（https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless）

### 使用curl进行可验证的检索

在“curl”的情况下，通过请求 CID 作为 CAR 流并将其传输到验证内容哈希的工具中，可以对目录进行不信任检索。  不需要是完整的 IPFS 节点，可以是像 [`ipfs-car`](https://www.npmjs.com/package/ipfs-car) 这样的 CLI 实用程序：

``控制台
$curl“https://ipfs.io/ipfs/bafybeidd2gyhagleh47qeg77xqndy2qy3yzn4vkxmk775bg2t5lpuy7pcu?format=car”| ipfs汽车
$ cd bafybeidd2gyhagleh47qeg77xqndy2qy3yzn4vkxmk775bg2t5lpuy7pcu
````

</details>


#### HQ-19 — @bagder [Bug]

- 文件: `src/tool_operate.c`
- 行: 757
- https://github.com/curl/curl/pull/8805#discussion_r943525262

<details open>
<summary><b>英文原文</b></summary>

Note that we indent the "line after" to the level of the open parentheses, so the `|` there should be under the 'i' in the line above.

</details>

<details>
<summary><b>中文翻译</b></summary>

请注意，我们将“后面的行”缩进到左括号的水平，因此“|”应该位于上一行中“i”的下方。

</details>


#### HQ-20 — @bagder [Style]

- 文件: `src/tool_operate.c`
- 行: 873
- https://github.com/curl/curl/pull/8805#discussion_r981273781

<details open>
<summary><b>英文原文</b></summary>

I think it is better to leave out the anchor part of the URL. It seems a little fragile as that might change over time while the path is likely to remain working. That goes for the other messages too.

Another minor nit could perhaps be that we indent following lines with the open parenthesis on the line above, not with the string above.

</details>

<details>
<summary><b>中文翻译</b></summary>

我认为最好省略 URL 的锚点部分。它似乎有点脆弱，因为随着时间的推移，情况可能会发生变化，而路径可能仍然有效。这也适用于其他消息。

另一个小问题可能是我们用上面一行的左括号缩进下面的行，而不是上面的字符串。

</details>


#### HQ-21 — @markg85 [Other]

- 文件: `src/tool_operate.c`
- 行: 873
- https://github.com/curl/curl/pull/8805#discussion_r981711684

<details open>
<summary><b>英文原文</b></summary>

I do think keeping the anchor point will give a more easy way for the user to discover the right section. As there is quite some information on that page.

Is there a way to perhaps better anchor it?

</details>

<details>
<summary><b>中文翻译</b></summary>

我确实认为保留锚点将为用户提供更轻松的方式来发现正确的部分。因为该页面上有很多信息。

有没有办法更好地锚定它？

</details>


#### HQ-22 — @bagder [Bug]

- 文件: `docs/IPFS.md`
- 行: 2
- https://github.com/curl/curl/pull/8805#discussion_r984035118

<details open>
<summary><b>英文原文</b></summary>

You will need to extend `.github/scripts/spellcheck.words` with IPFS and IPNS at least, to please the spellchecker.

</details>

<details>
<summary><b>中文翻译</b></summary>

您需要至少使用 IPFS 和 IPNS 扩展 `.github/scripts/spellcheck.words`，以满足拼写检查器的要求。

</details>


#### HQ-23 — @bagder [Bug]

- 文件: `docs/cmdline-opts/ipfs-gateway.d`
- 行: 14
- https://github.com/curl/curl/pull/8805#discussion_r984037590

<details open>
<summary><b>英文原文</b></summary>

The gateway should be specified as a URL, preferably with a `https://` prefix, right? Maybe that should be made clearer?

Not sure if it needs to, but since that then makes a HTTPS request under the hood curl is subject to the regular certificate checks and handling, treating the gateway as a server, which also might help users to understand how to work with this.

</details>

<details>
<summary><b>中文翻译</b></summary>

网关应该指定为 URL，最好带有 `https://` 前缀，对吗？也许应该说得更清楚？

不确定是否需要，但因为那样会在幕后发出 HTTPS 请求，curl 会受到定期证书检查和处理，将网关视为服务器，这也可能有助于用户了解如何使用它。

</details>


#### HQ-24 — @markg85 [Other]

- 文件: `docs/cmdline-opts/ipfs-gateway.d`
- 行: 14
- https://github.com/curl/curl/pull/8805#discussion_r984073549

<details open>
<summary><b>英文原文</b></summary>

We do prefer a local node and that is http.

I've updated this locally to include an example for local gateway usage, an ipfs.io example and a reference to a link of public gateways. You'll see it in the next update.

</details>

<details>
<summary><b>中文翻译</b></summary>

我们确实更喜欢本地节点，那就是 http。

我已在本地更新了此内容，以包含本地网关使用的示例、ipfs.io 示例以及对公共网关链接的引用。您将在下次更新中看到它。

</details>


#### HQ-25 — @markg85 [Bug]

- 文件: `docs/IPFS.md`
- 行: 9
- https://github.com/curl/curl/pull/8805#discussion_r984073597

<details open>
<summary><b>英文原文</b></summary>

? There is no backtick in the section/line you comment on. The only one i saw (and removed locally) is the one on line 4.

Or do you mean that all "code blocks" that have \``` and end with \``` should all be removed?

</details>

<details>
<summary><b>中文翻译</b></summary>

？您评论的部分/行中没有反引号。我看到的唯一一个（并在本地删除了）是第 4 行上的那个。

或者您的意思是所有具有 \``` 并以 \``` 结尾的“代码块”都应该被删除？

</details>


#### HQ-26 — @bagder [Bug]

- 文件: `docs/IPFS.md`
- 行: 9
- https://github.com/curl/curl/pull/8805#discussion_r984250588

<details open>
<summary><b>英文原文</b></summary>

I mean you should write the URL within backticks:
`http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`

</details>

<details>
<summary><b>中文翻译</b></summary>

我的意思是你应该在反引号内写下 URL：
`http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`

</details>


#### HQ-27 — @bagder [Bug]

- 文件: `.github/scripts/spellcheck.words`
- 行: 174
- https://github.com/curl/curl/pull/8805#discussion_r985455351

<details open>
<summary><b>英文原文</b></summary>

This does not seem right. It is not a word to accept I think. You should probably rather quote this correctly in the documentation.

</details>

<details>
<summary><b>中文翻译</b></summary>

这似乎不对。我认为这不是接受这个词。您可能应该在文档中正确引用这一点。

</details>


#### HQ-28 — @bagder [Other]

- 文件: `docs/IPFS.md`
- 行: 59
- https://github.com/curl/curl/pull/8805#discussion_r985463075

<details open>
<summary><b>英文原文</b></summary>

This feels like recommendations that will grow old very fast. Can you rephrase this without mentioning any specific product or version number? The advice is to run an IPFS gateway of your own isn't it? It is not 100% clear to me that "KUBO" and "IPFS Desktop" are examples of such.

But also: just because curl doesn't find the file or the environment variable does not mean that there is no gateway running. It is more like forgetting to put the sign up where to find it. Isn't it?

</details>

<details>
<summary><b>中文翻译</b></summary>

这感觉就像是很快就会过时的建议。您能否在不提及任何特定产品或版本号的情况下重新表述一下？建议运行您自己的 IPFS 网关，不是吗？我并不是 100% 清楚“KUBO”和“IPFS Desktop”就是这样的例子。

而且：仅仅因为curl找不到文件或环境变量并不意味着没有网关在运行。这更像是忘记把标牌放在可以找到它的地方。不是吗？

</details>


#### HQ-29 — @bagder [Other]

- 文件: `docs/cmdline-opts/ipfs-gateway.d`
- 行: 27
- https://github.com/curl/curl/pull/8805#discussion_r985468594

<details open>
<summary><b>英文原文</b></summary>

I would also like a caution added that mentions that gateways can inspect and interfere with traffic without curl noticing. I don't think users will be aware otherwise.

</details>

<details>
<summary><b>中文翻译</b></summary>

我还想添加一个警告，提到网关可以检查和干扰流量而不会卷曲注意到。我认为用户不会意识到这一点。

</details>


#### HQ-30 — @bagder [Bug]

- 文件: `src/tool_operate.c`
- 行: 867
- https://github.com/curl/curl/pull/8805#discussion_r985470615

<details open>
<summary><b>英文原文</b></summary>

This would also match the schemes `ipfsXXXX://` and `ipnsYYYYY://`, right? I think this should use `curl_strequal()` instead.

</details>

<details>
<summary><b>中文翻译</b></summary>

这也将匹配方案“ipfsXXXX://”和“ipnsYYYYY://”，对吗？我认为这应该使用“curl_strequal()”代替。

</details>


#### HQ-31 — @bagder [Other]

- 文件: `.github/scripts/cleanspell.pl`
- 行: 73
- https://github.com/curl/curl/pull/8805#discussion_r985471742

<details open>
<summary><b>英文原文</b></summary>

this isn't necessary, the cleanspell script only runs for libcurl man pages and IPFS is not a libcurl feature at this point

</details>

<details>
<summary><b>中文翻译</b></summary>

这不是必需的，cleanspell 脚本仅针对 libcurl 手册页运行，并且 IPFS 目前不是 libcurl 功能

</details>


#### HQ-32 — @markg85 [Other]

- 文件: `.github/scripts/spellcheck.words`
- 行: 174
- https://github.com/curl/curl/pull/8805#discussion_r985639861

<details open>
<summary><b>英文原文</b></summary>

Reverted. I think adding backticks around all urls (not all had it) solved the reason for adding this.

</details>

<details>
<summary><b>中文翻译</b></summary>

恢复了。我认为在所有网址周围添加反引号（并非所有网址都有）解决了添加此内容的原因。

</details>


#### HQ-33 — @markg85 [Documentation]

- 文件: `docs/cmdline-opts/ipfs-gateway.d`
- 行: 27
- https://github.com/curl/curl/pull/8805#discussion_r985680831

<details open>
<summary><b>英文原文</b></summary>

Very good point! Fixed in next push (also refers to https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless)

</details>

<details>
<summary><b>中文翻译</b></summary>

非常好的一点！在下一次推送中修复（另请参阅https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless）

</details>


#### HQ-34 — @lidel [Documentation]

- 文件: `docs/IPFS.md`
- 行: 4
- https://github.com/curl/curl/pull/8805#discussion_r986831220

<details open>
<summary><b>英文原文</b></summary>

This intro could benefit from additional references to docs:

```suggestion
In IPFS there are two protocols. [IPFS](https://docs.ipfs.tech/concepts/what-is-ipfs/) (immutable data) and [IPNS](https://docs.ipfs.tech/concepts/ipns/) (mutable pointers to immutable data). Their workings are explained in detail [here](https://docs.ipfs.tech/concepts/). The ideal way to access data on the IPFS network is trough those protocols, ensuring the address is not tied to a specific location (HTTP server). For example,  the Big Buck Bunny video can be found by its content-addressing identifier ([CID](https://docs.ipfs.tech/concepts/glossary/#cid)) : `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
```

</details>

<details>
<summary><b>中文翻译</b></summary>

本介绍可以受益于对文档的其他参考：

``建议
IPFS 有两种协议。 [IPFS](https://docs.ipfs.tech/concepts/what-is-ipfs/)（不可变数据）和[IPNS](https://docs.ipfs.tech/concepts/ipns/)（指向不可变数据的可变指针）。 [此处](https://docs.ipfs.tech/concepts/) 详细解释了它们的工作原理。访问 IPFS 网络上的数据的理想方式是通过这些协议，确保地址不绑定到特定位置（HTTP 服务器）。例如，Big Buck Bunny 视频可以通过其内容寻址标识符 ([CID](https://docs.ipfs.tech/concepts/glossary/#cid)) 找到：`ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
````

</details>


#### HQ-35 — @lidel [Bug]

- 文件: `docs/IPFS.md`
- 行: 67
- https://github.com/curl/curl/pull/8805#discussion_r986979571

<details open>
<summary><b>英文原文</b></summary>

@markg85 docs should mention verifiable responses, so users are aware it is a possibility:

````suggestion

## Verifiable retrieval

HTTP clients can decide how much trust and work is delegated to the gateway.  Verifying hashes locally removes the need for trusting gateway with data integrity checks, removing the surface for MITM attacks.

To enable verifiable responses, request [application/vnd.ipld.raw](https://www.iana.org/assignments/media-types/application/vnd.ipld.raw)  (raw block) or [application/vnd.ipld.car](https://www.iana.org/assignments/media-types/application/vnd.ipld.car) (multiple blocks in CAR format), and always ask for CIDs directly (`/ipfs/CID`).

[Content Addressable aRchives (CAR / .car)](https://ipld.io/specs/transport/car/) can be verified with `ipfs dag import` or a standalone  tools like [ipfs-car](https://www.npmjs.com/package/ipfs-car):

```
export IPFS_GATEWAY="https://ipfs.io" 
export CID=bafybeicklkqcnlvtiscr2hzkubjwnwjinvskffn4xorqeduft3wq7vm5u4
curl "ipfs://${CID}?format=car" | ipfs-car --root $CID --output image.jpg
```

For more information and examples, see [HTTP Gateway reference: Trustless, verifiable retrieval](https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless).

````

</details>

<details>
<summary><b>中文翻译</b></summary>

@markg85 文档应该提及可验证的响应，以便用户知道这是一种可能性：

````建议

## 可验证的检索

HTTP 客户端可以决定将多少信任和工作委托给网关。  在本地验证哈希值消除了对具有数据完整性检查的信任网关的需要，从而消除了 MITM 攻击的表面。

要启用可验证的响应，请请求 [application/vnd.ipld.raw](https://www.iana.org/assignments/media-types/application/vnd.ipld.raw)（原始块）或 [application/vnd.ipld.car](https://www.iana.org/assignments/media-types/application/vnd.ipld.car)（CAR 格式的多个块），并始终直接请求 CID (`/ipfs/CID`)。

[内容可寻址存档 (CAR / .car)](https://ipld.io/specs/transport/car/) 可以使用 `ipfs dag import` 或 [ipfs-car](https://www.npmjs.com/package/ipfs-car) 等独立工具进行验证：

````
导出 IPFS_GATEWAY="https://ipfs.io" 
导出 CID=bafybeicklkqcnlvtiscr2hzkubjwnwjinvskffn4xorqeduft3wq7vm5u4
卷曲“ipfs://${CID}?format=car”| ipfs-car --root $CID --输出 image.jpg
````

有关更多信息和示例，请参阅 [HTTP 网关参考：无需信任、可验证的检索](https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless)。

````

</details>


#### HQ-36 — @lidel [Style]

- 文件: `docs/cmdline-opts/ipfs-gateway.d`
- 行: 43
- https://github.com/curl/curl/pull/8805#discussion_r986988312

<details open>
<summary><b>英文原文</b></summary>

```suggestion
A mitigation could be to request response in a verifiable format, allowing you
to locally verify the data integrity. Consult the docs page on delegating trust
and verifiable retrieval of content-addressed data:
https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless
```

</details>

<details>
<summary><b>中文翻译</b></summary>

``建议
缓解措施可能是以可验证的格式请求响应，从而允许您
本地验证数据完整性。请参阅有关委托信任的文档页面
以及内容寻址数据的可验证检索：
https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless
````

</details>


#### HQ-37 — @bagder [Bug]

- 文件: `docs/cmdline-opts/ipfs-gateway.d`
- 行: 9
- https://github.com/curl/curl/pull/8805#discussion_r992016434

<details open>
<summary><b>英文原文</b></summary>

This is not a complete example. Even if we want to keep it short, shouldn't the `ipfs://` part at least get a few hash-looking letters to the right of the double-slashes?

</details>

<details>
<summary><b>中文翻译</b></summary>

这不是一个完整的示例。即使我们想保持简短，“ipfs://”部分不应该至少在双斜杠右侧添加一些看起来像散列的字母吗？

</details>


#### HQ-38 — @bagder [Other]

- 文件: `docs/cmdline-opts/ipfs-gateway.d`
- 行: 7
- https://github.com/curl/curl/pull/8805#discussion_r992024430

<details open>
<summary><b>英文原文</b></summary>

I don't think either of these two options seem related to this. I think maybe `proxy` is one that is closest in functionality, even if it isn't for ipfs.

(Although of course, curl *can* do this IPFS handling over proxy)

</details>

<details>
<summary><b>中文翻译</b></summary>

我认为这两个选项似乎与此无关。我认为“代理”可能是功能最接近的一种，即使它不适用于 ipfs。

（当然，curl *可以*通过代理进行 IPFS 处理）

</details>


#### HQ-39 — @markg85 [Bug]

- 文件: `docs/cmdline-opts/ipfs-gateway.d`
- 行: 7
- https://github.com/curl/curl/pull/8805#discussion_r992237474

<details open>
<summary><b>英文原文</b></summary>

"See-also" makes 0 sense. It's only there because it must be there. I'm fine changing it to whatever is acceptable, anything you put there won't be useful at all.

</details>

<details>
<summary><b>中文翻译</b></summary>

“另请参阅”的意义为 0。它之所以存在只是因为它必须存在。我可以把它改成任何可以接受的东西，你放在那里的任何东西都不会有用。

</details>


#### HQ-40 — @markg85 [Bug]

- 文件: `docs/cmdline-opts/ipfs-gateway.d`
- 行: 9
- https://github.com/curl/curl/pull/8805#discussion_r992239625

<details open>
<summary><b>英文原文</b></summary>

I'll add the big buck bunny hash as an example. It's open source, non affiliated and should even work when a user wants to try it out.

</details>

<details>
<summary><b>中文翻译</b></summary>

我将添加大兔子哈希作为示例。它是开源的、非附属的，甚至在用户想要尝试时也应该可以工作。

</details>


#### HQ-41 — @bagder [Documentation]

- 文件: `docs/cmdline-opts/ipfs-gateway.d`
- 行: 7
- https://github.com/curl/curl/pull/8805#discussion_r992278233

<details open>
<summary><b>英文原文</b></summary>

What do you mean with it makes no sense? This is documentation. We help users by mentioning and referring to other options that the user *might* also (or sometimes rather) want to take a look at when they read about this option. This helps users find what they look for. We want to help our users.

Sure, it's sometimes hard to imagine what the best reference is, but saying that it makes no sense scares me.

</details>

<details>
<summary><b>中文翻译</b></summary>

你说这毫无意义是什么意思？这是文档。我们通过提及和引用用户在阅读此选项时“可能”也（或有时更愿意）查看的其他选项来帮助用户。这可以帮助用户找到他们想要的东西。我们想帮助我们的用户。

当然，有时很难想象最好的参考是什么，但说它毫无意义让我感到害怕。

</details>


#### HQ-42 — @markg85 [Other]

- 文件: `docs/cmdline-opts/ipfs-gateway.d`
- 行: 7
- https://github.com/curl/curl/pull/8805#discussion_r992315153

<details open>
<summary><b>英文原文</b></summary>

I don't think there's any "see-also" applicable here. But if you think proxy does then i'll happily change it to that.

</details>

<details>
<summary><b>中文翻译</b></summary>

我认为这里不存在任何适用的“另见”。但如果您认为代理可以，那么我很乐意将其更改为代理。

</details>


#### HQ-43 — @markg85 [Documentation]

- 文件: `docs/cmdline-opts/ipfs-gateway.d`
- 行: 7
- https://github.com/curl/curl/pull/8805#discussion_r995737654

<details open>
<summary><b>英文原文</b></summary>

Say i'm referring to proxy (the current commit) or mqtt. Both would serve as "examples" of letting curl point to something that isn't http directly. In that mindset they are "relatable" to IPFS.

But it still has nothing to do with IPFS in my opinion.

If we take another example, say http/3, the see-also makes sense with "http1.1 http2". They refer to protocols/pages that very much relate to what you're trying to achieve.

There's just no precedence for IPFS which makes me think any see-also is just not useful.
It would be different if there is another doc (which there isn't) with for example [zeronet](https://zeronet.io/), that is conceptually very relatable to IPFS so a see-also to that would make a lot of sense.

</details>

<details>
<summary><b>中文翻译</b></summary>

- 泄漏已修复。 （希望全部？）
- 前几篇文章中的所有测试用例均已添加并通过。

现在剩下的一切——最后？ - 正在修复这些约 120 个左右的构建无人机找到的需要我修复的内容。

</details>


#### HQ-44 — @markg85 [Bug]

- 文件: `docs/IPFS.md`
- 行: 36
- https://github.com/curl/curl/pull/8805#discussion_r1001969642

<details open>
<summary><b>英文原文</b></summary>

That fails your checks. A line must start with a capital letter. I'm fine calling it Curl, curl, cURL or even a mixture thereof. As long as it doesn't fail compilation.

</details>

<details>
<summary><b>中文翻译</b></summary>

那你的检查就失败了。一行必须以大写字母开头。我可以将其称为“Curl”、“curl”、“cURL”，甚至是它们的组合。只要不编译失败就可以。

</details>


#### HQ-45 — @github-advanced-security[bot] [Bug]

- 文件: `src/tool_operate.c`
- 行: 789
- https://github.com/curl/curl/pull/8805#discussion_r1001971315

<details open>
<summary><b>英文原文</b></summary>

## Possibly wrong buffer size in string copy

Potentially unsafe call to strncpy; third argument should be size of destination.

[Show more details](https://github.com/curl/curl/security/code-scanning/163)

</details>

<details>
<summary><b>中文翻译</b></summary>

## 字符串复制中的缓冲区大小可能错误

对 strncpy 的潜在不安全调用；第三个参数应该是目的地的大小。

[显示更多详细信息](https://github.com/curl/curl/security/code-scanning/163)

</details>


#### HQ-46 — @bagder [Other]

- 文件: `docs/IPFS.md`
- 行: 36
- https://github.com/curl/curl/pull/8805#discussion_r1001974374

<details open>
<summary><b>英文原文</b></summary>

No, because `curl` and `libcurl` are accepted as-is after periods in markdown files.

</details>

<details>
<summary><b>中文翻译</b></summary>

不，因为 `curl` 和 `libcurl` 在 Markdown 文件中的句点之后被按原样接受。

</details>


#### HQ-47 — @sonatype-lift[bot] [Bug]

- 文件: `src/tool_operate.c`
- 行: 789
- https://github.com/curl/curl/pull/8805#discussion_r1001984603

<details open>
<summary><b>英文原文</b></summary>

*NULL_DEREFERENCE:*  pointer `gateway` last assigned on line 788 could be null and is dereferenced by call to `strncpy()` at line 789, column 9.

---

<details><summary><b>ℹ️ Learn about @sonatype-lift commands</b></summary>

You can reply with the following commands. For example, reply with ***@sonatype-lift ignoreall*** to leave out all findings.
| **Command** | **Usage** |
| ------------- | ------------- |
| `@sonatype-lift ignore` | Leave out the above finding from this PR |
| `@sonatype-lift ignoreall` | Leave out all the existing findings from this PR |
| `@sonatype-lift exclude <file\|issue\|path\|tool>` | Exclude specified `file\|issue\|path\|tool` from Lift findings by updating your config.toml file |

**Note:** When talking to LiftBot, you need to **refresh** the page to see its response.
<sub>[Click here](https://github.com/apps/sonatype-lift/installations/new) to add LiftBot to another repo.</sub></details>



---

Was this a good recommendation?
[ [🙁 Not relevant](https://www.sonatype.com/lift-comment-rating?comment=347233852&lift_comment_rating=1) ] - [ [😕 Won't fix](https://www.sonatype.com/lift-comment-rating?comment=347233852&lift_comment_rating=2) ] - [ [😑 Not critical, will fix](https://www.sonatype.com/lift-comment-rating?comment=347233852&lift_comment_rating=3) ] - [ [🙂 Critical, will fix](https://www.sonatype.com/lift-comment-rating?comment=347233852&lift_comment_rating=4) ] - [ [😊 Critical, fixing now](https://www.sonatype.com/lift-comment-rating?comment=347233852&lift_comment_rating=5) ]

</details>

<details>
<summary><b>中文翻译</b></summary>

*NULL_DEREFERENCE:* 最后在第 788 行分配的指针“gateway”可能为 null，并通过调用第 789 行第 9 列的“strncpy()”取消引用。

---

<details><summary><b>ℹ️了解@sonatype-lift命令</b></summary>

您可以使用以下命令进行回复。例如，回复 ***@sonatype-liftignoreall*** 以忽略所有结果。
| **命令** | **使用** |
| ------------- | ------------- |
| `@sonatype-lift 忽略` |忽略此 PR 中的上述发现 |
| `@sonatype-lift 忽略所有` |忽略此 PR 中的所有现有发现 |
| `@sonatype-lift 排除 <文件\|问题\|路径\|工具>` |通过更新您的 config.toml 文件，从 Lift 结果中排除指定的“file\|issue\|path\|tool” |

**注意：**与 LiftBot 对话时，您需要**刷新**页面才能看到其响应。
<sub>[单击此处](https://github.com/apps/sonatype-lift/installations/new) 将 LiftBot 添加到另一个存储库。</sub></details>



---

这是一个好的建议吗？
[🙁 不相关](https://www.sonatype.com/lift-comment- rating?comment=347233852&lift_comment_ rating=1) ] - [ [😕 不会修复](https://www.sonatype.com/lift-comment- rating?comment=347233852&lift_comment_ rating=2) ] - [ [😑 不重要，将修复](https://www.sonatype.com/lift-comment- rating?comment=347233852&lift_comment_ rating=3) ] - [ [🙂 严重，将修复](https://www.sonatype.com/lift-comment- rating?comment=347233852&lift_comment_ rating=4) ] - [[😊 严重，修复现在](https://www.sonatype.com/lift-comment- rating?comment=347233852&lift_comment_ rating=5)]

</details>


#### HQ-48 — @markg85 [Bug]

- 文件: `src/tool_operate.c`
- 行: 789
- https://github.com/curl/curl/pull/8805#discussion_r1001987196

<details open>
<summary><b>英文原文</b></summary>

For the record, disagreed. The destination is a pointer, not a buffer.
Stackoverflow thinks so too, so it must be right ;) (i'm missing a +1 though)
https://stackoverflow.com/questions/9593798/proper-way-to-copy-c-strings

</details>

<details>
<summary><b>中文翻译</b></summary>

根据记录，不同意。目标是指针，而不是缓冲区。
Stackoverflow 也这么认为，所以它一定是正确的;)（不过我错过了 +1）
https://stackoverflow.com/questions/9593798/proper-way-to-copy-c-strings

</details>


#### HQ-49 — @github-advanced-security[bot] [Bug]

- 文件: `src/tool_operate.c`
- 行: 794
- https://github.com/curl/curl/pull/8805#discussion_r1001994876

<details open>
<summary><b>英文原文</b></summary>

## Possibly wrong buffer size in string copy

Potentially unsafe call to strncpy; third argument should be size of destination.

[Show more details](https://github.com/curl/curl/security/code-scanning/164)

</details>

<details>
<summary><b>中文翻译</b></summary>

## 字符串复制中的缓冲区大小可能错误

对 strncpy 的潜在不安全调用；第三个参数应该是目的地的大小。

[显示更多详细信息](https://github.com/curl/curl/security/code-scanning/164)

</details>


#### HQ-50 — @github-advanced-security[bot] [Bug]

- 文件: `src/tool_operate.c`
- 行: 794
- https://github.com/curl/curl/pull/8805#discussion_r1002013230

<details open>
<summary><b>英文原文</b></summary>

## Possibly wrong buffer size in string copy

Potentially unsafe call to strncpy; third argument should be size of destination.

[Show more details](https://github.com/curl/curl/security/code-scanning/165)

</details>

<details>
<summary><b>中文翻译</b></summary>

## 字符串复制中的缓冲区大小可能错误

对 strncpy 的潜在不安全调用；第三个参数应该是目的地的大小。

[显示更多详细信息](https://github.com/curl/curl/security/code-scanning/165)

</details>


#### HQ-51 — @bagder [Other]

- 文件: `src/tool_operate.c`
- 行: 786
- https://github.com/curl/curl/pull/8805#discussion_r1002199367

<details open>
<summary><b>英文原文</b></summary>

You might want `CURLU_GUESS_SCHEME` as a flag in the fourth argument, as that allows the URL to be specified without scheme and curl will then "guess" it. Like if you only provide an IP address without a leading `http://`.

</details>

<details>
<summary><b>中文翻译</b></summary>

您可能希望将“CURLU_GUESS_SCHEME”作为第四个参数中的标志，因为这允许在没有方案的情况下指定 URL，然后curl 将“猜测”它。就像您只提供一个不带前导“http://”的 IP 地址一样。

</details>


#### HQ-52 — @bagder [Other]

- 文件: `src/tool_operate.c`
- 行: 712
- https://github.com/curl/curl/pull/8805#discussion_r1024112153

<details open>
<summary><b>英文原文</b></summary>

if the environment variable is just a `""`, this line will access the buffer on index -1 == not good.

</details>

<details>
<summary><b>中文翻译</b></summary>

如果环境变量只是一个 `""`，则此行将访问索引 -1 == 上的缓冲区，这不好。

</details>


#### HQ-53 — @bagder [Bug]

- 文件: `src/tool_operate.c`
- 行: 848
- https://github.com/curl/curl/pull/8805#discussion_r1024121991

<details open>
<summary><b>英文原文</b></summary>

No need to check for NULL before calling `curl_free()`. It deals with NULL fine.

</details>

<details>
<summary><b>中文翻译</b></summary>

在调用“curl_free()”之前无需检查 NULL。它处理 NULL 很好。

</details>


#### HQ-54 — @markg85 [Other]

- 文件: `src/tool_operate.c`
- 行: 730
- https://github.com/curl/curl/pull/8805#discussion_r1030532927

<details open>
<summary><b>英文原文</b></summary>

Interesting! I'll rewrite that part to use file2string. Thanx fore the hint (and the function)!

</details>

<details>
<summary><b>中文翻译</b></summary>

有趣的！我将重写该部分以使用 file2string。感谢前面的提示（和函数）！

</details>


#### HQ-55 — @markg85 [Bug]

- 文件: `src/tool_operate.c`
- 行: 712
- https://github.com/curl/curl/pull/8805#discussion_r1030731330

<details open>
<summary><b>英文原文</b></summary>

@jzakrzewski I see. Any hint on what a proper fix is there? I can't do the strlen earlier as that will crash if `gateway` = `null` (tried it). Sure, i can put it in a scoped variable, but then i'm wondering what's better. one extra strlen or another if checking for length?

</details>

<details>
<summary><b>中文翻译</b></summary>

@jzakrzewski 我明白了。关于什么是正确的修复有任何提示吗？我不能提前执行 strlen ，因为如果 `gateway` = `null` （尝试过）就会崩溃。当然，我可以将它放在作用域变量中，但我想知道什么更好。如果检查长度，需要一个额外的 strlen 或另一个？

</details>


#### HQ-56 — @jzakrzewski [Other]

- 文件: `src/tool_operate.c`
- 行: 712
- https://github.com/curl/curl/pull/8805#discussion_r1031204730

<details open>
<summary><b>英文原文</b></summary>

I'm not sure what curl style guide says, but `if(gateway && *gateway)` is one option. Otherwise there's also "the long option":
```c
if(gateway) {
  size_t len = strlen(gateway);
  bool add_slash = ((len > 0) && (gateway[len - 1] == '/')) ? FALSE : TRUE;
```
or some other similar combination.
In fact, hiere is a pre-existing example of something similar:
https://github.com/curl/curl/blob/c97ec984fb2bc919a3aa863e0476dffa377b184c/lib/curl_get_line.c#L43-L47

</details>

<details>
<summary><b>中文翻译</b></summary>

我不确定卷曲风格指南说什么，但“if(gateway && *gateway)”是一种选择。否则还有“长选项”：
````c
如果（网关）{
  size_t len = strlen(网关);
  bool add_slash = ((len > 0) && (gateway[len - 1] == '/')) ?假：真；
````
或其他一些类似的组合。
事实上，hiere 是一个预先存在的类似例子：
https://github.com/curl/curl/blob/c97ec984fb2bc919a3aa863e0476dffa377b184c/lib/curl_get_line.c#L43-L47

</details>


#### HQ-57 — @ShadowJonathan [Other]

- 文件: `docs/IPFS.md`
- 行: 51
- https://github.com/curl/curl/pull/8805#discussion_r1085410489

<details open>
<summary><b>英文原文</b></summary>

```suggestion
If you trust this behavior from your gateway of choice then passing the `-L` option will follow the redirect.
```

</details>

<details>
<summary><b>中文翻译</b></summary>

``建议
如果您信任所选网关的此行为，则传递“-L”选项将遵循重定向。
````

</details>


#### HQ-58 — @markg85 [Bug]

- 文件: `src/tool_operate.c`
- 行: 791
- https://github.com/curl/curl/pull/8805#discussion_r1285262155

<details open>
<summary><b>英文原文</b></summary>

fireworks :)

I get it though it would be hypothetical and beyond unlikely imho. The function gets called from url_proto which itself also make such an object and only proceeds if that works.

Anyhow, guarded against it. As it should.

</details>

<details>
<summary><b>中文翻译</b></summary>

烟花:)

我明白了，尽管这只是假设，而且恕我直言，这不太可能。该函数从 url_proto 调用，它本身也生成这样一个对象，并且只有在有效时才会继续。

无论如何，还是要防备一下。正如它应该的那样。

</details>


#### HQ-59 — @bagder [Bug]

- 文件: `.github/scripts/spellcheck.words`
- 行: 350
- https://github.com/curl/curl/pull/8805#discussion_r1295516304

<details open>
<summary><b>英文原文</b></summary>

For most acronyms we decide on a single way to write them and then try to be consistent. Thanks to them being considered bad spelling when done wrong. Should we not stick to one casing for these IPFS acronyms as well?

</details>

<details>
<summary><b>中文翻译</b></summary>

对于大多数首字母缩略词，我们决定采用单一的方式来编写它们，然后尝试保持一致。感谢他们在错误时被认为是错误的拼写。我们不应该对这些 IPFS 首字母缩略词也坚持使用一种大小写吗？

</details>


#### HQ-60 — @bagder [Bug]

- 文件: `.github/scripts/spellcheck.words`
- 行: 352
- https://github.com/curl/curl/pull/8805#discussion_r1295517014

<details open>
<summary><b>英文原文</b></summary>

This is clearly not a correctly spelled word! We need to find another way to not mark this as a misspell.

</details>

<details>
<summary><b>中文翻译</b></summary>

这显然不是一个正确拼写的单词！我们需要找到另一种方法来不将其标记为拼写错误。

</details>


#### HQ-61 — @bagder [Style]

- 文件: `src/tool_operate.c`
- 行: 1508
- https://github.com/curl/curl/pull/8805#discussion_r1295527873

<details open>
<summary><b>英文原文</b></summary>

```suggestion
        if((!strcmp(use_proto.proto, "ipfs") ||
            !strcmp(use_proto.proto, "ipns")) &&
           use_proto.result) {
```

We usually put the operands at the end of the line and indent the following line 
according to the open paren in the previous line.

</details>

<details>
<summary><b>中文翻译</b></summary>

``建议
        if((!strcmp(use_proto.proto, "ipfs") ||
            !strcmp(use_proto.proto, "ipns")) &&
           use_proto.result) {
````

我们通常将操作数放在行尾，并缩进下一行 
根据上一行中的左括号。

</details>


#### HQ-62 — @markg85 [Bug]

- 文件: `.github/scripts/spellcheck.words`
- 行: 387
- https://github.com/curl/curl/pull/8805#discussion_r1295555398

<details open>
<summary><b>英文原文</b></summary>

KUBO (used to be called go-ipfs) is the software name implementing the IPFS protocol stack. I thought the docs as-written had this name in it thus it made sense adding it here. But that's no longer the case in the docs so this one should go.

</details>

<details>
<summary><b>中文翻译</b></summary>

KUBO（以前称为go-ipfs）是实现IPFS协议栈的软件名称。我认为所写的文档中有这个名称，因此在这里添加它是有意义的。但文档中不再是这种情况，所以这个应该消失。

</details>


#### HQ-63 — @markg85 [Documentation]

- 文件: `.github/scripts/spellcheck.words`
- 行: 350
- https://github.com/curl/curl/pull/8805#discussion_r1295559876

<details open>
<summary><b>英文原文</b></summary>

In the IPFS world terminology when we talk about IPFS/IPNS it's written in the capital sense. When it's part of a url it's in the lowercase. I will remove the lowercases and change the docs accordingly. There might be a few places left where different wording could fix it.

</details>

<details>
<summary><b>中文翻译</b></summary>

在 IPFS 世界术语中，当我们谈论 IPFS/IPNS 时，它是大写的。当它是 url 的一部分时，它是小写的。我将删除小写字母并相应地更改文档。可能还有一些地方可以用不同的措辞来解决它。

</details>


#### HQ-64 — @github-advanced-security[bot] [Other]

- 文件: `src/tool_operate.c`
- 行: 943
- https://github.com/curl/curl/pull/8805#discussion_r1298458881

<details open>
<summary><b>英文原文</b></summary>

## Potentially uninitialized local variable

The variable [proto](1) may not be initialized at this access.

[Show more details](https://github.com/curl/curl/security/code-scanning/276)

</details>

<details>
<summary><b>中文翻译</b></summary>

## 可能未初始化的局部变量

变量[proto](1) 在此访问时可能不会被初始化。

[显示更多详细信息](https://github.com/curl/curl/security/code-scanning/276)

</details>


#### HQ-65 — @bagder [Bug]

- 文件: `src/tool_operate.c`
- 行: 1514
- https://github.com/curl/curl/pull/8805#discussion_r1299240805

<details open>
<summary><b>英文原文</b></summary>

Since we already check that `proto` is non-NULL three lines up, there is no need for "safe" versions here...

</details>

<details>
<summary><b>中文翻译</b></summary>

由于我们已经检查了 `proto` 是否为非 NULL 三行，因此这里不需要“安全”版本......

</details>


#### HQ-66 — @bagder [Other]

- 文件: `src/tool_operate.c`
- 行: 936
- https://github.com/curl/curl/pull/8805#discussion_r1299241653

<details open>
<summary><b>英文原文</b></summary>

To me, it seems nicer to return a token for these new schemes as well. Then you can keep the token approach elsewhere and avoid going back to (safe) string compares everywhere.

</details>

<details>
<summary><b>中文翻译</b></summary>

对我来说，为这些新方案返回一个令牌似乎更好。然后，您可以在其他地方保留令牌方法，并避免在任何地方返回（安全）字符串比较。

</details>


#### HQ-67 — @markg85 [Other]

- 文件: `src/tool_operate.c`
- 行: 1774
- https://github.com/curl/curl/pull/8805#discussion_r1299242655

<details open>
<summary><b>英文原文</b></summary>

Yeah, that was my assumption too. That turned out false.
There are some build nodes in one of the many previous buids from today that just fail on that. Believe me, i'm not making these changes for fun anymore.

</details>

<details>
<summary><b>中文翻译</b></summary>

是的，这也是我的假设。结果证明这是错误的。
今天的许多先前构建之一中的一些构建节点只是失败了。相信我，我不再为了好玩而做出这些改变。

</details>


#### HQ-68 — @markg85 [Other]

- 文件: `src/tool_operate.c`
- 行: 936
- https://github.com/curl/curl/pull/8805#discussion_r1299255734

<details open>
<summary><b>英文原文</b></summary>

Done. I did this in the past but failed because i couldn't find where you define the actual list of supported protocols. Found that now, we'll fix the build as much as possible on this approach instead. Much cleaner.

</details>

<details>
<summary><b>中文翻译</b></summary>

很高兴知道，这会节省下一次的推力；）

</details>


#### HQ-69 — @bagder [Bug]

- 文件: `docs/cmdline-opts/ipfs-gateway.d`
- 行: 6
- https://github.com/curl/curl/pull/8805#discussion_r1328392082

<details open>
<summary><b>英文原文</b></summary>

You can probably bump this top `8.4.0` now, as it looks like it should merge there.

</details>

<details>
<summary><b>中文翻译</b></summary>

您现在可能可以突破这个顶部的“8.4.0”，因为它看起来应该合并到那里。

</details>


#### HQ-70 — @bagder [Bug]

- 文件: `src/tool_operate.c`
- 行: 888
- https://github.com/curl/curl/pull/8805#discussion_r1328393163

<details open>
<summary><b>英文原文</b></summary>

TODO: we need to make sure the ipfs docs appear on the site on this URL. It's a job for me once this has merged.

</details>

<details>
<summary><b>中文翻译</b></summary>

TODO：我们需要确保 ipfs 文档出现在该 URL 的网站上。一旦合并，这对我来说就是一份工作。

</details>


#### HQ-71 — @lidel [Bug]

- 文件: `docs/IPFS.md`
- 行: 5
- https://github.com/curl/curl/pull/8805#discussion_r1333235559

<details open>
<summary><b>英文原文</b></summary>

@bagder @markg85 this was not the case when this PR started, but we now have the majority of HTTP2IPFS semantics documented  at https://specs.ipfs.tech/http-gateways/, and we have two important content types registered at IANA.

It would be good to add this section, to convey two ways a gateway can be used (feel free to rephrase as needed):

```suggestion

## IPFS Gateways

IPFS Gateway acts as a bridge between traditional HTTP clients and IPFS.
IPFS Gateway specifications of HTTP semantics can be found [here](https://specs.ipfs.tech/http-gateways/).

### Deserialized responses

By default, a gateway acts as a bridge between traditional HTTP clients and IPFS and performs necessary hash verification and deserialization. Through such gateway, users can download files, directories, and other content-addressed data stored with IPFS or IPNS as if they were stored in a traditional web server.

### Verifiable responses

By explicitly requesting [application/vnd.ipld.raw](https://www.iana.org/assignments/media-types/application/vnd.ipld.raw) or [application/vnd.ipld.car](https://www.iana.org/assignments/media-types/application/vnd.ipld.car) responses, by means defined in [Trustless Gateway Specification](https://specs.ipfs.tech/http-gateways/trustless-gateway/), the user is able to fetch raw content-addressed data and [perform hash verification themselves](https://docs.ipfs.tech/reference/http/gateway/#trustless-verifiable-retrieval).

This enables users to use untrusted, public gateways without worrying they might return invalid/malicious bytes.

```

</details>

<details>
<summary><b>中文翻译</b></summary>

@bagder @markg85 此 PR 开始时情况并非如此，但我们现在在 https://specs.ipfs.tech/http-gateways/ 上记录了大部分 HTTP2IPFS 语义，并且我们在 IANA 注册了两种重要的内容类型。

最好添加此部分，以传达网关的两种使用方式（请根据需要随意改写）：

``建议

## IPFS 网关

IPFS网关充当传统HTTP客户端和IPFS之间的桥梁。
HTTP 语义的 IPFS 网关规范可以在[此处](https://specs.ipfs.tech/http-gateways/)找到。

### 反序列化响应

默认情况下，网关充当传统 HTTP 客户端和 IPFS 之间的桥梁，并执行必要的哈希验证和反序列化。通过这样的网关，用户可以下载使用 IPFS 或 IPNS 存储的文件、目录和其他内容寻址数据，就像存储在传统的 Web 服务器中一样。

### 可验证的响应

通过 [Trustless Gateway] 中定义的方式明确请求 [application/vnd.ipld.raw](https://www.iana.org/assignments/media-types/application/vnd.ipld.raw) 或 [application/vnd.ipld.car](https://www.iana.org/assignments/media-types/application/vnd.ipld.car) 响应规范](https://specs.ipfs.tech/http-gateways/trustless-gateway/)，用户能够获取原始内容寻址数据并[自己执行哈希验证](https://docs.ipfs.tech/reference/http/gateway/#trustless-verifying-retrieval)。

这使用户能够使用不受信任的公共网关，而不必担心它们可能返回无效/恶意字节。

````

</details>


#### HQ-72 — @lidel [Style]

- 文件: `docs/IPFS.md`
- 行: 9
- https://github.com/curl/curl/pull/8805#discussion_r1333264671

<details open>
<summary><b>英文原文</b></summary>

nit: 
- Kubo is one of many implementations of IPFS Gateway (like Nginx and Caddy for HTTP), let's make it more obvious
- linking to specs may be more future-proof and useful for someone trying to understand how compatible endpoint looks like

```suggestion
If you were to be [running your own IPFS node (like Kubo)](https://docs.ipfs.tech/how-to/command-line-quick-start/) then you, by default, also have a [local gateway](https://specs.ipfs.tech/http-gateways/) running. In it's default configuration the earlier example would then also work in this link: `http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
```

</details>

<details>
<summary><b>中文翻译</b></summary>

尼特： 
- Kubo 是 IPFS 网关的众多实现之一（如 Nginx 和 Caddy for HTTP），让我们让它更明显
- 链接到规格对于试图了解兼容端点的外观的人来说可能更具前瞻性和有用性

``建议
如果您要[运行自己的 IPFS 节点（如 Kubo）](https://docs.ipfs.tech/how-to/command-line-quick-start/)，那么默认情况下，您还会运行一个[本地网关](https://specs.ipfs.tech/http-gateways/)。在默认配置中，前面的示例也可以在此链接中工作：“http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi”
````

</details>


#### HQ-73 — @lidel [Other]

- 文件: `docs/IPFS.md`
- 行: 12
- https://github.com/curl/curl/pull/8805#discussion_r1333266269

<details open>
<summary><b>英文原文</b></summary>

```suggestion
The IPFS integration in cURL hides this gateway logic for you. So instead of providing a full URL to a file on IPFS like this:
```

</details>

<details>
<summary><b>中文翻译</b></summary>

``建议
cURL 中的 IPFS 集成为您隐藏了此网关逻辑。因此，不要像这样提供 IPFS 上文件的完整 URL：
````

</details>


#### HQ-74 — @lidel [Style]

- 文件: `docs/cmdline-opts/ipfs-gateway.d`
- 行: 14
- https://github.com/curl/curl/pull/8805#discussion_r1333275311

<details open>
<summary><b>英文原文</b></summary>

nit: this seems outdated, IPFS_GATEWAY is checked first, let's mention it
```suggestion
check if IPFS_GATEWAY environment variable is set,
or if ~/.ipfs/gateway plain text file exists.
```

</details>

<details>
<summary><b>中文翻译</b></summary>

nit：这似乎已经过时了，首先检查 IPFS_GATEWAY，让我们提一下
``建议
检查是否设置了 IPFS_GATEWAY 环境变量，
或者如果 ~/.ipfs/gateway 纯文本文件存在。
````

</details>


#### HQ-75 — @bagder [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1119293619

<details open>
<summary><b>英文原文</b></summary>

Until we have docs and a few test cases for it, it is hard to judge if this works 100% correctly.

</details>

<details>
<summary><b>中文翻译</b></summary>

在我们拥有文档和一些测试用例之前，很难判断这是否 100% 正确。

</details>


#### HQ-76 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1119952977

<details open>
<summary><b>英文原文</b></summary>

> Until we have docs and a few test cases for it, it is hard to judge if this works 100% correctly.

Sure thing!
But i do think i need a little guidance as to what you'd like to see documented and what you'd like to see tested.

For the testing, i suggest that the tests would only validate that - say - `ipfs://QmbGtJg23skhvFmu9mJiePVByhfzu5rwo74MEkVDYAmF5T` translates into the http gateway url that's detected. That could be localhost, could be a custom one, could be dweb.link. Say it's localhost that it should translate to: `http://127.0.0.1:8080/ipfs/QmbGtJg23skhvFmu9mJiePVByhfzu5rwo74MEkVDYAmF5T`

I don't think the tests should actually execute the web request!

Regarding the documentation, what exactly do you think should be documented and where would be the best place for that? I can for example document the logic in detecting the gateway.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 在我们拥有文档和一些测试用例之前，很难判断这是否 100% 正确。

当然可以！
但我确实认为我需要一些指导来了解您希望看到什么记录以及您希望看到什么进行测试。

对于测试，我建议测试仅验证 - 例如 - `ipfs://QmbGtJg23skhvFmu9mJiePVByhfzu5rwo74MEkVDYAmF5T` 转换为检测到的 http 网关 url。这可能是 localhost，可能是自定义的，也可能是 dweb.link。假设它是本地主机，它应该翻译为：`http://127.0.0.1:8080/ipfs/QmbGtJg23skhvFmu9mJiePVByhfzu5rwo74MEkVDYAmF5T`

我认为测试不应该实际执行网络请求！

关于文档，您认为应该记录哪些内容以及记录的最佳位置在哪里？例如，我可以记录检测网关的逻辑。

</details>


#### HQ-77 — @bagder [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1120489700

<details open>
<summary><b>英文原文</b></summary>

I think a fair test would be to use an `ipfs`-using command line and make sure it gets sent off like a proper request based on what the gateway is set to.

Is the gateway supposed to be *anything* ? I mean it accepts all protocols now and right now the code doesn't even check that it is a URL.

</details>

<details>
<summary><b>中文翻译</b></summary>

我认为一个公平的测试是使用“ipfs”命令行，并确保它根据网关的设置像正确的请求一样被发送出去。

网关应该是*任何东西*吗？我的意思是它现在接受所有协议，并且现在代码甚至不检查它是否是 URL。

</details>


#### HQ-78 — @bagder [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1179758610

<details open>
<summary><b>英文原文</b></summary>

Closed after two months with no feedback or action. Feel free to reopen when things move again.

</details>

<details>
<summary><b>中文翻译</b></summary>

两个月后关闭，没有任何反馈或行动。当事情再次发生变化时，请随时重新开放。

</details>


#### HQ-79 — @markg85 [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1186518586

<details open>
<summary><b>英文原文</b></summary>

Hi @bagder, sorry for not being active! This is definitely on my list of things to work on further and complete this implementation. I'll update this pr soon. Definitely still this month!

</details>

<details>
<summary><b>中文翻译</b></summary>

嗨@bagder，很抱歉没有活跃！这绝对是我需要进一步努力并完成此实施的事情清单。我会尽快更新这个公关。这个月肯定还是这样！

</details>


#### HQ-80 — @markg85 [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1195711450

<details open>
<summary><b>英文原文</b></summary>

Could you re-open this PR? I apparently don't have the permission for it.
I pushed a new commit (https://github.com/markg85/curl) with lots of fixed based on your review.

</details>

<details>
<summary><b>中文翻译</b></summary>

你能重新打开这个 PR 吗？我显然没有这个权限。
我推送了一个新的提交（https://github.com/markg85/curl），根据您的评论进行了很多修复。

</details>


#### HQ-81 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1197277495

<details open>
<summary><b>英文原文</b></summary>

Feel free to have a new fresh look at the latest patch.

I rewrote the url rewriting part completely to make use of curl API methods. There is now no custom parsing anymore besides the check to see if the parsed protocol is ipfs or ipns to even enter this code path to begin with.

What's still missing in the gateway detection part is a default fallback (when no gateway is found) to dweb.link. Just for reference, that site is maintained by ProtocolLabs (the creators of IPFS) and is allowed to be the fallback. Same is done on the ffmpeg side of things.

</details>

<details>
<summary><b>中文翻译</b></summary>

请随意查看最新补丁以焕然一新。

我完全重写了url重写部分以利用curl API方法。现在，除了检查解析的协议是否是 ipfs 或 ipns 之外，不再进行自定义解析，甚至可以输入此代码路径来开始。

网关检测部分仍然缺少的是 dweb.link 的默认回退（当未找到网关时）。仅供参考，该站点由 ProtocolLabs（IPFS 的创建者）维护，并且可以作为后备站点。 ffmpeg 方面也做了同样的事情。

</details>


#### HQ-82 — @bagder [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1197435091

<details open>
<summary><b>英文原文</b></summary>

> dweb.link. ... is allowed to be the fallback

The IPFS gateway gets to see all the IPFS traffic as there is no extra security layer on top of this. Using an IPFS gateway means you blindly trust that server and its operators and allow them to see and possibly even tamper with the data (and you can't tell). It's a really big deal. I don't think we should have any "random" site out there as a default gateway without very huge warning letters and flashing alarms going off.

</details>

<details>
<summary><b>中文翻译</b></summary>

> dweb.link。 ...可以作为后备

IPFS 网关可以查看所有 IPFS 流量，因为在此之上没有额外的安全层。使用 IPFS 网关意味着您盲目信任该服务器及其运营商，并允许他们查看甚至可能篡改数据（而您无法辨别）。这确实是一件大事。我认为我们不应该有任何“随机”站点作为默认网关，除非有非常大的警告信和闪烁的警报。

</details>


#### HQ-83 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1197438970

<details open>
<summary><b>英文原文</b></summary>

> I don't think we should have any "random" site out there as a default gateway without very huge warning letters and flashing alarms going off.

The intent of having this is to give an "ipfs always works" idea. As it first will want to find a local gateway and then uses dweb.link as fallback. On the ffmpeg side this concern is sort of mitigated by just printing a chunk of text as warning notifying the user that dweb.link is used and that the user really should set up a local node instead. Is such a solution acceptable for curl too?

</details>

<details>
<summary><b>中文翻译</b></summary>

> 我认为我们不应该有任何“随机”站点作为默认网关，除非有非常大的警告信和闪烁的警报。

这样做的目的是为了传达“ipfs 始终有效”的想法。因为它首先想要找到本地网关，然后使用 dweb.link 作为后备。在 ffmpeg 方面，通过打印一大块文本作为警告，通知用户使用了 dweb.link 并且用户确实应该设置本地节点，可以缓解这种担忧。这样的解决方案对于curl来说也可以接受吗？

</details>


#### HQ-84 — @bagder [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1197477205

<details open>
<summary><b>英文原文</b></summary>

It makes me uncomfortable. The admins of that single gateway gets super powers and control over so many users' potential traffic when someone convinces ordinary users out there to run a curl command line using ipfs.

I understand the point of why someone might want to do this. I'm just not sure I agree that the method is a very good one for users ultimately. Using a gateway to access ipfs in the first place is a shaky thing, and you really should trust the gateway before you use it. I don't see how we can tell the world to trust dweb.link by default.

</details>

<details>
<summary><b>中文翻译</b></summary>

这让我很不舒服。当有人说服普通用户使用 ipfs 运行 curl 命令行时，该网关的管理员就获得了超级权力并控制了如此多用户的潜在流量。

我理解为什么有人可能想这样做的意义。我只是不确定我是否同意该方法最终对用户来说是一种非常好的方法。首先使用网关访问 ipfs 是一件不稳定的事情，在使用网关之前你确实应该信任它。我不明白我们如何告诉世界默认信任 dweb.link。

</details>


#### HQ-85 — @jzakrzewski [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1197666108

<details open>
<summary><b>英文原文</b></summary>

A wild idea - fail if no local node can be detected but point users to "dweb.link" that they can enable if they trust them. It could still be seen as an "endorsement" from curl though and I don't know if it's desired.
What y'all think?

</details>

<details>
<summary><b>中文翻译</b></summary>

一个疯狂的想法 - 如果无法检测到本地节点，则失败，但将用户指向“dweb.link”，如果他们信任他们，他们就可以启用该链接。不过，它仍然可以被视为来自curl的“认可”，我不知道它是否是需要的。
大家觉得怎么样？

</details>


#### HQ-86 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1198033672

<details open>
<summary><b>英文原文</b></summary>

I was thinking about something like that too @jzakrzewski 
When no gateway is detected curl should then probably spit out some text telling the user what to do to make it work. In there could be an example with dweb.link. It could look as simple as:
 `# IPGS_GATEWAY=https://dweb.link curl ipfs://<cid>`

What are your thoughts on that?

</details>

<details>
<summary><b>中文翻译</b></summary>

我也在想类似的事情@jzakrzewski 
当没有检测到网关时，curl 可能会吐出一些文本，告诉用户该怎么做才能使其工作。其中可能有一个 dweb.link 的示例。它可能看起来很简单：
 `# IPGS_GATEWAY=https://dweb.link curl ipfs://<cid>`

您对此有何看法？

</details>


#### HQ-87 — @lidel [Documentation]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1199427911

<details open>
<summary><b>英文原文</b></summary>

To be honest, hardcoding a specific gateway in a low level tool like `curl` makes me uncomfortable  too.
Technical users lose the opportunity to learn more about the ease of switching between gateways, and that they can run their own. 

@bagder thoughts on opt-in options below? 
"no gateway set" error is a good opportunity to educate

### (A) No endpoint endorsement at all

```console
$ curl ipfs://bafkreicysg23kiwv34eg2d7qweipxwosdo2py4ldv42nbauguluen5v6am
Error: local gateway not found and/or IPFS_GATEWAY is not set
Learn how to run one: https://docs.ipfs.tech/install/command-line/

$ IPFS_GATEWAY=https://ipfs.io curl ipfs://bafkreicysg23kiwv34eg2d7qweipxwosdo2py4ldv42nbauguluen5v6am
hello
```

### (B) Small  endorsement of ipfs.io

If we want to show people "quick fix" option:

```console
$ curl ipfs://bafkreicysg23kiwv34eg2d7qweipxwosdo2py4ldv42nbauguluen5v6am
Error: local gateway not found and/or IPFS_GATEWAY is not set. 
Try: IPFS_GATEWAY=https://ipfs.io
or run your own: https://docs.ipfs.tech/install/command-line/
```

</details>

<details>
<summary><b>中文翻译</b></summary>

老实说，在像“curl”这样的低级工具中对特定网关进行硬编码也让我感到不舒服。
技术用户失去了更多了解网关之间切换的便利性以及他们可以运行自己的网关的机会。 

@bagder 对下面的选择加入选项有何看法？ 
“未设置网关”错误是一个很好的教育机会

### (A) 根本没有端点认可

``控制台
$ 卷曲 ipfs://bafkreicysg23kiwv34eg2d7qweipxwosdo2py4ldv42nbauguluen5v6am
错误：未找到本地网关和/或未设置 IPFS_GATEWAY
了解如何运行：https://docs.ipfs.tech/install/command-line/

$ IPFS_GATEWAY=https://ipfs.io 卷曲 ipfs://bafkreicysg23kiwv34eg2d7qweipxwosdo2py4ldv42nbauguluen5v6am
你好
````

### (B) ipfs.io 的小背书

如果我们想向人们展示“快速修复”选项：

``控制台
$ 卷曲 ipfs://bafkreicysg23kiwv34eg2d7qweipxwosdo2py4ldv42nbauguluen5v6am
错误：未找到本地网关和/或未设置 IPFS_GATEWAY。 
尝试：IPFS_GATEWAY=https://ipfs.io
或运行您自己的：https://docs.ipfs.tech/install/command-line/
````

</details>


#### HQ-88 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1202538486

<details open>
<summary><b>英文原文</b></summary>

Any update here?
I'd like to finalize this patch and like to know what still needs to be done to get it in that shape.

The things i know i'm waiting on:
- How/if a fallback is done. If not at all (option a [from this post](https://github.com/curl/curl/pull/8805#issuecomment-1199427911)) then the current patch reflects this. I prefer to go for option b though.
- If the redirect option as-is in the current patch is OK?

I probably do still have to make some test cases. Not exactly sure how that's supposed to work but i'll figure that out of the functionality is agreed upon.

Is there anything i'm missing?

</details>

<details>
<summary><b>中文翻译</b></summary>

这里有更新吗？
我想完成这个补丁，并想知道还需要做什么才能使其达到这种状态。

我知道我正在等待的事情：
- 如何/是否完成后备。如果根本没有（选项a [来自这篇文章](https://github.com/curl/curl/pull/8805#issuecomment-1199427911)），那么当前的补丁反映了这一点。不过我更喜欢选择 b 选项。
- 当前补丁中的重定向选项是否可以？

我可能仍然需要做一些测试用例。不太确定它应该如何工作，但我会认为功能已达成一致。

我有什么遗漏的吗？

</details>


#### HQ-89 — @bagder [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1202723029

<details open>
<summary><b>英文原文</b></summary>

>     * How/if a fallback is done. If not at all (option a [from this post](https://github.com/curl/curl/pull/8805#issuecomment-1199427911)) then the current patch reflects this. I prefer to go for option b though.

I would like any URLs mentioned for further documentation to go to curl.se rather than an externally controlled site/domain. That page may then refer to other sites etc, as then we can update accordingly in the future when we feel the need to.

>     * If the redirect option as-is in the current patch is OK?

I don't understand why you (as in the IPFS community) consider a simple HTTP 30x-redirect a "gateway" at all. That's just a bounce-off away to another host (that runs the real gateway), and doing that without users being fully aware of it feels borderline disingenuous. 

So no, I don't think curl should follow such redirects by default. It is almost exactly the same situation as with other HTTP redirects.

> I probably do still have to make some test cases. Not exactly sure how that's supposed to work but i'll figure that out of the functionality is agreed upon.
> 
> Is there anything i'm missing?

Docs. I think maybe `docs/URL-SYNTAX.md` could use an IPFS section that describes how it works.

</details>

<details>
<summary><b>中文翻译</b></summary>

> * 如何/是否完成后备。如果根本没有（选项a [来自这篇文章](https://github.com/curl/curl/pull/8805#issuecomment-1199427911)），那么当前的补丁反映了这一点。不过我更喜欢选择 b 选项。

我希望进一步文档中提到的任何 URL 都转到curl.se，而不是外部控制的站点/域。该页面可能会引用其他网站等，这样我们就可以在将来当我们认为有需要时进行相应更新。

> * 当前补丁中的重定向选项是否可以？

我根本不明白为什么您（如在 IPFS 社区中）将简单的 HTTP 30x 重定向视为“网关”。这只是反弹到另一台主机（运行真正的网关），在用户没有完全意识到的情况下这样做感觉有点不诚实。 

所以不，我认为curl 不应该默认遵循这样的重定向。这与其他 HTTP 重定向的情况几乎完全相同。

> 我可能还需要做一些测试用例。不太确定它应该如何工作，但我会认为功能已达成一致。
> 
> 我有什么遗漏的吗？

文档。我认为也许 `docs/URL-SYNTAX.md` 可以使用 IPFS 部分来描述它的工作原理。

</details>


#### HQ-90 — @bagder [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1207399304

<details open>
<summary><b>英文原文</b></summary>

Wouldn't it make sense to provide a `--ipfs-gateway` option to allow users to set/override the dedicated gateway for that particular URL/command line? Then a single command line could use separate gateways and users can decide to overwrite what's in the file system or env variables.

</details>

<details>
<summary><b>中文翻译</b></summary>

提供一个“--ipfs-gateway”选项来允许用户设置/覆盖该特定 URL/命令行的专用网关难道没有意义吗？然后，单个命令行可以使用单独的网关，并且用户可以决定覆盖文件系统或环境变量中的内容。

</details>


#### HQ-91 — @markg85 [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1207407724

<details open>
<summary><b>英文原文</b></summary>

Hi @bagder 

I'm actually doing the same in ffmpeg (there is a `-gateway` option provided that you already use `ffplay ipfs://...`).

Adding such an option to cURL seems fine by me. But... i would still insist on cURL handling the IPFS_GATEWAY environment variable too. The decision flow would be like this (the same flow is used in ffmpeg):

![image](https://user-images.githubusercontent.com/49061/183292677-c161cd7d-793a-4ec4-989d-b7576b0f9a49.png)

The only exception here is to not fall back on dweb.link.
Looking forward to hearing your thoughts on this!

</details>

<details>
<summary><b>中文翻译</b></summary>

嗨@bagder 

我实际上在 ffmpeg 中做了同样的事情（如果您已经使用“ffplay ipfs://...”，则有一个“-gateway”选项）。

在 cURL 中添加这样的选项对我来说似乎没问题。但是...我仍然坚持 cURL 也处理 IPFS_GATEWAY 环境变量。决策流程如下（ffmpeg 中使用相同的流程）：

![图片](https://user-images.githubusercontent.com/49061/183292677-c161cd7d-793a-4ec4-989d-b7576b0f9a49.png)

这里唯一的例外是不要依赖 dweb.link。
期待听到您对此的想法！

</details>


#### HQ-92 — @bagder [Documentation]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1207495383

<details open>
<summary><b>英文原文</b></summary>

Sure, I didn't say anything else. As long as the details are documented of course!

</details>

<details>
<summary><b>中文翻译</b></summary>

当然，我没说别的。当然，只要记录详细信息即可！

</details>


#### HQ-93 — @markg85 [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1207497736

<details open>
<summary><b>英文原文</b></summary>

Awesome! I'll update this patch in the next few days with everything that was discussed.

</details>

<details>
<summary><b>中文翻译</b></summary>

惊人的！我将在接下来的几天内更新此补丁，其中包含讨论的所有内容。

</details>


#### HQ-94 — @markg85 [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1215735331

<details open>
<summary><b>英文原文</b></summary>

> Awesome! I'll update this patch in the next few days with everything that was discussed.

To quote myself here.
This is going to take a little longer as it's slightly more complex then anticipated.

I'll persist, this will land in one form or another. We'll get there.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 太棒了！我将在接下来的几天内更新此补丁，其中包含讨论的所有内容。

在这里引用我自己的话。
这将需要更长的时间，因为它比预期的稍微复杂一些。

我会坚持下去，这将以一种或另一种形式实现。我们会到达那里。

</details>


#### HQ-95 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1236215429

<details open>
<summary><b>英文原文</b></summary>

Getting there. I'm about to push an update here covering most things discussed thus far (tests are still missing though). What i'm working on now is the documentation part.

Earlier we said/concluded that error messages could refer to a web link on the cURL site. But while creating this it might be fine pointing to the future `docs/IPFS.md` readme file here on github?

What are your thoughts on this @bagder? On the cURL site is definitely fine by me too, but for that i would need a bit of an example of how where you want to include such information?

</details>

<details>
<summary><b>中文翻译</b></summary>

到达那里。我将在这里推送更新，涵盖迄今为止讨论的大多数内容（尽管仍然缺少测试）。我现在正在做的是文档部分。

之前我们说过/得出结论，错误消息可能引用 cURL 站点上的 Web 链接。但是，在创建此文件时，指向 github 上未来的“docs/IPFS.md”自述文件可能会更好？

你对这个@bagder 有什么看法？在 cURL 网站上我也绝对没问题，但为此我需要一些示例来说明如何在何处包含此类信息？

</details>


#### HQ-96 — @dfandrich [Documentation]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1236238682

<details open>
<summary><b>英文原文</b></summary>

On Sat, Sep 03, 2022 at 05:00:04PM -0700, Mark Gaiser wrote:
> Earlier we said/concluded that error messages could refer to a web link on the
> cURL site. But while creating this it might be fine pointing to the future docs
> /IPFS.md readme file here on github?

My preference would be to point to curl.se.  If Microsoft goes rogue and we have
to move away from Github, the link will still be valid.

Dan

</details>

<details>
<summary><b>中文翻译</b></summary>

2022 年 9 月 3 日星期六下午 05:00:04 -0700，Mark Gaiser 写道：
> 早些时候我们说过/得出结论，错误消息可能引用了网站上的网络链接
> 卷曲站点。但是在创建这个时，指向未来的文档可能会很好
> /IPFS.md 自述文件在 github 上吗？

我的偏好是指向curl.se。  如果微软变得流氓，我们就有了
如果离开 Github，该链接仍然有效。

担

</details>


#### HQ-97 — @bagder [Documentation]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1236347127

<details open>
<summary><b>英文原文</b></summary>

Our standard procedure is to make a markdown document in `docs/`, then have that rendered as a web page on the web site and that version on the website is what we link to. We do it for http2, http3, cookies and more.

</details>

<details>
<summary><b>中文翻译</b></summary>

我们的标准程序是在“docs/”中制作一个 Markdown 文档，然后将其呈现为网站上的网页，网站上的版本就是我们链接到的版本。我们为 http2、http3、cookie 等执行此操作。

</details>


#### HQ-98 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1236387190

<details open>
<summary><b>英文原文</b></summary>

Nice, thank you!
I'll follow that approach (curl.se/docs/ipfs.html) and thus a `docs/IPFS.md`.

I will try to keep the docs "to the point" with regards to cURL. Like explaining the gateway fallback logic should probably refer to the spec link on IPFS and not be explained on curl too as that would effectively be docs duplication between curl and IPFS.

</details>

<details>
<summary><b>中文翻译</b></summary>

很好，谢谢！
我将遵循这种方法（curl.se/docs/ipfs.html），从而创建“docs/IPFS.md”。

关于 cURL，我将尽力使文档“切中要害”。就像解释网关回退逻辑一样，应该参考 IPFS 上的规范链接，而不是在curl 上进行解释，因为这实际上是curl 和IPFS 之间的文档重复。

</details>


#### HQ-99 — @markg85 [Style]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1242019018

<details open>
<summary><b>英文原文</b></summary>

Large commit, many changes!

A couple open questions:
1. The references to the docs and the docs themselves. If you could check if that's done properly? Also, @lidel, if you have some time. Could you perhaps look at those same docs too?
2. How do i detect a malformed url? Currently a gateway that for example has `https://ipfs,io` (note the intentional comma) passes just fine. I want those kind of semantic url errors to be detected as `CURLE_URL_MALFORMAT`, or that was the intention.

Looking forward to the comments! :)

Edit.
If you want to see the IPFS.md in formatted form, here's the hackmd link for that: https://hackmd.io/@markg85/rkLIZqOeo

</details>

<details>
<summary><b>中文翻译</b></summary>

大承诺，多变化！

几个悬而未决的问题：
1. 对文档的引用以及文档本身。您是否可以检查一下是否正确完成？另外，@lidel，如果你有时间的话。您也可以看看这些相同的文档吗？
2. 如何检测格式错误的网址？目前，例如具有“https://ipfs,io”（注意有意的逗号）的网关可以正常通过。我希望将此类语义 URL 错误检测为“CURLE_URL_MALFORMAT”，或者这就是意图。

期待评论！ ：）

编辑。
如果您想查看格式化形式的 IPFS.md，请参阅以下 hackmd 链接：https://hackmd.io/@markg85/rkLIZqOeo

</details>


#### HQ-100 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1258557269

<details open>
<summary><b>英文原文</b></summary>

> This PR fails many CI jobs, it has git conflicts, it lacks tests.

I missed the conflict completely.. The tests here, while thorough, are so many mails that it's easy to miss the actual issue.
Looks like the failed tests are in docs tests.

Sidenote, i could really use your input on those open questions i have. Specifically about detecting a malformed URL.

I want to update this patch asap but missing that info is kinda blocking me.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 这个 PR 失败了许多 CI 作业，它有 git 冲突，它缺乏测试。

我完全错过了冲突。这里的测试虽然彻底，但邮件太多，很容易错过实际问题。
看起来失败的测试在文档测试中。

旁注，我真的可以利用你的意见来解决我的那些悬而未决的问题。特别是关于检测格式错误的 URL。

我想尽快更新此补丁，但缺少该信息有点阻碍我。

</details>


#### HQ-101 — @bagder [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1259546290

<details open>
<summary><b>英文原文</b></summary>

At the end of the test run it says which tests that failed: 971 and 1139

If you check their outputs they explain pretty well what they found:

Test 971
~~~
--ipfs-gateway is in the option directory but not in ./../docs/options-in-versions!
~~~

Test 1139
~~~
--ipfs-gateway is not in curl.1 tool_listhelp.c (but in tool_getparam.c)
~~~

>  i could really use your input on those open questions i have. Specifically about detecting a malformed URL.

What about them?

</details>

<details>
<summary><b>中文翻译</b></summary>

在测试运行结束时，它会显示哪些测试失败：971 和 1139

如果你检查他们的输出，他们很好地解释了他们的发现：

测试971
~~~
--ipfs-gateway 位于选项目录中，但不在 ./../docs/options-in-versions 中！
~~~

测试 1139
~~~
--ipfs-gateway 不在curl.1 tool_listhelp.c 中（但在tool_getparam.c 中）
~~~

> 我真的可以利用你的意见来解决我的那些悬而未决的问题。特别是关于检测格式错误的 URL。

他们呢？

</details>


#### HQ-102 — @markg85 [Performance]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1260050990

<details open>
<summary><b>英文原文</b></summary>

> At the end of the test run it says which tests that failed: 971 and 1139
> 
> If you check their outputs they explain pretty well what they found:
> 
> Test 971
> 
> ```
> --ipfs-gateway is in the option directory but not in ./../docs/options-in-versions!
> ```
> 
> Test 1139
> 
> ```
> --ipfs-gateway is not in curl.1 tool_listhelp.c (but in tool_getparam.c)
> ```

I did find them too, just some comments on the CI system that's **really** annoying. You can't help it, seems a github thing. The log is massive! So what would you do, CTRL+F on error or fatal. That doesn't work because the log has some weird "loading what you see" logic. Meaning you won't even find something that's a couple "pages downs" because that text isn't loaded... So next, you search with the search function on that page. And that already is soooooo incredibly slow that i'm getting a browser popup to kill the page due to stalled js.

Again, i found it but yeah it's an annoying system.

> 
> > i could really use your input on those open questions i have. Specifically about detecting a malformed URL.
> 
> What about them?

To quote myself:
**>How do i detect a malformed url? Currently a gateway that for example has https://ipfs,io (note the intentional comma) passes just fine. I want those kind of semantic url errors to be detected as CURLE_URL_MALFORMAT, or that was the intention.**

I have no clue how to do that. Knowing if a URL is semantically valid would help - a lot - in some error cases.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 在测试运行结束时，它会显示哪些测试失败：971 和 1139
> 
> 如果你检查他们的输出，他们会很好地解释他们的发现：
> 
> 测试 971
> 
> ```
> --ipfs-gateway 位于选项目录中，但不在 ./../docs/options-in-versions 中！
> ```
> 
> 测试 1139
> 
> ```
> --ipfs-gateway 不在curl.1 tool_listhelp.c 中（但在tool_getparam.c 中）
> ```

我也确实找到了它们，只是一些关于 CI 系统的评论，这真的很烦人。你无法帮助它，似乎是 github 的事情。日志很大！那么你会怎么做，出现错误或致命时按 CTRL+F。这不起作用，因为日志有一些奇怪的“加载你所看到的”逻辑。这意味着您甚至找不到一些“向下几页”的内容，因为该文本未加载......所以接下来，您使用该页面上的搜索功能进行搜索。这已经太慢了，我因为 js 停滞而弹出浏览器来终止页面。

我再次找到了它，但这是一个烦人的系统。

> 
>> 我真的可以利用你的意见来解决我的那些悬而未决的问题。特别是关于检测格式错误的 URL。
> 
> 他们呢？

引用我自己的话：
**>如何检测格式错误的网址？目前，例如具有 https://ipfs,io（注意有意的逗号）的网关可以正常通过。我希望将此类语义 url 错误检测为 CURLE_URL_MALFORMAT，或者这就是意图。**

我不知道该怎么做。在某些错误情况下，了解 URL 在语义上是否有效会很有帮助。

</details>


#### HQ-103 — @bagder [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1260520537

<details open>
<summary><b>英文原文</b></summary>

> The log is massive

Yes, that's to help us analyze what went wrong if something fails. It is the curl test suite running in a VM somewhere. You could also run that locally on your machine and then you would have caught these mistakes yourself before the CI jobs got involved.

If you have suggestions on how to improve the CI system, then please bring them!

> How do i detect a malformed url?

If the URL parser accepts the URL I think that's enough. It might still fail the transfer later of course.

> Currently a gateway that for example has https://ipfs,io/ (note the intentional comma) passes just fine. I want those kind of semantic url errors to be detected as CURLE_URL_MALFORMAT, or that was the intention.

You'll appreciate #9608 that was just merged.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 日志量很大

是的，这是为了帮助我们在出现故障时分析出了什么问题。它是在某处虚拟机中运行的curl 测试套件。您也可以在您的机器上本地运行它，然后在 CI 作业介入之前您自己就会发现这些错误。

如果您对如何改进 CI 系统有建议，请提出来！

> 如何检测格式错误的网址？

如果 URL 解析器接受 URL，我认为这就足够了。当然，稍后传输仍然可能失败。

> 当前，例如具有 https://ipfs,io/（注意有意的逗号）的网关可以正常通过。我希望将此类语义 url 错误检测为 CURLE_URL_MALFORMAT，或者这就是意图。

您会欣赏刚刚合并的#9608。

</details>


#### HQ-104 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1260643323

<details open>
<summary><b>英文原文</b></summary>

> > The log is massive
> 
> Yes, that's to help us analyze what went wrong if something fails. It is the curl test suite running in a VM somewhere. You could also run that locally on your machine and then you would have caught these mistakes yourself before the CI jobs got involved.
> 
> If you have suggestions on how to improve the CI system, then please bring them!

Nope. But i'll run them locally from now on. That might improve my experience ;)

> You'll appreciate #9608 that was just merged.

Yup! Exactly what i was looking for! Thanx for the pointer.

</details>

<details>
<summary><b>中文翻译</b></summary>

>> 日志海量
> 
> 是的，这是为了帮助我们在出现故障时分析出了什么问题。它是在某处虚拟机中运行的curl 测试套件。您也可以在您的机器上本地运行它，然后在 CI 作业介入之前您自己就会发现这些错误。
> 
> 如果您对如何改进 CI 系统有建议，请提出来！

没有。但从现在开始我将在本地运行它们。这可能会改善我的体验；）

> 你会欣赏刚刚合并的#9608。

是的！正是我正在寻找的！谢谢指点。

</details>


#### HQ-105 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1262765900

<details open>
<summary><b>英文原文</b></summary>

@bagder could you re-re-re-re-review it :)

The code should be about done now.
Last thing - as far as i know - is testcases.

As for the 2 breaking testcases.. No clue how to fix those. Any hint there?

</details>

<details>
<summary><b>中文翻译</b></summary>

@bagder 你能重新重新重新审查它吗:)

代码现在应该已经完成了。
最后一件事 - 据我所知 - 是测试用例。

至于两个破坏测试用例..不知道如何修复它们。有什么提示吗？

</details>


#### HQ-106 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1262773283

<details open>
<summary><b>英文原文</b></summary>

... oh, perhaps i do know how to fix 1 of the 2 errors:
`docs/IPFS.md:33:76: weasel_words.very Substitute 'damn' every time you're inclined to write 'very'; your editor will delete it and the writing will be just as it should be.`

Seriously?
... please just say what is supposed to happen. This is a form of cryptic description that really doesn't help at all when going through the already super painful CI.

**edit**
To amend, i had the word "very" in there which caused this to fail. Removing it fixed it. The error let me to believe i had a "damn" in there. But it was the word "very". **Just say that**.

</details>

<details>
<summary><b>中文翻译</b></summary>

...哦，也许我确实知道如何修复 2 个错误中的 1 个：
`docs/IPFS.md:33:76: weasel_words.very 每当你想写“very”时就用“damn”代替；你的编辑会删除它，写作就会像它应该的那样。

认真的吗？
...请说出应该发生什么。这是一种神秘的描述形式，在经历已经非常痛苦的 CI 时实际上没有任何帮助。

**编辑**
要修改的是，我在那里使用了“非常”一词，导致此操作失败。删除它修复了它。这个错误让我相信我里面有一个“该死的”。但就是一个“非常”字。 **就这么说吧**。

</details>


#### HQ-107 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1263402444

<details open>
<summary><b>英文原文</b></summary>

Any hint on how to get the spellcheck to swallow `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`?

I did edit cleanspell.pl to add ipfs and ipns hoping that it would be used for url regular expression stuff (which looks like it) and get through it that way. But looks like cleanspell.pl either isn't used for the docs files or my change isn't working properly?

Should i revert the change in cleanspell.pl? Or is it fine to have it in there too?

</details>

<details>
<summary><b>中文翻译</b></summary>

有关如何让拼写检查吞掉“ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi”的任何提示？

我确实编辑了 cleanspell.pl 以添加 ipfs 和 ipns 希望它将用于 url 正则表达式内容（看起来像它）并以这种方式完成它。但看起来 cleanspell.pl 要么没有用于文档文件，要么我的更改无法正常工作？

我应该恢复 cleanspell.pl 中的更改吗？或者也可以把它放在那里吗？

</details>


#### HQ-108 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1264353675

<details open>
<summary><b>英文原文</b></summary>

**Yes!** I finally managed to silence the spell checker. More backticks were needed.

@bagder could you have another look at the files where you had comments on, just to see if it's ok as-is.

Only thing left for me is making some testcases, right?

</details>

<details>
<summary><b>中文翻译</b></summary>

**是的！** 我终于设法让拼写检查器静音。需要更多的反引号。

@bagder你可以再看一下你有评论的文件，看看它是否可以按原样。

我唯一剩下的就是制作一些测试用例，对吧？

</details>


#### HQ-109 — @bagder [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1274324159

<details open>
<summary><b>英文原文</b></summary>

Also, look how this fails almost all CI jobs. `make test` locally will most likely reproduce them.

</details>

<details>
<summary><b>中文翻译</b></summary>

另外，看看这如何导致几乎所有 CI 作业失败。在本地“make test”很可能会重现它们。

</details>


#### HQ-110 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1274575013

<details open>
<summary><b>英文原文</b></summary>

> Also, look how this fails almost all CI jobs. `make test` locally will most likely reproduce them.

Please do enlighten me how to see what's wrong!
These test results make 0 sense to me.
Let's take testcase 371 for example from any of the build nodes. It's "error" is this:

```
2022-10-03T11:56:45.1622386Z test 0371...[using more -o than URLs in the command line]
2022-10-03T11:56:45.1793310Z 
2022-10-03T11:56:45.1793974Z  371: stderr FAILED:
2022-10-03T11:56:45.1814569Z --- log/check-expected	2022-10-03 11:56:45.174385077 +0000
2022-10-03T11:56:45.1815253Z +++ log/check-generated	2022-10-03 11:56:45.174385077 +0000
2022-10-03T11:56:45.1815758Z @@ -1 +1,3 @@
2022-10-03T11:56:45.1816598Z +curl: IPFS automatic gateway detection failure. Visit https://curl.se/docs/ipfs.html#Malformed-gateway-URL for more information for more information[LF]
2022-10-03T11:56:45.1817322Z +curl: try 'curl --help' or 'curl --manual' for more information[LF]
2022-10-03T11:56:45.1817766Z  Warning: Got more output options than URLs[LF]
2022-10-03T11:56:45.1818178Z == Contents of files in the log/ dir after test 371
2022-10-03T11:56:45.1818588Z === Start of file check-expected
2022-10-03T11:56:45.1818926Z  Warning: Got more output options than URLs[LF]
2022-10-03T11:56:45.1819306Z === End of file check-expected
2022-10-03T11:56:45.1819669Z === Start of file check-generated
2022-10-03T11:56:45.1820303Z  curl: IPFS automatic gateway detection failure. Visit https://curl.se/docs/ipfs.html#Malformed-gateway-URL for more information for more information[LF]
2022-10-03T11:56:45.1820924Z  curl: try 'curl --help' or 'curl --manual' for more information[LF]
2022-10-03T11:56:45.1821317Z  Warning: Got more output options than URLs[LF]
2022-10-03T11:56:45.1821679Z === End of file check-generated
2022-10-03T11:56:45.1821986Z === Start of file commands.log
2022-10-03T11:56:45.1822707Z  ../src/curl --output log/curl371.out  --include --trace-ascii log/trace371 --trace-time http://127.0.0.1:35911/371 -o log/dump -o log/dump2 --no-progress-meter >log/stdout371 2>log/stderr371
2022-10-03T11:56:45.1823195Z === End of file commands.log
2022-10-03T11:56:45.1823489Z === Start of file curl371.out
2022-10-03T11:56:45.1823769Z  HTTP/1.1 200 OK
2022-10-03T11:56:45.1824050Z  Date: Tue, 09 Nov 2010 14:49:00 GMT
2022-10-03T11:56:45.1824392Z  Server: test-server/fake
2022-10-03T11:56:45.1824783Z  Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT
2022-10-03T11:56:45.1825143Z  ETag: "21025-dc7-39462498"
2022-10-03T11:56:45.1825634Z  Accept-Ranges: bytes
2022-10-03T11:56:45.1825966Z  Content-Length: 6
2022-10-03T11:56:45.1826234Z  Connection: close
2022-10-03T11:56:45.1826578Z  Content-Type: text/html
2022-10-03T11:56:45.1826912Z  Funny-head: yesyes
2022-10-03T11:56:45.1827209Z  -foo-
2022-10-03T11:56:45.1827485Z === End of file curl371.out
2022-10-03T11:56:45.1827794Z === Start of file ftpserver.cmd
2022-10-03T11:56:45.1828171Z  Testnum 371
2022-10-03T11:56:45.1828461Z === End of file ftpserver.cmd
2022-10-03T11:56:45.1828770Z === Start of file http_server.log
2022-10-03T11:56:45.1829131Z  11:56:45.406198 ====> Client connect
2022-10-03T11:56:45.1829442Z  11:56:45.406233 accept_connection 3 returned 4
2022-10-03T11:56:45.1829771Z  11:56:45.406249 accept_connection 3 returned 0
2022-10-03T11:56:45.1830068Z  11:56:45.406266 Read 86 bytes
2022-10-03T11:56:45.1830363Z  11:56:45.406277 Process 86 bytes request
2022-10-03T11:56:45.1830672Z  11:56:45.406292 Got request: GET /371 HTTP/1.1
2022-10-03T11:56:45.1830985Z  11:56:45.406303 Serve test number 371 part 0
2022-10-03T11:56:45.1831412Z  11:56:45.406333 - request found to be complete (371)
2022-10-03T11:56:45.1831795Z  11:56:45.406367 Wrote request (86 bytes) input to log/server.input
2022-10-03T11:56:45.1832158Z  11:56:45.406385 Send response test371 section <data>
2022-10-03T11:56:45.1832541Z  11:56:45.406542 Response sent (256 bytes) and written to log/server.response
2022-10-03T11:56:45.1832957Z  11:56:45.406555 => persistent connection request ended, awaits new request
2022-10-03T11:56:45.1833328Z  11:56:45.406693 Connection closed by client
2022-10-03T11:56:45.1833686Z  11:56:45.406705 ====> Client disconnect 0
2022-10-03T11:56:45.1833994Z === End of file http_server.log
2022-10-03T11:56:45.1834287Z === Start of file server.input
2022-10-03T11:56:45.1834573Z  GET /371 HTTP/1.1
2022-10-03T11:56:45.1834852Z  Host: 127.0.0.1:35911
2022-10-03T11:56:45.1835185Z  User-Agent: curl/7.86.0-DEV
2022-10-03T11:56:45.1835471Z  Accept: */*
2022-10-03T11:56:45.1835744Z === End of file server.input
2022-10-03T11:56:45.1836046Z === Start of file server.response
2022-10-03T11:56:45.1836320Z  HTTP/1.1 200 OK
2022-10-03T11:56:45.1836604Z  Date: Tue, 09 Nov 2010 14:49:00 GMT
2022-10-03T11:56:45.1836955Z  Server: test-server/fake
2022-10-03T11:56:45.1837354Z  Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT
2022-10-03T11:56:45.1837720Z  ETag: "21025-dc7-39462498"
2022-10-03T11:56:45.1838057Z  Accept-Ranges: bytes
2022-10-03T11:56:45.1838383Z  Content-Length: 6
2022-10-03T11:56:45.1838671Z  Connection: close
2022-10-03T11:56:45.1839005Z  Content-Type: text/html
2022-10-03T11:56:45.1839334Z  Funny-head: yesyes
2022-10-03T11:56:45.1839623Z  -foo-
2022-10-03T11:56:45.1839902Z === End of file server.response
2022-10-03T11:56:45.1840205Z === Start of file stderr371
2022-10-03T11:56:45.1840822Z  curl: IPFS automatic gateway detection failure. Visit https://curl.se/docs/ipfs.html#Malformed-gateway-URL for more information for more information
2022-10-03T11:56:45.1841415Z  curl: try 'curl --help' or 'curl --manual' for more information
2022-10-03T11:56:45.1841788Z  Warning: Got more output options than URLs
2022-10-03T11:56:45.1842106Z === End of file stderr371
2022-10-03T11:56:45.1842391Z === Start of file trace371
2022-10-03T11:56:45.1842889Z  11:56:45.405934 == Info: STATE: INIT => CONNECT handle 0x5581b30c52b8; line 1880 (connection #-5000)
2022-10-03T11:56:45.1843321Z  11:56:45.406029 == Info: Added connection 0. The cache now contains 1 members
2022-10-03T11:56:45.1843694Z  11:56:45.406056 == Info: family0 == v4, family1 == v6
2022-10-03T11:56:45.1844037Z  11:56:45.406071 == Info:   Trying 127.0.0.1:35911...
2022-10-03T11:56:45.1844422Z  11:56:45.406155 == Info: STATE: CONNECT => CONNECTING handle 0x5581b30c52b8; line 1941 (connection #0)
2022-10-03T11:56:45.1844837Z  11:56:45.406171 == Info: Connected to 127.0.0.1 (127.0.0.1) port 35911 (#0)
2022-10-03T11:56:45.1845254Z  11:56:45.406176 == Info: STATE: CONNECTING => PROTOCONNECT handle 0x5581b30c52b8; line 2073 (connection #0)
2022-10-03T11:56:45.1845787Z  11:56:45.406181 == Info: STATE: PROTOCONNECT => DO handle 0x5581b30c52b8; line 2096 (connection #0)
2022-10-03T11:56:45.1846150Z  11:56:45.406222 => Send header, 86 bytes (0x56)
2022-10-03T11:56:45.1846456Z  0000: GET /371 HTTP/1.1
2022-10-03T11:56:45.1846737Z  0013: Host: 127.0.0.1:35911
2022-10-03T11:56:45.1847094Z  002a: User-Agent: curl/7.86.0-DEV
2022-10-03T11:56:45.1847394Z  0047: Accept: */*
2022-10-03T11:56:45.1848042Z  0054: 
2022-10-03T11:56:45.1848616Z  11:56:45.406245 == Info: STATE: DO => DID handle 0x5581b30c52b8; line 2192 (connection #0)
2022-10-03T11:56:45.1848976Z  11:56:45.406251 == Info: STATE: DID => PERFORMING handle 0x5581b30c52b8; line 2311 (connection #0)
2022-10-03T11:56:45.1849307Z  11:56:45.406476 == Info: Mark bundle as not supporting multiuse
2022-10-03T11:56:45.1849618Z  11:56:45.406481 == Info: HTTP 1.1 or later with persistent connection
2022-10-03T11:56:45.1849887Z  11:56:45.406485 <= Recv header, 16 bytes (0x10)
2022-10-03T11:56:45.1850104Z  0000: HTTP/1.1 200 OK.
2022-10-03T11:56:45.1850340Z  11:56:45.406542 <= Recv header, 36 bytes (0x24)
2022-10-03T11:56:45.1850566Z  0000: Date: Tue, 09 Nov 2010 14:49:00 GMT.
2022-10-03T11:56:45.1850799Z  11:56:45.406554 <= Recv header, 25 bytes (0x19)
2022-10-03T11:56:45.1851201Z  0000: Server: test-server/fake.
2022-10-03T11:56:45.1851428Z  11:56:45.406563 <= Recv header, 45 bytes (0x2d)
2022-10-03T11:56:45.1851763Z  0000: Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT.
2022-10-03T11:56:45.1852019Z  11:56:45.406573 <= Recv header, 27 bytes (0x1b)
2022-10-03T11:56:45.1852293Z  0000: ETag: "21025-dc7-39462498".
2022-10-03T11:56:45.1852511Z  11:56:45.406582 <= Recv header, 21 bytes (0x15)
2022-10-03T11:56:45.1852784Z  0000: Accept-Ranges: bytes.
2022-10-03T11:56:45.1853013Z  11:56:45.406590 <= Recv header, 18 bytes (0x12)
2022-10-03T11:56:45.1853293Z  0000: Content-Length: 6.
2022-10-03T11:56:45.1853521Z  11:56:45.406599 <= Recv header, 18 bytes (0x12)
2022-10-03T11:56:45.1853732Z  0000: Connection: close.
2022-10-03T11:56:45.1853944Z  11:56:45.406608 <= Recv header, 24 bytes (0x18)
2022-10-03T11:56:45.1854223Z  0000: Content-Type: text/html.
2022-10-03T11:56:45.1854455Z  11:56:45.406624 <= Recv header, 19 bytes (0x13)
2022-10-03T11:56:45.1854709Z  0000: Funny-head: yesyes.
2022-10-03T11:56:45.1854936Z  11:56:45.406633 <= Recv header, 1 bytes (0x1)
2022-10-03T11:56:45.1855136Z  0000: .
2022-10-03T11:56:45.1855330Z  11:56:45.406639 <= Recv data, 6 bytes (0x6)
2022-10-03T11:56:45.1855566Z  0000: -foo-.
2022-10-03T11:56:45.1855842Z  11:56:45.406648 == Info: STATE: PERFORMING => DONE handle 0x5581b30c52b8; line 2510 (connection #0)
2022-10-03T11:56:45.1856167Z  11:56:45.406652 == Info: multi_done: status: 0 prem: 0 done: 0
2022-10-03T11:56:45.1856472Z  11:56:45.406662 == Info: The cache now contains 0 members
2022-10-03T11:56:45.1856735Z  11:56:45.406667 == Info: Closing connection 0
2022-10-03T11:56:45.1857002Z  11:56:45.406702 == Info: Expire cleared (transfer 0x5581b30c52b8)
2022-10-03T11:56:45.1857238Z === End of file trace371
```

What is the error?
I really don't see it.
Same with all errors. I can't even accurately find what the errors are! All i can find is that some tests are failing but the reason why is obscured in so much additional garbage output that it's very difficult to know why something failed.

Or at least to me it is. To you this might be natural as you've been developing curl for so long.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 另外，看看这如何导致几乎所有 CI 作业失败。在本地“make test”很可能会重现它们。

请告诉我如何看出问题所在！
这些测试结果对我来说毫无意义。
让我们以任意构建节点中的测试用例 371 为例。它的“错误”是这样的：

````
2022-10-03T11:56:45.1622386Z 测试 0371...[在命令行中使用的 -o 多于 URL]
2022-10-03T11:56:45.1793310Z 
2022-10-03T11：56：45.1793974Z 371：标准错误失败：
2022-10-03T11:56:45.1814569Z --- 记录/检查预计 2022-10-03 11:56:45.174385077 +0000
2022-10-03T11:56:45.1815253Z +++ 日志/检查生成 2022-10-03 11:56:45.174385077 +0000
2022-10-03T11:56:45.1815758Z @@ -1 +1,3 @@
2022-10-03T11:56:45.1816598Z +curl：IPFS自动网关检测失败。访问 https://curl.se/docs/ipfs.html#Malformed-gateway-URL 了解更多信息[LF]
2022-10-03T11：56：45.1817322Z +curl：尝试“curl --help”或“curl --manual”以获取更多信息[LF]
2022-10-03T11:56:45.1817766Z 警告：输出选项多于 URL[LF]
2022-10-03T11:56:45.1818178Z == 测试 371 后日志/目录中的文件内容
2022-10-03T11:56:45.1818588Z === 预计文件检查开始
2022-10-03T11:56:45.1818926Z 警告：输出选项多于 URL[LF]
2022-10-03T11:56:45.1819306Z === 预计文件结尾
2022-10-03T11:56:45.1819669Z === 文件开头检查生成
2022-10-03T11:56:45.1820303Zcurl：IPFS自动网关检测失败。访问 https://curl.se/docs/ipfs.html#Malformed-gateway-URL 了解更多信息[LF]
2022-10-03T11:56:45.1820924Z curl：尝试“curl --help”或“curl --manual”以获取更多信息[LF]
2022-10-03T11:56:45.1821317Z 警告：输出选项多于 URL[LF]
2022-10-03T11:56:45.1821679Z === 文件结尾检查生成
2022-10-03T11:56:45.1821986Z === 文件commands.log 的开头
2022-10-03T11：56：45.1822707Z ../src/curl --output log/curl371.out --include --trace-ascii log/trace371 --trace-time http://127.0.0.1:35911/371 -o log/dump -o log/dump2 --no-progress-meter >日志/stdout371 2>日志/stderr371
2022-10-03T11:56:45.1823195Z === 文件commands.log 结尾
2022-10-03T11:56:45.1823489Z === 文件curl371.out 的开头
2022-10-03T11:56:45.1823769Z HTTP/1.1 200 好
2022-10-03T11:56:45.1824050Z 日期：2010 年 11 月 9 日星期二 14:49:00 GMT
2022-10-03T11:56:45.1824392Z 服务器：测试服务器/假
2022-10-03T11:56:45.1824783Z 最后修改时间：2000 年 6 月 13 日星期二 12:10:00 GMT
2022-10-03T11:56:45.1825143Z ETag:“21025-dc7-39462498”
2022-10-03T11:56:45.1825634Z 接受范围：字节
2022-10-03T11:56:45.1825966Z 内容长度：6
2022-10-03T11:56:45.1826234Z 连接：关闭
2022-10-03T11:56:45.1826578Z 内容类型：text/html
2022-10-03T11:56:45.1826912Z 搞笑头：是的
2022-10-03T11:56:45.1827209Z-foo-
2022-10-03T11:56:45.1827485Z === 文件结束curl371.out
2022-10-03T11:56:45.1827794Z === 文件 ftpserver.cmd 的开头
2022-10-03T11:56:45.1828171Z 测试号 371
2022-10-03T11:56:45.1828461Z === 文件结尾 ftpserver.cmd
2022-10-03T11:56:45.1828770Z === 文件 http_server.log 的开头
2022-10-03T11:56:45.1829131Z 11:56:45.406198 ====> 客户端连接
2022-10-03T11：56：45.1829442Z 11：56：45.406233接受_连接3返回4
2022-10-03T11：56：45.1829771Z 11：56：45.406249接受_连接3返回0
2022-10-03T11:56:45.1830068Z 11:56:45.406266 读取 86 字节
2022-10-03T11:56:45.1830363Z 11:56:45.406277 处理 86 字节请求
2022-10-03T11:56:45.1830672Z 11:56:45.406292 得到请求：GET /371 HTTP/1.1
2022-10-03T11:56:45.1830985Z 11:56:45.406303 提供测试编号 371 第 0 部分
2022-10-03T11:56:45.1831412Z 11:56:45.406333 - 请求已完成 (371)
2022-10-03T11:56:45.1831795Z 11:56:45.406367 将请求（86 字节）输入写入 log/server.input
2022-10-03T11:56:45.1832158Z 11:56:45.406385 发送响应 test371 部分 <data>
2022-10-03T11:56:45.1832541Z 11:56:45.406542 响应已发送（256 字节）并写入 log/server.response
2022-10-03T11:56:45.1832957Z 11:56:45.406555 => 持久连接请求结束，等待新请求
2022-10-03T11:56:45.1833328Z 11:56:45.406693 连接被客户端关闭
2022-10-03T11:56:45.1833686Z 11:56:45.406705 ====> 客户端断开连接 0
2022-10-03T11:56:45.1833994Z === 文件 http_server.log 结尾
2022-10-03T11:56:45.1834287Z === 文件 server.input 的开头
2022-10-03T11:56:45.1834573Z GET /371 HTTP/1.1
2022-10-03T11:56:45.1834852Z 主机:127.0.0.1:35911
2022-10-03T11:56:45.1835185Z 用户年龄

</details>


#### HQ-111 — @markg85 [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1274581508

<details open>
<summary><b>英文原文</b></summary>

> Start with https://curl.se/libcurl/c/curl_url.html

@dfandrich Could you elaborate on that?

</details>

<details>
<summary><b>中文翻译</b></summary>

> 从 https://curl.se/libcurl/c/curl_url.html 开始

@dfandrich 你能详细说明一下吗？

</details>


#### HQ-112 — @bagder [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1274628389

<details open>
<summary><b>英文原文</b></summary>

When the CI job fails an error case, it also provides a lot of extra information to help diagnosing and understanding what went wrong - since you then don't have the logs locally. If you instead run it locally, you can check local logs instead.

So test 371:
~~~
$ cd tests
$ ./runtests.pl 371
...
test 0371...[using more -o than URLs in the command line]

 371: stderr FAILED:
--- log/check-expected  2022-10-11 14:39:08.505489247 +0200
+++ log/check-generated 2022-10-11 14:39:08.505489247 +0200
@@ -1 +1,3 @@
+curl: IPFS automatic gateway detection failure. Visit https://curl.se/docs/ipfs.html#Malformed-gateway-URL for more information for more information[LF]
+curl: try 'curl --help' or 'curl --manual' for more information[LF]
 Warning: Got more output options than URLs[LF]

 - abort tests
TESTDONE: 1 tests were considered during 2 seconds.
TESTDONE: 0 tests out of 1 reported OK: 0%

TESTFAIL: These test cases failed: 371 
~~~

The **stderr FAILED** means that the verification of the stderr output failed. It then shows a diff between what was expected and what was actually generated.

There you can see that there is IPFS related texts when there is no such text to be expected.

</details>

<details>
<summary><b>中文翻译</b></summary>

当 CI 作业因错误情况而失败时，它还会提供大量额外信息来帮助诊断和理解出了什么问题 - 因为此时您在本地没有日志。如果您在本地运行它，则可以检查本地日志。

所以测试 371：
~~~
$ CD 测试
$ ./runtests.pl 371
...
测试 0371...[在命令行中使用的 -o 多于 URL]

 371：标准错误失败：
--- 日志/检查预计 2022-10-11 14:39:08.505489247 +0200
+++ 日志/检查生成 2022-10-11 14:39:08.505489247 +0200
@@ -1 +1,3 @@
+curl：IPFS自动网关检测失败。访问 https://curl.se/docs/ipfs.html#Malformed-gateway-URL 了解更多信息 [LF]
+curl：尝试“curl --help”或“curl --manual”以获取更多信息[LF]
 警告：输出选项多于 URL[LF]

 - 中止测试
TESTDONE：2 秒内考虑了 1 项测试。
已测试：1 次测试中有 0 次报告正常：0%

TESTFAIL：这些测试用例失败：371 
~~~

**stderr FAILED** 表示 stderr 输出的验证失败。然后它会显示预期结果与实际生成结果之间的差异。

在那里您可以看到有 IPFS 相关文本，而预期没有此类文本。

</details>


#### HQ-113 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1279046320

<details open>
<summary><b>英文原文</b></summary>

Questions for writing testcases.
I sort of understand "how" te write a case but i kinda miss some details.

The testcases now - obviously - don't have a gateway yet. Should i update the documentation and code to add a `%IPFSGATEWAY` variable? And if so, where should i point that variable to for IPFS tests? The tests i can imagine are:

1. verify a `ipfs://<cid>` returns the expected data (this would require a working gateway url)
2. verify `ipfs://<cid>` returns the expected error without a gateway defined
3. verify that `ipfs://<cid>` is translated to `<gateway>/ipfs/<cid>`
4. same as above but for IPNS

I suppose my questions are:
1. Do i need to make a test with a working gateway. As if i do then we need to decide on which gateway we can use for that.
2. Are there more tests not mentioned above that i should write?

</details>

<details>
<summary><b>中文翻译</b></summary>

编写测试用例的问题。
我有点理解“如何”写一个案例，但我有点错过一些细节。

显然，现在的测试用例还没有网关。我应该更新文档和代码以添加“%IPFSGATEWAY”变量吗？如果是这样，我应该将该变量指向哪里以进行 IPFS 测试？我能想象的测试是：

1. 验证 `ipfs://<cid>` 返回预期数据（这需要一个有效的网关 URL）
2. 验证 `ipfs://<cid>` 在没有定义网关的情况下返回预期错误
3. 验证 `ipfs://<cid>` 是否已转换为 `<gateway>/ipfs/<cid>`
4. 与上面相同，但对于 IPNS

我想我的问题是：
1. 我需要使用工作网关进行测试吗？就像我这样做一样，我们需要决定我们可以使用哪个网关。
2.还有上面没有提到的更多测试我应该写吗？

</details>


#### HQ-114 — @bagder [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1279723560

<details open>
<summary><b>英文原文</b></summary>

You can just make the regular test HTTP server be the gateway:
~~~
curl --ipfs-gateway http://%HOSTIP:%HTTPPORT ipfs://anythinggoes

</details>

<details>
<summary><b>中文翻译</b></summary>

您可以将常规测试 HTTP 服务器设为网关：
~~~
curl --ipfs-gateway http://%HOSTIP:%HTTPPORT ipfs://anythinggoes

</details>


#### HQ-115 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1279737570

<details open>
<summary><b>英文原文</b></summary>

Is that IPFS enabled?

What's the expectation with that gateway then?
This kinda matters for the test as the results will be different.

My guess is the server isn't IPFS enabled so i should be expecting one of the error messages i added.

Am i correct in assuming that i should only test the error cases (aka, the ones where an IPFS server is provided via arguments but not working)?

</details>

<details>
<summary><b>中文翻译</b></summary>

IPFS 启用了吗？

那么对该网关的期望是什么？
这对于测试来说很重要，因为结果会有所不同。

我的猜测是服务器未启用 IPFS，因此我应该期待我添加的错误消息之一。

我是否正确地假设我应该只测试错误情况（也就是通过参数提供 IPFS 服务器但不起作用的情况）？

</details>


#### HQ-116 — @bagder [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1279747276

<details open>
<summary><b>英文原文</b></summary>

> Is that IPFS enabled?

The whole point with this way of doing IPFS support is that curl doesn't speak IPFS at all. It speaks HTTP. The test server speaks HTTP and thus it can appear and work exactly like an IPFS gateway appears and works to curl. It can respond to HTTP requests, such as those that are sent to an IPFS gateway.

> What's the expectation with that gateway then? This kinda matters for the test as the results will be different.

The gateway speaks HTTP.

> My guess is the server isn't IPFS enabled so i should be expecting one of the error messages i added.

You can make the gateway (test server) respond exactly what you want. That's described in the test case.

> Am i correct in assuming that i should only test the error cases (aka, the ones where an IPFS server is provided via arguments but not working)?

No, it can respond with a perfectly fine 200 response with the requested content.

</details>

<details>
<summary><b>中文翻译</b></summary>

> IPFS 启用了吗？

这种支持 IPFS 的方式的要点在于，curl 根本不支持 IPFS。它使用 HTTP。测试服务器使用 HTTP，因此它的出现和工作方式与 IPFS 网关的出现和工作方式完全相同。它可以响应 HTTP 请求，例如发送到 IPFS 网关的请求。

> 那么对该网关的期望是什么？这对于测试来说很重要，因为结果会有所不同。

网关使用 HTTP。

> 我的猜测是服务器未启用 IPFS，因此我应该期待我添加的错误消息之一。

您可以让网关（测试服务器）准确地响应您想要的内容。测试用例中对此进行了描述。

> 我是否正确地假设我应该只测试错误情况（也就是通过参数提供 IPFS 服务器但不起作用的情况）？

不，它可以用完美的 200 响应来响应所请求的内容。

</details>


#### HQ-117 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1279779013

<details open>
<summary><b>英文原文</b></summary>

> No, it can respond with a perfectly fine 200 response with the requested content.

Could you please explain how?
Unless that test node knows how to resolve `http://%HOSTIP:%HTTPPORT/ipfs/<CID>`, a response would never be 200.

Specifying `--ipfs-gateway http://%HOSTIP:%HTTPPORT` isn't magically going to turn that test node into a working IPFS Gateway. You need a gateway running on that `%HOSTIP:%HTTPPORT` to resolve the data behind `<cid>`.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 不，它可以用完美的 200 响应来响应所请求的内容。

你能解释一下怎么做吗？
除非该测试节点知道如何解析“http://%HOSTIP:%HTTPPORT/ipfs/<CID>”，否则响应永远不会是 200。

指定 `--ipfs-gateway http://%HOSTIP:%HTTPPORT` 并不会神奇地将测试节点变成工作的 IPFS 网关。您需要一个在“%HOSTIP:%HTTPPORT”上运行的网关来解析“<cid>”后面的数据。

</details>


#### HQ-118 — @dfandrich [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1279780654

<details open>
<summary><b>英文原文</b></summary>

This is only a test—it's not testing against a real IPFS gateway, only a
simulation. As far as the code knows, the host *is* an IPFS gateway but we
clever people know that under the hood it's completely fake. Yes, the test
server can return data from a URL http://%HOSTIP:%HTTPPORT/ipfs/<CID>  The data
will come from the test file, though, and not via IPFS.

</details>

<details>
<summary><b>中文翻译</b></summary>

这只是一个测试 - 它不是针对真正的 IPFS 网关进行测试，只是针对
模拟。据代码所知，主机*是*一个IPFS网关，但我们
聪明的人都知道，在幕后它完全是假的。是的，测试
服务器可以从 URL http://%HOSTIP:%HTTPPORT/ipfs/<CID> 返回数据
不过，将来自测试文件，而不是通过 IPFS。

</details>


#### HQ-119 — @markg85 [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1279781764

<details open>
<summary><b>英文原文</b></summary>

@dfandrich Ohh!

It didn't click for me yet, till you just said it. I also control what the "server" returns via that test file. Oke, got it.
fancy test suite ;) Really smart!

</details>

<details>
<summary><b>中文翻译</b></summary>

@dfandrich哦！

直到你刚刚这么说，我才明白。我还控制“服务器”通过该测试文件返回的内容。好的，明白了。
奇特的测试套件；）真的很聪明！

</details>


#### HQ-120 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1286941293

<details open>
<summary><b>英文原文</b></summary>

I'm probably doing something stupidly wrong all of a sudden but running tests doesn't seem to be working for me anymore (not on this branch nor master). What i'm doing:
```
git clone ... curl
cd curl
autoreconf -fi
mkdir build
cd build
../configure --with-openssl
make -j 65
make test
```

That gives me:
```
test 0071...
 71: protocol FAILED!
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1
test 0072...
 72: protocol FAILED!
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1
test 0073...
 73: protocol FAILED!
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1
```
For every test.
Any clue what i'm doing wrong?

</details>

<details>
<summary><b>中文翻译</b></summary>

我可能突然做了一些愚蠢的错误，但运行测试似乎不再对我有用（不在这个分支上，也不在主分支上）。我在做什么：
````
git 克隆 ... 卷曲
光盘卷曲
自动重新配置-fi
mkdir 构建
光盘构建
../配置--with-openssl
使-j 65
进行测试
````

这给了我：
````
测试0071...
 71：协议失败！
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1
测试0072...
 72：协议失败！
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1
测试0073...
 73：协议失败！
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1
````
对于每一次测试。
知道我做错了什么吗？

</details>


#### HQ-121 — @bagder [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1286976010

<details open>
<summary><b>英文原文</b></summary>

~~~
$ cd tests
$ make
$ ./runtests.pl 71
~~~

If/when that fails, check the `log/` dir to figure out if the logs help to diagnose what happened. Alternatively, run the test again with more verbose and debug output:

~~~
$ ./runtests.pl -d -v 71
~~~

Sometimes it helps to run it with gdb (especially if it crashes):
~~~
$ ./runtests.pl -g 71
...
For help, type "help".
Type "apropos word" to search for commands related to "word"...
Reading symbols from ../src/curl...
Argument list to give program being debugged when it is started is "--output log/curl71.out  --include --trace-ascii log/trace71 --trace-time http://127.0.0.1:35467/we/want/71 -K - <log/stdin-for-71".
(gdb) run
~~~

</details>

<details>
<summary><b>中文翻译</b></summary>

~~~
$ CD 测试
$ 制作
$ ./runtests.pl 71
~~~

如果/当失败时，请检查“log/”目录以确定日志是否有助于诊断发生的情况。或者，使用更详细的调试输出再次运行测试：

~~~
$ ./runtests.pl -d -v 71
~~~

有时使用 gdb 运行它会有所帮助（特别是当它崩溃时）：
~~~
$ ./runtests.pl -g 71
...
如需帮助，请输入“帮助”。
输入“apropos word”来搜索与“word”相关的命令...
从 ../src/curl... 读取符号
程序启动时被调试的参数列表是“--output log/curl71.out --include --trace-ascii log/trace71 --trace-time http://127.0.0.1:35467/we/want/71 -K - <log/stdin-for-71”。
（gdb）运行
~~~

</details>


#### HQ-122 — @markg85 [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1286990875

<details open>
<summary><b>英文原文</b></summary>

> ./runtests.pl -d -v 71

```
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1
```
Inspecting the log dir gives me:
```
❯ cd log
❯ ll
total 40K
-rw-r--r-- 1 mark mark  331 Oct 21 15:42 commands.log
-rw-r--r-- 1 mark mark   11 Oct 21 15:42 ftpserver.cmd
-rw-r--r-- 1 mark mark  920 Oct 21 15:42 http_server.log
-rw-r--r-- 1 mark mark  340 Oct 21 15:42 http_verify.log
-rw-r--r-- 1 mark mark   18 Oct 21 15:42 http_verify.out
-rw-r--r-- 1 mark mark   57 Oct 21 15:42 server.response
-rw-r--r-- 1 mark mark    0 Oct 21 15:42 stderr71
-rw-r--r-- 1 mark mark   68 Oct 21 15:42 stdin-for-71
-rw-r--r-- 1 mark mark    0 Oct 21 15:42 stdout71
-rw-r--r-- 1 mark mark 1.4K Oct 21 15:42 test71
-rw-r--r-- 1 mark mark   24 Oct 21 15:42 test71.txt
-rw-r--r-- 1 mark mark 1.4K Oct 21 15:42 valgrind71
```

Somehow there is no `server.input` file at all. 
This is for all testcases, i just took 71 as that's the point where i killed it this time.

</details>

<details>
<summary><b>中文翻译</b></summary>

> ./runtests.pl -d -v 71

````
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1
````
检查日志目录给我：
````
❯ 光盘日志
❯ll
总计 40K
-rw-r--r-- 1 标记 331 十月 21 15:42 命令.log
-rw-r--r-- 1 标记 11 Oct 21 15:42 ftpserver.cmd
-rw-r--r-- 1 标记 920 十月 21 15:42 http_server.log
-rw-r--r-- 1 标记 340 十月 21 15:42 http_verify.log
-rw-r--r-- 1 标记 18 Oct 21 15:42 http_verify.out
-rw-r--r-- 1 标记 10 月 21 日 57 15:42 server.response
-rw-r--r-- 1 标记 0 十月 21 15:42 stderr71
-rw-r--r-- 1 标记 68 十月 21 15:42 stdin-for-71
-rw-r--r-- 1 标记 0 十月 21 15:42 stdout71
-rw-r--r-- 1 标记 1.4K 10 月 21 日 15:42 test71
-rw-r--r-- 1 标记 24 Oct 21 15:42 test71.txt
-rw-r--r-- 1 标记 1.4K 十月 21 15:42 valgrind71
````

不知何故，根本没有“server.input”文件。 
这是针对所有测试用例的，我只取了 71，因为这就是我这次杀死它的点。

</details>


#### HQ-123 — @markg85 [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1287022346

<details open>
<summary><b>英文原文</b></summary>

@bagder You might want to look into this. I had `vallgrind` installed. That broke everything. I specified nothing whatsoever about it but just noticed "Env: vallgrind" when starting `make test`.

Removing vallgrind (and recompiling curl) made it all work again.

</details>

<details>
<summary><b>中文翻译</b></summary>

@bagder你可能想研究一下这个。我安装了“vallgrind”。那打破了一切。我没有指定任何内容，但在启动 `make test` 时注意到“Env: vallgrind”。

删除 valgrind （并重新编译curl）使其再次工作。

</details>


#### HQ-124 — @bagder [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1287156414

<details open>
<summary><b>英文原文</b></summary>

> -rw-r--r-- 1 mark mark 1.4K Oct 21 15:42 valgrind71

You should look in that file. It will tell you a lot.

>  I had valgrind installed. That broke everything. 

The file above rather suggests that valgrind did exactly what it is supposed to do: identify problems.

</details>

<details>
<summary><b>中文翻译</b></summary>

> -rw-r--r-- 1 标记 1.4K 10 月 21 日 15:42 valgrind71

您应该查看该文件。它会告诉你很多。

> 我安装了 valgrind。那打破了一切。 

上面的文件表明 valgrind 确实做了它应该做的事情：识别问题。

</details>


#### HQ-125 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1287232608

<details open>
<summary><b>英文原文</b></summary>

Could you help with writing getting a test running? I'm trying to get one working but it seems i just lack some knowledge in the way of curl testcases to make something work.

I currently have:
```
<testcase>
<info>
<keywords>
IPFS
HTTP
HTTP GET
</keywords>
</info>

#
# Server-side
<reply>
<data>
HTTP/1.1 200 OK
Date: Fri, 21 Oct 2022 14:48:00 GMT
Server: test-server/fake
Content-Length: 32

Hello from IPFS Gateway Checker
</data>
</reply>

#
# Client-side
<client>
<server>
http
</server>
<name>
Get content from IPFS
</name>
<command>
--ipfs-gateway %HOSTIP:%HTTPPORT ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m
</command>
<features>
http
</features>
</client>

#
# Verify data after the test has been "shot"
<verify>
<protocol>
GET /ipfs/bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m HTTP/1.1
Host: %HOSTIP:%HTTPPORT
User-Agent: curl/%VERSION
Accept: */*

</protocol>
</verify>
</testcase>
```

I get the verify part (you can ignore that), but i don't get how to get the `client` and `server` to work nicely.
A test output for this one says:
```
CMD (256): valgrind >/dev/null 2>&1
CMD (0): valgrind --help 2>&1 | grep -- --tool > /dev/null 2>&1
CMD (0): ../src/curl --version 1>log/curlverout.log 2>log/curlvererr.log
********* System characteristics ******** 
* curl 7.86.0-DEV (x86_64-pc-linux-gnu) 
* libcurl/7.86.0-DEV OpenSSL/1.1.1q zlib/1.2.13 brotli/1.0.9 zstd/1.5.2 libidn2/2.3.3 libpsl/0.21.1 (+libidn2/2.3.0) nghttp2/1.50.0 librtmp/2.3
* Features: alt-svc AsynchDNS brotli HSTS HTTP2 HTTPS-proxy IDN IPv6 Largefile libz NTLM NTLM_WB PSL SSL threadsafe TLS-SRP UnixSockets zstd
* Disabled: 
* Host: newphobos
* System: Linux newphobos 6.0.2-arch1-1 #1 SMP PREEMPT_DYNAMIC Sat, 15 Oct 2022 14:00:49 +0000 x86_64 GNU/Linux
* OS: linux
* Servers: HTTP-IPv6 HTTP-unix FTP-IPv6 
* Env: Valgrind 
* Seed: 204287
* Unix socket paths:
*   HTTP-Unix:http2930.sock
*   Socks-Unix:/home/mark/GitProjects/curl/build/tests/socks2930.sock
***************************************** 
DISABLED: test 323
DISABLED: test 594
DISABLED: test 836
DISABLED: test 882
DISABLED: test 938
DISABLED: test 1182
DISABLED: test 1184
DISABLED: test 1209
DISABLED: test 1211
DISABLED: test 1307
DISABLED: test 1316
DISABLED: test 1510
DISABLED: test 1512
DISABLED: test 1801
DISABLED: test 2086
DISABLED: test 2043
startnew: perl -I../../tests ../../tests/httpserver.pl --pidfile ".http_server.pid" --logfile "log/http_server.log" --portfile .http_server.port --ipv4 --port 0 --srcdir "../../tests/data/.."
RUN: ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:35123/verifiedserver" 2>log/http_verify.log
CMD (0): ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:35123/verifiedserver" 2>log/http_verify.log
RUN: HTTP server is on PID 2989 port 35123
* pid http => 2989 2989
]est 3028...[Get content from IPFS
../libtool --mode=execute /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=../../tests/valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --output log/curl3 >log/stdout3028 2>log/stderr3028log/trace3028 --trace-time --ipfs-gateway 127.0.0.1:35123 ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m
CMD (256): ../libtool --mode=execute /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=../../tests/valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --outpu >log/stdout3028 2>log/stderr3028race-ascii log/trace3028 --trace-time --ipfs-gateway 127.0.0.1:35123 ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m

 3028: protocol FAILED!
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1

 - abort tests
* kill pid for http => 2989
RUN: Process with pid 2989 signalled to die
RUN: Process with pid 2989 forced to die with SIGKILL
TESTDONE: 1 tests were considered during 1 seconds.
TESTDONE: 0 tests out of 1 reported OK: 0%

TESTFAIL: These test cases failed: 3028 
```
A working example would get me going to make a couple tests.

I keep getting errors like (in the log/trace file):
```
19:59:20.615485 == Info: Protocol "ipfs" not supported or disabled in libcurl
19:59:20.615506 == Info: Closing connection -1
```
and (in log/stderr)
```
curl: --ipfs-gateway argument results in malformed URL. Visit https://curl.se/docs/ipfs.html#Malformed-gateway-URL for more information for more information
curl: try 'curl --help' or 'curl --manual' for more information
curl: (1) Protocol "ipfs" not supported or disabled in libcurl
```
The error shows text i added in the code so the right binary is being run. If i copy the **exact** arguments it runs into my debug run it can see it just working normally as expected.

</details>

<details>
<summary><b>中文翻译</b></summary>

您能帮忙编写并运行测试吗？我正在尝试让一个工作正常工作，但似乎我只是缺乏一些有关卷曲测试用例的知识来使某些工作正常工作。

我目前有：
````
<测试用例>
<信息>
<关键字>
IPFS
HTTP协议
HTTP 获取
</关键字>
</信息>

#
# 服务器端
<回复>
<数据>
HTTP/1.1 200 好
日期：2022 年 10 月 21 日星期五 14:48:00 GMT
服务器：测试服务器/假的
内容长度：32

来自 IPFS 网关检查器的您好
</数据>
</回复>

#
# 客户端
<客户端>
<服务器>
http
</服务器>
<名字>
从 IPFS 获取内容
</名称>
<命令>
--ipfs-gateway %HOSTIP:%HTTPPORT ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m
</命令>
<特点>
http
</特征>
</客户端>

#
# 测试“射击”后验证数据
<验证>
<协议>
获取 /ipfs/bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m HTTP/1.1
主机：%HOSTIP:%HTTPPORT
用户代理：curl/%VERSION
接受：*/*

</协议>
</验证>
</测试用例>
````

我得到了验证部分（你可以忽略它），但我不知道如何让“客户端”和“服务器”正常工作。
该测试的输出显示：
````
CMD (256): valgrind >/dev/null 2>&1
CMD (0): valgrind --帮助 2>&1 | grep -- --tool > /dev/null 2>&1
CMD (0): ../src/curl --version 1>log/curlverout.log 2>log/curlvererr.log
*********系统特点******** 
* 卷曲 7.86.0-DEV (x86_64-pc-linux-gnu) 
* libcurl/7.86.0-DEV OpenSSL/1.1.1q zlib/1.2.13 brotli/1.0.9 zstd/1.5.2 libidn2/2.3.3 libpsl/0.21.1 (+libidn2/2.3.0) nghttp2/1.50.0 librtmp/2.3
* 功能： alt-svc AsynchDNS brotli HSTS HTTP2 HTTPS 代理 IDN IPv6 Largefile libz NTLM NTLM_WB PSL SSL 线程安全 TLS-SRP UnixSockets zstd
* 禁用： 
* 主持人：newphobos
* 系统：Linux newphobos 6.0.2-arch1-1 #1 SMP PREEMPT_DYNAMIC 2022 年 10 月 15 日星期六 14:00:49 +0000 x86_64 GNU/Linux
* 操作系统：Linux
* 服务器：HTTP-IPv6 HTTP-unix FTP-IPv6 
* 环境：Valgrind 
* 种子：204287
* Unix 套接字路径：
* HTTP-Unix:http2930.sock
* Socks-Unix:/home/mark/GitProjects/curl/build/tests/socks2930.sock
********************************************** 
已禁用：测试 323
已禁用：测试 594
已禁用：测试 836
已禁用：测试 882
禁用：测试 938
已禁用：测试 1182
已禁用：测试 1184
已禁用：测试 1209
已禁用：测试 1211
已禁用：测试 1307
已禁用：测试 1316
禁用：测试 1510
已禁用：测试 1512
已禁用：测试 1801
已禁用：测试 2086
已禁用：测试 2043
开始新：perl -I ../../tests ../../tests/httpserver.pl --pidfile“.http_server.pid”--logfile“log/http_server.log”--portfile .http_server.port --ipv4 --port 0 --srcdir“../../tests/data/..”
运行：../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:35123/verifiedserver" 2>log/http_verify.log
CMD (0): ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:35123/verifiedserver" 2>log/http_verify.log
RUN：HTTP 服务器位于 PID 2989 端口 35123
* pid http => 2989 2989
]est 3028...[从 IPFS 获取内容
../libtool --mode=execute /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=../../tests/valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --output log/curl3 >log/stdout3028 2>日志/stderr3028log/trace3028 --trace-time --ipfs-gateway 127.0.0.1:35123 ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m
CMD（256）：../libtool --mode=execute /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=../../tests/valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --outpu >log/stdout3028 2>日志/stderr3028race-ascii日志/trace3028 --trace-time --ipfs-gateway 127.0.0.1:35123 ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m

 3028：协议失败！
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1

 - 中止测试
* 杀死 http => 2989 的 pid
RUN：pid 2989 的进程发出死亡信号
RUN: pid 2989 的进程被 SIGKILL 强制终止
TESTDONE：1 秒内考虑了 1 项测试。
已测试：1 次测试中有 0 次报告正常：0%

TESTFAIL：这些测试用例失败：3028 
````
一个有效的例子会让我进行一些测试。

我不断收到类似错误（在日志/跟踪文件中）：
````
19:59:20.615485 == 信息：libcurl 中不支持或禁用协议“ipfs”
19:59:20.615506 == 信息：关闭连接 -1
````
和（在日志/stderr 中）
````
卷曲：--ipfs-gateway ar

</details>


#### HQ-126 — @dfandrich [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1287378448

<details open>
<summary><b>英文原文</b></summary>

The server uses the URL to determine what test it's running. Can you change the
URL to something like
ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m/3028 ?
Is that a valid IPFS URL? How about
ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m.3028 ?
See the "Command line to run" section of tests/FILEFORMAT.md for a discussion
of how this works.

</details>

<details>
<summary><b>中文翻译</b></summary>

服务器使用 URL 来确定它正在运行什么测试。你能改变
类似的网址
ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m/3028？
这是有效的 IPFS URL 吗？怎么样
ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m.3028？
请参阅tests/FILEFORMAT.md 的“要运行的命令行”部分进行讨论
这是如何运作的。

</details>


#### HQ-127 — @markg85 [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1287396558

<details open>
<summary><b>英文原文</b></summary>

`ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m/3028` is valid ipfs too. I just tried your suggestion, didn't seem to affect the results ar all though.

```
❯ PATH=~/GitProjects/curl/build/src:$PATH srcdir=../../tests /usr/bin/perl -I../../tests ../../tests/runtests.pl -v 3028
CMD (0): ../src/curl --version 1>log/curlverout.log 2>log/curlvererr.log
********* System characteristics ******** 
* curl 7.86.0-DEV (x86_64-pc-linux-gnu) 
* libcurl/7.86.0-DEV OpenSSL/1.1.1q zlib/1.2.13 brotli/1.0.9 zstd/1.5.2 libidn2/2.3.3 libpsl/0.21.1 (+libidn2/2.3.0) nghttp2/1.50.0 librtmp/2.3
* Features: alt-svc AsynchDNS brotli HSTS HTTP2 HTTPS-proxy IDN IPv6 Largefile libz NTLM NTLM_WB PSL SSL threadsafe TLS-SRP UnixSockets zstd
* Disabled: 
* Host: newphobos
* System: Linux newphobos 6.0.2-arch1-1 #1 SMP PREEMPT_DYNAMIC Sat, 15 Oct 2022 14:00:49 +0000 x86_64 GNU/Linux
* OS: linux
* Servers: HTTP-IPv6 HTTP-unix FTP-IPv6 
* Env: 
* Seed: 204287
* Unix socket paths:
*   HTTP-Unix:http51932.sock
*   Socks-Unix:/home/mark/GitProjects/curl/build/tests/socks51932.sock
***************************************** 
DISABLED: test 323
DISABLED: test 594
DISABLED: test 836
DISABLED: test 882
DISABLED: test 938
DISABLED: test 1182
DISABLED: test 1184
DISABLED: test 1209
DISABLED: test 1211
DISABLED: test 1307
DISABLED: test 1316
DISABLED: test 1510
DISABLED: test 1512
DISABLED: test 1801
DISABLED: test 2086
DISABLED: test 2043
startnew: perl -I../../tests ../../tests/httpserver.pl --pidfile ".http_server.pid" --logfile "log/http_server.log" --portfile .http_server.port --ipv4 --port 0 --srcdir "../../tests/data/.."
RUN: ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:35385/verifiedserver" 2>log/http_verify.log
CMD (0): ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:35385/verifiedserver" 2>log/http_verify.log
RUN: HTTP server is on PID 51985 port 35385
* pid http => 51985 51985
]est 3028...[Get content from IPFS
 >log/stdout3028 2>log/stderr3028.out  --include --trace-ascii log/trace3028 --trace-time ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m/3028 --ipfs-gateway http://127.0.0.1:35385
CMD (256): ../src/curl --output log/curl3028.out  --include --trace-ascii log/trace3028 --trace-time ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m/3028 --ipfs-gateway http://127.0. >log/stdout3028 2>log/stderr3028

 3028: protocol FAILED!
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1

 - abort tests
* kill pid for http => 51985
RUN: Process with pid 51985 signalled to die
RUN: Process with pid 51985 forced to die with SIGKILL
TESTDONE: 1 tests were considered during 1 seconds.
TESTDONE: 0 tests out of 1 reported OK: 0%

TESTFAIL: These test cases failed: 3028 
```

Just a note as the executable path might look weird.
I compiled curl as wrote a couple posts up. I'm running the test from within the `<git clone>/build/tests` folder. I verified that with the command i'm using (`PATH=~/GitProjects/curl/build/src:$PATH srcdir=../../tests /usr/bin/perl -I../../tests ../../tests/runtests.pl -v 3028`) the curl executable is indeed the curl i build in that tree.

</details>

<details>
<summary><b>中文翻译</b></summary>

`ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m/3028` 也是有效的 ipfs。我刚刚尝试了你的建议，但似乎并没有影响结果。

````
❯ PATH=~/GitProjects/curl/build/src:$PATH srcdir=../../tests /usr/bin/perl -I../../tests ../../tests/runtests.pl -v 3028
CMD (0): ../src/curl --version 1>log/curlverout.log 2>log/curlvererr.log
*********系统特点******** 
* 卷曲 7.86.0-DEV (x86_64-pc-linux-gnu) 
* libcurl/7.86.0-DEV OpenSSL/1.1.1q zlib/1.2.13 brotli/1.0.9 zstd/1.5.2 libidn2/2.3.3 libpsl/0.21.1 (+libidn2/2.3.0) nghttp2/1.50.0 librtmp/2.3
* 功能： alt-svc AsynchDNS brotli HSTS HTTP2 HTTPS 代理 IDN IPv6 Largefile libz NTLM NTLM_WB PSL SSL 线程安全 TLS-SRP UnixSockets zstd
* 禁用： 
* 主持人：newphobos
* 系统：Linux newphobos 6.0.2-arch1-1 #1 SMP PREEMPT_DYNAMIC 2022 年 10 月 15 日星期六 14:00:49 +0000 x86_64 GNU/Linux
* 操作系统：Linux
* 服务器：HTTP-IPv6 HTTP-unix FTP-IPv6 
* 环境： 
* 种子：204287
* Unix 套接字路径：
* HTTP-Unix:http51932.sock
* Socks-Unix:/home/mark/GitProjects/curl/build/tests/socks51932.sock
********************************************** 
已禁用：测试 323
已禁用：测试 594
已禁用：测试 836
已禁用：测试 882
禁用：测试 938
已禁用：测试 1182
已禁用：测试 1184
已禁用：测试 1209
已禁用：测试 1211
已禁用：测试 1307
已禁用：测试 1316
禁用：测试 1510
已禁用：测试 1512
已禁用：测试 1801
已禁用：测试 2086
已禁用：测试 2043
开始新：perl -I ../../tests ../../tests/httpserver.pl --pidfile“.http_server.pid”--logfile“log/http_server.log”--portfile .http_server.port --ipv4 --port 0 --srcdir“../../tests/data/..”
运行：../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:35385/verifiedserver" 2>log/http_verify.log
CMD (0): ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:35385/verifiedserver" 2>log/http_verify.log
RUN：HTTP 服务器位于 PID 51985 端口 35385
* pid http => 51985 51985
]est 3028...[从 IPFS 获取内容
 >log/stdout3028 2>log/stderr3028.out --include --trace-ascii log/trace3028 --trace-time ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m/3028 --ipfs-gateway http://127.0.0.1:35385
CMD（256）：../src/curl --output log/curl3028.out --include --trace-ascii log/trace3028 --trace-time ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m/3028 --ipfs-gateway http://127.0.0。 >日志/stdout3028 2>日志/stderr3028

 3028：协议失败！
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1

 - 中止测试
* 杀死 http => 51985 的 pid
RUN：pid 51985 的进程发出死亡信号
RUN: pid 51985 的进程被 SIGKILL 强制终止
TESTDONE：1 秒内考虑了 1 项测试。
已测试：1 次测试中有 0 次报告正常：0%

TESTFAIL：这些测试用例失败：3028 
````

请注意，可执行路径可能看起来很奇怪。
我编译了curl，就像写了几篇文章一样。我正在 `<git clone>/build/tests` 文件夹中运行测试。我用我正在使用的命令（`PATH=~/GitProjects/curl/build/src:$PATH srcdir=../../tests /usr/bin/perl -I../../tests ../../tests/runtests.pl -v 3028`）验证了curl可执行文件确实是我在该树中构建的curl。

</details>


#### HQ-128 — @bagder [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1287450067

<details open>
<summary><b>英文原文</b></summary>

~~~
$ ./runtests.pl 3028
...
test 3028...[Get content from IPFS]

 3028: protocol FAILED!
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1

 - abort tests
TESTDONE: 1 tests were considered during 2 seconds.
TESTDONE: 0 tests out of 1 reported OK: 0%

TESTFAIL: These test cases failed: 3028 

$ cat log/stderr3028 
curl: --ipfs-gateway argument results in malformed URL. Visit https://curl.se/docs/ipfs.html#Malformed-gateway-URL for more information for more information
curl: try 'curl --help' or 'curl --manual' for more information
curl: (1) Protocol "ipfs" not supported or disabled in libcurl

$ cat log/commands.log 
/usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --output log/curl3028.out  --include --trace-ascii log/trace3028 --trace-time --ipfs-gateway 127.0.0.1:44915 ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m >log/stdout3028 2>log/stderr3028
~~~
.... and if you want to single-step through the code, runtests' `-g` option is there.

</details>

<details>
<summary><b>中文翻译</b></summary>

~~~
$ ./runtests.pl 3028
...
测试3028...[从IPFS获取内容]

 3028：协议失败！
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1

 - 中止测试
TESTDONE：2 秒内考虑了 1 项测试。
已测试：1 次测试中有 0 次报告正常：0%

TESTFAIL：这些测试用例失败：3028 

$ 猫日志/stderr3028 
curl: --ipfs-gateway 参数导致 URL 格式错误。访问 https://curl.se/docs/ipfs.html#Malformed-gateway-URL 了解更多信息
卷曲：尝试“curl --help”或“curl --manual”以获取更多信息
curl：(1) libcurl 中不支持或禁用协议“ipfs”

$ 猫日志/commands.log 
/usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --output log/curl3028.out --include --trace-ascii log/trace3028 --trace-time --ipfs-gateway 127.0.0.1:44915 ipfs://bafybeifx7yeb55armcsxwwitkymga5xf53dxiarykms3ygqic223w5sk3m >log/stdout3028 2>log/stderr3028
~~~
....如果您想单步执行代码，可以使用 runtests 的 `-g` 选项。

</details>


#### HQ-129 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1287486201

<details open>
<summary><b>英文原文</b></summary>

> .... and if you want to single-step through the code, runtests' -g option is there.

Your output is not at all what i'm getting.

```
❯ PATH=~/GitProjects/curl/build/src:$PATH srcdir=../../tests /usr/bin/perl -I../../tests ../../tests/runtests.pl 3028
********* System characteristics ******** 
* curl 7.86.0-DEV (x86_64-pc-linux-gnu) 
* libcurl/7.86.0-DEV OpenSSL/1.1.1q zlib/1.2.13 brotli/1.0.9 zstd/1.5.2 libidn2/2.3.3 libpsl/0.21.1 (+libidn2/2.3.0) nghttp2/1.50.0 librtmp/2.3
* Features: alt-svc AsynchDNS brotli HSTS HTTP2 HTTPS-proxy IDN IPv6 Largefile libz NTLM NTLM_WB PSL SSL threadsafe TLS-SRP UnixSockets zstd
* Disabled: 
* Host: newphobos
* System: Linux newphobos 6.0.2-arch1-1 #1 SMP PREEMPT_DYNAMIC Sat, 15 Oct 2022 14:00:49 +0000 x86_64 GNU/Linux
* OS: linux
* Servers: HTTP-IPv6 HTTP-unix FTP-IPv6 
* Env: Valgrind 
* Seed: 204287
***************************************** 
]est 3028...[Get content from IPFS

 3028: protocol FAILED!
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1

 - abort tests
TESTDONE: 1 tests were considered during 1 seconds.
TESTDONE: 0 tests out of 1 reported OK: 0%

TESTFAIL: These test cases failed: 3028 
```
What i'm noticing here is my `]est 3028...[Get content from IPFS` where yours reads as `test 3028...[Get content from IPFS]`. That could be a shell difference thingy. I'm using `zsh`.

```
cat log/stderr3028
```
Yep, empty.

```
❯ cat log/commands.log
../libtool --mode=execute /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=../../tests/valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --output log/curl3028.out  --include --trace-ascii log/trace3028 --trace-time ipfs://bafybe >log/stdout3028 2>log/stderr3028rykms3ygqic223w5sk3m/3028 --ipfs-gateway http://127.0.0.1:36381
```
Now this is just different in a lot of ways.
Why do i have "libtool"?
If i run it, it says: 
```
❯ ../libtool --mode=execute /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=../../tests/valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --output log/curl3028.out  --include --trace-ascii log/trace3028 --trace-time ipfs://bafybe >log/stdout3028 2>log/stderr3028rykms3ygqic223w5sk3m/3028 --ipfs-gateway http://127.0.0.1:36381
zsh: no such file or directory: log/stderr3028rykms3ygqic223w5sk3m/3028
```
**Some help please.**
Just referring to gdb and stepping through the code isn't really helpful. Also, i'm beginning to get this distinct feeling that the code isn't the problem. Somehow somewhere the use of tooling isn't working properly on my end, i'm not doing anything special here. Just **ArchLinux** with the latest updates and i did re-install valgrind again

Incase you're wondering about valgrind. Yes, i do have that file still in my log. It says:
```
valgrind:  Fatal error at startup: a function redirection
valgrind:  which is mandatory for this platform-tool combination
valgrind:  cannot be set up.  Details of the redirection are:
valgrind:
valgrind:  A must-be-redirected function
valgrind:  whose name matches the pattern:      strlen
valgrind:  in an object with soname matching:   ld-linux-x86-64.so.2
valgrind:  was not found whilst processing
valgrind:  symbols from the object with soname: ld-linux-x86-64.so.2
valgrind:
valgrind:  Possible fixes: (1, short term): install glibc's debuginfo
valgrind:  package on this machine.  (2, longer term): ask the packagers
valgrind:  for your Linux distribution to please in future ship a non-
valgrind:  stripped ld.so (or whatever the dynamic linker .so is called)
valgrind:  that exports the above-named function using the standard
valgrind:  calling conventions for this platform.  The package you need
valgrind:  to install for fix (1) is called
valgrind:
valgrind:    On Debian, Ubuntu:                 libc6-dbg
valgrind:    On SuSE, openSuSE, Fedora, RHEL:   glibc-debuginfo
valgrind:
valgrind:  Note that if you are debugging a 32 bit process on a
valgrind:  64 bit system, you will need a corresponding 32 bit debuginfo
valgrind:  package (e.g. libc6-dbg:i386).
valgrind:
valgrind:  Cannot continue -- exiting now.  Sorry.
```
Looking at it further, it seems a common Arch problem since a short while: https://bbs.archlinux.org/viewtopic.php?id=276422
An actual fix for that seems to be to recompile glibc with debug symbols as arch doesn't seem to provide a package for that. **I won't do that** because glibc is really vital to your pc. IF anything goes wrong then i could seriously brick my pc and have a much harder time still to get it all working again.

</details>

<details>
<summary><b>中文翻译</b></summary>

> ....如果您想单步执行代码，可以使用 runtests 的 -g 选项。

你的输出根本不是我得到的。

````
❯ PATH=~/GitProjects/curl/build/src:$PATH srcdir=../../tests /usr/bin/perl -I../../tests ../../tests/runtests.pl 3028
*********系统特点******** 
* 卷曲 7.86.0-DEV (x86_64-pc-linux-gnu) 
* libcurl/7.86.0-DEV OpenSSL/1.1.1q zlib/1.2.13 brotli/1.0.9 zstd/1.5.2 libidn2/2.3.3 libpsl/0.21.1 (+libidn2/2.3.0) nghttp2/1.50.0 librtmp/2.3
* 功能： alt-svc AsynchDNS brotli HSTS HTTP2 HTTPS 代理 IDN IPv6 Largefile libz NTLM NTLM_WB PSL SSL 线程安全 TLS-SRP UnixSockets zstd
* 禁用： 
* 主持人：newphobos
* 系统：Linux newphobos 6.0.2-arch1-1 #1 SMP PREEMPT_DYNAMIC 2022 年 10 月 15 日星期六 14:00:49 +0000 x86_64 GNU/Linux
* 操作系统：Linux
* 服务器：HTTP-IPv6 HTTP-unix FTP-IPv6 
* 环境：Valgrind 
* 种子：204287
********************************************** 
]est 3028...[从 IPFS 获取内容

 3028：协议失败！
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1

 - 中止测试
TESTDONE：1 秒内考虑了 1 项测试。
已测试：1 次测试中有 0 次报告正常：0%

TESTFAIL：这些测试用例失败：3028 
````
我在这里注意到的是我的“]est 3028...[从 IPFS 获取内容”，而你的则为“test 3028...[从 IPFS 获取内容]”。这可能是一个外壳差异。我正在使用“zsh”。

````
猫日志/stderr3028
````
是的，空的。

````
❯ cat log/commands.log
../libtool --mode=execute /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=../../tests/valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --output log/curl3028.out --include --trace-ascii日志/trace3028 --trace-time ipfs://bafybe >log/stdout3028 2>log/stderr3028rykms3ygqic223w5sk3m/3028 --ipfs-gateway http://127.0.0.1:36381
````
现在这在很多方面都有所不同。
为什么我有“libtool”？
如果我运行它，它会说： 
````
❯ ../libtool --mode=execute /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=../../tests/valgrind.supp --num-callers=16 --log-file=log/valgrind3028 ../src/curl --output log/curl3028.out --include --trace-ascii日志/trace3028 --trace-time ipfs://bafybe >log/stdout3028 2>log/stderr3028rykms3ygqic223w5sk3m/3028 --ipfs-gateway http://127.0.0.1:36381
zsh：没有这样的文件或目录：log/stderr3028rykms3ygqic223w5sk3m/3028
````
**请提供一些帮助。**
仅仅参考 gdb 并单步执行代码并没有多大帮助。另外，我开始明显感觉到代码不是问题。不知何故，在我这边工具的使用无法正常工作，我在这里没有做任何特别的事情。只是 **ArchLinux** 具有最新的更新，我确实再次重新安装了 valgrind

如果您想了解 valgrind。是的，我的日志中仍然有该文件。它说：
````
valgrind：启动时发生致命错误：函数重定向
valgrind：对于该平台工具组合是必需的
valgrind：无法设置。  重定向的详细信息是：
瓦尔格林德：
valgrind：必须重定向的函数
valgrind：其名称与模式匹配：strlen
valgrind：在 soname 匹配的对象中：ld-linux-x86-64.so.2
valgrind：处理时未找到
valgrind：来自具有 soname 的对象的符号：ld-linux-x86-64.so.2
瓦尔格林德：
valgrind：可能的修复：（1，短期）：安装 glibc 的 debuginfo
valgrind：本机上的软件包。  （2、长期）：询问包装商
valgrind：请让您的 Linux 发行版在未来发布一个非
valgrind：剥离 ld.so （或任何动态链接器 .so 的名称）
valgrind：使用标准导出上述函数
valgrind：该平台的调用约定。  您需要的包
valgrind：安装修复（1）被调用
瓦尔格林德：
valgrind：在 Debian、Ubuntu 上：libc6-dbg
valgrind：在 SuSE、openSuSE、Fedora、RHEL 上：glibc-debuginfo
瓦尔格林德：
valgrind：请注意，如果您正在调试 32 位进程
valgrind：64位系统，需要对应的32位debuginfo
valgrind：软件包（例如 libc6-dbg:i386）。
瓦尔格林德：
valgrind：无法继续——现在退出。  对不起。
````
进一步观察，这似乎是一个很常见的 Arch 问题：https://bbs.archlinux.org/viewtopic.php?id=276422
一个实际的修复似乎是用调试符号重新编译 glibc，因为 arch 似乎没有提供

</details>


#### HQ-130 — @bagder [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1287924765

<details open>
<summary><b>英文原文</b></summary>

I can recommend using `--disable-shared --enable-debug --enable-maintainer-mode` with configure. Without shared and with debug enabled, I find debugging easier. With maintainer mode, it rebuilds things better when code is changed.

</details>

<details>
<summary><b>中文翻译</b></summary>

我建议在配置中使用“--disable-shared --enable-debug --enable-maintainer-mode”。如果没有共享并且启用了调试，我发现调试更容易。使用维护者模式，当代码发生更改时，它可以更好地重建内容。

</details>


#### HQ-131 — @anka-213 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1288192927

<details open>
<summary><b>英文原文</b></summary>

> The IPFS gateway gets to see all the IPFS traffic as there is no extra security layer on top of this. Using an IPFS gateway means you blindly trust that server and its operators and allow them to see and possibly even **tamper with the data (and you can't tell)**. It's a really big deal. I don't think we should have any "random" site out there as a default gateway without very huge warning letters and flashing alarms going off.

Isn't one of the major selling points of IPFS that the url is a hash, so it should in principle be possible to verify that the data is untampered with, even when using an external untrusted gateway? I guess that is not true when using `ipns` or even a subdirectory (unless the directory traversal is done locally instead of on the gateway) though, so maybe the cases where is possible to verify are too few for it to be worth the effort of reimplementing the hashing function? It would also prevent streaming, since you can't calculate the hash before the whole file has been downloaded.

So yeah, even if it's in principle possible to verify the data, it certainly doesn't buy much for the effort, especially compared to just running an actual local node which would also allow streaming of verified data.

</details>

<details>
<summary><b>中文翻译</b></summary>

> IPFS 网关可以查看所有 IPFS 流量，因为在此之上没有额外的安全层。使用 IPFS 网关意味着您盲目信任该服务器及其运营商，并允许他们查看甚至可能**篡改数据（而且您无法辨别）**。这确实是一件大事。我认为我们不应该有任何“随机”站点作为默认网关，除非有非常大的警告信和闪烁的警报。

IPFS 的主要卖点之一不是 URL 是哈希值，因此原则上应该可以验证数据是否未被篡改，即使使用外部不受信任的网关也是如此？我想当使用“ipns”甚至子目录时情况并非如此（除非目录遍历是在本地而不是在网关上完成的），所以也许可以验证的情况太少，不值得重新实现哈希函数？它还会阻止流式传输，因为在下载整个文件之前无法计算哈希值。

所以，是的，即使原则上可以验证数据，但它肯定不会带来太多的努力，特别是与仅运行一个实际的本地节点（也允许流式传输已验证的数据）相比。

</details>


#### HQ-132 — @DemiMarie [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1291713043

<details open>
<summary><b>英文原文</b></summary>

> > The IPFS gateway gets to see all the IPFS traffic as there is no extra security layer on top of this. Using an IPFS gateway means you blindly trust that server and its operators and allow them to see and possibly even **tamper with the data (and you can't tell)**. It's a really big deal. I don't think we should have any "random" site out there as a default gateway without very huge warning letters and flashing alarms going off.
> 
> Isn't one of the major selling points of IPFS that the url is a hash, so it should in principle be possible to verify that the data is untampered with, even when using an external untrusted gateway? I guess that is not true when using ipns or even a subdirectory (unless the directory traversal is done locally instead of on the gateway) though, so maybe the cases where is possible to verify are too few for it to be worth the effort of reimplementing the hashing function? It would also prevent streaming, since you can't calculate the hash before the whole file has been downloaded.
> 
> So yeah, even if it's in principle possible to verify the data, it certainly doesn't buy much for the effort, especially compared to just running an actual local node which would also allow streaming of verified data.

Verifying it with a hash should be possible and would still be a big win.  Directory traversal should be handled locally.

</details>

<details>
<summary><b>中文翻译</b></summary>

>> IPFS 网关可以查看所有 IPFS 流量，因为在此之上没有额外的安全层。使用 IPFS 网关意味着您盲目信任该服务器及其运营商，并允许他们查看甚至可能**篡改数据（而且您无法辨别）**。这确实是一件大事。我认为我们不应该有任何“随机”站点作为默认网关，除非有非常大的警告信和闪烁的警报。
> 
> IPFS 的主要卖点之一不是 URL 是哈希值，因此原则上应该可以验证数据是否未被篡改，即使使用外部不受信任的网关也是如此？我想当使用 ipns 甚至子目录时情况并非如此（除非目录遍历是在本地而不是在网关上完成的），所以也许可以验证的情况太少，不值得重新实现哈希函数？它还会阻止流式传输，因为在下载整个文件之前无法计算哈希值。
> 
> 所以，是的，即使原则上可以验证数据，它肯定不会带来太多的努力，特别是与仅运行一个实际的本地节点（也允许流式传输已验证的数据）相比。

用哈希值验证它应该是可能的，并且仍然是一个巨大的胜利。  目录遍历应该在本地处理。

</details>


#### HQ-133 — @anka-213 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1291721303

<details open>
<summary><b>英文原文</b></summary>

> @DemiMarie: Verifying it with a hash should be possible and would still be a big win. Directory traversal should be handled locally.

On the other hand, if you're using a local node, it is still verified and handled locally even if curl doesn't do any of it, so in those cases it may just be an extra cost for nothing

</details>

<details>
<summary><b>中文翻译</b></summary>

> @DemiMarie：用哈希值验证它应该是可能的，并且仍然是一个巨大的胜利。目录遍历应该在本地处理。

另一方面，如果您使用本地节点，即使curl 不执行任何操作，它仍然会在本地进行验证和处理，因此在这些情况下，它可能只是无偿的额外成本

</details>


#### HQ-134 — @DemiMarie [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1292389623

<details open>
<summary><b>英文原文</b></summary>

> > Verifying it with a hash should be possible and would still be a big win. Directory traversal should be handled locally.
> 
> On the other hand, if you're using a local node, it is still verified and handled locally even if curl doesn't do any of it, so in those cases it may just be an extra cost for nothing

Expecting everyone to run a local node is not reasonable, unless there is a library implementation that could be linked into libcurl itself and which works behind strict firewalls.

</details>

<details>
<summary><b>中文翻译</b></summary>

>> 用哈希值验证它应该是可能的，并且仍然是一个巨大的胜利。目录遍历应该在本地处理。
> 
> 另一方面，如果您使用本地节点，即使curl 不执行任何操作，它仍然会在本地进行验证和处理，因此在这些情况下，它可能只是无偿的额外成本

期望每个人都运行本地节点是不合理的，除非有一个库实现可以链接到 libcurl 本身并且在严格的防火墙后面工作。

</details>


#### HQ-135 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1316835088

<details open>
<summary><b>英文原文</b></summary>

@bagder This isn't working.

I keep getting failures that don't want to go "green" with make test. Like every single test.
I'm assuming this is an arch thing + curl specifics that make it not like the testsuite.

I see 3 possible options going forward.
1. Could you provide the **exact** build settings i need locally to have a normally functioning curl test suite? For Arch linux specifically!
2. Is there a distribution image (docker would work too) with the curl development environment working?
3. Could you help write the tests?

Either option would work for me.

</details>

<details>
<summary><b>中文翻译</b></summary>

@bagder 这不起作用。

我不断遇到不想通过 make test 进行“绿色”测试的失败。就像每一次测试一样。
我假设这是一个拱门+卷曲细节，使其不像测试套件。

我认为未来有 3 种可能的选择。
1. 您能否提供我在本地需要的**准确**构建设置，以拥有正常运行的curl 测试套件？专门针对 Arch linux！
2. 是否有一个可以运行curl开发环境的发行版镜像（docker也可以）？
3. 你能帮忙写测试吗？

任何一种选择都适合我。

</details>


#### HQ-136 — @dfandrich [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1317141845

<details open>
<summary><b>英文原文</b></summary>

The test suite is fairly auto-configuring and should only run tests where the
prerequisites are available on the system.  However, there are a few basic
prerequisites (like perl) that aren't checked that you must do manually (see
tests/README.md). Those are things like diff that are available in any desktop
environment, but might not be in a stripped-down build container. You can use
the -v and -d options to runtests.pl to get more logging about what's
happening in your case.

</details>

<details>
<summary><b>中文翻译</b></summary>

测试套件是相当自动配置的，并且应该只在以下位置运行测试：
系统上已具备先决条件。  不过，有一些基本的
未检查的先决条件（如 perl），您必须手动执行（请参阅
测试/README.md）。这些是诸如 diff 之类的东西，可以在任何桌面上使用
环境，但可能不在精简的构建容器中。您可以使用
runtests.pl 的 -v 和 -d 选项可获取有关内容的更多日志记录
发生在你的情况下。

</details>


#### HQ-137 — @bagder [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1317163109

<details open>
<summary><b>英文原文</b></summary>

> I keep getting failures that don't want to go "green" with make test. Like every single test.

Maybe show us what you've tried to so far?

> I'm assuming this is an arch thing + curl specifics that make it not like the testsuite.

I doubt that very much. The test suite is highly portable and lots of people using arch have run it many times as well.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 我不断遇到失败，这些失败不想通过 make test 变得“绿色”。就像每一次测试一样。

也许可以告诉我们您到目前为止已经尝试过什么？

> 我假设这是一个拱门+curl 细节，使其不像测试套件。

我对此非常怀疑。该测试套件具有高度可移植性，许多使用 arch 的人也运行过它很多次。

</details>


#### HQ-138 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318364145

<details open>
<summary><b>英文原文</b></summary>

@dfandrich 
> You can use the -v and -d options to runtests.pl to get more logging about what's happening in your case.

I appreciate the attempt at helping, but it's just not as clearcut as that.
As i said before, the test results - of all tests - are different with and without valgrind installed.

Initially i wanted to ignore valgrind because of the error. But @bagder kinda hinted at it potentially being important so i tried to get the tests running with valgrind. The error valgrind gives (see https://github.com/curl/curl/pull/8805#issuecomment-1287486201) initially lead me to think that arch + valgrind wasn't a good mix anymore. I did make a bug report for that on the Arch side just a couple days ago: https://bugs.archlinux.org/task/76598 but it was closed rather quickly claiming it's a solved issue using https://archlinux.org/news/debug-packages-and-debuginfod/

I have installed a whole second machine with archlinux. Clean and from scratch. Now i needed it for other purposes but it also served as a test to see if running the curl test suite works there. **It doesn't**.

Upon much further inspection i can confirm that debug symbols (with gdb and valgrind) do in fact work just fine with **other** applications. Yet in the curl test case i do keep having this error. I'm out of options or reasoning why this happens.

So again and to be clear: Running the tests on archlinux with valgrind installed **does not work (all error out)**.

@bagder 
> I doubt that very much. The test suite is highly portable and lots of people using arch have run it many times as well.

I'm all ears to hear what a proper solution is to get them working with valgrind included. If there are lots, surely there is someone here reading that can point me into a direction to solve this?

Without valgrind the tests do seem to run.
I am now continuing without it. I am, and hopefully understandable, done debugging my system and the curl test suite when there is no clear way of solving it. I've spend many many many days by now  trying to fix that. I will just go for "what works" now, not for "what's best". Unless someone can provide **clear** guidance on getting it working. What i'm doing really isn't anything weird here. On Arch, just install the developer tools (best is probably to grab the curl [PKGBUILD](https://github.com/archlinux/svntogit-packages/blob/packages/curl/trunk/PKGBUILD) and try to rebuild that with `makepkg -si`, the PKGBUILD file must be in the same folder). This is only to get all the build dependencies in order, you can cancel the actual build. Do also install valgrind with `pacman -S valgrind`. Next it's just a matter of cloning/building/testing curl how you're used to and you'll see all tests fail.

Having said that. I am - reluctantly - willing to setup a arch dev box somewhere that can reproduce this **for someone else** to debug it and make up a real fix. Just give me your public key ed25519 ssh key and i'll give you ssh access. Don't just say yes to this, really consider it! I haven't setup that box yet and i'm not looking forward to spending another day or so to get that up and running. But if it helps improve things it's probably worth it.

</details>

<details>
<summary><b>中文翻译</b></summary>

@dfandrich 
> 您可以使用 runtests.pl 的 -v 和 -d 选项来获取有关您的案例中发生的情况的更多日志记录。

我很欣赏您提供帮助的尝试，但事情并不那么明确。
正如我之前所说，安装和不安装 valgrind 时，所有测试的测试结果都是不同的。

最初我想因为错误而忽略 valgrind。但 @bagder 有点暗示它可能很重要，所以我尝试使用 valgrind 运行测试。 valgrind 给出的错误（参见 https://github.com/curl/curl/pull/8805#issuecomment-1287486201）最初让我认为 arch + valgrind 不再是一个好的组合。几天前，我确实在 Arch 方面为此做了一份错误报告：https://bugs.archlinux.org/task/76598，但它很快就关闭了，声称这是一个使用 https://archlinux.org/news/debug-packages-and-debuginfod/ 解决的问题

我已经在第二台机器上安装了 archlinux。干净，从头开始。现在我需要它用于其他目的，但它也可以作为测试来查看运行curl 测试套件是否可以在那里工作。 **事实并非如此**。

经过进一步检查，我可以确认调试符号（使用 gdb 和 valgrind）实际上与 **其他** 应用程序一起工作得很好。然而在卷曲测试用例中我确实不断遇到这个错误。我没有选择或推理为什么会发生这种情况。

再次强调一下：在安装了 valgrind 的 archlinux 上运行测试**不起作用（全部错误）**。

@巴格德 
> 我对此非常怀疑。该测试套件具有高度可移植性，许多使用 arch 的人也运行过它很多次。

我很想听听什么是让他们与 valgrind 一起工作的正确解决方案。如果有很多，肯定有人在这里阅读可以指出我解决这个问题的方向吗？

如果没有 valgrind，测试似乎确实可以运行。
我现在继续没有它。当没有明确的解决方法时，我已经完成了对我的系统和curl测试套件的调试，希望这是可以理解的。到目前为止，我已经花了很多很多天来尝试解决这个问题。我现在只会追求“有效的”，而不是“最好的”。除非有人可以提供**明确**的指导来使其正常工作。我在这里所做的事情其实并不奇怪。在 Arch 上，只需安装开发人员工具（最好的方法可能是获取curl [PKGBUILD]（https://github.com/archlinux/svntogit-packages/blob/packages/curl/trunk/PKGBUILD）并尝试使用“makepkg -si”重建它，PKGBUILD 文件必须位于同一文件夹中）。这只是为了按顺序获取所有构建依赖项，您可以取消实际构建。还请使用“pacman -S valgrind”安装 valgrind。接下来，只需按照您习惯的方式克隆/构建/测试curl，您就会看到所有测试都失败。

话虽如此。我很不情愿地愿意在某个地方设置一个拱形开发盒，可以为其他人重现此内容以调试它并进行真正的修复。只需给我您的公钥 ed25519 ssh 密钥，我就会为您提供 ssh 访问权限。不要只是说“是”，而是要认真考虑一下！我还没有设置那个盒子，我不希望再花一天左右的时间来启动并运行它。但如果它有助于改善事情，那可能是值得的。

</details>


#### HQ-139 — @bagder [Performance]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318404679

<details open>
<summary><b>英文原文</b></summary>

Here's a basic IPFS test shot, number 722 that seems to work for me. It points out two memory leaks.

[test722.gz](https://github.com/curl/curl/files/10030377/test722.gz)

Gzipped, in an attempt to preserve the CRLF line endings  in the <protocol> section.

</details>

<details>
<summary><b>中文翻译</b></summary>

这是一个基本的 IPFS 测试镜头，编号 722 似乎对我有用。它指出了两个内存泄漏。

[test722.gz](https://github.com/curl/curl/files/10030377/test722.gz)

Gzipped，试图保留 <protocol> 部分中的 CRLF 行结尾。

</details>


#### HQ-140 — @bagder [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318407086

<details open>
<summary><b>英文原文</b></summary>

You refer to problems but you do not clearly specify what they are so its hard to understand how we can help.

What happens when you run `make test` ?

</details>

<details>
<summary><b>中文翻译</b></summary>

您提到了问题，但没有明确说明问题是什么，因此很难理解我们如何提供帮助。

当你运行“make test”时会发生什么？

</details>


#### HQ-141 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318467535

<details open>
<summary><b>英文原文</b></summary>

> You refer to problems but you do not clearly specify what they are so its hard to understand how we can help.
> 
> What happens when you run `make test` ?

First, generic errors with `impacket` (occurs 10 times). These happen regardless of valgrind.
```
Python package impacket needs to be installed!
Use pip or your package manager to install it.
```

I have `impacket` and i have python:
```
❯ which python
/usr/bin/python
❯ which python3
/usr/bin/python3

❯ python --version
Python 3.10.8
❯ python3 --version
Python 3.10.8

❯ pip list | grep impacket
impacket                      0.10.0
```

Only thing i can imagine here is a python 2 thing?

Here is a full `make test` log **without** valgrind (all tests pass)
[make_test_no_valgrind.txt](https://github.com/curl/curl/files/10030760/make_test_no_valgrind.txt)

And a full `make test` log **with** valgrind (all but 17 tests fail)
[make_test_with_valgrind.txt](https://github.com/curl/curl/files/10030768/make_test_with_valgrind.txt)

Edit:
Thank you for your test shot :)
And now i also remember why i'm completely stuck.
Memory leak requires valgrind to debug which breaks all tests...

</details>

<details>
<summary><b>中文翻译</b></summary>

> 您提到了问题，但没有明确说明问题是什么，因此很难理解我们如何提供帮助。
> 
> 当你运行 `make test` 时会发生什么？

首先，“impacket”的一般错误（出现 10 次）。无论 valgrind 如何，这些都会发生。
````
需要安装Python包包！
使用 pip 或包管理器来安装它。
````

我有 `impacket` 并且我有 python：
````
❯ 哪种蟒蛇
/usr/bin/python
❯ python3
/usr/bin/python3

❯ python --版本
Python 3.10.8
❯ python3 --版本
Python 3.10.8

❯ 点列表 | grep 冲击包
冲击0.10.0
````

我在这里唯一能想象的是 python 2 的东西？

这是完整的“make test”日志**没有** valgrind（所有测试都通过）
[make_test_no_valgrind.txt](https://github.com/curl/curl/files/10030760/make_test_no_valgrind.txt)

以及完整的 `make test` 日志 **with** valgrind （除了 17 个测试之外，所有测试都失败）
[make_test_with_valgrind.txt](https://github.com/curl/curl/files/10030768/make_test_with_valgrind.txt)

编辑：
感谢您的测试：）
现在我也记得为什么我完全陷入困境。
内存泄漏需要 valgrind 进行调试，这会破坏所有测试......

</details>


#### HQ-142 — @bagder [Performance]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318569343

<details open>
<summary><b>英文原文</b></summary>

>  Memory leak requires valgrind to debug which breaks all tests...

Many people over a long time and many CI jobs run the tests with valgrind fine. I would urge you to debug your valgrind setup/situation.

So start with test 1. Why does it fail with valgrind?

What happens if you run curl regularly with it? `valgrind [newly built curl] http://neverssl.com`  ? If that fails, then something is bad with your valgrind installation. If it doesn't fail, what makes test 1 fail?

> Memory leak requires valgrind to debug

It doesn't *require* it, but it certainly makes it a lot easier.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 内存泄漏需要 valgrind 进行调试，这会破坏所有测试......

许多人在很长一段时间内和许多 CI 工作都使用 valgrind 很好地运行测试。我强烈建议您调试您的 valgrind 设置/情况。

那么从测试 1 开始。为什么 valgrind 会失败？

如果你经常用它运行curl会发生什么？ `valgrind [新建的curl] http://neverssl.com` ？如果失败，则说明您的 valgrind 安装有问题。如果没有失败，那么是什么导致测试 1 失败呢？

> 内存泄漏需要valgrind来调试

它并不*需要*它，但它确实使它变得容易得多。

</details>


#### HQ-143 — @bagder [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318572406

<details open>
<summary><b>英文原文</b></summary>

This is btw what valgrind shows me for test 772, when I have your commits rebased on master:
~~~
==3474223== 21 bytes in 1 blocks are definitely lost in loss record 1 of 2
==3474223==    at 0x48407B4: malloc (vg_replace_malloc.c:381)
==3474223==    by 0x1756EF: curl_dbg_malloc (memdebug.c:146)
==3474223==    by 0x193BEF: Curl_memdup (strdup.c:93)
==3474223==    by 0x1A4581: curl_url_get (urlapi.c:1580)
==3474223==    by 0x159233: ipfs_url_rewrite (tool_operate.c:832)
==3474223==    by 0x159392: url_proto (tool_operate.c:877)
==3474223==    by 0x15AC7B: single_transfer (tool_operate.c:1438)
==3474223==    by 0x160CD0: transfer_per_config (tool_operate.c:2760)
==3474223==    by 0x160D18: create_transfer (tool_operate.c:2776)
==3474223==    by 0x160761: serial_transfers (tool_operate.c:2587)
==3474223==    by 0x160DC2: run_all_transfers (tool_operate.c:2801)
==3474223==    by 0x161138: operate (tool_operate.c:2913)
==3474223==    by 0x157469: main (tool_main.c:284)
==3474223== 
==3474223== 30 bytes in 1 blocks are definitely lost in loss record 2 of 2
==3474223==    at 0x48407B4: malloc (vg_replace_malloc.c:381)
==3474223==    by 0x1756EF: curl_dbg_malloc (memdebug.c:146)
==3474223==    by 0x175934: curl_dbg_strdup (memdebug.c:200)
==3474223==    by 0x1679B2: glob_next_url (tool_urlglob.c:606)
==3474223==    by 0x15A1DF: single_transfer (tool_operate.c:1204)
==3474223==    by 0x160CD0: transfer_per_config (tool_operate.c:2760)
==3474223==    by 0x160D18: create_transfer (tool_operate.c:2776)
==3474223==    by 0x160761: serial_transfers (tool_operate.c:2587)
==3474223==    by 0x160DC2: run_all_transfers (tool_operate.c:2801)
==3474223==    by 0x161138: operate (tool_operate.c:2913)
==3474223==    by 0x157469: main (tool_main.c:284)
==3474223==

</details>

<details>
<summary><b>中文翻译</b></summary>

顺便说一句，这是 valgrind 在测试 772 中向我展示的内容，当我将您的提交重新基于 master 时：
~~~
==3474223== 1个块中的21个字节肯定在丢失记录1 of 2中丢失
==3474223==位于0x48407B4：malloc（vg_replace_malloc.c：381）
==3474223==由0x1756EF：curl_dbg_malloc（memdebug.c：146）
==3474223==由0x193BEF：Curl_memdup（strdup.c：93）
==3474223==由0x1A4581：curl_url_get（urlapi.c：1580）
==3474223==由0x159233：ipfs_url_rewrite（tool_operate.c：832）
==3474223==由0x159392：url_proto（tool_operate.c：877）
==3474223==由0x15AC7B：single_transfer（tool_operate.c：1438）
==3474223==通过0x160CD0：transfer_per_config（tool_operate.c：2760）
==3474223==由0x160D18：create_transfer（tool_operate.c：2776）
==3474223==由0x160761：serial_transfers（tool_operate.c：2587）
==3474223==由0x160DC2：run_all_transfers（tool_operate.c：2801）
==3474223== by 0x161138：操作（tool_operate.c:2913）
==3474223==由0x157469：主要（tool_main.c：284）
==3474223== 
==3474223== 1个块中的30个字节肯定在丢失记录2 of 2中丢失
==3474223==位于0x48407B4：malloc（vg_replace_malloc.c：381）
==3474223==由0x1756EF：curl_dbg_malloc（memdebug.c：146）
==3474223==由0x175934：curl_dbg_strdup（memdebug.c：200）
==3474223==由0x1679B2：glob_next_url（tool_urlglob.c：606）
==3474223==由0x15A1DF：single_transfer（tool_operate.c：1204）
==3474223==通过0x160CD0：transfer_per_config（tool_operate.c：2760）
==3474223==由0x160D18：create_transfer（tool_operate.c：2776）
==3474223==由0x160761：serial_transfers（tool_operate.c：2587）
==3474223==由0x160DC2：run_all_transfers（tool_operate.c：2801）
==3474223== by 0x161138：操作（tool_operate.c:2913）
==3474223==由0x157469：主要（tool_main.c：284）
==3474223==

</details>


#### HQ-144 — @markg85 [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318617347

<details open>
<summary><b>英文原文</b></summary>

> What happens if you run curl regularly with it? valgrind [newly built curl] http://neverssl.com ? If that fails, then something is bad with your valgrind installation. If it doesn't fail, what makes test 1 fail?

That works just fine.
[valgrind_curl.txt](https://github.com/curl/curl/files/10031805/valgrind_curl.txt)

Running the test suite with valgrind "somewhere" triggers all the tests to fail. 
Running just curl or just any application with valgrind is no problem. It's curl + test suite + valgrind that is.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 如果你经常用它运行curl 会发生什么？ valgrind [新建的curl] http://neverssl.com ？如果失败，则说明您的 valgrind 安装有问题。如果没有失败，那么是什么导致测试 1 失败呢？

效果很好。
[valgrind_curl.txt](https://github.com/curl/curl/files/10031805/valgrind_curl.txt)

在“某处”使用 valgrind 运行测试套件会触发所有测试失败。 
使用 valgrind 运行curl 或任何应用程序是没有问题的。这就是curl + 测试套件+ valgrind。

</details>


#### HQ-145 — @markg85 [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318628860

<details open>
<summary><b>英文原文</b></summary>

> Many people over a long time and many CI jobs run the tests with valgrind fine. I would urge you to debug your valgrind setup/situation.

> So start with test 1. Why does it fail with valgrind?

As i said [before](https://github.com/curl/curl/pull/8805#issuecomment-1318364145), I've wasted too much time on this and got nowhere.
I've already verified that valgrind on it's own (and the debug symbols) work just fine as-is.
I'm not going to debug this further on my own without help.

I do feel like we're going in circles now. We've been at this point before which is where you asked me to provide the details of how i run things. I did (again [here](https://github.com/curl/curl/pull/8805#issuecomment-1318364145) and as a followup [here](https://github.com/curl/curl/pull/8805#issuecomment-1318467535)). 

I'm fine trying things out **with help**. I'm not "just going to debug it" and waste another week getting nowhere.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 许多人在很长一段时间内和许多 CI 工作都使用 valgrind 很好地运行测试。我强烈建议您调试您的 valgrind 设置/情况。

> 那么从测试 1 开始。为什么 valgrind 会失败？

正如我之前所说（https://github.com/curl/curl/pull/8805#issuecomment-1318364145），我在这上面浪费了太多时间却一无所获。
我已经验证了 valgrind 本身（和调试符号）可以正常工作。
如果没有帮助，我不会自己进一步调试。

我确实觉得我们现在正在兜圈子。我们之前已经经历过这一点，您要求我提供我如何运行事物的详细信息。我再次这样做了（[此处]（https://github.com/curl/curl/pull/8805#issuecomment-1318364145）并作为后续[此处]（https://github.com/curl/curl/pull/8805#issuecomment-1318467535））。 

我很乐意在**的帮助下**尝试一些事情。我不会“只是去调试它”，然后再浪费一个星期却一事无成。

</details>


#### HQ-146 — @bagder [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318666611

<details open>
<summary><b>英文原文</b></summary>

In case you didn't notice: this is help. Show us the full output of this:

~~~
cd tests
./runtests.pl -d -v -p 1
~~~

</details>

<details>
<summary><b>中文翻译</b></summary>

如果您没有注意到：这是帮助。向我们展示完整的输出：

~~~
光盘测试
./runtests.pl -d -v -p 1
~~~

</details>


#### HQ-147 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318779030

<details open>
<summary><b>英文原文</b></summary>

You help is very much appreciated @bagder :)

> ./runtests.pl -d -v -p 1

```
❯ ./runtests.pl -d -v -p 1
CMD (256): valgrind >/dev/null 2>&1
CMD (0): valgrind --help 2>&1 | grep -- --tool > /dev/null 2>&1
CMD (0): ../src/curl --version 1>log/curlverout.log 2>log/curlvererr.log
********* System characteristics ******** 
* curl 7.87.0-DEV (x86_64-pc-linux-gnu) 
* libcurl/7.87.0-DEV OpenSSL/3.0.7 zlib/1.2.13 brotli/1.0.9 zstd/1.5.2 libidn2/2.3.4 libpsl/0.21.1 (+libidn2/2.3.4) nghttp2/1.50.0 librtmp/2.3
* Features: alt-svc AsynchDNS brotli Debug HSTS HTTP2 HTTPS-proxy IDN IPv6 Largefile libz NTLM NTLM_WB PSL SSL threadsafe TLS-SRP TrackMemory UnixSockets zstd
* Disabled: 
* Host: mobilemars
* System: Linux mobilemars 6.0.8-zen1-1-zen #1 ZEN SMP PREEMPT_DYNAMIC Thu, 10 Nov 2022 21:14:22 +0000 x86_64 GNU/Linux
* OS: linux
*
*** DISABLES memory tracking when using threaded resolver
*
* Servers: HTTP-IPv6 HTTP-unix FTP-IPv6 
* Env: Valgrind 
* Seed: 233425
* Unix socket paths:
*   HTTP-Unix:http288885.sock
*   Socks-Unix:/home/mark/GitProjects/curl/tests/socks288885.sock
***************************************** 
DISABLED: test 323
DISABLED: test 594
DISABLED: test 836
DISABLED: test 882
DISABLED: test 938
DISABLED: test 1182
DISABLED: test 1184
DISABLED: test 1209
DISABLED: test 1211
DISABLED: test 1307
DISABLED: test 1316
DISABLED: test 1510
DISABLED: test 1512
DISABLED: test 1801
DISABLED: test 2086
DISABLED: test 2043
startnew: perl -I. ./httpserver.pl --verbose --pidfile ".http_server.pid" --logfile "log/http_server.log" --portfile .http_server.port --ipv4 --port 0 --srcdir "./data/.."
RUN: server/sws --pidfile ".http_server.pid" --logfile "log/http_server.log" --portfile ".http_server.port" --ipv4 --port 0 --srcdir "./data/.."
RUN: ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:40791/verifiedserver" 2>log/http_verify.log
CMD (0): ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:40791/verifiedserver" 2>log/http_verify.log
RUN: HTTP server is on PID 288905 port 40791
* pid http => 288905 288905
test 0001...[HTTP GET]
/usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out  --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >log/stdout1 2>log/stderr1
CMD (256): /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out  --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >log/stdout1 2>log/stderr1

 1: protocol FAILED!
 There was no content at all in the file log/server.input.
 Server glitch? Total curl failure? Returned: 1
== Contents of files in the log/ dir after test 1
=== Start of file commands.log
 /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out  --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >log/stdout1 2>log/stderr1
=== End of file commands.log
=== Start of file ftpserver.cmd
 Testnum 1
=== End of file ftpserver.cmd
=== Start of file http_server.log
 16:07:25.391749 Running HTTP IPv4 version on port 40791
 16:07:25.391836 Wrote pid 288905 to .http_server.pid
 16:07:25.391854 Wrote port 40791 to .http_server.port
 16:07:26.394239 ====> Client connect
 16:07:26.394278 accept_connection 3 returned 4
 16:07:26.394302 accept_connection 3 returned 0
 16:07:26.394333 Read 97 bytes
 16:07:26.394350 Process 97 bytes request
 16:07:26.394380 Got request: GET /verifiedserver HTTP/1.1
 16:07:26.394397 Are-we-friendly question received
 16:07:26.394429 Wrote request (97 bytes) input to log/server.input
 16:07:26.394464 Identifying ourselves as friends
 16:07:26.394564 Response sent (57 bytes) and written to log/server.response
 16:07:26.394582 special request received, no persistency
 16:07:26.394597 ====> Client disconnect 0
=== End of file http_server.log
=== Start of file http_verify.log
 * STATE: INIT => CONNECT handle 0x55ffcbd58968; line 1824 (connection #-5000)
 * Added connection 0. The cache now contains 1 members
 * Curl_cfilter_setup(conn #0, index=0)
 * Curl_cfilter_add(conn=0, index=0, filter=SOCKET)
 * socket_cf_setup(handle=0x55ffcbd58968, remotehost=127.0.0.1)
 * family0 == v4, family1 == v6
 *   Trying 127.0.0.1:40791...
 * socket_cf_connect(handle=0x55ffcbd58968, index=0) -> connecthost() -> 0, done=0
 * Curl_cfilter_setup(handle=0x55ffcbd58968, cfilter0=[SOCKET]) -> 0
 * STATE: CONNECT => CONNECTING handle 0x55ffcbd58968; line 1880 (connection #0)
 * Connected to 127.0.0.1 (127.0.0.1) port 40791 (#0)
 * socket_cf_connect(handle=0x55ffcbd58968, index=0) -> is_connected() -> 0, done=1
 * Curl_cfilter_connect(handle=0x55ffcbd58968, index=0, block=0) -> 0, done=1
 * STATE: CONNECTING => PROTOCONNECT handle 0x55ffcbd58968; line 1989 (connection #0)
 * Curl_cfilter_connect(handle=0x55ffcbd58968, index=0, block=0) -> 0, done=1
 * STATE: PROTOCONNECT => DO handle 0x55ffcbd58968; line 2015 (connection #0)
 > GET /verifiedserver HTTP/1.1
 > Host: 127.0.0.1:40791
 > User-Agent: curl/7.87.0-DEV
 > Accept: */*
 > 
 * STATE: DO => DID handle 0x55ffcbd58968; line 2111 (connection #0)
 * STATE: DID => PERFORMING handle 0x55ffcbd58968; line 2230 (connection #0)
 * Curl_readwrite(handle=0x55ffcbd58968) -> 0
 * Mark bundle as not supporting multiuse
 * HTTP 1.1 or later with persistent connection
 < HTTP/1.1 200 OK
 < Content-Length: 18
 < 
 { [18 bytes data]
 * readwrite_data: we're done
 * nread <= 0, server closed connection, bailing
 * readwrite_data(handle=0x55ffcbd58968) -> 0
 * Curl_readwrite(handle=0x55ffcbd58968) -> 0
 * STATE: PERFORMING => DONE handle 0x55ffcbd58968; line 2429 (connection #0)
 * multi_done: status: 0 prem: 0 done: 0
 * Curl_cfilter_detach(handle=0x55ffcbd58968, connection=0, index=0)
 * Connection #0 to host 127.0.0.1 left intact
 * Expire cleared (transfer 0x55ffcbd58968)
=== End of file http_verify.log
=== Start of file http_verify.out
 WE ROOLZ: 288905
=== End of file http_verify.out
=== Start of file server.response
 HTTP/1.1 200 OK
 Content-Length: 18
 WE ROOLZ: 288905
=== End of file server.response
=== Start of file valgrind1
 valgrind:  Fatal error at startup: a function redirection
 valgrind:  which is mandatory for this platform-tool combination
 valgrind:  cannot be set up.  Details of the redirection are:
 valgrind:  
 valgrind:  A must-be-redirected function
 valgrind:  whose name matches the pattern:      strlen
 valgrind:  in an object with soname matching:   ld-linux-x86-64.so.2
 valgrind:  was not found whilst processing
 valgrind:  symbols from the object with soname: ld-linux-x86-64.so.2
 valgrind:  
 valgrind:  Possible fixes: (1, short term): install glibc's debuginfo
 valgrind:  package on this machine.  (2, longer term): ask the packagers
 valgrind:  for your Linux distribution to please in future ship a non-
 valgrind:  stripped ld.so (or whatever the dynamic linker .so is called)
 valgrind:  that exports the above-named function using the standard
 valgrind:  calling conventions for this platform.  The package you need
 valgrind:  to install for fix (1) is called
 valgrind:  
 valgrind:    On Debian, Ubuntu:                 libc6-dbg
 valgrind:    On SuSE, openSuSE, Fedora, RHEL:   glibc-debuginfo
 valgrind:  
 valgrind:  Note that if you are debugging a 32 bit process on a
 valgrind:  64 bit system, you will need a corresponding 32 bit debuginfo
 valgrind:  package (e.g. libc6-dbg:i386).
 valgrind:  
 valgrind:  Cannot continue -- exiting now.  Sorry.
=== End of file valgrind1

 - abort tests
* kill pid for http => 288905
RUN: Process with pid 288905 signalled to die
RUN: Process with pid 288905 forced to die with SIGKILL
TESTDONE: 1 tests were considered during 1 seconds.
TESTDONE: 0 tests out of 1 reported OK: 0%

TESTFAIL: These test cases failed: 1 
```

Do note, i was "shadow building" before. So `mkdir build` (in the source tree) and calling `../configure ...`. In that logic a `./runtests.pl -d -v -p 1` doesn't work. `runtests.pl` isn't in the build folder. This is something you might want to consider looking into to improve the build process. It's of no issue for this whole thread though. I did an in-source build which makes the command run.

</details>

<details>
<summary><b>中文翻译</b></summary>

非常感谢你的帮助@bagder:)

> ./runtests.pl -d -v -p 1

````
❯ ./runtests.pl -d -v -p 1
CMD (256): valgrind >/dev/null 2>&1
CMD (0): valgrind --帮助 2>&1 | grep -- --tool > /dev/null 2>&1
CMD (0): ../src/curl --version 1>log/curlverout.log 2>log/curlvererr.log
*********系统特点******** 
* 卷曲 7.87.0-DEV (x86_64-pc-linux-gnu) 
* libcurl/7.87.0-DEV OpenSSL/3.0.7 zlib/1.2.13 brotli/1.0.9 zstd/1.5.2 libidn2/2.3.4 libpsl/0.21.1 (+libidn2/2.3.4) nghttp2/1.50.0 librtmp/2.3
* 功能： alt-svc AsynchDNS brotli 调试 HSTS HTTP2 HTTPS 代理 IDN IPv6 Largefile libz NTLM NTLM_WB PSL SSL 线程安全 TLS-SRP TrackMemory UnixSockets zstd
* 禁用： 
* 主办方：mobilemars
* 系统：Linux mobilemars 6.0.8-zen1-1-zen #1 ZEN SMP PREEMPT_DYNAMIC 2022 年 11 月 10 日星期四 21:14:22 +0000 x86_64 GNU/Linux
* 操作系统：Linux
*
*** 使用线程解析器时禁用内存跟踪
*
* 服务器：HTTP-IPv6 HTTP-unix FTP-IPv6 
* 环境：Valgrind 
* 种子：233425
* Unix 套接字路径：
* HTTP-Unix:http288885.sock
* Socks-Unix:/home/mark/GitProjects/curl/tests/socks288885.sock
********************************************** 
已禁用：测试 323
已禁用：测试 594
已禁用：测试 836
已禁用：测试 882
禁用：测试 938
已禁用：测试 1182
已禁用：测试 1184
已禁用：测试 1209
已禁用：测试 1211
已禁用：测试 1307
已禁用：测试 1316
禁用：测试 1510
已禁用：测试 1512
已禁用：测试 1801
已禁用：测试 2086
已禁用：测试 2043
开始新的：perl -I。 ./httpserver.pl --verbose --pidfile ".http_server.pid" --logfile "log/http_server.log" --portfile .http_server.port --ipv4 --port 0 --srcdir "./data/.."
运行： server/sws --pidfile ".http_server.pid" --logfile "log/http_server.log" --portfile ".http_server.port" --ipv4 --port 0 --srcdir "./data/.."
运行：../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:40791/verifiedserver" 2>log/http_verify.log
CMD (0): ../src/curl --max-time 13 --output log/http_verify.out --silent --verbose --globoff "http://127.0.0.1:40791/verifiedserver" 2>log/http_verify.log
RUN：HTTP 服务器位于 PID 288905 端口 40791
* pid http => 288905 288905
测试 0001...[HTTP GET]
/usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >日志/stdout1 2>日志/stderr1
CMD（256）：/usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >log/stdout1 2>log/stderr1

 1：协议失败！
 文件 log/server.input 中根本没有任何内容。
 服务器故障？完全卷曲失败？返回：1
== 测试 1 后日志/目录中的文件内容
=== 文件commands.log 的开头
 /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >日志/stdout1 2>日志/stderr1
=== 命令.log 文件结尾
=== 文件 ftpserver.cmd 的开头
 测试编号 1
=== 文件结尾 ftpserver.cmd
=== 文件 http_server.log 的开头
 16:07:25.391749 在端口 40791 上运行 HTTP IPv4 版本
 16:07:25.391836 将 pid 288905 写入 .http_server.pid
 16:07:25.391854 将端口 40791 写入 .http_server.port
 16:07:26.394239 ====> 客户端连接
 16:07:26.394278 接受连接 3 返回 4
 16:07:26.394302accept_connection 3返回0
 16:07:26.394333 读取 97 字节
 16:07:26.394350 处理 97 字节请求
 16:07:26.394380 收到请求：GET /verifiedserver HTTP/1.1
 16:07:26.394397 收到“我们是否友好”的问题
 16:07:26.394429 将请求（97 字节）输入写入 log/server.input
 16:07:26.394464 将自己视为朋友
 16:07:26.394564 响应已发送（57 字节）并写入 log/server.response
 16:07:26.394582 收到特殊请求，无持久性
 16:07:26.394597 ====> 客户端断开连接 0
=== http_server.log 文件结尾
=== 文件 http_verify.log 的开头
 *状态：初始化=>连接句柄0x55ffcbd58968； 1824 行（连接#-5000）
 * 添加了连接 0。缓存现在包含 1 个成员
 * Curl_cfilter_setup(conn #0, 索引=0)
 * Curl_cfilter_add(conn=0, 索引=0, 过滤器=SOCKET)
 * socket_cf_setup(句柄

</details>


#### HQ-148 — @bagder [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318789059

<details open>
<summary><b>英文原文</b></summary>

So it is a problem with your valgrind. [Lots of other arch users](https://bbs.archlinux.org/viewtopic.php?id=276422) seem to have experienced it as well.

</details>

<details>
<summary><b>中文翻译</b></summary>

所以这是你的valgrind的问题。 [很多其他 arch 用户](https://bbs.archlinux.org/viewtopic.php?id=276422) 似乎也经历过。

</details>


#### HQ-149 — @bagder [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318795806

<details open>
<summary><b>英文原文</b></summary>

> This is something you might want to consider looking into to improve the build process

Improve how? It works, doesn't it?

</details>

<details>
<summary><b>中文翻译</b></summary>

> 这是您可能需要考虑改进构建过程的事情

怎么改善？它有效，不是吗？

</details>


#### HQ-150 — @markg85 [Performance]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318799728

<details open>
<summary><b>英文原文</b></summary>

> So it is a problem with your valgrind. [Lots of other arch users](https://bbs.archlinux.org/viewtopic.php?id=276422) seem to have experienced it as well.

I thought so too. But that doesn't seem to be the case.
I've verified that valgrind can get debug symbols just fine.
See [this post](https://github.com/curl/curl/pull/8805#issuecomment-1318364145) from a couple hours ago where i explained that.

And to re-verify.
`valgrind -v /usr/bin/gzip` outputs:
```
==290003== Memcheck, a memory error detector
==290003== Copyright (C) 2002-2022, and GNU GPL'd, by Julian Seward et al.
==290003== Using Valgrind-3.19.0-8d3c8034b8-20220411 and LibVEX; rerun with -h for copyright info
==290003== Command: /usr/bin/gzip
==290003== 
--290003-- Valgrind options:
--290003--    -v
--290003-- Contents of /proc/version:
--290003--   Linux version 6.0.8-zen1-1-zen (linux-zen@archlinux) (gcc (GCC) 12.2.0, GNU ld (GNU Binutils) 2.39.0) #1 ZEN SMP PREEMPT_DYNAMIC Thu, 10 Nov 2022 21:14:22 +0000
--290003-- 
--290003-- Arch and hwcaps: AMD64, LittleEndian, amd64-cx16-lzcnt-rdtscp-sse3-ssse3-avx-avx2-bmi-f16c-rdrand-rdseed
--290003-- Page sizes: currently 4096, max supported 4096
--290003-- Valgrind library directory: /usr/lib/valgrind
--290003-- Reading syms from /usr/bin/gzip
==290003== Downloading debug info for /usr/bin/gzip...
==290003== Server query failed: No such file or directory
--290003--    object doesn't have a symbol table
--290003-- Reading syms from /usr/lib/ld-linux-x86-64.so.2
==290003== Downloading debug info for /usr/lib/ld-linux-x86-64.so.2...
--290003--   Considering /home/mark/.cache/debuginfod_client/22bd7a2c03d8cfc05ef7092bfae5932223189bc1/debuginfo ..
--290003--   .. CRC is valid
==290003== Successfully downloaded debug file for /usr/lib/ld-linux-x86-64.so.2
--290003-- Reading syms from /usr/lib/valgrind/memcheck-amd64-linux
==290003== Downloading debug info for /usr/lib/valgrind/memcheck-amd64-linux...
==290003== Server query failed: No such file or directory
--290003--    object doesn't have a symbol table
--290003--    object doesn't have a dynamic symbol table
--290003-- Scheduler: using generic scheduler lock implementation.
--290003-- Reading suppressions file: /usr/lib/valgrind/default.supp
==290003== embedded gdbserver: reading from /tmp/vgdb-pipe-from-vgdb-to-290003-by-mark-on-???
==290003== embedded gdbserver: writing to   /tmp/vgdb-pipe-to-vgdb-from-290003-by-mark-on-???
==290003== embedded gdbserver: shared mem   /tmp/vgdb-pipe-shared-mem-vgdb-290003-by-mark-on-???
==290003== 
==290003== TO CONTROL THIS PROCESS USING vgdb (which you probably
==290003== don't want to do, unless you know exactly what you're doing,
==290003== or are doing some strange experiment):
==290003==   /usr/lib/valgrind/../../bin/vgdb --pid=290003 ...command...
==290003== 
==290003== TO DEBUG THIS PROCESS USING GDB: start GDB like this
==290003==   /path/to/gdb /usr/bin/gzip
==290003== and then give GDB the following command
==290003==   target remote | /usr/lib/valgrind/../../bin/vgdb --pid=290003
==290003== --pid is optional if only one valgrind process is running
==290003== 
--290003-- REDIR: 0x40248f0 (ld-linux-x86-64.so.2:strlen) redirected to 0x580bd382 (???)
--290003-- REDIR: 0x40230a0 (ld-linux-x86-64.so.2:index) redirected to 0x580bd39c (???)
--290003-- Reading syms from /usr/lib/valgrind/vgpreload_core-amd64-linux.so
==290003== Downloading debug info for /usr/lib/valgrind/vgpreload_core-amd64-linux.so...
==290003== Server query failed: No such file or directory
--290003--    object doesn't have a symbol table
--290003-- Reading syms from /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so
==290003== Downloading debug info for /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so...
==290003== Server query failed: No such file or directory
--290003--    object doesn't have a symbol table
==290003== WARNING: new redirection conflicts with existing -- ignoring it
--290003--     old: 0x040248f0 (strlen              ) R-> (0000.0) 0x580bd382 ???
--290003--     new: 0x040248f0 (strlen              ) R-> (2007.0) 0x04847e20 strlen
--290003-- REDIR: 0x40232d0 (ld-linux-x86-64.so.2:strcmp) redirected to 0x4848d40 (strcmp)
--290003-- REDIR: 0x40224f0 (ld-linux-x86-64.so.2:mempcpy) redirected to 0x484c810 (mempcpy)
--290003-- Reading syms from /usr/lib/libc.so.6
==290003== Downloading debug info for /usr/lib/libc.so.6...
--290003--   Considering /home/mark/.cache/debuginfod_client/1e94beb079e278ac4f2c8bce1f53091548ea1584/debuginfo ..
--290003--   .. CRC is valid
==290003== Successfully downloaded debug file for /usr/lib/libc.so.6
==290003== WARNING: new redirection conflicts with existing -- ignoring it
--290003--     old: 0x04920270 (memalign            ) R-> (1011.0) 0x04847070 memalign
--290003--     new: 0x04920270 (memalign            ) R-> (1017.0) 0x04847040 aligned_alloc
==290003== WARNING: new redirection conflicts with existing -- ignoring it
--290003--     old: 0x04920270 (memalign            ) R-> (1011.0) 0x04847070 memalign
--290003--     new: 0x04920270 (memalign            ) R-> (1017.0) 0x04847010 aligned_alloc
--290003-- REDIR: 0x4926110 (libc.so.6:strncasecmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49244d0 (libc.so.6:strchrnul) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49235f0 (libc.so.6:memrchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4922c70 (libc.so.6:memcpy@@GLIBC_2.14) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4937f70 (libc.so.6:wcslen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4939720 (libc.so.6:wcsnlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4926420 (libc.so.6:strnlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49264b0 (libc.so.6:strpbrk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4924560 (libc.so.6:strcmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4923680 (libc.so.6:memset) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4937d80 (libc.so.6:wcschr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4924450 (libc.so.6:index) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49264e0 (libc.so.6:rindex) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4937e10 (libc.so.6:wcscmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49238d0 (libc.so.6:stpncpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49383d0 (libc.so.6:wmemchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49262c0 (libc.so.6:strncmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4923940 (libc.so.6:strcasecmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49257d0 (libc.so.6:strcspn) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4937ea0 (libc.so.6:wcscpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49243d0 (libc.so.6:strcat) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49261b0 (libc.so.6:strncasecmp_l) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4922b70 (libc.so.6:bcmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4925750 (libc.so.6:strcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49239e0 (libc.so.6:strcasecmp_l) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4926080 (libc.so.6:strlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4926360 (libc.so.6:strncpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4923850 (libc.so.6:stpcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49233b0 (libc.so.6:memmove) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
==290003== Preferring higher priority redirection:
--290003--     old: 0x049dc840 (__memcpy_avx_unalign) R-> (2018.0) 0x0484a040 __memcpy_avx_unaligned_erms
--290003--     new: 0x049dc840 (__memcpy_avx_unalign) R-> (2018.1) 0x0484b910 memmove
--290003-- REDIR: 0x4922ae0 (libc.so.6:memchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49266a0 (libc.so.6:strspn) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x49234d0 (libc.so.6:mempcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x4923780 (libc.so.6:rawmemchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x499e7a0 (libc.so.6:__memmove_chk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290003-- REDIR: 0x499e680 (libc.so.6:__memcpy_chk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
==290003== WARNING: new redirection conflicts with existing -- ignoring it
--290003--     old: 0x049dc810 (__memcpy_chk_avx_una) R-> (2024.0) 0x0484c290 __memmove_chk
--290003--     new: 0x049dc810 (__memcpy_chk_avx_una) R-> (2030.0) 0x0484c910 __memcpy_chk
--290003-- REDIR: 0x49e2930 (libc.so.6:__strrchr_avx2) redirected to 0x4847800 (rindex)
--290003-- REDIR: 0x49dffe0 (libc.so.6:__strlen_avx2) redirected to 0x4847d00 (strlen)
--290003-- REDIR: 0x49df500 (libc.so.6:__strchrnul_avx2) redirected to 0x484c300 (strchrnul)
--290003-- REDIR: 0x49dc840 (libc.so.6:__memcpy_avx_unaligned_erms) redirected to 0x484b910 (memmove)
gzip: compressed data not written to a terminal. Use -f to force compression.
For help, type: gzip -h
--290003-- REDIR: 0x491fb30 (libc.so.6:free) redirected to 0x4844200 (free)
==290003== 
==290003== HEAP SUMMARY:
==290003==     in use at exit: 0 bytes in 0 blocks
==290003==   total heap usage: 0 allocs, 0 frees, 0 bytes allocated
==290003== 
==290003== All heap blocks were freed -- no leaks are possible
==290003== 
==290003== ERROR SUMMARY: 0 errors from 0 contexts (suppressed: 0 from 0)
```

or with `curl`
```
❯ valgrind -v /usr/bin/curl
==290141== Memcheck, a memory error detector
==290141== Copyright (C) 2002-2022, and GNU GPL'd, by Julian Seward et al.
==290141== Using Valgrind-3.19.0-8d3c8034b8-20220411 and LibVEX; rerun with -h for copyright info
==290141== Command: /usr/bin/curl
==290141== 
--290141-- Valgrind options:
--290141--    -v
--290141-- Contents of /proc/version:
--290141--   Linux version 6.0.8-zen1-1-zen (linux-zen@archlinux) (gcc (GCC) 12.2.0, GNU ld (GNU Binutils) 2.39.0) #1 ZEN SMP PREEMPT_DYNAMIC Thu, 10 Nov 2022 21:14:22 +0000
--290141-- 
--290141-- Arch and hwcaps: AMD64, LittleEndian, amd64-cx16-lzcnt-rdtscp-sse3-ssse3-avx-avx2-bmi-f16c-rdrand-rdseed
--290141-- Page sizes: currently 4096, max supported 4096
--290141-- Valgrind library directory: /usr/lib/valgrind
--290141-- Reading syms from /usr/bin/curl
==290141== Downloading debug info for /usr/bin/curl...
--290141--   Considering /home/mark/.cache/debuginfod_client/d411b51b51f20abcb3a6fbe321651db4e8c528fe/debuginfo ..
--290141--   .. CRC is valid
==290141== Successfully downloaded debug file for /usr/bin/curl
--290141-- Warning: cross-CU LIMITATION: some inlined fn names
--290141-- might be shown as UnknownInlinedFun
--290141-- Reading syms from /usr/lib/ld-linux-x86-64.so.2
==290141== Downloading debug info for /usr/lib/ld-linux-x86-64.so.2...
--290141--   Considering /home/mark/.cache/debuginfod_client/22bd7a2c03d8cfc05ef7092bfae5932223189bc1/debuginfo ..
--290141--   .. CRC is valid
==290141== Successfully downloaded debug file for /usr/lib/ld-linux-x86-64.so.2
--290141-- Reading syms from /usr/lib/valgrind/memcheck-amd64-linux
==290141== Downloading debug info for /usr/lib/valgrind/memcheck-amd64-linux...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141--    object doesn't have a dynamic symbol table
--290141-- Scheduler: using generic scheduler lock implementation.
--290141-- Reading suppressions file: /usr/lib/valgrind/default.supp
==290141== embedded gdbserver: reading from /tmp/vgdb-pipe-from-vgdb-to-290141-by-mark-on-???
==290141== embedded gdbserver: writing to   /tmp/vgdb-pipe-to-vgdb-from-290141-by-mark-on-???
==290141== embedded gdbserver: shared mem   /tmp/vgdb-pipe-shared-mem-vgdb-290141-by-mark-on-???
==290141== 
==290141== TO CONTROL THIS PROCESS USING vgdb (which you probably
==290141== don't want to do, unless you know exactly what you're doing,
==290141== or are doing some strange experiment):
==290141==   /usr/lib/valgrind/../../bin/vgdb --pid=290141 ...command...
==290141== 
==290141== TO DEBUG THIS PROCESS USING GDB: start GDB like this
==290141==   /path/to/gdb /usr/bin/curl
==290141== and then give GDB the following command
==290141==   target remote | /usr/lib/valgrind/../../bin/vgdb --pid=290141
==290141== --pid is optional if only one valgrind process is running
==290141== 
--290141-- REDIR: 0x40248f0 (ld-linux-x86-64.so.2:strlen) redirected to 0x580bd382 (???)
--290141-- REDIR: 0x40230a0 (ld-linux-x86-64.so.2:index) redirected to 0x580bd39c (???)
--290141-- Reading syms from /usr/lib/valgrind/vgpreload_core-amd64-linux.so
==290141== Downloading debug info for /usr/lib/valgrind/vgpreload_core-amd64-linux.so...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so
==290141== Downloading debug info for /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
==290141== WARNING: new redirection conflicts with existing -- ignoring it
--290141--     old: 0x040248f0 (strlen              ) R-> (0000.0) 0x580bd382 ???
--290141--     new: 0x040248f0 (strlen              ) R-> (2007.0) 0x04847e20 strlen
--290141-- REDIR: 0x40232d0 (ld-linux-x86-64.so.2:strcmp) redirected to 0x4848d40 (strcmp)
--290141-- REDIR: 0x40224f0 (ld-linux-x86-64.so.2:mempcpy) redirected to 0x484c810 (mempcpy)
--290141-- Reading syms from /usr/lib/libcurl.so.4.8.0
==290141== Downloading debug info for /usr/lib/libcurl.so.4.8.0...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libc.so.6
==290141== Downloading debug info for /usr/lib/libc.so.6...
--290141--   Considering /home/mark/.cache/debuginfod_client/1e94beb079e278ac4f2c8bce1f53091548ea1584/debuginfo ..
--290141--   .. CRC is valid
==290141== Successfully downloaded debug file for /usr/lib/libc.so.6
==290141== WARNING: new redirection conflicts with existing -- ignoring it
--290141--     old: 0x049c8270 (memalign            ) R-> (1011.0) 0x04847070 memalign
--290141--     new: 0x049c8270 (memalign            ) R-> (1017.0) 0x04847040 aligned_alloc
==290141== WARNING: new redirection conflicts with existing -- ignoring it
--290141--     old: 0x049c8270 (memalign            ) R-> (1011.0) 0x04847070 memalign
--290141--     new: 0x049c8270 (memalign            ) R-> (1017.0) 0x04847010 aligned_alloc
--290141-- Reading syms from /usr/lib/libnghttp2.so.14.24.0
==290141== Downloading debug info for /usr/lib/libnghttp2.so.14.24.0...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libidn2.so.0.3.8
==290141== Downloading debug info for /usr/lib/libidn2.so.0.3.8...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libssh2.so.1.0.1
==290141== Downloading debug info for /usr/lib/libssh2.so.1.0.1...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libpsl.so.5.3.3
==290141== Downloading debug info for /usr/lib/libpsl.so.5.3.3...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libssl.so.3
==290141== Downloading debug info for /usr/lib/libssl.so.3...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libcrypto.so.3
==290141== Downloading debug info for /usr/lib/libcrypto.so.3...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libgssapi_krb5.so.2.2
==290141== Downloading debug info for /usr/lib/libgssapi_krb5.so.2.2...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libzstd.so.1.5.2
==290141== Downloading debug info for /usr/lib/libzstd.so.1.5.2...
--290141--   Considering /home/mark/.cache/debuginfod_client/ab54c2881f53ab314e134f3e08c76d504376dd5d/debuginfo ..
--290141--   .. CRC is valid
==290141== Successfully downloaded debug file for /usr/lib/libzstd.so.1.5.2
--290141-- Reading syms from /usr/lib/libbrotlidec.so.1.0.9
==290141== Downloading debug info for /usr/lib/libbrotlidec.so.1.0.9...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libz.so.1.2.13
==290141== Downloading debug info for /usr/lib/libz.so.1.2.13...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libunistring.so.5.0.0
==290141== Downloading debug info for /usr/lib/libunistring.so.5.0.0...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libkrb5.so.3.3
==290141== Downloading debug info for /usr/lib/libkrb5.so.3.3...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libk5crypto.so.3.1
==290141== Downloading debug info for /usr/lib/libk5crypto.so.3.1...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libcom_err.so.2.1
==290141== Downloading debug info for /usr/lib/libcom_err.so.2.1...
--290141--   Considering /home/mark/.cache/debuginfod_client/3360a28740ffbbd5a5c0c21d09072445908707e5/debuginfo ..
--290141--   .. CRC is valid
==290141== Successfully downloaded debug file for /usr/lib/libcom_err.so.2.1
--290141-- Reading syms from /usr/lib/libkrb5support.so.0.1
==290141== Downloading debug info for /usr/lib/libkrb5support.so.0.1...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libkeyutils.so.1.10
==290141== Downloading debug info for /usr/lib/libkeyutils.so.1.10...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- Reading syms from /usr/lib/libresolv.so.2
==290141== Downloading debug info for /usr/lib/libresolv.so.2...
--290141--   Considering /home/mark/.cache/debuginfod_client/2e70cfe9f2972fb13487eeefcb10e4afafed6157/debuginfo ..
--290141--   .. CRC is valid
==290141== Successfully downloaded debug file for /usr/lib/libresolv.so.2
--290141-- Reading syms from /usr/lib/libbrotlicommon.so.1.0.9
==290141== Downloading debug info for /usr/lib/libbrotlicommon.so.1.0.9...
==290141== Server query failed: No such file or directory
--290141--    object doesn't have a symbol table
--290141-- REDIR: 0x49ce110 (libc.so.6:strncasecmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cc4d0 (libc.so.6:strchrnul) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb5f0 (libc.so.6:memrchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cac70 (libc.so.6:memcpy@@GLIBC_2.14) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49dff70 (libc.so.6:wcslen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49e1720 (libc.so.6:wcsnlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce420 (libc.so.6:strnlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce4b0 (libc.so.6:strpbrk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cc560 (libc.so.6:strcmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb680 (libc.so.6:memset) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49dfd80 (libc.so.6:wcschr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cc450 (libc.so.6:index) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce4e0 (libc.so.6:rindex) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49dfe10 (libc.so.6:wcscmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb8d0 (libc.so.6:stpncpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49e03d0 (libc.so.6:wmemchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce2c0 (libc.so.6:strncmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb940 (libc.so.6:strcasecmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cd7d0 (libc.so.6:strcspn) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49dfea0 (libc.so.6:wcscpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cc3d0 (libc.so.6:strcat) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce1b0 (libc.so.6:strncasecmp_l) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cab70 (libc.so.6:bcmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cd750 (libc.so.6:strcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb9e0 (libc.so.6:strcasecmp_l) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce080 (libc.so.6:strlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce360 (libc.so.6:strncpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb850 (libc.so.6:stpcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb3b0 (libc.so.6:memmove) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
==290141== Preferring higher priority redirection:
--290141--     old: 0x04a84840 (__memcpy_avx_unalign) R-> (2018.0) 0x0484a040 __memcpy_avx_unaligned_erms
--290141--     new: 0x04a84840 (__memcpy_avx_unalign) R-> (2018.1) 0x0484b910 memmove
--290141-- REDIR: 0x49caae0 (libc.so.6:memchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce6a0 (libc.so.6:strspn) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb4d0 (libc.so.6:mempcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cb780 (libc.so.6:rawmemchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x4a46680 (libc.so.6:__memcpy_chk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49cee50 (libc.so.6:strstr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x49ce250 (libc.so.6:strncat) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290141-- REDIR: 0x4a467a0 (libc.so.6:__memmove_chk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
==290141== WARNING: new redirection conflicts with existing -- ignoring it
--290141--     old: 0x04a84810 (__memcpy_chk_avx_una) R-> (2030.0) 0x0484c910 __memcpy_chk
--290141--     new: 0x04a84810 (__memcpy_chk_avx_una) R-> (2024.0) 0x0484c290 __memmove_chk
--290141-- REDIR: 0x4a8a930 (libc.so.6:__strrchr_avx2) redirected to 0x4847800 (rindex)
--290141-- REDIR: 0x4a87fe0 (libc.so.6:__strlen_avx2) redirected to 0x4847d00 (strlen)
--290141-- REDIR: 0x49c7590 (libc.so.6:malloc) redirected to 0x4841810 (malloc)
--290141-- REDIR: 0x4a85240 (libc.so.6:__memset_avx2_unaligned_erms) redirected to 0x484b810 (memset)
--290141-- REDIR: 0x49c7b30 (libc.so.6:free) redirected to 0x4844200 (free)
--290141-- REDIR: 0x49c7d70 (libc.so.6:realloc) redirected to 0x4846c40 (realloc)
--290141-- REDIR: 0x4a872c0 (libc.so.6:__strchr_avx2) redirected to 0x48479e0 (index)
--290141-- REDIR: 0x4a84840 (libc.so.6:__memcpy_avx_unaligned_erms) redirected to 0x484b910 (memmove)
--290141-- REDIR: 0x4a87c50 (libc.so.6:__strcpy_avx2) redirected to 0x4847e50 (strcpy)
--290141-- REDIR: 0x4a83e40 (libc.so.6:__memchr_avx2) redirected to 0x4848dc0 (memchr)
--290141-- REDIR: 0x4a896b0 (libc.so.6:__strncmp_avx2) redirected to 0x4848450 (strncmp)
--290141-- REDIR: 0x4a876f0 (libc.so.6:__strcmp_avx2) redirected to 0x4848c40 (strcmp)
--290141-- REDIR: 0x4a87500 (libc.so.6:__strchrnul_avx2) redirected to 0x484c300 (strchrnul)
--290141-- REDIR: 0x4a84800 (libc.so.6:__mempcpy_avx_unaligned_erms) redirected to 0x484c410 (mempcpy)
--290141-- REDIR: 0x4a854f0 (libc.so.6:__stpcpy_avx2) redirected to 0x484b1a0 (stpcpy)
--290141-- REDIR: 0x4a88160 (libc.so.6:__strncasecmp_avx2) redirected to 0x48486b0 (strncasecmp)
curl: try 'curl --help' for more information
==290141== 
==290141== HEAP SUMMARY:
==290141==     in use at exit: 0 bytes in 0 blocks
==290141==   total heap usage: 3,052 allocs, 3,052 frees, 127,315 bytes allocated
==290141== 
==290141== All heap blocks were freed -- no leaks are possible
==290141== 
==290141== ERROR SUMMARY: 0 errors from 0 contexts (suppressed: 0 from 0)
```

Or with the just build curl version:
```
==290269== Memcheck, a memory error detector
==290269== Copyright (C) 2002-2022, and GNU GPL'd, by Julian Seward et al.
==290269== Using Valgrind-3.19.0-8d3c8034b8-20220411 and LibVEX; rerun with -h for copyright info
==290269== Command: ./curl
==290269== 
--290269-- Valgrind options:
--290269--    -v
--290269-- Contents of /proc/version:
--290269--   Linux version 6.0.8-zen1-1-zen (linux-zen@archlinux) (gcc (GCC) 12.2.0, GNU ld (GNU Binutils) 2.39.0) #1 ZEN SMP PREEMPT_DYNAMIC Thu, 10 Nov 2022 21:14:22 +0000
--290269-- 
--290269-- Arch and hwcaps: AMD64, LittleEndian, amd64-cx16-lzcnt-rdtscp-sse3-ssse3-avx-avx2-bmi-f16c-rdrand-rdseed
--290269-- Page sizes: currently 4096, max supported 4096
--290269-- Valgrind library directory: /usr/lib/valgrind
--290269-- Reading syms from /home/mark/GitProjects/curl/src/curl
--290269-- Reading syms from /usr/lib/ld-linux-x86-64.so.2
==290269== Downloading debug info for /usr/lib/ld-linux-x86-64.so.2...
--290269--   Considering /home/mark/.cache/debuginfod_client/22bd7a2c03d8cfc05ef7092bfae5932223189bc1/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/ld-linux-x86-64.so.2
--290269-- Reading syms from /usr/lib/valgrind/memcheck-amd64-linux
==290269== Downloading debug info for /usr/lib/valgrind/memcheck-amd64-linux...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269--    object doesn't have a dynamic symbol table
--290269-- Scheduler: using generic scheduler lock implementation.
--290269-- Reading suppressions file: /usr/lib/valgrind/default.supp
==290269== embedded gdbserver: reading from /tmp/vgdb-pipe-from-vgdb-to-290269-by-mark-on-???
==290269== embedded gdbserver: writing to   /tmp/vgdb-pipe-to-vgdb-from-290269-by-mark-on-???
==290269== embedded gdbserver: shared mem   /tmp/vgdb-pipe-shared-mem-vgdb-290269-by-mark-on-???
==290269== 
==290269== TO CONTROL THIS PROCESS USING vgdb (which you probably
==290269== don't want to do, unless you know exactly what you're doing,
==290269== or are doing some strange experiment):
==290269==   /usr/lib/valgrind/../../bin/vgdb --pid=290269 ...command...
==290269== 
==290269== TO DEBUG THIS PROCESS USING GDB: start GDB like this
==290269==   /path/to/gdb ./curl
==290269== and then give GDB the following command
==290269==   target remote | /usr/lib/valgrind/../../bin/vgdb --pid=290269
==290269== --pid is optional if only one valgrind process is running
==290269== 
--290269-- REDIR: 0x40248f0 (ld-linux-x86-64.so.2:strlen) redirected to 0x580bd382 (???)
--290269-- REDIR: 0x40230a0 (ld-linux-x86-64.so.2:index) redirected to 0x580bd39c (???)
--290269-- Reading syms from /usr/lib/valgrind/vgpreload_core-amd64-linux.so
==290269== Downloading debug info for /usr/lib/valgrind/vgpreload_core-amd64-linux.so...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so
==290269== Downloading debug info for /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
==290269== WARNING: new redirection conflicts with existing -- ignoring it
--290269--     old: 0x040248f0 (strlen              ) R-> (0000.0) 0x580bd382 ???
--290269--     new: 0x040248f0 (strlen              ) R-> (2007.0) 0x04847e20 strlen
--290269-- REDIR: 0x40232d0 (ld-linux-x86-64.so.2:strcmp) redirected to 0x4848d40 (strcmp)
--290269-- REDIR: 0x40224f0 (ld-linux-x86-64.so.2:mempcpy) redirected to 0x484c810 (mempcpy)
--290269-- Reading syms from /usr/lib/libnghttp2.so.14.24.0
==290269== Downloading debug info for /usr/lib/libnghttp2.so.14.24.0...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libidn2.so.0.3.8
==290269== Downloading debug info for /usr/lib/libidn2.so.0.3.8...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/librtmp.so.1
==290269== Downloading debug info for /usr/lib/librtmp.so.1...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libpsl.so.5.3.3
==290269== Downloading debug info for /usr/lib/libpsl.so.5.3.3...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libssl.so.3
==290269== Downloading debug info for /usr/lib/libssl.so.3...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libcrypto.so.3
==290269== Downloading debug info for /usr/lib/libcrypto.so.3...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libldap.so.2.0.200
==290269== Downloading debug info for /usr/lib/libldap.so.2.0.200...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/liblber.so.2.0.200
==290269== Downloading debug info for /usr/lib/liblber.so.2.0.200...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libzstd.so.1.5.2
==290269== Downloading debug info for /usr/lib/libzstd.so.1.5.2...
--290269--   Considering /home/mark/.cache/debuginfod_client/ab54c2881f53ab314e134f3e08c76d504376dd5d/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libzstd.so.1.5.2
--290269-- Warning: cross-CU LIMITATION: some inlined fn names
--290269-- might be shown as UnknownInlinedFun
--290269-- Reading syms from /usr/lib/libbrotlidec.so.1.0.9
==290269== Downloading debug info for /usr/lib/libbrotlidec.so.1.0.9...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libz.so.1.2.13
==290269== Downloading debug info for /usr/lib/libz.so.1.2.13...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libc.so.6
==290269== Downloading debug info for /usr/lib/libc.so.6...
--290269--   Considering /home/mark/.cache/debuginfod_client/1e94beb079e278ac4f2c8bce1f53091548ea1584/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libc.so.6
==290269== WARNING: new redirection conflicts with existing -- ignoring it
--290269--     old: 0x04fd2270 (memalign            ) R-> (1011.0) 0x04847070 memalign
--290269--     new: 0x04fd2270 (memalign            ) R-> (1017.0) 0x04847040 aligned_alloc
==290269== WARNING: new redirection conflicts with existing -- ignoring it
--290269--     old: 0x04fd2270 (memalign            ) R-> (1011.0) 0x04847070 memalign
--290269--     new: 0x04fd2270 (memalign            ) R-> (1017.0) 0x04847010 aligned_alloc
--290269-- Reading syms from /usr/lib/libunistring.so.5.0.0
==290269== Downloading debug info for /usr/lib/libunistring.so.5.0.0...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libgnutls.so.30.34.2
==290269== Downloading debug info for /usr/lib/libgnutls.so.30.34.2...
--290269--   Considering /home/mark/.cache/debuginfod_client/56c1039cf89f3df0e50b97fa9ce61b26c9c066ce/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libgnutls.so.30.34.2
--290269-- Reading syms from /usr/lib/libhogweed.so.6.6
==290269== Downloading debug info for /usr/lib/libhogweed.so.6.6...
--290269--   Considering /home/mark/.cache/debuginfod_client/5c4a99ad0aabe13bd9b517f92ab339436a2bc1f2/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libhogweed.so.6.6
--290269-- Reading syms from /usr/lib/libnettle.so.8.6
==290269== Downloading debug info for /usr/lib/libnettle.so.8.6...
--290269--   Considering /home/mark/.cache/debuginfod_client/6a26cbe6819abc8c57668f80ca8c8160fd85e29e/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libnettle.so.8.6
--290269-- Reading syms from /usr/lib/libgmp.so.10.4.1
==290269== Downloading debug info for /usr/lib/libgmp.so.10.4.1...
--290269--   Considering /home/mark/.cache/debuginfod_client/26cec2ebe94cc5c4cb99e6988717347222b324fd/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libgmp.so.10.4.1
--290269-- Reading syms from /usr/lib/libsasl2.so.3.0.0
==290269== Downloading debug info for /usr/lib/libsasl2.so.3.0.0...
--290269--   Considering /home/mark/.cache/debuginfod_client/73952de7af055642f9191f25ae3f0448472d2f79/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libsasl2.so.3.0.0
--290269-- Reading syms from /usr/lib/libbrotlicommon.so.1.0.9
==290269== Downloading debug info for /usr/lib/libbrotlicommon.so.1.0.9...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libp11-kit.so.0.3.0
==290269== Downloading debug info for /usr/lib/libp11-kit.so.0.3.0...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libbrotlienc.so.1.0.9
==290269== Downloading debug info for /usr/lib/libbrotlienc.so.1.0.9...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libtasn1.so.6.6.3
==290269== Downloading debug info for /usr/lib/libtasn1.so.6.6.3...
==290269== Server query failed: No such file or directory
--290269--    object doesn't have a symbol table
--290269-- Reading syms from /usr/lib/libffi.so.8.1.2
==290269== Downloading debug info for /usr/lib/libffi.so.8.1.2...
--290269--   Considering /home/mark/.cache/debuginfod_client/5c6b22b6624dd486a0783dfe74fee085b626b573/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libffi.so.8.1.2
--290269-- Reading syms from /usr/lib/libdl.so.2
==290269== Downloading debug info for /usr/lib/libdl.so.2...
--290269--   Considering /home/mark/.cache/debuginfod_client/414d1d630bc04818a150b9c73e4493f3395e8869/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libdl.so.2
--290269-- Reading syms from /usr/lib/libpthread.so.0
==290269== Downloading debug info for /usr/lib/libpthread.so.0...
--290269--   Considering /home/mark/.cache/debuginfod_client/3954d7fd57fa4db438d0ccdd8e2c6f7cc97c2e46/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libpthread.so.0
--290269-- Reading syms from /usr/lib/libm.so.6
==290269== Downloading debug info for /usr/lib/libm.so.6...
--290269--   Considering /home/mark/.cache/debuginfod_client/2c8ff1d29b255da5b7371efd5caf57444d622838/debuginfo ..
--290269--   .. CRC is valid
==290269== Successfully downloaded debug file for /usr/lib/libm.so.6
--290269-- REDIR: 0x4fd8110 (libc.so.6:strncasecmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd64d0 (libc.so.6:strchrnul) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd55f0 (libc.so.6:memrchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd4c70 (libc.so.6:memcpy@@GLIBC_2.14) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fe9f70 (libc.so.6:wcslen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4feb720 (libc.so.6:wcsnlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd8420 (libc.so.6:strnlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd84b0 (libc.so.6:strpbrk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd6560 (libc.so.6:strcmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd5680 (libc.so.6:memset) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fe9d80 (libc.so.6:wcschr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd6450 (libc.so.6:index) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd84e0 (libc.so.6:rindex) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fe9e10 (libc.so.6:wcscmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd58d0 (libc.so.6:stpncpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fea3d0 (libc.so.6:wmemchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd82c0 (libc.so.6:strncmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd5940 (libc.so.6:strcasecmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd77d0 (libc.so.6:strcspn) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fe9ea0 (libc.so.6:wcscpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd63d0 (libc.so.6:strcat) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd81b0 (libc.so.6:strncasecmp_l) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd4b70 (libc.so.6:bcmp) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd7750 (libc.so.6:strcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd59e0 (libc.so.6:strcasecmp_l) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd8080 (libc.so.6:strlen) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd8360 (libc.so.6:strncpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd5850 (libc.so.6:stpcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd53b0 (libc.so.6:memmove) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
==290269== Preferring higher priority redirection:
--290269--     old: 0x0508e840 (__memcpy_avx_unalign) R-> (2018.0) 0x0484a040 __memcpy_avx_unaligned_erms
--290269--     new: 0x0508e840 (__memcpy_avx_unalign) R-> (2018.1) 0x0484b910 memmove
--290269-- REDIR: 0x4fd4ae0 (libc.so.6:memchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd86a0 (libc.so.6:strspn) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd54d0 (libc.so.6:mempcpy) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd5780 (libc.so.6:rawmemchr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd8250 (libc.so.6:strncat) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x5050680 (libc.so.6:__memcpy_chk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x4fd8e50 (libc.so.6:strstr) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
--290269-- REDIR: 0x50507a0 (libc.so.6:__memmove_chk) redirected to 0x48361c0 (_vgnU_ifunc_wrapper)
==290269== WARNING: new redirection conflicts with existing -- ignoring it
--290269--     old: 0x0508e810 (__memcpy_chk_avx_una) R-> (2030.0) 0x0484c910 __memcpy_chk
--290269--     new: 0x0508e810 (__memcpy_chk_avx_una) R-> (2024.0) 0x0484c290 __memmove_chk
==290269== WARNING: new redirection conflicts with existing -- ignoring it
--290269--     old: 0x0508e810 (__memcpy_chk_avx_una) R-> (2030.0) 0x0484c910 __memcpy_chk
--290269--     new: 0x0508e810 (__memcpy_chk_avx_una) R-> (2024.0) 0x0484c290 __memmove_chk
--290269-- REDIR: 0x5094930 (libc.so.6:__strrchr_avx2) redirected to 0x4847800 (rindex)
--290269-- REDIR: 0x5091fe0 (libc.so.6:__strlen_avx2) redirected to 0x4847d00 (strlen)
--290269-- REDIR: 0x50936b0 (libc.so.6:__strncmp_avx2) redirected to 0x4848450 (strncmp)
--290269-- REDIR: 0x50912c0 (libc.so.6:__strchr_avx2) redirected to 0x48479e0 (index)
--290269-- REDIR: 0x50916f0 (libc.so.6:__strcmp_avx2) redirected to 0x4848c40 (strcmp)
--290269-- REDIR: 0x4fd1590 (libc.so.6:malloc) redirected to 0x4841810 (malloc)
--290269-- REDIR: 0x508e0e0 (libc.so.6:__memcmp_avx2_movbe) redirected to 0x484b0c0 (bcmp)
--290269-- REDIR: 0x508e840 (libc.so.6:__memcpy_avx_unaligned_erms) redirected to 0x484b910 (memmove)
--290269-- REDIR: 0x4fd2340 (libc.so.6:calloc) redirected to 0x48469c0 (calloc)
--290269-- REDIR: 0x508e810 (libc.so.6:__memcpy_chk_avx_unaligned_erms) redirected to 0x484c910 (__memcpy_chk)
--290269-- REDIR: 0x4fd1b30 (libc.so.6:free) redirected to 0x4844200 (free)
--290269-- REDIR: 0x508f240 (libc.so.6:__memset_avx2_unaligned_erms) redirected to 0x484b810 (memset)
--290269-- REDIR: 0x4fd1d70 (libc.so.6:realloc) redirected to 0x4846c40 (realloc)
--290269-- REDIR: 0x5091c50 (libc.so.6:__strcpy_avx2) redirected to 0x4847e50 (strcpy)
--290269-- REDIR: 0x508de40 (libc.so.6:__memchr_avx2) redirected to 0x4848dc0 (memchr)
--290269-- REDIR: 0x5091500 (libc.so.6:__strchrnul_avx2) redirected to 0x484c300 (strchrnul)
--290269-- REDIR: 0x508e800 (libc.so.6:__mempcpy_avx_unaligned_erms) redirected to 0x484c410 (mempcpy)
--290269-- REDIR: 0x508f4f0 (libc.so.6:__stpcpy_avx2) redirected to 0x484b1a0 (stpcpy)
--290269-- REDIR: 0x5092160 (libc.so.6:__strncasecmp_avx2) redirected to 0x48486b0 (strncasecmp)
curl: try 'curl --help' or 'curl --manual' for more information
==290269== 
==290269== HEAP SUMMARY:
==290269==     in use at exit: 0 bytes in 0 blocks
==290269==   total heap usage: 4,292 allocs, 4,292 frees, 225,948 bytes allocated
==290269== 
==290269== All heap blocks were freed -- no leaks are possible
==290269== 
==290269== ERROR SUMMARY: 0 errors from 0 contexts (suppressed: 0 from 0)
```

This does look very much like valgrind works just fine.
Again, just with the test suite in the mix it breaks.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 所以这是你的 valgrind 的问题。 [很多其他 arch 用户](https://bbs.archlinux.org/viewtopic.php?id=276422) 似乎也经历过。

我也是这么想的。但事实似乎并非如此。
我已经验证 valgrind 可以很好地获取调试符号。
请参阅几个小时前的[这篇文章](https://github.com/curl/curl/pull/8805#issuecomment-1318364145)，我对此进行了解释。

并重新验证。
`valgrind -v /usr/bin/gzip` 输出：
````
==290003== Memcheck，内存错误检测器
==290003== 版权所有 (C) 2002-2022，和 GNU GPL，作者：Julian Seward 等人。
==290003== 使用 Valgrind-3.19.0-8d3c8034b8-20220411 和 LibVEX；使用 -h 重新运行以获取版权信息
==290003== 命令：/usr/bin/gzip
==290003== 
--290003-- Valgrind 选项：
--290003-- -v
--290003-- /proc/version 的内容：
--290003-- Linux 版本 6.0.8-zen1-1-zen (linux-zen@archlinux) (gcc (GCC) 12.2.0, GNU ld (GNU Binutils) 2.39.0) #1 ZEN SMP PREEMPT_DYNAMIC 星期四, 2022 年 11 月 10 日 21:14:22 +0000
--290003-- 
--290003-- Arch 和 hwcaps：AMD64、LittleEndian、amd64-cx16-lzcnt-rdtscp-sse3-ssse3-avx-avx2-bmi-f16c-rdrand-rdseed
--290003-- 页面大小：当前4096，最大支持4096
--290003-- Valgrind库目录：/usr/lib/valgrind
--290003-- 从 /usr/bin/gzip 读取符号
==290003== 正在下载 /usr/bin/gzip 的调试信息...
==290003== 服务器查询失败：没有这样的文件或目录
--290003--对象没有符号表
--290003-- 从 /usr/lib/ld-linux-x86-64.so.2 读取符号
==290003== 正在下载 /usr/lib/ld-linux-x86-64.so.2 的调试信息...
--290003--考虑/home/mark/.cache/debuginfod_client/22bd7a2c03d8cfc05ef7092bfae5932223189bc1/debuginfo ..
--290003-- .. CRC 有效
==290003== 已成功下载 /usr/lib/ld-linux-x86-64.so.2 的调试文件
--290003-- 从 /usr/lib/valgrind/memcheck-amd64-linux 读取符号
==290003== 正在下载 /usr/lib/valgrind/memcheck-amd64-linux 的调试信息...
==290003== 服务器查询失败：没有这样的文件或目录
--290003--对象没有符号表
--290003--对象没有动态符号表
--290003-- 调度程序：使用通用调度程序锁实现。
--290003-- 读取抑制文件：/usr/lib/valgrind/default.supp
==290003==嵌入式gdbserver：从/tmp/vgdb-pipe-from-vgdb-to-290003-by-mark-on-读取
==290003==嵌入式gdbserver：写入/tmp/vgdb-pipe-to-vgdb-from-290003-by-mark-on-???
==290003==嵌入式gdbserver：共享mem /tmp/vgdb-pipe-shared-mem-vgdb-290003-by-mark-on-???
==290003== 
==290003== 使用 vgdb 控制这个过程（你可能
==290003== 不想做，除非你确切地知道你在做什么，
==290003==或者正在做一些奇怪的实验）：
==290003== /usr/lib/valgrind/../../bin/vgdb --pid=290003 ...命令...
==290003== 
==290003== 使用 GDB 调试此过程：像这样启动 GDB
==290003== /path/to/gdb /usr/bin/gzip
==290003== 然后给GDB以下命令
==290003== 目标远程 | /usr/lib/valgrind/../../bin/vgdb --pid=290003
==290003== --pid 是可选的，如果只有一个 valgrind 进程正在运行
==290003== 
--290003-- REDIR: 0x40248f0 (ld-linux-x86-64.so.2:strlen) 重定向到 0x580bd382 (？？？)
--290003-- REDIR: 0x40230a0 (ld-linux-x86-64.so.2:index) 重定向到 0x580bd39c (？？？)
--290003-- 从 /usr/lib/valgrind/vgpreload_core-amd64-linux.so 读取符号
==290003== 正在下载 /usr/lib/valgrind/vgpreload_core-amd64-linux.so 的调试信息...
==290003== 服务器查询失败：没有这样的文件或目录
--290003--对象没有符号表
--290003-- 从 /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so 读取符号
==290003== 正在下载 /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so 的调试信息...
==290003== 服务器查询失败：没有这样的文件或目录
--290003--对象没有符号表
==290003== 警告：新的重定向与现有的重定向冲突 - 忽略它
--290003-- 旧：0x040248f0 (strlen) R-> (0000.0) 0x580bd382 ???
--290003-- 新: 0x040248f0 (strlen) R-> (2007.0) 0x04847e20 strlen
--290003-- REDIR: 0x40232d0 (ld-linux-x86-64.so.2:strcmp) 重定向到 0x4848d40 (strcmp)
--290003-- REDIR: 0x40224f0 (ld-linux-x86-64.so.2:mempcpy) 重定向到 0x484c810 (mempcpy)
--290003-- 从 /usr/lib/libc.so.6 读取符号
==290003== 正在下载 /usr/lib/libc.so.6 的调试信息...
--290003-- 考虑/home/mark/.cache/debugin

</details>


#### HQ-151 — @bagder [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318807623

<details open>
<summary><b>英文原文</b></summary>

If it works, then how do you explain the huge error blob it shows when you run the curl test suite? It's hardly something curl adds in there.

Maybe it helps if you try running the exact command line used there, maybe just edited to use a URL that works outside of the tests:

 /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out  --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >log/stdout1 2>log/stderr1

</details>

<details>
<summary><b>中文翻译</b></summary>

如果它有效，那么您如何解释运行curl测试套件时显示的巨大错误斑点？这几乎不是curl 添加的东西。

如果您尝试运行那里使用的确切命令行，可能会有所帮助，也许只是编辑为使用在测试之外工作的 URL：

 /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >日志/stdout1 2>日志/stderr1

</details>


#### HQ-152 — @markg85 [Performance]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318874410

<details open>
<summary><b>英文原文</b></summary>

> If it works, then how do you explain the huge error blob it shows when you run the curl test suite? It's hardly something curl adds in there.

No clue.

> /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >log/stdout1 2>log/stderr1

No error it seems. Not in `log/valgrind1`.
Only `log/trace1` contains something (understandable)
```
17:11:51.554477 == Info: STATE: INIT => CONNECT handle 0x59dc678; line 1824 (connection #-5000)
17:11:51.600793 == Info: Added connection 0. The cache now contains 1 members
17:11:51.611091 == Info: Curl_cfilter_setup(conn #0, index=0)
17:11:51.611972 == Info: Curl_cfilter_add(conn=0, index=0, filter=SOCKET)
17:11:51.612929 == Info: socket_cf_setup(handle=0x59dc678, remotehost=127.0.0.1)
17:11:51.614507 == Info: family0 == v4, family1 == v6
17:11:51.621122 == Info:   Trying 127.0.0.1:40791...
17:11:51.624981 == Info: socket_cf_connect(handle=0x59dc678, index=0) -> connecthost() -> 0, done=0
17:11:51.625834 == Info: Curl_cfilter_setup(handle=0x59dc678, cfilter0=[SOCKET]) -> 0
17:11:51.626697 == Info: STATE: CONNECT => CONNECTING handle 0x59dc678; line 1880 (connection #0)
17:11:51.654922 == Info: connect to 127.0.0.1 port 40791 failed: Connection refused
17:11:51.656282 == Info: Curl_closesocket(conn #0, sock=7), fclosesocket=(nil)
17:11:51.659602 == Info: Failed to connect to 127.0.0.1 port 40791 after 61 ms: Couldn't connect to server
17:11:51.660121 == Info: socket_cf_connect(handle=0x59dc678, index=0) -> is_connected() -> 7, done=0
17:11:51.660424 == Info: Curl_cfilter_connect(handle=0x59dc678, index=0, block=0) -> 7, done=0
17:11:51.660896 == Info: multi_done: status: 7 prem: 1 done: 0
17:11:51.664927 == Info: Curl_cfilter_detach(handle=0x59dc678, connection=0, index=0)
17:11:51.668133 == Info: multi_done, not re-using connection=0, forbid=0, close=1, premature=1, stream=0
17:11:51.671296 == Info: The cache now contains 0 members
17:11:51.671901 == Info: Curl_disconnect(conn #0, dead=1)
17:11:51.673061 == Info: Curl_cfilter_attach(handle=0x59dc678, connection=0, index=0)
17:11:51.673500 == Info: Closing connection 0
17:11:51.673959 == Info: Curl_cfilter_close(handle=0x59dc678, index=0)
17:11:51.674454 == Info: Curl_cfilter_detach(handle=0x59dc678, connection=0, index=0)
17:11:51.674842 == Info: Curl_cfilter_destroy(handle=0x59dc678, connection=0, index=0)
17:11:51.675163 == Info: socket_cf_destroy(conn #0, index=0
17:11:51.680649 == Info: Expire cleared (transfer 0x59dc678)
```

</details>

<details>
<summary><b>中文翻译</b></summary>

> 如果它有效，那么您如何解释运行curl 测试套件时显示的巨大错误斑点？这几乎不是curl 添加的东西。

没有任何线索。

> /usr/bin/valgrind --tool=memcheck --quiet --leak-check=yes --suppressions=./valgrind.supp --num-callers=16 --log-file=log/valgrind1 ../src/curl --output log/curl1.out --include --trace-ascii log/trace1 --trace-time http://127.0.0.1:40791/1 >日志/stdout1 2>日志/stderr1

看起来没有错误。不在“log/valgrind1”中。
只有“log/trace1”包含一些内容（可以理解）
````
17:11:51.554477 == 信息：状态：初始化 => 连接句柄 0x59dc678； 1824 行（连接#-5000）
17:11:51.600793 == 信息：已添加连接 0。缓存现在包含 1 个成员
17:11:51.611091 == 信息：Curl_cfilter_setup(conn #0，索引=0)
17：11：51.611972 ==信息：Curl_cfilter_add（conn = 0，索引= 0，过滤器= SOCKET）
17：11：51.612929 ==信息：socket_cf_setup（句柄= 0x59dc678，remotehost = 127.0.0.1）
17:11:51.614507 == 信息：family0 == v4，family1 == v6
17:11:51.621122 == 信息：尝试 127.0.0.1:40791...
17：11：51.624981 ==信息：socket_cf_connect（句柄= 0x59dc678，索引= 0）-> connecthost（）-> 0，完成= 0
17:11:51.625834 == 信息: Curl_cfilter_setup(handle=0x59dc678, cfilter0=[SOCKET]) -> 0
17:11:51.626697 == 信息：状态：连接 => 连接句柄 0x59dc678；第 1880 行（连接 #0）
17:11:51.654922 == 信息：连接到 127.0.0.1 端口 40791 失败：连接被拒绝
17:11:51.656282 == 信息: Curl_closesocket(conn #0, sock=7), fclosesocket=(nil)
17:11:51.659602 == 信息：61 毫秒后无法连接到 127.0.0.1 端口 40791：无法连接到服务器
17：11：51.660121 ==信息：socket_cf_connect（句柄= 0x59dc678，索引= 0）-> is_connected（）-> 7，完成= 0
17：11：51.660424 ==信息：Curl_cfilter_connect（句柄= 0x59dc678，索引= 0，块= 0）-> 7，完成= 0
17:11:51.660896 == 信息: multi_done: 状态: 7 prem: 1 完成: 0
17：11：51.664927 ==信息：Curl_cfilter_detach（句柄= 0x59dc678，连接= 0，索引= 0）
17:11:51.668133 == 信息：multi_done，不重用连接=0，禁止=0，关闭=1，过早=1，流=0
17:11:51.671296 == 信息：缓存现在包含 0 个成员
17:11:51.671901 == 信息: Curl_disconnect(conn #0, dead=1)
17：11：51.673061 ==信息：Curl_cfilter_attach（句柄= 0x59dc678，连接= 0，索引= 0）
17:11:51.673500 == 信息: 关闭连接 0
17:11:51.673959 == 信息：Curl_cfilter_close（句柄=0x59dc678，索引=0）
17：11：51.674454 ==信息：Curl_cfilter_detach（句柄= 0x59dc678，连接= 0，索引= 0）
17：11：51.674842 ==信息：Curl_cfilter_destroy（句柄= 0x59dc678，连接= 0，索引= 0）
17:11:51.675163 == 信息：socket_cf_destroy(conn #0，索引=0
17:11:51.680649 == 信息：过期已清除（传输 0x59dc678）
````

</details>


#### HQ-153 — @jzakrzewski [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318917091

<details open>
<summary><b>英文原文</b></summary>

Reading all of that and the linked arch forum thread - maybe this is your problem?
https://github.com/curl/curl/blob/0fef73ea4ac850304766be42383ed22fa7da6363/tests/runtests.pl#L438

</details>

<details>
<summary><b>中文翻译</b></summary>

阅读所有这些内容以及链接的拱门论坛主题 - 也许这是您的问题？
https://github.com/curl/curl/blob/0fef73ea4ac850304766be42383ed22fa7da6363/tests/runtests.pl#L438

</details>


#### HQ-154 — @markg85 [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318926153

<details open>
<summary><b>英文原文</b></summary>

> Reading all of that and the linked arch forum thread - maybe this is your problem?
> 
> https://github.com/curl/curl/blob/0fef73ea4ac850304766be42383ed22fa7da6363/tests/runtests.pl#L438

Nicely found!!!
Now i'm curious why i haven't had the bright thought of looking at the source of `runtests.pl`.

@bagder ... soo.... ehhh? :)
Not Arch, eh, hehe

</details>

<details>
<summary><b>中文翻译</b></summary>

> 阅读所有内容以及链接的拱门论坛主题 - 也许这是您的问题？
> 
> https://github.com/curl/curl/blob/0fef73ea4ac850304766be42383ed22fa7da6363/tests/runtests.pl#L438

很好找到了！！！
现在我很好奇为什么我没有想到查看“runtests.pl”的来源。

@bagder ... soo .... 呃？ :)
不是Arch，呃，呵呵

</details>


#### HQ-155 — @jzakrzewski [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318936969

<details open>
<summary><b>英文原文</b></summary>

> Now i'm curious why i haven't had the bright thought of looking at the source of `runtests.pl`.

That's a good question.



> Not Arch, eh, hehe

Seems to work virtually anywhere else, so it seems only Arch really needs that.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 现在我很好奇为什么我没有想到查看“runtests.pl”的来源。

这是个好问题。



> 不是Arch，呃，呵呵

似乎几乎在其他任何地方都可以工作，所以似乎只有 Arch 真正需要它。

</details>


#### HQ-156 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1318953534

<details open>
<summary><b>英文原文</b></summary>

> Seems to work virtually anywhere else, so it seems only Arch really needs that.

I'm guessing the other places rely on you installing the debug packages. Ach now relies on downloading them from some repository (the debug info daemon aka DEBUGINFOD along with DEBUGINFOD_URLS)

Removing that variable indeed make valgrind spit out the error.
I do now question how other arch devs run tests before. I'm assuming with valgrind removed given these findings.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 似乎几乎在其他任何地方都可以工作，所以似乎只有 Arch 真正需要它。

我猜其他地方依赖于你安装调试包。 Ach 现在依赖于从某个存储库下载它们（调试信息守护进程又名 DEBUGINFOD 以及 DEBUGINFOD_URLS）

删除该变量确实会使 valgrind 吐出错误。
我现在确实质疑其他架构开发人员之前是如何运行测试的。鉴于这些发现，我假设 valgrind 已被删除。

</details>


#### HQ-157 — @bagder [Performance]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1319323786

<details open>
<summary><b>英文原文</b></summary>

> [Debuginfod](https://sourceware.org/elfutils/Debuginfod.html) is a service providing debug information over an HTTP API.

Yikes, that sounds horribly slow and that's why #8291 undef'ed the variable, merged in 52826d3b791e0436

</details>

<details>
<summary><b>中文翻译</b></summary>

> [Debuginfod](https://sourceware.org/elftils/Debuginfod.html) 是一项通过 HTTP API 提供调试信息的服务。

哎呀，这听起来非常慢，这就是为什么 #8291 取消定义变量，合并到 52826d3b791e0436

</details>


#### HQ-158 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1319852021

<details open>
<summary><b>英文原文</b></summary>

> > [Debuginfod](https://sourceware.org/elfutils/Debuginfod.html) is a service providing debug information over an HTTP API.
> 
> Yikes, that sounds horribly slow and that's why #8291 undef'ed the variable, merged in [52826d3](https://github.com/curl/curl/commit/52826d3b791e0436a2338ed36e38a2f7e1f4e9a6)

Could you revert that change please?
If that being slow is an issue then it probably needs to be looked at in "debuginfod", not in curl.

In my case i can now just remove that one line and **finally** continue.
But a future dev might run into this very same issue and not be as persistent as me and just give up.... ;)

</details>

<details>
<summary><b>中文翻译</b></summary>

>> [Debuginfod](https://sourceware.org/elftils/Debuginfod.html) 是一项通过 HTTP API 提供调试信息的服务。
> 
> 哎呀，这听起来非常慢，这就是为什么 #8291 undef'ed 变量，合并在 [52826d3](https://github.com/curl/curl/commit/52826d3b791e0436a2338ed36e38a2f7e1f4e9a6)

您能恢复该更改吗？
如果速度慢是一个问题，那么可能需要在“debuginfod”中查看，而不是在curl中查看。

就我而言，我现在可以删除这一行并**最终**继续。
但未来的开发人员可能会遇到同样的问题，并且不会像我一样坚持下去，然后放弃......;)

</details>


#### HQ-159 — @bagder [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1319886736

<details open>
<summary><b>英文原文</b></summary>

@monnerat do you remember what triggered you to make #8291 and if so, any thoughts on alternative approaches?

</details>

<details>
<summary><b>中文翻译</b></summary>

@monnerat，你还记得是什么促使你做出#8291吗？如果是的话，对替代方法有什么想法吗？

</details>


#### HQ-160 — @monnerat [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1320045256

<details open>
<summary><b>英文原文</b></summary>

> do you remember what triggered you to make https://github.com/curl/curl/pull/8291

Yes, this was https://curl.se/mail/lib-2022-01/0019.html
The delays introduced were mainly because I have a slow intternet line (~1M/s), and debuginfod data was not yet cached. Most of the time was taken by the first test that had to download the files (with an obvious risk of timeout in the test), but subsequent tests were also slowed.

I don't see alternatives. The environment variable is the only option to enable/disable it. Valgrind should work without debug info.

May be add a runtest.pl option to keep this variable for manual testing ?

</details>

<details>
<summary><b>中文翻译</b></summary>

> 你还记得是什么促使你做出 https://github.com/curl/curl/pull/8291

是的，这是 https://curl.se/mail/lib-2022-01/0019.html
引入的延迟主要是因为我的互联网线路很慢（~1M/s），并且 debuginfod 数据尚未缓存。大部分时间都花在了第一个必须下载文件的测试上（测试中存在明显的超时风险），但后续测试也变慢了。

我没有看到替代方案。环境变量是启用/禁用它的唯一选项。 Valgrind 应该在没有调试信息的情况下工作。

可以添加一个 runtest.pl 选项来保留此变量以进行手动测试吗？

</details>


#### HQ-161 — @monnerat [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1320059986

<details open>
<summary><b>英文原文</b></summary>

If that can help:
debuginfod data is dowloaded using the curl API. Can we be sure in our test context that the libray used for that is the stock library, not the target one ?

</details>

<details>
<summary><b>中文翻译</b></summary>

如果这可以帮助：
debuginfod 数据是使用curl API 下载的。我们能否在测试上下文中确定用于该目的的库是库存库，而不是目标库？

</details>


#### HQ-162 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1320900773

<details open>
<summary><b>英文原文</b></summary>

> If that can help: debuginfod data is dowloaded using the curl API. Can we be sure in our test context that the libray used for that is the stock library, not the target one ?

If that happens, which i seriously doubt, then there's much more wrong.
What you describe "can" happen if you:
- Fiddle with the PATH variable in a way that other tools can see. This on it's own would be wrong.
- Copy the compiled binaries to a central place where the OS finds all binaries (/usr/lib, /usr/bin, ...). Would be very wrong too.

Your concerns, while possible, are hypothetical and just don't easily happen.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 如果这有帮助：使用curl API 下载debuginfod 数据。我们能否在测试上下文中确定用于该目的的库是库存库，而不是目标库？

如果发生这种情况（我对此深表怀疑），那么问题就更大了。
如果您满足以下条件，您所描述的“可能”会发生：
- 以其他工具可以看到的方式修改 PATH 变量。这本身就是错误的。
- 将编译的二进制文件复制到操作系统找到所有二进制文件的中心位置（/usr/lib、/usr/bin、...）。也会大错特错。

您的担忧虽然有可能，但只是假设，而且不会轻易发生。

</details>


#### HQ-163 — @markg85 [Performance]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1325409927

<details open>
<summary><b>英文原文</b></summary>

@bagder I took your test as starting point (nothing changed). I had 3 leaks of which I fixed 2.
Last one is:
```
=== Start of file valgrind722
 ==92369== 30 bytes in 1 blocks are definitely lost in loss record 1 of 1
 ==92369==    at 0x4841888: malloc (in /usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so)
 ==92369==    by 0x151335: curl_dbg_malloc (memdebug.c:146)
 ==92369==    by 0x15157A: curl_dbg_strdup (memdebug.c:200)
 ==92369==    by 0x1429F0: glob_next_url (tool_urlglob.c:606)
 ==92369==    by 0x134997: single_transfer (tool_operate.c:1184)
 ==92369==    by 0x13B924: transfer_per_config (tool_operate.c:2749)
 ==92369==    by 0x13B980: create_transfer (tool_operate.c:2765)
 ==92369==    by 0x13B392: serial_transfers (tool_operate.c:2576)
 ==92369==    by 0x13BA39: run_all_transfers (tool_operate.c:2790)
 ==92369==    by 0x13BDB9: operate (tool_operate.c:2902)
 ==92369==    by 0x131AFA: main (tool_main.c:283)
 ==92369== 
=== End of file valgrind722
```
I'm not sure what's going on there? It doesn't seem to be hitting code i changed. Though it could well be an indirect effect which i don't see yet.

Any idea?

edit.
Scratch that.

Url rewriting allocates new data. Just had to free before rewriting.

</details>

<details>
<summary><b>中文翻译</b></summary>

@bagder我以你的测试为起点（没有改变）。我发现了 3 处泄漏，修复了其中 2 处。
最后一张是：
````
=== 文件开头 valgrind722
 ==92369== 1个块中的30个字节肯定在丢失记录1 of 1中丢失
 ==92369==在0x4841888：malloc（在/usr/lib/valgrind/vgpreload_memcheck-amd64-linux.so中）
 ==92369==由0x151335：curl_dbg_malloc（memdebug.c：146）
 ==92369== 0x15157A：curl_dbg_strdup（memdebug.c：200）
 ==92369== 0x1429F0: glob_next_url (tool_urlglob.c:606)
 ==92369== 0x134997：single_transfer（tool_operate.c：1184）
 ==92369== 0x13B924：transfer_per_config（tool_operate.c：2749）
 ==92369==由0x13B980：create_transfer（tool_operate.c：2765）
 ==92369== 0x13B392：serial_transfers（tool_operate.c：2576）
 ==92369== 0x13BA39：run_all_transfers（tool_operate.c：2790）
 ==92369== by 0x13BDB9：操作（tool_operate.c:2902）
 ==92369== 通过 0x131AFA：主要（tool_main.c：283）
 ==92369== 
=== 文件结尾 valgrind722
````
我不确定那里发生了什么？它似乎没有击中我更改的代码。虽然这很可能是一种间接影响，但我还没有看到。

有什么想法吗？

编辑。
刮掉那个。

URL 重写会分配新数据。只是必须在重写之前释放。

</details>


#### HQ-164 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1325435451

<details open>
<summary><b>英文原文</b></summary>

New question though.
That example test, while no mem leaks anymore, does still fail. How do i make it pass?
```
=== Start of file stderr722
   % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                  Dload  Upload   Total   Spent    Left  Speed
 
   0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
 100     6  100     6    0     0     51      0 --:--:-- --:--:-- --:--:--   109
 100     6  100     6    0     0     49      0 --:--:-- --:--:-- --:--:--   100
=== End of file stderr722
=== Start of file trace722
 18:27:49.904592 == Info: STATE: INIT => CONNECT handle 0x5b21e58; line 1824 (connection #-5000)
 18:27:49.942536 == Info: Added connection 0. The cache now contains 1 members
 18:27:49.951534 == Info: [CONN-0-0] setup, init filter chain
 18:27:49.952307 == Info: [CONN-0-0] cf_add(filter=SOCKET)
 18:27:49.953269 == Info: [CONN-0-0][CF-SOCKET] setup(remotehost=127.0.0.1)
 18:27:49.954720 == Info: family0 == v4, family1 == v6
 18:27:49.960108 == Info:   Trying 127.0.0.1:35639...
 18:27:49.963624 == Info: [CONN-0-0][CF-SOCKET] connect(INIT) -> 0, done=0
 18:27:49.964400 == Info: STATE: CONNECT => CONNECTING handle 0x5b21e58; line 1880 (connection #0)
 18:27:49.973912 == Info: Connected to 127.0.0.1 (127.0.0.1) port 35639 (#0)
 18:27:49.974209 == Info: [CONN-0-0][CF-SOCKET] connect(WAIT) -> 0, done=1
 18:27:49.974438 == Info: [CONN-0-0] connect(block=0)-> 0, done=1
 18:27:49.974709 == Info: STATE: CONNECTING => PROTOCONNECT handle 0x5b21e58; line 1988 (connection #0)
 18:27:49.975569 == Info: [CONN-0-0] connect(block=0)-> 0, done=1
 18:27:49.975918 == Info: STATE: PROTOCONNECT => DO handle 0x5b21e58; line 2014 (connection #0)
 18:27:49.985702 == Info: [CONN-0-0][CF-SOCKET] send(len=93) -> 93, err=0
 18:27:49.986105 => Send header, 93 bytes (0x5d)
 0000: GET /ipfs/hello HTTP/1.1
 001a: Host: 127.0.0.1:35639
 0031: User-Agent: curl/7.87.0-DEV
 004e: Accept: */*
 005b: 
 18:27:49.990232 == Info: STATE: DO => DID handle 0x5b21e58; line 2110 (connection #0)
 18:27:49.990704 == Info: STATE: DID => PERFORMING handle 0x5b21e58; line 2229 (connection #0)
 18:27:49.993643 == Info: [CONN-0-0][CF-SOCKET] recv() -> 256
 18:27:49.999800 == Info: Mark bundle as not supporting multiuse
 18:27:50.000350 == Info: HTTP 1.1 or later with persistent connection
 18:27:50.002990 <= Recv header, 16 bytes (0x10)
 0000: HTTP/1.1 200 OK.
 18:27:50.006669 <= Recv header, 36 bytes (0x24)
 0000: Date: Tue, 09 Nov 2010 14:49:00 GMT.
 18:27:50.008436 <= Recv header, 25 bytes (0x19)
 0000: Server: test-server/fake.
 18:27:50.008670 <= Recv header, 45 bytes (0x2d)
 0000: Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT.
 18:27:50.008833 <= Recv header, 27 bytes (0x1b)
 0000: ETag: "21025-dc7-39462498".
 18:27:50.008954 <= Recv header, 21 bytes (0x15)
 0000: Accept-Ranges: bytes.
 18:27:50.009800 <= Recv header, 18 bytes (0x12)
 0000: Content-Length: 6.
 18:27:50.010612 <= Recv header, 18 bytes (0x12)
 0000: Connection: close.
 18:27:50.011846 <= Recv header, 24 bytes (0x18)
 0000: Content-Type: text/html.
 18:27:50.011977 <= Recv header, 19 bytes (0x13)
 0000: Funny-head: yesyes.
 18:27:50.014512 <= Recv header, 1 bytes (0x1)
 0000: .
 18:27:50.015369 <= Recv data, 6 bytes (0x6)
 0000: -foo-.
 18:27:50.018526 == Info: readwrite_data(handle=0x5b21e58) -> 0
 18:27:50.020687 == Info: Curl_readwrite(handle=0x5b21e58) -> 0
 18:27:50.021588 == Info: STATE: PERFORMING => DONE handle 0x5b21e58; line 2428 (connection #0)
 18:27:50.021923 == Info: multi_done: status: 0 prem: 0 done: 0
 18:27:50.024720 == Info: [CONN-0-0] detach_data()
 18:27:50.027249 == Info: multi_done, not re-using connection=0, forbid=0, close=1, premature=0, stream=0
 18:27:50.029913 == Info: The cache now contains 0 members
 18:27:50.030429 == Info: Curl_disconnect(conn #0, dead=0)
 18:27:50.031820 == Info: [CONN-0-0] attach_data()
 18:27:50.032170 == Info: Closing connection 0
 18:27:50.032576 == Info: [CONN-0-0] close()
 18:27:50.033981 == Info: [CONN-0-0] detach_data()
 18:27:50.034317 == Info: [CONN-0-0] Curl_conn_cf_discard_all()
 18:27:50.034598 == Info: [CONN-0-0][CF-SOCKET] destroy()
 18:27:50.039467 == Info: Expire cleared (transfer 0x5b21e58)
=== End of file trace722

 - abort tests
* kill pid for http => 96641
RUN: Process with pid 96641 signalled to die
RUN: Process with pid 96641 forced to die with SIGKILL
TESTDONE: 1 tests were considered during 2 seconds.
TESTDONE: 0 tests out of 1 reported OK: 0%

TESTFAIL: These test cases failed: 722 
```

I'm not sure what i'm supposed to do to make it pass?

Also, just to align testcases. Should i have the following?:
1. test with gateway (succeeding, proper gateway url and as if it all works fine)
2. test with gateway (failing, broken gateway url) 
3. test without gateway argument but with gateway found in user dir (repeat of 1 and 2)
4. test without any gateway (failing)

Should anything else be tested?

</details>

<details>
<summary><b>中文翻译</b></summary>

不过是新问题。
该示例测试虽然不再内存泄漏，但仍然失败。我怎样才能让它通过？
````
=== 文件开头 stderr722
   % 总计 % 已接收 % Xferd 平均速度 时间 时间 时间 当前
                                  Dload 上传总花费左速度
 
   0 0 0 0 0 0 0 0 --:--:-- --:--:-- --:--:-- 0
 100 6 100 6 0 0 51 0 --:--:-- --:--:-- --:--:-- 109
 100 6 100 6 0 0 49 0 --:--:-- --:--:-- --:--:-- 100
=== 文件结尾 stderr722
=== 文件trace722 的开头
 18:27:49.904592 == 信息：状态：初始化 => 连接句柄 0x5b21e58； 1824 行（连接#-5000）
 18:27:49.942536 == 信息：已添加连接 0。缓存现在包含 1 个成员
 18:27:49.951534 == 信息：[CONN-0-0] 设置，初始化过滤器链
 18:27:49.952307 == 信息: [CONN-0-0] cf_add(filter=SOCKET)
 18:27:49.953269 == 信息: [CONN-0-0][CF-SOCKET] 设置(remotehost=127.0.0.1)
 18:27:49.954720 == 信息：family0 == v4，family1 == v6
 18:27:49.960108 == 信息：尝试 127.0.0.1:35639...
 18:27:49.963624 == 信息: [CONN-0-0][CF-SOCKET] 连接(INIT) -> 0, 完成=0
 18:27:49.964400 == 信息：状态：连接 => 连接句柄 0x5b21e58；第 1880 行（连接 #0）
 18:27:49.973912 == 信息：已连接到 127.0.0.1 (127.0.0.1) 端口 35639 (#0)
 18:27:49.974209 == 信息: [CONN-0-0][CF-SOCKET] 连接(等待) -> 0, 完成=1
 18:27:49.974438 == 信息: [CONN-0-0] 连接(块=0)-> 0, 完成=1
 18:27:49.974709 == 信息：状态：连接 => 协议连接句柄 0x5b21e58； 1988 号线（连接 #0）
 18:27:49.975569 == 信息: [CONN-0-0] 连接(块=0)-> 0, 完成=1
 18:27:49.975918 == 信息：状态：PROTOCONNECT => DO 句柄 0x5b21e58； 2014 号线（连接 #0）
 18:27:49.985702 == 信息: [CONN-0-0][CF-SOCKET] 发送(len=93) -> 93, err=0
 18:27:49.986105 => 发送标头，93 字节 (0x5d)
 0000：获取/ipfs/hello HTTP/1.1
 001a：主机：127.0.0.1:35639
 0031：用户代理：curl/7.87.0-DEV
 004e：接受：*/*
 005b： 
 18:27:49.990232 == 信息：状态：DO => DID 句柄 0x5b21e58；第 2110 行（连接 #0）
 18:27:49.990704 == 信息：状态：DID => 正在执行句柄 0x5b21e58；第 2229 行（连接 #0）
 18:27:49.993643 == 信息: [CONN-0-0][CF-SOCKET] recv() -> 256
 18:27:49.999800 == 信息：将捆绑包标记为不支持多用途
 18:27:50.000350 == 信息：具有持久连接的 HTTP 1.1 或更高版本
 18:27:50.002990 <= Recv 标头，16 字节 (0x10)
 0000：HTTP/1.1 200 好的。
 18:27:50.006669 <= Recv 标头，36 字节 (0x24)
 0000：日期：2010 年 11 月 9 日星期二 14:49:00 GMT。
 18:27:50.008436 <= Recv 标头，25 字节 (0x19)
 0000：服务器：测试服务器/假。
 18:27:50.008670 <= Recv 标头，45 字节 (0x2d)
 0000：最后修改时间：2000 年 6 月 13 日星期二 12:10:00 GMT。
 18:27:50.008833 <= Recv 标头，27 字节 (0x1b)
 0000：ETag：“21025-dc7-39462498”。
 18:27:50.008954 <= Recv 标头，21 字节 (0x15)
 0000：接受范围：字节。
 18:27:50.009800 <= Recv 标头，18 字节 (0x12)
 0000：内容长度：6。
 18:27:50.010612 <= Recv 标头，18 字节 (0x12)
 0000：连接：关闭。
 18:27:50.011846 <= Recv 标头，24 字节 (0x18)
 0000：内容类型：text/html。
 18:27:50.011977 <= Recv 标头，19 字节 (0x13)
 0000：搞笑头：是的。
 18:27:50.014512 <= Recv 标头，1 字节 (0x1)
 0000：。
 18:27:50.015369 <= 接收数据，6 字节 (0x6)
 0000：-foo-。
 18:27:50.018526 == 信息: readwrite_data(handle=0x5b21e58) -> 0
 18:27:50.020687 == 信息: Curl_readwrite(handle=0x5b21e58) -> 0
 18:27:50.021588 == 信息：状态：正在执行 => 完成句柄 0x5b21e58；第 2428 行（连接 #0）
 18:27:50.021923 == 信息: multi_done: 状态: 0 prem: 0 完成: 0
 18:27:50.024720 == 信息: [CONN-0-0] detach_data()
 18:27:50.027249 == 信息：multi_done，不重用连接=0，禁止=0，关闭=1，过早=0，流=0
 18:27:50.029913 == 信息：缓存现在包含 0 个成员
 18:27:50.030429 == 信息: Curl_disconnect(conn #0, dead=0)
 18:27:50.031820 == 信息: [CONN-0-0] Attach_data()
 18:27:50.032170 == 信息: 关闭连接 0
 18:27:50.032576 == 信息: [CONN-0-0] 关闭()
 18:27:50.033981 == 信息: [CONN-0-0] detach_data()
 18:27:50.034317 == 信息: [CONN-0-0] Curl_conn_cf_discard_all()
 18:27:50.034598 == 信息: [CONN-0-0][CF-SOCKET] destroy()
 18:27:50.039467 == 信息：过期已清除（传输 0x5b21e58）
=== 文件结尾trace722

 - 中止测试
* 杀死 http => 96641 的 pid
RUN：pid 96641 的进程发出死亡信号
RUN：进程 pid 96641 被迫通过 SIGKILL 终止
测试完成：

</details>


#### HQ-165 — @bagder [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1367900220

<details open>
<summary><b>英文原文</b></summary>

> I'm not sure what i'm supposed to do to make it pass?

I don't know what to answer to this since you have not included this test in the PR. If you provide the test you have problem with maybe I could try and assist from my end?

> Also, just to align testcases. Should i have the following?:
> 
>     1. test with gateway (succeeding, proper gateway url and as if it all works fine)
>     2. test with gateway (failing, broken gateway url)
>     3. test without gateway argument but with gateway found in user dir (repeat of 1 and 2)
>     4. test without any gateway (failing)

If you get all that in, it would be awesome!

</details>

<details>
<summary><b>中文翻译</b></summary>

> 我不确定我应该做什么才能让它通过？

我不知道该怎么回答这个问题，因为您没有将此测试包含在 PR 中。如果您提供您遇到问题的测试，也许我可以尝试从我这边提供帮助？

> 另外，只是为了对齐测试用例。我应该有以下内容吗？：
> 
> 1. 使用网关进行测试（成功，正确的网关 url，并且一切正常）
> 2. 使用网关进行测试（失败，网关 URL 损坏）
> 3. 不使用网关参数但使用在用户目录中找到的网关进行测试（重复 1 和 2）
> 4.没有任何网关的情况下测试（失败）

如果你把所有这些都包含在内，那就太棒了！

</details>


#### HQ-166 — @bagder [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1369645071

<details open>
<summary><b>英文原文</b></summary>

Fix:
~~~diff
diff --git a/tests/data/test722 b/tests/data/test722
index f74753c89..5a581b19d 100644
--- a/tests/data/test722
+++ b/tests/data/test722
@@ -39,11 +39,11 @@ IPFS
 </client>
 
 #
 # Verify data after the test has been "shot"
 <verify>
-<protocol>
+<protocol crlf="yes">
 GET /ipfs/hello HTTP/1.1
 Host: %HOSTIP:%HTTPPORT
 User-Agent: curl/%VERSION
 Accept: */*

</details>

<details>
<summary><b>中文翻译</b></summary>

修复：
~~~差异
diff --git a/测试/数据/test722 b/测试/数据/test722
索引 f74753c89..5a581b19d 100644
---a/测试/数据/test722
+++ b/测试/数据/test722
@@ -39,11 +39,11 @@ IPFS
 </客户端>
 
 #
 # 测试“射击”后验证数据
 <验证>
-<协议>
+<协议 crlf="是">
 获取 /ipfs/hello HTTP/1.1
 主机：%HOSTIP:%HTTPPORT
 用户代理：curl/%VERSION
 接受：*/*

</details>


#### HQ-167 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1369676835

<details open>
<summary><b>英文原文</b></summary>

Interesting!

Thank you so much! Though i still have no clue how i could've spotted that one myself?
Would you mind spoiling how you discovered the need to add that?

</details>

<details>
<summary><b>中文翻译</b></summary>

有趣的！

太感谢了！尽管我仍然不知道我自己是如何发现那个人的？
你介意破坏你是如何发现需要添加它的吗？

</details>


#### HQ-168 — @bagder [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1369683720

<details open>
<summary><b>英文原文</b></summary>

It told me to my face:
~~~
$ cd tests
$ ./runtests.pl 722
...
 722: protocol FAILED:
--- log/check-expected  2023-01-03 12:50:09.681074986 +0100
+++ log/check-generated 2023-01-03 12:50:09.681074986 +0100
@@ -1,5 +1,5 @@
-GET /ipfs/hello HTTP/1.1[LF]
-Host: 127.0.0.1:41649[LF]
-User-Agent: curl/7.87.1-DEV[LF]
-Accept: */*[LF]
-[LF]
+GET /ipfs/hello HTTP/1.1[CR][LF]
+Host: 127.0.0.1:41649[CR][LF]
+User-Agent: curl/7.87.1-DEV[CR][LF]
+Accept: */*[CR][LF]
+[CR][LF]

 - abort tests
~~~

This told me that the **protocol** check failed, and then it shows a diff between what was expected and what was received. They are identical except for the line endings. The `[LF]` and `[CR][LF]` are convenience-markers the test tool outputs. They are actually the byte sequences `\n` and `\r\n`.

 Then I loaded the test case into my editor and saw that test 722 expects to the HTTP request and headers without CRLF and I know that is not how HTTP works, so I added the tag option for this and reran the test to verify.

Done! :tada:

</details>

<details>
<summary><b>中文翻译</b></summary>

它当面告诉我：
~~~
$ CD 测试
$ ./runtests.pl 722
...
 722：协议失败：
--- 日志/检查预期 2023-01-03 12:50:09.681074986 +0100
+++ 日志/检查生成 2023-01-03 12:50:09.681074986 +0100
@@ -1,5 +1,5 @@
-GET /ipfs/hello HTTP/1.1[LF]
-主机：127.0.0.1:41649[LF]
-用户代理：curl/7.87.1-DEV[LF]
-接受：*/*[LF]
-[低频]
+GET /ipfs/hello HTTP/1.1[CR][LF]
+主机：127.0.0.1:41649[CR][LF]
+用户代理：curl/7.87.1-DEV[CR][LF]
+接受：*/*[CR][LF]
+[CR][LF]

 - 中止测试
~~~

这告诉我**协议**检查失败，然后它显示了预期内容和收到内容之间的差异。除了行结尾之外，它们是相同的。 “[LF]”和“[CR][LF]”是测试工具输出的方便标记。它们实际上是字节序列“\n”和“\r\n”。

 然后我将测试用例加载到编辑器中，看到测试 722 期望 HTTP 请求和没有 CRLF 的标头，我知道这不是 HTTP 的工作方式，因此我为此添加了标记选项并重新运行测试以进行验证。

完毕！ ：田田：

</details>


#### HQ-169 — @markg85 [Performance]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1381988231

<details open>
<summary><b>英文原文</b></summary>

I have to give a big compliment here @bagder !

While writing tests i'm hitting multiple new issues. Probably all small things to fix but just the fact that your test suite uncovers them is really impressive!

The things I found thus far:
- When I have a malformed gateway URL, curl returns 1 instead of 3.
- A memory leak in any case where no `--gateway-url` is provided.

So yeah, this is awesome!

</details>

<details>
<summary><b>中文翻译</b></summary>

我必须在这里给@bagder一个大大的赞美！

在编写测试时，我遇到了多个新问题。可能所有的小问题都需要修复，但您的测试套件发现这些问题的事实确实令人印象深刻！

到目前为止我发现的东西：
- 当我的网关 URL 格式错误时，curl 返回 1 而不是 3。
- 在任何没有提供 `--gateway-url` 的情况下都会发生内存泄漏。

所以是的，这太棒了！

</details>


#### HQ-170 — @bagder [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1382544368

<details open>
<summary><b>英文原文</b></summary>

Thanks @markg85. I'm pretty happy with the powers our test suite provide us and yeah, it shows why having a set of tests for a new feature is so valuable.

</details>

<details>
<summary><b>中文翻译</b></summary>

谢谢@markg85。我对我们的测试套件为我们提供的功能感到非常满意，是的，它说明了为什么对新功能进行一组测试如此有价值。

</details>


#### HQ-171 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1383179515

<details open>
<summary><b>英文原文</b></summary>

I have a very interesting challenge now!
![image](https://user-images.githubusercontent.com/49061/212547878-1cf2b107-1e59-4471-b769-dae31ed1b466.png)

In the case of a malformed url, I don't see a way to return that to the `operate` function. Error codes returned from the operate function end up in main as application exit codes.

As you can see in the stack trace, determining if a gateway is valid is done quite a few steps deeper. The exact code is triggered from `url_proto` (which calls `ipfs_url_rewrite`). `url_proto` knows the error code (like `CURLE_URL_MALFORMAT`) but that knowledge is lost after that point. `url_proto` only return the url protocol. That on it's own doesn't seem wrong to me but leaves me wondering how to pass that error code back.

Right now I can think of 2 possible ways to solve this.

1. Split gateway validation logic in it's own function (call it `ipfs_validate_gateway_url`) that returns `CURLUE_OK` if the gateway is - semantically - correct or the error cases currently in `url_proto`. This still doesn't solve the problem of how the error code propagates back to main but it does provide a nice single-entry-point to validate a gateway. With this function i could then keep `url_proto` mostly as-is (it would call `ipfs_validate_gateway_url` internally). In the function `single_transfer` right after the current line: `use_proto = url_proto(&per->this_url, config, global);` i'd add a call to this validate function to have the return code and pass that back up the chain if it's not `CURLUE_OK`. This approach does do gateway validation twice which is a bit of a shame.
2. Move ipfs gateway validation from `url_proto` to `single_transfer` (to right before this line `use_proto = url_proto(&per->this_url, config, global);`). Additionally add a bool to `OperationConfig` named `has_valid_ipfs_gateway`. This bool would be set to true/false within `single_transfer` and would be checked for in `url_proto`. When `has_valid_ipfs_gateway` is true then `url_proto` will trigger url rewriting (`ipfs://...` to `http://...`) as is done currently in the patch, just without all the gateway validation as that would already be done at this point.

Both approaches don't quite feel "right". I'm fine implementing either of them but i love you hear your opinion and perhaps another approach better suited to solving the issue.

</details>

<details>
<summary><b>中文翻译</b></summary>

我现在有一个非常有趣的挑战！
![图片](https://user-images.githubusercontent.com/49061/212547878-1cf2b107-1e59-4471-b769-dae31ed1b466.png)

对于格式错误的 url，我看不到将其返回到“operate”函数的方法。从操作函数返回的错误代码最终在 main 中作为应用程序退出代码。

正如您在堆栈跟踪中看到的那样，确定网关是否有效需要深入几个步骤。确切的代码是从“url_proto”（调用“ipfs_url_rewrite”）触发的。 `url_proto` 知道错误代码（如 `CURLE_URL_MALFORMAT`），但此后该知识就会丢失。 `url_proto` 仅返回 url 协议。这本身对我来说似乎并没有错，但让我想知道如何将错误代码传递回来。

现在我可以想到两种可能的方法来解决这个问题。

1. 将网关验证逻辑拆分到其自己的函数中（称为“ipfs_validate_gateway_url”），如果网关在语义上正确或当前在“url_proto”中存在错误情况，则返回“CURLUE_OK”。这仍然不能解决错误代码如何传播回主程序的问题，但它确实提供了一个很好的单入口点来验证网关。有了这个函数，我就可以保持“url_proto”大部分原样（它会在内部调用“ipfs_validate_gateway_url”）。在当前行之后的函数“single_transfer”中：“use_proto = url_proto(&per->this_url, config, global);”我将添加对此验证函数的调用以获取返回代码，如果不是“CURLUE_OK”，则将其传递回链。这种方法确实进行了两次网关验证，这有点遗憾。
2. 将 ipfs 网关验证从 `url_proto` 移至 `single_transfer`（位于此行 `use_proto = url_proto(&per->this_url, config, global);` 之前）。另外，向“OperationConfig”添加一个名为“has_valid_ipfs_gateway”的布尔值。该布尔值将在“single_transfer”中设置为 true/false，并在“url_proto”中进行检查。当“has_valid_ipfs_gateway”为 true 时，“url_proto”将触发 url 重写（“ipfs://...”到“http://...”），就像补丁中当前所做的那样，只是没有所有网关验证，因为此时已经完成了。

这两种方法都不太“正确”。我可以很好地实现其中任何一个，但我喜欢您听到您的意见，也许还有另一种更适合解决问题的方法。

</details>


#### HQ-172 — @ShadowJonathan [Style]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1402046078

<details open>
<summary><b>英文原文</b></summary>

FWIW - though this may be a lot more work - endorsing/trusting a specific gateway being a problem can be solved by retrying a few of them, and then downloading the file through the [`car` format](https://car.ipfs.io/), validating that the gateway sent the right file.

However, this introduces an entire dependency on IPFS's schemes, such as validation of multihashes, CIDs, and block formats, to validate the final result, and then reassembling it all into a result file.

However, supporting this would also open the way to "properly" support the likes of `unixfs` directories in IPFS, as then they wouldn't be downloaded as a `index.html`-like file, but instead `curl` could do the "right thing" and 1. Download to `.tar`, 2. Display a stable file list interface, 3. Fall back, and error when it detects the downloaded CID is such a directory, prompting for "better" options to define (download/stream to tar, display listing, download to local directory, etc.)

One other thing to note is that some gateways will not be extremely responsive or finish downloading a `.car` format in time, and I have not yet seen positive recognition that the download format is stable for re-tries, so this may not be a useful endeavour,

</details>

<details>
<summary><b>中文翻译</b></summary>

FWIW - 虽然这可能需要更多的工作 - 认可/信任特定网关是一个问题，可以通过重试其中一些来解决，然后通过 [`car` 格式](https://car.ipfs.io/) 下载文件，验证网关发送了正确的文件。

然而，这引入了对 IPFS 方案的完全依赖，例如多重哈希、CID 和块格式的验证，以验证最终结果，然后将其全部重新组装到结果文件中。

然而，支持这一点也将为“正确”支持 IPFS 中的 `unixfs` 目录等打开方式，因为这样它们就不会被下载为类似 `index.html` 的文件，而是 `curl` 可以做“正确的事情”，1. 下载到 `.tar`，2. 显示稳定的文件列表界面，3. 回退，当它检测到下载的 CID 是这样一个目录时会出错，提示定义“更好”的选项（下载/流式传输到 tar、显示列表、下载到本地目录等）

另一件需要注意的事情是，某些网关不会非常响应或及时完成“.car”格式的下载，而且我还没有看到下载格式对于重试是稳定的积极认识，所以这可能不是一个有用的努力，

</details>


#### HQ-173 — @bagder [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1556975188

<details open>
<summary><b>英文原文</b></summary>

What's the current status here? It looks like we just need a few more tests or is there anything else left?

</details>

<details>
<summary><b>中文翻译</b></summary>

这里目前的状况如何？看起来我们只需要再进行一些测试，或者还剩下什么吗？

</details>


#### HQ-174 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1580833761

<details open>
<summary><b>英文原文</b></summary>

Hi @bagder, sorry for the very late response and lack of anything done here. I needed some time for different things.

I'm back though :)
I had an open question, see my previous post. Beyond that some more test + the fixes for those test is indeed all that's left to do.

I'll push an update in a few days that hopefully implements the tests + fixes the issues found during testing. Realistically that's probably going to be 10+ commit attempts before the plethora of tests pass again ;)

</details>

<details>
<summary><b>中文翻译</b></summary>

嗨@bagder，很抱歉这么晚才回复并且这里没有做任何事情。我需要一些时间来做不同的事情。

不过我回来了:)
我有一个悬而未决的问题，请参阅我之前的帖子。除此之外，还有更多的测试+这些测试的修复确实是剩下要做的事情。

我将在几天内推送更新，希望能够实现测试并修复测试期间发现的问题。实际上，在大量测试再次通过之前，可能需要 10 次以上的提交尝试；）

</details>


#### HQ-175 — @markg85 [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1605820352

<details open>
<summary><b>英文原文</b></summary>

- Leaks are fixed. (hopefully all?)
- All testcases from a couple posts ago are added and passing.

All that's left now - finally? - is fixing whatever these ~120 or so build drones find for me to fix.

</details>

<details>
<summary><b>中文翻译</b></summary>

- 泄漏已修复。 （希望全部？）
- 前几篇文章中的所有测试用例均已添加并通过。

现在剩下的一切——最后？ - 正在修复这些约 120 个左右的构建无人机找到的需要我修复的内容。

</details>


#### HQ-176 — @bagder [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1605944829

<details open>
<summary><b>英文原文</b></summary>

1. The test 1268 fail looks real as you get an extra `Warning: Couldn't find a known_hosts file` output there
2. Please rebase, squash your commit set into the least number of commits you think are sensible then force-push. No need to complicate the life of reviewers and mergers by having almost 50 commits here.
3. I will personally be away for the next two weeks so expect me to take a while to give my next round of reviews

</details>

<details>
<summary><b>中文翻译</b></summary>

1. 测试 1268 失败看起来很真实，因为您会在那里得到额外的“警告：找不到已知主机文件”输出
2. 请变基，将您的提交集压缩为您认为合理的最少提交数量，然后强制推送。没有必要因为这里有近 50 次提交而使审阅者和合并的工作变得复杂。
3. 我个人将在接下来的两周内离开，所以预计我会花一些时间来进行下一轮评论

</details>


#### HQ-177 — @markg85 [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1605948392

<details open>
<summary><b>英文原文</b></summary>

Will do @bagder!
I'll post a message here when it's all done and ready to re-re-re-re-re-re-review :)

</details>

<details>
<summary><b>中文翻译</b></summary>

会做@bagder！
当一切都完成并准备好重新审查时，我会在这里发布一条消息:)

</details>


#### HQ-178 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1612922797

<details open>
<summary><b>英文原文</b></summary>

@bagder

- Squashed it into 1 commit. It would've been one commit if i didn't have the steep curl learning curve ;)
- Any feedback on top of this will be commits on their own.
- Let's handle https://github.com/curl/curl/pull/11386 before this one. The fix for that PR is needed here, provided that `url_proto` is going to get a more detailed return value.

</details>

<details>
<summary><b>中文翻译</b></summary>

@巴格德

- 将其压缩为 1 次提交。如果我没有陡峭的卷曲学习曲线，这将是一项承诺；）
- 除此之外的任何反馈都将由他们自己提交。
- 让我们在此之前处理 https://github.com/curl/curl/pull/11386 。这里需要修复该 PR，前提是“url_proto”将获得更详细的返回值。

</details>


#### HQ-179 — @markg85 [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1665500879

<details open>
<summary><b>英文原文</b></summary>

Thanx for the review. Will update the PR with the changes + the refined logic of https://github.com/curl/curl/pull/11386 this weekend.

> What do you think about showing a warning for using a non-https gateway that is not localhost ?

Depends. Is there a way in the curl library to detect localhosts? By that i mean anything that qualifies as local (localhost, 127...., 10....., 192.168..., and a couple others). If there is no way to detect that on the tool side then i prefer to not try to handle this.

</details>

<details>
<summary><b>中文翻译</b></summary>

感谢您的评论。本周末将用 https://github.com/curl/curl/pull/11386 的更改和精炼逻辑更新 PR。

> 对于使用非 localhost 的非 https 网关显示警告，您有何看法？

视情况而定。 curl 库中有没有办法检测本地主机？我的意思是任何符合本地条件的东西（localhost、127....、10.....、192.168...以及其他一些）。如果无法在工具方面检测到这一点，那么我宁愿不尝试处理这个问题。

</details>


#### HQ-180 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1671551149

<details open>
<summary><b>英文原文</b></summary>

Oke, wtf.

Testcase 722 (that i added)
It fails in multiple ways.

1. First version, whole file is unix line ending, protocol section is CRLF line ending. That fails on some specific nodes because the protocol section had unix line endings and you tell the testsuite it's crlf/dos.
2. So i changed it to all unix line endings (and removing the `crlf="yes"` tag. That fails on many nodes.
3. Then i changed it all to CRLF line endings and added `crlf="yes"` back in too. That **also** fails on many nodes.

After inspecting some other test files (notably `test718`) i see that it's `file test718` output is:
```
test718: ASCII text, with CRLF, LF line terminators
```

Inspecting that file with `cat -e test718` shows that the file is "mostly" with unix line endings (marked by a `$` in the cat output). The protocol part is in CRLF output (marked by a `^M$`). The notable difference there is that it lacks the `crlf="yes"` tag in the `protocol` element. I presume that's why it passes and my original version (point 1 from the above listing) failed.

This seems very wrong to me. Having different line endings in the same file is just asking for trouble. Also, i know of no editor (is there one?) that allows to manually change line endings on specific lines (again, case 1 from above)

I'm setting the line endings on the files i added all to UNIX style but i have no clue on how to make these tests pass now. 
Any suggestions @bagder ?

Sidenote, i assume that if you flip the line endings on `test718` to unix that it will fail too on some nodes.

</details>

<details>
<summary><b>中文翻译</b></summary>

好吧，wtf。

测试用例 722（我添加的）
它以多种方式失败。

1. 第一个版本，整个文件是unix行结尾，协议部分是CRLF行结尾。这在某些特定节点上失败，因为协议部分有 unix 行结尾，并且您告诉测试套件它是 crlf/dos。
2.所以我将其更改为所有unix行结尾（并删除了`crlf =“yes”`标签。这在许多节点上失败了。
3. 然后我将其全部更改为 CRLF 行结尾，并添加了 `crlf="yes"` 。这**也**在许多节点上失败。

在检查了一些其他测试文件（特别是“test718”）后，我发现它的“file test718”输出是：
````
test718：ASCII 文本，带有 CRLF、LF 行终止符
````

使用“cat -e test718”检查该文件表明该文件“大部分”以 unix 行结尾（在 cat 输出中由“$”标记）。协议部分位于 CRLF 输出中（用“^M$”标记）。显着的区别是它在 `protocol` 元素中缺少 `crlf="yes"` 标签。我想这就是它通过而我的原始版本（上面列表中的第 1 点）失败的原因。

这对我来说似乎非常错误。在同一个文件中使用不同的行结尾只会带来麻烦。另外，我知道没有编辑器（有吗？）允许手动更改特定行上的行结尾（同样，上面的情况 1）

我正在为所有添加到 UNIX 样式的文件设置行结尾，但我现在不知道如何让这些测试通过。 
有什么建议@bagder吗？

旁注，我假设如果你将 `test718` 上的行结尾翻转为 unix，它在某些节点上也会失败。

</details>


#### HQ-181 — @bagder [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1674589614

<details open>
<summary><b>英文原文</b></summary>

Like this?
~~~diff
diff --git a/tests/data/test722 b/tests/data/test722
index 2fd32afb6..25fdbe161 100644
--- a/tests/data/test722
+++ b/tests/data/test722
@@ -39,11 +39,11 @@ IPFS
 </client>
 
 #
 # Verify data after the test has been "shot"
 <verify>
-<protocol>
+<protocol crlf="yes">
 GET /ipfs/QmV5JejrpgUxnkZeFZYMxVCqAbKy3KdPXWXyuEDiMNZwUx HTTP/1.1
 Host: %HOSTIP:%HTTPPORT
 User-Agent: curl/%VERSION
 Accept: */*
 
diff --git a/tests/data/test724 b/tests/data/test724
index 179869b16..be295ac46 100644
--- a/tests/data/test724
+++ b/tests/data/test724
@@ -45,11 +45,11 @@ http://%HOSTIP:%HTTPPORT/%TESTNUMBER
 </client>
 
 #
 # Verify data after the test has been "shot"
 <verify>
-<protocol>
+<protocol crlf="yes">
 GET /ipfs/QmV5JejrpgUxnkZeFZYMxVCqAbKy3KdPXWXyuEDiMNZwUx HTTP/1.1
 Host: %HOSTIP:%HTTPPORT
 User-Agent: curl/%VERSION
 Accept: */*

</details>

<details>
<summary><b>中文翻译</b></summary>

像这样？
~~~差异
diff --git a/测试/数据/test722 b/测试/数据/test722
索引 2fd32afb6..25fdbe161 100644
---a/测试/数据/test722
+++ b/测试/数据/test722
@@ -39,11 +39,11 @@ IPFS
 </客户端>
 
 #
 # 测试“射击”后验证数据
 <验证>
-<协议>
+<协议 crlf="是">
 获取 /ipfs/QmV5JejrpgUxnkZeFZYMxVCqAbKy3KdPXWXyuEDiMNZwUx HTTP/1.1
 主机：%HOSTIP:%HTTPPORT
 用户代理：curl/%VERSION
 接受：*/*
 
diff --git a/测试/数据/test724 b/测试/数据/test724
索引 179869b16..be295ac46 100644
---a/测试/数据/test724
+++ b/测试/数据/test724
@@ -45,11 +45,11 @@ http://%HOSTIP:%HTTPPORT/%TESTNUMBER
 </客户端>
 
 #
 # 测试“射击”后验证数据
 <验证>
-<协议>
+<协议 crlf="是">
 获取 /ipfs/QmV5JejrpgUxnkZeFZYMxVCqAbKy3KdPXWXyuEDiMNZwUx HTTP/1.1
 主机：%HOSTIP:%HTTPPORT
 用户代理：curl/%VERSION
 接受：*/*

</details>


#### HQ-182 — @markg85 [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1674611417

<details open>
<summary><b>英文原文</b></summary>

I've changed it to that now and it's running. I'm expecting it to fail on some nodes. If it doesn't then i don't understand why.

If i understood correctly then adding `crlf="yes"` just tells the test suite "interpret the response - which you define right there in the test data - as crlf".
In it's current form that file (and thus response too response) is:
```
❯ cat -e test722
<testcase>$
<info>$
<keywords>$
IPFS$
</keywords>$
</info>$
$
#$
# Server-side$
<reply>$
<data>$
HTTP/1.1 200 OK$
Date: Tue, 09 Nov 2010 14:49:00 GMT$
Server: test-server/fake$
Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT$
ETag: "21025-dc7-39462498"$
Accept-Ranges: bytes$
Content-Length: 21$
Connection: close$
Content-Type: text/plain$
Funny-head: yesyes$
$
Hello curl from IPFS$
</data>$
</reply>$
$
#$
# Client-side$
<client>$
<server>$
http$
</server>$
 <name>$
IPFS$
 </name>$
 <command>$
--ipfs-gateway http://%HOSTIP:%HTTPPORT/%TESTNUMBER ipfs://QmV5JejrpgUxnkZeFZYMxVCqAbKy3KdPXWXyuEDiMNZwUx$
</command>$
</client>$
$
#$
# Verify data after the test has been "shot"$
<verify>$
<protocol crlf="yes">$
GET /ipfs/QmV5JejrpgUxnkZeFZYMxVCqAbKy3KdPXWXyuEDiMNZwUx HTTP/1.1$
Host: %HOSTIP:%HTTPPORT$
User-Agent: curl/%VERSION$
Accept: */*$
$
</protocol>$
</verify>$
</testcase>$
```
Note the `$` at the end of each line, UNIX line endings.
Thus telling it `crlf="yes"` is weird to me as it's just not CRLF.

Again, converting the whole file to CRLF line endings **also** doesn't work.
The only thing that does work is **mixed** line endings where the protocol section is `CRLF` and the rest is unix. Look at test718 for example:
```
❯ cat -e test718
<testcase>$
<info>$
<keywords>$
HTTP$
HTTP GET$
HTTP CONNECT$
HTTP proxy$
proxytunnel$
HTTP proxy Digest auth$
</keywords>$
</info>$
$
# Server-side$
<reply>$
$
# this is returned first since we get no proxy-auth$
<connect>$
HTTP/1.1 407 Authorization Required to proxy me swsclose^M$
Proxy-Authenticate: Digest realm="weirdorealm", nonce="12345"^M$
^M$
</connect>$
$
<datacheck>$
HTTP/1.1 407 Authorization Required to proxy me swsclose^M$
Proxy-Authenticate: Digest realm="weirdorealm", nonce="12345"^M$
^M$
</datacheck>$
</reply>$
$
# Client-side$
<client>$
<server>$
http$
</server>$
<features>$
!SSPI$
crypto$
proxy$
</features>$
 <name>$
HTTP proxy CONNECT (no auth) with proxy returning 407 and closing$
 </name>$
 <command>$
http://test.remote.haxx.se.%TESTNUMBER:8990/path/%TESTNUMBER0002 --proxy http://%HOSTIP:%HTTPPORT --proxytunnel$
</command>$
</client>$
$
# Verify data after the test has been "shot"$
<verify>$
<protocol>$
CONNECT test.remote.haxx.se.%TESTNUMBER:8990 HTTP/1.1^M$
Host: test.remote.haxx.se.%TESTNUMBER:8990^M$
User-Agent: curl/%VERSION^M$
Proxy-Connection: Keep-Alive^M$
^M$
</protocol>$
<errorcode>$
56$
</errorcode>$
</verify>$
</testcase>$
```
Note the protocol section (along with datacheck and connect) is `^M$`, aka CRLF.

</details>

<details>
<summary><b>中文翻译</b></summary>

我现在已经将其更改为它并且正在运行。我预计它会在某些节点上失败。如果没有，那么我不明白为什么。

如果我理解正确，那么添加 `crlf="yes"` 只是告诉测试套件“解释响应 - 您在测试数据中定义的响应 - 作为 crlf”。
在当前的形式中，该文件（以及因此响应也是响应）是：
````
❯ cat -e test722
<测试用例>$
<信息>$
<关键字>$
IPFS$
</关键字>$
</信息>$
$
#$
# 服务器端$
<回复>$
<数据>$
HTTP/1.1 200 好$
日期：2010 年 11 月 9 日，星期二 14:49:00 GMT$
服务器：测试服务器/假$
最后修改时间：2000 年 6 月 13 日星期二 12:10:00 GMT$
ETag：“21025-dc7-39462498”$
接受范围：字节$
内容长度：21$
连接：关闭$
内容类型：文本/纯文本$
搞笑头：是的$
$
你好，来自 IPFS$ 的curl
</数据>$
</回复>$
$
#$
# 客户端$
<客户>$
<服务器>$
http$
</服务器>$
 <名称>$
IPFS$
 </名称>$
 <命令>$
--ipfs-gateway http://%HOSTIP:%HTTPPORT/%TESTNUMBER ipfs://QmV5JejrpgUxnkZeFZYMxVCqAbKy3KdPXWXyuEDiMNZwUx$
</命令>$
</客户>$
$
#$
# 测试“射击”后验证数据$
<验证>$
<协议 crlf="是">$
获取 /ipfs/QmV5JejrpgUxnkZeFZYMxVCqAbKy3KdPXWXyuEDiMNZwUx HTTP/1.1$
主机：%HOSTIP:%HTTPPORT$
用户代理：curl/%VERSION$
接受：*/*$
$
</协议>$
</验证>$
</测试用例>$
````
请注意每行末尾的“$”，UNIX 行结尾。
因此告诉它 `crlf="yes"` 对我来说很奇怪，因为它不是 CRLF。

同样，将整个文件转换为 CRLF 行结尾**也**不起作用。
唯一有效的是**混合**行结尾，其中协议部分是“CRLF”，其余部分是unix。以 test718 为例：
````
❯ cat -e test718
<测试用例>$
<信息>$
<关键字>$
HTTP$
HTTP 获取 $
HTTP 连接$
HTTP 代理$
代理隧道$
HTTP 代理摘要身份验证$
</关键字>$
</信息>$
$
# 服务器端$
<回复>$
$
# 这是首先返回的，因为我们没有得到 proxy-auth$
<连接>$
HTTP/1.1 407 需要授权才能代理我 swsclose^M$
代理验证：摘要领域 =“weirdorealm”，随机数 =“12345”^M$
^M$
</连接>$
$
<数据检查>$
HTTP/1.1 407 需要授权才能代理我 swsclose^M$
代理验证：摘要领域 =“weirdorealm”，随机数 =“12345”^M$
^M$
</数据检查>$
</回复>$
$
# 客户端$
<客户>$
<服务器>$
http$
</服务器>$
<功能>$
!SSPI$
加密$
代理$
</特征>$
 <名称>$
HTTP 代理 CONNECT（无身份验证），代理返回 407 并关闭$
 </名称>$
 <命令>$
http://test.remote.haxx.se.%TESTNUMBER:8990/path/%TESTNUMBER0002 --proxy http://%HOSTIP:%HTTPPORT --proxytunnel$
</命令>$
</客户>$
$
# 测试“射击”后验证数据$
<验证>$
<协议>$
连接 test.remote.haxx.se.%TESTNUMBER:8990 HTTP/1.1^M$
主机：test.remote.haxx.se.%TESTNUMBER:8990^M$
用户代理：curl/%VERSION^M$
代理连接：保持活动^M$
^M$
</协议>$
<错误代码>$
56$
</错误代码>$
</验证>$
</测试用例>$
````
请注意，协议部分（以及数据检查和连接）是“^M$”，又名 CRLF。

</details>


#### HQ-183 — @markg85 [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1674786699

<details open>
<summary><b>英文原文</b></summary>

And it has failed on a couple nodes (still running), as expected.
```
2023-08-11T11:41:17.2268915Z  722: data FAILED:
2023-08-11T11:41:17.2300477Z --- log/check-expected	2023-08-11 11:41:17.223047940 +0000
2023-08-11T11:41:17.2301125Z +++ log/check-generated	2023-08-11 11:41:17.223047940 +0000
2023-08-11T11:41:17.2301564Z @@ -1,12 +1,12 @@
2023-08-11T11:41:17.2301944Z -HTTP/1.1 200 OK[LF]
2023-08-11T11:41:17.2302405Z -Date: Tue, 09 Nov 2010 14:49:00 GMT[LF]
2023-08-11T11:41:17.2302866Z -Server: test-server/fake[LF]
2023-08-11T11:41:17.2303658Z -Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT[LF]
2023-08-11T11:41:17.2304671Z -ETag: "21025-dc7-39462498"[LF]
2023-08-11T11:41:17.2305135Z -Accept-Ranges: bytes[LF]
2023-08-11T11:41:17.2305568Z -Content-Length: 21[LF]
2023-08-11T11:41:17.2305948Z -Connection: close[LF]
2023-08-11T11:41:17.2306356Z -Content-Type: text/plain[LF]
2023-08-11T11:41:17.2306764Z -Funny-head: yesyes[LF]
2023-08-11T11:41:17.2307214Z -[LF]
2023-08-11T11:41:17.2307540Z +HTTP/1.1 200 OK[CR][LF]
2023-08-11T11:41:17.2307889Z +Date: Tue, 09 Nov 2010 14:49:00 GMT[CR][LF]
2023-08-11T11:41:17.2308310Z +Server: test-server/fake[CR][LF]
2023-08-11T11:41:17.2309072Z +Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT[CR][LF]
2023-08-11T11:41:17.2309618Z +ETag: "21025-dc7-39462498"[CR][LF]
2023-08-11T11:41:17.2310029Z +Accept-Ranges: bytes[CR][LF]
2023-08-11T11:41:17.2310427Z +Content-Length: 21[CR][LF]
2023-08-11T11:41:17.2310787Z +Connection: close[CR][LF]
2023-08-11T11:41:17.2311195Z +Content-Type: text/plain[CR][LF]
2023-08-11T11:41:17.2311608Z +Funny-head: yesyes[CR][LF]
2023-08-11T11:41:17.2311927Z +[CR][LF]
```

</details>

<details>
<summary><b>中文翻译</b></summary>

正如预期的那样，它在几个节点（仍在运行）上失败了。
````
2023-08-11T11：41：17.2268915Z 722：数据失败：
2023-08-11T11:41:17.2300477Z --- 记录/检查预计 2023-08-11 11:41:17.223047940 +0000
2023-08-11T11:41:17.2301125Z +++ 日志/检查生成 2023-08-11 11:41:17.223047940 +0000
2023-08-11T11:41:17.2301564Z @@ -1,12 +1,12 @@
2023-08-11T11:41:17.2301944Z-HTTP/1.1 200 确定[LF]
2023-08-11T11:41:17.2302405Z -日期：2010 年 11 月 9 日星期二 14:49:00 GMT[LF]
2023-08-11T11:41:17.2302866Z -服务器：测试服务器/假[LF]
2023-08-11T11:41:17.2303658Z -最后修改时间：2000 年 6 月 13 日星期二 12:10:00 GMT[LF]
2023-08-11T11：41：17.2304671Z -ETag：“21025-dc7-39462498”[LF]
2023-08-11T11：41：17.2305135Z-接受范围：字节[LF]
2023-08-11T11:41:17.2305568Z-内容长度：21[LF]
2023-08-11T11:41:17.2305948Z -连接：关闭[LF]
2023-08-11T11:41:17.2306356Z -内容类型：文本/纯文本[LF]
2023-08-11T11:41:17.2306764Z -Funny-head: yesyes[LF]
2023-08-11T11:41:17.2307214Z-[LF]
2023-08-11T11:41:17.2307540Z +HTTP/1.1 200 确定[CR][LF]
2023-08-11T11:41:17.2307889Z +日期：2010 年 11 月 9 日星期二 14:49:00 GMT[CR][LF]
2023-08-11T11:41:17.2308310Z +服务器：测试服务器/假[CR][LF]
2023-08-11T11:41:17.2309072Z +最后修改时间：2000 年 6 月 13 日星期二 12:10:00 GMT[CR][LF]
2023-08-11T11:41:17.2309618Z +ETag:“21025-dc7-39462498”[CR][LF]
2023-08-11T11:41:17.2310029Z +接受范围：字节[CR][LF]
2023-08-11T11:41:17.2310427Z +内容长度：21[CR][LF]
2023-08-11T11:41:17.2310787Z +连接：关闭[CR][LF]
2023-08-11T11:41:17.2311195Z +内容类型：文本/纯文本[CR][LF]
2023-08-11T11:41:17.2311608Z +搞笑头：yesyes[CR][LF]
2023-08-11T11:41:17.2311927Z +[CR][LF]
````

</details>


#### HQ-184 — @markg85 [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1679556953

<details open>
<summary><b>英文原文</b></summary>

@bagder Could we pick up the pace in reply/response? I'd love to have this merged this month! I promise within 24h responses :)

Questions:

1. As you can see with the above and the failed test cases. The only way to make this pass is mixed line endings. How do i fix this in a proper way? (mixed line endings doesn't feel proper).
2. Spellcheck now fails on some IPFS terminology that was fixed in the past but now apparently breaks again. How do i fix that this time around? For example, I added `bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi` to the words list but even that doesn't work.

Any other open issues besides these two?

</details>

<details>
<summary><b>中文翻译</b></summary>

@bagder 我们可以加快回复/响应的步伐吗？我很想在这个月将其合并！我保证 24 小时内回复:)

问题：

1. 正如您在上面和失败的测试用例中看到的。完成此传递的唯一方法是混合行结尾。我该如何以正确的方式解决这个问题？ （混合行结尾感觉不合适）。
2. 一些 IPFS 术语的拼写检查现在失败了，这些术语过去已修复，但现在显然再次中断。这次我该如何解决这个问题？例如，我将 `bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi` 添加到单词列表中，但即使这样也不起作用。

除了这两个问题之外，还有其他未解决的问题吗？

</details>


#### HQ-185 — @bagder [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1680151874

<details open>
<summary><b>英文原文</b></summary>

> Could we pick up the pace in reply/response

You're free to do this however fast you want.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 我们可以加快回复/回应的速度吗

您可以随意执行此操作，无论速度有多快。

</details>


#### HQ-186 — @markg85 [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1680192414

<details open>
<summary><b>英文原文</b></summary>

> You're free to do this however fast you want.

I'm dependent on you in this case. The breaking test cases w.r.t. line endings for example. I can't fix them without your input.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 您可以随意执行此操作，无论速度有多快。

在这种情况下我依赖你。破坏测试用例 w.r.t.例如行结尾。如果没有您的意见，我无法修复它们。

</details>


#### HQ-187 — @markg85 [Documentation]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1680203628

<details open>
<summary><b>英文原文</b></summary>

Like now spellcheck says:
```
Misspelled words:
<htmlcontent> docs/IPFS.md: html>body>h3
--------------------------------------------------------------------------------
ipfs
--------------------------------------------------------------------------------
```

But in the `IPFS.md` doc there is nothing like it.
Besides perhaps this line:
```
### --ipfs-gateway argument
You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. curl won't fallback to the other options if the provided gateway didn't work.
```

Any idea?

</details>

<details>
<summary><b>中文翻译</b></summary>

就像现在拼写检查说的：
````
拼写错误的单词：
<htmlcontent> docs/IPFS.md: html>body>h3
------------------------------------------------------------------------------------------------
ipfs
------------------------------------------------------------------------------------------------
````

但在“IPFS.md”文档中没有类似的内容。
除了这一行之外：
````
### --ipfs-网关参数
您还可以向 cURL 提供“--ipfs-gateway”参数。这会否决任何其他网关设置。如果提供的网关不起作用，curl 不会回退到其他选项。
````

有什么想法吗？

</details>


#### HQ-188 — @bagder [Documentation]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1680635610

<details open>
<summary><b>英文原文</b></summary>

> `Misspelled words: <htmlcontent> docs/IPFS.md: html>body>h3 -------------------------------------------------------------------------------- ipfs`

This not showing line numbers or identifying the whole line certainly is most annoying.

I *suspect* you get this warning because of the `## --ipfs-gateway`... subtitle where the option is not within backticks.

</details>

<details>
<summary><b>中文翻译</b></summary>

> `拼写错误的单词： <htmlcontent> docs/IPFS.md: html>body>h3 -------------------------------------------------------------------------------- ipfs`

不显示行号或识别整行肯定是最烦人的。

我*怀疑*您收到此警告是因为“## --ipfs-gateway”...副标题，其中该选项不在反引号内。

</details>


#### HQ-189 — @bagder [Performance]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1680647566

<details open>
<summary><b>英文原文</b></summary>

> I'm dependent on you in this case

You're not. A) you can solve this yourself or get your friends to help out B) this is a team effort - there are lots of others who *can* answer. So however slow you think I am, I am still the fastest to respond apparently.

When it comes to line endings and Windows, we all suffer. I don't have magic answers to those problems.

When I look at the current Windows CI test fails such as the [msys2 ones](https://dev.azure.com/daniel0244/curl/_build/results?buildId=16885&view=logs&jobId=685797a1-fc92-54ef-6678-a6610b21db22&j=685797a1-fc92-54ef-6678-a6610b21db22&t=10212625-a433-555e-73e5-cd9aabf17aa9) they seem to be about something else than newlines.

You also still have other test failures in the CI [Linux torture / torture](https://github.com/curl/curl/actions/runs/5876518248/job/15934839880?pr=8805)

</details>

<details>
<summary><b>中文翻译</b></summary>

> 在这种情况下我依赖你

你不是。 A）您可以自己解决这个问题或让您的朋友帮忙 B）这是一个团队的努力 - 还有很多其他人*可以*回答。所以无论你认为我有多慢，我显然仍然是反应最快的。

当涉及到行结尾和 Windows 时，我们都会受到影响。我对这些问题没有神奇的答案。

当我查看当前的 Windows CI 测试失败时，例如 [msys2个](https://dev.azure.com/daniel0244/curl/_build/results?buildId=16885&view=logs&jobId=685797a1-fc92 -54ef-6678-a6610b21db22&j=685797a1-fc92-54ef-6678-a6610b21db22&t=10212625-a433-555e-73e5-cd9aabf17aa9)它们似乎与换行符无关。

你在 CI 中还有其他测试失败 [Linux 折磨/折磨](https://github.com/curl/curl/actions/runs/5876518248/job/15934839880?pr=8805)

</details>


#### HQ-190 — @markg85 [Performance]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1680807128

<details open>
<summary><b>英文原文</b></summary>

> I suspect you get this warning because of the ## --ipfs-gateway... subtitle where the option is not within backticks.

I had the same thought. Tried it and that fixed it.
Still leaves the whole `bafy... bla...bla...` that is an error on `curl.md` which doesn't exist in the source tree so i assume it's generated.

> You're not. A) you can solve this yourself or get your friends to help out B) this is a team effort - there are lots of others who can answer. So however slow you think I am, I am still the fastest to respond apparently.

I like the open source mentality :)
In reality It's a two-men-show though, you and me.  We'll get there, eventually.

> When it comes to line endings and Windows, we all suffer. I don't have magic answers to those problems.

Perhaps this suggestion might just work and ease the work.
The runtest.pl script could be modified to convert the line endings - ex. in the protocol section - to the endings that you expect. So if it says `crlf="yes"` than it just converts the line endings in that section to the expected endings and runs the test with that.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 我怀疑您收到此警告是因为 ## --ipfs-gateway... 副标题中的选项不在反引号内。

我也有同样的想法。尝试了一下，就解决了。
仍然留下整个“bafy...bla...bla...”，这是“curl.md”上的一个错误，它在源树中不存在，所以我假设它是生成的。

> 你不是。 A）你可以自己解决这个问题，或者让你的朋友帮忙 B）这是一个团队的努力 - 有很多其他人可以回答。所以无论你认为我有多慢，我显然仍然是反应最快的。

我喜欢开源心态:)
事实上，这是一场两个人的表演，你和我。  我们最终会到达那里。

> 当涉及到行结尾和 Windows 时，我们都会受苦。我对这些问题没有神奇的答案。

也许这个建议可能会起作用并减轻工作负担。
可以修改 runtest.pl 脚本以转换行结尾 - 例如。在协议部分 - 到您期望的结局。因此，如果它说“crlf =“yes””，那么它只是将该部分中的行结尾转换为预期的结尾，并用它运行测试。

</details>


#### HQ-191 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1680895705

<details open>
<summary><b>英文原文</b></summary>

Yay, spellcheck is happy now. Turns out the errors came form `docs/cmdline-opts/ipfs-gateway.d`. Apparently URL's intended as examples should have a little more space around it to trigger the example view and exclude them from spellchecking. And it had a couple more words needing attention.

Will look at the other bots that have failing tests. Not sure what's wrong there though..

</details>

<details>
<summary><b>中文翻译</b></summary>

是的，拼写检查现在很高兴。事实证明，错误来自“docs/cmdline-opts/ipfs-gateway.d”。显然，作为示例的 URL 周围应该有更多的空间，以触发示例视图并将它们排除在拼写检查之外。其中还有几个词需要注意。

将查看其他测试失败的机器人。但不确定那里出了什么问题..

</details>


#### HQ-192 — @bagder [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1683537874

<details open>
<summary><b>英文原文</b></summary>

I propose the following patch. It simplifies and cleans up a little, and it seems to fix the torture tests as well:

~~~diff
From 4f5606861a21f59e4b231ebc4b0ce7ce34eae589 Mon Sep 17 00:00:00 2001
From: Daniel Stenberg <daniel@haxx.se>
Date: Fri, 18 Aug 2023 10:12:20 +0200
Subject: [PATCH] simplify, fix the torture test errors

---
 src/tool_cfgable.h |   5 --
 src/tool_operate.c | 152 +++++++++++++++++++++------------------------
 2 files changed, 72 insertions(+), 85 deletions(-)

diff --git a/src/tool_cfgable.h b/src/tool_cfgable.h
index 3f06bf3d5..57e8fce52 100644
--- a/src/tool_cfgable.h
+++ b/src/tool_cfgable.h
@@ -328,14 +328,9 @@ struct GlobalConfig {
   struct OperationConfig *first;
   struct OperationConfig *current;
   struct OperationConfig *last;   /* Always last in the struct */
 };
 
-struct URLProtoResult {
-  char *proto;                    /* The protocol as discovered by url_proto */
-  CURLcode result;                /* The result of protocol parsing */
-};
-
 void config_init(struct OperationConfig *config);
 void config_free(struct OperationConfig *config);
 
 #endif /* HEADER_CURL_TOOL_CFGABLE_H */
diff --git a/src/tool_operate.c b/src/tool_operate.c
index 531304918..561bfec48 100644
--- a/src/tool_operate.c
+++ b/src/tool_operate.c
@@ -866,91 +866,93 @@ clean:
 
   if(ipfsurl) {
     curl_url_cleanup(ipfsurl);
   }
 
+  switch(result) {
+  case CURLE_URL_MALFORMAT:
+    helpf(stderr, "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Gateway-file-and-"
+          "environment-variable for more "
+          "information for more information");
+    break;
+  case CURLE_FILE_COULDNT_READ_FILE:
+    helpf(stderr, "IPFS automatic gateway detection "
+          "failure. Visit https://curl.se/docs/"
+          "ipfs.html#Malformed-gateway-URL for "
+          "more information for more "
+          "information");
+    break;
+  case CURLE_BAD_FUNCTION_ARGUMENT:
+    helpf(stderr, "--ipfs-gateway argument results in "
+          "malformed URL. Visit https://curl.se/"
+          "docs/ipfs.html#Malformed-gateway-URL "
+          "for more information for more "
+          "information");
+    break;
+  default:
+    break;
+  }
+
   return result;
 }
 
 /*
  * Return the protocol token for the scheme used in the given URL
  */
-static struct URLProtoResult url_proto(char **url,
-                             struct OperationConfig *config)
+static CURLcode url_proto(char **url,
+                          struct OperationConfig *config,
+                          char **scheme)
 {
-  struct URLProtoResult res;
+  CURLcode result = CURLE_OK;
   CURLU *uh = curl_url();
-
-  res.proto = NULL;
-  res.result = CURLE_OK;
+  char *proto;
+  char *schemep = NULL;
+  *scheme = NULL;
 
   if(uh) {
     if(*url) {
-      if(curl_url_set(uh, CURLUPART_URL, *url,
-                      CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME)
-         == CURLUE_OK) {
-        char *schemep = NULL;
-        if(curl_url_get(uh, CURLUPART_SCHEME, &schemep,
-                         CURLU_DEFAULT_SCHEME) == CURLUE_OK
-           && schemep) {
-          if(curl_strequal(schemep, "ipfs")
-             || curl_strequal(schemep, "ipns")) {
-              res.result = ipfs_url_rewrite(uh, schemep, url, config);
-            if(res.result != CURLE_OK) {
-              switch(res.result) {
-              case CURLE_URL_MALFORMAT:
-                helpf(stderr, "malformed URL. Visit https://curl.se/"
-                              "docs/ipfs.html#Gateway-file-and-"
-                              "environment-variable for more "
-                              "information for more information");
-                break;
-              case CURLE_FILE_COULDNT_READ_FILE:
-                helpf(stderr, "IPFS automatic gateway detection "
-                              "failure. Visit https://curl.se/docs/"
-                              "ipfs.html#Malformed-gateway-URL for "
-                              "more information for more "
-                              "information");
-                break;
-              case CURLE_BAD_FUNCTION_ARGUMENT:
-                helpf(stderr, "--ipfs-gateway argument results in "
-                              "malformed URL. Visit https://curl.se/"
-                              "docs/ipfs.html#Malformed-gateway-URL "
-                              "for more information for more "
-                              "information");
-                break;
-              default:
-                break;
-              }
-            }
-
-            res.proto = strdup(schemep);
+      if(!curl_url_set(uh, CURLUPART_URL, *url,
+                       CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME) &&
+         !curl_url_get(uh, CURLUPART_SCHEME, &schemep,
+                       CURLU_DEFAULT_SCHEME)) {
+        if(curl_strequal(schemep, "ipfs") ||
+           curl_strequal(schemep, "ipns")) {
+          result = ipfs_url_rewrite(uh, schemep, url, config);
+          if(!result) {
+            proto = strdup(schemep);
+            if(!proto)
+              goto nomem;
           }
-          else {
-            const char *proto = proto_token(schemep);
-
-            if(proto)
-              res.proto = strdup(proto);
-
-            if(!res.proto) {
-              res.result = CURLE_UNSUPPORTED_PROTOCOL;
-            }
-            else
-              res.result = CURLE_OK;
+        }
+        else {
+          const char *p = proto_token(schemep);
+          if(p) {
+            proto = strdup(p);
+            if(!proto)
+              goto nomem;
           }
+          else
+            result = CURLE_UNSUPPORTED_PROTOCOL;
         }
-
-        if(schemep)
-          curl_free(schemep);
       }
     }
     curl_url_cleanup(uh);
+    curl_free(schemep);
   }
 
-  if(!res.proto)
-    res.proto = strdup("???");
-
-  return res;
+  if(!proto) {
+    proto = strdup("unknown");
+    if(!proto)
+      result = CURLE_OUT_OF_MEMORY;
+  }
+  *scheme = proto;
+  return result;
+nomem:
+  curl_url_cleanup(uh);
+  curl_free(schemep);
+  return CURLE_OUT_OF_MEMORY;
 }
 
 /* create the next (singular) transfer */
 static CURLcode single_transfer(struct GlobalConfig *global,
                                 struct OperationConfig *config,
@@ -962,13 +964,11 @@ static CURLcode single_transfer(struct GlobalConfig *global,
   struct getout *urlnode;
   bool orig_noprogress = global->noprogress;
   bool orig_isatty = global->isatty;
   struct State *state = &config->state;
   char *httpgetfields = state->httpgetfields;
-  struct URLProtoResult use_proto;
-  use_proto.proto = NULL;
-  use_proto.result = CURLE_OK;
+  char *proto = NULL;
 
   *added = FALSE; /* not yet */
 
   if(config->postfields) {
     if(config->use_httpget) {
@@ -1494,23 +1494,15 @@ static CURLcode single_transfer(struct GlobalConfig *global,
         if(result)
           break;
 
 
         /* it might have a result from a previous iteration, free proto */
-        if(use_proto.proto) {
-          Curl_safefree(use_proto.proto);
-          use_proto.result = CURLE_OK;
-        }
-
-        use_proto = url_proto(&per->this_url, config);
+        Curl_safefree(proto);
 
-        if((!strcmp(use_proto.proto, "ipfs") ||
-            !strcmp(use_proto.proto, "ipns")) &&
-           use_proto.result) {
-          result = use_proto.result;
+        result = url_proto(&per->this_url, config, &proto);
+        if(result)
           break;
-        }
 
         /* On most modern OSes, exiting works thoroughly,
            we'll clean everything up via exit(), so don't bother with
            slow cleanups. Crappy ones might need to skip this.
            Note: avoid having this setopt added to the --libcurl source
@@ -1762,11 +1754,11 @@ static CURLcode single_transfer(struct GlobalConfig *global,
           my_setopt(curl, CURLOPT_RESUME_FROM_LARGE, CURL_OFF_T_C(0));
 
         my_setopt_str(curl, CURLOPT_KEYPASSWD, config->key_passwd);
         my_setopt_str(curl, CURLOPT_PROXY_KEYPASSWD, config->proxy_key_passwd);
 
-        if(use_proto.proto == proto_scp || use_proto.proto == proto_sftp) {
+        if(proto == proto_scp || proto == proto_sftp) {
 
           /* SSH and SSL private key uses same command-line option */
           /* new in libcurl 7.16.1 */
           my_setopt_str(curl, CURLOPT_SSH_PRIVATE_KEYFILE, config->key);
           /* new in libcurl 7.16.1 */
@@ -2038,11 +2030,11 @@ static CURLcode single_transfer(struct GlobalConfig *global,
         }
 
         if(config->path_as_is)
           my_setopt(curl, CURLOPT_PATH_AS_IS, 1L);
 
-        if((use_proto.proto == proto_scp || use_proto.proto == proto_sftp) &&
+        if((proto == proto_scp || proto == proto_sftp) &&
            !config->insecure_ok) {
           char *known = findfile(".ssh/known_hosts", FALSE);
           if(known) {
             /* new in curl 7.19.6 */
             result = res_setopt_str(curl, CURLOPT_SSH_KNOWNHOSTS, known);
@@ -2466,12 +2458,12 @@ static CURLcode single_transfer(struct GlobalConfig *global,
     }
     break;
   }
   Curl_safefree(state->outfiles);
 
-  if(use_proto.proto)
-    Curl_safefree(use_proto.proto);
+  if(proto)
+    Curl_safefree(proto);
 
   if(!*added || result) {
     *added = FALSE;
     single_transfer_cleanup(config);
   }
-- 
2.40.1

</details>

<details>
<summary><b>中文翻译</b></summary>

我建议使用以下补丁。它简化并清理了一些，并且似乎还修复了酷刑测试：

~~~差异
来自 4f5606861a21f59e4b231ebc4b0ce7ce34eae589 2001 年 9 月 17 日星期一 00:00:00
来自：丹尼尔·斯坦伯格 <daniel@haxx.se>
日期：2023 年 8 月 18 日星期五 10:12:20 +0200
主题：[PATCH]简化，修复酷刑测试错误

---
 src/tool_cfgable.h |   5——
 src/tool_operate.c | src/tool_operate.c | 152 +++++++++++++++++++++++------------------------
 更改了 2 个文件，插入了 72 个（+），删除了 85 个（-）

diff --git a/src/tool_cfgable.h b/src/tool_cfgable.h
索引 3f06bf3d5..57e8fce52 100644
---a/src/tool_cfgable.h
+++ b/src/tool_cfgable.h
@@ -328,14 +328,9 @@ 结构 GlobalConfig {
   结构操作配置*第一；
   结构操作配置*当前；
   结构操作配置*最后；   /* 始终位于结构体的最后 */
 };
 
-struct URLProtoResult {
- 字符*原型；                    /* url_proto 发现的协议 */
- CURLcode结果；                /* 协议解析结果 */
-}；
-
 无效 config_init(struct OperationConfig *config);
 void config_free(struct OperationConfig *config);
 
 #endif /* HEADER_CURL_TOOL_CFGABLE_H */
diff --git a/src/tool_operate.c b/src/tool_operate.c
索引 531304918..561bfec48 100644
---a/src/tool_operate.c
+++ b/src/tool_operate.c
@@ -866,91 +866,93 @@ 干净：
 
   如果（ipfsurl）{
     curl_url_cleanup(ipfsurl);
   }
 
+ 开关（结果）{
+ 案例 CURLE_URL_MALFORMAT：
+ helpf(stderr, "URL 格式错误。访问 https://curl.se/"
+“docs/ipfs.html#Gateway-file-and-”
+“更多环境变量”
+“了解更多信息”）；
+ 中断；
+ 案例 CURLE_FILE_COULDNT_READ_FILE:
+ helpf(stderr, "IPFS自动网关检测"
+“失败。访问 https://curl.se/docs/”
+“ipfs.html#Malformed-gateway-URL for”
+“更多信息了解更多”
+“信息”）；
+ 中断；
+ 案例 CURLE_BAD_FUNCTION_ARGUMENT：
+ helpf(stderr, "--ipfs-gateway 参数结果为 "
+“URL 格式错误。访问 https://curl.se/”
+“docs/ipfs.html#Malformed-gateway-URL”
+“了解更多信息了解更多”
+“信息”）；
+ 中断；
+ 默认：
+ 中断；
+ }
+
   返回结果；
 }
 
 /*
  * 返回给定 URL 中使用的方案的协议令牌
  */
-静态结构 URLProtoResult url_proto(char **url,
- 结构操作配置*配置）
+静态CURLcode url_proto(char **url,
+ 结构操作配置 *config,
+ 字符 **方案）
 {
- 结构 URLProtoResult res；
+ CURLcode 结果 = CURLE_OK;
   CURLU *呃=curl_url();
-
- res.proto = NULL;
- res.result = CURLE_OK;
+ char *原型；
+ char *schemep = NULL;
+ *方案= NULL;
 
   如果（呃）{
     如果（*网址）{
- if(curl_url_set(呃，CURLUPART_URL，*url，
- CURLU_GUESS_SCHEME | CURLU_NON_SUPPORT_SCHEME）
- == CURLUE_OK) {
- char *schemep = NULL;
- if(curl_url_get(呃，CURLUPART_SCHEME，&schemep，
- CURLU_DEFAULT_SCHEME) == CURLUE_OK
- && 方案p) {
- if(curl_strequal(schemep,“ipfs”)
- || curl_strequal（schemep，“ipns”））{
- res.result = ipfs_url_rewrite(呃,schemep,url,config);
- if(res.result != CURLE_OK) {
- 开关（res.结果）{
- 案例 CURLE_URL_MALFORMAT：
- helpf(stderr,“URL 格式错误。访问 https://curl.se/”
- “docs/ipfs.html#Gateway-file-and-”
- “环境变量更多”
- “了解更多信息”）；
-                休息;
- 案例CURLE_FILE_COULDNT_READ_FILE：
- helpf(stderr, "IPFS自动网关检测"
- “失败。访问 https://curl.se/docs/”
- “ipfs.html#Malformed-gateway-URL 为”
- “更多信息了解更多”
- “信息”）；
-                休息;
- CURLE_BAD_FUNCTION_ARGUMENT 情况：
- helpf(stderr, "--ipfs-gateway 参数结果为 "
- “URL 格式错误。访问 https://curl.se/”
- “docs/ipfs.html#Malformed-gateway-URL ”
-“欲了解更多信息

</details>


#### HQ-193 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1683942724

<details open>
<summary><b>英文原文</b></summary>

Thank you for that patch @bagder!
Nice of you to offer a helping hand like that. That's much appreciated!

I like the alternative cleaner approach! Pushed that patch + a couple initialize fixes.

**edit.**
Ha :)
I see you made the exact same mistake i did.

1. url_proto, when it detects ipfs/ipns, should always set the protocol.
2. when checking for the url_proto return, only do so for ipfs/ipns. In any other case - even if it's wrong - ignore it's output.

I fixed it up to do just that, tests are in progress now.

Sidenote, this logic does feel very counter intuitive. It's what's required to get it working in the current flow of the tool and without breaking a ton of tests. That's not ideal. It works, for now, but perhaps rethinking this approach later could be beneficial to curl's codebase. It's way out of scope for here and now though.

</details>

<details>
<summary><b>中文翻译</b></summary>

谢谢你的补丁@bagder！
你能提供这样的帮助真是太好了。非常感谢！

我喜欢另一种更清洁的方法！推送了该补丁+一些初始化修复。

**编辑。**
哈:)
我发现你犯了和我一模一样的错误。

1. url_proto，当它检测到ipfs/ipns时，应该始终设置协议。
2. 检查 url_proto 返回时，仅对 ipfs/ipns 进行检查。在任何其他情况下 - 即使它是错误的 - 忽略它的输出。

我已修复它来做到这一点，测试正在进行中。

旁注，这个逻辑确实感觉非常违反直觉。这是让它在工具的当前流程中工作并且不破坏大量测试所需要的。这并不理想。目前它是有效的，但也许稍后重新考虑这种方法可能对curl 的代码库有益。不过，这超出了此时此地的范围。

</details>


#### HQ-194 — @markg85 [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1684121011

<details open>
<summary><b>英文原文</b></summary>

After spending many hours on the damned line endings again, I just **cannot** fix the cases where tests 722 and 724 fail (like https://github.com/curl/curl/actions/runs/5904391835/job/16016374849?pr=8805).

I tried many different editors to make this (flawed by default!) mixed line ending file possible. But none seem to be able to do this. Not even VI/VIM.
I propose to change runtest to gracefully handle this instead.

</details>

<details>
<summary><b>中文翻译</b></summary>

在再次花了很多时间在该死的行结尾之后，我只是 **无法** 修复测试 722 和 724 失败的情况（例如 https://github.com/curl/curl/actions/runs/5904391835/job/16016374849?pr=8805）。

我尝试了许多不同的编辑器来使这个（默认情况下有缺陷！）混合行结束文件成为可能。但似乎没有人能够做到这一点。甚至 VI/VIM 也没有。
我建议更改 runtest 以优雅地处理此问题。

</details>


#### HQ-195 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1685116818

<details open>
<summary><b>英文原文</b></summary>

Edit: Rewrote post.

@bagder I just spend another full day on this. Not the first full day on curl this week, this really must **stop**! 99% of the time i spend on this is just downright annoying grunt work to get the build bots to flip green. Perhaps unsurprisingly, I've had it. We need to change approaches here cause this is just is not going to work anymore. Don't give me the reasoning that i can ask someone else. The issue isn't the IPFS side of things (that works and was working fairly quick after starting this, well over a **year** ago! The curl specifics are blocking me hard now, that's where i need help.

I've added IPFS as protocol, that works and looks better. Yay for that.
But it pulls open a can of issues that i just can't solve anymore, nor should you expect me to. This goes into the depths of adding a new protocol which already lead me through the realm of curlopt, --protocols, curl-config, cmake and configure, and now proto deny options. And i'm sure something else will pop up once i fix that. This does feel like i'm slowly inching towards library-side implementation which you **explicitly** told me **not** to do, it's a tool-side only implementation!

I see two options going forward. Which path would be best in your opinion?

1. Revert back to the state where it was nearly fully working. This is including the string based checks. IPFS and IPNS would be magically supported protocols without curl exposing those protocols as supported. Consequently and option specific to protocols (like disabling) would have no effect on those. I can do this and can finish this patch.

2. We go the full on protocol supported route. It's the best and cleanest way! But it's also the most complex way that i simply won't do anymore. It's a tour throughout the deep corners of curl which really should be left to those knowing best what those curl places are about. In this case i'm reliant on you to help implement the curl tool specifics to get in a acceptable shape.

</details>

<details>
<summary><b>中文翻译</b></summary>

编辑：重写帖子。

@bagder我又花了一整天的时间来处理这个问题。这不是本周第一整天的curl，这真的必须**停止**！我花在这上面的 99% 的时间只是为了让构建机器人变成绿色而进行彻底烦人的繁重工作。也许毫不奇怪，我已经拥有了它。我们需要改变这里的方法，因为这不再起作用了。不要给我理由让我可以问别人。问题不在于 IPFS 方面（在一年多前），它可以工作，并且在启动后运行得相当快！curl 的具体细节现在阻碍了我，这就是我需要帮助的地方。

我添加了 IPFS 作为协议，它工作起来而且看起来更好。是的。
但这打开了一系列我无法解决的问题，你也不应该指望我能解决。这深入到添加一个新协议，它已经引导我完成了curlopt、--protocols、curl-config、cmake 和configure 的领域，现在又介绍了proto Deny 选项。我确信一旦我解决了这个问题，就会出现其他问题。这确实感觉我正在慢慢走向库端实现，你**明确**告诉我**不要**这样做，它只是工具端实现！

我认为未来有两种选择。您认为哪条路最好？

1. 恢复到几乎完全工作的状态。这包括基于字符串的检查。 IPFS 和 IPNS 将成为神奇支持的协议，而无需curl 公开这些协议的支持。因此，特定于协议的选项（例如禁用）不会对这些协议产生影响。我可以做到这一点并且可以完成这个补丁。

2. 我们采用完整的协议支持路线。这是最好、最干净的方法！但这也是最复杂的方法，我根本不会再这样做了。这是一次穿越卷曲深角的游览，真正应该留给那些最了解这些卷曲地方的人。在这种情况下，我依靠您来帮助实现卷曲工具的细节，以获得可接受的形状。

</details>


#### HQ-196 — @bagder [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1685406083

<details open>
<summary><b>英文原文</b></summary>

> I see two options going forward. Which path would be best in your opinion?

My opinion: neither.

1 - it was never "fully working". It has been in a state of gradual development for a long time and I believe the current state is much better than it ever was before.

2 - "full on protocol supported route". That's a completely different and level of effort than this, so that would not take this PR forward at all. That would mean a whole different take.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 我认为未来有两种选择。您认为哪条路最好？

我的意见：都不是。

1 - 它从来没有“完全正常工作”。它长期以来一直处于逐步发展的状态，我相信现在的状态比以前要好得多。

2 - “完全协议支持的路由”。这是与此完全不同的努力水平，因此根本不会推动此 PR 的发展。这将意味着完全不同的看法。

</details>


#### HQ-197 — @bagder [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1685406335

<details open>
<summary><b>英文原文</b></summary>

Don't touch code in `lib/` since this is src-only. And we don't consider it a "built-in" protocol, as that means a protocol that the library supports.

~~~diff
From bada73355e84c9fc48c5f1e45ae32f7ceb2e4786 Mon Sep 17 00:00:00 2001
From: Daniel Stenberg <daniel@haxx.se>
Date: Sun, 20 Aug 2023 23:54:50 +0200
Subject: [PATCH] make tests work again

---
 lib/version.c      | 3 +--
 src/tool_libinfo.c | 6 ++----
 2 files changed, 3 insertions(+), 6 deletions(-)

diff --git a/lib/version.c b/lib/version.c
index ac892adce..47304259e 100644
--- a/lib/version.c
+++ b/lib/version.c
@@ -387,12 +387,11 @@ static const char * const supported_protocols[] = {
   "ws",
 #endif
 #if defined(USE_SSL) && defined(USE_WEBSOCKETS)
   "wss",
 #endif
-  "ipfs",
-  "ipns",
+
   NULL
 };
 
 /*
  * Feature presence run-time check functions.
diff --git a/src/tool_libinfo.c b/src/tool_libinfo.c
index c4b57401a..0bf3a90bf 100644
--- a/src/tool_libinfo.c
+++ b/src/tool_libinfo.c
@@ -49,12 +49,12 @@ const char *proto_http = NULL;
 const char *proto_https = NULL;
 const char *proto_rtsp = NULL;
 const char *proto_scp = NULL;
 const char *proto_sftp = NULL;
 const char *proto_tftp = NULL;
-const char *proto_ipfs = NULL;
-const char *proto_ipns = NULL;
+const char *proto_ipfs = "ipfs";
+const char *proto_ipns = "ipns";
 
 static struct proto_name_tokenp {
   const char   *proto_name;
   const char  **proto_tokenp;
 } const possibly_built_in[] = {
@@ -65,12 +65,10 @@ static struct proto_name_tokenp {
   { "https",    &proto_https },
   { "rtsp",     &proto_rtsp  },
   { "scp",      &proto_scp   },
   { "sftp",     &proto_sftp  },
   { "tftp",     &proto_tftp  },
-  { "ipfs",     &proto_ipfs  },
-  { "ipns",     &proto_ipns  },
   {  NULL,      NULL         }
 };
 
 bool feature_altsvc = FALSE;
 bool feature_brotli = FALSE;
-- 
2.40.1

</details>

<details>
<summary><b>中文翻译</b></summary>

不要触摸 `lib/` 中的代码，因为这是仅限 src 的。我们不认为它是“内置”协议，因为这意味着该库支持的协议。

~~~差异
来自 bada73355e84c9fc48c5f1e45ae32f7ceb2e4786 2001 年 9 月 17 日星期一 00:00:00
来自：丹尼尔·斯坦伯格 <daniel@haxx.se>
日期：2023年8月20日星期日23:54:50 +0200
主题：[PATCH] 让测试再次工作

---
 lib/版本.c | 3+--
 src/tool_libinfo.c | src/tool_libinfo.c | 6++----
 更改了 2 个文件，插入了 3 个（+），删除了 6 个（-）

diff --git a/lib/version.c b/lib/version.c
索引 ac892adce..47304259e 100644
---a/lib/version.c
+++ b/lib/version.c
@@ -387,12 +387,11 @@ static const char * constsupported_protocols[] = {
   “ws”，
 #endif
 #如果已定义(USE_SSL) && 已定义(USE_WEBSOCKETS)
   “wss”，
 #endif
-“ipfs”，
-“IPNS”，
+
   空值
 };
 
 /*
  * 具有运行时检查功能。
diff --git a/src/tool_libinfo.c b/src/tool_libinfo.c
索引 c4b57401a..0bf3a90bf 100644
---a/src/tool_libinfo.c
+++ b/src/tool_libinfo.c
@@ -49,12 +49,12 @@ const char *proto_http = NULL;
 const char *proto_https = NULL;
 const char *proto_rtsp = NULL;
 const char *proto_scp = NULL;
 const char *proto_sftp = NULL;
 const char *proto_tftp = NULL;
-const char *proto_ipfs = NULL;
-const char *proto_ipns = NULL;
+const char *proto_ipfs = "ipfs";
+const char *proto_ipns = "ipns";
 
 静态结构 proto_name_tokenp {
   const char *proto_name;
   const char **proto_tokenp;
 } const 可能内置[] = {
@@ -65,12 +65,10 @@ 静态结构 proto_name_tokenp {
   {“https”，&proto_https }，
   {“rtsp”，&proto_rtsp}，
   {“scp”，&proto_scp}，
   { “sftp”, &proto_sftp },
   {“tftp”，&proto_tftp}，
- {“ipfs”，&proto_ipfs}，
- { "ipns", &proto_ipns },
   { 空，空 }
 };
 
 布尔feature_altsvc = FALSE；
 布尔feature_brotli = FALSE;
-- 
2.40.1

</details>


#### HQ-198 — @bagder [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1685725728

<details open>
<summary><b>英文原文</b></summary>

I forgot a little piece. It also made me realize there is no test case using `ipns://`...

~~~diff
From 377c1dd7b34a9d33d133e9d34a3b316469ada9b6 Mon Sep 17 00:00:00 2001
From: Daniel Stenberg <daniel@haxx.se>
Date: Mon, 21 Aug 2023 08:26:17 +0200
Subject: [PATCH] oops

---
 src/tool_libinfo.c | 6 ++++++
 1 file changed, 6 insertions(+)

diff --git a/src/tool_libinfo.c b/src/tool_libinfo.c
index 0bf3a90bf..c0c60ba8c 100644
--- a/src/tool_libinfo.c
+++ b/src/tool_libinfo.c
@@ -202,7 +202,13 @@ const char *proto_token(const char *proto)
   if(!proto)
     return NULL;
   for(builtin = built_in_protos; *builtin; builtin++)
     if(curl_strequal(*builtin, proto))
       break;
+  if(!*builtin) {
+    if(curl_strequal("ipfs", proto))
+      return proto_ipfs;
+    else if(curl_strequal("ipns", proto))
+      return proto_ipns;
+  }
   return *builtin;
 }
-- 
2.40.1

</details>

<details>
<summary><b>中文翻译</b></summary>

我忘记了一小块。这也让我意识到没有使用“ipns://”的测试用例......

~~~差异
来自 377c1dd7b34a9d33d133e9d34a3b316469ada9b6 2001 年 9 月 17 日星期一 00:00:00
来自：丹尼尔·斯坦伯格 <daniel@haxx.se>
日期：2023 年 8 月 21 日星期一 08:26:17 +0200
主题：[补丁] 哎呀

---
 src/tool_libinfo.c | src/tool_libinfo.c | 6 ++++++
 更改了 1 个文件，插入了 6 次(+)

diff --git a/src/tool_libinfo.c b/src/tool_libinfo.c
索引 0bf3a90bf..c0c60ba8c 100644
---a/src/tool_libinfo.c
+++ b/src/tool_libinfo.c
@@ -202,7 +202,13 @@ const char *proto_token(const char *proto)
   如果（！原型）
     返回空值；
   for(内置=built_in_protos; *内置;内置++)
     if(curl_strequal(*内置, 原型))
       打破；
+ if(!*内置) {
+ if(curl_strequal("ipfs", 原型))
+ 返回 proto_ipfs；
+ else if(curl_strequal("ipns", 原型))
+返回proto_ipns；
+ }
   返回*内置；
 }
-- 
2.40.1

</details>


#### HQ-199 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1685742791

<details open>
<summary><b>英文原文</b></summary>

> I forgot a little piece. 

Yup, the build nodes discovered that ;)
I just changed it but in url_proto instead. It seems cleaner there imho as all the info is already there, just need to prevent proto_token form running and doing my own. It also keeps proto_token dedicated to build-in tokens. See the [diff](https://github.com/curl/curl/pull/8805/commits/f337ed5a56fd3d46bc9563f3a07def4fb7be5f50).

> It also made me realize there is no test case using ipns://...

Not one more test is added by me till this thing is green with all that there currently is w.r.t. tests.
Adding ipns after that is easy as it's literally repeating a test but string-replace ipfs with ipns. From a curl point of view nothing is different besides the name.
Also a solution for the line endings still needs to be found.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 我忘记了一小部分。 

是的，构建节点发现了这一点；）
我只是改变了它，但是在 url_proto 中。恕我直言，它看起来更干净，因为所有信息都已经在那里，只需要防止 proto_token 表单运行并执行我自己的操作。它还使 proto_token 专用于内置令牌。请参阅[差异](https://github.com/curl/curl/pull/8805/commits/f337ed5a56fd3d46bc9563f3a07def4fb7be5f50)。

> 这也让我意识到没有使用 ipns:// 的测试用例...

在这个东西变成绿色并包含当前所有内容之前，我不会再添加任何测试。测试。
之后添加 ipns 很容易，因为它实际上是重复测试，但用 ipns 字符串替换 ipfs。从卷曲的角度来看，除了名称之外没有什么不同。
此外，仍然需要找到行结尾的解决方案。

</details>


#### HQ-200 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1688293195

<details open>
<summary><b>英文原文</b></summary>

@bagder I'm stuck on the testcases.

There's 6 failing checks.
2 of which are freebsd install failures. Ignoring them, nothing i can do there.
Then there are 2 AppVeyor nodes:
[Failing on test 1056](https://ci.appveyor.com/project/curlorg/curl/builds/47839297/job/96of2d4y2knjynbk)
[Failing on test 2600](https://ci.appveyor.com/project/curlorg/curl/builds/47839297/job/a2xr4m8r4cnisq9t)
Neither of those seem related to this change. Can you confirm that?

Lastly there is 1 node [failing on test 722 and 724](https://github.com/curl/curl/actions/runs/5922827107/job/16057395885?pr=8805), this is the line endings issue i **can't solve**, it needs mixed line endings which i can't make. How can we proceed with that one?

Those are 5 nodes, not 6. [Number 6 is the AppVoyor CI page itself](https://ci.appveyor.com/project/curlorg/curl/builds/47839297) listing the failed nodes.

Do you agree that those 6 failing nodes are of no concern and i can consider them as green or non-existent?
If so then i'll add 1 or 2 tests for IPNS.

</details>

<details>
<summary><b>中文翻译</b></summary>

@bagder我被困在测试用例上。

有6项检查不合格。
其中2个是freebsd安装失败。忽略他们，我无能为力。
然后有2个AppVeyor节点：
[测试 1056 失败](https://ci.appveyor.com/project/curlorg/curl/builds/47839297/job/96of2d4y2knjynbk)
[测试 2600 失败](https://ci.appveyor.com/project/curlorg/curl/builds/47839297/job/a2xr4m8r4cnisq9t)
这些似乎都与此更改无关。你能证实吗？

最后有1个节点[测试722和724失败](https://github.com/curl/curl/actions/runs/5922827107/job/16057395885?pr=8805)，这是我**无法解决**的行结尾问题，它需要我无法制作的混合行结尾。我们该如何继续呢？

这些是 5 个节点，而不是 6 个。[数字 6 是 AppVoyor CI 页面本身](https://ci.appveyor.com/project/curlorg/curl/builds/47839297) 列出了失败的节点。

您是否同意这 6 个故障节点无关紧要，我可以将它们视为绿色或不存在？
如果是这样，那么我将为 IPNS 添加 1 或 2 个测试。

</details>


#### HQ-201 — @dfandrich [Testing]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1688727924

<details open>
<summary><b>英文原文</b></summary>

Test 1056 is known to fail on many Appveyor builds, but the failure is normally marked to be hidden. Test 2600 is known to be flaky, but commit 86274163 was just submitted yesterday to fix that.

Here's a [summary](https://htmlpreview.github.io/?https://gist.githubusercontent.com/dfandrich/59469e98ead6d538443a47d1c6f3428f/raw/f54765acf770f8f12618e644c4ecf09c3f3f9a36/pr8805-analysis.html) of the latest PR generated with an experimental tool I wrote. The first of the two status columns shows the current status of tests on master, the second one shows results of your PR. That shows that the *autotools, msys2, Debug, no SSL* test is already failing in builds on master, so it can be ignored. The *CMake, VS2010, Debug x64, no SSL, Static* build isn't showing in my summary; I'll have to figure out why. But, it's test 2600 so likely to be a known failure of that (now formerly?) flaky test. The FreeBSD failures are unrelated.

I don't see anything else other than the Hyper failures you've already identified. Those might be trickier than the others if Hyper is involved since it short-circuits many of the normal code paths in curl.

</details>

<details>
<summary><b>中文翻译</b></summary>

已知测试 1056 在许多 Appveyor 版本上都会失败，但该失败通常被标记为隐藏。已知测试 2600 不稳定，但昨天刚刚提交了提交 86274163 来修复该问题。

这是一个[摘要](https://htmlpreview.github.io/?https://gist.githubusercontent.com/dfandrich/59469e98ead6d538443a47d1c6f3428f/raw/f54765acf770f8f12618e644c4ecf09c3f3f9a36/pr8805-analysis.html)使用我编写的实验工具生成的最新 PR。两个状态列中的第一个显示 master 上测试的当前状态，第二个显示 PR 的结果。这表明 *autotools、msys2、Debug、no SSL* 测试在 master 上的构建中已经失败，因此可以忽略它。 *CMake、VS2010、调试 x64、无 SSL、静态* 构建未显示在我的摘要中；我得找出原因。但是，测试 2600 很可能是该（现在以前？）不稳定测试的已知失败。 FreeBSD 的故障与此无关。

除了您已经确定的 Hyper 故障之外，我没有看到任何其他内容。如果涉及到 Hyper，这些可能会比其他更棘手，因为它会短路curl 中的许多正常代码路径。

</details>


#### HQ-202 — @vszakats [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1688745602

<details open>
<summary><b>英文原文</b></summary>

Commit 862741637bd31f7c621a988e47c5452ebbb58cb4 introduced a regression for AppVeyor msys/cygwin Debug builds, so those 2600 failures can be safely ignored for now. Ref: https://github.com/curl/curl/pull/11690#issuecomment-1687228076

</details>

<details>
<summary><b>中文翻译</b></summary>

Commit 862741637bd31f7c621a988e47c5452ebbb58cb4 引入了 AppVeyor msys/cygwin 调试版本的回归，因此现在可以安全地忽略这 2600 个失败。参考：https://github.com/curl/curl/pull/11690#issuecomment-1687228076

</details>


#### HQ-203 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1688852829

<details open>
<summary><b>英文原文</b></summary>

Thank you @dfandrich and @vszakats for the details!
Good to know the line endings are in fact the sole case needing fixing.

I give up though.

**I JUST DON'T KNOW IT ANYMORE!**

I just pushed a `test722` with mixed line endings and `crlf="yes"`, it had CRLF in the protocol section. That failed.
So now i reverted to just unix and `crlf="no"`. In both cases it gives me this exact same output.
```
=== Start of file check-expected
 HTTP/1.1 200 OK[LF]
 Date: Tue, 09 Nov 2010 14:49:00 GMT[LF]
 Server: test-server/fake[LF]
 Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT[LF]
 ETag: "21025-dc7-39462498"[LF]
 Accept-Ranges: bytes[LF]
 Content-Length: 21[LF]
 Connection: close[LF]
 Content-Type: text/plain[LF]
 Funny-head: yesyes[LF]
 [LF]
 Hello curl from IPFS[LF]
=== End of file check-expected
=== Start of file check-generated
 HTTP/1.1 200 OK[CR][LF]
 Date: Tue, 09 Nov 2010 14:49:00 GMT[CR][LF]
 Server: test-server/fake[CR][LF]
 Last-Modified: Tue, 13 Jun 2000 12:10:00 GMT[CR][LF]
 ETag: "21025-dc7-39462498"[CR][LF]
 Accept-Ranges: bytes[CR][LF]
 Content-Length: 21[CR][LF]
 Connection: close[CR][LF]
 Content-Type: text/plain[CR][LF]
 Funny-head: yesyes[CR][LF]
 [CR][LF]
 Hello curl from IPFS[LF]
=== End of file check-generated
```

The test file is unix (LF) so why is this damned test so freaking persistent in not doing what i tell it to do.

I'm out of solutions to fix. Stuck.
If anyone has a solution, i'd be happy to try it otherwise this pr falls apart because of stupid line endings.

</details>

<details>
<summary><b>中文翻译</b></summary>

感谢@dfandrich 和@vszakats 提供详细信息！
很高兴知道行尾实际上是唯一需要修复的情况。

不过我还是放弃了。

**我只是不再知道了！**

我刚刚推送了一个带有混合行结尾和 crlf="yes"` 的 `test722`，它在协议部分有 CRLF。那失败了。
所以现在我恢复到只有unix和`crlf =“no”`。在这两种情况下，它都给了我完全相同的输出。
````
=== 需要检查文件开头
 HTTP/1.1 200 正常[LF]
 日期： 2010 年 11 月 9 日，星期二 14:49:00 GMT[LF]
 服务器：测试服务器/假[LF]
 最后修改时间：2000 年 6 月 13 日星期二 12:10:00 GMT[LF]
 ETag：“21025-dc7-39462498”[LF]
 接受范围：字节[LF]
 内容长度：21[LF]
 连接：关闭[LF]
 内容类型：文本/纯文本[LF]
 搞笑头：yeyes[LF]
 [低频]
 你好，来自 IPFS 的卷曲[LF]
=== 需要检查文件结尾
=== 文件开头检查生成
 HTTP/1.1 200 正常[CR][LF]
 日期： 2010 年 11 月 9 日，星期二 14:49:00 GMT[CR][LF]
 服务器：测试服务器/假[CR][LF]
 最后修改时间：2000 年 6 月 13 日星期二 12:10:00 GMT[CR][LF]
 ETag：“21025-dc7-39462498”[CR][LF]
 接受范围：字节[CR][LF]
 内容长度：21[CR][LF]
 连接：关闭[CR][LF]
 内容类型：文本/纯文本[CR][LF]
 搞笑头： yesyes[CR][LF]
 [CR][LF]
 你好，来自 IPFS 的卷曲[LF]
=== 文件结尾检查生成
````

测试文件是unix（LF），所以为什么这个该死的测试如此顽固地不做我告诉它做的事情。

我没有解决方案来解决。卡住。
如果有人有解决方案，我很乐意尝试，否则这个公关会因为愚蠢的行结尾而崩溃。

</details>


#### HQ-204 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1688978262

<details open>
<summary><b>英文原文</b></summary>

This is a all-green build (in my books).
I added a new test for IPNS (test 727), it's a copy of test 722. As both protocols work - for curl - in exactly the same way, all we need to test is if the protocol works. It does. Any specifics it can fail on would be in relation to the gateway but those would fail for IPFS too so i didn't see a need to duplicate all these tests.

I added the test 722, 724 and 727 to the disable list for hyper. I'm out of ideas and not going to work on getting it fixed on there anymore. If anyone else feels strongly about fixing it, step up, else this will be it.

Depending on feedback, i'll wait for at most a day or 2 before rebasing this branch and merging it all in 1 commit.

</details>

<details>
<summary><b>中文翻译</b></summary>

这是一个全绿色构建（在我的书中）。
我为 IPNS 添加了一个新的测试（测试 727），它是测试 722 的副本。由于两种协议都以完全相同的方式工作（对于curl），我们需要测试的是协议是否工作。确实如此。它可能失败的任何细节都与网关有关，但对于 IPFS 来说这些也会失败，所以我认为没有必要重复所有这些测试。

我将测试 722、724 和 727 添加到 hyper 的禁用列表中。我已经没有主意了，不再致力于将其修复在那里。如果其他人强烈想要修复它，请站出来，否则就这样了。

根据反馈，我最多会等待一两天，然后再重新调整该分支并将其全部合并到一次提交中。

</details>


#### HQ-205 — @markg85 [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1691567772

<details open>
<summary><b>英文原文</b></summary>

Pulled changes, rebased and flattened to 1 commit.
Ready to get pulled into upstream.

</details>

<details>
<summary><b>中文翻译</b></summary>

拉取更改、重新调整基础并扁平化为 1 次提交。
准备好被拉入上游。

</details>


#### HQ-206 — @bagder [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1697575675

<details open>
<summary><b>英文原文</b></summary>

This is a new feature so it needs the feature window to be open to be allowed merge. It opens again on September 23 if things go as planned.

</details>

<details>
<summary><b>中文翻译</b></summary>

这是一项新功能，因此需要打开功能窗口才能允许合并。如果一切按计划进行，将于 9 月 23 日再次开放。

</details>


#### HQ-207 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1697598366

<details open>
<summary><b>英文原文</b></summary>

Anything i need to do to make this ready-to-merge once the feature window is open?
All i can think of is potentially the version number? Would that be 8.2.3 or 8.3.0?
Anything else?

</details>

<details>
<summary><b>中文翻译</b></summary>

一旦功能窗口打开，我需要做什么才能使其准备好合并？
我能想到的可能就是版本号？是 8.2.3 还是 8.3.0？
还要别的吗？

</details>


#### HQ-208 — @markg85 [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1717446600

<details open>
<summary><b>英文原文</b></summary>

**Anything?**

I don't want to end up in the situation where the merge window opens and a little bit of feedback at that point causing it to be delayed. Please review it with an "is it ready to merge?" hat on.

</details>

<details>
<summary><b>中文翻译</b></summary>

**有什么吗？**

我不想最终陷入合并窗口打开并且当时有一点反馈导致其延迟的情况。请用“准备好合并了吗？”来检查它。戴上帽子。

</details>


#### HQ-209 — @markg85 [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1731552071

<details open>
<summary><b>英文原文</b></summary>

Thank you for the feedback @lidel Will get that spell bot to play nice on it too ;)

</details>

<details>
<summary><b>中文翻译</b></summary>

感谢您的反馈@lidel 也会让拼写机器人发挥出色;)

</details>


#### HQ-210 — @markg85 [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1732287142

<details open>
<summary><b>英文原文</b></summary>

That's so awesome @bagder ! :D Thank you!
Can't wait for that that next curl release, that's gonna be a good one :)

</details>

<details>
<summary><b>中文翻译</b></summary>

太棒了@bagder！谢谢！
等不及下一个卷曲版本了，那将是一个很好的版本:)

</details>


#### HQ-211 — @bitplane [Documentation]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1744110598

<details open>
<summary><b>英文原文</b></summary>

Does this make use of an env variable for the gateway URL? I couldn't see it on the docs site. If it did then it'd be useable in all the tools and scripts that use curl under the hood by simply setting the variable beforehand, and as there's 2 million commits on GitHub that reference curl so that's IPFS in a lot of places. Is there a standard variable for the IPFS gateway?

</details>

<details>
<summary><b>中文翻译</b></summary>

完毕。我过去曾这样做过，但失败了，因为我找不到定义支持协议的实际列表的位置。现在发现，我们将尽可能地用这种方法修复构建。干净多了。

</details>


#### HQ-212 — @markg85 [Documentation]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1744679817

<details open>
<summary><b>英文原文</b></summary>

> Does this make use of an env variable for the gateway URL? I couldn't see it on the docs site. If it did then it'd be useable in all the tools and scripts that use curl under the hood by simply setting the variable beforehand, and as there's 2 million commits on GitHub that reference curl so that's IPFS in a lot of places. Is there a standard variable for the IPFS gateway?

Yes!
See https://curl.se/docs/ipfs.html Anything containing `IPFS_GATEWAY` is what you're looking for. Set that environment variable to a gateway and you're good to go.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 这是否使用网关 URL 的环境变量？我在文档网站上看不到它。如果确实如此，那么只需预先设置变量，它就可以在所有使用curl的工具和脚本中使用，并且由于GitHub上有200万次提交引用了curl，所以很多地方都是IPFS。 IPFS网关有标准变量吗？

是的！
请参阅 https://curl.se/docs/ipfs.html 任何包含“IPFS_GATEWAY”的内容都是您要寻找的内容。将该环境变量设置为网关，然后就可以开始了。

</details>


#### HQ-213 — @bitplane [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1745557474

<details open>
<summary><b>英文原文</b></summary>

Sorry! I was on my phone and find in page mustn't have been working. This is a great addition to curl, kudos! Next step wget, requests, http.client? :)

</details>

<details>
<summary><b>中文翻译</b></summary>

对不起！我在手机上发现页面一定不起作用。这是对curl 的一个很好的补充，值得称赞！下一步 wget、请求、http.client？ :)

</details>


#### HQ-214 — @markg85 [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1745782422

<details open>
<summary><b>英文原文</b></summary>

@bitplane One of these: https://github.com/ipfs/integrations/issues
If you have others applications where you think IPFS support makes sense, add an issue there.

</details>

<details>
<summary><b>中文翻译</b></summary>

@bitplane 其中之一：https://github.com/ipfs/integrations/issues
如果您认为 IPFS 支持有意义的其他应用程序，请在那里添加问题。

</details>


#### HQ-215 — @marek22k [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1747054360

<details open>
<summary><b>英文原文</b></summary>

It is said that the authenticity of the response can be verified by a hash. Does curl do this as well?

</details>

<details>
<summary><b>中文翻译</b></summary>

据说可以通过哈希来验证响应的真实性。卷曲也能做到这一点吗？

</details>


#### HQ-216 — @markg85 [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1747201344

<details open>
<summary><b>英文原文</b></summary>

> It is said that the authenticity of the response can be verified by a hash. Does curl do this as well?

No.

Curl just gets the data from IPFS (through a gateway).
If you use a local gateway then that data is already "automatically verified" just by how a local gateway gets the data.

If you use a public gateway then you don't have this guarantee because you don't know what's running behind the gateway. Then you're in [CAR](https://ipld.io/docs/motivation/benefits-of-content-addressing/) land where you can verify the data is as you'd expect it to be, [this](https://web3.storage/docs/how-tos/work-with-car-files/) explains it.

**You should use a local gateway!**

</details>

<details>
<summary><b>中文翻译</b></summary>

> 据说可以通过哈希来验证响应的真实性。卷曲也能做到这一点吗？

不。

Curl 只是从 IPFS 获取数据（通过网关）。
如果您使用本地网关，那么该数据已经通过本地网关获取数据的方式“自动验证”。

如果您使用公共网关，则您没有此保证，因为您不知道网关后面正在运行什么。然后你就在[CAR](https://ipld.io/docs/motivation/benefits-of-content-addressing/)土地上，你可以验证数据是否符合你的预期，[this](https://web3.storage/docs/how-tos/work-with-car-files/)对此进行了解释。

**您应该使用本地网关！**

</details>


#### HQ-217 — @marek22k [Bug]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1747228277

<details open>
<summary><b>英文原文</b></summary>

Then why is there a "Verifiable responses" section? That sounds a lot like curl verifying that for more. Maybe you should write that clearly there?

</details>

<details>
<summary><b>中文翻译</b></summary>

那么为什么会有“可验证的响应”部分呢？这听起来很像curl 验证更多内容。也许你应该在那里写清楚？

</details>


#### HQ-218 — @markg85 [Documentation]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-1747238063

<details open>
<summary><b>英文原文</b></summary>

> Then why is there a "Verifiable responses" section? 

It literally says: 
> the user is able to fetch raw content-addressed data and [perform hash verification themselves](https://docs.ipfs.tech/reference/http/gateway/#trustless-verifiable-retrieval).

With that clickable link included to explain how to do just that. Care to elaborate what's not clear about that?

</details>

<details>
<summary><b>中文翻译</b></summary>

> 那么为什么会有“可验证的响应”部分呢？ 

它的字面意思是： 
> 用户能够获取原始内容寻址数据并[自己执行哈希验证](https://docs.ipfs.tech/reference/http/gateway/#trustless-verABLE-retrieval)。

包含可点击的链接来解释如何做到这一点。介意详细说明一下不清楚的地方吗？

</details>


#### HQ-219 — @reardonia [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-2335354190

<details open>
<summary><b>英文原文</b></summary>

Is there a reason this is not under the control of enable/disable switches?  Not sure I've ever seen a protocol added to curl that is forced into build.

</details>

<details>
<summary><b>中文翻译</b></summary>

这是否不受启用/禁用开关的控制？  不确定我是否见过添加到curl 中并强制构建的协议。

</details>


#### HQ-220 — @bagder [Other]

- 类型: PR 对话评论
- https://github.com/curl/curl/pull/8805#issuecomment-2335365120

<details open>
<summary><b>英文原文</b></summary>

No particular reason no, other than that this is a "protocol" only supported by the command line tool and special in the way how it is just a "translation" into HTTP(S).

</details>

<details>
<summary><b>中文翻译</b></summary>

没有什么特别的原因，除了这是一个仅受命令行工具支持的“协议”，并且其特殊之处在于它只是“翻译”到 HTTP(S) 的方式。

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

*报告由 PR Review Analyzer 生成 • [curl/curl#8805](https://github.com/curl/curl/pull/8805)*

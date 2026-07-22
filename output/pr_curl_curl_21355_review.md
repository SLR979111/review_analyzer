# PR Review Analysis Report

**Generated:** 2026-07-22 14:46:44

## PR Overview

| Field | Value |
|-------|-------|
| **Title** | [tool: add a retry delay for all transfers to the same host on http error 429](https://github.com/curl/curl/pull/21355) |
| **Author** | @htasta2 |
| **State** | open |
| **Created** | 2026-04-17T10:46:19Z |
| **Total Comments** | 55 |

### Description

Don't start new transfers to the same host if this host has returned a 429 error.

The --retry-delay setting is used for all transfers to the same host on error 429.

## Comment Statistics

| Category | Count | Percentage |
|----------|-------|------------|
| 🐛 Bug | 14 | 25.5% |
| 🎨 Style | 2 | 3.6% |
| 🏷️ Naming | 1 | 1.8% |
| ⚡ Performance | 4 | 7.3% |
| 🏗️ Design | 2 | 3.6% |
| 🧪 Testing | 4 | 7.3% |
| 📝 Documentation | 3 | 5.5% |
| 💬 Other | 25 | 45.5% |

### Distribution

🐛 **Bug** (14): ██████████
🎨 **Style** (2): █
🏷️ **Naming** (1): 
⚡ **Performance** (4): ██
🏗️ **Design** (2): █
🧪 **Testing** (4): ██
📝 **Documentation** (3): ██
💬 **Other** (25): ██████████████████

## Review Comments by Category

- [🐛 Bug](#bug) (14 comments)
- [🎨 Style](#style) (2 comments)
- [🏷️ Naming](#naming) (1 comments)
- [⚡ Performance](#performance) (4 comments)
- [🏗️ Design](#design) (2 comments)
- [🧪 Testing](#testing) (4 comments)
- [📝 Documentation](#documentation) (3 comments)
- [💬 Other](#other) (25 comments)

### 🐛 Bug

*14 comments*

---
#### #1 — @bagder

- **Review URL:** https://github.com/curl/curl/pull/21355#pullrequestreview-4404912516
- **Posted:** 2026-06-01T21:49:39Z

<details open>
<summary><b>Original (English)</b></summary>

A primary reason for the revert was the complaint on lifetime management. The 429 list may live longer than the individual transfers so the origin pointers might then point to freed memory. Won't they?

</details>

<details>
<summary><b>中文翻译</b></summary>

恢复的主要原因是对终身管理的投诉。 429 列表的生存时间可能比单独的传输更长，因此原始指针可能指向已释放的内存。他们不会吗？

</details>

---
#### #2 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 635
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3108614248
- **Posted:** 2026-04-20T06:15:15Z

<details open>
<summary><b>Original (English)</b></summary>

This function is fallible, like in low memory situations. You need to check that you actually get a hostname back.

</details>

<details>
<summary><b>中文翻译</b></summary>

这个函数是容易出错的，比如在内存不足的情况下。您需要检查您是否确实获得了主机名。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -523,6 +623,21 @@ static CURLcode retrycheck(struct OperationConfig *config,
       /* no retry */
       return CURLE_OK;
     per->retry_remaining--;
+    per->num_retries++;
+    *delayms = sleeptime;
+
+    /* The retry delay for 429 applies to all requests to the same host.
+       Update the global 429 delay list for this host. */
+    if(is_http_429_error) {
+      char *host = NULL;
+      CURLU *hurl = curl_url();
+      curl_url_set(hurl, CURLUPART_URL, per->url, CURLU_GUESS_SCHEME);
+      curl_url_get(hurl, CURLUPART_HOST, &host, CURLU_URLDECODE);
```

</details>

---
#### #3 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 328
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3115400847
- **Posted:** 2026-04-21T06:11:41Z

<details open>
<summary><b>Original (English)</b></summary>

Merging the different URL parts without separators brings a tiny risk for wrong matches when the host is a numerical IPv4 address.

Both `http://127.0.0.18:88`  and `http://127.0.0.1:888`  becomes `127.0.0.1888http`...

</details>

<details>
<summary><b>中文翻译</b></summary>

当主机是数字 IPv4 地址时，合并不带分隔符的不同 URL 部分会带来微小的错误匹配风险。

`http://127.0.0.18:88` 和 `http://127.0.0.1:888` 都变成 `127.0.0.1888http`...

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of hosts and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given host.
+ * If the host is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
+
+  /* if there is no list yet we create a new list */
+  if(!list) {
+    new_item = curlx_malloc(sizeof(struct curl_429_list));
+    if(!new_item)
+      return NULL;
+
+    new_item->origin = curlx_strdup(origin);
+    new_item->startat = startat;
+    new_item->next = NULL;
+    return new_item;
+  }
+
+  /* loop through the list to check if we already got this host */
+  item = list;
+  do {
+    if(curl_strequal(item->origin, origin)) {
+      item->startat = startat;
+      return list;
+    }
+    last_item = item;
+    item = item->next;
+  } while(item);
+
+  /* host was not found so we create a new item and append it to the list */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+
+  new_item->origin = curlx_strdup(origin);
+  new_item->startat = startat;
+  new_item->next = NULL;
+  last_item->next = new_item;
+  return list;
+}
+
+/*
+ * Check the list if it contains the given host and return it.
+ * Returns NULL if the host was not found in the list.
+ */
+static struct curl_429_list *curl_429_delay_get(struct curl_429_list *list,
+                                                const char *origin)
+{
+  struct curl_429_list *item = list;
+
+  /* loop through the list to find this host */
+  while(item) {
+    if(curl_strequal(item->origin, origin)) {
+      return item;
+    }
+    item = item->next;
+  }
+
+  return NULL; /* host not found */
+}
+
+/* Free all the elements and their data. */
+static void curl_429_delay_free_all(struct curl_429_list *list)
+{
+  struct curl_429_list *next;
+  struct curl_429_list *item;
+
+  if(!list)
+    return;
+
+  item = list;
+  do {
+    next = item->next;
+    curlx_safefree(item->origin);
+    curlx_free(item);
+    item = next;
+  } while(next);
+}
+
+/*
+ * extract the scheme, host and port from the URL and write it to porigin
+ * porigin needs to be freed by the user of this function
+ */
+static CURLcode origin_from_url(const char *url, char **porigin)
+{
+  char *host = NULL;
+  char *port = NULL;
+  char *scheme = NULL;
+  char *origin = NULL;
+  size_t len_host = 0;
+  size_t len_port = 0;
+  size_t len_scheme = 0;
+  size_t len_origin = 0;
+  CURLUcode uerr;
+  CURLU *uh = curl_url();
+
+  uerr = curl_url_set(uh, CURLUPART_URL, url, CURLU_GUESS_SCHEME);
+  if(uerr)
+    return urlerr_cvt(uerr);
+  uerr = curl_url_get(uh, CURLUPART_HOST, &host, CURLU_URLDECODE);
+  if(uerr)
+    return urlerr_cvt(uerr);
+  uerr = curl_url_get(uh, CURLUPART_PORT, &port, CURLU_DEFAULT_PORT);
+  if(uerr)
+    return urlerr_cvt(uerr);
+  uerr = curl_url_get(uh, CURLUPART_SCHEME, &scheme, CURLU_DEFAULT_SCHEME);
+  if(uerr)
+    return urlerr_cvt(uerr);
+
+  len_host = strlen(host);
+  len_port = strlen(port);
+  len_scheme = strlen(scheme);
+  len_origin = len_host + len_port + len_scheme;
+  *porigin = curlx_malloc(len_origin + 1);
+  origin = *porigin;
+  if(!origin) {
+    curl_url_cleanup(uh);
+    return CURLE_OUT_OF_MEMORY;
+  }
+  memcpy(origin, host, len_host);
+  memcpy(origin + len_host, port, len_port);
+  memcpy(origin + len_host + len_port, scheme, len_scheme);
```

</details>

---
#### #4 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 314
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3115406414
- **Posted:** 2026-04-21T06:13:05Z

<details open>
<summary><b>Original (English)</b></summary>

When one of the later calls in this chain fails and the earlier ones succeed, it leaks the memory for those pointers when it returns error. Maybe do a goto error where it frees them all?

</details>

<details>
<summary><b>中文翻译</b></summary>

当该链中后面的调用之一失败而前面的调用成功时，它会在返回错误时泄漏这些指针的内存。也许会犯一个 goto 错误，释放它们？

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of hosts and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given host.
+ * If the host is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
+
+  /* if there is no list yet we create a new list */
+  if(!list) {
+    new_item = curlx_malloc(sizeof(struct curl_429_list));
+    if(!new_item)
+      return NULL;
+
+    new_item->origin = curlx_strdup(origin);
+    new_item->startat = startat;
+    new_item->next = NULL;
+    return new_item;
+  }
+
+  /* loop through the list to check if we already got this host */
+  item = list;
+  do {
+    if(curl_strequal(item->origin, origin)) {
+      item->startat = startat;
+      return list;
+    }
+    last_item = item;
+    item = item->next;
+  } while(item);
+
+  /* host was not found so we create a new item and append it to the list */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+
+  new_item->origin = curlx_strdup(origin);
+  new_item->startat = startat;
+  new_item->next = NULL;
+  last_item->next = new_item;
+  return list;
+}
+
+/*
+ * Check the list if it contains the given host and return it.
+ * Returns NULL if the host was not found in the list.
+ */
+static struct curl_429_list *curl_429_delay_get(struct curl_429_list *list,
+                                                const char *origin)
+{
+  struct curl_429_list *item = list;
+
+  /* loop through the list to find this host */
+  while(item) {
+    if(curl_strequal(item->origin, origin)) {
+      return item;
+    }
+    item = item->next;
+  }
+
+  return NULL; /* host not found */
+}
+
+/* Free all the elements and their data. */
+static void curl_429_delay_free_all(struct curl_429_list *list)
+{
+  struct curl_429_list *next;
+  struct curl_429_list *item;
+
+  if(!list)
+    return;
+
+  item = list;
+  do {
+    next = item->next;
+    curlx_safefree(item->origin);
+    curlx_free(item);
+    item = next;
+  } while(next);
+}
+
+/*
+ * extract the scheme, host and port from the URL and write it to porigin
+ * porigin needs to be freed by the user of this function
+ */
+static CURLcode origin_from_url(const char *url, char **porigin)
+{
+  char *host = NULL;
+  char *port = NULL;
+  char *scheme = NULL;
+  char *origin = NULL;
+  size_t len_host = 0;
+  size_t len_port = 0;
+  size_t len_scheme = 0;
+  size_t len_origin = 0;
+  CURLUcode uerr;
+  CURLU *uh = curl_url();
+
+  uerr = curl_url_set(uh, CURLUPART_URL, url, CURLU_GUESS_SCHEME);
+  if(uerr)
+    return urlerr_cvt(uerr);
+  uerr = curl_url_get(uh, CURLUPART_HOST, &host, CURLU_URLDECODE);
+  if(uerr)
+    return urlerr_cvt(uerr);
+  uerr = curl_url_get(uh, CURLUPART_PORT, &port, CURLU_DEFAULT_PORT);
+  if(uerr)
+    return urlerr_cvt(uerr);
+  uerr = curl_url_get(uh, CURLUPART_SCHEME, &scheme, CURLU_DEFAULT_SCHEME);
+  if(uerr)
+    return urlerr_cvt(uerr);
```

</details>

---
#### #5 — @Copilot

- **File:** `src/tool_operate.c`
- **Line:** 684
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3167889461
- **Posted:** 2026-04-30T12:27:24Z

<details open>
<summary><b>Original (English)</b></summary>

`retrycheck()` updates the global 429 delay list before the retry preparation steps that can still fail (eg `fflush()`, `toolx_ftruncate()`, `fseek()`) and return a hard error. In those failure cases, no retry will happen, but other transfers may still get delayed due to the already-updated `http_429_list`. Consider updating the 429 list only after all retry preparation succeeds (ie just before returning `CURLE_OK` for the retry).

</details>

<details>
<summary><b>中文翻译</b></summary>

`retrycheck()` 在重试准备步骤之前更新全局 429 延迟列表，这些步骤仍然可能失败（例如 `fflush()`、`toolx_ftruncate()`、`fseek()`）并返回硬错误。在这些失败情况下，不会发生重试，但由于已经更新的“http_429_list”，其他传输可能仍会延迟。仅在所有重试准备成功之后（即在重试返回“CURLE_OK”之前）才考虑更新 429 列表。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -523,6 +673,17 @@ static CURLcode retrycheck(struct OperationConfig *config,
       /* no retry */
       return CURLE_OK;
     per->retry_remaining--;
+    per->num_retries++;
+    *delayms = sleeptime;
+
+    /* The retry delay for 429 applies to all requests to the same host.
+       Update the global 429 delay list for this host. */
+    if(http_error == 429) {
+      http_429_list = curl_429_delay_set(http_429_list,
+                                         per->origin, *delayms);
+      if(!http_429_list)
+        return CURLE_OUT_OF_MEMORY;
+    }
```

</details>

---
#### #6 — @Copilot

- **File:** `src/tool_operate.c`
- **Line:** 1588
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3167889522
- **Posted:** 2026-04-30T12:27:24Z

<details open>
<summary><b>Original (English)</b></summary>

`per->origin` is computed from the initial URL during `create_single()`, but HTTP 429 can be received after redirects when `--location` is used. In that case the host that returned 429 may differ from the initially parsed origin, and the shared delay would be applied to the wrong host. Consider basing the origin key on `CURLINFO_EFFECTIVE_URL` at the time the 429 is observed (or otherwise updating `per->origin` when the effective URL changes).

</details>

<details>
<summary><b>中文翻译</b></summary>

`per->origin` 是在 `create_single()` 期间根据初始 URL 计算的，但是当使用 `--location` 时，可以在重定向后收到 HTTP 429。在这种情况下，返回 429 的主机可能与最初解析的源不同，并且共享延迟将应用于错误的主机。考虑在观察到 429 时将原始密钥基于“CURLINFO_EFFECTIVE_URL”（或者在有效 URL 更改时更新“per->origin”）。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -1423,6 +1582,11 @@ static CURLcode create_single(struct OperationConfig *config,
     if(!per->url)
       break;
 
+    /* store the origin in the per transfer struct for 429 delay checks */
+    result = set_per_transfer_origin(per->url, &per->origin);
+    if(result)
+      return result;
```

</details>

---
#### #7 — @Copilot

- **File:** `src/tool_operate.c`
- **Line:** 222
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3167889592
- **Posted:** 2026-04-30T12:27:25Z

<details open>
<summary><b>Original (English)</b></summary>

`curl_429_delay_set()` does not check whether `curlx_strdup(origin)` succeeded. If it returns NULL, later `curl_strequal(item->origin, origin)` will dereference a NULL pointer and the list will also contain an item with a NULL `origin`. Please handle OOM here by freeing `new_item` and returning NULL (or otherwise propagating an error) when strdup fails.

</details>

<details>
<summary><b>中文翻译</b></summary>

`curl_429_delay_set()` 不会检查 `curlx_strdup(origin)` 是否成功。如果它返回 NULL，则稍后 `curl_strequal(item->origin, origin)` 将取消引用 NULL 指针，并且列表还将包含具有 NULL `origin` 的项目。请在 strdup 失败时通过释放 `new_item` 并返回 NULL（或以其他方式传播错误）来处理 OOM。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
+
+  /* if there is no list yet we create a new list */
+  if(!list) {
+    new_item = curlx_malloc(sizeof(struct curl_429_list));
+    if(!new_item)
+      return NULL;
+
+    new_item->origin = curlx_strdup(origin);
+    new_item->startat = startat;
+    new_item->next = NULL;
+    return new_item;
```

</details>

---
#### #8 — @Copilot

- **File:** `src/tool_operate.c`
- **Line:** 239
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3167889617
- **Posted:** 2026-04-30T12:27:25Z

<details open>
<summary><b>Original (English)</b></summary>

When appending a new origin in `curl_429_delay_set()`, the result of `curlx_strdup(origin)` is not checked. On OOM this will append an item with `origin == NULL` and can later crash in `curl_strequal()`. Please check the strdup result, free `new_item` on failure, and return NULL.

</details>

<details>
<summary><b>中文翻译</b></summary>

当在“curl_429_delay_set()”中附加新的原点时，不会检查“curlx_strdup(origin)”的结果。在 OOM 上，这将附加一个带有 `origin == NULL` 的项目，并且稍后可能会在 `curl_strequal()` 中崩溃。请检查strdup结果，失败时释放`new_item`，并返回NULL。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
+
+  /* if there is no list yet we create a new list */
+  if(!list) {
+    new_item = curlx_malloc(sizeof(struct curl_429_list));
+    if(!new_item)
+      return NULL;
+
+    new_item->origin = curlx_strdup(origin);
+    new_item->startat = startat;
+    new_item->next = NULL;
+    return new_item;
+  }
+
+  /* loop through the list to check if we already got this origin */
+  item = list;
+  do {
+    if(curl_strequal(item->origin, origin)) {
+      item->startat = startat;
+      return list;
+    }
+    last_item = item;
+    item = item->next;
+  } while(item);
+
+  /* origin was not found so we create a new item and append it to the list */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+
+  new_item->origin = curlx_strdup(origin);
+  new_item->startat = startat;
+  new_item->next = NULL;
+  last_item->next = new_item;
+  return list;
```

</details>

---
#### #9 — @Copilot

- **File:** `src/tool_operate.c`
- **Line:** 293
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3167889644
- **Posted:** 2026-04-30T12:27:25Z

<details open>
<summary><b>Original (English)</b></summary>

`set_per_transfer_origin()` doesn't check if `curl_url()` returned NULL. If it fails (OOM), `curl_url_set(uh, ...)` will be called with a NULL handle and can crash. Please add a NULL check for `uh` and return an appropriate error code (eg `CURLE_OUT_OF_MEMORY`).
```suggestion

  if(!uh)
    return CURLE_OUT_OF_MEMORY;
```

</details>

<details>
<summary><b>中文翻译</b></summary>

`set_per_transfer_origin()` 不会检查 `curl_url()` 是否返回 NULL。如果失败（OOM），将使用 NULL 句柄调用“curl_url_set(uh, ...)”，并且可能会崩溃。请为“uh”添加 NULL 检查并返回适当的错误代码（例如“CURLE_OUT_OF_MEMORY”）。
``建议

  如果（！呃）
    返回 CURLE_OUT_OF_MEMORY；
````

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
+
+  /* if there is no list yet we create a new list */
+  if(!list) {
+    new_item = curlx_malloc(sizeof(struct curl_429_list));
+    if(!new_item)
+      return NULL;
+
+    new_item->origin = curlx_strdup(origin);
+    new_item->startat = startat;
+    new_item->next = NULL;
+    return new_item;
+  }
+
+  /* loop through the list to check if we already got this origin */
+  item = list;
+  do {
+    if(curl_strequal(item->origin, origin)) {
+      item->startat = startat;
+      return list;
+    }
+    last_item = item;
+    item = item->next;
+  } while(item);
+
+  /* origin was not found so we create a new item and append it to the list */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+
+  new_item->origin = curlx_strdup(origin);
+  new_item->startat = startat;
+  new_item->next = NULL;
+  last_item->next = new_item;
+  return list;
+}
+
+/*
+ * Check the list if it contains the given origin and return it.
+ * Returns NULL if the origin was not found in the list.
+ */
+static struct curl_429_list *curl_429_delay_get(struct curl_429_list *list,
+                                                const char *origin)
+{
+  struct curl_429_list *item = list;
+
+  /* loop through the list to find this origin */
+  while(item) {
+    if(curl_strequal(item->origin, origin)) {
+      return item;
+    }
+    item = item->next;
+  }
+
+  return NULL; /* origin not found */
+}
+
+/* Free all the elements and their data. */
+static void curl_429_delay_free_all(struct curl_429_list *list)
+{
+  struct curl_429_list *next;
+  struct curl_429_list *item;
+
+  if(!list)
+    return;
+
+  item = list;
+  do {
+    next = item->next;
+    curlx_safefree(item->origin);
+    curlx_free(item);
+    item = next;
+  } while(next);
+}
+
+/*
+ * extract the scheme, host and port from the URL and write it to porigin
+ * porigin needs to be freed by the user of this function
+ * if the URL is invalid origin is set to "-/-/-"
+ */
+static CURLcode set_per_transfer_origin(const char *url, char **porigin)
+{
+  char *host = NULL;
+  char *port = NULL;
+  char *scheme = NULL;
+  char *origin = NULL;
+  size_t len_origin = 0;
+  CURLUcode uerr = CURLUE_OK;
+  CURLU *uh = curl_url();
+
```

</details>

---
#### #10 — @Copilot

- **File:** `src/tool_operate.c`
- **Line:** 211
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3167889721
- **Posted:** 2026-04-30T12:27:26Z

<details open>
<summary><b>Original (English)</b></summary>

`time(NULL) + (delayms / 1000)` truncates sub-second delays. Since `--retry-delay` supports fractional seconds (stored in ms), values < 1000ms will become a 0-second delay here (and effectively disable the intended host backoff). Consider storing the deadline with millisecond resolution (eg `struct curltime`) or rounding up when converting to seconds.
```suggestion
  time_t startat = time(NULL) + (delayms / 1000) +
    ((delayms % 1000) ? 1 : 0);
```

</details>

<details>
<summary><b>中文翻译</b></summary>

`time(NULL) + (delayms / 1000)` 截断亚秒级延迟。由于 `--retry-delay` 支持小数秒（以毫秒为单位存储），因此小于 1000 毫秒的值将在此处变为 0 秒延迟（并有效禁用预期的主机退避）。考虑以毫秒分辨率存储截止日期（例如“struct curtime”）或在转换为秒时向上舍入。
``建议
  time_t startat = 时间(NULL) + (延迟/1000) +
    ((延迟% 1000) ? 1 : 0);
````

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
```

</details>

---
#### #11 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 293
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3172565181
- **Posted:** 2026-05-01T08:11:24Z

<details open>
<summary><b>Original (English)</b></summary>

curl_url_set will return CURLUE_BAD_HANDLE if uh is NULL which triggers the creation of "-/-/-" as origin. The out of memory case is handled there.

</details>

<details>
<summary><b>中文翻译</b></summary>

如果 uh 为 NULL，curl_url_set 将返回 CURLUE_BAD_HANDLE，这会触发创建“-/-/-”作为原点。内存不足的情况在那里处理。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
+
+  /* if there is no list yet we create a new list */
+  if(!list) {
+    new_item = curlx_malloc(sizeof(struct curl_429_list));
+    if(!new_item)
+      return NULL;
+
+    new_item->origin = curlx_strdup(origin);
+    new_item->startat = startat;
+    new_item->next = NULL;
+    return new_item;
+  }
+
+  /* loop through the list to check if we already got this origin */
+  item = list;
+  do {
+    if(curl_strequal(item->origin, origin)) {
+      item->startat = startat;
+      return list;
+    }
+    last_item = item;
+    item = item->next;
+  } while(item);
+
+  /* origin was not found so we create a new item and append it to the list */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+
+  new_item->origin = curlx_strdup(origin);
+  new_item->startat = startat;
+  new_item->next = NULL;
+  last_item->next = new_item;
+  return list;
+}
+
+/*
+ * Check the list if it contains the given origin and return it.
+ * Returns NULL if the origin was not found in the list.
+ */
+static struct curl_429_list *curl_429_delay_get(struct curl_429_list *list,
+                                                const char *origin)
+{
+  struct curl_429_list *item = list;
+
+  /* loop through the list to find this origin */
+  while(item) {
+    if(curl_strequal(item->origin, origin)) {
+      return item;
+    }
+    item = item->next;
+  }
+
+  return NULL; /* origin not found */
+}
+
+/* Free all the elements and their data. */
+static void curl_429_delay_free_all(struct curl_429_list *list)
+{
+  struct curl_429_list *next;
+  struct curl_429_list *item;
+
+  if(!list)
+    return;
+
+  item = list;
+  do {
+    next = item->next;
+    curlx_safefree(item->origin);
+    curlx_free(item);
+    item = next;
+  } while(next);
+}
+
+/*
+ * extract the scheme, host and port from the URL and write it to porigin
+ * porigin needs to be freed by the user of this function
+ * if the URL is invalid origin is set to "-/-/-"
+ */
+static CURLcode set_per_transfer_origin(const char *url, char **porigin)
+{
+  char *host = NULL;
+  char *port = NULL;
+  char *scheme = NULL;
+  char *origin = NULL;
+  size_t len_origin = 0;
+  CURLUcode uerr = CURLUE_OK;
+  CURLU *uh = curl_url();
+
```

</details>

---
#### #12 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 1599
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3509371607
- **Posted:** 2026-07-01T22:24:33Z

<details open>
<summary><b>Original (English)</b></summary>

If I return an error at this point instead of creating a generic host/port/scheme curl will exit with the error instead of processing the valid URL after the invalid one.

For example if I give a list like this:

https://example.com
htps:exampl.com
http://not-an-example.com

Nothing will be downloaded despite 2 of the 3 URLs being valid.

---------------------------


I created this unconditionally because otherwise the URL will be parsed all the time. I had it initially like that, I can go back to that one.

If I have to redo this, then I also have to update the translate of URL errors to general curl errors as I ran into such an issue when I had it like that. So please tell me clearly which way you want it so I don't have to then redo it again.

</details>

<details>
<summary><b>中文翻译</b></summary>

如果我此时返回错误而不是创建通用主机/端口/方案，curl 将因错误而退出，而不是在无效 URL 之后处理有效 URL。

例如，如果我给出这样的列表：

https://example.com
http://example.com
http://not-an-example.com

尽管 3 个 URL 中有 2 个有效，但不会下载任何内容。

----------------------------


我无条件创建了这个，因为否则 URL 将一直被解析。我一开始就是这样，我可以回到那个。

如果我必须重做此操作，那么我还必须将 URL 错误的转换更新为一般卷曲错误，因为当我遇到这样的问题时，我遇到了这样的问题。所以请清楚地告诉我你想要哪种方式，这样我就不必再重做一次。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -1431,6 +1595,11 @@ static CURLcode create_single(struct OperationConfig *config,
     if(!per->url)
       break;
 
+    /* store the origin in the per transfer struct for 429 delay checks */
+    result = set_per_transfer_origin(per->url, &per->origin);
```

</details>

---
#### #13 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 1599
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3511186889
- **Posted:** 2026-07-02T07:21:06Z

<details open>
<summary><b>Original (English)</b></summary>

> I created this unconditionally because otherwise the URL will be parsed all the time.

Why would it? if you get a 429 and `->origin` is a NULL, you can populate the `->origin` then. If it would come back to that condition later, ` ->origin` would already be populated and you don't need to parse the URL again.

The point being that you avoid URL parsing for all the URLs that never get a 429.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 我无条件创建了这个，因为否则 URL 将一直被解析。

为什么会这样？如果你得到 429 并且 `->origin` 是 NULL，那么你可以填充 `->origin` 。如果稍后又回到这种情况，`->origin` 已经被填充，你不需要再次解析 URL。

重点是您可以避免对所有从未获得 429 的 URL 进行 URL 解析。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -1431,6 +1595,11 @@ static CURLcode create_single(struct OperationConfig *config,
     if(!per->url)
       break;
 
+    /* store the origin in the per transfer struct for 429 delay checks */
+    result = set_per_transfer_origin(per->url, &per->origin);
```

</details>

---
#### #14 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 1599
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3511631356
- **Posted:** 2026-07-02T08:40:14Z

<details open>
<summary><b>Original (English)</b></summary>

Oh I understand now. So still use the per struct but only fill it on 429 error. Yeah, that makes sense. I didn't use the per struct at all before that's why there was a ton of URL parsing which rubbed me the wrong way.

I will change it that way, but as I said to do this properly and to get rid of the "-/-/-" thingy which rubbed you the wrong way :stuck_out_tongue_closed_eyes: I need to redo the URLerror to CURLerror translation function because some errors are not translated properly and just result in CURLE_OK.

</details>

<details>
<summary><b>中文翻译</b></summary>

哦，我现在明白了。因此仍然使用 per 结构，但仅在 429 错误时填充它。是的，这是有道理的。之前我根本没有使用过 per struct，这就是为什么有大量的 URL 解析让我感到困惑。

我会那样改变它，但正如我所说，要正确地做到这一点，并摆脱“-/-/-”的东西，它会让你以错误的方式摩擦：stuck_out_tongue_close_eyes：我需要重做URLerror到CURLerror翻译功能，因为有些错误没有正确翻译，只会导致CURLE_OK。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -1431,6 +1595,11 @@ static CURLcode create_single(struct OperationConfig *config,
     if(!per->url)
       break;
 
+    /* store the origin in the per transfer struct for 429 delay checks */
+    result = set_per_transfer_origin(per->url, &per->origin);
```

</details>


### 🎨 Style

*2 comments*

---
#### #15 — @vszakats

- **Review URL:** https://github.com/curl/curl/pull/21355#pullrequestreview-4128394593
- **Posted:** 2026-04-17T11:33:39Z

<details open>
<summary><b>Original (English)</b></summary>

I suggest moving the 3 new functions within tool_operate.c as static ones.

And remove the double newlines (nit).

</details>

<details>
<summary><b>中文翻译</b></summary>

我建议将 tool_operate.c 中的 3 个新函数移为静态函数。

并删除双换行符 (nit)。

</details>

---
#### #16 — @Copilot

- **File:** `src/tool_operate.c`
- **Line:** 320
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3167889680
- **Posted:** 2026-04-30T12:27:26Z

<details open>
<summary><b>Original (English)</b></summary>

The comment says this function extracts "scheme, host and port", but the constructed origin string is formatted as `"%s/%s/%s"` with `host, port, scheme`. Please either update the comment to match the actual format or change the format to the documented order to avoid confusion during debugging.
```suggestion
  curl_msnprintf(origin, len_origin, "%s/%s/%s", scheme, host, port);
```

</details>

<details>
<summary><b>中文翻译</b></summary>

注释说这个函数提取“方案、主机和端口”，但构造的原始字符串格式为“%s/%s/%s”，其中包含“主机、端口、方案”。请更新注释以匹配实际格式，或将格式更改为记录的顺序，以避免调试期间出现混乱。
``建议
  curl_msnprintf(origin, len_origin, "%s/%s/%s", 方案, 主机, 端口);
````

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
+
+  /* if there is no list yet we create a new list */
+  if(!list) {
+    new_item = curlx_malloc(sizeof(struct curl_429_list));
+    if(!new_item)
+      return NULL;
+
+    new_item->origin = curlx_strdup(origin);
+    new_item->startat = startat;
+    new_item->next = NULL;
+    return new_item;
+  }
+
+  /* loop through the list to check if we already got this origin */
+  item = list;
+  do {
+    if(curl_strequal(item->origin, origin)) {
+      item->startat = startat;
+      return list;
+    }
+    last_item = item;
+    item = item->next;
+  } while(item);
+
+  /* origin was not found so we create a new item and append it to the list */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+
+  new_item->origin = curlx_strdup(origin);
+  new_item->startat = startat;
+  new_item->next = NULL;
+  last_item->next = new_item;
+  return list;
+}
+
+/*
+ * Check the list if it contains the given origin and return it.
+ * Returns NULL if the origin was not found in the list.
+ */
+static struct curl_429_list *curl_429_delay_get(struct curl_429_list *list,
+                                                const char *origin)
+{
+  struct curl_429_list *item = list;
+
+  /* loop through the list to find this origin */
+  while(item) {
+    if(curl_strequal(item->origin, origin)) {
+      return item;
+    }
+    item = item->next;
+  }
+
+  return NULL; /* origin not found */
+}
+
+/* Free all the elements and their data. */
+static void curl_429_delay_free_all(struct curl_429_list *list)
+{
+  struct curl_429_list *next;
+  struct curl_429_list *item;
+
+  if(!list)
+    return;
+
+  item = list;
+  do {
+    next = item->next;
+    curlx_safefree(item->origin);
+    curlx_free(item);
+    item = next;
+  } while(next);
+}
+
+/*
+ * extract the scheme, host and port from the URL and write it to porigin
+ * porigin needs to be freed by the user of this function
+ * if the URL is invalid origin is set to "-/-/-"
+ */
+static CURLcode set_per_transfer_origin(const char *url, char **porigin)
+{
+  char *host = NULL;
+  char *port = NULL;
+  char *scheme = NULL;
+  char *origin = NULL;
+  size_t len_origin = 0;
+  CURLUcode uerr = CURLUE_OK;
+  CURLU *uh = curl_url();
+
+  uerr = curl_url_set(uh, CURLUPART_URL, url, CURLU_GUESS_SCHEME);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_HOST, &host, CURLU_URLDECODE);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_PORT, &port, CURLU_DEFAULT_PORT);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_SCHEME, &scheme, CURLU_DEFAULT_SCHEME);
+  if(uerr)
+    goto urlerr;
+
+  len_origin = strlen(host) + strlen(port) + strlen(scheme) + 3;
+  origin = curlx_malloc(len_origin);
+  if(!origin) {
+    curl_url_cleanup(uh);
+    return CURLE_OUT_OF_MEMORY;
+  }
+  curl_msnprintf(origin, len_origin, "%s/%s/%s", host, port, scheme);
```

</details>


### 🏷️ Naming

*1 comments*

---
#### #17 — @Copilot

- **File:** `src/tool_operate.c`
- **Line:** 213
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3506924441
- **Posted:** 2026-07-01T14:56:00Z

<details open>
<summary><b>Original (English)</b></summary>

Typo in the comment: "update it's timer" should be possessive "its" (no apostrophe).

</details>

<details>
<summary><b>中文翻译</b></summary>

评论中的拼写错误：“更新它的计时器”应该是所有格“它”（没有撇号）。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,157 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item = NULL;
+  struct curl_429_list *last_item = NULL;
+  struct curl_429_list *new_item = NULL;
+  time_t startat = delayms ? time(NULL) + (delayms / 1000) : 0;
+
+  /* try to find the origin in the existing list and update it's timer */
```

</details>


### ⚡ Performance

*4 comments*

---
#### #18 — @Copilot

- **File:** `src/tool_operate.c`
- **Line:** 195
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3167889498
- **Posted:** 2026-04-30T12:27:24Z

<details open>
<summary><b>Original (English)</b></summary>

`http_429_list` is a file-static global, but it is only freed in `parallel_transfers()`. In the serial transfer path, `retrycheck()` can still populate this list on HTTP 429, and it is never freed (and also never consulted). Please either (a) free/reset it from common cleanup (eg `run_all_transfers()`), or (b) only maintain this list when `global->parallel` is enabled.

</details>

<details>
<summary><b>中文翻译</b></summary>

`http_429_list` 是一个文件静态全局变量，但仅在 `parallel_transfers()` 中释放。在串行传输路径中，“retrycheck()”仍然可以在 HTTP 429 上填充此列表，并且它永远不会被释放（也永远不会被查阅）。请 (a) 从常见清理中释放/重置它（例如 `run_all_transfers()`），或 (b) 仅在启用 `global->parallel` 时维护此列表。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
```

</details>

---
#### #19 — @Copilot

- **File:** `src/tool_operate.c`
- **Line:** 316
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3167889555
- **Posted:** 2026-04-30T12:27:24Z

<details open>
<summary><b>Original (English)</b></summary>

`set_per_transfer_origin()` leaks the strings returned by `curl_url_get()` (`host`, `port`, `scheme`). Those must be released with `curl_free()` (see other tool code paths that use curl_url_get). Please ensure `host/port/scheme` are freed on both success and the `urlerr:` path (including partial-allocation cases).
```suggestion
  if(!origin) {
    curl_free(host);
    curl_free(port);
    curl_free(scheme);
    curl_url_cleanup(uh);
    return CURLE_OUT_OF_MEMORY;
  }
  curl_msnprintf(origin, len_origin, "%s/%s/%s", host, port, scheme);
  *porigin = origin;
  curl_free(host);
  curl_free(port);
  curl_free(scheme);
  curl_url_cleanup(uh);
  return CURLE_OK;

urlerr:
  curl_free(host);
  curl_free(port);
  curl_free(scheme);
```

</details>

<details>
<summary><b>中文翻译</b></summary>

`set_per_transfer_origin()` 泄漏了 `curl_url_get()` 返回的字符串（`host`、`port`、`scheme`）。这些必须使用“curl_free()”释放（请参阅使用curl_url_get的其他工具代码路径）。请确保成功时释放“host/port/scheme”和“urlerr:”路径（包括部分分配情况）。
``建议
  如果（！原点）{
    curl_free（主机）；
    卷曲_自由（端口）；
    卷曲自由（方案）；
    curl_url_cleanup(呃);
    返回 CURLE_OUT_OF_MEMORY；
  }
  curl_msnprintf(origin, len_origin, "%s/%s/%s", 主机, 端口, 方案);
  *原点=原点；
  curl_free（主机）；
  卷曲_自由（端口）；
  卷曲自由（方案）；
  curl_url_cleanup(呃);
  返回CURLE_OK；

网址：
  curl_free（主机）；
  卷曲_自由（端口）；
  卷曲自由（方案）；
````

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
+
+  /* if there is no list yet we create a new list */
+  if(!list) {
+    new_item = curlx_malloc(sizeof(struct curl_429_list));
+    if(!new_item)
+      return NULL;
+
+    new_item->origin = curlx_strdup(origin);
+    new_item->startat = startat;
+    new_item->next = NULL;
+    return new_item;
+  }
+
+  /* loop through the list to check if we already got this origin */
+  item = list;
+  do {
+    if(curl_strequal(item->origin, origin)) {
+      item->startat = startat;
+      return list;
+    }
+    last_item = item;
+    item = item->next;
+  } while(item);
+
+  /* origin was not found so we create a new item and append it to the list */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+
+  new_item->origin = curlx_strdup(origin);
+  new_item->startat = startat;
+  new_item->next = NULL;
+  last_item->next = new_item;
+  return list;
+}
+
+/*
+ * Check the list if it contains the given origin and return it.
+ * Returns NULL if the origin was not found in the list.
+ */
+static struct curl_429_list *curl_429_delay_get(struct curl_429_list *list,
+                                                const char *origin)
+{
+  struct curl_429_list *item = list;
+
+  /* loop through the list to find this origin */
+  while(item) {
+    if(curl_strequal(item->origin, origin)) {
+      return item;
+    }
+    item = item->next;
+  }
+
+  return NULL; /* origin not found */
+}
+
+/* Free all the elements and their data. */
+static void curl_429_delay_free_all(struct curl_429_list *list)
+{
+  struct curl_429_list *next;
+  struct curl_429_list *item;
+
+  if(!list)
+    return;
+
+  item = list;
+  do {
+    next = item->next;
+    curlx_safefree(item->origin);
+    curlx_free(item);
+    item = next;
+  } while(next);
+}
+
+/*
+ * extract the scheme, host and port from the URL and write it to porigin
+ * porigin needs to be freed by the user of this function
+ * if the URL is invalid origin is set to "-/-/-"
+ */
+static CURLcode set_per_transfer_origin(const char *url, char **porigin)
+{
+  char *host = NULL;
+  char *port = NULL;
+  char *scheme = NULL;
+  char *origin = NULL;
+  size_t len_origin = 0;
+  CURLUcode uerr = CURLUE_OK;
+  CURLU *uh = curl_url();
+
+  uerr = curl_url_set(uh, CURLUPART_URL, url, CURLU_GUESS_SCHEME);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_HOST, &host, CURLU_URLDECODE);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_PORT, &port, CURLU_DEFAULT_PORT);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_SCHEME, &scheme, CURLU_DEFAULT_SCHEME);
+  if(uerr)
+    goto urlerr;
+
+  len_origin = strlen(host) + strlen(port) + strlen(scheme) + 3;
+  origin = curlx_malloc(len_origin);
+  if(!origin) {
+    curl_url_cleanup(uh);
+    return CURLE_OUT_OF_MEMORY;
+  }
+  curl_msnprintf(origin, len_origin, "%s/%s/%s", host, port, scheme);
+  *porigin = origin;
+  curl_url_cleanup(uh);
+  return CURLE_OK;
+
+urlerr:
```

</details>

---
#### #20 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 1599
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3508997427
- **Posted:** 2026-07-01T20:58:11Z

<details open>
<summary><b>Original (English)</b></summary>

Why create this unconditionally and use lots of allocations for all transfers unconditionally when it is only needed for 429 responses? Why not wait and create the origin once and if it is needed?

</details>

<details>
<summary><b>中文翻译</b></summary>

当仅需要 429 响应时，为什么要无条件地创建此内容并无条件地为所有传输使用大量分配？为什么不等待并在需要时创建一次原点呢？

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -1431,6 +1595,11 @@ static CURLcode create_single(struct OperationConfig *config,
     if(!per->url)
       break;
 
+    /* store the origin in the per transfer struct for 429 delay checks */
+    result = set_per_transfer_origin(per->url, &per->origin);
```

</details>

---
#### #21 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 311
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3509006152
- **Posted:** 2026-07-01T21:00:07Z

<details open>
<summary><b>Original (English)</b></summary>

avoid strlen, malloc and snprintf by:

```suggestion
  origin = curl_maprintf("%s/%s/%s", host, port, scheme);
  if(!origin) {
```

</details>

<details>
<summary><b>中文翻译</b></summary>

通过以下方式避免 strlen、malloc 和 snprintf：

``建议
  origin =curl_maprintf("%s/%s/%s", 主机, 端口, 方案);
  如果（！原点）{
````

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,157 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item = NULL;
+  struct curl_429_list *last_item = NULL;
+  struct curl_429_list *new_item = NULL;
+  time_t startat = delayms ? time(NULL) + (delayms / 1000) : 0;
+
+  /* try to find the origin in the existing list and update it's timer */
+  if(list) {
+    item = list;
+    do {
+      if(curl_strequal(item->origin, origin)) {
+        item->startat = startat;
+        return list;
+      }
+      last_item = item;
+      item = item->next;
+    } while(item);
+  }
+
+  /* origin not found, so we create a new item */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+  new_item->origin = curlx_strdup(origin);
+  if(!new_item->origin) {
+    curlx_free(new_item);
+    return NULL;
+  }
+  new_item->startat = startat;
+  new_item->next = NULL;
+  if(!list)
+    return new_item; /* the new item is the newly created list */
+  last_item->next = new_item;
+  return list;
+}
+
+/*
+ * Check the list if it contains the given origin and return it.
+ * Returns NULL if the origin was not found in the list.
+ */
+static struct curl_429_list *curl_429_delay_get(struct curl_429_list *list,
+                                                const char *origin)
+{
+  struct curl_429_list *item = list;
+
+  /* loop through the list to find this origin */
+  while(item) {
+    if(curl_strequal(item->origin, origin)) {
+      return item;
+    }
+    item = item->next;
+  }
+
+  return NULL; /* origin not found */
+}
+
+/* Free all the elements and their data. */
+static void curl_429_delay_free_all(struct curl_429_list *list)
+{
+  struct curl_429_list *next;
+  struct curl_429_list *item;
+
+  if(!list)
+    return;
+
+  item = list;
+  do {
+    next = item->next;
+    curlx_free(item->origin);
+    curlx_free(item);
+    item = next;
+  } while(next);
+}
+
+/*
+ * extract the host, port and scheme from the URL and write it to porigin
+ * porigin needs to be freed by the user of this function
+ * if the URL is invalid origin is set to "-/-/-"
+ */
+static CURLcode set_per_transfer_origin(const char *url, char **porigin)
+{
+  char *host = NULL;
+  char *port = NULL;
+  char *scheme = NULL;
+  char *origin = NULL;
+  size_t len_origin = 0;
+  CURLcode err = CURLE_OK;
+  CURLUcode uerr = CURLUE_OK;
+  CURLU *uh = curl_url();
+
+  uerr = curl_url_set(uh, CURLUPART_URL, url, CURLU_GUESS_SCHEME);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_HOST, &host, CURLU_URLDECODE);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_PORT, &port, CURLU_DEFAULT_PORT);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_SCHEME, &scheme, CURLU_DEFAULT_SCHEME);
+  if(uerr)
+    goto urlerr;
+
+  len_origin = strlen(host) + strlen(port) + strlen(scheme) + 3;
+  origin = curlx_malloc(len_origin);
```

</details>


### 🏗️ Design

*2 comments*

---
#### #22 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 235
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3167854376
- **Posted:** 2026-04-30T12:21:09Z

<details open>
<summary><b>Original (English)</b></summary>

Line 215-222 are duplicated at 237-243. It looks like you could make that logic appear once?

</details>

<details>
<summary><b>中文翻译</b></summary>

第 215-222 行在第 237-243 行重复。看起来你可以让这个逻辑出现一次？

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
+
+  /* if there is no list yet we create a new list */
+  if(!list) {
+    new_item = curlx_malloc(sizeof(struct curl_429_list));
+    if(!new_item)
+      return NULL;
+
+    new_item->origin = curlx_strdup(origin);
+    new_item->startat = startat;
+    new_item->next = NULL;
+    return new_item;
+  }
+
+  /* loop through the list to check if we already got this origin */
+  item = list;
+  do {
+    if(curl_strequal(item->origin, origin)) {
+      item->startat = startat;
+      return list;
+    }
+    last_item = item;
+    item = item->next;
+  } while(item);
+
+  /* origin was not found so we create a new item and append it to the list */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+
+  new_item->origin = curlx_strdup(origin);
+  new_item->startat = startat;
+  new_item->next = NULL;
```

</details>

---
#### #23 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 321
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3337361386
- **Posted:** 2026-06-01T21:46:09Z

<details open>
<summary><b>Original (English)</b></summary>

Can you elaborate on why it sets a dummy origin if one of the URL API functions fail? When is that useful?

</details>

<details>
<summary><b>中文翻译</b></summary>

您能否详细说明为什么在 URL API 函数之一失败时它会设置虚拟源？什么时候有用？

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,156 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item = NULL;
+  struct curl_429_list *last_item = NULL;
+  struct curl_429_list *new_item = NULL;
+  time_t startat = delayms ? time(NULL) + (delayms / 1000) : 0;
+
+  /* try to find the origin in the existing list and update it's timer */
+  if(list) {
+    item = list;
+    do {
+      if(curl_strequal(item->origin, origin)) {
+        item->startat = startat;
+        return list;
+      }
+      last_item = item;
+      item = item->next;
+    } while(item);
+  }
+
+  /* origin not found, so we create a new item */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+  new_item->origin = origin;
+  if(!new_item->origin) {
+    curlx_free(new_item);
+    return NULL;
+  }
+  new_item->startat = startat;
+  new_item->next = NULL;
+  if(!list)
+    return new_item; /* the new item is the newly created list */
+  last_item->next = new_item;
+  return list;
+}
+
+/*
+ * Check the list if it contains the given origin and return it.
+ * Returns NULL if the origin was not found in the list.
+ */
+static struct curl_429_list *curl_429_delay_get(struct curl_429_list *list,
+                                                const char *origin)
+{
+  struct curl_429_list *item = list;
+
+  /* loop through the list to find this origin */
+  while(item) {
+    if(curl_strequal(item->origin, origin)) {
+      return item;
+    }
+    item = item->next;
+  }
+
+  return NULL; /* origin not found */
+}
+
+/* Free all the elements and their data. */
+static void curl_429_delay_free_all(struct curl_429_list *list)
+{
+  struct curl_429_list *next;
+  struct curl_429_list *item;
+
+  if(!list)
+    return;
+
+  item = list;
+  do {
+    next = item->next;
+    curlx_free(item);
+    item = next;
+  } while(next);
+}
+
+/*
+ * extract the host, port and scheme from the URL and write it to porigin
+ * porigin needs to be freed by the user of this function
+ * if the URL is invalid origin is set to "-/-/-"
+ */
+static CURLcode set_per_transfer_origin(const char *url, char **porigin)
+{
+  char *host = NULL;
+  char *port = NULL;
+  char *scheme = NULL;
+  char *origin = NULL;
+  size_t len_origin = 0;
+  CURLcode err = CURLE_OK;
+  CURLUcode uerr = CURLUE_OK;
+  CURLU *uh = curl_url();
+
+  uerr = curl_url_set(uh, CURLUPART_URL, url, CURLU_GUESS_SCHEME);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_HOST, &host, CURLU_URLDECODE);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_PORT, &port, CURLU_DEFAULT_PORT);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_SCHEME, &scheme, CURLU_DEFAULT_SCHEME);
+  if(uerr)
+    goto urlerr;
+
+  len_origin = strlen(host) + strlen(port) + strlen(scheme) + 3;
+  origin = curlx_malloc(len_origin);
+  if(!origin) {
+    err = CURLE_OUT_OF_MEMORY;
+    goto clean;
+  }
+  curl_msnprintf(origin, len_origin, "%s/%s/%s", host, port, scheme);
+  *porigin = origin;
+  err = CURLE_OK;
+  goto clean;
+
+urlerr:
+  origin = curlx_strdup("-/-/-");
```

</details>


### 🧪 Testing

*4 comments*

---
#### #24 — @bagder

- **Review URL:** https://github.com/curl/curl/pull/21355#pullrequestreview-4612818760
- **Posted:** 2026-07-01T21:01:48Z

<details open>
<summary><b>Original (English)</b></summary>

We need a test or two for this feature to make sure it works now and to make sure we don't accidentally break it the future.

</details>

<details>
<summary><b>中文翻译</b></summary>

我们需要对此功能进行一两次测试，以确保它现在可以正常工作，并确保我们将来不会意外地破坏它。

</details>

---
#### #25 — @vszakats

- **File:** `src/tool_operate.c`
- **Line:** 1633
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3106683351
- **Posted:** 2026-04-19T10:31:12Z

<details open>
<summary><b>Original (English)</b></summary>

This line makes CI fail. Declarations need to be made in the
beginning of the block to comply with C89 and pass CI.

</details>

<details>
<summary><b>中文翻译</b></summary>

这条线使 CI 失败。声明需要在
块的开头以符合 C89 并通过 CI。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -1512,6 +1625,20 @@ static CURLcode add_parallel_transfers(CURLM *multi, CURLSH *share,
       sleeping = TRUE;
       continue;
     }
+    if(http_429_list) {
+      char *host = NULL;
+      CURLU *hurl = curl_url();
+      curl_url_set(hurl, CURLUPART_URL, per->url, CURLU_GUESS_SCHEME);
+      curl_url_get(hurl, CURLUPART_HOST, &host, CURLU_URLDECODE);
+      struct curl_429_list *item = curl_429_delay_get(http_429_list, host);
```

</details>

---
#### #26 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 321
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3508991698
- **Posted:** 2026-07-01T20:56:56Z

<details open>
<summary><b>Original (English)</b></summary>

I think this needs a test case to prove that this is the best way. It does not make sense to me.

</details>

<details>
<summary><b>中文翻译</b></summary>

我认为这需要一个测试用例来证明这是最好的方法。这对我来说没有意义。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,156 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item = NULL;
+  struct curl_429_list *last_item = NULL;
+  struct curl_429_list *new_item = NULL;
+  time_t startat = delayms ? time(NULL) + (delayms / 1000) : 0;
+
+  /* try to find the origin in the existing list and update it's timer */
+  if(list) {
+    item = list;
+    do {
+      if(curl_strequal(item->origin, origin)) {
+        item->startat = startat;
+        return list;
+      }
+      last_item = item;
+      item = item->next;
+    } while(item);
+  }
+
+  /* origin not found, so we create a new item */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+  new_item->origin = origin;
+  if(!new_item->origin) {
+    curlx_free(new_item);
+    return NULL;
+  }
+  new_item->startat = startat;
+  new_item->next = NULL;
+  if(!list)
+    return new_item; /* the new item is the newly created list */
+  last_item->next = new_item;
+  return list;
+}
+
+/*
+ * Check the list if it contains the given origin and return it.
+ * Returns NULL if the origin was not found in the list.
+ */
+static struct curl_429_list *curl_429_delay_get(struct curl_429_list *list,
+                                                const char *origin)
+{
+  struct curl_429_list *item = list;
+
+  /* loop through the list to find this origin */
+  while(item) {
+    if(curl_strequal(item->origin, origin)) {
+      return item;
+    }
+    item = item->next;
+  }
+
+  return NULL; /* origin not found */
+}
+
+/* Free all the elements and their data. */
+static void curl_429_delay_free_all(struct curl_429_list *list)
+{
+  struct curl_429_list *next;
+  struct curl_429_list *item;
+
+  if(!list)
+    return;
+
+  item = list;
+  do {
+    next = item->next;
+    curlx_free(item);
+    item = next;
+  } while(next);
+}
+
+/*
+ * extract the host, port and scheme from the URL and write it to porigin
+ * porigin needs to be freed by the user of this function
+ * if the URL is invalid origin is set to "-/-/-"
+ */
+static CURLcode set_per_transfer_origin(const char *url, char **porigin)
+{
+  char *host = NULL;
+  char *port = NULL;
+  char *scheme = NULL;
+  char *origin = NULL;
+  size_t len_origin = 0;
+  CURLcode err = CURLE_OK;
+  CURLUcode uerr = CURLUE_OK;
+  CURLU *uh = curl_url();
+
+  uerr = curl_url_set(uh, CURLUPART_URL, url, CURLU_GUESS_SCHEME);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_HOST, &host, CURLU_URLDECODE);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_PORT, &port, CURLU_DEFAULT_PORT);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_SCHEME, &scheme, CURLU_DEFAULT_SCHEME);
+  if(uerr)
+    goto urlerr;
+
+  len_origin = strlen(host) + strlen(port) + strlen(scheme) + 3;
+  origin = curlx_malloc(len_origin);
+  if(!origin) {
+    err = CURLE_OUT_OF_MEMORY;
+    goto clean;
+  }
+  curl_msnprintf(origin, len_origin, "%s/%s/%s", host, port, scheme);
+  *porigin = origin;
+  err = CURLE_OK;
+  goto clean;
+
+urlerr:
+  origin = curlx_strdup("-/-/-");
```

</details>

---
#### #27 — @vszakats

- **File:** `src/tool_operate.c`
- **Line:** 311
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3509945343
- **Posted:** 2026-07-02T01:41:01Z

<details open>
<summary><b>Original (English)</b></summary>

> What about this in docs/examples/.checksrc:

This applies to example code. It's built differently and reflects
different practices than core/test code.

</details>

<details>
<summary><b>中文翻译</b></summary>

> docs/examples/.checksrc 中的这个怎么样：

这适用于示例代码。它的构建方式不同并反映了
与核心/测试代码不同的做法。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,157 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item = NULL;
+  struct curl_429_list *last_item = NULL;
+  struct curl_429_list *new_item = NULL;
+  time_t startat = delayms ? time(NULL) + (delayms / 1000) : 0;
+
+  /* try to find the origin in the existing list and update it's timer */
+  if(list) {
+    item = list;
+    do {
+      if(curl_strequal(item->origin, origin)) {
+        item->startat = startat;
+        return list;
+      }
+      last_item = item;
+      item = item->next;
+    } while(item);
+  }
+
+  /* origin not found, so we create a new item */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+  new_item->origin = curlx_strdup(origin);
+  if(!new_item->origin) {
+    curlx_free(new_item);
+    return NULL;
+  }
+  new_item->startat = startat;
+  new_item->next = NULL;
+  if(!list)
+    return new_item; /* the new item is the newly created list */
+  last_item->next = new_item;
+  return list;
+}
+
+/*
+ * Check the list if it contains the given origin and return it.
+ * Returns NULL if the origin was not found in the list.
+ */
+static struct curl_429_list *curl_429_delay_get(struct curl_429_list *list,
+                                                const char *origin)
+{
+  struct curl_429_list *item = list;
+
+  /* loop through the list to find this origin */
+  while(item) {
+    if(curl_strequal(item->origin, origin)) {
+      return item;
+    }
+    item = item->next;
+  }
+
+  return NULL; /* origin not found */
+}
+
+/* Free all the elements and their data. */
+static void curl_429_delay_free_all(struct curl_429_list *list)
+{
+  struct curl_429_list *next;
+  struct curl_429_list *item;
+
+  if(!list)
+    return;
+
+  item = list;
+  do {
+    next = item->next;
+    curlx_free(item->origin);
+    curlx_free(item);
+    item = next;
+  } while(next);
+}
+
+/*
+ * extract the host, port and scheme from the URL and write it to porigin
+ * porigin needs to be freed by the user of this function
+ * if the URL is invalid origin is set to "-/-/-"
+ */
+static CURLcode set_per_transfer_origin(const char *url, char **porigin)
+{
+  char *host = NULL;
+  char *port = NULL;
+  char *scheme = NULL;
+  char *origin = NULL;
+  size_t len_origin = 0;
+  CURLcode err = CURLE_OK;
+  CURLUcode uerr = CURLUE_OK;
+  CURLU *uh = curl_url();
+
+  uerr = curl_url_set(uh, CURLUPART_URL, url, CURLU_GUESS_SCHEME);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_HOST, &host, CURLU_URLDECODE);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_PORT, &port, CURLU_DEFAULT_PORT);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_SCHEME, &scheme, CURLU_DEFAULT_SCHEME);
+  if(uerr)
+    goto urlerr;
+
+  len_origin = strlen(host) + strlen(port) + strlen(scheme) + 3;
+  origin = curlx_malloc(len_origin);
```

</details>


### 📝 Documentation

*3 comments*

---
#### #28 — @copilot-pull-request-reviewer[bot]

- **Review URL:** https://github.com/curl/curl/pull/21355#pullrequestreview-4205071618
- **Posted:** 2026-04-30T12:27:26Z

<details open>
<summary><b>Original (English)</b></summary>

## Pull request overview

Adds host-scoped backoff behavior for HTTP 429 responses in the curl tool, reusing the existing `--retry-delay` value to delay starting additional transfers to the same origin.

**Changes:**
- Adds an `origin` field to `per_transfer` and populates it from the transfer URL.
- Introduces a global per-origin 429 delay list and updates it when a transfer retries due to HTTP 429.
- Delays adding parallel transfers to the multi handle when their origin is still within an active 429 delay window.

### Reviewed changes

Copilot reviewed 2 out of 2 changed files in this pull request and generated 9 comments.

| File | Description |
| ---- | ----------- |
| src/tool_operate.h | Adds `per_transfer::origin` to track transfer origin for 429 backoff. |
| src/tool_operate.c | Implements origin extraction, global 429 delay tracking, and parallel scheduling delays based on 429. |





---

💡 <a href="/curl/curl/new/master?filename=.github/instructions/*.instructions.md" class="Link--inTextBlock" target="_blank" rel="noopener noreferrer">Add Copilot custom instructions</a> for smarter, more guided reviews. <a href="https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot" class="Link--inTextBlock" target="_blank" rel="noopener noreferrer">Learn how to get started</a>.

</details>

<details>
<summary><b>中文翻译</b></summary>

## 拉取请求概述

在curl工具中为HTTP 429响应添加主机范围的退避行为，重用现有的“--retry-delay”值来延迟启动到同一源的额外传输。

**变化：**
- 将“origin”字段添加到“per_transfer”并从传输 URL 填充它。
- 引入全局每源 429 延迟列表，并在由于 HTTP 429 导致传输重试时更新该列表。
- 当源仍在活动的 429 延迟窗口内时，延迟将并行传输添加到多手柄。

### 审核更改

Copilot 审查了此拉取请求中 2 个更改文件中的 2 个，并生成了 9 条评论。

|文件 |描述 |
| ---- | ----------- |
| src/tool_operate.h |添加 `per_transfer::origin` 来跟踪 429 退避的传输源。 |
| src/tool_operate.c | src/tool_operate.c |实现原点提取、全局429延迟跟踪以及基于429的并行调度延迟。





---

💡 <a href="/curl/curl/new/master?filename=.github/instructions/*.instructions.md" class="Link--inTextBlock" target="_blank" rel="noopener noreferrer">添加 Copilot 自定义说明</a>以进行更智能、更具指导性的审核。 <a href="https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot" class="Link--inTextBlock" target="_blank" rel="noopener noreferrer">了解如何开始</a>。

</details>

---
#### #29 — @copilot-pull-request-reviewer[bot]

- **Review URL:** https://github.com/curl/curl/pull/21355#pullrequestreview-4610217029
- **Posted:** 2026-07-01T14:56:01Z

<details open>
<summary><b>Original (English)</b></summary>

## Pull request overview

Copilot reviewed 6 out of 6 changed files in this pull request and generated 1 comment.

</details>

<details>
<summary><b>中文翻译</b></summary>

## 拉取请求概述

Copilot 审查了此拉取请求中 6 个更改文件中的 6 个，并生成了 1 条评论。

</details>

---
#### #30 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 311
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3509379512
- **Posted:** 2026-07-01T22:26:46Z

<details open>
<summary><b>Original (English)</b></summary>

You told me to use msnprintf, that's why I used it.

> what do you think about using curl_msnprintf() instead to avoid three memcpy()s ?


What about this in docs/examples/.checksrc:

>\# Use of curl printf functions is discouraged
>banfunc curl_maprintf

</details>

<details>
<summary><b>中文翻译</b></summary>

你告诉我使用 msnprintf，这就是我使用它的原因。

> 您认为使用curl_msnprintf()来避免三个memcpy()怎么样？


docs/examples/.checksrc 中的这个怎么样：

>\# 不鼓励使用curl printf 函数
>banfunccurl_maprintf

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,157 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item = NULL;
+  struct curl_429_list *last_item = NULL;
+  struct curl_429_list *new_item = NULL;
+  time_t startat = delayms ? time(NULL) + (delayms / 1000) : 0;
+
+  /* try to find the origin in the existing list and update it's timer */
+  if(list) {
+    item = list;
+    do {
+      if(curl_strequal(item->origin, origin)) {
+        item->startat = startat;
+        return list;
+      }
+      last_item = item;
+      item = item->next;
+    } while(item);
+  }
+
+  /* origin not found, so we create a new item */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+  new_item->origin = curlx_strdup(origin);
+  if(!new_item->origin) {
+    curlx_free(new_item);
+    return NULL;
+  }
+  new_item->startat = startat;
+  new_item->next = NULL;
+  if(!list)
+    return new_item; /* the new item is the newly created list */
+  last_item->next = new_item;
+  return list;
+}
+
+/*
+ * Check the list if it contains the given origin and return it.
+ * Returns NULL if the origin was not found in the list.
+ */
+static struct curl_429_list *curl_429_delay_get(struct curl_429_list *list,
+                                                const char *origin)
+{
+  struct curl_429_list *item = list;
+
+  /* loop through the list to find this origin */
+  while(item) {
+    if(curl_strequal(item->origin, origin)) {
+      return item;
+    }
+    item = item->next;
+  }
+
+  return NULL; /* origin not found */
+}
+
+/* Free all the elements and their data. */
+static void curl_429_delay_free_all(struct curl_429_list *list)
+{
+  struct curl_429_list *next;
+  struct curl_429_list *item;
+
+  if(!list)
+    return;
+
+  item = list;
+  do {
+    next = item->next;
+    curlx_free(item->origin);
+    curlx_free(item);
+    item = next;
+  } while(next);
+}
+
+/*
+ * extract the host, port and scheme from the URL and write it to porigin
+ * porigin needs to be freed by the user of this function
+ * if the URL is invalid origin is set to "-/-/-"
+ */
+static CURLcode set_per_transfer_origin(const char *url, char **porigin)
+{
+  char *host = NULL;
+  char *port = NULL;
+  char *scheme = NULL;
+  char *origin = NULL;
+  size_t len_origin = 0;
+  CURLcode err = CURLE_OK;
+  CURLUcode uerr = CURLUE_OK;
+  CURLU *uh = curl_url();
+
+  uerr = curl_url_set(uh, CURLUPART_URL, url, CURLU_GUESS_SCHEME);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_HOST, &host, CURLU_URLDECODE);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_PORT, &port, CURLU_DEFAULT_PORT);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_SCHEME, &scheme, CURLU_DEFAULT_SCHEME);
+  if(uerr)
+    goto urlerr;
+
+  len_origin = strlen(host) + strlen(port) + strlen(scheme) + 3;
+  origin = curlx_malloc(len_origin);
```

</details>


### 💬 Other

*25 comments*

---
#### #31 — @vszakats

- **File:** `src/tool_operate.c`
- **Line:** 206
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3101699452
- **Posted:** 2026-04-17T16:13:05Z

<details open>
<summary><b>Original (English)</b></summary>

Is there a reason not to make these functions static?

</details>

<details>
<summary><b>中文翻译</b></summary>

有没有理由不将这些函数设为静态？

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,108 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *hostname;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of hosts and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given host.
+ * If the host is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                         const char *host, uint32_t delayms);
+struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
```

</details>

---
#### #32 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 206
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3102568502
- **Posted:** 2026-04-17T18:49:28Z

<details open>
<summary><b>Original (English)</b></summary>

Nah, I simply forgot. 
It's fixed now and rebased to latest master.

</details>

<details>
<summary><b>中文翻译</b></summary>

不，我只是忘记了。 
现在已修复并重新基于最新的主版本。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,108 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *hostname;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of hosts and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given host.
+ * If the host is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                         const char *host, uint32_t delayms);
+struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
```

</details>

---
#### #33 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 190
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3108607546
- **Posted:** 2026-04-20T06:13:15Z

<details open>
<summary><b>Original (English)</b></summary>

I believe this also needs to store and compare the scheme and the port number, right? As changing those make another origin with another 429 "realm".

</details>

<details>
<summary><b>中文翻译</b></summary>

我相信这还需要存储和比较方案和端口号，对吗？随着这些的改变，与另一个 429 个“领域”产生了另一个起源。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,104 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *hostname;
```

</details>

---
#### #34 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 571
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3108611706
- **Posted:** 2026-04-20T06:14:29Z

<details open>
<summary><b>Original (English)</b></summary>

Now you set this also for 408, which seems unintended?

</details>

<details>
<summary><b>中文翻译</b></summary>

现在你也为 408 设置了这个，这似乎是无意的？

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -469,6 +568,7 @@ static CURLcode retrycheck(struct OperationConfig *config,
       switch(response) {
       case 408: /* Request Timeout */
       case 429: /* Too Many Requests (RFC6585) */
+        is_http_429_error = TRUE;
```

</details>

---
#### #35 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 634
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3108616225
- **Posted:** 2026-04-20T06:15:47Z

<details open>
<summary><b>Original (English)</b></summary>

This function may fail, check that it doesn't!

</details>

<details>
<summary><b>中文翻译</b></summary>

此功能可能会失败，请检查它是否不会失败！

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -523,6 +623,21 @@ static CURLcode retrycheck(struct OperationConfig *config,
       /* no retry */
       return CURLE_OK;
     per->retry_remaining--;
+    per->num_retries++;
+    *delayms = sleeptime;
+
+    /* The retry delay for 429 applies to all requests to the same host.
+       Update the global 429 delay list for this host. */
+    if(is_http_429_error) {
+      char *host = NULL;
+      CURLU *hurl = curl_url();
+      curl_url_set(hurl, CURLUPART_URL, per->url, CURLU_GUESS_SCHEME);
```

</details>

---
#### #36 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 1632
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3108617608
- **Posted:** 2026-04-20T06:16:11Z

<details open>
<summary><b>Original (English)</b></summary>

These two again. Plus that you probably want the scheme and port number as well.

</details>

<details>
<summary><b>中文翻译</b></summary>

又是这两个。另外，您可能还需要方案和端口号。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -1512,6 +1625,20 @@ static CURLcode add_parallel_transfers(CURLM *multi, CURLSH *share,
       sleeping = TRUE;
       continue;
     }
+    if(http_429_list) {
+      char *host = NULL;
+      CURLU *hurl = curl_url();
+      curl_url_set(hurl, CURLUPART_URL, per->url, CURLU_GUESS_SCHEME);
+      curl_url_get(hurl, CURLUPART_HOST, &host, CURLU_URLDECODE);
```

</details>

---
#### #37 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 1633
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3112360741
- **Posted:** 2026-04-20T17:02:32Z

<details open>
<summary><b>Original (English)</b></summary>

I got completely rid of all the URL parsing while the transfers are active. 

It's all done now when the per_transfer struct is populated at the start.

</details>

<details>
<summary><b>中文翻译</b></summary>

当传输处于活动状态时，我完全摆脱了所有 URL 解析。 

当开始填充 per_transfer 结构时，一切就完成了。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -1512,6 +1625,20 @@ static CURLcode add_parallel_transfers(CURLM *multi, CURLSH *share,
       sleeping = TRUE;
       continue;
     }
+    if(http_429_list) {
+      char *host = NULL;
+      CURLU *hurl = curl_url();
+      curl_url_set(hurl, CURLUPART_URL, per->url, CURLU_GUESS_SCHEME);
+      curl_url_get(hurl, CURLUPART_HOST, &host, CURLU_URLDECODE);
+      struct curl_429_list *item = curl_429_delay_get(http_429_list, host);
```

</details>

---
#### #38 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 571
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3112369617
- **Posted:** 2026-04-20T17:04:09Z

<details open>
<summary><b>Original (English)</b></summary>

Yeah, this was really bad.

I changed it into http_error to make it available outside this code block.
I'm wondering if the response shouldn't be outside anyway as it's now declared twice inside the if and the else. But perhaps there is a good reason why response is handled like that.

</details>

<details>
<summary><b>中文翻译</b></summary>

是的，这真的很糟糕。

我将其更改为 http_error 以使其在此代码块之外可用。
我想知道响应是否不应该在外部，因为它现在在 if 和 else 内部声明了两次。但也许这样处理响应是有充分理由的。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -469,6 +568,7 @@ static CURLcode retrycheck(struct OperationConfig *config,
       switch(response) {
       case 408: /* Request Timeout */
       case 429: /* Too Many Requests (RFC6585) */
+        is_http_429_error = TRUE;
```

</details>

---
#### #39 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 195
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3115384849
- **Posted:** 2026-04-21T06:07:43Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
/* a list of origins and their delay timer for 429 errors */
```

</details>

<details>
<summary><b>中文翻译</b></summary>

``建议
/* 429 错误的来源列表及其延迟计时器 */
````

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of hosts and their delay timer for 429 errors */
```

</details>

---
#### #40 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 200
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3115385826
- **Posted:** 2026-04-21T06:07:59Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
 * If the origin is not found, a new item is appended to the list.
```

</details>

<details>
<summary><b>中文翻译</b></summary>

``建议
 * 如果未找到来源，则会将新项目追加到列表中。
````

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of hosts and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given host.
+ * If the host is not found, a new item is appended to the list.
```

</details>

---
#### #41 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 341
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3144231874
- **Posted:** 2026-04-26T21:58:18Z

<details open>
<summary><b>Original (English)</b></summary>

what do you think about using curl_msnprintf() instead to avoid three memcpy()s ?

</details>

<details>
<summary><b>中文翻译</b></summary>

您认为使用curl_msnprintf()来避免三个memcpy()怎么样？

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,166 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
+
+  /* if there is no list yet we create a new list */
+  if(!list) {
+    new_item = curlx_malloc(sizeof(struct curl_429_list));
+    if(!new_item)
+      return NULL;
+
+    new_item->origin = curlx_strdup(origin);
+    new_item->startat = startat;
+    new_item->next = NULL;
+    return new_item;
+  }
+
+  /* loop through the list to check if we already got this origin */
+  item = list;
+  do {
+    if(curl_strequal(item->origin, origin)) {
+      item->startat = startat;
+      return list;
+    }
+    last_item = item;
+    item = item->next;
+  } while(item);
+
+  /* origin was not found so we create a new item and append it to the list */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+
+  new_item->origin = curlx_strdup(origin);
+  new_item->startat = startat;
+  new_item->next = NULL;
+  last_item->next = new_item;
+  return list;
+}
+
+/*
+ * Check the list if it contains the given origin and return it.
+ * Returns NULL if the origin was not found in the list.
+ */
+static struct curl_429_list *curl_429_delay_get(struct curl_429_list *list,
+                                                const char *origin)
+{
+  struct curl_429_list *item = list;
+
+  /* loop through the list to find this origin */
+  while(item) {
+    if(curl_strequal(item->origin, origin)) {
+      return item;
+    }
+    item = item->next;
+  }
+
+  return NULL; /* origin not found */
+}
+
+/* Free all the elements and their data. */
+static void curl_429_delay_free_all(struct curl_429_list *list)
+{
+  struct curl_429_list *next;
+  struct curl_429_list *item;
+
+  if(!list)
+    return;
+
+  item = list;
+  do {
+    next = item->next;
+    curlx_safefree(item->origin);
+    curlx_free(item);
+    item = next;
+  } while(next);
+}
+
+/*
+ * extract the scheme, host and port from the URL and write it to porigin
+ * porigin needs to be freed by the user of this function
+ */
+static CURLcode origin_from_url(const char *url, char **porigin)
+{
+  char *host = NULL;
+  char *port = NULL;
+  char *scheme = NULL;
+  char *origin = NULL;
+  size_t len_host = 0;
+  size_t len_port = 0;
+  size_t len_scheme = 0;
+  size_t len_origin = 0;
+  CURLcode err = CURLE_OK;
+  CURLUcode uerr = CURLUE_OK;
+  CURLU *uh = curl_url();
+
+  uerr = curl_url_set(uh, CURLUPART_URL, url, CURLU_GUESS_SCHEME);
+  if(uerr) {
+    err = urlerr_cvt(uerr);
+    goto out;
+  }
+  uerr = curl_url_get(uh, CURLUPART_HOST, &host, CURLU_URLDECODE);
+  if(uerr) {
+    err = urlerr_cvt(uerr);
+    goto out;
+  }
+  uerr = curl_url_get(uh, CURLUPART_PORT, &port, CURLU_DEFAULT_PORT);
+  if(uerr) {
+    err = urlerr_cvt(uerr);
+    goto out;
+  }
+  uerr = curl_url_get(uh, CURLUPART_SCHEME, &scheme, CURLU_DEFAULT_SCHEME);
+  if(uerr) {
+    err = urlerr_cvt(uerr);
+    goto out;
+  }
+
+  len_host = strlen(host);
+  len_port = strlen(port);
+  len_scheme = strlen(scheme);
+  len_origin = len_host + len_port + len_scheme;
+  *porigin = curlx_malloc(len_origin + 3);
+  origin = *porigin;
+  if(!origin) {
+    err = CURLE_OUT_OF_MEMORY;
+    goto out;
+  }
+  memcpy(origin, host, len_host);
+  memcpy(origin + len_host + 1, port, len_port);
+  memcpy(origin + len_host + len_port + 2, scheme, len_scheme);
+  /* add separators between the parts and a 0 termination at the end */
+  *(origin + len_host) = '/';
+  *(origin + len_host + len_port + 1) = '/';
+  *(origin + len_origin + 3) = 0;
```

</details>

---
#### #42 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 235
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3172489830
- **Posted:** 2026-05-01T07:38:19Z

<details open>
<summary><b>Original (English)</b></summary>

I rewrote the function to make these 3 lines disappear like magic :smile:

</details>

<details>
<summary><b>中文翻译</b></summary>

我重写了这个函数，让这三行像魔术一样消失：smile：

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
+
+  /* if there is no list yet we create a new list */
+  if(!list) {
+    new_item = curlx_malloc(sizeof(struct curl_429_list));
+    if(!new_item)
+      return NULL;
+
+    new_item->origin = curlx_strdup(origin);
+    new_item->startat = startat;
+    new_item->next = NULL;
+    return new_item;
+  }
+
+  /* loop through the list to check if we already got this origin */
+  item = list;
+  do {
+    if(curl_strequal(item->origin, origin)) {
+      item->startat = startat;
+      return list;
+    }
+    last_item = item;
+    item = item->next;
+  } while(item);
+
+  /* origin was not found so we create a new item and append it to the list */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+
+  new_item->origin = curlx_strdup(origin);
+  new_item->startat = startat;
+  new_item->next = NULL;
```

</details>

---
#### #43 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 684
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3172494700
- **Posted:** 2026-05-01T07:40:45Z

<details open>
<summary><b>Original (English)</b></summary>

That makes no sense. It doesn't matter if the retry preparation steps for this transfer fail, the next transfer (if there is going to be one if this step hard failed) should still respect the servers wish to not hammer it with more tries (or retries).

</details>

<details>
<summary><b>中文翻译</b></summary>

这没有任何意义。如果此传输的重试准备步骤失败并不重要，下一次传输（如果此步骤硬失败的话将会有一个传输）仍应尊重服务器不希望进行更多尝试（或重试）的意愿。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -523,6 +673,17 @@ static CURLcode retrycheck(struct OperationConfig *config,
       /* no retry */
       return CURLE_OK;
     per->retry_remaining--;
+    per->num_retries++;
+    *delayms = sleeptime;
+
+    /* The retry delay for 429 applies to all requests to the same host.
+       Update the global 429 delay list for this host. */
+    if(http_error == 429) {
+      http_429_list = curl_429_delay_set(http_429_list,
+                                         per->origin, *delayms);
+      if(!http_429_list)
+        return CURLE_OUT_OF_MEMORY;
+    }
```

</details>

---
#### #44 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 316
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3172548580
- **Posted:** 2026-05-01T08:03:15Z

<details open>
<summary><b>Original (English)</b></summary>

Fixed

</details>

<details>
<summary><b>中文翻译</b></summary>

固定的

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
+
+  /* if there is no list yet we create a new list */
+  if(!list) {
+    new_item = curlx_malloc(sizeof(struct curl_429_list));
+    if(!new_item)
+      return NULL;
+
+    new_item->origin = curlx_strdup(origin);
+    new_item->startat = startat;
+    new_item->next = NULL;
+    return new_item;
+  }
+
+  /* loop through the list to check if we already got this origin */
+  item = list;
+  do {
+    if(curl_strequal(item->origin, origin)) {
+      item->startat = startat;
+      return list;
+    }
+    last_item = item;
+    item = item->next;
+  } while(item);
+
+  /* origin was not found so we create a new item and append it to the list */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+
+  new_item->origin = curlx_strdup(origin);
+  new_item->startat = startat;
+  new_item->next = NULL;
+  last_item->next = new_item;
+  return list;
+}
+
+/*
+ * Check the list if it contains the given origin and return it.
+ * Returns NULL if the origin was not found in the list.
+ */
+static struct curl_429_list *curl_429_delay_get(struct curl_429_list *list,
+                                                const char *origin)
+{
+  struct curl_429_list *item = list;
+
+  /* loop through the list to find this origin */
+  while(item) {
+    if(curl_strequal(item->origin, origin)) {
+      return item;
+    }
+    item = item->next;
+  }
+
+  return NULL; /* origin not found */
+}
+
+/* Free all the elements and their data. */
+static void curl_429_delay_free_all(struct curl_429_list *list)
+{
+  struct curl_429_list *next;
+  struct curl_429_list *item;
+
+  if(!list)
+    return;
+
+  item = list;
+  do {
+    next = item->next;
+    curlx_safefree(item->origin);
+    curlx_free(item);
+    item = next;
+  } while(next);
+}
+
+/*
+ * extract the scheme, host and port from the URL and write it to porigin
+ * porigin needs to be freed by the user of this function
+ * if the URL is invalid origin is set to "-/-/-"
+ */
+static CURLcode set_per_transfer_origin(const char *url, char **porigin)
+{
+  char *host = NULL;
+  char *port = NULL;
+  char *scheme = NULL;
+  char *origin = NULL;
+  size_t len_origin = 0;
+  CURLUcode uerr = CURLUE_OK;
+  CURLU *uh = curl_url();
+
+  uerr = curl_url_set(uh, CURLUPART_URL, url, CURLU_GUESS_SCHEME);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_HOST, &host, CURLU_URLDECODE);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_PORT, &port, CURLU_DEFAULT_PORT);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_SCHEME, &scheme, CURLU_DEFAULT_SCHEME);
+  if(uerr)
+    goto urlerr;
+
+  len_origin = strlen(host) + strlen(port) + strlen(scheme) + 3;
+  origin = curlx_malloc(len_origin);
+  if(!origin) {
+    curl_url_cleanup(uh);
+    return CURLE_OUT_OF_MEMORY;
+  }
+  curl_msnprintf(origin, len_origin, "%s/%s/%s", host, port, scheme);
+  *porigin = origin;
+  curl_url_cleanup(uh);
+  return CURLE_OK;
+
+urlerr:
```

</details>

---
#### #45 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 222
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3172554334
- **Posted:** 2026-05-01T08:06:01Z

<details open>
<summary><b>Original (English)</b></summary>

Fixed

</details>

<details>
<summary><b>中文翻译</b></summary>

固定的

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
+
+  /* if there is no list yet we create a new list */
+  if(!list) {
+    new_item = curlx_malloc(sizeof(struct curl_429_list));
+    if(!new_item)
+      return NULL;
+
+    new_item->origin = curlx_strdup(origin);
+    new_item->startat = startat;
+    new_item->next = NULL;
+    return new_item;
```

</details>

---
#### #46 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 239
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3172556383
- **Posted:** 2026-05-01T08:07:09Z

<details open>
<summary><b>Original (English)</b></summary>

Fixed

</details>

<details>
<summary><b>中文翻译</b></summary>

固定的

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
+
+  /* if there is no list yet we create a new list */
+  if(!list) {
+    new_item = curlx_malloc(sizeof(struct curl_429_list));
+    if(!new_item)
+      return NULL;
+
+    new_item->origin = curlx_strdup(origin);
+    new_item->startat = startat;
+    new_item->next = NULL;
+    return new_item;
+  }
+
+  /* loop through the list to check if we already got this origin */
+  item = list;
+  do {
+    if(curl_strequal(item->origin, origin)) {
+      item->startat = startat;
+      return list;
+    }
+    last_item = item;
+    item = item->next;
+  } while(item);
+
+  /* origin was not found so we create a new item and append it to the list */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+
+  new_item->origin = curlx_strdup(origin);
+  new_item->startat = startat;
+  new_item->next = NULL;
+  last_item->next = new_item;
+  return list;
```

</details>

---
#### #47 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 320
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3172568824
- **Posted:** 2026-05-01T08:13:14Z

<details open>
<summary><b>Original (English)</b></summary>

If you insist

</details>

<details>
<summary><b>中文翻译</b></summary>

如果你坚持

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
+
+  /* if there is no list yet we create a new list */
+  if(!list) {
+    new_item = curlx_malloc(sizeof(struct curl_429_list));
+    if(!new_item)
+      return NULL;
+
+    new_item->origin = curlx_strdup(origin);
+    new_item->startat = startat;
+    new_item->next = NULL;
+    return new_item;
+  }
+
+  /* loop through the list to check if we already got this origin */
+  item = list;
+  do {
+    if(curl_strequal(item->origin, origin)) {
+      item->startat = startat;
+      return list;
+    }
+    last_item = item;
+    item = item->next;
+  } while(item);
+
+  /* origin was not found so we create a new item and append it to the list */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+
+  new_item->origin = curlx_strdup(origin);
+  new_item->startat = startat;
+  new_item->next = NULL;
+  last_item->next = new_item;
+  return list;
+}
+
+/*
+ * Check the list if it contains the given origin and return it.
+ * Returns NULL if the origin was not found in the list.
+ */
+static struct curl_429_list *curl_429_delay_get(struct curl_429_list *list,
+                                                const char *origin)
+{
+  struct curl_429_list *item = list;
+
+  /* loop through the list to find this origin */
+  while(item) {
+    if(curl_strequal(item->origin, origin)) {
+      return item;
+    }
+    item = item->next;
+  }
+
+  return NULL; /* origin not found */
+}
+
+/* Free all the elements and their data. */
+static void curl_429_delay_free_all(struct curl_429_list *list)
+{
+  struct curl_429_list *next;
+  struct curl_429_list *item;
+
+  if(!list)
+    return;
+
+  item = list;
+  do {
+    next = item->next;
+    curlx_safefree(item->origin);
+    curlx_free(item);
+    item = next;
+  } while(next);
+}
+
+/*
+ * extract the scheme, host and port from the URL and write it to porigin
+ * porigin needs to be freed by the user of this function
+ * if the URL is invalid origin is set to "-/-/-"
+ */
+static CURLcode set_per_transfer_origin(const char *url, char **porigin)
+{
+  char *host = NULL;
+  char *port = NULL;
+  char *scheme = NULL;
+  char *origin = NULL;
+  size_t len_origin = 0;
+  CURLUcode uerr = CURLUE_OK;
+  CURLU *uh = curl_url();
+
+  uerr = curl_url_set(uh, CURLUPART_URL, url, CURLU_GUESS_SCHEME);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_HOST, &host, CURLU_URLDECODE);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_PORT, &port, CURLU_DEFAULT_PORT);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_SCHEME, &scheme, CURLU_DEFAULT_SCHEME);
+  if(uerr)
+    goto urlerr;
+
+  len_origin = strlen(host) + strlen(port) + strlen(scheme) + 3;
+  origin = curlx_malloc(len_origin);
+  if(!origin) {
+    curl_url_cleanup(uh);
+    return CURLE_OUT_OF_MEMORY;
+  }
+  curl_msnprintf(origin, len_origin, "%s/%s/%s", host, port, scheme);
```

</details>

---
#### #48 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 195
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3172702761
- **Posted:** 2026-05-01T09:12:05Z

<details open>
<summary><b>Original (English)</b></summary>

Fixed

</details>

<details>
<summary><b>中文翻译</b></summary>

固定的

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
```

</details>

---
#### #49 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 1588
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3172865269
- **Posted:** 2026-05-01T10:22:19Z

<details open>
<summary><b>Original (English)</b></summary>

No

</details>

<details>
<summary><b>中文翻译</b></summary>

不

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -1423,6 +1582,11 @@ static CURLcode create_single(struct OperationConfig *config,
     if(!per->url)
       break;
 
+    /* store the origin in the per transfer struct for 429 delay checks */
+    result = set_per_transfer_origin(per->url, &per->origin);
+    if(result)
+      return result;
```

</details>

---
#### #50 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 211
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3172867646
- **Posted:** 2026-05-01T10:23:24Z

<details open>
<summary><b>Original (English)</b></summary>

I prefer rounding down.

</details>

<details>
<summary><b>中文翻译</b></summary>

我更喜欢向下舍入。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,153 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                const char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item;
+  struct curl_429_list *last_item;
+  struct curl_429_list *new_item;
+  time_t startat = time(NULL) + (delayms / 1000);
```

</details>

---
#### #51 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 683
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3255503595
- **Posted:** 2026-05-17T21:21:38Z

<details open>
<summary><b>Original (English)</b></summary>

How do I get out of this function here with CURLE_OUT_OF_MEMORY?

</details>

<details>
<summary><b>中文翻译</b></summary>

如何使用 CURLE_OUT_OF_MEMORY 退出此函数？

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -628,15 +682,11 @@ static CURLcode retrycheck(struct OperationConfig *config,
 
     /* The retry delay for 429 applies to all requests to the same host.
        Update the global 429 delay list for this host. */
-    if(is_http_429_error) {
-      char *host = NULL;
-      CURLU *hurl = curl_url();
-      curl_url_set(hurl, CURLUPART_URL, per->url, CURLU_GUESS_SCHEME);
-      curl_url_get(hurl, CURLUPART_HOST, &host, CURLU_URLDECODE);
-      http_429_list = curl_429_delay_set(http_429_list, host, *delayms);
+    if(http_error == 429) {
+      http_429_list = curl_429_delay_set(http_429_list,
+                                         per->origin, *delayms);
       if(!http_429_list)
         return CURLE_OUT_OF_MEMORY;
```

</details>

---
#### #52 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 674
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3337368559
- **Posted:** 2026-06-01T21:47:51Z

<details open>
<summary><b>Original (English)</b></summary>

what if the return code is *not* 429, but it was before. Shouldn't the entry then get removed from the 429 list again?

</details>

<details>
<summary><b>中文翻译</b></summary>

如果返回码不是* 429，而是之前的结果怎么办？那么该条目是否应该再次从 429 列表中删除？

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -523,6 +676,17 @@ static CURLcode retrycheck(struct OperationConfig *config,
       /* no retry */
       return CURLE_OK;
     per->retry_remaining--;
+    per->num_retries++;
+    *delayms = sleeptime;
+
+    /* The retry delay for 429 applies to all requests to the same host.
+       Update the global 429 delay list for this host. */
+    if(http_error == 429) {
```

</details>

---
#### #53 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 321
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3340675445
- **Posted:** 2026-06-02T11:02:50Z

<details open>
<summary><b>Original (English)</b></summary>

It's useful when the URL is invalid. This will be handled at a later stage and with a dummy it will get to that later stage where other valid URLs will still be processed.

</details>

<details>
<summary><b>中文翻译</b></summary>

当 URL 无效时它很有用。这将在稍后阶段处理，并且使用虚拟程序将进入稍后阶段，其中其他有效 URL 仍将被处理。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,156 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item = NULL;
+  struct curl_429_list *last_item = NULL;
+  struct curl_429_list *new_item = NULL;
+  time_t startat = delayms ? time(NULL) + (delayms / 1000) : 0;
+
+  /* try to find the origin in the existing list and update it's timer */
+  if(list) {
+    item = list;
+    do {
+      if(curl_strequal(item->origin, origin)) {
+        item->startat = startat;
+        return list;
+      }
+      last_item = item;
+      item = item->next;
+    } while(item);
+  }
+
+  /* origin not found, so we create a new item */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+  new_item->origin = origin;
+  if(!new_item->origin) {
+    curlx_free(new_item);
+    return NULL;
+  }
+  new_item->startat = startat;
+  new_item->next = NULL;
+  if(!list)
+    return new_item; /* the new item is the newly created list */
+  last_item->next = new_item;
+  return list;
+}
+
+/*
+ * Check the list if it contains the given origin and return it.
+ * Returns NULL if the origin was not found in the list.
+ */
+static struct curl_429_list *curl_429_delay_get(struct curl_429_list *list,
+                                                const char *origin)
+{
+  struct curl_429_list *item = list;
+
+  /* loop through the list to find this origin */
+  while(item) {
+    if(curl_strequal(item->origin, origin)) {
+      return item;
+    }
+    item = item->next;
+  }
+
+  return NULL; /* origin not found */
+}
+
+/* Free all the elements and their data. */
+static void curl_429_delay_free_all(struct curl_429_list *list)
+{
+  struct curl_429_list *next;
+  struct curl_429_list *item;
+
+  if(!list)
+    return;
+
+  item = list;
+  do {
+    next = item->next;
+    curlx_free(item);
+    item = next;
+  } while(next);
+}
+
+/*
+ * extract the host, port and scheme from the URL and write it to porigin
+ * porigin needs to be freed by the user of this function
+ * if the URL is invalid origin is set to "-/-/-"
+ */
+static CURLcode set_per_transfer_origin(const char *url, char **porigin)
+{
+  char *host = NULL;
+  char *port = NULL;
+  char *scheme = NULL;
+  char *origin = NULL;
+  size_t len_origin = 0;
+  CURLcode err = CURLE_OK;
+  CURLUcode uerr = CURLUE_OK;
+  CURLU *uh = curl_url();
+
+  uerr = curl_url_set(uh, CURLUPART_URL, url, CURLU_GUESS_SCHEME);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_HOST, &host, CURLU_URLDECODE);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_PORT, &port, CURLU_DEFAULT_PORT);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_SCHEME, &scheme, CURLU_DEFAULT_SCHEME);
+  if(uerr)
+    goto urlerr;
+
+  len_origin = strlen(host) + strlen(port) + strlen(scheme) + 3;
+  origin = curlx_malloc(len_origin);
+  if(!origin) {
+    err = CURLE_OUT_OF_MEMORY;
+    goto clean;
+  }
+  curl_msnprintf(origin, len_origin, "%s/%s/%s", host, port, scheme);
+  *porigin = origin;
+  err = CURLE_OK;
+  goto clean;
+
+urlerr:
+  origin = curlx_strdup("-/-/-");
```

</details>

---
#### #54 — @htasta2

- **File:** `src/tool_operate.c`
- **Line:** 674
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3340709581
- **Posted:** 2026-06-02T11:09:22Z

<details open>
<summary><b>Original (English)</b></summary>

Do you mean the delay should be adjusted? (I don't remove them from the list until the very end)

This is for parallel transfers so the reply with 429 might get to us faster than the last good one with f.e. 200, this would then result it many more 429 because we didn't respect the last one.

The order we initiated the transfers in isn't necessarily the order we receive them in. It's a global block/delay on the host/port/scheme, which is likely to be triggered multiple times because multiple transfers are active at the same time so a 429 is what counts not any other "good" responses.

</details>

<details>
<summary><b>中文翻译</b></summary>

您的意思是应该调整延迟吗？ （直到最后我才将它们从列表中删除）

这是为了并行传输，因此 429 的回复可能比最后一个带有 f.e. 的回复更快地到达我们。 200，这会导致更多的 429，因为我们不尊重最后一个。

我们发起传输的顺序不一定是我们接收传输的顺序。这是主机/端口/方案上的全局阻止/延迟，它可能会被多次触发，因为多个传输同时处于活动状态，因此 429 不计算任何其他“良好”响应。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -523,6 +676,17 @@ static CURLcode retrycheck(struct OperationConfig *config,
       /* no retry */
       return CURLE_OK;
     per->retry_remaining--;
+    per->num_retries++;
+    *delayms = sleeptime;
+
+    /* The retry delay for 429 applies to all requests to the same host.
+       Update the global 429 delay list for this host. */
+    if(http_error == 429) {
```

</details>

---
#### #55 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 311
- **Comment URL:** https://github.com/curl/curl/pull/21355#discussion_r3511161323
- **Posted:** 2026-07-02T07:15:32Z

<details open>
<summary><b>Original (English)</b></summary>

> You told me to use msnprintf, that's why I used it.

Then the conditions were different or I didn't understand what you were asking. We prefer avoiding "raw" allocs + fiddling and rather use functions that handle it themselves.

</details>

<details>
<summary><b>中文翻译</b></summary>

> 你告诉我使用msnprintf，这就是我使用它的原因。

然后条件不同或者我不明白你在问什么。我们更喜欢避免“原始”分配+摆弄，而是使用自己处理它的函数。

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -185,6 +185,157 @@ static curl_off_t VmsSpecialSize(const char *name,
 }
 #endif /* __VMS */
 
+/* linked-list structure for the 429 delay */
+struct curl_429_list {
+  char *origin;
+  time_t startat;
+  struct curl_429_list *next;
+};
+
+/* a list of origins and their delay timer for 429 errors */
+static struct curl_429_list *http_429_list = NULL;
+
+/*
+ * Set the delay for new transfers for a given origin.
+ * If the origin is not found, a new item is appended to the list.
+ * If the list is NULL a new list will be created.
+ * On error the function returns NULL, otherwise the list is returned.
+ */
+static struct curl_429_list *curl_429_delay_set(struct curl_429_list *list,
+                                                char *origin,
+                                                uint32_t delayms)
+{
+  struct curl_429_list *item = NULL;
+  struct curl_429_list *last_item = NULL;
+  struct curl_429_list *new_item = NULL;
+  time_t startat = delayms ? time(NULL) + (delayms / 1000) : 0;
+
+  /* try to find the origin in the existing list and update it's timer */
+  if(list) {
+    item = list;
+    do {
+      if(curl_strequal(item->origin, origin)) {
+        item->startat = startat;
+        return list;
+      }
+      last_item = item;
+      item = item->next;
+    } while(item);
+  }
+
+  /* origin not found, so we create a new item */
+  new_item = curlx_malloc(sizeof(struct curl_429_list));
+  if(!new_item)
+    return NULL;
+  new_item->origin = curlx_strdup(origin);
+  if(!new_item->origin) {
+    curlx_free(new_item);
+    return NULL;
+  }
+  new_item->startat = startat;
+  new_item->next = NULL;
+  if(!list)
+    return new_item; /* the new item is the newly created list */
+  last_item->next = new_item;
+  return list;
+}
+
+/*
+ * Check the list if it contains the given origin and return it.
+ * Returns NULL if the origin was not found in the list.
+ */
+static struct curl_429_list *curl_429_delay_get(struct curl_429_list *list,
+                                                const char *origin)
+{
+  struct curl_429_list *item = list;
+
+  /* loop through the list to find this origin */
+  while(item) {
+    if(curl_strequal(item->origin, origin)) {
+      return item;
+    }
+    item = item->next;
+  }
+
+  return NULL; /* origin not found */
+}
+
+/* Free all the elements and their data. */
+static void curl_429_delay_free_all(struct curl_429_list *list)
+{
+  struct curl_429_list *next;
+  struct curl_429_list *item;
+
+  if(!list)
+    return;
+
+  item = list;
+  do {
+    next = item->next;
+    curlx_free(item->origin);
+    curlx_free(item);
+    item = next;
+  } while(next);
+}
+
+/*
+ * extract the host, port and scheme from the URL and write it to porigin
+ * porigin needs to be freed by the user of this function
+ * if the URL is invalid origin is set to "-/-/-"
+ */
+static CURLcode set_per_transfer_origin(const char *url, char **porigin)
+{
+  char *host = NULL;
+  char *port = NULL;
+  char *scheme = NULL;
+  char *origin = NULL;
+  size_t len_origin = 0;
+  CURLcode err = CURLE_OK;
+  CURLUcode uerr = CURLUE_OK;
+  CURLU *uh = curl_url();
+
+  uerr = curl_url_set(uh, CURLUPART_URL, url, CURLU_GUESS_SCHEME);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_HOST, &host, CURLU_URLDECODE);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_PORT, &port, CURLU_DEFAULT_PORT);
+  if(uerr)
+    goto urlerr;
+  uerr = curl_url_get(uh, CURLUPART_SCHEME, &scheme, CURLU_DEFAULT_SCHEME);
+  if(uerr)
+    goto urlerr;
+
+  len_origin = strlen(host) + strlen(port) + strlen(scheme) + 3;
+  origin = curlx_malloc(len_origin);
```

</details>


---

*Report generated by PR Review Analyzer • [curl/curl#21355](https://github.com/curl/curl/pull/21355)*

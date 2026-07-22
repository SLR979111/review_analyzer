# PR Review Analysis Report

**Generated:** 2026-07-22 15:49:21

## PR Overview

| Field | Value |
|-------|-------|
| **Title** | [Adds support for the IPFS protocols:](https://github.com/curl/curl/pull/8805) |
| **Author** | @markg85 |
| **State** | closed |
| **Created** | 2022-05-05T16:47:01Z |
| **Total Comments** | 130 |
| **High-Quality** | 74 |

### Description

This is definitely a **WIP** branch.
It adds support for the IPFS protocols (`ipfs://` and `ipns://`).

This code seems to be working already so now i'm looking for feedback to tidy it up for the eventual merger in curl.

## Comment Statistics

| Category | Count | Percentage |
|----------|-------|------------|
| 🐛 Bug | 48 | 36.9% |
| 🎨 Style | 7 | 5.4% |
| 🏷️ Naming | 2 | 1.5% |
| ⚡ Performance | 0 | 0.0% |
| 🏗️ Design | 1 | 0.8% |
| 🧪 Testing | 1 | 0.8% |
| 📝 Documentation | 8 | 6.2% |
| 💬 Other | 63 | 48.5% |

### Distribution

🐛 **Bug** (48): ██████████████
🎨 **Style** (7): ██
🏷️ **Naming** (2): 
🏗️ **Design** (1): 
🧪 **Testing** (1): 
📝 **Documentation** (8): ██
💬 **Other** (63): ███████████████████

## Top Reviewers (2+ comments)

| Reviewer | Count |
|------|-------|
| @bagder | 63 |
| @markg85 | 46 |
| @lidel | 10 |
| @github-advanced-security[bot] | 4 |
| @sonatype-lift[bot] | 3 |
| @jzakrzewski | 3 |

## Review Comments by Category

- [🐛 Bug](#bug) (48 comments)
- [🎨 Style](#style) (7 comments)
- [🏷️ Naming](#naming) (2 comments)
- [⚡ Performance](#performance) (0 comments)
- [🏗️ Design](#design) (1 comments)
- [🧪 Testing](#testing) (1 comments)
- [📝 Documentation](#documentation) (8 comments)
- [💬 Other](#other) (63 comments)
- [★ High-Quality](#high-quality) (74 comments)

### 🐛 Bug

*48 comments*

---
#### #1 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 707
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866513238
- **Posted:** 2022-05-06T06:04:23Z

<details open>
<summary><b>Original (English)</b></summary>

Note that this returns allocated memory that needs to be freed.

</details>

<details>
<summary><b>Diff Context</b></summary>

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

- **File:** `src/tool_operate.c`
- **Line:** 701
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866513363
- **Posted:** 2022-05-06T06:04:42Z

<details open>
<summary><b>Original (English)</b></summary>

This can return NULL on failure that you need to handle.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #3 — @bagder ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 710
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866513495
- **Posted:** 2022-05-06T06:05:00Z

<details open>
<summary><b>Original (English)</b></summary>

This might return NULL.

Also, finding home via HOME only seems too naive, see how we use `findfile()` for this elsewhere. Shouldn't this be similar?

</details>

<details>
<summary><b>Diff Context</b></summary>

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

- **File:** `src/tool_operate.c`
- **Line:** 684
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866513604
- **Posted:** 2022-05-06T06:05:15Z

<details open>
<summary><b>Original (English)</b></summary>

This might return NULL

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #5 — @bagder ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 728
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866515965
- **Posted:** 2022-05-06T06:10:48Z

<details open>
<summary><b>Original (English)</b></summary>

You already checked the scheme when this function is invoked, do you really need to add an extra (inferior because you shouldn't assume URL syntax) check here?

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #6 — @bagder ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866516455
- **Posted:** 2022-05-06T06:11:50Z

<details open>
<summary><b>Original (English)</b></summary>

You should not assume that the URL starts with 7 bytes. Think a URL with a "bad" number of slashes. You must properly parse the URL or use already parsed/extracted components.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #7 — @bagder ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 753
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866517250
- **Posted:** 2022-05-06T06:13:40Z

<details open>
<summary><b>Original (English)</b></summary>

Why is IPFS so magic that it needs followlocation explicitly set? What if the user wants to check the first response only?

</details>

<details>
<summary><b>Diff Context</b></summary>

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

- **File:** `src/tool_operate.c`
- **Line:** 757
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866518233
- **Posted:** 2022-05-06T06:15:50Z

<details open>
<summary><b>Original (English)</b></summary>

Shouldn't this now check `*url` ?

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #9 — @markg85 ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 740
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r930153218
- **Posted:** 2022-07-26T16:05:03Z

<details open>
<summary><b>Original (English)</b></summary>

The "spec" is here: https://github.com/ipfs/kubo/issues/8847
To be fair here, the IPFS reference implementation (kubo) doesn't implement this yet. It will soon as other applications are already reliant on this and it follows the same logic as the IPFS API file, which is described here https://github.com/ipfs/specs/blob/main/REPO_FS.md#api

This file will always be generated. If there's white-space it's a bug or a user error.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #10 — @markg85 ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r930165829
- **Posted:** 2022-07-26T16:12:40Z

<details open>
<summary><b>Original (English)</b></summary>

Right, this is where tooling and library logic really overlap. If the curl library were to be adjusted to recognize the ipfs and ipns protocols properly then i could've just used that logic to determine a proper url.

We - sorta - decided this stuff should be in the tooling side for IPFS by which i assume i need to rewrite a (small) part of the url parsing logic to make sure it's a "valid enough" url. Aka, starts with ipfs://<something> or ipns://<something>

</details>

<details>
<summary><b>Diff Context</b></summary>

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

- **File:** `src/tool_operate.c`
- **Line:** 728
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r930166555
- **Posted:** 2022-07-26T16:13:25Z

<details open>
<summary><b>Original (English)</b></summary>

Agreed. I do need some checks but this one is perhaps a bit too "loose".

</details>

<details>
<summary><b>Diff Context</b></summary>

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

- **File:** `src/tool_operate.c`
- **Line:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r930476626
- **Posted:** 2022-07-26T22:56:11Z

<details open>
<summary><b>Original (English)</b></summary>

Feel free to give me a hint at which function i should look ;)

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #13 — @sonatype-lift[bot] ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 782
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r931488585
- **Posted:** 2022-07-27T19:02:38Z

<details open>
<summary><b>Original (English)</b></summary>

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
<summary><b>Diff Context</b></summary>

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
#### #14 — @lidel ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 753
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r933311917
- **Posted:** 2022-07-29T14:08:31Z

<details open>
<summary><b>Original (English)</b></summary>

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
<summary><b>Diff Context</b></summary>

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
#### #15 — @bagder ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 753
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r935670749
- **Posted:** 2022-08-02T14:30:46Z

<details open>
<summary><b>Original (English)</b></summary>

The redirect example above is another way for the default gateway to snoop and tamper with IPFS traffic and I would imagine that users would not like that as a default behavior and I do not want to push innocent users into that without big warning signs. I don't think examples should use `-L`, they should recommend not using redirect gateways as they make users lose their privacy and more.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #16 — @lidel ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 753
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r943468392
- **Posted:** 2022-08-11T13:12:18Z

<details open>
<summary><b>Original (English)</b></summary>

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
<summary><b>Diff Context</b></summary>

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
#### #17 — @bagder ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 757
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r943525262
- **Posted:** 2022-08-11T14:03:35Z

<details open>
<summary><b>Original (English)</b></summary>

Note that we indent the "line after" to the level of the open parentheses, so the `|` there should be under the 'i' in the line above.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #18 — @bagder ★ High-Quality

- **File:** `docs/IPFS.md`
- **Line:** 2
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984035118
- **Posted:** 2022-09-29T21:25:10Z

<details open>
<summary><b>Original (English)</b></summary>

You will need to extend `.github/scripts/spellcheck.words` with IPFS and IPNS at least, to please the spellchecker.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
```

</details>

---
#### #19 — @bagder ★ High-Quality

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 14
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984037590
- **Posted:** 2022-09-29T21:29:02Z

<details open>
<summary><b>Original (English)</b></summary>

The gateway should be specified as a URL, preferably with a `https://` prefix, right? Maybe that should be made clearer?

Not sure if it needs to, but since that then makes a HTTPS request under the hood curl is subject to the regular certificate checks and handling, treating the gateway as a server, which also might help users to understand how to work with this.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #20 — @markg85 ★ High-Quality

- **File:** `docs/IPFS.md`
- **Line:** 9
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984073597
- **Posted:** 2022-09-29T22:38:52Z

<details open>
<summary><b>Original (English)</b></summary>

? There is no backtick in the section/line you comment on. The only one i saw (and removed locally) is the one on line 4.

Or do you mean that all "code blocks" that have \``` and end with \``` should all be removed?

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #21 — @bagder ★ High-Quality

- **File:** `docs/IPFS.md`
- **Line:** 9
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984250588
- **Posted:** 2022-09-30T06:29:44Z

<details open>
<summary><b>Original (English)</b></summary>

I mean you should write the URL within backticks:
`http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #22 — @bagder ★ High-Quality

- **File:** `.github/scripts/spellcheck.words`
- **Line:** 174
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985455351
- **Posted:** 2022-10-03T07:31:04Z

<details open>
<summary><b>Original (English)</b></summary>

This does not seem right. It is not a word to accept I think. You should probably rather quote this correctly in the documentation.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -171,6 +171,7 @@ doxygen
 drftpd
 dsa
 Dudka
+dweb
```

</details>

---
#### #23 — @bagder ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 867
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985470615
- **Posted:** 2022-10-03T07:43:34Z

<details open>
<summary><b>Original (English)</b></summary>

This would also match the schemes `ipfsXXXX://` and `ipnsYYYYY://`, right? I think this should use `curl_strequal()` instead.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #24 — @lidel ★ High-Quality

- **File:** `docs/IPFS.md`
- **Line:** 67
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r986979571
- **Posted:** 2022-10-04T14:55:09Z

<details open>
<summary><b>Original (English)</b></summary>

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
<summary><b>Diff Context</b></summary>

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
#### #25 — @bagder ★ High-Quality

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 9
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r992016434
- **Posted:** 2022-10-11T08:40:21Z

<details open>
<summary><b>Original (English)</b></summary>

This is not a complete example. Even if we want to keep it short, shouldn't the `ipfs://` part at least get a few hash-looking letters to the right of the double-slashes?

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #26 — @markg85 ★ High-Quality

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 7
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r992237474
- **Posted:** 2022-10-11T12:05:38Z

<details open>
<summary><b>Original (English)</b></summary>

"See-also" makes 0 sense. It's only there because it must be there. I'm fine changing it to whatever is acceptable, anything you put there won't be useful at all.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #27 — @markg85 ★ High-Quality

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 9
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r992239625
- **Posted:** 2022-10-11T12:07:25Z

<details open>
<summary><b>Original (English)</b></summary>

I'll add the big buck bunny hash as an example. It's open source, non affiliated and should even work when a user wants to try it out.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #28 — @markg85 ★ High-Quality

- **File:** `docs/IPFS.md`
- **Line:** 36
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001969642
- **Posted:** 2022-10-21T16:15:05Z

<details open>
<summary><b>Original (English)</b></summary>

That fails your checks. A line must start with a capital letter. I'm fine calling it Curl, curl, cURL or even a mixture thereof. As long as it doesn't fail compilation.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -33,7 +33,7 @@ When you provide no additional details to cURL then cURL will:
 If cURL fails you'll be presented with an error message and a link to this page to the option most applicable to solving the issue.
 
 ### --ipfs-gateway argument
-You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. cURL won't fallback to the other options if the provided gateway didn't work.
+You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. CURL won't fallback to the other options if the provided gateway didn't work.
```

</details>

---
#### #29 — @github-advanced-security[bot] ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 789
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001971315
- **Posted:** 2022-10-21T16:17:11Z

<details open>
<summary><b>Original (English)</b></summary>

## Possibly wrong buffer size in string copy

Potentially unsafe call to strncpy; third argument should be size of destination.

[Show more details](https://github.com/curl/curl/security/code-scanning/163)

</details>

<details>
<summary><b>Diff Context</b></summary>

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

- **File:** `docs/IPFS.md`
- **Line:** 36
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001975100
- **Posted:** 2022-10-21T16:21:28Z

<details open>
<summary><b>Original (English)</b></summary>

If not, the test is buggy.

</details>

<details>
<summary><b>Diff Context</b></summary>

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

- **File:** `src/tool_operate.c`
- **Line:** 788
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001976642
- **Posted:** 2022-10-21T16:23:18Z

<details open>
<summary><b>Original (English)</b></summary>

malloc() can return NULL and curl needs to deal with it nicely.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #32 — @sonatype-lift[bot] ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 789
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001984603
- **Posted:** 2022-10-21T16:33:10Z

<details open>
<summary><b>Original (English)</b></summary>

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
<summary><b>Diff Context</b></summary>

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
#### #33 — @markg85 ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 789
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001987196
- **Posted:** 2022-10-21T16:35:55Z

<details open>
<summary><b>Original (English)</b></summary>

For the record, disagreed. The destination is a pointer, not a buffer.
Stackoverflow thinks so too, so it must be right ;) (i'm missing a +1 though)
https://stackoverflow.com/questions/9593798/proper-way-to-copy-c-strings

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #34 — @github-advanced-security[bot] ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 794
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001994876
- **Posted:** 2022-10-21T16:44:32Z

<details open>
<summary><b>Original (English)</b></summary>

## Possibly wrong buffer size in string copy

Potentially unsafe call to strncpy; third argument should be size of destination.

[Show more details](https://github.com/curl/curl/security/code-scanning/164)

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #35 — @github-advanced-security[bot] ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 794
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1002013230
- **Posted:** 2022-10-21T17:07:50Z

<details open>
<summary><b>Original (English)</b></summary>

## Possibly wrong buffer size in string copy

Potentially unsafe call to strncpy; third argument should be size of destination.

[Show more details](https://github.com/curl/curl/security/code-scanning/165)

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #36 — @bagder ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 848
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1024121991
- **Posted:** 2022-11-16T15:00:38Z

<details open>
<summary><b>Original (English)</b></summary>

No need to check for NULL before calling `curl_free()`. It deals with NULL fine.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #37 — @markg85 ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 712
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1030731330
- **Posted:** 2022-11-23T17:43:25Z

<details open>
<summary><b>Original (English)</b></summary>

@jzakrzewski I see. Any hint on what a proper fix is there? I can't do the strlen earlier as that will crash if `gateway` = `null` (tried it). Sure, i can put it in a scoped variable, but then i'm wondering what's better. one extra strlen or another if checking for length?

</details>

<details>
<summary><b>Diff Context</b></summary>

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

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 6
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1280165900
- **Posted:** 2023-08-01T06:34:17Z

<details open>
<summary><b>Original (English)</b></summary>

This version number needs updating

</details>

<details>
<summary><b>Diff Context</b></summary>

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

- **File:** `src/tool_operate.c`
- **Line:** 791
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1280171225
- **Posted:** 2023-08-01T06:41:08Z

<details open>
<summary><b>Original (English)</b></summary>

what if this returns NULL?

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #40 — @markg85 ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 791
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1285262155
- **Posted:** 2023-08-06T21:04:01Z

<details open>
<summary><b>Original (English)</b></summary>

fireworks :)

I get it though it would be hypothetical and beyond unlikely imho. The function gets called from url_proto which itself also make such an object and only proceeds if that works.

Anyhow, guarded against it. As it should.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #41 — @bagder ★ High-Quality

- **File:** `.github/scripts/spellcheck.words`
- **Line:** 350
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1295516304
- **Posted:** 2023-08-16T07:54:40Z

<details open>
<summary><b>Original (English)</b></summary>

For most acronyms we decide on a single way to write them and then try to be consistent. Thanks to them being considered bad spelling when done wrong. Should we not stick to one casing for these IPFS acronyms as well?

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #42 — @bagder ★ High-Quality

- **File:** `.github/scripts/spellcheck.words`
- **Line:** 352
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1295517014
- **Posted:** 2023-08-16T07:55:16Z

<details open>
<summary><b>Original (English)</b></summary>

This is clearly not a correctly spelled word! We need to find another way to not mark this as a misspell.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #43 — @markg85 ★ High-Quality

- **File:** `.github/scripts/spellcheck.words`
- **Line:** 387
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1295555398
- **Posted:** 2023-08-16T08:26:15Z

<details open>
<summary><b>Original (English)</b></summary>

KUBO (used to be called go-ipfs) is the software name implementing the IPFS protocol stack. I thought the docs as-written had this name in it thus it made sense adding it here. But that's no longer the case in the docs so this one should go.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -378,6 +384,7 @@ kqueue
 Krb
 krb
 Kubernetes
+KUBO
```

</details>

---
#### #44 — @bagder ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 1514
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1299240805
- **Posted:** 2023-08-19T18:56:10Z

<details open>
<summary><b>Original (English)</b></summary>

Since we already check that `proto` is non-NULL three lines up, there is no need for "safe" versions here...

</details>

<details>
<summary><b>Diff Context</b></summary>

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

- **File:** `src/tool_operate.c`
- **Line:** 1774
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1299240991
- **Posted:** 2023-08-19T18:58:32Z

<details open>
<summary><b>Original (English)</b></summary>

Again you first check `proto` so there is no need for "safe" checks.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #46 — @bagder ★ High-Quality

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 6
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1328392082
- **Posted:** 2023-09-18T08:25:14Z

<details open>
<summary><b>Original (English)</b></summary>

You can probably bump this top `8.4.0` now, as it looks like it should merge there.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #47 — @bagder ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 888
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1328393163
- **Posted:** 2023-09-18T08:26:09Z

<details open>
<summary><b>Original (English)</b></summary>

TODO: we need to make sure the ipfs docs appear on the site on this URL. It's a job for me once this has merged.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #48 — @lidel ★ High-Quality

- **File:** `docs/IPFS.md`
- **Line:** 5
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1333235559
- **Posted:** 2023-09-21T15:15:47Z

<details open>
<summary><b>Original (English)</b></summary>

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
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
+
+In IPFS there are two protocols. IPFS and IPNS (their workings are explained in detail [here](https://docs.ipfs.tech/concepts/)). The ideal way to access data on the IPFS network is trough those protocols. For example to access the Big Buck Bunny video the ideal way to access it is like: `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
+
```

</details>


### 🎨 Style

*7 comments*

---
#### #49 — @bagder ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 740
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866514968
- **Posted:** 2022-05-06T06:08:40Z

<details open>
<summary><b>Original (English)</b></summary>

This seems very strict. What if the file has no CR and only LF or neither? What if there's a whitespace? Where's the spec for this new file format you add support for here?

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #50 — @bagder ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 873
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r981273781
- **Posted:** 2022-09-27T13:50:04Z

<details open>
<summary><b>Original (English)</b></summary>

I think it is better to leave out the anchor part of the URL. It seems a little fragile as that might change over time while the path is likely to remain working. That goes for the other messages too.

Another minor nit could perhaps be that we indent following lines with the open parenthesis on the line above, not with the string above.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #51 — @lidel ★ High-Quality

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 43
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r986988312
- **Posted:** 2022-10-04T15:00:35Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
A mitigation could be to request response in a verifiable format, allowing you
to locally verify the data integrity. Consult the docs page on delegating trust
and verifiable retrieval of content-addressed data:
https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless
```

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #52 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 804
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1280170010
- **Posted:** 2023-08-01T06:39:35Z

<details open>
<summary><b>Original (English)</b></summary>

4-space indent level instead of 2.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #53 — @bagder ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 1508
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1295527873
- **Posted:** 2023-08-16T08:04:52Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
        if((!strcmp(use_proto.proto, "ipfs") ||
            !strcmp(use_proto.proto, "ipns")) &&
           use_proto.result) {
```

We usually put the operands at the end of the line and indent the following line 
according to the open paren in the previous line.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #54 — @lidel ★ High-Quality

- **File:** `docs/IPFS.md`
- **Line:** 9
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1333264671
- **Posted:** 2023-09-21T15:35:29Z

<details open>
<summary><b>Original (English)</b></summary>

nit: 
- Kubo is one of many implementations of IPFS Gateway (like Nginx and Caddy for HTTP), let's make it more obvious
- linking to specs may be more future-proof and useful for someone trying to understand how compatible endpoint looks like

```suggestion
If you were to be [running your own IPFS node (like Kubo)](https://docs.ipfs.tech/how-to/command-line-quick-start/) then you, by default, also have a [local gateway](https://specs.ipfs.tech/http-gateways/) running. In it's default configuration the earlier example would then also work in this link: `http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
```

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #55 — @lidel ★ High-Quality

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 14
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1333275311
- **Posted:** 2023-09-21T15:42:35Z

<details open>
<summary><b>Original (English)</b></summary>

nit: this seems outdated, IPFS_GATEWAY is checked first, let's mention it
```suggestion
check if IPFS_GATEWAY environment variable is set,
or if ~/.ipfs/gateway plain text file exists.
```

</details>

<details>
<summary><b>Diff Context</b></summary>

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


### 🏷️ Naming

*2 comments*

---
#### #56 — @markg85 ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r931176203
- **Posted:** 2022-07-27T15:02:12Z

<details open>
<summary><b>Original (English)</b></summary>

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
<summary><b>Diff Context</b></summary>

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
#### #57 — @jzakrzewski ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r931185772
- **Posted:** 2022-07-27T15:10:30Z

<details open>
<summary><b>Original (English)</b></summary>

I'd really go with 1. Just slap a comment on it, immediately assign to a better named-variable and you're done.

</details>

<details>
<summary><b>Diff Context</b></summary>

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


### 🏗️ Design

*1 comments*

---
#### #58 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r930460935
- **Posted:** 2022-07-26T22:24:43Z

<details open>
<summary><b>Original (English)</b></summary>

libcurl has a URL parser API sitting just waiting to be used...

</details>

<details>
<summary><b>Diff Context</b></summary>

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

*1 comments*

---
#### #59 — @bagder ★ High-Quality

- **Review URL:** https://github.com/curl/curl/pull/8805#pullrequestreview-1127911220
- **Posted:** 2022-10-03T07:46:06Z

<details open>
<summary><b>Original (English)</b></summary>

Yes, a few test cases would be good now.

But this also still has merge conflicts: rebase on top of master and force-push.

</details>


### 📝 Documentation

*8 comments*

---
#### #60 — @sonatype-lift[bot] ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 731
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866365037
- **Posted:** 2022-05-05T22:41:22Z

<details open>
<summary><b>Original (English)</b></summary>

*RESOURCE_LEAK:*  resource of type `_IO_FILE` acquired to `return` by call to `fopen()` at line 685, column 18 is not released after line 690, column 7.

(at-me [in a reply](https://help.sonatype.com/lift/talking-to-lift) with `help` or `ignore`)

---

Was this a good recommendation?
[ [🙁 Not relevant](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=1) ] - [ [😕 Won't fix](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=2) ] - [ [😑 Not critical, will fix](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=3) ] - [ [🙂 Critical, will fix](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=4) ] - [ [😊 Critical, fixing now](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=5) ]

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #61 — @markg85

- **File:** `src/tool_getparam.c`
- **Line:** 916
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985665772
- **Posted:** 2022-10-03T11:13:55Z

<details open>
<summary><b>Original (English)</b></summary>

Note to self.. ;)
Fix the comment.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -912,6 +913,10 @@ ParameterError getparameter(const char *flag, /* f or -long-flag */
           return PARAM_BAD_NUMERIC;
         break;
 
+      case 'S': /* doh-url */
```

</details>

---
#### #62 — @markg85 ★ High-Quality

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 27
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985680831
- **Posted:** 2022-10-03T11:33:30Z

<details open>
<summary><b>Original (English)</b></summary>

Very good point! Fixed in next push (also refers to https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless)

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #63 — @lidel ★ High-Quality

- **File:** `docs/IPFS.md`
- **Line:** 4
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r986831220
- **Posted:** 2022-10-04T12:56:25Z

<details open>
<summary><b>Original (English)</b></summary>

This intro could benefit from additional references to docs:

```suggestion
In IPFS there are two protocols. [IPFS](https://docs.ipfs.tech/concepts/what-is-ipfs/) (immutable data) and [IPNS](https://docs.ipfs.tech/concepts/ipns/) (mutable pointers to immutable data). Their workings are explained in detail [here](https://docs.ipfs.tech/concepts/). The ideal way to access data on the IPFS network is trough those protocols, ensuring the address is not tied to a specific location (HTTP server). For example,  the Big Buck Bunny video can be found by its content-addressing identifier ([CID](https://docs.ipfs.tech/concepts/glossary/#cid)) : `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
+
+In IPFS there are two protocols. IPFS and IPNS (their workings are explained in detail [here](https://docs.ipfs.tech/concepts/)). The ideal way to access data on the IPFS network is trough those protocols. For example to access the Big Buck Bunny video the ideal way to access it is like: `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
```

</details>

---
#### #64 — @bagder ★ High-Quality

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 7
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r992278233
- **Posted:** 2022-10-11T12:44:14Z

<details open>
<summary><b>Original (English)</b></summary>

What do you mean with it makes no sense? This is documentation. We help users by mentioning and referring to other options that the user *might* also (or sometimes rather) want to take a look at when they read about this option. This helps users find what they look for. We want to help our users.

Sure, it's sometimes hard to imagine what the best reference is, but saying that it makes no sense scares me.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #65 — @lidel

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 7
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r995139511
- **Posted:** 2022-10-13T21:29:14Z

<details open>
<summary><b>Original (English)</b></summary>

How about https://curl.se/docs/mqtt.html ? It is an example of non-http scheme.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #66 — @markg85 ★ High-Quality

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 7
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r995737654
- **Posted:** 2022-10-14T13:04:08Z

<details open>
<summary><b>Original (English)</b></summary>

Say i'm referring to proxy (the current commit) or mqtt. Both would serve as "examples" of letting curl point to something that isn't http directly. In that mindset they are "relatable" to IPFS.

But it still has nothing to do with IPFS in my opinion.

If we take another example, say http/3, the see-also makes sense with "http1.1 http2". They refer to protocols/pages that very much relate to what you're trying to achieve.

There's just no precedence for IPFS which makes me think any see-also is just not useful.
It would be different if there is another doc (which there isn't) with for example [zeronet](https://zeronet.io/), that is conceptually very relatable to IPFS so a see-also to that would make a lot of sense.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #67 — @markg85 ★ High-Quality

- **File:** `.github/scripts/spellcheck.words`
- **Line:** 350
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1295559876
- **Posted:** 2023-08-16T08:30:00Z

<details open>
<summary><b>Original (English)</b></summary>

In the IPFS world terminology when we talk about IPFS/IPNS it's written in the capital sense. When it's part of a url it's in the lowercase. I will remove the lowercases and change the docs accordingly. There might be a few places left where different wording could fix it.

</details>

<details>
<summary><b>Diff Context</b></summary>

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


### 💬 Other

*63 comments*

---
#### #68 — @bagder ★ High-Quality

- **Review URL:** https://github.com/curl/curl/pull/8805#pullrequestreview-1556254126
- **Posted:** 2023-08-01T06:44:24Z

<details open>
<summary><b>Original (English)</b></summary>

What do you think about showing a warning for using a non-https gateway that is not `localhost` ?

</details>

---
#### #69 — @markg85

- **File:** `src/tool_operate.c`
- **Line:** 731
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866372588
- **Posted:** 2022-05-05T22:59:33Z

<details open>
<summary><b>Original (English)</b></summary>

Resolved locally. Will be here in the next push.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #70 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 757
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866515588
- **Posted:** 2022-05-06T06:10:02Z

<details open>
<summary><b>Original (English)</b></summary>

This is fallible.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #71 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 737
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866516882
- **Posted:** 2022-05-06T06:12:44Z

<details open>
<summary><b>Original (English)</b></summary>

This can fail.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #72 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 752
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r866517691
- **Posted:** 2022-05-06T06:14:40Z

<details open>
<summary><b>Original (English)</b></summary>

ipfs_url_rewrite() can fail...

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #73 — @markg85 ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 753
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r930168862
- **Posted:** 2022-07-26T16:15:33Z

<details open>
<summary><b>Original (English)</b></summary>

@lidel, could you help a bit on this one? I roughly know why it redirects and how to make it work, but not the details and why it would be required for curl to follow these by default.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #74 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r930975413
- **Posted:** 2022-07-27T12:00:45Z

<details open>
<summary><b>Original (English)</b></summary>

[curl_url_set](https://curl.se/libcurl/c/curl_url_set.html)

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #75 — @markg85 ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r931330783
- **Posted:** 2022-07-27T17:36:53Z

<details open>
<summary><b>Original (English)</b></summary>

Done @jzakrzewski 
And it all works wonderfully :)

I'll update the PR later on.. Probably have to solve half a dozen code style things that a normal compile won't see but the curl CI does... sigh..

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #76 — @markg85

- **File:** `src/tool_operate.c`
- **Line:** 782
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r931495186
- **Posted:** 2022-07-27T19:11:24Z

<details open>
<summary><b>Original (English)</b></summary>

Grr.. Fixed.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #77 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r931626370
- **Posted:** 2022-07-27T22:19:18Z

<details open>
<summary><b>Original (English)</b></summary>

`make checksrc` checks code style

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #78 — @markg85

- **File:** `src/tool_operate.c`
- **Line:** 736
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r931627551
- **Posted:** 2022-07-27T22:21:46Z

<details open>
<summary><b>Original (English)</b></summary>

Good to know, that will save some force pushes next time ;)

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #79 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 771
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r943524123
- **Posted:** 2022-08-11T14:02:34Z

<details open>
<summary><b>Original (English)</b></summary>

Wait, why `&*` here?

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #80 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 776
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r943524292
- **Posted:** 2022-08-11T14:02:43Z

<details open>
<summary><b>Original (English)</b></summary>

and here?

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #81 — @markg85 ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 873
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r981711684
- **Posted:** 2022-09-27T21:02:00Z

<details open>
<summary><b>Original (English)</b></summary>

I do think keeping the anchor point will give a more easy way for the user to discover the right section. As there is quite some information on that page.

Is there a way to perhaps better anchor it?

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #82 — @bagder

- **File:** `docs/IPFS.md`
- **Line:** 7
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984034329
- **Posted:** 2022-09-29T21:23:55Z

<details open>
<summary><b>Original (English)</b></summary>

No backticks around the URL

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #83 — @bagder

- **File:** `docs/IPFS.md`
- **Line:** 9
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984034452
- **Posted:** 2022-09-29T21:24:06Z

<details open>
<summary><b>Original (English)</b></summary>

no backticks

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #84 — @bagder

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 6
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984037980
- **Posted:** 2022-09-29T21:29:39Z

<details open>
<summary><b>Original (English)</b></summary>

We missed the 7.86.0 train, the next chance is 7.87.0.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #85 — @markg85 ★ High-Quality

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 14
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984073549
- **Posted:** 2022-09-29T22:38:44Z

<details open>
<summary><b>Original (English)</b></summary>

We do prefer a local node and that is http.

I've updated this locally to include an example for local gateway usage, an ipfs.io example and a reference to a link of public gateways. You'll see it in the next update.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #86 — @markg85

- **File:** `docs/IPFS.md`
- **Line:** 2
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r984073872
- **Posted:** 2022-09-29T22:39:27Z

<details open>
<summary><b>Original (English)</b></summary>

Thanx for that pointer, will update that one too.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,67 @@
+# IPFS
+For an overview about IPFS, visit the [IPFS project site](https://ipfs.tech/).
```

</details>

---
#### #87 — @markg85

- **File:** `docs/IPFS.md`
- **Line:** 9
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985093474
- **Posted:** 2022-10-01T12:24:44Z

<details open>
<summary><b>Original (English)</b></summary>

Right, fixed all of them.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #88 — @bagder ★ High-Quality

- **File:** `docs/IPFS.md`
- **Line:** 59
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985463075
- **Posted:** 2022-10-03T07:36:45Z

<details open>
<summary><b>Original (English)</b></summary>

This feels like recommendations that will grow old very fast. Can you rephrase this without mentioning any specific product or version number? The advice is to run an IPFS gateway of your own isn't it? It is not 100% clear to me that "KUBO" and "IPFS Desktop" are examples of such.

But also: just because curl doesn't find the file or the environment variable does not mean that there is no gateway running. It is more like forgetting to put the sign up where to find it. Isn't it?

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #89 — @bagder ★ High-Quality

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 27
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985468594
- **Posted:** 2022-10-03T07:41:12Z

<details open>
<summary><b>Original (English)</b></summary>

I would also like a caution added that mentions that gateways can inspect and interfere with traffic without curl noticing. I don't think users will be aware otherwise.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #90 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 884
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985471069
- **Posted:** 2022-10-03T07:44:11Z

<details open>
<summary><b>Original (English)</b></summary>

please wrap the lines at word boundaries

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #91 — @bagder ★ High-Quality

- **File:** `.github/scripts/cleanspell.pl`
- **Line:** 73
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985471742
- **Posted:** 2022-10-03T07:45:01Z

<details open>
<summary><b>Original (English)</b></summary>

this isn't necessary, the cleanspell script only runs for libcurl man pages and IPFS is not a libcurl feature at this point

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #92 — @markg85

- **File:** `.github/scripts/cleanspell.pl`
- **Line:** 73
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985639194
- **Posted:** 2022-10-03T10:41:21Z

<details open>
<summary><b>Original (English)</b></summary>

Reverted.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #93 — @markg85 ★ High-Quality

- **File:** `.github/scripts/spellcheck.words`
- **Line:** 174
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985639861
- **Posted:** 2022-10-03T10:42:12Z

<details open>
<summary><b>Original (English)</b></summary>

Reverted. I think adding backticks around all urls (not all had it) solved the reason for adding this.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -171,6 +171,7 @@ doxygen
 drftpd
 dsa
 Dudka
+dweb
```

</details>

---
#### #94 — @markg85

- **File:** `src/tool_operate.c`
- **Line:** 867
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985684068
- **Posted:** 2022-10-03T11:37:39Z

<details open>
<summary><b>Original (English)</b></summary>

Yes, `curl_strequal` would be a better fit. Thanx, fixed.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #95 — @markg85

- **File:** `src/tool_operate.c`
- **Line:** 884
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r985686714
- **Posted:** 2022-10-03T11:41:03Z

<details open>
<summary><b>Original (English)</b></summary>

:)

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #96 — @bagder ★ High-Quality

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 7
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r992024430
- **Posted:** 2022-10-11T08:46:13Z

<details open>
<summary><b>Original (English)</b></summary>

I don't think either of these two options seem related to this. I think maybe `proxy` is one that is closest in functionality, even if it isn't for ipfs.

(Although of course, curl *can* do this IPFS handling over proxy)

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #97 — @markg85 ★ High-Quality

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 7
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r992315153
- **Posted:** 2022-10-11T13:17:28Z

<details open>
<summary><b>Original (English)</b></summary>

I don't think there's any "see-also" applicable here. But if you think proxy does then i'll happily change it to that.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #98 — @bagder

- **File:** `docs/IPFS.md`
- **Line:** 36
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001959702
- **Posted:** 2022-10-21T16:03:39Z

<details open>
<summary><b>Original (English)</b></summary>

We call it "curl".

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -33,7 +33,7 @@ When you provide no additional details to cURL then cURL will:
 If cURL fails you'll be presented with an error message and a link to this page to the option most applicable to solving the issue.
 
 ### --ipfs-gateway argument
-You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. cURL won't fallback to the other options if the provided gateway didn't work.
+You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. CURL won't fallback to the other options if the provided gateway didn't work.
```

</details>

---
#### #99 — @markg85

- **File:** `src/tool_operate.c`
- **Line:** 789
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001971970
- **Posted:** 2022-10-21T16:17:54Z

<details open>
<summary><b>Original (English)</b></summary>

ohh bloody..... right

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #100 — @bagder ★ High-Quality

- **File:** `docs/IPFS.md`
- **Line:** 36
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001974374
- **Posted:** 2022-10-21T16:20:40Z

<details open>
<summary><b>Original (English)</b></summary>

No, because `curl` and `libcurl` are accepted as-is after periods in markdown files.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -33,7 +33,7 @@ When you provide no additional details to cURL then cURL will:
 If cURL fails you'll be presented with an error message and a link to this page to the option most applicable to solving the issue.
 
 ### --ipfs-gateway argument
-You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. cURL won't fallback to the other options if the provided gateway didn't work.
+You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. CURL won't fallback to the other options if the provided gateway didn't work.
```

</details>

---
#### #101 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 789
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001990490
- **Posted:** 2022-10-21T16:39:51Z

<details open>
<summary><b>Original (English)</b></summary>

why don't you `strdup()` instead and avoid (the risk of) this mistake?

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #102 — @markg85

- **File:** `src/tool_operate.c`
- **Line:** 788
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1001991410
- **Posted:** 2022-10-21T16:40:52Z

<details open>
<summary><b>Original (English)</b></summary>

Yup, fixed.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #103 — @markg85

- **File:** `docs/IPFS.md`
- **Line:** 36
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1002006781
- **Posted:** 2022-10-21T16:59:12Z

<details open>
<summary><b>Original (English)</b></summary>

Ohh sweet! Will change then :)

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -33,7 +33,7 @@ When you provide no additional details to cURL then cURL will:
 If cURL fails you'll be presented with an error message and a link to this page to the option most applicable to solving the issue.
 
 ### --ipfs-gateway argument
-You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. cURL won't fallback to the other options if the provided gateway didn't work.
+You can also provide a `--ipfs-gateway` argument to cURL. This overrules any other gateway setting. CURL won't fallback to the other options if the provided gateway didn't work.
```

</details>

---
#### #104 — @bagder ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 786
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1002199367
- **Posted:** 2022-10-21T21:30:48Z

<details open>
<summary><b>Original (English)</b></summary>

You might want `CURLU_GUESS_SCHEME` as a flag in the fourth argument, as that allows the URL to be specified without scheme and curl will then "guess" it. Like if you only provide an IP address without a leading `http://`.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #105 — @markg85

- **File:** `src/tool_operate.c`
- **Line:** 786
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1002220165
- **Posted:** 2022-10-21T22:20:38Z

<details open>
<summary><b>Original (English)</b></summary>

Neat! Fixed! Thanks for the hint.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #106 — @bagder ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 712
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1024112153
- **Posted:** 2022-11-16T14:54:32Z

<details open>
<summary><b>Original (English)</b></summary>

if the environment variable is just a `""`, this line will access the buffer on index -1 == not good.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #107 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 730
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1024116538
- **Posted:** 2022-11-16T14:57:00Z

<details open>
<summary><b>Original (English)</b></summary>

Maybe using `file2string()` instead would make sense here?

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #108 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 797
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1024119676
- **Posted:** 2022-11-16T14:58:49Z

<details open>
<summary><b>Original (English)</b></summary>

why not just `strdup()` if that is what you want?

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #109 — @markg85

- **File:** `src/tool_operate.c`
- **Line:** 797
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1030523759
- **Posted:** 2022-11-23T14:38:07Z

<details open>
<summary><b>Original (English)</b></summary>

Much better indeed! Thanx for the hint!

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #110 — @markg85

- **File:** `src/tool_operate.c`
- **Line:** 848
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1030524177
- **Posted:** 2022-11-23T14:38:30Z

<details open>
<summary><b>Original (English)</b></summary>

Fixed. Neat!

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #111 — @markg85 ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 730
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1030532927
- **Posted:** 2022-11-23T14:46:08Z

<details open>
<summary><b>Original (English)</b></summary>

Interesting! I'll rewrite that part to use file2string. Thanx fore the hint (and the function)!

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #112 — @markg85

- **File:** `src/tool_operate.c`
- **Line:** 712
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1030572161
- **Posted:** 2022-11-23T15:19:37Z

<details open>
<summary><b>Original (English)</b></summary>

Fixed (by changing it to `if(gateway && strlen(gateway)) {`)

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #113 — @jzakrzewski

- **File:** `src/tool_operate.c`
- **Line:** 712
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1030583056
- **Posted:** 2022-11-23T15:28:30Z

<details open>
<summary><b>Original (English)</b></summary>

That makes unnecessarily 2 `strlen` calls...

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #114 — @jzakrzewski ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 712
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1031204730
- **Posted:** 2022-11-24T08:51:17Z

<details open>
<summary><b>Original (English)</b></summary>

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
<summary><b>Diff Context</b></summary>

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
#### #115 — @ShadowJonathan ★ High-Quality

- **File:** `docs/IPFS.md`
- **Line:** 51
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1085410489
- **Posted:** 2023-01-24T14:34:47Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
If you trust this behavior from your gateway of choice then passing the `-L` option will follow the redirect.
```

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #116 — @bagder

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 12
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1280166890
- **Posted:** 2023-08-01T06:35:29Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
Specifies which gateway to use for ipfs and ipns URLs.
```

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #117 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 776
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1280169191
- **Posted:** 2023-08-01T06:38:36Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
 * Rewrite ipfs://<cid> and ipns://<cid> to a HTTP(S)
```

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #118 — @bagder

- **File:** `src/tool_operate.c`
- **Line:** 789
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1280171758
- **Posted:** 2023-08-01T06:41:49Z

<details open>
<summary><b>Original (English)</b></summary>

if normally just do `if(ret)` for error condition checks.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #119 — @markg85

- **File:** `docs/cmdline-opts/ipfs-gateway.d`
- **Line:** 6
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1285244035
- **Posted:** 2023-08-06T17:29:36Z

<details open>
<summary><b>Original (English)</b></summary>

8.3.0?

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #120 — @bagder

- **File:** `.github/scripts/spellcheck.words`
- **Line:** 387
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1295518052
- **Posted:** 2023-08-16T07:56:11Z

<details open>
<summary><b>Original (English)</b></summary>

What is this for?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -378,6 +384,7 @@ kqueue
 Krb
 krb
 Kubernetes
+KUBO
```

</details>

---
#### #121 — @markg85

- **File:** `.github/scripts/spellcheck.words`
- **Line:** 352
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1295556519
- **Posted:** 2023-08-16T08:27:11Z

<details open>
<summary><b>Original (English)</b></summary>

I'm all ears. No clue anymore on how to get the CI/CD to not choke on this one.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #122 — @github-advanced-security[bot] ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 943
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1298458881
- **Posted:** 2023-08-18T13:33:09Z

<details open>
<summary><b>Original (English)</b></summary>

## Potentially uninitialized local variable

The variable [proto](1) may not be initialized at this access.

[Show more details](https://github.com/curl/curl/security/code-scanning/276)

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #123 — @markg85

- **File:** `src/tool_operate.c`
- **Line:** 943
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1298464201
- **Posted:** 2023-08-18T13:38:10Z

<details open>
<summary><b>Original (English)</b></summary>

Ha :) I fixed another one of those but missed the second one. Fixed.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #124 — @bagder ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 936
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1299241653
- **Posted:** 2023-08-19T19:05:24Z

<details open>
<summary><b>Original (English)</b></summary>

To me, it seems nicer to return a token for these new schemes as well. Then you can keep the token approach elsewhere and avoid going back to (safe) string compares everywhere.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #125 — @markg85 ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 1774
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1299242655
- **Posted:** 2023-08-19T19:16:46Z

<details open>
<summary><b>Original (English)</b></summary>

Yeah, that was my assumption too. That turned out false.
There are some build nodes in one of the many previous buids from today that just fail on that. Believe me, i'm not making these changes for fun anymore.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #126 — @markg85

- **File:** `src/tool_operate.c`
- **Line:** 936
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1299242964
- **Posted:** 2023-08-19T19:20:45Z

<details open>
<summary><b>Original (English)</b></summary>

Will try that, it would be cleaner.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #127 — @markg85 ★ High-Quality

- **File:** `src/tool_operate.c`
- **Line:** 936
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1299255734
- **Posted:** 2023-08-19T20:26:21Z

<details open>
<summary><b>Original (English)</b></summary>

Done. I did this in the past but failed because i couldn't find where you define the actual list of supported protocols. Found that now, we'll fix the build as much as possible on this approach instead. Much cleaner.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #128 — @bagder

- **File:** `docs/options-in-versions`
- **Line:** 100
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1328392310
- **Posted:** 2023-09-18T08:25:26Z

<details open>
<summary><b>Original (English)</b></summary>

8.4.0 here as well.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -97,6 +97,7 @@
 --http3                              7.66.0
 --http3-only                         7.88.0
 --ignore-content-length              7.14.1
+--ipfs-gateway                       8.3.0
```

</details>

---
#### #129 — @markg85

- **File:** `src/tool_operate.c`
- **Line:** 888
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1331255308
- **Posted:** 2023-09-20T08:41:43Z

<details open>
<summary><b>Original (English)</b></summary>

Ok, marking it as resolved. Nothing I can do there.

</details>

<details>
<summary><b>Diff Context</b></summary>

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
#### #130 — @lidel ★ High-Quality

- **File:** `docs/IPFS.md`
- **Line:** 12
- **Comment URL:** https://github.com/curl/curl/pull/8805#discussion_r1333266269
- **Posted:** 2023-09-21T15:36:23Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
The IPFS integration in cURL hides this gateway logic for you. So instead of providing a full URL to a file on IPFS like this:
```

</details>

<details>
<summary><b>Diff Context</b></summary>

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


### ★ High-Quality

*74 comments*

These comments are longer or contain substantive review keywords.

#### HQ-1 — @bagder [Testing]

- https://github.com/curl/curl/pull/8805#pullrequestreview-1127911220

<details open>
<summary><b>Original (English)</b></summary>

Yes, a few test cases would be good now.

But this also still has merge conflicts: rebase on top of master and force-push.

</details>


#### HQ-2 — @bagder [Other]

- https://github.com/curl/curl/pull/8805#pullrequestreview-1556254126

<details open>
<summary><b>Original (English)</b></summary>

What do you think about showing a warning for using a non-https gateway that is not `localhost` ?

</details>


#### HQ-3 — @sonatype-lift[bot] [Documentation]

- File: `src/tool_operate.c`
- Line: 731
- https://github.com/curl/curl/pull/8805#discussion_r866365037

<details open>
<summary><b>Original (English)</b></summary>

*RESOURCE_LEAK:*  resource of type `_IO_FILE` acquired to `return` by call to `fopen()` at line 685, column 18 is not released after line 690, column 7.

(at-me [in a reply](https://help.sonatype.com/lift/talking-to-lift) with `help` or `ignore`)

---

Was this a good recommendation?
[ [🙁 Not relevant](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=1) ] - [ [😕 Won't fix](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=2) ] - [ [😑 Not critical, will fix](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=3) ] - [ [🙂 Critical, will fix](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=4) ] - [ [😊 Critical, fixing now](https://www.sonatype.com/lift-comment-rating?comment=204943970&lift_comment_rating=5) ]

</details>


#### HQ-4 — @bagder [Bug]

- File: `src/tool_operate.c`
- Line: 710
- https://github.com/curl/curl/pull/8805#discussion_r866513495

<details open>
<summary><b>Original (English)</b></summary>

This might return NULL.

Also, finding home via HOME only seems too naive, see how we use `findfile()` for this elsewhere. Shouldn't this be similar?

</details>


#### HQ-5 — @bagder [Style]

- File: `src/tool_operate.c`
- Line: 740
- https://github.com/curl/curl/pull/8805#discussion_r866514968

<details open>
<summary><b>Original (English)</b></summary>

This seems very strict. What if the file has no CR and only LF or neither? What if there's a whitespace? Where's the spec for this new file format you add support for here?

</details>


#### HQ-6 — @bagder [Bug]

- File: `src/tool_operate.c`
- Line: 728
- https://github.com/curl/curl/pull/8805#discussion_r866515965

<details open>
<summary><b>Original (English)</b></summary>

You already checked the scheme when this function is invoked, do you really need to add an extra (inferior because you shouldn't assume URL syntax) check here?

</details>


#### HQ-7 — @bagder [Bug]

- File: `src/tool_operate.c`
- Line: 736
- https://github.com/curl/curl/pull/8805#discussion_r866516455

<details open>
<summary><b>Original (English)</b></summary>

You should not assume that the URL starts with 7 bytes. Think a URL with a "bad" number of slashes. You must properly parse the URL or use already parsed/extracted components.

</details>


#### HQ-8 — @bagder [Bug]

- File: `src/tool_operate.c`
- Line: 753
- https://github.com/curl/curl/pull/8805#discussion_r866517250

<details open>
<summary><b>Original (English)</b></summary>

Why is IPFS so magic that it needs followlocation explicitly set? What if the user wants to check the first response only?

</details>


#### HQ-9 — @markg85 [Bug]

- File: `src/tool_operate.c`
- Line: 740
- https://github.com/curl/curl/pull/8805#discussion_r930153218

<details open>
<summary><b>Original (English)</b></summary>

The "spec" is here: https://github.com/ipfs/kubo/issues/8847
To be fair here, the IPFS reference implementation (kubo) doesn't implement this yet. It will soon as other applications are already reliant on this and it follows the same logic as the IPFS API file, which is described here https://github.com/ipfs/specs/blob/main/REPO_FS.md#api

This file will always be generated. If there's white-space it's a bug or a user error.

</details>


#### HQ-10 — @markg85 [Bug]

- File: `src/tool_operate.c`
- Line: 736
- https://github.com/curl/curl/pull/8805#discussion_r930165829

<details open>
<summary><b>Original (English)</b></summary>

Right, this is where tooling and library logic really overlap. If the curl library were to be adjusted to recognize the ipfs and ipns protocols properly then i could've just used that logic to determine a proper url.

We - sorta - decided this stuff should be in the tooling side for IPFS by which i assume i need to rewrite a (small) part of the url parsing logic to make sure it's a "valid enough" url. Aka, starts with ipfs://<something> or ipns://<something>

</details>


#### HQ-11 — @markg85 [Other]

- File: `src/tool_operate.c`
- Line: 753
- https://github.com/curl/curl/pull/8805#discussion_r930168862

<details open>
<summary><b>Original (English)</b></summary>

@lidel, could you help a bit on this one? I roughly know why it redirects and how to make it work, but not the details and why it would be required for curl to follow these by default.

</details>


#### HQ-12 — @markg85 [Naming]

- File: `src/tool_operate.c`
- Line: 736
- https://github.com/curl/curl/pull/8805#discussion_r931176203

<details open>
<summary><b>Original (English)</b></summary>

That call eventually ends up in the `seturl` method (in urlapi.c). If i let that function parse an ipfs "url" like this: "ipfs://QmbGtJg23skhvFmu9mJiePVByhfzu5rwo74MEkVDYAmF5T" then the parser kinda goes bananas on it.

It recognizes the scheme as ipfs (good)
It considers the `Qm...` as "host"

In the IPFS world a thing called "host" doesn't exist which makes this naming weird at best but understandable as it has never been created with IPFS in mind. If we can consider the "host" to be the "cid" in IPFS terminology then it all makes sense again. Personally i'd be more inclined to consider the host as "path" when the scheme is ipfs or ipns.

I see a couple possible ways to go with this:
1. Go with the parsed data and ignore the - for ipfs - less ideal naming.
2. Patch that seturl to change the host to be the path when ipfs or ipns is the scheme. The host just stays there as name but it's content would be copied to the path part and host be cleared.
3. Manually do some parsing like i did in the current version of this patch

</details>


#### HQ-13 — @jzakrzewski [Naming]

- File: `src/tool_operate.c`
- Line: 736
- https://github.com/curl/curl/pull/8805#discussion_r931185772

<details open>
<summary><b>Original (English)</b></summary>

I'd really go with 1. Just slap a comment on it, immediately assign to a better named-variable and you're done.

</details>


#### HQ-14 — @markg85 [Other]

- File: `src/tool_operate.c`
- Line: 736
- https://github.com/curl/curl/pull/8805#discussion_r931330783

<details open>
<summary><b>Original (English)</b></summary>

Done @jzakrzewski 
And it all works wonderfully :)

I'll update the PR later on.. Probably have to solve half a dozen code style things that a normal compile won't see but the curl CI does... sigh..

</details>


#### HQ-15 — @sonatype-lift[bot] [Bug]

- File: `src/tool_operate.c`
- Line: 782
- https://github.com/curl/curl/pull/8805#discussion_r931488585

<details open>
<summary><b>Original (English)</b></summary>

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


#### HQ-16 — @lidel [Bug]

- File: `src/tool_operate.c`
- Line: 753
- https://github.com/curl/curl/pull/8805#discussion_r933311917

<details open>
<summary><b>Original (English)</b></summary>

@bagder there are two types of public gateways that can be used here: 
- [path gateway](https://docs.ipfs.tech/how-to/address-ipfs-on-web/#path-gateway) 
  - `GET https://ipfs.io/ipfs/<cid>/path/to/file.jpg` returns the data
- [subdomain gateway](https://docs.ipfs.tech/how-to/address-ipfs-on-web/#subdomain-gateway)
  - `GET https://dweb.link/ipfs/<cid>/path/to/file.jpg` returns HTTP 301 to a subdomain  `https://<cid>.ipfs.dweb.link/path/to/file.jpg`
    - This is why we suggest following redirects by default: it allows a subdomain gateway to be used as a drop-in replacement for path one, making client implementations less complex.
  

In my mind, following the redirect here can be seen as an UX feature: the curl user should be able to use any of the gateways from  [public gateway list](https://ipfs.github.io/public-gateway-checker/), no matter what the "Origin" column shows (it has no meaning outside web browsers).

If we don't redirect by default, then it is not the end of the world, but every tutorial and document will have to use `curl -L ipfs://<cid>` to avoid issues with subdomain gateways.

</details>


#### HQ-17 — @bagder [Bug]

- File: `src/tool_operate.c`
- Line: 753
- https://github.com/curl/curl/pull/8805#discussion_r935670749

<details open>
<summary><b>Original (English)</b></summary>

The redirect example above is another way for the default gateway to snoop and tamper with IPFS traffic and I would imagine that users would not like that as a default behavior and I do not want to push innocent users into that without big warning signs. I don't think examples should use `-L`, they should recommend not using redirect gateways as they make users lose their privacy and more.

</details>


#### HQ-18 — @lidel [Bug]

- File: `src/tool_operate.c`
- Line: 753
- https://github.com/curl/curl/pull/8805#discussion_r943468392

<details open>
<summary><b>Original (English)</b></summary>

Thank you, this is a good mental model to follow.  Our examples won't have `-L`.

We can't do much about public gateway snooping on users (yet), but when it comes to tampering (MITM), the need for trusting gateway can be eliminated by requesting verifiable response types:   (https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless)

### Verifiable retrieval with curl

In case of `curl`, trustless retrieval of a directory is possible by requesting CID as a CAR stream and piping it into a tool that verifies content hashes.  Does not need to be a full IPFS node, could be CLI util like  [`ipfs-car`](https://www.npmjs.com/package/ipfs-car):

```console
$ curl "https://ipfs.io/ipfs/bafybeidd2gyhagleh47qeg77xqndy2qy3yzn4vkxmk775bg2t5lpuy7pcu?format=car" | ipfs-car
$ cd bafybeidd2gyhagleh47qeg77xqndy2qy3yzn4vkxmk775bg2t5lpuy7pcu
```

</details>


#### HQ-19 — @bagder [Bug]

- File: `src/tool_operate.c`
- Line: 757
- https://github.com/curl/curl/pull/8805#discussion_r943525262

<details open>
<summary><b>Original (English)</b></summary>

Note that we indent the "line after" to the level of the open parentheses, so the `|` there should be under the 'i' in the line above.

</details>


#### HQ-20 — @bagder [Style]

- File: `src/tool_operate.c`
- Line: 873
- https://github.com/curl/curl/pull/8805#discussion_r981273781

<details open>
<summary><b>Original (English)</b></summary>

I think it is better to leave out the anchor part of the URL. It seems a little fragile as that might change over time while the path is likely to remain working. That goes for the other messages too.

Another minor nit could perhaps be that we indent following lines with the open parenthesis on the line above, not with the string above.

</details>


#### HQ-21 — @markg85 [Other]

- File: `src/tool_operate.c`
- Line: 873
- https://github.com/curl/curl/pull/8805#discussion_r981711684

<details open>
<summary><b>Original (English)</b></summary>

I do think keeping the anchor point will give a more easy way for the user to discover the right section. As there is quite some information on that page.

Is there a way to perhaps better anchor it?

</details>


#### HQ-22 — @bagder [Bug]

- File: `docs/IPFS.md`
- Line: 2
- https://github.com/curl/curl/pull/8805#discussion_r984035118

<details open>
<summary><b>Original (English)</b></summary>

You will need to extend `.github/scripts/spellcheck.words` with IPFS and IPNS at least, to please the spellchecker.

</details>


#### HQ-23 — @bagder [Bug]

- File: `docs/cmdline-opts/ipfs-gateway.d`
- Line: 14
- https://github.com/curl/curl/pull/8805#discussion_r984037590

<details open>
<summary><b>Original (English)</b></summary>

The gateway should be specified as a URL, preferably with a `https://` prefix, right? Maybe that should be made clearer?

Not sure if it needs to, but since that then makes a HTTPS request under the hood curl is subject to the regular certificate checks and handling, treating the gateway as a server, which also might help users to understand how to work with this.

</details>


#### HQ-24 — @markg85 [Other]

- File: `docs/cmdline-opts/ipfs-gateway.d`
- Line: 14
- https://github.com/curl/curl/pull/8805#discussion_r984073549

<details open>
<summary><b>Original (English)</b></summary>

We do prefer a local node and that is http.

I've updated this locally to include an example for local gateway usage, an ipfs.io example and a reference to a link of public gateways. You'll see it in the next update.

</details>


#### HQ-25 — @markg85 [Bug]

- File: `docs/IPFS.md`
- Line: 9
- https://github.com/curl/curl/pull/8805#discussion_r984073597

<details open>
<summary><b>Original (English)</b></summary>

? There is no backtick in the section/line you comment on. The only one i saw (and removed locally) is the one on line 4.

Or do you mean that all "code blocks" that have \``` and end with \``` should all be removed?

</details>


#### HQ-26 — @bagder [Bug]

- File: `docs/IPFS.md`
- Line: 9
- https://github.com/curl/curl/pull/8805#discussion_r984250588

<details open>
<summary><b>Original (English)</b></summary>

I mean you should write the URL within backticks:
`http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`

</details>


#### HQ-27 — @bagder [Bug]

- File: `.github/scripts/spellcheck.words`
- Line: 174
- https://github.com/curl/curl/pull/8805#discussion_r985455351

<details open>
<summary><b>Original (English)</b></summary>

This does not seem right. It is not a word to accept I think. You should probably rather quote this correctly in the documentation.

</details>


#### HQ-28 — @bagder [Other]

- File: `docs/IPFS.md`
- Line: 59
- https://github.com/curl/curl/pull/8805#discussion_r985463075

<details open>
<summary><b>Original (English)</b></summary>

This feels like recommendations that will grow old very fast. Can you rephrase this without mentioning any specific product or version number? The advice is to run an IPFS gateway of your own isn't it? It is not 100% clear to me that "KUBO" and "IPFS Desktop" are examples of such.

But also: just because curl doesn't find the file or the environment variable does not mean that there is no gateway running. It is more like forgetting to put the sign up where to find it. Isn't it?

</details>


#### HQ-29 — @bagder [Other]

- File: `docs/cmdline-opts/ipfs-gateway.d`
- Line: 27
- https://github.com/curl/curl/pull/8805#discussion_r985468594

<details open>
<summary><b>Original (English)</b></summary>

I would also like a caution added that mentions that gateways can inspect and interfere with traffic without curl noticing. I don't think users will be aware otherwise.

</details>


#### HQ-30 — @bagder [Bug]

- File: `src/tool_operate.c`
- Line: 867
- https://github.com/curl/curl/pull/8805#discussion_r985470615

<details open>
<summary><b>Original (English)</b></summary>

This would also match the schemes `ipfsXXXX://` and `ipnsYYYYY://`, right? I think this should use `curl_strequal()` instead.

</details>


#### HQ-31 — @bagder [Other]

- File: `.github/scripts/cleanspell.pl`
- Line: 73
- https://github.com/curl/curl/pull/8805#discussion_r985471742

<details open>
<summary><b>Original (English)</b></summary>

this isn't necessary, the cleanspell script only runs for libcurl man pages and IPFS is not a libcurl feature at this point

</details>


#### HQ-32 — @markg85 [Other]

- File: `.github/scripts/spellcheck.words`
- Line: 174
- https://github.com/curl/curl/pull/8805#discussion_r985639861

<details open>
<summary><b>Original (English)</b></summary>

Reverted. I think adding backticks around all urls (not all had it) solved the reason for adding this.

</details>


#### HQ-33 — @markg85 [Documentation]

- File: `docs/cmdline-opts/ipfs-gateway.d`
- Line: 27
- https://github.com/curl/curl/pull/8805#discussion_r985680831

<details open>
<summary><b>Original (English)</b></summary>

Very good point! Fixed in next push (also refers to https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless)

</details>


#### HQ-34 — @lidel [Documentation]

- File: `docs/IPFS.md`
- Line: 4
- https://github.com/curl/curl/pull/8805#discussion_r986831220

<details open>
<summary><b>Original (English)</b></summary>

This intro could benefit from additional references to docs:

```suggestion
In IPFS there are two protocols. [IPFS](https://docs.ipfs.tech/concepts/what-is-ipfs/) (immutable data) and [IPNS](https://docs.ipfs.tech/concepts/ipns/) (mutable pointers to immutable data). Their workings are explained in detail [here](https://docs.ipfs.tech/concepts/). The ideal way to access data on the IPFS network is trough those protocols, ensuring the address is not tied to a specific location (HTTP server). For example,  the Big Buck Bunny video can be found by its content-addressing identifier ([CID](https://docs.ipfs.tech/concepts/glossary/#cid)) : `ipfs://bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
```

</details>


#### HQ-35 — @lidel [Bug]

- File: `docs/IPFS.md`
- Line: 67
- https://github.com/curl/curl/pull/8805#discussion_r986979571

<details open>
<summary><b>Original (English)</b></summary>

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


#### HQ-36 — @lidel [Style]

- File: `docs/cmdline-opts/ipfs-gateway.d`
- Line: 43
- https://github.com/curl/curl/pull/8805#discussion_r986988312

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
A mitigation could be to request response in a verifiable format, allowing you
to locally verify the data integrity. Consult the docs page on delegating trust
and verifiable retrieval of content-addressed data:
https://docs.ipfs.tech/reference/http/gateway/#trusted-vs-trustless
```

</details>


#### HQ-37 — @bagder [Bug]

- File: `docs/cmdline-opts/ipfs-gateway.d`
- Line: 9
- https://github.com/curl/curl/pull/8805#discussion_r992016434

<details open>
<summary><b>Original (English)</b></summary>

This is not a complete example. Even if we want to keep it short, shouldn't the `ipfs://` part at least get a few hash-looking letters to the right of the double-slashes?

</details>


#### HQ-38 — @bagder [Other]

- File: `docs/cmdline-opts/ipfs-gateway.d`
- Line: 7
- https://github.com/curl/curl/pull/8805#discussion_r992024430

<details open>
<summary><b>Original (English)</b></summary>

I don't think either of these two options seem related to this. I think maybe `proxy` is one that is closest in functionality, even if it isn't for ipfs.

(Although of course, curl *can* do this IPFS handling over proxy)

</details>


#### HQ-39 — @markg85 [Bug]

- File: `docs/cmdline-opts/ipfs-gateway.d`
- Line: 7
- https://github.com/curl/curl/pull/8805#discussion_r992237474

<details open>
<summary><b>Original (English)</b></summary>

"See-also" makes 0 sense. It's only there because it must be there. I'm fine changing it to whatever is acceptable, anything you put there won't be useful at all.

</details>


#### HQ-40 — @markg85 [Bug]

- File: `docs/cmdline-opts/ipfs-gateway.d`
- Line: 9
- https://github.com/curl/curl/pull/8805#discussion_r992239625

<details open>
<summary><b>Original (English)</b></summary>

I'll add the big buck bunny hash as an example. It's open source, non affiliated and should even work when a user wants to try it out.

</details>


#### HQ-41 — @bagder [Documentation]

- File: `docs/cmdline-opts/ipfs-gateway.d`
- Line: 7
- https://github.com/curl/curl/pull/8805#discussion_r992278233

<details open>
<summary><b>Original (English)</b></summary>

What do you mean with it makes no sense? This is documentation. We help users by mentioning and referring to other options that the user *might* also (or sometimes rather) want to take a look at when they read about this option. This helps users find what they look for. We want to help our users.

Sure, it's sometimes hard to imagine what the best reference is, but saying that it makes no sense scares me.

</details>


#### HQ-42 — @markg85 [Other]

- File: `docs/cmdline-opts/ipfs-gateway.d`
- Line: 7
- https://github.com/curl/curl/pull/8805#discussion_r992315153

<details open>
<summary><b>Original (English)</b></summary>

I don't think there's any "see-also" applicable here. But if you think proxy does then i'll happily change it to that.

</details>


#### HQ-43 — @markg85 [Documentation]

- File: `docs/cmdline-opts/ipfs-gateway.d`
- Line: 7
- https://github.com/curl/curl/pull/8805#discussion_r995737654

<details open>
<summary><b>Original (English)</b></summary>

Say i'm referring to proxy (the current commit) or mqtt. Both would serve as "examples" of letting curl point to something that isn't http directly. In that mindset they are "relatable" to IPFS.

But it still has nothing to do with IPFS in my opinion.

If we take another example, say http/3, the see-also makes sense with "http1.1 http2". They refer to protocols/pages that very much relate to what you're trying to achieve.

There's just no precedence for IPFS which makes me think any see-also is just not useful.
It would be different if there is another doc (which there isn't) with for example [zeronet](https://zeronet.io/), that is conceptually very relatable to IPFS so a see-also to that would make a lot of sense.

</details>


#### HQ-44 — @markg85 [Bug]

- File: `docs/IPFS.md`
- Line: 36
- https://github.com/curl/curl/pull/8805#discussion_r1001969642

<details open>
<summary><b>Original (English)</b></summary>

That fails your checks. A line must start with a capital letter. I'm fine calling it Curl, curl, cURL or even a mixture thereof. As long as it doesn't fail compilation.

</details>


#### HQ-45 — @github-advanced-security[bot] [Bug]

- File: `src/tool_operate.c`
- Line: 789
- https://github.com/curl/curl/pull/8805#discussion_r1001971315

<details open>
<summary><b>Original (English)</b></summary>

## Possibly wrong buffer size in string copy

Potentially unsafe call to strncpy; third argument should be size of destination.

[Show more details](https://github.com/curl/curl/security/code-scanning/163)

</details>


#### HQ-46 — @bagder [Other]

- File: `docs/IPFS.md`
- Line: 36
- https://github.com/curl/curl/pull/8805#discussion_r1001974374

<details open>
<summary><b>Original (English)</b></summary>

No, because `curl` and `libcurl` are accepted as-is after periods in markdown files.

</details>


#### HQ-47 — @sonatype-lift[bot] [Bug]

- File: `src/tool_operate.c`
- Line: 789
- https://github.com/curl/curl/pull/8805#discussion_r1001984603

<details open>
<summary><b>Original (English)</b></summary>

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


#### HQ-48 — @markg85 [Bug]

- File: `src/tool_operate.c`
- Line: 789
- https://github.com/curl/curl/pull/8805#discussion_r1001987196

<details open>
<summary><b>Original (English)</b></summary>

For the record, disagreed. The destination is a pointer, not a buffer.
Stackoverflow thinks so too, so it must be right ;) (i'm missing a +1 though)
https://stackoverflow.com/questions/9593798/proper-way-to-copy-c-strings

</details>


#### HQ-49 — @github-advanced-security[bot] [Bug]

- File: `src/tool_operate.c`
- Line: 794
- https://github.com/curl/curl/pull/8805#discussion_r1001994876

<details open>
<summary><b>Original (English)</b></summary>

## Possibly wrong buffer size in string copy

Potentially unsafe call to strncpy; third argument should be size of destination.

[Show more details](https://github.com/curl/curl/security/code-scanning/164)

</details>


#### HQ-50 — @github-advanced-security[bot] [Bug]

- File: `src/tool_operate.c`
- Line: 794
- https://github.com/curl/curl/pull/8805#discussion_r1002013230

<details open>
<summary><b>Original (English)</b></summary>

## Possibly wrong buffer size in string copy

Potentially unsafe call to strncpy; third argument should be size of destination.

[Show more details](https://github.com/curl/curl/security/code-scanning/165)

</details>


#### HQ-51 — @bagder [Other]

- File: `src/tool_operate.c`
- Line: 786
- https://github.com/curl/curl/pull/8805#discussion_r1002199367

<details open>
<summary><b>Original (English)</b></summary>

You might want `CURLU_GUESS_SCHEME` as a flag in the fourth argument, as that allows the URL to be specified without scheme and curl will then "guess" it. Like if you only provide an IP address without a leading `http://`.

</details>


#### HQ-52 — @bagder [Other]

- File: `src/tool_operate.c`
- Line: 712
- https://github.com/curl/curl/pull/8805#discussion_r1024112153

<details open>
<summary><b>Original (English)</b></summary>

if the environment variable is just a `""`, this line will access the buffer on index -1 == not good.

</details>


#### HQ-53 — @bagder [Bug]

- File: `src/tool_operate.c`
- Line: 848
- https://github.com/curl/curl/pull/8805#discussion_r1024121991

<details open>
<summary><b>Original (English)</b></summary>

No need to check for NULL before calling `curl_free()`. It deals with NULL fine.

</details>


#### HQ-54 — @markg85 [Other]

- File: `src/tool_operate.c`
- Line: 730
- https://github.com/curl/curl/pull/8805#discussion_r1030532927

<details open>
<summary><b>Original (English)</b></summary>

Interesting! I'll rewrite that part to use file2string. Thanx fore the hint (and the function)!

</details>


#### HQ-55 — @markg85 [Bug]

- File: `src/tool_operate.c`
- Line: 712
- https://github.com/curl/curl/pull/8805#discussion_r1030731330

<details open>
<summary><b>Original (English)</b></summary>

@jzakrzewski I see. Any hint on what a proper fix is there? I can't do the strlen earlier as that will crash if `gateway` = `null` (tried it). Sure, i can put it in a scoped variable, but then i'm wondering what's better. one extra strlen or another if checking for length?

</details>


#### HQ-56 — @jzakrzewski [Other]

- File: `src/tool_operate.c`
- Line: 712
- https://github.com/curl/curl/pull/8805#discussion_r1031204730

<details open>
<summary><b>Original (English)</b></summary>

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


#### HQ-57 — @ShadowJonathan [Other]

- File: `docs/IPFS.md`
- Line: 51
- https://github.com/curl/curl/pull/8805#discussion_r1085410489

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
If you trust this behavior from your gateway of choice then passing the `-L` option will follow the redirect.
```

</details>


#### HQ-58 — @markg85 [Bug]

- File: `src/tool_operate.c`
- Line: 791
- https://github.com/curl/curl/pull/8805#discussion_r1285262155

<details open>
<summary><b>Original (English)</b></summary>

fireworks :)

I get it though it would be hypothetical and beyond unlikely imho. The function gets called from url_proto which itself also make such an object and only proceeds if that works.

Anyhow, guarded against it. As it should.

</details>


#### HQ-59 — @bagder [Bug]

- File: `.github/scripts/spellcheck.words`
- Line: 350
- https://github.com/curl/curl/pull/8805#discussion_r1295516304

<details open>
<summary><b>Original (English)</b></summary>

For most acronyms we decide on a single way to write them and then try to be consistent. Thanks to them being considered bad spelling when done wrong. Should we not stick to one casing for these IPFS acronyms as well?

</details>


#### HQ-60 — @bagder [Bug]

- File: `.github/scripts/spellcheck.words`
- Line: 352
- https://github.com/curl/curl/pull/8805#discussion_r1295517014

<details open>
<summary><b>Original (English)</b></summary>

This is clearly not a correctly spelled word! We need to find another way to not mark this as a misspell.

</details>


#### HQ-61 — @bagder [Style]

- File: `src/tool_operate.c`
- Line: 1508
- https://github.com/curl/curl/pull/8805#discussion_r1295527873

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
        if((!strcmp(use_proto.proto, "ipfs") ||
            !strcmp(use_proto.proto, "ipns")) &&
           use_proto.result) {
```

We usually put the operands at the end of the line and indent the following line 
according to the open paren in the previous line.

</details>


#### HQ-62 — @markg85 [Bug]

- File: `.github/scripts/spellcheck.words`
- Line: 387
- https://github.com/curl/curl/pull/8805#discussion_r1295555398

<details open>
<summary><b>Original (English)</b></summary>

KUBO (used to be called go-ipfs) is the software name implementing the IPFS protocol stack. I thought the docs as-written had this name in it thus it made sense adding it here. But that's no longer the case in the docs so this one should go.

</details>


#### HQ-63 — @markg85 [Documentation]

- File: `.github/scripts/spellcheck.words`
- Line: 350
- https://github.com/curl/curl/pull/8805#discussion_r1295559876

<details open>
<summary><b>Original (English)</b></summary>

In the IPFS world terminology when we talk about IPFS/IPNS it's written in the capital sense. When it's part of a url it's in the lowercase. I will remove the lowercases and change the docs accordingly. There might be a few places left where different wording could fix it.

</details>


#### HQ-64 — @github-advanced-security[bot] [Other]

- File: `src/tool_operate.c`
- Line: 943
- https://github.com/curl/curl/pull/8805#discussion_r1298458881

<details open>
<summary><b>Original (English)</b></summary>

## Potentially uninitialized local variable

The variable [proto](1) may not be initialized at this access.

[Show more details](https://github.com/curl/curl/security/code-scanning/276)

</details>


#### HQ-65 — @bagder [Bug]

- File: `src/tool_operate.c`
- Line: 1514
- https://github.com/curl/curl/pull/8805#discussion_r1299240805

<details open>
<summary><b>Original (English)</b></summary>

Since we already check that `proto` is non-NULL three lines up, there is no need for "safe" versions here...

</details>


#### HQ-66 — @bagder [Other]

- File: `src/tool_operate.c`
- Line: 936
- https://github.com/curl/curl/pull/8805#discussion_r1299241653

<details open>
<summary><b>Original (English)</b></summary>

To me, it seems nicer to return a token for these new schemes as well. Then you can keep the token approach elsewhere and avoid going back to (safe) string compares everywhere.

</details>


#### HQ-67 — @markg85 [Other]

- File: `src/tool_operate.c`
- Line: 1774
- https://github.com/curl/curl/pull/8805#discussion_r1299242655

<details open>
<summary><b>Original (English)</b></summary>

Yeah, that was my assumption too. That turned out false.
There are some build nodes in one of the many previous buids from today that just fail on that. Believe me, i'm not making these changes for fun anymore.

</details>


#### HQ-68 — @markg85 [Other]

- File: `src/tool_operate.c`
- Line: 936
- https://github.com/curl/curl/pull/8805#discussion_r1299255734

<details open>
<summary><b>Original (English)</b></summary>

Done. I did this in the past but failed because i couldn't find where you define the actual list of supported protocols. Found that now, we'll fix the build as much as possible on this approach instead. Much cleaner.

</details>


#### HQ-69 — @bagder [Bug]

- File: `docs/cmdline-opts/ipfs-gateway.d`
- Line: 6
- https://github.com/curl/curl/pull/8805#discussion_r1328392082

<details open>
<summary><b>Original (English)</b></summary>

You can probably bump this top `8.4.0` now, as it looks like it should merge there.

</details>


#### HQ-70 — @bagder [Bug]

- File: `src/tool_operate.c`
- Line: 888
- https://github.com/curl/curl/pull/8805#discussion_r1328393163

<details open>
<summary><b>Original (English)</b></summary>

TODO: we need to make sure the ipfs docs appear on the site on this URL. It's a job for me once this has merged.

</details>


#### HQ-71 — @lidel [Bug]

- File: `docs/IPFS.md`
- Line: 5
- https://github.com/curl/curl/pull/8805#discussion_r1333235559

<details open>
<summary><b>Original (English)</b></summary>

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


#### HQ-72 — @lidel [Style]

- File: `docs/IPFS.md`
- Line: 9
- https://github.com/curl/curl/pull/8805#discussion_r1333264671

<details open>
<summary><b>Original (English)</b></summary>

nit: 
- Kubo is one of many implementations of IPFS Gateway (like Nginx and Caddy for HTTP), let's make it more obvious
- linking to specs may be more future-proof and useful for someone trying to understand how compatible endpoint looks like

```suggestion
If you were to be [running your own IPFS node (like Kubo)](https://docs.ipfs.tech/how-to/command-line-quick-start/) then you, by default, also have a [local gateway](https://specs.ipfs.tech/http-gateways/) running. In it's default configuration the earlier example would then also work in this link: `http://127.0.0.1:8080/ipfs/bafybeigagd5nmnn2iys2f3doro7ydrevyr2mzarwidgadawmamiteydbzi`
```

</details>


#### HQ-73 — @lidel [Other]

- File: `docs/IPFS.md`
- Line: 12
- https://github.com/curl/curl/pull/8805#discussion_r1333266269

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
The IPFS integration in cURL hides this gateway logic for you. So instead of providing a full URL to a file on IPFS like this:
```

</details>


#### HQ-74 — @lidel [Style]

- File: `docs/cmdline-opts/ipfs-gateway.d`
- Line: 14
- https://github.com/curl/curl/pull/8805#discussion_r1333275311

<details open>
<summary><b>Original (English)</b></summary>

nit: this seems outdated, IPFS_GATEWAY is checked first, let's mention it
```suggestion
check if IPFS_GATEWAY environment variable is set,
or if ~/.ipfs/gateway plain text file exists.
```

</details>


---

## Classification Criteria

| Category | Keywords |
|------|----------|
| 🐛 Bug | `bug`, `crash`, `null`, `overflow`, `wrong`, `incorrect`, `missing`, `should`, `must`, `need` |
| 🎨 Style | `nit`, `indent`, `space`, `format`, `whitespace` |
| ⚡ Performance | `cache`, `slow`, `performance`, `alloc`, `memory` |
| 🧪 Testing | `test`, `unit`, `coverage`, `verify` |
| 🏗️ Design | `refactor`, `interface`, `api`, `architecture` |
| 🏷️ Naming | `rename`, `naming`, `name` |
| 📝 Documentation | `doc`, `document`, `readme`, `comment`, `manual`, `help text` |
| 💬 Other | (none matched) |

### How to Modify Classification

Edit the `KEYWORDS` dict in `classifier.py` to add or remove keywords. Categories are checked in priority order; the first match wins.

---

*Report generated by PR Review Analyzer • [curl/curl#8805](https://github.com/curl/curl/pull/8805)*

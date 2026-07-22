# PR Review Analysis Report

**Generated:** 2026-07-22 15:49:44

## PR Overview

| Field | Value |
|-------|-------|
| **Title** | [ECH experimental](https://github.com/curl/curl/pull/11922) |
| **Author** | @sftcd |
| **State** | closed |
| **Created** | 2023-09-23T01:27:06Z |
| **Total Comments** | 156 |
| **High-Quality** | 61 |

### Description

This is an (as-promised, on the mailing list) early pull request for adding HTTPS RR an ECH support to cURL, that has had so far minimal testing when using OpenSSL or wolfSSL as the TLS provider, but does seem to work. (There's a known outstanding [issue](https://github.com/wolfSSL/wolfssl/issues/6802) with the wolfSSL build.) The goal for now is to get some early but detailed review as to whether the direction of the current code changes looks good. It may well be that  this PR evolves into something that can be merged, or it may require a chunk more work first, either is OK.

## Comment Statistics

| Category | Count | Percentage |
|----------|-------|------------|
| 🐛 Bug | 23 | 14.7% |
| 🎨 Style | 2 | 1.3% |
| 🏷️ Naming | 4 | 2.6% |
| ⚡ Performance | 2 | 1.3% |
| 🏗️ Design | 2 | 1.3% |
| 🧪 Testing | 2 | 1.3% |
| 📝 Documentation | 4 | 2.6% |
| 💬 Other | 117 | 75.0% |

### Distribution

🐛 **Bug** (23): █████
🎨 **Style** (2): 
🏷️ **Naming** (4): █
⚡ **Performance** (2): 
🏗️ **Design** (2): 
🧪 **Testing** (2): 
📝 **Documentation** (4): █
💬 **Other** (117): ██████████████████████████████

## Top Reviewers (2+ comments)

| Reviewer | Count |
|------|-------|
| @bagder | 77 |
| @sftcd | 77 |

## Review Comments by Category

- [🐛 Bug](#bug) (23 comments)
- [🎨 Style](#style) (2 comments)
- [🏷️ Naming](#naming) (4 comments)
- [⚡ Performance](#performance) (2 comments)
- [🏗️ Design](#design) (2 comments)
- [🧪 Testing](#testing) (2 comments)
- [📝 Documentation](#documentation) (4 comments)
- [💬 Other](#other) (117 comments)
- [★ High-Quality](#high-quality) (61 comments)

### 🐛 Bug

*23 comments*

---
#### #1 — @bagder

- **File:** `lib/connect.c`
- **Line:** 701
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335726977
- **Posted:** 2023-09-25T10:59:14Z

<details open>
<summary><b>Original (English)</b></summary>

Does this really help? The printf code handles %s of null.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -693,7 +693,12 @@ static CURLcode is_connected(struct Curl_cfilter *cf,
   for(i = 0; i < sizeof(ctx->baller)/sizeof(ctx->baller[0]); i++) {
     struct eyeballer *baller = ctx->baller[i];
     CURL_TRC_CF(data, cf, "%s assess started=%d, result=%d",
+#ifdef USE_HTTPSRR
+                /* not an HTTPS RR issue but may as well fix */
+                baller?baller->name:"NULL",
+#else
                 baller?baller->name:NULL,
+#endif
```

</details>

---
#### #2 — @bagder ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 198
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335731548
- **Posted:** 2023-09-25T11:04:04Z

<details open>
<summary><b>Original (English)</b></summary>

I don't think the tab should be there. We don't use tabs anywhere else in infof() calls. This goes for the other infof() calls as well.

Since this is more of an internal error than anything else, does it really need an error message at all?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -182,6 +186,33 @@ doh_write_cb(const void *contents, size_t size, size_t nmemb, void *userp)
   return realsize;
 }
 
+#ifdef USE_HTTPSRR
+static void local_print_buf(struct Curl_easy *data,
+                            unsigned char *buf, size_t len)
+{
+  size_t j;
+  char string_buffer[2048], *ptr;
+
+  ptr = string_buffer;
+  if(len > 1000) {
+    infof(data, "\t:buffer too long %ld", len);
```

</details>

---
#### #3 — @bagder

- **File:** `lib/doh.c`
- **Line:** 211
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335732659
- **Posted:** 2023-09-25T11:05:16Z

<details open>
<summary><b>Original (English)</b></summary>

This should also explain what this buffer is if the infof() should be kept.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -182,6 +186,33 @@ doh_write_cb(const void *contents, size_t size, size_t nmemb, void *userp)
   return realsize;
 }
 
+#ifdef USE_HTTPSRR
+static void local_print_buf(struct Curl_easy *data,
+                            unsigned char *buf, size_t len)
+{
+  size_t j;
+  char string_buffer[2048], *ptr;
+
+  ptr = string_buffer;
+  if(len > 1000) {
+    infof(data, "\t:buffer too long %ld", len);
+    return;
+  }
+  for(j = 0; j < len; j ++) {
+    *ptr++ = BIN2HEXDIGIT(buf[j] / 16);
+    *ptr++ = BIN2HEXDIGIT(buf[j] % 16);
+    if((ptr - string_buffer) > 2000) {
+      *ptr = '\0';
+      infof(data, "\t%s - truncated", string_buffer);
+      return;
+    }
+  }
+  *ptr = '\0';
+  infof(data, "\t%s", string_buffer);
```

</details>

---
#### #4 — @bagder ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 457
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335735228
- **Posted:** 2023-09-25T11:08:01Z

<details open>
<summary><b>Original (English)</b></summary>

The port number will be legit, no need to `% 0xffff` it. Which is wrong anyway since 0xffff is a legitimate port number.

Also: I prefer using `aprintf()` directly for things like this instead of calloc + msnprintf, as then you don't have to calculate the max space like this.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -407,6 +441,29 @@ struct Curl_addrinfo *Curl_doh(struct Curl_easy *data,
     dohp->pending++;
   }
 #endif
+
+#ifdef USE_HTTPSRR
+  if(port == 443) {
+    qname = strdup(hostname);
+  }
+  else {
+   /* the 16 is the most we get with a 5-digit port */
+   size_t qnamelen = strlen(hostname) + 16;
+
+    qname = (char *)calloc(1, qnamelen);
+    if(!qname)
+      goto error;
+    curl_msnprintf(qname, qnamelen, "_%d._https.%s",
+                     port % 0xffff, hostname);
```

</details>

---
#### #5 — @bagder

- **File:** `lib/doh.c`
- **Line:** 197
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335739447
- **Posted:** 2023-09-25T11:12:37Z

<details open>
<summary><b>Original (English)</b></summary>

Maybe this should also be within `#ifdef CURLDEBUG` ?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -182,6 +186,33 @@ doh_write_cb(const void *contents, size_t size, size_t nmemb, void *userp)
   return realsize;
 }
 
+#ifdef USE_HTTPSRR
+static void local_print_buf(struct Curl_easy *data,
+                            unsigned char *buf, size_t len)
```

</details>

---
#### #6 — @bagder ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 1109
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335750259
- **Posted:** 2023-09-25T11:24:07Z

<details open>
<summary><b>Original (English)</b></summary>

Would this not avoid the need for several typecasts if you make it a `size_t`  here?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -888,8 +996,238 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
+}
+
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static int local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                   char **dnsname)
+{
+    unsigned char *cp = NULL;
+    size_t rem = 0;
+    char *thename = NULL, *tp = NULL;
+    unsigned char clen = 0; /* chunk len */
+
+    if(!buf || !remaining || !dnsname)
+      return CURLE_OUT_OF_MEMORY;
+    rem = *remaining;
+    thename = calloc(1, CURL_MAXLEN_host_name);
+    if(!thename)
+      return CURLE_OUT_OF_MEMORY;
+    cp = *buf;
+    tp = thename;
+    clen = *cp++;
+    if(clen == 0) {
+      /* special case - return "." as name */
+      thename[0] = '.';
+      thename[1] = 0x00;
+    }
+    while(clen) {
+      if(clen > rem) {
+        free(thename);
+          return CURLE_OUT_OF_MEMORY;
+      }
+      if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+        free(thename);
+        return CURLE_OUT_OF_MEMORY;
+      }
+      memcpy(tp, cp, clen);
+      tp += clen;
+      *tp++ = '.';
+      cp += clen;
+      rem -= (clen + 1);
+      clen = *cp++;
+    }
+    *buf = cp;
+    *remaining = rem - 1;
+    *dnsname = thename;
+    return CURLE_OK;
+}
+
+static int local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                   char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we migth see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
```

</details>

---
#### #7 — @sftcd ★ High-Quality

- **File:** `lib/connect.c`
- **Line:** 701
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336507080
- **Posted:** 2023-09-26T00:38:36Z

<details open>
<summary><b>Original (English)</b></summary>

As an FYI, the compile warning happens for me when I don't enable debug and then I get:
```
In file included from sendf.h:29,
                 from connect.c:57:
In function 'is_connected',
    inlined from 'cf_he_connect' at connect.c:906:16:
connect.c:695:27: warning: '%s' directive argument is null [-Wformat-overflow=]
  695 |     CURL_TRC_CF(data, cf, "%s assess started=%d, result=%d",
      |                           ^~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
curl_trc.h:123:38: note: in definition of macro 'CURL_TRC_CF'
  123 |          Curl_trc_cf_infof(data, cf, __VA_ARGS__); } while(0)
      |                                      ^~~~~~~~~~~
connect.c: In function 'cf_he_connect':
connect.c:695:28: note: format string is defined here
  695 |     CURL_TRC_CF(data, cf, "%s assess started=%d, result=%d",
      |                            ^~
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -693,7 +693,12 @@ static CURLcode is_connected(struct Curl_cfilter *cf,
   for(i = 0; i < sizeof(ctx->baller)/sizeof(ctx->baller[0]); i++) {
     struct eyeballer *baller = ctx->baller[i];
     CURL_TRC_CF(data, cf, "%s assess started=%d, result=%d",
+#ifdef USE_HTTPSRR
+                /* not an HTTPS RR issue but may as well fix */
+                baller?baller->name:"NULL",
+#else
                 baller?baller->name:NULL,
+#endif
```

</details>

---
#### #8 — @bagder ★ High-Quality

- **File:** `docs/libcurl/opts/CURLOPT_ECH_PUBLIC.3`
- **Line:** 61
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341506851
- **Posted:** 2023-09-29T15:27:08Z

<details open>
<summary><b>Original (English)</b></summary>

While you were working on this, we changed how these references should be formatted and they are now verified to follow this format by test 1173. Now they should be:

~~~
.BR CURLOPT_ECH_CONFIG (3),
.BR CURLOPT_ECH_STATUS (3)

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,61 @@
+.\" **************************************************************************
+.\" *                                  _   _ ____  _
+.\" *  Project                     ___| | | |  _ \| |
+.\" *                             / __| | | | |_) | |
+.\" *                            | (__| |_| |  _ <| |___
+.\" *                             \___|\___/|_| \_\_____|
+.\" *
+.\" * Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+.\" *
+.\" * This software is licensed as described in the file COPYING, which
+.\" * you should have received as part of this distribution. The terms
+.\" * are also available at https://curl.se/docs/copyright.html.
+.\" *
+.\" * You may opt to use, copy, modify, merge, publish, distribute and/or sell
+.\" * copies of the Software, and permit persons to whom the Software is
+.\" * furnished to do so, under the terms of the COPYING file.
+.\" *
+.\" * This software is distributed on an "AS IS" basis, WITHOUT WARRANTY OF ANY
+.\" * KIND, either express or implied.
+.\" *
+.\" * SPDX-License-Identifier: curl
+.\" *
+.\" **************************************************************************
+.\"
+.TH CURLOPT_ECH_PUBLIC 3 "26 Sep 2023" libcurl libcurl
+.SH NAME
+CURLOPT_ECH_STATUS \- override an ECH public_name
+.SH SYNOPSIS
+.nf
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH_CONFIG, char *public_name);
+.fi
+.SH DESCRIPTION
+Pass a string that provides an public_name.
+
+If ECH is attempted, this value will be used and will
+override any value retrieved from the DNS.
+
+This option only works in builds using OpenSSL.
+.SH DEFAULT
+NULL - there is no default public_name. If this option is not set, and ECH
+is to be attempted, libcurl uses DoH and attempts to find an ECHConfigList
+in an HTTPS RR, and will use the public_name found there.
+.SH PROTOCOLS
+HTTP, and requires TLSv1.3.
+.SH EXAMPLE
+.nf
+CURL *curl = curl_easy_init();
+if(curl) {
+  curl_easy_setopt(curl, CURLOPT_ECH_PUBLIC, "example.com");
+  curl_easy_perform(curl);
+}
+.fi
+.SH AVAILABILITY
+Added in 8.4.0
+.SH RETURN VALUE
+Returns CURLE_OK on success or CURLE_OUT_OF_MEMORY if there was insufficient
+heap space.
+.SH "SEE ALSO"
+.BR CURLOPT_ECH_CONFIG "(3), " CURLOPT_ECH_STATUS "(3), "
```

</details>

---
#### #9 — @bagder

- **File:** `docs/libcurl/symbols-in-versions`
- **Line:** 343
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341518972
- **Posted:** 2023-09-29T15:35:31Z

<details open>
<summary><b>Original (English)</b></summary>

The `-DEV` part is not an actual version number. This should just say `8.4.0`.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -339,6 +339,8 @@ CURLE_URL_MALFORMAT_USER        7.1           7.17.0
 CURLE_USE_SSL_FAILED            7.17.0
 CURLE_WEIRD_SERVER_REPLY        7.51.0
 CURLE_WRITE_ERROR               7.1
+CURLECH_ENABLE                  8.4.0-DEV
+CURLECH_HARD                    8.4.0-DEV
```

</details>

---
#### #10 — @bagder

- **File:** `lib/doh.c`
- **Line:** 470
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341558349
- **Posted:** 2023-09-29T16:06:16Z

<details open>
<summary><b>Original (English)</b></summary>

Remember that this can return NULL and you want to handle that error.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -411,6 +448,35 @@ struct Curl_addrinfo *Curl_doh(struct Curl_easy *data,
       goto error;
     dohp->pending++;
   }
+#endif
+
+#ifdef USE_HTTPSRR
+  /*
+   * TODO: Figure out the conditions under which we want to make
+   * a request for an HTTPS RR when we are not doing ECH. For now,
+   * making this request breaks a bunch of DoH tests, e.g. test2100,
+   * where the addiitonal request doesn't match the pre-cooked data
+   * files, so there's a bit of work attached to making the request
+   * in a non-ECH use-case. For the present, we'll only make the
+   * request when ECH is enabled in the build and is being used for
+   * the curl operation.
+   */
+# ifdef USE_ECH
+  if(data->set.tls_enable_ech
+     || data->set.tls_enable_ech_hard) {
+    if(port == 443)
+      qname = strdup(hostname);
+    else
+      qname = aprintf("_%d._https.%s", port, hostname);
```

</details>

---
#### #11 — @bagder ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 466
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341560752
- **Posted:** 2023-09-29T16:08:58Z

<details open>
<summary><b>Original (English)</b></summary>

shouldn't hard imply that `data->set.tls_enable_ech` is set? Possibly even using the same variable but use different values for the different levels?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -411,6 +448,35 @@ struct Curl_addrinfo *Curl_doh(struct Curl_easy *data,
       goto error;
     dohp->pending++;
   }
+#endif
+
+#ifdef USE_HTTPSRR
+  /*
+   * TODO: Figure out the conditions under which we want to make
+   * a request for an HTTPS RR when we are not doing ECH. For now,
+   * making this request breaks a bunch of DoH tests, e.g. test2100,
+   * where the addiitonal request doesn't match the pre-cooked data
+   * files, so there's a bit of work attached to making the request
+   * in a non-ECH use-case. For the present, we'll only make the
+   * request when ECH is enabled in the build and is being used for
+   * the curl operation.
+   */
+# ifdef USE_ECH
+  if(data->set.tls_enable_ech
+     || data->set.tls_enable_ech_hard) {
```

</details>

---
#### #12 — @bagder

- **File:** `docs/libcurl/opts/CURLOPT_ECH.3`
- **Line:** 56
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368171545
- **Posted:** 2023-10-23T06:15:37Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
NULL, meaning ECH is disabled.
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,74 @@
+.\" **************************************************************************
+.\" *                                  _   _ ____  _
+.\" *  Project                     ___| | | |  _ \| |
+.\" *                             / __| | | | |_) | |
+.\" *                            | (__| |_| |  _ <| |___
+.\" *                             \___|\___/|_| \_\_____|
+.\" *
+.\" * Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+.\" *
+.\" * This software is licensed as described in the file COPYING, which
+.\" * you should have received as part of this distribution. The terms
+.\" * are also available at https://curl.se/docs/copyright.html.
+.\" *
+.\" * You may opt to use, copy, modify, merge, publish, distribute and/or sell
+.\" * copies of the Software, and permit persons to whom the Software is
+.\" * furnished to do so, under the terms of the COPYING file.
+.\" *
+.\" * This software is distributed on an "AS IS" basis, WITHOUT WARRANTY OF ANY
+.\" * KIND, either express or implied.
+.\" *
+.\" * SPDX-License-Identifier: curl
+.\" *
+.\" **************************************************************************
+.\"
+.TH CURLOPT_ECH 3 "30 Sep 2023" libcurl libcurl
+.SH NAME
+CURLOPT_ECH \- control configuration for Encrypted Client Hello
+.SH SYNOPSIS
+.nf
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+.fi
+.SH DESCRIPTION
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
+.IP false
+Turns off ECH.
+.IP grease
+Instructs client to emit a GREASE'd ECH extension.
+.IP true
+Instructs client to attempt ECH, if possible, but to not fail if attempting ECH is not possible.
+.IP hard
+Instructs client to attempt ECH and fail if if attempting ECH is not possible.
+.IP ecl:<base64-value>
+If the string starts with "ecl:" then the remainder of the string should be a base64-encoded
+ECHConfigList that will be used for ECH rather than attempting to download such a value from
+the DNS.
+.IP pn:<name>
+If the string starts with "pn:" then the remainder of the string should be a DNS/host name
+that will be used to over-ride the public_name field of the ECHConfigList that will be used
+for ECH.
+.SH DEFAULT
+There is no default value, meaning ECH is disabled if no
+configuration is supplied.
```

</details>

---
#### #13 — @bagder ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 47
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368176649
- **Posted:** 2023-10-23T06:23:13Z

<details open>
<summary><b>Original (English)</b></summary>

No need to ifdef this for just an include. Minimizing the amount of ifdefs makes the code easier on the eye.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -42,9 +42,17 @@
 #include "curl_printf.h"
 #include "curl_memory.h"
 #include "memdebug.h"
+#ifdef USE_HTTPSRR
+# include "escape.h"
+#endif
```

</details>

---
#### #14 — @bagder ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 54
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368176985
- **Posted:** 2023-10-23T06:23:45Z

<details open>
<summary><b>Original (English)</b></summary>

Same here, just for a define that is not used otherwise anyway I don't think ifdef is needed but instead just makes it harder to read.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -42,9 +42,17 @@
 #include "curl_printf.h"
 #include "curl_memory.h"
 #include "memdebug.h"
+#ifdef USE_HTTPSRR
+# include "escape.h"
+#endif
 
 #define DNS_CLASS_IN 0x01
 
+#ifdef USE_HTTPSRR
+/* local_print_buf truncates if the hex string will be more than this */
+# define LOCAL_PB_HEXMAX 400
+#endif
```

</details>

---
#### #15 — @bagder ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 1242
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368186574
- **Posted:** 2023-10-23T06:36:10Z

<details open>
<summary><b>Original (English)</b></summary>

If `remaining` is non-zero at this point, something is likely wrong in the parser, right? Maybe you can just add a `DEBUGASSERT(!remaining);` there to trigger a debug build to notice this for further research?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
+      lhrr->no_def_alpn = TRUE;
+    if(pcode == HTTPS_RR_CODE_IPV4) {
+      lhrr->ipv4hints = calloc(1, plen);
+      if(!lhrr->ipv4hints)
+        goto err;
+      lhrr->ipv4hints_len = (size_t)plen;
+      memcpy(lhrr->ipv4hints, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_ECH) {
+      lhrr->echconfiglist = calloc(1, plen);
+      if(!lhrr->echconfiglist)
+        goto err;
+      lhrr->echconfiglist_len = (size_t)plen;
+      memcpy(lhrr->echconfiglist, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_IPV6) {
+      lhrr->ipv6hints = calloc(1, plen);
+      if(!lhrr->ipv6hints)
+        goto err;
+      lhrr->ipv6hints_len = (size_t)plen;
+      memcpy(lhrr->ipv6hints, cp, plen);
+    }
+    if(plen > 0 && plen <= remaining) {
+      cp += plen;
+      remaining -= plen;
+    }
+  }
```

</details>

---
#### #16 — @bagder

- **File:** `lib/doh.c`
- **Line:** 1214
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368187543
- **Posted:** 2023-10-23T06:37:30Z

<details open>
<summary><b>Original (English)</b></summary>

Can this actually happen? It seems like this should be a `DEBUGASSERT()` ?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
+      lhrr->no_def_alpn = TRUE;
+    if(pcode == HTTPS_RR_CODE_IPV4) {
+      lhrr->ipv4hints = calloc(1, plen);
+      if(!lhrr->ipv4hints)
+        goto err;
+      lhrr->ipv4hints_len = (size_t)plen;
+      memcpy(lhrr->ipv4hints, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_ECH) {
+      lhrr->echconfiglist = calloc(1, plen);
+      if(!lhrr->echconfiglist)
+        goto err;
+      lhrr->echconfiglist_len = (size_t)plen;
+      memcpy(lhrr->echconfiglist, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_IPV6) {
+      lhrr->ipv6hints = calloc(1, plen);
+      if(!lhrr->ipv6hints)
+        goto err;
+      lhrr->ipv6hints_len = (size_t)plen;
+      memcpy(lhrr->ipv6hints, cp, plen);
+    }
+    if(plen > 0 && plen <= remaining) {
+      cp += plen;
+      remaining -= plen;
+    }
+  }
+  *hrr = lhrr;
+  return CURLE_OK;
+err:
+  if(lhrr) {
+    if(lhrr->target)
+      free(lhrr->target);
+    if(lhrr->echconfiglist)
+      free(lhrr->echconfiglist);
+    if(lhrr->val)
+      free(lhrr->val);
+    free(lhrr);
+  }
+  return CURLE_OUT_OF_MEMORY;
+}
+
+# ifdef CURLDEBUG
+static void local_print_httpsrr(struct Curl_easy *data,
+                                struct Curl_https_rrinfo *hrr)
+{
+  if(!hrr) {
+    infof(data, "NULL HTTPS_RR provided!");
```

</details>

---
#### #17 — @sftcd ★ High-Quality

- **File:** `include/curl/curl.h`
- **Line:** 644
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369430758
- **Posted:** 2023-10-24T00:50:58Z

<details open>
<summary><b>Original (English)</b></summary>

I need to look at this some more. The ECH spec defines the new "ech_required" alert that clients use to close the connection in this case, which is why I used that. OTOH, boringssl does differentiate between that and an "ech failed" API error code, so there's a possibly silly divergence between my OpenSSL fork and boringssl there. As @davidben is smarter than me he's probably correct there, so that's one I'll revisit, but not right now.

So, I've left this as-is for the moment.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -640,6 +640,9 @@ typedef enum {
   CURLE_PROXY,                   /* 97 - proxy handshake error */
   CURLE_SSL_CLIENTCERT,          /* 98 - client-side certificate required */
   CURLE_UNRECOVERABLE_POLL,      /* 99 - poll/select returned fatal error */
+#ifdef USE_ECH
+  CURLE_ECH_REQUIRED      ,      /* 100 - ECH tried but failed */
```

</details>

---
#### #18 — @bagder ★ High-Quality

- **File:** `docs/ECH.md`
- **Line:** 39
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561179111
- **Posted:** 2024-04-11T14:59:50Z

<details open>
<summary><b>Original (English)</b></summary>

Since this PR and docs are meant to get merged into master, this clone command should probably ... not be needed?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,499 @@
+<!--
+Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+
+SPDX-License-Identifier: curl
+-->
+
+# Building curl with HTTPS-RR and ECH support
+
+We've added support for ECH to a recent curl build. That can use HTTPS RRs
+published in the DNS, if curl is using DoH, or else can accept the relevant
+ECHConfigList values from the command line. That works with OpenSSL,
+WolfSSL or boringssl as the TLS provider, depending on how you build curl.
+
+This has not been tested. DO NOT USE.
+
+This should however provide enough of a proof-of-concept to prompt an informed
+discussion about a good path forward for ECH support in curl, when using
+OpenSSL, or other TLS libraries, as those add ECH support.
+
+## OpenSSL Build
+
+To build our ECH-enabled OpenSSL fork:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/openssl
+    cd openssl
+    git checkout ECH-draft-13c
+    ./config
+    ...stuff...
+    make -j8
+    ...stuff (maybe go for coffee)...
+```
+
+To build our ECH-enabled curl fork, making use of the above:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/curl
```

</details>

---
#### #19 — @bagder

- **File:** `docs/libcurl/opts/CURLOPT_ECH.md`
- **Line:** 42
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561194910
- **Posted:** 2024-04-11T15:09:00Z

<details open>
<summary><b>Original (English)</b></summary>

There should/could also only be a single keyword specified, right?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,72 @@
+---
+c: Copyright (C) Daniel Stenberg, <daniel.se>, et al.
+SPDX-License-Identifier: curl
+Title: CURLOPT_ECH
+Section: 3
+Source: libcurl
+See-also:
+  - CURLOPT_DOH_URL (3)
+Protocol:
+  - HTTPS
+---
+
+# NAME
+
+CURLOPT_ECH - configuration for Encrypted Client Hello
+
+# SYNOPSIS
+
+~~~c
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+~~~
+
+# DESCRIPTION
+
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
```

</details>

---
#### #20 — @bagder ★ High-Quality

- **File:** `docs/ECH.md`
- **Line:** 241
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561202267
- **Posted:** 2024-04-11T15:14:18Z

<details open>
<summary><b>Original (English)</b></summary>

This documentation needs to be written for when this is included in curl, not refer to something else.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,499 @@
+<!--
+Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+
+SPDX-License-Identifier: curl
+-->
+
+# Building curl with HTTPS-RR and ECH support
+
+We've added support for ECH to a recent curl build. That can use HTTPS RRs
+published in the DNS, if curl is using DoH, or else can accept the relevant
+ECHConfigList values from the command line. That works with OpenSSL,
+WolfSSL or boringssl as the TLS provider, depending on how you build curl.
+
+This has not been tested. DO NOT USE.
+
+This should however provide enough of a proof-of-concept to prompt an informed
+discussion about a good path forward for ECH support in curl, when using
+OpenSSL, or other TLS libraries, as those add ECH support.
+
+## OpenSSL Build
+
+To build our ECH-enabled OpenSSL fork:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/openssl
+    cd openssl
+    git checkout ECH-draft-13c
+    ./config
+    ...stuff...
+    make -j8
+    ...stuff (maybe go for coffee)...
+```
+
+To build our ECH-enabled curl fork, making use of the above:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/curl
+    cd curl
+    git checkout ECH-experimental
+    autoreconf -fi
+    export LD_LIBRARY_PATH=$HOME/code/openssl
+    LDFLAGS="-L$HOME/code/openssl" ./configure --with-ssl=$HOME/code/openssl --enable-ech --enable-httpsrr
+    ...lots of output...
+    WARNING: ech ECH HTTPSRR enabled but marked EXPERIMENTAL...
+    make
+    ...lots more output...
+```
+
+If you do not get that WARNING at the end of the ``configure`` command, then ECH
+is not enabled, so go back some steps and re-do whatever needs re-doing:-) If you
+want to debug curl then you should add ``--enable-debug`` to the ``configure``
+command.
+
+You may need to install some libraries to get ``configrure`` to
+work, e.g. I recently had to add  ``sudo apt install libpsl-dev``
+
+## Building with cmake
+
+This is not working cleanly yet, but to build with cmake:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/curl
+    cd curl
+    mkdir build
+    cd build
+    cmake -DOPENSSL_ROOT_DIR=$HOME/code/openssl -DUSE_ECH=1 -DUSE_HTTPSRR=1 -DUSE_MANUAL=1 ..
+    ...
+    make
+    ...
+    [85%] Generating ../curl.1
+    .../code/curl/docs/cmdline-opts::1:ERROR: unrecognized Multi: ''
+```
+
+The ``USE_MANUAL`` above avoids what seems an odd error with
+``tool_hugehelp.c`` The build still however fails when trying to make
+``docs/curl.1`` so I fixed that manually for now:
+
+```bash
+    cd $HOME/code/curl/build
+    $HOME/code/curl/docs/cmdline-opts/gen.pl mainpage $HOME/code/ $HOME/code/curl/docs/cmdline-opts/*.d >docs/curl.1
+    make
+    ...
+    [100%] Built target curl
+```
+
+We finally get a binary, and our ``tests/ech_test.sh`` script seems happy.
+
+## Using ECH and DoH
+
+Curl supports using DoH for A/AAAA lookups so it was relatively easy to add
+retrieval of HTTPS RRs in that situation. To use ECH and DoH together:
+
+```bash
+    cd $HOME/code/curl
+    LD_LIBRARY_PATH=$HOME/code/openssl ./src/curl --ech true --doh-url https://1.1.1.1/dns-query https://defo.ie/ech-check.php
+    ...
+    SSL_ECH_STATUS: success <img src="greentick-small.png" alt="good" /> <br/>
+    ...
+```
+
+The output snippet above is within the HTML for the webpage, when things work.
+
+The above works for these test sites:
+
+```bash
+    https://defo.ie/ech-check.php
+    https://draft-13.esni.defo.ie:8413/stats
+    https://draft-13.esni.defo.ie:8414/stats
+    https://crypto.cloudflare.com/cdn-cgi/trace
+    https://tls-ech.dev
+```
+
+We seem to have the basic thing functioning now. That list has 4 different
+server technologies, implemented by 3 different parties, and includes a case
+(the port 8414 server) where HelloRetryRequest (HRR) is forced.
+
+We currently support the following new curl command line arguments/options:
+
+- ``--ech <config>`` - the ``config`` value can be one of:
+    - ``false`` says to not attempt ECH
+    - ``true`` says to attempt ECH, if possible
+    - ``grease`` if attempting ECH is not possible, then send a GREASE ECH extension
+    - ``hard`` hard-fail the connection if ECH cannot be attempted
+    - ``ecl:<b64value>`` a base64 encoded ECHConfigList, rather than one accessed from the DNS
+    - ``pn:<name>`` over-ride the ``public_name`` from an ECHConfigList
+
+Note that in the above "attempt ECH" means the client emitting a TLS
+ClientHello with a "real" ECH extension, but that does not mean that the
+relevant server can succeed in decrypting, as things can fail for other
+reasons.
+
+## Supplying an ECHConfigList on the command line
+
+To supply the ECHConfigList on the command line, you might need a bit of
+cut-and-paste, e.g.:
+
+```bash
+    dig +short https defo.ie
+    1 . ipv4hint=213.108.108.101 ech=AED+DQA8PAAgACD8WhlS7VwEt5bf3lekhHvXrQBGDrZh03n/LsNtAodbUAAEAAEAAQANY292ZXIuZGVmby5pZQAA ipv6hint=2a00:c6c0:0:116:5::10
+```
+
+Then paste the base64 encoded ECHConfigList onto the curl command line:
+
+```bash
+    LD_LIBRARY_PATH=$HOME/code/openssl ./src/curl --ech ecl:AED+DQA8PAAgACD8WhlS7VwEt5bf3lekhHvXrQBGDrZh03n/LsNtAodbUAAEAAEAAQANY292ZXIuZGVmby5pZQAA https://defo.ie/ech-check.php
+    ...
+    SSL_ECH_STATUS: success <img src="greentick-small.png" alt="good" /> <br/>
+    ...
+```
+
+The output snippet above is within the HTML for the webpage.
+
+If you paste in the wrong ECHConfigList (it changes hourly for ``defo.ie``) you
+should get an error like this:
+
+```bash
+    LD_LIBRARY_PATH=$HOME/code/openssl ./src/curl -vvv --ech ecl:AED+DQA8yAAgACDRMQo+qYNsNRNj+vfuQfFIkrrUFmM4vogucxKj/4nzYgAEAAEAAQANY292ZXIuZGVmby5pZQAA https://defo.ie/ech-check.php
+    ...
+    * OpenSSL/3.2.0: error:0A00054B:SSL routines::ech required
+    ...
+```
+
+There is a reason to keep this command line option - for use before publishing
+the ECHConfigList in the DNS (e.g. as per the Internet-draft
+[A well-known URI for publishing ECHConfigList values](https://datatracker.ietf.org/doc/draft-ietf-tls-wkech/).
+
+If you do use a wrong ECHConfigList value, then the server might return a
+good value, via the ``retry_configs`` mechanism. You can see that value in
+the verbose output, e.g.:
+
+```bash
+    LD_LIBRARY_PATH=$HOME/code/openssl ./src/curl -vvv --ech ecl:AED+DQA8yAAgACDRMQo+qYNsNRNj+vfuQfFIkrrUFmM4vogucxKj/4nzYgAEAAEAAQANY292ZXIuZGVmby5pZQAA https://defo.ie/ech-check.php
+    ...
+* ECH: retry_configs AQD+DQA8DAAgACBvYqJy+Hgk33wh/ZLBzKSPgwxeop7gvojQzfASq7zeZQAEAAEAAQANY292ZXIuZGVmby5pZQAA/g0APEMAIAAgXkT5r4cYs8z19q5rdittyIX8gfQ3ENW4wj1fVoiJZBoABAABAAEADWNvdmVyLmRlZm8uaWUAAP4NADw2ACAAINXSE9EdXzEQIJZA7vpwCIQsWqsFohZARXChgPsnfI1kAAQAAQABAA1jb3Zlci5kZWZvLmllAAD+DQA8cQAgACASeiD5F+UoSnVoHvA2l1EifUVMFtbVZ76xwDqmMPraHQAEAAEAAQANY292ZXIuZGVmby5pZQAA
+* ECH: retry_configs for defo.ie from cover.defo.ie, 319
+    ...
+```
+
+At that point, you could copy the base64 encoded value above and try again.
+For now, this only works for the OpenSSL and boringssl builds.
+
+## Default settings
+
+Curl has various ways to configure default settings, e.g. in ``$HOME/.curlrc``,
+so one can set the DoH URL and enable ECH that way:
+
+```bash
+    cat ~/.curlrc
+    doh-url=https://one.one.one.one/dns-query
+    silent
+    ech=TRUE
+```
+
+Note that when you use the system's curl command (rather than our ECH-enabled
+build), it is liable to warn that ``ech`` is an unknown option. If that is an
+issue (e.g. if some script re-directs stdout and stderr somewhere) then adding
+the ``silent`` line above seems to be a good enough fix. (Though of
+course, yet another script could depend on non-silent behavior, so you may have
+to figure out what you prefer yourself.) That seems to have changed with the
+latest build, previously ``silent=TRUE`` was what I used in ``~/.curlrc`` but
+now that seems to cause a problem, so that the following line(s) are ignored.
+
+If you want to always use our OpenSSL build you can set ``LD_LIBRARY_PATH``
+in the environment:
+
+```bash
+    export LD_LIBRARY_PATH=$HOME/code/openssl
+```
+
+Note that when you do that, there can be a mismatch between OpenSSL versions
+for applications that check that. A ``git push`` for example fails so you
+should unset ``LD_LIBRARY_PATH`` before doing that or use a different shell.
+
+```bash
+    git push
+    OpenSSL version mismatch. Built against 30000080, you have 30200000
+    ...
+```
+
+With all that setup as above the command line gets simpler:
+
+```bash
+    ./src/curl https://defo.ie/ech-check.php
+    ...
+    SSL_ECH_STATUS: success <img src="greentick-small.png" alt="good" /> <br/>
+    ...
+```
+
+The ``--ech true`` option is opportunistic, so tries to do ECH but does not fail if
+the client for example cannot find any ECHConfig values. The ``--ech hard``
+option hard-fails if there is no ECHConfig found in DNS, so for now, that is not
+a good option to set as a default.
+
+## Code changes for ECH support when using DoH
+
+All code changes are in a new ``ECH-experimental`` branch of our fork
+([here](https://github.com/sftcd/curl/tree/ECH-experimental)) and are
+``#ifdef`` protected via ``USE_ECH`` or ``USE_HTTPSRR``:
```

</details>

---
#### #21 — @bagder ★ High-Quality

- **File:** `lib/urldata.h`
- **Line:** 64
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561218058
- **Posted:** 2024-04-11T15:25:37Z

<details open>
<summary><b>Original (English)</b></summary>

First: can these options really be combined? If not, we don't need to make it a bitmask.

If a bitmask, I propose you define them as (1<<1), (1<<2) etc as that makes the code using them much easier as you then don't have to do `1 <<`  everywhere.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -55,6 +55,15 @@
 
 struct curl_trc_featt;
 
+#ifdef USE_ECH
+/* CURLECH_ bits for the tls_ech option */
+# define CURLECH_DISABLE    0
+# define CURLECH_GREASE     1
+# define CURLECH_ENABLE     2
+# define CURLECH_HARD       3
+# define CURLECH_CLA_CFG    4
```

</details>

---
#### #22 — @sftcd ★ High-Quality

- **File:** `docs/libcurl/opts/CURLOPT_ECH.md`
- **Line:** 10
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1562527740
- **Posted:** 2024-04-12T13:08:24Z

<details open>
<summary><b>Original (English)</b></summary>

At one level, TLS would be more correct. However, for now, ECH support that fetches ECHConfig values (the public keys needed) from the DNS (via DoH), only supports use of the HTTPS RR, which is intended only for HTTPS. At the command-line or library level, if an application finds and supplies the right ECHConfig value, then that should work ok, but I've only done tests of that with web servers on the other side, those being the only ECH-enabled servers with which I can currently test. (Well, haproxy is a little different, not being a web server, but the only protocol tested so far was still HTTPS.)

I'd be happy to test with some other protocol on top of TLS if/when possible.

In summary, I'd say for now, HTTPS is more accurate but it could sensibly change to TLS in future.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,72 @@
+---
+c: Copyright (C) Daniel Stenberg, <daniel.se>, et al.
+SPDX-License-Identifier: curl
+Title: CURLOPT_ECH
+Section: 3
+Source: libcurl
+See-also:
+  - CURLOPT_DOH_URL (3)
+Protocol:
+  - HTTPS
```

</details>

---
#### #23 — @bagder ★ High-Quality

- **File:** `docs/libcurl/opts/CURLOPT_ECH.md`
- **Line:** 10
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1562826564
- **Posted:** 2024-04-12T16:42:48Z

<details open>
<summary><b>Original (English)</b></summary>

Ok, thanks for the additional info. There is however a subtle extra detail that I think still argues for this to be marked as `TLS` in this file: we have extra special magic for options that are for TLS, as they also need to specify for which TLS backends they work - which then by extension ends up visible in a [table of TLS options on the webpage](https://curl.se/libcurl/c/tls-options.html).

In that regard this is a TLS option that depends on the specific TLS backend if it is supported or not in curl.

The caveat that this feature probably only works for HTTPS for the moment should probably then be added in the description.

Of course, this feature has the additional complexity documentation wise that it also requires a patch on OpenSSL to work with it, but maybe we can add that in text and yet claim OpenSSL support in the meta-data...

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,72 @@
+---
+c: Copyright (C) Daniel Stenberg, <daniel.se>, et al.
+SPDX-License-Identifier: curl
+Title: CURLOPT_ECH
+Section: 3
+Source: libcurl
+See-also:
+  - CURLOPT_DOH_URL (3)
+Protocol:
+  - HTTPS
```

</details>


### 🎨 Style

*2 comments*

---
#### #24 — @bagder

- **File:** `lib/doh.c`
- **Line:** 1024
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335741655
- **Posted:** 2023-09-25T11:15:06Z

<details open>
<summary><b>Original (English)</b></summary>

Not two-space indentation.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -888,8 +996,238 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
+}
+
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static int local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                   char **dnsname)
+{
+    unsigned char *cp = NULL;
```

</details>

---
#### #25 — @bagder

- **File:** `lib/doh.c`
- **Line:** 1046
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335748675
- **Posted:** 2023-09-25T11:22:30Z

<details open>
<summary><b>Original (English)</b></summary>

Odd indentation

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -888,8 +996,238 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
+}
+
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static int local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                   char **dnsname)
+{
+    unsigned char *cp = NULL;
+    size_t rem = 0;
+    char *thename = NULL, *tp = NULL;
+    unsigned char clen = 0; /* chunk len */
+
+    if(!buf || !remaining || !dnsname)
+      return CURLE_OUT_OF_MEMORY;
+    rem = *remaining;
+    thename = calloc(1, CURL_MAXLEN_host_name);
+    if(!thename)
+      return CURLE_OUT_OF_MEMORY;
+    cp = *buf;
+    tp = thename;
+    clen = *cp++;
+    if(clen == 0) {
+      /* special case - return "." as name */
+      thename[0] = '.';
+      thename[1] = 0x00;
+    }
+    while(clen) {
+      if(clen > rem) {
+        free(thename);
+          return CURLE_OUT_OF_MEMORY;
```

</details>


### 🏷️ Naming

*4 comments*

---
#### #26 — @bagder ★ High-Quality

- **File:** `include/curl/curl.h`
- **Line:** 3082
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335725793
- **Posted:** 2023-09-25T10:57:53Z

<details open>
<summary><b>Original (English)</b></summary>

This is a public struct, you cannot change it like this.

The man page also says:

> The  use of this field is deprecated: use `feature_names` instead. The feature names description below lists the associated bits.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -3063,7 +3079,7 @@ struct curl_version_info_data {
   const char *version;      /* LIBCURL_VERSION */
   unsigned int version_num; /* LIBCURL_VERSION_NUM */
   const char *host;         /* OS/host/cpu/machine when configured */
-  int features;             /* bitmask, see defines below */
+  long features;             /* bitmask, see defines below */
```

</details>

---
#### #27 — @bagder ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 1318
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335746500
- **Posted:** 2023-09-25T11:19:59Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
      CURLcode result;
```

We try to use the variable name `result` for the generic local variable that holds return code from functions returning `CURLcode`.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -969,6 +1313,20 @@ CURLcode Curl_doh_is_resolved(struct Curl_easy *data,
     } /* address processing done */
 
     /* Now process any build-specific attributes retrieved from DNS */
+#ifdef USE_HTTPSRR
+    if(de.numhttps_rrs > 0 && result == CURLE_OK && *dnsp) {
+      int rv;
```

</details>

---
#### #28 — @bagder ★ High-Quality

- **File:** `docs/libcurl/curl_easy_setopt.3`
- **Line:** 721
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341521867
- **Posted:** 2023-09-29T15:37:54Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
.IP CURLOPT_ECH_OPTIONS
```

Simply because we have several other options already in the same style and they are named _*OPTIONS. Like `CURLOPT_SSL_OPTIONS`, `CURLOPT_MIME_OPTIONS` and `CURLOPT_WS_OPTIONS`.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -717,6 +717,16 @@ if(curl) {
   curl_easy_cleanup(curl);
 }
 .fi
+.SH ENCRYPTED CLIENT HELLO OPTIONS
+.IP CURLOPT_ECH_STATUS
```

</details>

---
#### #29 — @davidben ★ High-Quality

- **File:** `include/curl/curl.h`
- **Line:** 644
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1564083791
- **Posted:** 2024-04-13T15:04:35Z

<details open>
<summary><b>Original (English)</b></summary>

"Required" was named that way because failure to decrypt in ECH isn't immediately fatal to the protocol. You just handshake with ClientHelloOuter instead. That's what allows ECH GREASE to work. Of course, the client has an opinion as to which of ClientHelloOuter or ClientHelloInner it wants, but the server doesn't know that. So the intended read of the alert was "hey, you (server) didn't decrypt ECH and I (client) required it to accept this connection".

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -640,6 +640,9 @@ typedef enum {
   CURLE_PROXY,                   /* 97 - proxy handshake error */
   CURLE_SSL_CLIENTCERT,          /* 98 - client-side certificate required */
   CURLE_UNRECOVERABLE_POLL,      /* 99 - poll/select returned fatal error */
+#ifdef USE_ECH
+  CURLE_ECH_REQUIRED      ,      /* 100 - ECH tried but failed */
```

</details>


### ⚡ Performance

*2 comments*

---
#### #30 — @bagder ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 1115
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368181148
- **Posted:** 2023-10-23T06:28:46Z

<details open>
<summary><b>Original (English)</b></summary>

Can I propose that the above loop and decode is done into a dynbuf instead of this custom calloc + memcpy logic? dynbufs generally make it harder to mess up the memory fiddling.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
```

</details>

---
#### #31 — @bagder ★ High-Quality

- **File:** `lib/hostip.h`
- **Line:** 91
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561213101
- **Posted:** 2024-04-11T15:21:50Z

<details open>
<summary><b>Original (English)</b></summary>

The recommendation is to put struct fields in (roughly) size order. Biggest on top. This makes the struct end up with the least amount of holes in memory.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -58,8 +62,32 @@ struct connectdata;
  */
 struct Curl_hash *Curl_global_host_cache_init(void);
 
+#ifdef USE_HTTPSRR
+
+#define CURL_MAXLEN_host_name 253
+
+struct Curl_https_rrinfo {
+  size_t len; /* raw encoded length */
+  unsigned char *val; /* raw encoded octets */
+  /* fields from HTTPS RR */
+  uint16_t priority;
+  char *target;
+  char *alpns;
+  bool no_def_alpn;
+  unsigned char *ipv4hints;
+  size_t ipv4hints_len;
+  unsigned char *echconfiglist;
+  size_t echconfiglist_len;
+  unsigned char *ipv6hints;
+  size_t ipv6hints_len;
```

</details>


### 🏗️ Design

*2 comments*

---
#### #32 — @sftcd ★ High-Quality

- **File:** `lib/doh.h`
- **Line:** 131
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336502716
- **Posted:** 2023-09-26T00:28:09Z

<details open>
<summary><b>Original (English)</b></summary>

16  bits max as per [this](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https#section-2.2) - I changed to ``uint16_t`` for the struct.

Is the concern to make the array of those structs smaller? If so, then the above is probably an ok change though those values get mapped to ``size_t`` in some API calls, which I'm guessing is ok?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -97,12 +105,44 @@ struct dohaddr {
   } ip;
 };
 
+#ifdef USE_HTTPSRR
+
+/*
+ * These are the code points for DNS wire format SvcParams as
+ * per draft-ietf-dnsop-svcb-https
+ * Not all are supported now, and even those that are may need
+ * more work in future to fully support the spec.
+ */
+#define HTTPS_RR_CODE_ALPN            0x01
+#define HTTPS_RR_CODE_NO_DEF_ALPN     0x02
+#define HTTPS_RR_CODE_PORT            0x03
+#define HTTPS_RR_CODE_IPV4            0x04
+#define HTTPS_RR_CODE_ECH             0x05
+#define HTTPS_RR_CODE_IPV6            0x06
+
+/*
+ * These may need escaping when found within an alpn string
+ * value.
+ */
+#define COMMA_CHAR                    ','
+#define BACKSLASH_CHAR                '\\'
+
+struct dohhttps_rr {
+  size_t len; /* raw encoded length */
```

</details>

---
#### #33 — @bagder ★ High-Quality

- **File:** `CMakeLists.txt`
- **Line:** 40
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561165736
- **Posted:** 2024-04-11T14:53:03Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
#   HAVE_ECH: ECH API checks for OpenSSL, boringssl or wolfSSL
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -37,6 +37,7 @@
 #   HAVE_GNUTLS_SRP: `gnutls_srp_verifier` present in GnuTLS
 #   HAVE_SSL_CTX_SET_QUIC_METHOD: `SSL_CTX_set_quic_method` present in OpenSSL/wolfSSL
 #   HAVE_QUICHE_CONN_SET_QLOG_FD: `quiche_conn_set_qlog_fd` present in QUICHE
+#   HAVE_ECH: ECH API checks for OpenSSL, boriingssl or wolfSSL
```

</details>


### 🧪 Testing

*2 comments*

---
#### #34 — @sftcd ★ High-Quality

- **File:** `docs/libcurl/opts/CURLOPT_ECH.md`
- **Line:** 42
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1562578266
- **Posted:** 2024-04-12T13:45:41Z

<details open>
<summary><b>Original (English)</b></summary>

Yeah, that's probably phrased too much like the related command line argument text. I'll take a look at making it better, and maybe make a test.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,72 @@
+---
+c: Copyright (C) Daniel Stenberg, <daniel.se>, et al.
+SPDX-License-Identifier: curl
+Title: CURLOPT_ECH
+Section: 3
+Source: libcurl
+See-also:
+  - CURLOPT_DOH_URL (3)
+Protocol:
+  - HTTPS
+---
+
+# NAME
+
+CURLOPT_ECH - configuration for Encrypted Client Hello
+
+# SYNOPSIS
+
+~~~c
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+~~~
+
+# DESCRIPTION
+
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
```

</details>

---
#### #35 — @sftcd ★ High-Quality

- **File:** `docs/libcurl/opts/CURLOPT_ECH.md`
- **Line:** 68
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1562968524
- **Posted:** 2024-04-12T18:02:46Z

<details open>
<summary><b>Original (English)</b></summary>

Well, that timing's not too bad - after the 29th I'll be marking a lot of exam scripts so between now and then is a good time to try get it over the line:-)

I plan to try address all these comments and re-do all the tests (with boring/wolf etc) next few days so whether this makes it will likely depend on whether your or others' reviews find problems mostly.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,72 @@
+---
+c: Copyright (C) Daniel Stenberg, <daniel.se>, et al.
+SPDX-License-Identifier: curl
+Title: CURLOPT_ECH
+Section: 3
+Source: libcurl
+See-also:
+  - CURLOPT_DOH_URL (3)
+Protocol:
+  - HTTPS
+---
+
+# NAME
+
+CURLOPT_ECH - configuration for Encrypted Client Hello
+
+# SYNOPSIS
+
+~~~c
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+~~~
+
+# DESCRIPTION
+
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
+
+## false
+Turns off ECH.
+## grease
+Instructs client to emit a GREASE ECH extension.
+(The connection fails if ECH is attempted but fails.)
+## true
+Instructs client to attempt ECH, if possible, but to not fail if attempting ECH is not possible.
+## hard
+Instructs client to attempt ECH and fail if if attempting ECH is not possible.
+## ecl:\<base64-value\>
+If the string starts with "ecl:" then the remainder of the string should be a base64-encoded
+ECHConfigList that is used for ECH rather than attempting to download such a value from
+the DNS.
+## pn:\<name\>
+If the string starts with "pn:" then the remainder of the string should be a DNS/hostname
+that is used to over-ride the public_name field of the ECHConfigList that is used
+for ECH.
+
+# DEFAULT
+
+NULL, meaning ECH is disabled.
+
+# EXAMPLE
+
+~~~c
+CURL *curl = curl_easy_init();
+
+const char *config ="ecl:AED+DQA87wAgACB/RuzUCsW3uBbSFI7mzD63TUXpI8sGDTnFTbFCDpa+CAAEAAEAAQANY292ZXIuZGVmby5pZQAA";
+if(curl) {
+  curl_easy_setopt(curl, CURLOPT_ECH, config);
+  curl_easy_perform(curl);
+}
+~~~
+
+
+# AVAILABILITY
+
+Added in 8.6.0
```

</details>


### 📝 Documentation

*4 comments*

---
#### #36 — @bagder ★ High-Quality

- **Review URL:** https://github.com/curl/curl/pull/11922#pullrequestreview-1691770966
- **Posted:** 2023-10-23T06:43:32Z

<details open>
<summary><b>Original (English)</b></summary>

A bunch of comments of mine. Most of them are plain *opinions* so do take them as proposals, not strict requirements.

</details>

---
#### #37 — @bagder

- **Review URL:** https://github.com/curl/curl/pull/11922#pullrequestreview-1994435450
- **Posted:** 2024-04-11T15:28:14Z

<details open>
<summary><b>Original (English)</b></summary>

Nice work! Here is a first set of comments, questions and feedback!

</details>

---
#### #38 — @bagder ★ High-Quality

- **File:** `lib/setopt.c`
- **Line:** 3162
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561221366
- **Posted:** 2024-04-11T15:27:47Z

<details open>
<summary><b>Original (English)</b></summary>

The documentation defines these as lowercase and it says nothing about them being case insensitive. I think sticking to case sensitivity is fine and thern you can use plain `strcmp` here.

Why the `plen == 5` check first?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -3141,6 +3141,49 @@ CURLcode Curl_vsetopt(struct Curl_easy *data, CURLoption option, va_list param)
     data->set.ws_raw_mode = raw;
     break;
   }
+#endif
+#ifdef USE_ECH
+  case CURLOPT_ECH: {
+    size_t plen = 0;
+
+    argptr = va_arg(param, char *);
+    if(!argptr) {
+      data->set.tls_ech = CURLECH_DISABLE;
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      return result;
+    }
+    plen = strlen(argptr);
+    if(plen > CURL_MAX_INPUT_LENGTH) {
+      data->set.tls_ech = CURLECH_DISABLE;
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      return result;
+    }
+    /* set tls_ech flag value, preserving CLA_CFG bit */
+    if(plen == 5 && strcasecompare(argptr, "FALSE"))
```

</details>

---
#### #39 — @sftcd ★ High-Quality

- **File:** `lib/hostip.h`
- **Line:** 91
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1563097710
- **Posted:** 2024-04-12T19:39:29Z

<details open>
<summary><b>Original (English)</b></summary>

Not sure I'm following the comment tbh. 

Currently, the fields are the mandatory ones, then the optional ones in the order of their IANA codepoints. I've added a comment to that effect that may be a good enough reason to keep the ordering. (Might make debugging a teeny tiny bit easier maybe.)

But, happy to re-order if that makes sense, though in that case, could do with a better hint as to what order. (Do you consider a ``size_t`` bigger or smaller than an ``unsigned char *`` ?)

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -58,8 +62,32 @@ struct connectdata;
  */
 struct Curl_hash *Curl_global_host_cache_init(void);
 
+#ifdef USE_HTTPSRR
+
+#define CURL_MAXLEN_host_name 253
+
+struct Curl_https_rrinfo {
+  size_t len; /* raw encoded length */
+  unsigned char *val; /* raw encoded octets */
+  /* fields from HTTPS RR */
+  uint16_t priority;
+  char *target;
+  char *alpns;
+  bool no_def_alpn;
+  unsigned char *ipv4hints;
+  size_t ipv4hints_len;
+  unsigned char *echconfiglist;
+  size_t echconfiglist_len;
+  unsigned char *ipv6hints;
+  size_t ipv6hints_len;
```

</details>


### 💬 Other

*117 comments*

---
#### #40 — @bagder ★ High-Quality

- **File:** `include/curl/curl.h`
- **Line:** 2221
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335723713
- **Posted:** 2023-09-25T10:55:39Z

<details open>
<summary><b>Original (English)</b></summary>

These two could be combined into a single option quite easily and comfortable with a bitmask, right?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -2210,6 +2214,18 @@ typedef enum {
   /* set a specific client IP for HAProxy PROXY protocol header? */
   CURLOPT(CURLOPT_HAPROXY_CLIENT_IP, CURLOPTTYPE_STRINGPOINT, 323),
 
+  /* ECH status: 1L to enable, 0L otherwise */
+  CURLOPT(CURLOPT_ECH_STATUS, CURLOPTTYPE_LONG, 324),
+
+  /* ECH hard status: 1L to enable, 0L otherwise */
+  CURLOPT(CURLOPT_ECH_HARD_STATUS, CURLOPTTYPE_LONG, 327),
```

</details>

---
#### #41 — @bagder ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 203
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335728472
- **Posted:** 2023-09-25T11:00:44Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
    *ptr++ = BIN2HEXDIGIT(buf[j] >> 4);
    *ptr++ = BIN2HEXDIGIT(buf[j] & 0x0f);
```

Personally I find that better showing that we are rotating and masking out bits.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -182,6 +186,33 @@ doh_write_cb(const void *contents, size_t size, size_t nmemb, void *userp)
   return realsize;
 }
 
+#ifdef USE_HTTPSRR
+static void local_print_buf(struct Curl_easy *data,
+                            unsigned char *buf, size_t len)
+{
+  size_t j;
+  char string_buffer[2048], *ptr;
+
+  ptr = string_buffer;
+  if(len > 1000) {
+    infof(data, "\t:buffer too long %ld", len);
+    return;
+  }
+  for(j = 0; j < len; j ++) {
+    *ptr++ = BIN2HEXDIGIT(buf[j] / 16);
+    *ptr++ = BIN2HEXDIGIT(buf[j] % 16);
```

</details>

---
#### #42 — @bagder

- **File:** `lib/doh.c`
- **Line:** 204
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335730503
- **Posted:** 2023-09-25T11:02:57Z

<details open>
<summary><b>Original (English)</b></summary>

Can this even happen since you already check `len` before this loop starts?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -182,6 +186,33 @@ doh_write_cb(const void *contents, size_t size, size_t nmemb, void *userp)
   return realsize;
 }
 
+#ifdef USE_HTTPSRR
+static void local_print_buf(struct Curl_easy *data,
+                            unsigned char *buf, size_t len)
+{
+  size_t j;
+  char string_buffer[2048], *ptr;
+
+  ptr = string_buffer;
+  if(len > 1000) {
+    infof(data, "\t:buffer too long %ld", len);
+    return;
+  }
+  for(j = 0; j < len; j ++) {
+    *ptr++ = BIN2HEXDIGIT(buf[j] / 16);
+    *ptr++ = BIN2HEXDIGIT(buf[j] % 16);
+    if((ptr - string_buffer) > 2000) {
```

</details>

---
#### #43 — @bagder

- **File:** `lib/doh.c`
- **Line:** 1272
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335743978
- **Posted:** 2023-09-25T11:17:27Z

<details open>
<summary><b>Original (English)</b></summary>

?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -923,9 +1267,9 @@ CURLcode Curl_doh_is_resolved(struct Curl_easy *data,
       if(!p->dnstype)
         continue;
       rc[slot] = doh_decode(Curl_dyn_uptr(&p->serverdoh),
-                            Curl_dyn_len(&p->serverdoh),
-                            p->dnstype,
-                            &de);
+                              Curl_dyn_len(&p->serverdoh),
+                              p->dnstype,
+                              &de);
```

</details>

---
#### #44 — @bagder

- **File:** `lib/doh.c`
- **Line:** 1113
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335744799
- **Posted:** 2023-09-25T11:18:18Z

<details open>
<summary><b>Original (English)</b></summary>

Return `CURLcode` here?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -888,8 +996,238 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
+}
+
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static int local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                   char **dnsname)
+{
+    unsigned char *cp = NULL;
+    size_t rem = 0;
+    char *thename = NULL, *tp = NULL;
+    unsigned char clen = 0; /* chunk len */
+
+    if(!buf || !remaining || !dnsname)
+      return CURLE_OUT_OF_MEMORY;
+    rem = *remaining;
+    thename = calloc(1, CURL_MAXLEN_host_name);
+    if(!thename)
+      return CURLE_OUT_OF_MEMORY;
+    cp = *buf;
+    tp = thename;
+    clen = *cp++;
+    if(clen == 0) {
+      /* special case - return "." as name */
+      thename[0] = '.';
+      thename[1] = 0x00;
+    }
+    while(clen) {
+      if(clen > rem) {
+        free(thename);
+          return CURLE_OUT_OF_MEMORY;
+      }
+      if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+        free(thename);
+        return CURLE_OUT_OF_MEMORY;
+      }
+      memcpy(tp, cp, clen);
+      tp += clen;
+      *tp++ = '.';
+      cp += clen;
+      rem -= (clen + 1);
+      clen = *cp++;
+    }
+    *buf = cp;
+    *remaining = rem - 1;
+    *dnsname = thename;
+    return CURLE_OK;
+}
+
+static int local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                   char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we migth see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
 }
 
+static int Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
```

</details>

---
#### #45 — @bagder

- **File:** `lib/doh.c`
- **Line:** 1065
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335745175
- **Posted:** 2023-09-25T11:18:41Z

<details open>
<summary><b>Original (English)</b></summary>

Return `CURLcode` ?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -888,8 +996,238 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
+}
+
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static int local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                   char **dnsname)
+{
+    unsigned char *cp = NULL;
+    size_t rem = 0;
+    char *thename = NULL, *tp = NULL;
+    unsigned char clen = 0; /* chunk len */
+
+    if(!buf || !remaining || !dnsname)
+      return CURLE_OUT_OF_MEMORY;
+    rem = *remaining;
+    thename = calloc(1, CURL_MAXLEN_host_name);
+    if(!thename)
+      return CURLE_OUT_OF_MEMORY;
+    cp = *buf;
+    tp = thename;
+    clen = *cp++;
+    if(clen == 0) {
+      /* special case - return "." as name */
+      thename[0] = '.';
+      thename[1] = 0x00;
+    }
+    while(clen) {
+      if(clen > rem) {
+        free(thename);
+          return CURLE_OUT_OF_MEMORY;
+      }
+      if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+        free(thename);
+        return CURLE_OUT_OF_MEMORY;
+      }
+      memcpy(tp, cp, clen);
+      tp += clen;
+      *tp++ = '.';
+      cp += clen;
+      rem -= (clen + 1);
+      clen = *cp++;
+    }
+    *buf = cp;
+    *remaining = rem - 1;
+    *dnsname = thename;
+    return CURLE_OK;
+}
+
+static int local_decode_rdata_alpn(unsigned char *rrval, size_t len,
```

</details>

---
#### #46 — @bagder

- **File:** `lib/doh.c`
- **Line:** 1021
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335745509
- **Posted:** 2023-09-25T11:19:02Z

<details open>
<summary><b>Original (English)</b></summary>

Return `CURLcode` ?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -888,8 +996,238 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
+}
+
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static int local_decode_rdata_name(unsigned char **buf, size_t *remaining,
```

</details>

---
#### #47 — @bagder ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 1321
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335747188
- **Posted:** 2023-09-25T11:20:45Z

<details open>
<summary><b>Original (English)</b></summary>

We typically check for errors without comparing and just do it if `result` is non-zero:

```suggestion
      if(result) {
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -969,6 +1313,20 @@ CURLcode Curl_doh_is_resolved(struct Curl_easy *data,
     } /* address processing done */
 
     /* Now process any build-specific attributes retrieved from DNS */
+#ifdef USE_HTTPSRR
+    if(de.numhttps_rrs > 0 && result == CURLE_OK && *dnsp) {
+      int rv;
+      struct Curl_https_rrinfo *hrr = NULL;
+      rv = Curl_doh_decode_httpsrr(de.https_rrs->val, de.https_rrs->len, &hrr);
+      if(rv != CURLE_OK) {
```

</details>

---
#### #48 — @bagder ★ High-Quality

- **File:** `lib/doh.h`
- **Line:** 131
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1335748038
- **Posted:** 2023-09-25T11:21:47Z

<details open>
<summary><b>Original (English)</b></summary>

What is the maximum length of these RR fields? Maybe we can save a few bytes by using something smaller than `size_t` ?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -97,12 +105,44 @@ struct dohaddr {
   } ip;
 };
 
+#ifdef USE_HTTPSRR
+
+/*
+ * These are the code points for DNS wire format SvcParams as
+ * per draft-ietf-dnsop-svcb-https
+ * Not all are supported now, and even those that are may need
+ * more work in future to fully support the spec.
+ */
+#define HTTPS_RR_CODE_ALPN            0x01
+#define HTTPS_RR_CODE_NO_DEF_ALPN     0x02
+#define HTTPS_RR_CODE_PORT            0x03
+#define HTTPS_RR_CODE_IPV4            0x04
+#define HTTPS_RR_CODE_ECH             0x05
+#define HTTPS_RR_CODE_IPV6            0x06
+
+/*
+ * These may need escaping when found within an alpn string
+ * value.
+ */
+#define COMMA_CHAR                    ','
+#define BACKSLASH_CHAR                '\\'
+
+struct dohhttps_rr {
+  size_t len; /* raw encoded length */
```

</details>

---
#### #49 — @sftcd

- **File:** `include/curl/curl.h`
- **Line:** 2221
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336417996
- **Posted:** 2023-09-25T21:45:26Z

<details open>
<summary><b>Original (English)</b></summary>

sure, if that's how it's preferred happy to do it

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -2210,6 +2214,18 @@ typedef enum {
   /* set a specific client IP for HAProxy PROXY protocol header? */
   CURLOPT(CURLOPT_HAPROXY_CLIENT_IP, CURLOPTTYPE_STRINGPOINT, 323),
 
+  /* ECH status: 1L to enable, 0L otherwise */
+  CURLOPT(CURLOPT_ECH_STATUS, CURLOPTTYPE_LONG, 324),
+
+  /* ECH hard status: 1L to enable, 0L otherwise */
+  CURLOPT(CURLOPT_ECH_HARD_STATUS, CURLOPTTYPE_LONG, 327),
```

</details>

---
#### #50 — @sftcd

- **File:** `include/curl/curl.h`
- **Line:** 3082
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336420374
- **Posted:** 2023-09-25T21:48:55Z

<details open>
<summary><b>Original (English)</b></summary>

ack, will look into ``feature_names``

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -3063,7 +3079,7 @@ struct curl_version_info_data {
   const char *version;      /* LIBCURL_VERSION */
   unsigned int version_num; /* LIBCURL_VERSION_NUM */
   const char *host;         /* OS/host/cpu/machine when configured */
-  int features;             /* bitmask, see defines below */
+  long features;             /* bitmask, see defines below */
```

</details>

---
#### #51 — @sftcd ★ High-Quality

- **File:** `lib/connect.c`
- **Line:** 701
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336420880
- **Posted:** 2023-09-25T21:49:42Z

<details open>
<summary><b>Original (English)</b></summary>

It just removed a compile warning for me. Now that I know better what warning's are what, happy to revert;-)

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -693,7 +693,12 @@ static CURLcode is_connected(struct Curl_cfilter *cf,
   for(i = 0; i < sizeof(ctx->baller)/sizeof(ctx->baller[0]); i++) {
     struct eyeballer *baller = ctx->baller[i];
     CURL_TRC_CF(data, cf, "%s assess started=%d, result=%d",
+#ifdef USE_HTTPSRR
+                /* not an HTTPS RR issue but may as well fix */
+                baller?baller->name:"NULL",
+#else
                 baller?baller->name:NULL,
+#endif
```

</details>

---
#### #52 — @sftcd

- **File:** `include/curl/curl.h`
- **Line:** 2221
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336468836
- **Posted:** 2023-09-25T23:15:17Z

<details open>
<summary><b>Original (English)</b></summary>

think that's done, will be in next push

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -2210,6 +2214,18 @@ typedef enum {
   /* set a specific client IP for HAProxy PROXY protocol header? */
   CURLOPT(CURLOPT_HAPROXY_CLIENT_IP, CURLOPTTYPE_STRINGPOINT, 323),
 
+  /* ECH status: 1L to enable, 0L otherwise */
+  CURLOPT(CURLOPT_ECH_STATUS, CURLOPTTYPE_LONG, 324),
+
+  /* ECH hard status: 1L to enable, 0L otherwise */
+  CURLOPT(CURLOPT_ECH_HARD_STATUS, CURLOPTTYPE_LONG, 327),
```

</details>

---
#### #53 — @sftcd ★ High-Quality

- **File:** `include/curl/curl.h`
- **Line:** 3082
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336469371
- **Posted:** 2023-09-25T23:16:26Z

<details open>
<summary><b>Original (English)</b></summary>

I did that (I thnik) but get a warning about (1<<31) being too big, though things work ok. I guess I'm wondering if it's worthwhile have ECH as a "feature" like that anyway.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -3063,7 +3079,7 @@ struct curl_version_info_data {
   const char *version;      /* LIBCURL_VERSION */
   unsigned int version_num; /* LIBCURL_VERSION_NUM */
   const char *host;         /* OS/host/cpu/machine when configured */
-  int features;             /* bitmask, see defines below */
+  long features;             /* bitmask, see defines below */
```

</details>

---
#### #54 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 203
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336470380
- **Posted:** 2023-09-25T23:18:10Z

<details open>
<summary><b>Original (English)</b></summary>

sure, did that

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -182,6 +186,33 @@ doh_write_cb(const void *contents, size_t size, size_t nmemb, void *userp)
   return realsize;
 }
 
+#ifdef USE_HTTPSRR
+static void local_print_buf(struct Curl_easy *data,
+                            unsigned char *buf, size_t len)
+{
+  size_t j;
+  char string_buffer[2048], *ptr;
+
+  ptr = string_buffer;
+  if(len > 1000) {
+    infof(data, "\t:buffer too long %ld", len);
+    return;
+  }
+  for(j = 0; j < len; j ++) {
+    *ptr++ = BIN2HEXDIGIT(buf[j] / 16);
+    *ptr++ = BIN2HEXDIGIT(buf[j] % 16);
```

</details>

---
#### #55 — @sftcd ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 204
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336474280
- **Posted:** 2023-09-25T23:26:27Z

<details open>
<summary><b>Original (English)</b></summary>

yep, could be cleaned up, but is there an existing function to use instead of adding a new ``local_print_buf()`` ? If so, I'd use that and get rid of this entirely.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -182,6 +186,33 @@ doh_write_cb(const void *contents, size_t size, size_t nmemb, void *userp)
   return realsize;
 }
 
+#ifdef USE_HTTPSRR
+static void local_print_buf(struct Curl_easy *data,
+                            unsigned char *buf, size_t len)
+{
+  size_t j;
+  char string_buffer[2048], *ptr;
+
+  ptr = string_buffer;
+  if(len > 1000) {
+    infof(data, "\t:buffer too long %ld", len);
+    return;
+  }
+  for(j = 0; j < len; j ++) {
+    *ptr++ = BIN2HEXDIGIT(buf[j] / 16);
+    *ptr++ = BIN2HEXDIGIT(buf[j] % 16);
+    if((ptr - string_buffer) > 2000) {
```

</details>

---
#### #56 — @sftcd ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 198
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336475941
- **Posted:** 2023-09-25T23:30:05Z

<details open>
<summary><b>Original (English)</b></summary>

was helpful for me debugging to see the RR and ECHConfig values, but got rid of the tab and see above also

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -182,6 +186,33 @@ doh_write_cb(const void *contents, size_t size, size_t nmemb, void *userp)
   return realsize;
 }
 
+#ifdef USE_HTTPSRR
+static void local_print_buf(struct Curl_easy *data,
+                            unsigned char *buf, size_t len)
+{
+  size_t j;
+  char string_buffer[2048], *ptr;
+
+  ptr = string_buffer;
+  if(len > 1000) {
+    infof(data, "\t:buffer too long %ld", len);
```

</details>

---
#### #57 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 211
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336476027
- **Posted:** 2023-09-25T23:30:18Z

<details open>
<summary><b>Original (English)</b></summary>

ack

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -182,6 +186,33 @@ doh_write_cb(const void *contents, size_t size, size_t nmemb, void *userp)
   return realsize;
 }
 
+#ifdef USE_HTTPSRR
+static void local_print_buf(struct Curl_easy *data,
+                            unsigned char *buf, size_t len)
+{
+  size_t j;
+  char string_buffer[2048], *ptr;
+
+  ptr = string_buffer;
+  if(len > 1000) {
+    infof(data, "\t:buffer too long %ld", len);
+    return;
+  }
+  for(j = 0; j < len; j ++) {
+    *ptr++ = BIN2HEXDIGIT(buf[j] / 16);
+    *ptr++ = BIN2HEXDIGIT(buf[j] % 16);
+    if((ptr - string_buffer) > 2000) {
+      *ptr = '\0';
+      infof(data, "\t%s - truncated", string_buffer);
+      return;
+    }
+  }
+  *ptr = '\0';
+  infof(data, "\t%s", string_buffer);
```

</details>

---
#### #58 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 197
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336487738
- **Posted:** 2023-09-25T23:54:51Z

<details open>
<summary><b>Original (English)</b></summary>

fair point, did that

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -182,6 +186,33 @@ doh_write_cb(const void *contents, size_t size, size_t nmemb, void *userp)
   return realsize;
 }
 
+#ifdef USE_HTTPSRR
+static void local_print_buf(struct Curl_easy *data,
+                            unsigned char *buf, size_t len)
```

</details>

---
#### #59 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 457
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336490898
- **Posted:** 2023-09-26T00:01:49Z

<details open>
<summary><b>Original (English)</b></summary>

did that, thanks

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -407,6 +441,29 @@ struct Curl_addrinfo *Curl_doh(struct Curl_easy *data,
     dohp->pending++;
   }
 #endif
+
+#ifdef USE_HTTPSRR
+  if(port == 443) {
+    qname = strdup(hostname);
+  }
+  else {
+   /* the 16 is the most we get with a 5-digit port */
+   size_t qnamelen = strlen(hostname) + 16;
+
+    qname = (char *)calloc(1, qnamelen);
+    if(!qname)
+      goto error;
+    curl_msnprintf(qname, qnamelen, "_%d._https.%s",
+                     port % 0xffff, hostname);
```

</details>

---
#### #60 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1024
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336491492
- **Posted:** 2023-09-26T00:03:16Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -888,8 +996,238 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
+}
+
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static int local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                   char **dnsname)
+{
+    unsigned char *cp = NULL;
```

</details>

---
#### #61 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1272
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336491826
- **Posted:** 2023-09-26T00:04:02Z

<details open>
<summary><b>Original (English)</b></summary>

fixed

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -923,9 +1267,9 @@ CURLcode Curl_doh_is_resolved(struct Curl_easy *data,
       if(!p->dnstype)
         continue;
       rc[slot] = doh_decode(Curl_dyn_uptr(&p->serverdoh),
-                            Curl_dyn_len(&p->serverdoh),
-                            p->dnstype,
-                            &de);
+                              Curl_dyn_len(&p->serverdoh),
+                              p->dnstype,
+                              &de);
```

</details>

---
#### #62 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1113
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336492649
- **Posted:** 2023-09-26T00:05:44Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -888,8 +996,238 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
+}
+
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static int local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                   char **dnsname)
+{
+    unsigned char *cp = NULL;
+    size_t rem = 0;
+    char *thename = NULL, *tp = NULL;
+    unsigned char clen = 0; /* chunk len */
+
+    if(!buf || !remaining || !dnsname)
+      return CURLE_OUT_OF_MEMORY;
+    rem = *remaining;
+    thename = calloc(1, CURL_MAXLEN_host_name);
+    if(!thename)
+      return CURLE_OUT_OF_MEMORY;
+    cp = *buf;
+    tp = thename;
+    clen = *cp++;
+    if(clen == 0) {
+      /* special case - return "." as name */
+      thename[0] = '.';
+      thename[1] = 0x00;
+    }
+    while(clen) {
+      if(clen > rem) {
+        free(thename);
+          return CURLE_OUT_OF_MEMORY;
+      }
+      if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+        free(thename);
+        return CURLE_OUT_OF_MEMORY;
+      }
+      memcpy(tp, cp, clen);
+      tp += clen;
+      *tp++ = '.';
+      cp += clen;
+      rem -= (clen + 1);
+      clen = *cp++;
+    }
+    *buf = cp;
+    *remaining = rem - 1;
+    *dnsname = thename;
+    return CURLE_OK;
+}
+
+static int local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                   char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we migth see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
 }
 
+static int Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
```

</details>

---
#### #63 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1065
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336493169
- **Posted:** 2023-09-26T00:06:58Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -888,8 +996,238 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
+}
+
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static int local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                   char **dnsname)
+{
+    unsigned char *cp = NULL;
+    size_t rem = 0;
+    char *thename = NULL, *tp = NULL;
+    unsigned char clen = 0; /* chunk len */
+
+    if(!buf || !remaining || !dnsname)
+      return CURLE_OUT_OF_MEMORY;
+    rem = *remaining;
+    thename = calloc(1, CURL_MAXLEN_host_name);
+    if(!thename)
+      return CURLE_OUT_OF_MEMORY;
+    cp = *buf;
+    tp = thename;
+    clen = *cp++;
+    if(clen == 0) {
+      /* special case - return "." as name */
+      thename[0] = '.';
+      thename[1] = 0x00;
+    }
+    while(clen) {
+      if(clen > rem) {
+        free(thename);
+          return CURLE_OUT_OF_MEMORY;
+      }
+      if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+        free(thename);
+        return CURLE_OUT_OF_MEMORY;
+      }
+      memcpy(tp, cp, clen);
+      tp += clen;
+      *tp++ = '.';
+      cp += clen;
+      rem -= (clen + 1);
+      clen = *cp++;
+    }
+    *buf = cp;
+    *remaining = rem - 1;
+    *dnsname = thename;
+    return CURLE_OK;
+}
+
+static int local_decode_rdata_alpn(unsigned char *rrval, size_t len,
```

</details>

---
#### #64 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1021
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336493331
- **Posted:** 2023-09-26T00:07:19Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -888,8 +996,238 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
+}
+
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static int local_decode_rdata_name(unsigned char **buf, size_t *remaining,
```

</details>

---
#### #65 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1318
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336494766
- **Posted:** 2023-09-26T00:10:35Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -969,6 +1313,20 @@ CURLcode Curl_doh_is_resolved(struct Curl_easy *data,
     } /* address processing done */
 
     /* Now process any build-specific attributes retrieved from DNS */
+#ifdef USE_HTTPSRR
+    if(de.numhttps_rrs > 0 && result == CURLE_OK && *dnsp) {
+      int rv;
```

</details>

---
#### #66 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1321
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336495051
- **Posted:** 2023-09-26T00:11:09Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -969,6 +1313,20 @@ CURLcode Curl_doh_is_resolved(struct Curl_easy *data,
     } /* address processing done */
 
     /* Now process any build-specific attributes retrieved from DNS */
+#ifdef USE_HTTPSRR
+    if(de.numhttps_rrs > 0 && result == CURLE_OK && *dnsp) {
+      int rv;
+      struct Curl_https_rrinfo *hrr = NULL;
+      rv = Curl_doh_decode_httpsrr(de.https_rrs->val, de.https_rrs->len, &hrr);
+      if(rv != CURLE_OK) {
```

</details>

---
#### #67 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1046
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336502874
- **Posted:** 2023-09-26T00:28:34Z

<details open>
<summary><b>Original (English)</b></summary>

yep, fixed.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -888,8 +996,238 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
+}
+
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static int local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                   char **dnsname)
+{
+    unsigned char *cp = NULL;
+    size_t rem = 0;
+    char *thename = NULL, *tp = NULL;
+    unsigned char clen = 0; /* chunk len */
+
+    if(!buf || !remaining || !dnsname)
+      return CURLE_OUT_OF_MEMORY;
+    rem = *remaining;
+    thename = calloc(1, CURL_MAXLEN_host_name);
+    if(!thename)
+      return CURLE_OUT_OF_MEMORY;
+    cp = *buf;
+    tp = thename;
+    clen = *cp++;
+    if(clen == 0) {
+      /* special case - return "." as name */
+      thename[0] = '.';
+      thename[1] = 0x00;
+    }
+    while(clen) {
+      if(clen > rem) {
+        free(thename);
+          return CURLE_OUT_OF_MEMORY;
```

</details>

---
#### #68 — @sftcd ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 1109
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1336504865
- **Posted:** 2023-09-26T00:33:16Z

<details open>
<summary><b>Original (English)</b></summary>

I think ``int remaining`` is maybe safer here - with some badly encoded ALPN values, ``remaining``  might go negative so not sure the typecasts are avoidable though doubtless the code could look nicer.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -888,8 +996,238 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
+}
+
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static int local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                   char **dnsname)
+{
+    unsigned char *cp = NULL;
+    size_t rem = 0;
+    char *thename = NULL, *tp = NULL;
+    unsigned char clen = 0; /* chunk len */
+
+    if(!buf || !remaining || !dnsname)
+      return CURLE_OUT_OF_MEMORY;
+    rem = *remaining;
+    thename = calloc(1, CURL_MAXLEN_host_name);
+    if(!thename)
+      return CURLE_OUT_OF_MEMORY;
+    cp = *buf;
+    tp = thename;
+    clen = *cp++;
+    if(clen == 0) {
+      /* special case - return "." as name */
+      thename[0] = '.';
+      thename[1] = 0x00;
+    }
+    while(clen) {
+      if(clen > rem) {
+        free(thename);
+          return CURLE_OUT_OF_MEMORY;
+      }
+      if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+        free(thename);
+        return CURLE_OUT_OF_MEMORY;
+      }
+      memcpy(tp, cp, clen);
+      tp += clen;
+      *tp++ = '.';
+      cp += clen;
+      rem -= (clen + 1);
+      clen = *cp++;
+    }
+    *buf = cp;
+    *remaining = rem - 1;
+    *dnsname = thename;
+    return CURLE_OK;
+}
+
+static int local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                   char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we migth see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
```

</details>

---
#### #69 — @sftcd ★ High-Quality

- **File:** `include/curl/curl.h`
- **Line:** 3082
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1337156931
- **Posted:** 2023-09-26T12:50:07Z

<details open>
<summary><b>Original (English)</b></summary>

Since that (1<<31) seems to make many of the CI builds unhappy, and since DoH and HTTPS RR support aren't listed as "features," I'll take that out for now. Can be added back if/when I figure out how to do it right:-)

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -3063,7 +3079,7 @@ struct curl_version_info_data {
   const char *version;      /* LIBCURL_VERSION */
   unsigned int version_num; /* LIBCURL_VERSION_NUM */
   const char *host;         /* OS/host/cpu/machine when configured */
-  int features;             /* bitmask, see defines below */
+  long features;             /* bitmask, see defines below */
```

</details>

---
#### #70 — @bagder

- **File:** `docs/cmdline-opts/echpublic.d`
- **Line:** 8
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341510852
- **Posted:** 2023-09-29T15:29:12Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
Example: --ech-public $PUBLIC_NAME $URL
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,16 @@
+c: Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+SPDX-License-Identifier: curl
+Long: echpublic
+Arg: <name>
+Help: TLS Encrypted Client Hello (ECH)
+Added: x.xx.x
+Category: tls ECH
+Example: --echpubli $PUBLIC_NAME $URL
```

</details>

---
#### #71 — @bagder ★ High-Quality

- **File:** `docs/cmdline-opts/echconfig.d`
- **Line:** 3
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341512238
- **Posted:** 2023-09-29T15:30:02Z

<details open>
<summary><b>Original (English)</b></summary>

Maybe use a dash after `ech` to make it a little easier on the eye and follow the `--ech-hard` style?

```suggestion
Long: ech-config
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,17 @@
+c: Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+SPDX-License-Identifier: curl
+Long: echconfig
```

</details>

---
#### #72 — @bagder

- **File:** `docs/cmdline-opts/ech.d`
- **Line:** 15
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341514186
- **Posted:** 2023-09-29T15:31:38Z

<details open>
<summary><b>Original (English)</b></summary>

It also requires DoH, right? Could be worth emphasizing here.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,15 @@
+c: Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+SPDX-License-Identifier: curl
+Long: ech
+Arg: <name>
+Help: TLS Encrypted Client Hello (ECH)
+Added: x.xx.x
+Category: tls ECH
+Example: --ech $URL
+See-also: echconfig echpublic ech-hard doh-url
+Multi: single
+---
+Enable Encrypted Client Hello (ECH) for use with the TLS session, if
+pssible, i.e. this is opportunistic.
+
+This option only works with TLS 1.3.
```

</details>

---
#### #73 — @bagder ★ High-Quality

- **File:** `docs/cmdline-opts/ech-hard.d`
- **Line:** 13
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341516977
- **Posted:** 2023-09-29T15:33:55Z

<details open>
<summary><b>Original (English)</b></summary>

Do you think it could be worth instead doing a `--ech [mode]` option that could support `soft` and `hard` ? That way you would only add one option instead of two.

Perhaps you could even add the `--ech-config` functionality into this option, but I haven't really thought this through.

Basically, it is worth considering what we can do to keep the number of command line options from exploding.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,15 @@
+c: Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+SPDX-License-Identifier: curl
+Long: ech-hard
+Arg: <name>
+Help: TLS Encrypted Client Hello (ECH)
+Added: x.xx.x
+Category: tls ECH
+Example: --ech-hard $URL
+See-also: echconfig echpublic ech doh-url
+Multi: single
+---
+Enable Encrypted Client Hello (ECH) for use with the TLS session, and
+fail if that's not pssible.
```

</details>

---
#### #74 — @bagder ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 204
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341557648
- **Posted:** 2023-09-29T16:05:29Z

<details open>
<summary><b>Original (English)</b></summary>

libcurl does not have any generic "hex encode" function, but I agree it would make sense. I'll make one in a separate PR! See  #11990

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -182,6 +186,33 @@ doh_write_cb(const void *contents, size_t size, size_t nmemb, void *userp)
   return realsize;
 }
 
+#ifdef USE_HTTPSRR
+static void local_print_buf(struct Curl_easy *data,
+                            unsigned char *buf, size_t len)
+{
+  size_t j;
+  char string_buffer[2048], *ptr;
+
+  ptr = string_buffer;
+  if(len > 1000) {
+    infof(data, "\t:buffer too long %ld", len);
+    return;
+  }
+  for(j = 0; j < len; j ++) {
+    *ptr++ = BIN2HEXDIGIT(buf[j] / 16);
+    *ptr++ = BIN2HEXDIGIT(buf[j] % 16);
+    if((ptr - string_buffer) > 2000) {
```

</details>

---
#### #75 — @sftcd

- **File:** `docs/libcurl/opts/CURLOPT_ECH_PUBLIC.3`
- **Line:** 61
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341739026
- **Posted:** 2023-09-29T19:45:11Z

<details open>
<summary><b>Original (English)</b></summary>

Done.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,61 @@
+.\" **************************************************************************
+.\" *                                  _   _ ____  _
+.\" *  Project                     ___| | | |  _ \| |
+.\" *                             / __| | | | |_) | |
+.\" *                            | (__| |_| |  _ <| |___
+.\" *                             \___|\___/|_| \_\_____|
+.\" *
+.\" * Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+.\" *
+.\" * This software is licensed as described in the file COPYING, which
+.\" * you should have received as part of this distribution. The terms
+.\" * are also available at https://curl.se/docs/copyright.html.
+.\" *
+.\" * You may opt to use, copy, modify, merge, publish, distribute and/or sell
+.\" * copies of the Software, and permit persons to whom the Software is
+.\" * furnished to do so, under the terms of the COPYING file.
+.\" *
+.\" * This software is distributed on an "AS IS" basis, WITHOUT WARRANTY OF ANY
+.\" * KIND, either express or implied.
+.\" *
+.\" * SPDX-License-Identifier: curl
+.\" *
+.\" **************************************************************************
+.\"
+.TH CURLOPT_ECH_PUBLIC 3 "26 Sep 2023" libcurl libcurl
+.SH NAME
+CURLOPT_ECH_STATUS \- override an ECH public_name
+.SH SYNOPSIS
+.nf
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH_CONFIG, char *public_name);
+.fi
+.SH DESCRIPTION
+Pass a string that provides an public_name.
+
+If ECH is attempted, this value will be used and will
+override any value retrieved from the DNS.
+
+This option only works in builds using OpenSSL.
+.SH DEFAULT
+NULL - there is no default public_name. If this option is not set, and ECH
+is to be attempted, libcurl uses DoH and attempts to find an ECHConfigList
+in an HTTPS RR, and will use the public_name found there.
+.SH PROTOCOLS
+HTTP, and requires TLSv1.3.
+.SH EXAMPLE
+.nf
+CURL *curl = curl_easy_init();
+if(curl) {
+  curl_easy_setopt(curl, CURLOPT_ECH_PUBLIC, "example.com");
+  curl_easy_perform(curl);
+}
+.fi
+.SH AVAILABILITY
+Added in 8.4.0
+.SH RETURN VALUE
+Returns CURLE_OK on success or CURLE_OUT_OF_MEMORY if there was insufficient
+heap space.
+.SH "SEE ALSO"
+.BR CURLOPT_ECH_CONFIG "(3), " CURLOPT_ECH_STATUS "(3), "
```

</details>

---
#### #76 — @sftcd

- **File:** `docs/cmdline-opts/ech.d`
- **Line:** 15
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341744488
- **Posted:** 2023-09-29T19:53:37Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,15 @@
+c: Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+SPDX-License-Identifier: curl
+Long: ech
+Arg: <name>
+Help: TLS Encrypted Client Hello (ECH)
+Added: x.xx.x
+Category: tls ECH
+Example: --ech $URL
+See-also: echconfig echpublic ech-hard doh-url
+Multi: single
+---
+Enable Encrypted Client Hello (ECH) for use with the TLS session, if
+pssible, i.e. this is opportunistic.
+
+This option only works with TLS 1.3.
```

</details>

---
#### #77 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 470
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341749008
- **Posted:** 2023-09-29T20:00:23Z

<details open>
<summary><b>Original (English)</b></summary>

Done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -411,6 +448,35 @@ struct Curl_addrinfo *Curl_doh(struct Curl_easy *data,
       goto error;
     dohp->pending++;
   }
+#endif
+
+#ifdef USE_HTTPSRR
+  /*
+   * TODO: Figure out the conditions under which we want to make
+   * a request for an HTTPS RR when we are not doing ECH. For now,
+   * making this request breaks a bunch of DoH tests, e.g. test2100,
+   * where the addiitonal request doesn't match the pre-cooked data
+   * files, so there's a bit of work attached to making the request
+   * in a non-ECH use-case. For the present, we'll only make the
+   * request when ECH is enabled in the build and is being used for
+   * the curl operation.
+   */
+# ifdef USE_ECH
+  if(data->set.tls_enable_ech
+     || data->set.tls_enable_ech_hard) {
+    if(port == 443)
+      qname = strdup(hostname);
+    else
+      qname = aprintf("_%d._https.%s", port, hostname);
```

</details>

---
#### #78 — @sftcd

- **File:** `docs/libcurl/symbols-in-versions`
- **Line:** 343
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341749621
- **Posted:** 2023-09-29T20:01:16Z

<details open>
<summary><b>Original (English)</b></summary>

Done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -339,6 +339,8 @@ CURLE_URL_MALFORMAT_USER        7.1           7.17.0
 CURLE_USE_SSL_FAILED            7.17.0
 CURLE_WEIRD_SERVER_REPLY        7.51.0
 CURLE_WRITE_ERROR               7.1
+CURLECH_ENABLE                  8.4.0-DEV
+CURLECH_HARD                    8.4.0-DEV
```

</details>

---
#### #79 — @sftcd

- **File:** `docs/cmdline-opts/echpublic.d`
- **Line:** 8
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341887285
- **Posted:** 2023-09-30T03:12:41Z

<details open>
<summary><b>Original (English)</b></summary>

see latest commit

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,16 @@
+c: Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+SPDX-License-Identifier: curl
+Long: echpublic
+Arg: <name>
+Help: TLS Encrypted Client Hello (ECH)
+Added: x.xx.x
+Category: tls ECH
+Example: --echpubli $PUBLIC_NAME $URL
```

</details>

---
#### #80 — @sftcd

- **File:** `docs/cmdline-opts/echconfig.d`
- **Line:** 3
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341887290
- **Posted:** 2023-09-30T03:12:50Z

<details open>
<summary><b>Original (English)</b></summary>

see latest commit

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,17 @@
+c: Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+SPDX-License-Identifier: curl
+Long: echconfig
```

</details>

---
#### #81 — @sftcd

- **File:** `docs/cmdline-opts/ech-hard.d`
- **Line:** 13
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341887335
- **Posted:** 2023-09-30T03:13:11Z

<details open>
<summary><b>Original (English)</b></summary>

see latest commit (along these lines)

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,15 @@
+c: Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+SPDX-License-Identifier: curl
+Long: ech-hard
+Arg: <name>
+Help: TLS Encrypted Client Hello (ECH)
+Added: x.xx.x
+Category: tls ECH
+Example: --ech-hard $URL
+See-also: echconfig echpublic ech doh-url
+Multi: single
+---
+Enable Encrypted Client Hello (ECH) for use with the TLS session, and
+fail if that's not pssible.
```

</details>

---
#### #82 — @sftcd

- **File:** `docs/libcurl/curl_easy_setopt.3`
- **Line:** 721
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1341887350
- **Posted:** 2023-09-30T03:13:36Z

<details open>
<summary><b>Original (English)</b></summary>

ah, missed that one, might do it next time

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -717,6 +717,16 @@ if(curl) {
   curl_easy_cleanup(curl);
 }
 .fi
+.SH ENCRYPTED CLIENT HELLO OPTIONS
+.IP CURLOPT_ECH_STATUS
```

</details>

---
#### #83 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 204
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1342204396
- **Posted:** 2023-10-01T23:46:54Z

<details open>
<summary><b>Original (English)</b></summary>

Now making use of the #11990 function.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -182,6 +186,33 @@ doh_write_cb(const void *contents, size_t size, size_t nmemb, void *userp)
   return realsize;
 }
 
+#ifdef USE_HTTPSRR
+static void local_print_buf(struct Curl_easy *data,
+                            unsigned char *buf, size_t len)
+{
+  size_t j;
+  char string_buffer[2048], *ptr;
+
+  ptr = string_buffer;
+  if(len > 1000) {
+    infof(data, "\t:buffer too long %ld", len);
+    return;
+  }
+  for(j = 0; j < len; j ++) {
+    *ptr++ = BIN2HEXDIGIT(buf[j] / 16);
+    *ptr++ = BIN2HEXDIGIT(buf[j] % 16);
+    if((ptr - string_buffer) > 2000) {
```

</details>

---
#### #84 — @vszakats ★ High-Quality

- **File:** `configure.ac`
- **Line:** 4403
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1350860096
- **Posted:** 2023-10-09T22:17:15Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
      ECH_SUPPORT="ECH support available via boringssl with SSL_set1_ech_config_list"
```
Minor typo in the text output.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -4378,18 +4391,28 @@ if test "x$want_ech" != "xno"; then
   ECH_ENABLED=0
   ECH_SUPPORT=''
 
-  dnl OpenSSL with a chosen ECH function should be enough
-  dnl so more exhaustive checking seems unnecessary for now
+  dnl check for OpenSSL
   if test "x$OPENSSL_ENABLED" = "x1"; then
-    AC_CHECK_FUNCS(SSL_get_ech_status,
-      ECH_SUPPORT="ECH support available (OpenSSL with SSL_get_ech_status)"
+    AC_CHECK_FUNCS(SSL_ech_set1_echconfig,
+      ECH_SUPPORT="ECH support available via OpenSSL with SSL_ech_set1_echconfig"
+      ECH_ENABLED=1)
+  fi
+  dnl check for boringssl equivalent
+  if test "x$OPENSSL_ENABLED" = "x1"; then
+    AC_CHECK_FUNCS(SSL_set1_ech_config_list,
+      ECH_SUPPORT="ECH support available via boringssl with SSL_set1_ech_ech_config_list"
```

</details>

---
#### #85 — @sftcd

- **File:** `configure.ac`
- **Line:** 4403
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1352935219
- **Posted:** 2023-10-10T16:50:51Z

<details open>
<summary><b>Original (English)</b></summary>

thanks, fixed.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -4378,18 +4391,28 @@ if test "x$want_ech" != "xno"; then
   ECH_ENABLED=0
   ECH_SUPPORT=''
 
-  dnl OpenSSL with a chosen ECH function should be enough
-  dnl so more exhaustive checking seems unnecessary for now
+  dnl check for OpenSSL
   if test "x$OPENSSL_ENABLED" = "x1"; then
-    AC_CHECK_FUNCS(SSL_get_ech_status,
-      ECH_SUPPORT="ECH support available (OpenSSL with SSL_get_ech_status)"
+    AC_CHECK_FUNCS(SSL_ech_set1_echconfig,
+      ECH_SUPPORT="ECH support available via OpenSSL with SSL_ech_set1_echconfig"
+      ECH_ENABLED=1)
+  fi
+  dnl check for boringssl equivalent
+  if test "x$OPENSSL_ENABLED" = "x1"; then
+    AC_CHECK_FUNCS(SSL_set1_ech_config_list,
+      ECH_SUPPORT="ECH support available via boringssl with SSL_set1_ech_ech_config_list"
```

</details>

---
#### #86 — @bagder

- **File:** `docs/cmdline-opts/ech.d`
- **Line:** 35
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368169560
- **Posted:** 2023-10-23T06:12:13Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
DoH or providing an ECHConfigList on the command line.
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,35 @@
+c: Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+SPDX-License-Identifier: curl
+Long: ech
+Arg: <name>
+Help: TLS Encrypted Client Hello (ECH)
+Added: x.xx.x
+Category: tls ECH
+Example: --ech <config> $URL
+See-also: doh-url
+Multi: single
+---
+Configure Encrypted Client Hello (ECH) for use with the TLS session.
+
+Possible values for <config> are:
+
+- "false": do not attempt ECH
+
+- "grease": send a GREASE'd ECH extension
+
+- "true": attempt ECH if possible, but don't fail if not
+
+- "hard": attempt ECH and fail if that's not possible
+
+- "ecl:<b64val>": a base64 encoded ECHConfigList that will be used for ECH
+
+- "pn:<name>": a name to use to over-ride the public_name field of an
+   ECHConfigList
+
+When multiple ``--ech`` options are supplied then the most-recent
+value for true/false/hard/grease will be used, as will the most-recent
+``ecl:<b64string>`` value, and ``pn:<name>`` value, if either of
+those were provided.
+
+ECH only works with TLS 1.3 and also requires using
+DoH or else providing an ECHConfigList on the command line.
```

</details>

---
#### #87 — @bagder

- **File:** `docs/libcurl/opts/CURLOPT_ECH.3`
- **Line:** 27
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368170045
- **Posted:** 2023-10-23T06:13:03Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
CURLOPT_ECH \- configuration for Encrypted Client Hello
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,74 @@
+.\" **************************************************************************
+.\" *                                  _   _ ____  _
+.\" *  Project                     ___| | | |  _ \| |
+.\" *                             / __| | | | |_) | |
+.\" *                            | (__| |_| |  _ <| |___
+.\" *                             \___|\___/|_| \_\_____|
+.\" *
+.\" * Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+.\" *
+.\" * This software is licensed as described in the file COPYING, which
+.\" * you should have received as part of this distribution. The terms
+.\" * are also available at https://curl.se/docs/copyright.html.
+.\" *
+.\" * You may opt to use, copy, modify, merge, publish, distribute and/or sell
+.\" * copies of the Software, and permit persons to whom the Software is
+.\" * furnished to do so, under the terms of the COPYING file.
+.\" *
+.\" * This software is distributed on an "AS IS" basis, WITHOUT WARRANTY OF ANY
+.\" * KIND, either express or implied.
+.\" *
+.\" * SPDX-License-Identifier: curl
+.\" *
+.\" **************************************************************************
+.\"
+.TH CURLOPT_ECH 3 "30 Sep 2023" libcurl libcurl
+.SH NAME
+CURLOPT_ECH \- control configuration for Encrypted Client Hello
```

</details>

---
#### #88 — @bagder ★ High-Quality

- **File:** `docs/libcurl/opts/CURLOPT_ECH.3`
- **Line:** 48
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368170720
- **Posted:** 2023-10-23T06:14:12Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
ECHConfigList that is used for ECH rather than attempting to download such a value from
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,74 @@
+.\" **************************************************************************
+.\" *                                  _   _ ____  _
+.\" *  Project                     ___| | | |  _ \| |
+.\" *                             / __| | | | |_) | |
+.\" *                            | (__| |_| |  _ <| |___
+.\" *                             \___|\___/|_| \_\_____|
+.\" *
+.\" * Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+.\" *
+.\" * This software is licensed as described in the file COPYING, which
+.\" * you should have received as part of this distribution. The terms
+.\" * are also available at https://curl.se/docs/copyright.html.
+.\" *
+.\" * You may opt to use, copy, modify, merge, publish, distribute and/or sell
+.\" * copies of the Software, and permit persons to whom the Software is
+.\" * furnished to do so, under the terms of the COPYING file.
+.\" *
+.\" * This software is distributed on an "AS IS" basis, WITHOUT WARRANTY OF ANY
+.\" * KIND, either express or implied.
+.\" *
+.\" * SPDX-License-Identifier: curl
+.\" *
+.\" **************************************************************************
+.\"
+.TH CURLOPT_ECH 3 "30 Sep 2023" libcurl libcurl
+.SH NAME
+CURLOPT_ECH \- control configuration for Encrypted Client Hello
+.SH SYNOPSIS
+.nf
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+.fi
+.SH DESCRIPTION
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
+.IP false
+Turns off ECH.
+.IP grease
+Instructs client to emit a GREASE'd ECH extension.
+.IP true
+Instructs client to attempt ECH, if possible, but to not fail if attempting ECH is not possible.
+.IP hard
+Instructs client to attempt ECH and fail if if attempting ECH is not possible.
+.IP ecl:<base64-value>
+If the string starts with "ecl:" then the remainder of the string should be a base64-encoded
+ECHConfigList that will be used for ECH rather than attempting to download such a value from
```

</details>

---
#### #89 — @bagder ★ High-Quality

- **File:** `docs/libcurl/opts/CURLOPT_ECH.3`
- **Line:** 52
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368171009
- **Posted:** 2023-10-23T06:14:41Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
that will be used to over-ride the public_name field of the ECHConfigList that is used
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,74 @@
+.\" **************************************************************************
+.\" *                                  _   _ ____  _
+.\" *  Project                     ___| | | |  _ \| |
+.\" *                             / __| | | | |_) | |
+.\" *                            | (__| |_| |  _ <| |___
+.\" *                             \___|\___/|_| \_\_____|
+.\" *
+.\" * Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+.\" *
+.\" * This software is licensed as described in the file COPYING, which
+.\" * you should have received as part of this distribution. The terms
+.\" * are also available at https://curl.se/docs/copyright.html.
+.\" *
+.\" * You may opt to use, copy, modify, merge, publish, distribute and/or sell
+.\" * copies of the Software, and permit persons to whom the Software is
+.\" * furnished to do so, under the terms of the COPYING file.
+.\" *
+.\" * This software is distributed on an "AS IS" basis, WITHOUT WARRANTY OF ANY
+.\" * KIND, either express or implied.
+.\" *
+.\" * SPDX-License-Identifier: curl
+.\" *
+.\" **************************************************************************
+.\"
+.TH CURLOPT_ECH 3 "30 Sep 2023" libcurl libcurl
+.SH NAME
+CURLOPT_ECH \- control configuration for Encrypted Client Hello
+.SH SYNOPSIS
+.nf
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+.fi
+.SH DESCRIPTION
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
+.IP false
+Turns off ECH.
+.IP grease
+Instructs client to emit a GREASE'd ECH extension.
+.IP true
+Instructs client to attempt ECH, if possible, but to not fail if attempting ECH is not possible.
+.IP hard
+Instructs client to attempt ECH and fail if if attempting ECH is not possible.
+.IP ecl:<base64-value>
+If the string starts with "ecl:" then the remainder of the string should be a base64-encoded
+ECHConfigList that will be used for ECH rather than attempting to download such a value from
+the DNS.
+.IP pn:<name>
+If the string starts with "pn:" then the remainder of the string should be a DNS/host name
+that will be used to over-ride the public_name field of the ECHConfigList that will be used
```

</details>

---
#### #90 — @bagder

- **File:** `docs/libcurl/opts/CURLOPT_ECH.3`
- **Line:** 57
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368172148
- **Posted:** 2023-10-23T06:16:30Z

<details open>
<summary><b>Original (English)</b></summary>

It does beg the question: how about QUIC?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,74 @@
+.\" **************************************************************************
+.\" *                                  _   _ ____  _
+.\" *  Project                     ___| | | |  _ \| |
+.\" *                             / __| | | | |_) | |
+.\" *                            | (__| |_| |  _ <| |___
+.\" *                             \___|\___/|_| \_\_____|
+.\" *
+.\" * Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+.\" *
+.\" * This software is licensed as described in the file COPYING, which
+.\" * you should have received as part of this distribution. The terms
+.\" * are also available at https://curl.se/docs/copyright.html.
+.\" *
+.\" * You may opt to use, copy, modify, merge, publish, distribute and/or sell
+.\" * copies of the Software, and permit persons to whom the Software is
+.\" * furnished to do so, under the terms of the COPYING file.
+.\" *
+.\" * This software is distributed on an "AS IS" basis, WITHOUT WARRANTY OF ANY
+.\" * KIND, either express or implied.
+.\" *
+.\" * SPDX-License-Identifier: curl
+.\" *
+.\" **************************************************************************
+.\"
+.TH CURLOPT_ECH 3 "30 Sep 2023" libcurl libcurl
+.SH NAME
+CURLOPT_ECH \- control configuration for Encrypted Client Hello
+.SH SYNOPSIS
+.nf
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+.fi
+.SH DESCRIPTION
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
+.IP false
+Turns off ECH.
+.IP grease
+Instructs client to emit a GREASE'd ECH extension.
+.IP true
+Instructs client to attempt ECH, if possible, but to not fail if attempting ECH is not possible.
+.IP hard
+Instructs client to attempt ECH and fail if if attempting ECH is not possible.
+.IP ecl:<base64-value>
+If the string starts with "ecl:" then the remainder of the string should be a base64-encoded
+ECHConfigList that will be used for ECH rather than attempting to download such a value from
+the DNS.
+.IP pn:<name>
+If the string starts with "pn:" then the remainder of the string should be a DNS/host name
+that will be used to over-ride the public_name field of the ECHConfigList that will be used
+for ECH.
+.SH DEFAULT
+There is no default value, meaning ECH is disabled if no
+configuration is supplied.
+.SH PROTOCOLS
+TLS, and requires TLS1.3.
```

</details>

---
#### #91 — @bagder

- **File:** `docs/libcurl/opts/CURLOPT_ECH.3`
- **Line:** 70
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368172612
- **Posted:** 2023-10-23T06:17:06Z

<details open>
<summary><b>Original (English)</b></summary>

This seems likely to happen in 8.6.0 as things look.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,74 @@
+.\" **************************************************************************
+.\" *                                  _   _ ____  _
+.\" *  Project                     ___| | | |  _ \| |
+.\" *                             / __| | | | |_) | |
+.\" *                            | (__| |_| |  _ <| |___
+.\" *                             \___|\___/|_| \_\_____|
+.\" *
+.\" * Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+.\" *
+.\" * This software is licensed as described in the file COPYING, which
+.\" * you should have received as part of this distribution. The terms
+.\" * are also available at https://curl.se/docs/copyright.html.
+.\" *
+.\" * You may opt to use, copy, modify, merge, publish, distribute and/or sell
+.\" * copies of the Software, and permit persons to whom the Software is
+.\" * furnished to do so, under the terms of the COPYING file.
+.\" *
+.\" * This software is distributed on an "AS IS" basis, WITHOUT WARRANTY OF ANY
+.\" * KIND, either express or implied.
+.\" *
+.\" * SPDX-License-Identifier: curl
+.\" *
+.\" **************************************************************************
+.\"
+.TH CURLOPT_ECH 3 "30 Sep 2023" libcurl libcurl
+.SH NAME
+CURLOPT_ECH \- control configuration for Encrypted Client Hello
+.SH SYNOPSIS
+.nf
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+.fi
+.SH DESCRIPTION
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
+.IP false
+Turns off ECH.
+.IP grease
+Instructs client to emit a GREASE'd ECH extension.
+.IP true
+Instructs client to attempt ECH, if possible, but to not fail if attempting ECH is not possible.
+.IP hard
+Instructs client to attempt ECH and fail if if attempting ECH is not possible.
+.IP ecl:<base64-value>
+If the string starts with "ecl:" then the remainder of the string should be a base64-encoded
+ECHConfigList that will be used for ECH rather than attempting to download such a value from
+the DNS.
+.IP pn:<name>
+If the string starts with "pn:" then the remainder of the string should be a DNS/host name
+that will be used to over-ride the public_name field of the ECHConfigList that will be used
+for ECH.
+.SH DEFAULT
+There is no default value, meaning ECH is disabled if no
+configuration is supplied.
+.SH PROTOCOLS
+TLS, and requires TLS1.3.
+.SH EXAMPLE
+.nf
+CURL *curl = curl_easy_init();
+
+const char *config ="ecl:AED+DQA87wAgACB/RuzUCsW3uBbSFI7mzD63TUXpI8sGDTnFTbFCDpa+CAAEAAEAAQANY292ZXIuZGVmby5pZQAA";
+if(curl) {
+  curl_easy_setopt(curl, CURLOPT_ECH, config);
+  curl_easy_perform(curl);
+}
+.fi
+.SH AVAILABILITY
+Added in 8.4.0
```

</details>

---
#### #92 — @bagder ★ High-Quality

- **File:** `include/curl/curl.h`
- **Line:** 644
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368175861
- **Posted:** 2023-10-23T06:22:03Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
  CURLE_ECH_FAILED      ,      /* 100 - ECH tried but failed */
```

Mostly because this makes the error code spell out what actually happened.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -640,6 +640,9 @@ typedef enum {
   CURLE_PROXY,                   /* 97 - proxy handshake error */
   CURLE_SSL_CLIENTCERT,          /* 98 - client-side certificate required */
   CURLE_UNRECOVERABLE_POLL,      /* 99 - poll/select returned fatal error */
+#ifdef USE_ECH
+  CURLE_ECH_REQUIRED      ,      /* 100 - ECH tried but failed */
```

</details>

---
#### #93 — @bagder

- **File:** `lib/doh.c`
- **Line:** 1173
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368183495
- **Posted:** 2023-10-23T06:32:14Z

<details open>
<summary><b>Original (English)</b></summary>

Maybe use `Curl_memdup() ` here?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
+      lhrr->no_def_alpn = TRUE;
+    if(pcode == HTTPS_RR_CODE_IPV4) {
+      lhrr->ipv4hints = calloc(1, plen);
+      if(!lhrr->ipv4hints)
+        goto err;
+      lhrr->ipv4hints_len = (size_t)plen;
+      memcpy(lhrr->ipv4hints, cp, plen);
```

</details>

---
#### #94 — @bagder

- **File:** `lib/doh.c`
- **Line:** 1180
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368183591
- **Posted:** 2023-10-23T06:32:21Z

<details open>
<summary><b>Original (English)</b></summary>

and here

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
+      lhrr->no_def_alpn = TRUE;
+    if(pcode == HTTPS_RR_CODE_IPV4) {
+      lhrr->ipv4hints = calloc(1, plen);
+      if(!lhrr->ipv4hints)
+        goto err;
+      lhrr->ipv4hints_len = (size_t)plen;
+      memcpy(lhrr->ipv4hints, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_ECH) {
+      lhrr->echconfiglist = calloc(1, plen);
+      if(!lhrr->echconfiglist)
+        goto err;
+      lhrr->echconfiglist_len = (size_t)plen;
+      memcpy(lhrr->echconfiglist, cp, plen);
```

</details>

---
#### #95 — @bagder

- **File:** `lib/doh.c`
- **Line:** 1187
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368183713
- **Posted:** 2023-10-23T06:32:31Z

<details open>
<summary><b>Original (English)</b></summary>

and here

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
+      lhrr->no_def_alpn = TRUE;
+    if(pcode == HTTPS_RR_CODE_IPV4) {
+      lhrr->ipv4hints = calloc(1, plen);
+      if(!lhrr->ipv4hints)
+        goto err;
+      lhrr->ipv4hints_len = (size_t)plen;
+      memcpy(lhrr->ipv4hints, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_ECH) {
+      lhrr->echconfiglist = calloc(1, plen);
+      if(!lhrr->echconfiglist)
+        goto err;
+      lhrr->echconfiglist_len = (size_t)plen;
+      memcpy(lhrr->echconfiglist, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_IPV6) {
+      lhrr->ipv6hints = calloc(1, plen);
+      if(!lhrr->ipv6hints)
+        goto err;
+      lhrr->ipv6hints_len = (size_t)plen;
+      memcpy(lhrr->ipv6hints, cp, plen);
```

</details>

---
#### #96 — @bagder

- **File:** `lib/doh.c`
- **Line:** 1218
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368184275
- **Posted:** 2023-10-23T06:33:16Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
    else if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
```

</details>

---
#### #97 — @bagder

- **File:** `lib/doh.c`
- **Line:** 1168
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368184420
- **Posted:** 2023-10-23T06:33:26Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
    else if(pcode == HTTPS_RR_CODE_IPV4) {
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
+      lhrr->no_def_alpn = TRUE;
+    if(pcode == HTTPS_RR_CODE_IPV4) {
```

</details>

---
#### #98 — @bagder

- **File:** `lib/doh.c`
- **Line:** 1175
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368184794
- **Posted:** 2023-10-23T06:33:56Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
    else if(pcode == HTTPS_RR_CODE_ECH) {
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
+      lhrr->no_def_alpn = TRUE;
+    if(pcode == HTTPS_RR_CODE_IPV4) {
+      lhrr->ipv4hints = calloc(1, plen);
+      if(!lhrr->ipv4hints)
+        goto err;
+      lhrr->ipv4hints_len = (size_t)plen;
+      memcpy(lhrr->ipv4hints, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_ECH) {
```

</details>

---
#### #99 — @bagder

- **File:** `lib/doh.c`
- **Line:** 1182
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368184929
- **Posted:** 2023-10-23T06:34:07Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
    else if(pcode == HTTPS_RR_CODE_IPV6) {
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
+      lhrr->no_def_alpn = TRUE;
+    if(pcode == HTTPS_RR_CODE_IPV4) {
+      lhrr->ipv4hints = calloc(1, plen);
+      if(!lhrr->ipv4hints)
+        goto err;
+      lhrr->ipv4hints_len = (size_t)plen;
+      memcpy(lhrr->ipv4hints, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_ECH) {
+      lhrr->echconfiglist = calloc(1, plen);
+      if(!lhrr->echconfiglist)
+        goto err;
+      lhrr->echconfiglist_len = (size_t)plen;
+      memcpy(lhrr->echconfiglist, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_IPV6) {
```

</details>

---
#### #100 — @bagder

- **File:** `lib/doh.h`
- **Line:** 62
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368188466
- **Posted:** 2023-10-23T06:38:46Z

<details open>
<summary><b>Original (English)</b></summary>

I think you can drop these ifdefs, the values can be there always.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -51,7 +54,12 @@ typedef enum {
   DNS_TYPE_NS = 2,
   DNS_TYPE_CNAME = 5,
   DNS_TYPE_AAAA = 28,
+#ifdef USE_HTTPSRR
+  DNS_TYPE_DNAME = 39,           /* RFC6672 */
+  DNS_TYPE_HTTPS = 65
+#else
   DNS_TYPE_DNAME = 39           /* RFC6672 */
+#endif
```

</details>

---
#### #101 — @bagder

- **File:** `lib/doh.h`
- **Line:** 101
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368188766
- **Posted:** 2023-10-23T06:39:10Z

<details open>
<summary><b>Original (English)</b></summary>

This define could be done unconditionally.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -88,6 +96,9 @@ int Curl_doh_getsock(struct connectdata *conn, curl_socket_t *socks);
 
 #define DOH_MAX_ADDR 24
 #define DOH_MAX_CNAME 4
+#ifdef USE_HTTPSRR
+#define DOH_MAX_HTTPS 4
+#endif
```

</details>

---
#### #102 — @bagder

- **File:** `lib/doh.c`
- **Line:** 572
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368189949
- **Posted:** 2023-10-23T06:40:43Z

<details open>
<summary><b>Original (English)</b></summary>

`Curl_memdup` maybe?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -492,6 +557,26 @@ static DOHcode store_aaaa(const unsigned char *doh,
   return DOH_OK;
 }
 
+#ifdef USE_HTTPSRR
+static DOHcode store_https(const unsigned char *doh,
+                           int index,
+                           struct dohentry *d,
+                           uint16_t len)
+{
+  /* silently ignore RRs over the limit */
+  if(d->numhttps_rrs < DOH_MAX_HTTPS) {
+    struct dohhttps_rr *h = &d->https_rrs[d->numhttps_rrs];
+    h->val = malloc(len);
+    if(!h->val)
+      return DOH_OUT_OF_MEM;
+    memcpy(h->val, &doh[index], len);
```

</details>

---
#### #103 — @bagder ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 1007
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1368191342
- **Posted:** 2023-10-23T06:42:32Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
  switch(dnstype) {
    case DNS_TYPE_A:
      return "A";
    case DNS_TYPE_AAAA:
      return "AAAA";
#ifndef USE_HTTPSRR
    case DNS_TYPE_HTTPS:
      return "HTTPS";
#endif
    default:
       return "unknown";
  }
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -884,7 +991,20 @@ doh2ai(const struct dohentry *de, const char *hostname, int port)
 #ifndef CURL_DISABLE_VERBOSE_STRINGS
 static const char *type2name(DNStype dnstype)
 {
+#ifndef USE_HTTPSRR
   return (dnstype == DNS_TYPE_A)?"A":"AAAA";
+#else
+  switch(dnstype) {
+    case DNS_TYPE_A:
+      return "A";
+    case DNS_TYPE_AAAA:
+      return "AAAA";
+    case DNS_TYPE_HTTPS:
+      return "HTTPS";
+    default:
+       return "unknown";
+  }
+#endif
```

</details>

---
#### #104 — @sftcd

- **File:** `docs/cmdline-opts/ech.d`
- **Line:** 35
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369421580
- **Posted:** 2023-10-24T00:29:13Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,35 @@
+c: Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+SPDX-License-Identifier: curl
+Long: ech
+Arg: <name>
+Help: TLS Encrypted Client Hello (ECH)
+Added: x.xx.x
+Category: tls ECH
+Example: --ech <config> $URL
+See-also: doh-url
+Multi: single
+---
+Configure Encrypted Client Hello (ECH) for use with the TLS session.
+
+Possible values for <config> are:
+
+- "false": do not attempt ECH
+
+- "grease": send a GREASE'd ECH extension
+
+- "true": attempt ECH if possible, but don't fail if not
+
+- "hard": attempt ECH and fail if that's not possible
+
+- "ecl:<b64val>": a base64 encoded ECHConfigList that will be used for ECH
+
+- "pn:<name>": a name to use to over-ride the public_name field of an
+   ECHConfigList
+
+When multiple ``--ech`` options are supplied then the most-recent
+value for true/false/hard/grease will be used, as will the most-recent
+``ecl:<b64string>`` value, and ``pn:<name>`` value, if either of
+those were provided.
+
+ECH only works with TLS 1.3 and also requires using
+DoH or else providing an ECHConfigList on the command line.
```

</details>

---
#### #105 — @sftcd

- **File:** `docs/libcurl/opts/CURLOPT_ECH.3`
- **Line:** 27
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369421953
- **Posted:** 2023-10-24T00:30:08Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,74 @@
+.\" **************************************************************************
+.\" *                                  _   _ ____  _
+.\" *  Project                     ___| | | |  _ \| |
+.\" *                             / __| | | | |_) | |
+.\" *                            | (__| |_| |  _ <| |___
+.\" *                             \___|\___/|_| \_\_____|
+.\" *
+.\" * Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+.\" *
+.\" * This software is licensed as described in the file COPYING, which
+.\" * you should have received as part of this distribution. The terms
+.\" * are also available at https://curl.se/docs/copyright.html.
+.\" *
+.\" * You may opt to use, copy, modify, merge, publish, distribute and/or sell
+.\" * copies of the Software, and permit persons to whom the Software is
+.\" * furnished to do so, under the terms of the COPYING file.
+.\" *
+.\" * This software is distributed on an "AS IS" basis, WITHOUT WARRANTY OF ANY
+.\" * KIND, either express or implied.
+.\" *
+.\" * SPDX-License-Identifier: curl
+.\" *
+.\" **************************************************************************
+.\"
+.TH CURLOPT_ECH 3 "30 Sep 2023" libcurl libcurl
+.SH NAME
+CURLOPT_ECH \- control configuration for Encrypted Client Hello
```

</details>

---
#### #106 — @sftcd

- **File:** `docs/libcurl/opts/CURLOPT_ECH.3`
- **Line:** 48
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369422085
- **Posted:** 2023-10-24T00:30:31Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,74 @@
+.\" **************************************************************************
+.\" *                                  _   _ ____  _
+.\" *  Project                     ___| | | |  _ \| |
+.\" *                             / __| | | | |_) | |
+.\" *                            | (__| |_| |  _ <| |___
+.\" *                             \___|\___/|_| \_\_____|
+.\" *
+.\" * Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+.\" *
+.\" * This software is licensed as described in the file COPYING, which
+.\" * you should have received as part of this distribution. The terms
+.\" * are also available at https://curl.se/docs/copyright.html.
+.\" *
+.\" * You may opt to use, copy, modify, merge, publish, distribute and/or sell
+.\" * copies of the Software, and permit persons to whom the Software is
+.\" * furnished to do so, under the terms of the COPYING file.
+.\" *
+.\" * This software is distributed on an "AS IS" basis, WITHOUT WARRANTY OF ANY
+.\" * KIND, either express or implied.
+.\" *
+.\" * SPDX-License-Identifier: curl
+.\" *
+.\" **************************************************************************
+.\"
+.TH CURLOPT_ECH 3 "30 Sep 2023" libcurl libcurl
+.SH NAME
+CURLOPT_ECH \- control configuration for Encrypted Client Hello
+.SH SYNOPSIS
+.nf
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+.fi
+.SH DESCRIPTION
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
+.IP false
+Turns off ECH.
+.IP grease
+Instructs client to emit a GREASE'd ECH extension.
+.IP true
+Instructs client to attempt ECH, if possible, but to not fail if attempting ECH is not possible.
+.IP hard
+Instructs client to attempt ECH and fail if if attempting ECH is not possible.
+.IP ecl:<base64-value>
+If the string starts with "ecl:" then the remainder of the string should be a base64-encoded
+ECHConfigList that will be used for ECH rather than attempting to download such a value from
```

</details>

---
#### #107 — @sftcd

- **File:** `docs/libcurl/opts/CURLOPT_ECH.3`
- **Line:** 52
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369422256
- **Posted:** 2023-10-24T00:30:57Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,74 @@
+.\" **************************************************************************
+.\" *                                  _   _ ____  _
+.\" *  Project                     ___| | | |  _ \| |
+.\" *                             / __| | | | |_) | |
+.\" *                            | (__| |_| |  _ <| |___
+.\" *                             \___|\___/|_| \_\_____|
+.\" *
+.\" * Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+.\" *
+.\" * This software is licensed as described in the file COPYING, which
+.\" * you should have received as part of this distribution. The terms
+.\" * are also available at https://curl.se/docs/copyright.html.
+.\" *
+.\" * You may opt to use, copy, modify, merge, publish, distribute and/or sell
+.\" * copies of the Software, and permit persons to whom the Software is
+.\" * furnished to do so, under the terms of the COPYING file.
+.\" *
+.\" * This software is distributed on an "AS IS" basis, WITHOUT WARRANTY OF ANY
+.\" * KIND, either express or implied.
+.\" *
+.\" * SPDX-License-Identifier: curl
+.\" *
+.\" **************************************************************************
+.\"
+.TH CURLOPT_ECH 3 "30 Sep 2023" libcurl libcurl
+.SH NAME
+CURLOPT_ECH \- control configuration for Encrypted Client Hello
+.SH SYNOPSIS
+.nf
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+.fi
+.SH DESCRIPTION
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
+.IP false
+Turns off ECH.
+.IP grease
+Instructs client to emit a GREASE'd ECH extension.
+.IP true
+Instructs client to attempt ECH, if possible, but to not fail if attempting ECH is not possible.
+.IP hard
+Instructs client to attempt ECH and fail if if attempting ECH is not possible.
+.IP ecl:<base64-value>
+If the string starts with "ecl:" then the remainder of the string should be a base64-encoded
+ECHConfigList that will be used for ECH rather than attempting to download such a value from
+the DNS.
+.IP pn:<name>
+If the string starts with "pn:" then the remainder of the string should be a DNS/host name
+that will be used to over-ride the public_name field of the ECHConfigList that will be used
```

</details>

---
#### #108 — @sftcd

- **File:** `docs/libcurl/opts/CURLOPT_ECH.3`
- **Line:** 56
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369422521
- **Posted:** 2023-10-24T00:31:38Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,74 @@
+.\" **************************************************************************
+.\" *                                  _   _ ____  _
+.\" *  Project                     ___| | | |  _ \| |
+.\" *                             / __| | | | |_) | |
+.\" *                            | (__| |_| |  _ <| |___
+.\" *                             \___|\___/|_| \_\_____|
+.\" *
+.\" * Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+.\" *
+.\" * This software is licensed as described in the file COPYING, which
+.\" * you should have received as part of this distribution. The terms
+.\" * are also available at https://curl.se/docs/copyright.html.
+.\" *
+.\" * You may opt to use, copy, modify, merge, publish, distribute and/or sell
+.\" * copies of the Software, and permit persons to whom the Software is
+.\" * furnished to do so, under the terms of the COPYING file.
+.\" *
+.\" * This software is distributed on an "AS IS" basis, WITHOUT WARRANTY OF ANY
+.\" * KIND, either express or implied.
+.\" *
+.\" * SPDX-License-Identifier: curl
+.\" *
+.\" **************************************************************************
+.\"
+.TH CURLOPT_ECH 3 "30 Sep 2023" libcurl libcurl
+.SH NAME
+CURLOPT_ECH \- control configuration for Encrypted Client Hello
+.SH SYNOPSIS
+.nf
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+.fi
+.SH DESCRIPTION
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
+.IP false
+Turns off ECH.
+.IP grease
+Instructs client to emit a GREASE'd ECH extension.
+.IP true
+Instructs client to attempt ECH, if possible, but to not fail if attempting ECH is not possible.
+.IP hard
+Instructs client to attempt ECH and fail if if attempting ECH is not possible.
+.IP ecl:<base64-value>
+If the string starts with "ecl:" then the remainder of the string should be a base64-encoded
+ECHConfigList that will be used for ECH rather than attempting to download such a value from
+the DNS.
+.IP pn:<name>
+If the string starts with "pn:" then the remainder of the string should be a DNS/host name
+that will be used to over-ride the public_name field of the ECHConfigList that will be used
+for ECH.
+.SH DEFAULT
+There is no default value, meaning ECH is disabled if no
+configuration is supplied.
```

</details>

---
#### #109 — @sftcd ★ High-Quality

- **File:** `docs/libcurl/opts/CURLOPT_ECH.3`
- **Line:** 57
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369424073
- **Posted:** 2023-10-24T00:35:14Z

<details open>
<summary><b>Original (English)</b></summary>

To be honest: no idea;-( 

Since QUIC is still very much in-development within OpenSSL (IIUC), I've not gone near that yet. It is a good question though I suspect will come up once I make an ECH PR for OpenSSL. I've also no real idea how ECH is or is not supported for QUIC with boringssl nor wolfSSL so that's also to be investigated.

So I think the current answer is that's a quite large TODO. I don't know if that'd be better handled via a separate PR (both for curl and OpenSSL), but that's my current guess. If that's an ok guess, then probably the best answer for now is: "later."

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,74 @@
+.\" **************************************************************************
+.\" *                                  _   _ ____  _
+.\" *  Project                     ___| | | |  _ \| |
+.\" *                             / __| | | | |_) | |
+.\" *                            | (__| |_| |  _ <| |___
+.\" *                             \___|\___/|_| \_\_____|
+.\" *
+.\" * Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+.\" *
+.\" * This software is licensed as described in the file COPYING, which
+.\" * you should have received as part of this distribution. The terms
+.\" * are also available at https://curl.se/docs/copyright.html.
+.\" *
+.\" * You may opt to use, copy, modify, merge, publish, distribute and/or sell
+.\" * copies of the Software, and permit persons to whom the Software is
+.\" * furnished to do so, under the terms of the COPYING file.
+.\" *
+.\" * This software is distributed on an "AS IS" basis, WITHOUT WARRANTY OF ANY
+.\" * KIND, either express or implied.
+.\" *
+.\" * SPDX-License-Identifier: curl
+.\" *
+.\" **************************************************************************
+.\"
+.TH CURLOPT_ECH 3 "30 Sep 2023" libcurl libcurl
+.SH NAME
+CURLOPT_ECH \- control configuration for Encrypted Client Hello
+.SH SYNOPSIS
+.nf
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+.fi
+.SH DESCRIPTION
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
+.IP false
+Turns off ECH.
+.IP grease
+Instructs client to emit a GREASE'd ECH extension.
+.IP true
+Instructs client to attempt ECH, if possible, but to not fail if attempting ECH is not possible.
+.IP hard
+Instructs client to attempt ECH and fail if if attempting ECH is not possible.
+.IP ecl:<base64-value>
+If the string starts with "ecl:" then the remainder of the string should be a base64-encoded
+ECHConfigList that will be used for ECH rather than attempting to download such a value from
+the DNS.
+.IP pn:<name>
+If the string starts with "pn:" then the remainder of the string should be a DNS/host name
+that will be used to over-ride the public_name field of the ECHConfigList that will be used
+for ECH.
+.SH DEFAULT
+There is no default value, meaning ECH is disabled if no
+configuration is supplied.
+.SH PROTOCOLS
+TLS, and requires TLS1.3.
```

</details>

---
#### #110 — @sftcd

- **File:** `docs/libcurl/opts/CURLOPT_ECH.3`
- **Line:** 70
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369425391
- **Posted:** 2023-10-24T00:38:40Z

<details open>
<summary><b>Original (English)</b></summary>

done (for now:-)

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,74 @@
+.\" **************************************************************************
+.\" *                                  _   _ ____  _
+.\" *  Project                     ___| | | |  _ \| |
+.\" *                             / __| | | | |_) | |
+.\" *                            | (__| |_| |  _ <| |___
+.\" *                             \___|\___/|_| \_\_____|
+.\" *
+.\" * Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+.\" *
+.\" * This software is licensed as described in the file COPYING, which
+.\" * you should have received as part of this distribution. The terms
+.\" * are also available at https://curl.se/docs/copyright.html.
+.\" *
+.\" * You may opt to use, copy, modify, merge, publish, distribute and/or sell
+.\" * copies of the Software, and permit persons to whom the Software is
+.\" * furnished to do so, under the terms of the COPYING file.
+.\" *
+.\" * This software is distributed on an "AS IS" basis, WITHOUT WARRANTY OF ANY
+.\" * KIND, either express or implied.
+.\" *
+.\" * SPDX-License-Identifier: curl
+.\" *
+.\" **************************************************************************
+.\"
+.TH CURLOPT_ECH 3 "30 Sep 2023" libcurl libcurl
+.SH NAME
+CURLOPT_ECH \- control configuration for Encrypted Client Hello
+.SH SYNOPSIS
+.nf
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+.fi
+.SH DESCRIPTION
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
+.IP false
+Turns off ECH.
+.IP grease
+Instructs client to emit a GREASE'd ECH extension.
+.IP true
+Instructs client to attempt ECH, if possible, but to not fail if attempting ECH is not possible.
+.IP hard
+Instructs client to attempt ECH and fail if if attempting ECH is not possible.
+.IP ecl:<base64-value>
+If the string starts with "ecl:" then the remainder of the string should be a base64-encoded
+ECHConfigList that will be used for ECH rather than attempting to download such a value from
+the DNS.
+.IP pn:<name>
+If the string starts with "pn:" then the remainder of the string should be a DNS/host name
+that will be used to over-ride the public_name field of the ECHConfigList that will be used
+for ECH.
+.SH DEFAULT
+There is no default value, meaning ECH is disabled if no
+configuration is supplied.
+.SH PROTOCOLS
+TLS, and requires TLS1.3.
+.SH EXAMPLE
+.nf
+CURL *curl = curl_easy_init();
+
+const char *config ="ecl:AED+DQA87wAgACB/RuzUCsW3uBbSFI7mzD63TUXpI8sGDTnFTbFCDpa+CAAEAAEAAQANY292ZXIuZGVmby5pZQAA";
+if(curl) {
+  curl_easy_setopt(curl, CURLOPT_ECH, config);
+  curl_easy_perform(curl);
+}
+.fi
+.SH AVAILABILITY
+Added in 8.4.0
```

</details>

---
#### #111 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 47
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369431070
- **Posted:** 2023-10-24T00:51:45Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -42,9 +42,17 @@
 #include "curl_printf.h"
 #include "curl_memory.h"
 #include "memdebug.h"
+#ifdef USE_HTTPSRR
+# include "escape.h"
+#endif
```

</details>

---
#### #112 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 54
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369431647
- **Posted:** 2023-10-24T00:53:04Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -42,9 +42,17 @@
 #include "curl_printf.h"
 #include "curl_memory.h"
 #include "memdebug.h"
+#ifdef USE_HTTPSRR
+# include "escape.h"
+#endif
 
 #define DNS_CLASS_IN 0x01
 
+#ifdef USE_HTTPSRR
+/* local_print_buf truncates if the hex string will be more than this */
+# define LOCAL_PB_HEXMAX 400
+#endif
```

</details>

---
#### #113 — @sftcd ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 1115
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369432471
- **Posted:** 2023-10-24T00:55:05Z

<details open>
<summary><b>Original (English)</b></summary>

sounds right, but I'll revisit later, and there's still an escaping TODO as well, so leaving this unresolved for now.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
```

</details>

---
#### #114 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1173
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369846300
- **Posted:** 2023-10-24T09:05:40Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
+      lhrr->no_def_alpn = TRUE;
+    if(pcode == HTTPS_RR_CODE_IPV4) {
+      lhrr->ipv4hints = calloc(1, plen);
+      if(!lhrr->ipv4hints)
+        goto err;
+      lhrr->ipv4hints_len = (size_t)plen;
+      memcpy(lhrr->ipv4hints, cp, plen);
```

</details>

---
#### #115 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1180
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369846466
- **Posted:** 2023-10-24T09:05:49Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
+      lhrr->no_def_alpn = TRUE;
+    if(pcode == HTTPS_RR_CODE_IPV4) {
+      lhrr->ipv4hints = calloc(1, plen);
+      if(!lhrr->ipv4hints)
+        goto err;
+      lhrr->ipv4hints_len = (size_t)plen;
+      memcpy(lhrr->ipv4hints, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_ECH) {
+      lhrr->echconfiglist = calloc(1, plen);
+      if(!lhrr->echconfiglist)
+        goto err;
+      lhrr->echconfiglist_len = (size_t)plen;
+      memcpy(lhrr->echconfiglist, cp, plen);
```

</details>

---
#### #116 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1187
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369846667
- **Posted:** 2023-10-24T09:06:00Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
+      lhrr->no_def_alpn = TRUE;
+    if(pcode == HTTPS_RR_CODE_IPV4) {
+      lhrr->ipv4hints = calloc(1, plen);
+      if(!lhrr->ipv4hints)
+        goto err;
+      lhrr->ipv4hints_len = (size_t)plen;
+      memcpy(lhrr->ipv4hints, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_ECH) {
+      lhrr->echconfiglist = calloc(1, plen);
+      if(!lhrr->echconfiglist)
+        goto err;
+      lhrr->echconfiglist_len = (size_t)plen;
+      memcpy(lhrr->echconfiglist, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_IPV6) {
+      lhrr->ipv6hints = calloc(1, plen);
+      if(!lhrr->ipv6hints)
+        goto err;
+      lhrr->ipv6hints_len = (size_t)plen;
+      memcpy(lhrr->ipv6hints, cp, plen);
```

</details>

---
#### #117 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1168
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369848233
- **Posted:** 2023-10-24T09:07:24Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
+      lhrr->no_def_alpn = TRUE;
+    if(pcode == HTTPS_RR_CODE_IPV4) {
```

</details>

---
#### #118 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1218
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369848421
- **Posted:** 2023-10-24T09:07:33Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
```

</details>

---
#### #119 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1175
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369848671
- **Posted:** 2023-10-24T09:07:46Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
+      lhrr->no_def_alpn = TRUE;
+    if(pcode == HTTPS_RR_CODE_IPV4) {
+      lhrr->ipv4hints = calloc(1, plen);
+      if(!lhrr->ipv4hints)
+        goto err;
+      lhrr->ipv4hints_len = (size_t)plen;
+      memcpy(lhrr->ipv4hints, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_ECH) {
```

</details>

---
#### #120 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1182
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369848841
- **Posted:** 2023-10-24T09:07:54Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
+      lhrr->no_def_alpn = TRUE;
+    if(pcode == HTTPS_RR_CODE_IPV4) {
+      lhrr->ipv4hints = calloc(1, plen);
+      if(!lhrr->ipv4hints)
+        goto err;
+      lhrr->ipv4hints_len = (size_t)plen;
+      memcpy(lhrr->ipv4hints, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_ECH) {
+      lhrr->echconfiglist = calloc(1, plen);
+      if(!lhrr->echconfiglist)
+        goto err;
+      lhrr->echconfiglist_len = (size_t)plen;
+      memcpy(lhrr->echconfiglist, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_IPV6) {
```

</details>

---
#### #121 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1242
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369854433
- **Posted:** 2023-10-24T09:12:33Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
+      lhrr->no_def_alpn = TRUE;
+    if(pcode == HTTPS_RR_CODE_IPV4) {
+      lhrr->ipv4hints = calloc(1, plen);
+      if(!lhrr->ipv4hints)
+        goto err;
+      lhrr->ipv4hints_len = (size_t)plen;
+      memcpy(lhrr->ipv4hints, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_ECH) {
+      lhrr->echconfiglist = calloc(1, plen);
+      if(!lhrr->echconfiglist)
+        goto err;
+      lhrr->echconfiglist_len = (size_t)plen;
+      memcpy(lhrr->echconfiglist, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_IPV6) {
+      lhrr->ipv6hints = calloc(1, plen);
+      if(!lhrr->ipv6hints)
+        goto err;
+      lhrr->ipv6hints_len = (size_t)plen;
+      memcpy(lhrr->ipv6hints, cp, plen);
+    }
+    if(plen > 0 && plen <= remaining) {
+      cp += plen;
+      remaining -= plen;
+    }
+  }
```

</details>

---
#### #122 — @sftcd ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 1214
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369892024
- **Posted:** 2023-10-24T09:43:36Z

<details open>
<summary><b>Original (English)</b></summary>

Can probably only happen with code changes, so yep, made it a ``DEBUGASSERT()``.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
+  /* TODO: handle escaping */
+
+  *alpns = oval;
+  return CURLE_OK;
+err:
+  if(oval)
+    free(oval);
+  return CURLE_BAD_CONTENT_ENCODING;
+}
+
+static CURLcode Curl_doh_decode_httpsrr(unsigned char *rrval, size_t len,
+                                        struct Curl_https_rrinfo **hrr)
+{
+  size_t remaining = len;
+  unsigned char *cp = rrval;
+  uint16_t pcode = 0, plen = 0;
+  struct Curl_https_rrinfo *lhrr = NULL;
+  char *dnsname = NULL;
+
+  lhrr = calloc(1, sizeof(struct Curl_https_rrinfo));
+  if(!lhrr)
+    return CURLE_OUT_OF_MEMORY;
+  lhrr->val = calloc(1, len);
+  if(!lhrr->val)
+    goto err;
+  lhrr->len = len;
+  memcpy(lhrr->val, rrval, len);
+  if(remaining <= 2)
+    goto err;
+  lhrr->priority = (uint16_t)((cp[0] << 8) + cp[1]);
+  cp += 2;
+  remaining -= (uint16_t)2;
+  if(local_decode_rdata_name(&cp, &remaining, &dnsname) != CURLE_OK)
+    goto err;
+  lhrr->target = dnsname;
+  while(remaining >= 4) {
+    pcode = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    plen = (uint16_t)((*cp << 8) + (*(cp + 1)));
+    cp += 2;
+    remaining -= 4;
+    if(pcode == HTTPS_RR_CODE_ALPN) {
+      if(local_decode_rdata_alpn(cp, plen, &lhrr->alpns) != CURLE_OK)
+        goto err;
+    }
+    if(pcode == HTTPS_RR_CODE_NO_DEF_ALPN)
+      lhrr->no_def_alpn = TRUE;
+    if(pcode == HTTPS_RR_CODE_IPV4) {
+      lhrr->ipv4hints = calloc(1, plen);
+      if(!lhrr->ipv4hints)
+        goto err;
+      lhrr->ipv4hints_len = (size_t)plen;
+      memcpy(lhrr->ipv4hints, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_ECH) {
+      lhrr->echconfiglist = calloc(1, plen);
+      if(!lhrr->echconfiglist)
+        goto err;
+      lhrr->echconfiglist_len = (size_t)plen;
+      memcpy(lhrr->echconfiglist, cp, plen);
+    }
+    if(pcode == HTTPS_RR_CODE_IPV6) {
+      lhrr->ipv6hints = calloc(1, plen);
+      if(!lhrr->ipv6hints)
+        goto err;
+      lhrr->ipv6hints_len = (size_t)plen;
+      memcpy(lhrr->ipv6hints, cp, plen);
+    }
+    if(plen > 0 && plen <= remaining) {
+      cp += plen;
+      remaining -= plen;
+    }
+  }
+  *hrr = lhrr;
+  return CURLE_OK;
+err:
+  if(lhrr) {
+    if(lhrr->target)
+      free(lhrr->target);
+    if(lhrr->echconfiglist)
+      free(lhrr->echconfiglist);
+    if(lhrr->val)
+      free(lhrr->val);
+    free(lhrr);
+  }
+  return CURLE_OUT_OF_MEMORY;
+}
+
+# ifdef CURLDEBUG
+static void local_print_httpsrr(struct Curl_easy *data,
+                                struct Curl_https_rrinfo *hrr)
+{
+  if(!hrr) {
+    infof(data, "NULL HTTPS_RR provided!");
```

</details>

---
#### #123 — @sftcd

- **File:** `lib/doh.h`
- **Line:** 62
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369892722
- **Posted:** 2023-10-24T09:44:15Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -51,7 +54,12 @@ typedef enum {
   DNS_TYPE_NS = 2,
   DNS_TYPE_CNAME = 5,
   DNS_TYPE_AAAA = 28,
+#ifdef USE_HTTPSRR
+  DNS_TYPE_DNAME = 39,           /* RFC6672 */
+  DNS_TYPE_HTTPS = 65
+#else
   DNS_TYPE_DNAME = 39           /* RFC6672 */
+#endif
```

</details>

---
#### #124 — @sftcd

- **File:** `lib/doh.h`
- **Line:** 101
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369893160
- **Posted:** 2023-10-24T09:44:38Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -88,6 +96,9 @@ int Curl_doh_getsock(struct connectdata *conn, curl_socket_t *socks);
 
 #define DOH_MAX_ADDR 24
 #define DOH_MAX_CNAME 4
+#ifdef USE_HTTPSRR
+#define DOH_MAX_HTTPS 4
+#endif
```

</details>

---
#### #125 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 572
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369894571
- **Posted:** 2023-10-24T09:45:55Z

<details open>
<summary><b>Original (English)</b></summary>

done

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -492,6 +557,26 @@ static DOHcode store_aaaa(const unsigned char *doh,
   return DOH_OK;
 }
 
+#ifdef USE_HTTPSRR
+static DOHcode store_https(const unsigned char *doh,
+                           int index,
+                           struct dohentry *d,
+                           uint16_t len)
+{
+  /* silently ignore RRs over the limit */
+  if(d->numhttps_rrs < DOH_MAX_HTTPS) {
+    struct dohhttps_rr *h = &d->https_rrs[d->numhttps_rrs];
+    h->val = malloc(len);
+    if(!h->val)
+      return DOH_OUT_OF_MEM;
+    memcpy(h->val, &doh[index], len);
```

</details>

---
#### #126 — @sftcd

- **File:** `lib/doh.c`
- **Line:** 1007
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1369898320
- **Posted:** 2023-10-24T09:49:03Z

<details open>
<summary><b>Original (English)</b></summary>

done (well modulo ``s/ifndef/ifdef/`` in the middle of the switch)

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -884,7 +991,20 @@ doh2ai(const struct dohentry *de, const char *hostname, int port)
 #ifndef CURL_DISABLE_VERBOSE_STRINGS
 static const char *type2name(DNStype dnstype)
 {
+#ifndef USE_HTTPSRR
   return (dnstype == DNS_TYPE_A)?"A":"AAAA";
+#else
+  switch(dnstype) {
+    case DNS_TYPE_A:
+      return "A";
+    case DNS_TYPE_AAAA:
+      return "AAAA";
+    case DNS_TYPE_HTTPS:
+      return "HTTPS";
+    default:
+       return "unknown";
+  }
+#endif
```

</details>

---
#### #127 — @sftcd ★ High-Quality

- **File:** `lib/doh.c`
- **Line:** 1115
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1370235251
- **Posted:** 2023-10-24T14:05:41Z

<details open>
<summary><b>Original (English)</b></summary>

took a stab at that in https://github.com/curl/curl/pull/11922/commits/ecf5952a8b668d59f7da4d082c91d555f3689aec - could be better if ``dynbuf`` percolates upwards in the data structure but this seems at least to work:-)

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -894,8 +1014,239 @@ UNITTEST void de_cleanup(struct dohentry *d)
   for(i = 0; i < d->numcname; i++) {
     Curl_dyn_free(&d->cname[i]);
   }
+#ifdef USE_HTTPSRR
+  for(i = 0; i < d->numhttps_rrs; i++)
+    free(d->https_rrs[i].val);
+#endif
 }
 
+#ifdef USE_HTTPSRR
+
+/*
+ * @brief decode the DNS name in a binary RRData
+ * @param buf points to the buffer (in/out)
+ * @param remaining points to the remaining buffer length (in/out)
+ * @param dnsname returns the string form name on success
+ * @return is 1 for success, error otherwise
+ *
+ * The encoding here is defined in
+ * https://tools.ietf.org/html/rfc1035#section-3.1
+ *
+ * The input buffer pointer will be modified so it points to
+ * just after the end of the DNS name encoding on output. (And
+ * that's why it's an "unsigned char **" :-)
+ */
+static CURLcode local_decode_rdata_name(unsigned char **buf, size_t *remaining,
+                                        char **dnsname)
+{
+  unsigned char *cp = NULL;
+  size_t rem = 0;
+  char *thename = NULL, *tp = NULL;
+  unsigned char clen = 0; /* chunk len */
+
+  if(!buf || !remaining || !dnsname)
+    return CURLE_OUT_OF_MEMORY;
+  rem = *remaining;
+  thename = calloc(1, CURL_MAXLEN_host_name);
+  if(!thename)
+    return CURLE_OUT_OF_MEMORY;
+  cp = *buf;
+  tp = thename;
+  clen = *cp++;
+  if(clen == 0) {
+    /* special case - return "." as name */
+    thename[0] = '.';
+    thename[1] = 0x00;
+  }
+  while(clen) {
+    if(clen > rem) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    if(((tp - thename) + clen) > CURL_MAXLEN_host_name) {
+      free(thename);
+      return CURLE_OUT_OF_MEMORY;
+    }
+    memcpy(tp, cp, clen);
+    tp += clen;
+    *tp++ = '.';
+    cp += clen;
+    rem -= (clen + 1);
+    clen = *cp++;
+  }
+  *buf = cp;
+  *remaining = rem - 1;
+  *dnsname = thename;
+  return CURLE_OK;
+}
+
+static CURLcode local_decode_rdata_alpn(unsigned char *rrval, size_t len,
+                                        char **alpns)
+{
+  /*
+   * spec here is as per draft-ietf-dnsop-svcb-https, section-7.1.1
+   * encoding is catenated list of strings each preceded by a one
+   * octet length
+   * output is comma-sep list of the strings
+   * implementations may or may not handle quoting of comma within
+   * string values, so we might see a comma within the wire format
+   * version of a string, in which case we'll precede that by a
+   * backslash - same goes for a backslash character
+   */
+  int remaining = (int) len;
+  char *oval, *op;
+  unsigned char *cp = rrval;
+
+  if(!alpns)
+    return CURLE_OUT_OF_MEMORY;
+  /* allow space to quote possibly every single character :-) */
+  oval = calloc(1, 2 * len);
+  if(!oval)
+    return CURLE_OUT_OF_MEMORY;
+  op = oval;
+  while(remaining > 0) {
+    size_t tlen = (size_t) *cp++;
+    remaining--;
+    if(tlen > (size_t)remaining || tlen > (size_t)((2 * len) - (op - oval)))
+      goto err;
+    memcpy(op, cp, tlen);
+    op += tlen;
+    if((size_t)(op - oval) >= ((size_t)2 * len))
+      goto err;
+    *op++ = COMMA_CHAR;
+    cp += tlen;
+    remaining -= (int)tlen;
+  }
+  oval[strlen(oval) - 1] = '\0';
```

</details>

---
#### #128 — @sftcd ★ High-Quality

- **File:** `include/curl/curl.h`
- **Line:** 644
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1372450879
- **Posted:** 2023-10-26T00:48:00Z

<details open>
<summary><b>Original (English)</b></summary>

I had a look at this. While I could make a change like that, I reckon it's likely better to leave this as-is for now on the basis that once there's a PR submitted to the OpenSSL maintainers, I'm pretty sure they'll want changes in OpenSSL error codes, maybe that one, but probably others as well, and those changes would likely percolate up to the curl code too, so a change now probably isn't worth it for now.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -640,6 +640,9 @@ typedef enum {
   CURLE_PROXY,                   /* 97 - proxy handshake error */
   CURLE_SSL_CLIENTCERT,          /* 98 - client-side certificate required */
   CURLE_UNRECOVERABLE_POLL,      /* 99 - poll/select returned fatal error */
+#ifdef USE_ECH
+  CURLE_ECH_REQUIRED      ,      /* 100 - ECH tried but failed */
```

</details>

---
#### #129 — @bagder

- **File:** `docs/ECH.md`
- **Line:** 14
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561168085
- **Posted:** 2024-04-11T14:54:34Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
This feature is EXPERIMENTAL. DO NOT USE IN PRODUCTION.
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,499 @@
+<!--
+Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+
+SPDX-License-Identifier: curl
+-->
+
+# Building curl with HTTPS-RR and ECH support
+
+We've added support for ECH to a recent curl build. That can use HTTPS RRs
+published in the DNS, if curl is using DoH, or else can accept the relevant
+ECHConfigList values from the command line. That works with OpenSSL,
+WolfSSL or boringssl as the TLS provider, depending on how you build curl.
+
+This has not been tested. DO NOT USE.
```

</details>

---
#### #130 — @bagder

- **File:** `docs/ECH.md`
- **Line:** 35
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561176185
- **Posted:** 2024-04-11T14:58:46Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
To build curl ECH-enabled, making use of the above:
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,499 @@
+<!--
+Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+
+SPDX-License-Identifier: curl
+-->
+
+# Building curl with HTTPS-RR and ECH support
+
+We've added support for ECH to a recent curl build. That can use HTTPS RRs
+published in the DNS, if curl is using DoH, or else can accept the relevant
+ECHConfigList values from the command line. That works with OpenSSL,
+WolfSSL or boringssl as the TLS provider, depending on how you build curl.
+
+This has not been tested. DO NOT USE.
+
+This should however provide enough of a proof-of-concept to prompt an informed
+discussion about a good path forward for ECH support in curl, when using
+OpenSSL, or other TLS libraries, as those add ECH support.
+
+## OpenSSL Build
+
+To build our ECH-enabled OpenSSL fork:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/openssl
+    cd openssl
+    git checkout ECH-draft-13c
+    ./config
+    ...stuff...
+    make -j8
+    ...stuff (maybe go for coffee)...
+```
+
+To build our ECH-enabled curl fork, making use of the above:
```

</details>

---
#### #131 — @bagder

- **File:** `docs/ECH.md`
- **Line:** 57
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561181782
- **Posted:** 2024-04-11T15:00:51Z

<details open>
<summary><b>Original (English)</b></summary>

Seem irrelevant for ECH

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,499 @@
+<!--
+Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+
+SPDX-License-Identifier: curl
+-->
+
+# Building curl with HTTPS-RR and ECH support
+
+We've added support for ECH to a recent curl build. That can use HTTPS RRs
+published in the DNS, if curl is using DoH, or else can accept the relevant
+ECHConfigList values from the command line. That works with OpenSSL,
+WolfSSL or boringssl as the TLS provider, depending on how you build curl.
+
+This has not been tested. DO NOT USE.
+
+This should however provide enough of a proof-of-concept to prompt an informed
+discussion about a good path forward for ECH support in curl, when using
+OpenSSL, or other TLS libraries, as those add ECH support.
+
+## OpenSSL Build
+
+To build our ECH-enabled OpenSSL fork:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/openssl
+    cd openssl
+    git checkout ECH-draft-13c
+    ./config
+    ...stuff...
+    make -j8
+    ...stuff (maybe go for coffee)...
+```
+
+To build our ECH-enabled curl fork, making use of the above:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/curl
+    cd curl
+    git checkout ECH-experimental
+    autoreconf -fi
+    export LD_LIBRARY_PATH=$HOME/code/openssl
+    LDFLAGS="-L$HOME/code/openssl" ./configure --with-ssl=$HOME/code/openssl --enable-ech --enable-httpsrr
+    ...lots of output...
+    WARNING: ech ECH HTTPSRR enabled but marked EXPERIMENTAL...
+    make
+    ...lots more output...
+```
+
+If you do not get that WARNING at the end of the ``configure`` command, then ECH
+is not enabled, so go back some steps and re-do whatever needs re-doing:-) If you
+want to debug curl then you should add ``--enable-debug`` to the ``configure``
+command.
+
+You may need to install some libraries to get ``configrure`` to
+work, e.g. I recently had to add  ``sudo apt install libpsl-dev``
```

</details>

---
#### #132 — @bagder

- **File:** `docs/ECH.md`
- **Line:** 65
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561183180
- **Posted:** 2024-04-11T15:01:28Z

<details open>
<summary><b>Original (English)</b></summary>

Here as well: don't argue for another curl repo.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,499 @@
+<!--
+Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+
+SPDX-License-Identifier: curl
+-->
+
+# Building curl with HTTPS-RR and ECH support
+
+We've added support for ECH to a recent curl build. That can use HTTPS RRs
+published in the DNS, if curl is using DoH, or else can accept the relevant
+ECHConfigList values from the command line. That works with OpenSSL,
+WolfSSL or boringssl as the TLS provider, depending on how you build curl.
+
+This has not been tested. DO NOT USE.
+
+This should however provide enough of a proof-of-concept to prompt an informed
+discussion about a good path forward for ECH support in curl, when using
+OpenSSL, or other TLS libraries, as those add ECH support.
+
+## OpenSSL Build
+
+To build our ECH-enabled OpenSSL fork:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/openssl
+    cd openssl
+    git checkout ECH-draft-13c
+    ./config
+    ...stuff...
+    make -j8
+    ...stuff (maybe go for coffee)...
+```
+
+To build our ECH-enabled curl fork, making use of the above:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/curl
+    cd curl
+    git checkout ECH-experimental
+    autoreconf -fi
+    export LD_LIBRARY_PATH=$HOME/code/openssl
+    LDFLAGS="-L$HOME/code/openssl" ./configure --with-ssl=$HOME/code/openssl --enable-ech --enable-httpsrr
+    ...lots of output...
+    WARNING: ech ECH HTTPSRR enabled but marked EXPERIMENTAL...
+    make
+    ...lots more output...
+```
+
+If you do not get that WARNING at the end of the ``configure`` command, then ECH
+is not enabled, so go back some steps and re-do whatever needs re-doing:-) If you
+want to debug curl then you should add ``--enable-debug`` to the ``configure``
+command.
+
+You may need to install some libraries to get ``configrure`` to
+work, e.g. I recently had to add  ``sudo apt install libpsl-dev``
+
+## Building with cmake
+
+This is not working cleanly yet, but to build with cmake:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/curl
```

</details>

---
#### #133 — @bagder ★ High-Quality

- **File:** `docs/ECH.md`
- **Line:** 44
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561187051
- **Posted:** 2024-04-11T15:03:29Z

<details open>
<summary><b>Original (English)</b></summary>

Using `LDFLAGS="-Wl,-rpath,<somewhere>/lib"` to configure is normally a more convenient way than using `LD_LIBRARY_PATH` as it builds the alternate path into the executable.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,499 @@
+<!--
+Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+
+SPDX-License-Identifier: curl
+-->
+
+# Building curl with HTTPS-RR and ECH support
+
+We've added support for ECH to a recent curl build. That can use HTTPS RRs
+published in the DNS, if curl is using DoH, or else can accept the relevant
+ECHConfigList values from the command line. That works with OpenSSL,
+WolfSSL or boringssl as the TLS provider, depending on how you build curl.
+
+This has not been tested. DO NOT USE.
+
+This should however provide enough of a proof-of-concept to prompt an informed
+discussion about a good path forward for ECH support in curl, when using
+OpenSSL, or other TLS libraries, as those add ECH support.
+
+## OpenSSL Build
+
+To build our ECH-enabled OpenSSL fork:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/openssl
+    cd openssl
+    git checkout ECH-draft-13c
+    ./config
+    ...stuff...
+    make -j8
+    ...stuff (maybe go for coffee)...
+```
+
+To build our ECH-enabled curl fork, making use of the above:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/curl
+    cd curl
+    git checkout ECH-experimental
+    autoreconf -fi
+    export LD_LIBRARY_PATH=$HOME/code/openssl
+    LDFLAGS="-L$HOME/code/openssl" ./configure --with-ssl=$HOME/code/openssl --enable-ech --enable-httpsrr
```

</details>

---
#### #134 — @bagder ★ High-Quality

- **File:** `docs/ECH.md`
- **Line:** 174
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561189477
- **Posted:** 2024-04-11T15:05:13Z

<details open>
<summary><b>Original (English)</b></summary>

As mentioned above, this really is not the recommended way to play with alternative library builds.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,499 @@
+<!--
+Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+
+SPDX-License-Identifier: curl
+-->
+
+# Building curl with HTTPS-RR and ECH support
+
+We've added support for ECH to a recent curl build. That can use HTTPS RRs
+published in the DNS, if curl is using DoH, or else can accept the relevant
+ECHConfigList values from the command line. That works with OpenSSL,
+WolfSSL or boringssl as the TLS provider, depending on how you build curl.
+
+This has not been tested. DO NOT USE.
+
+This should however provide enough of a proof-of-concept to prompt an informed
+discussion about a good path forward for ECH support in curl, when using
+OpenSSL, or other TLS libraries, as those add ECH support.
+
+## OpenSSL Build
+
+To build our ECH-enabled OpenSSL fork:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/openssl
+    cd openssl
+    git checkout ECH-draft-13c
+    ./config
+    ...stuff...
+    make -j8
+    ...stuff (maybe go for coffee)...
+```
+
+To build our ECH-enabled curl fork, making use of the above:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/curl
+    cd curl
+    git checkout ECH-experimental
+    autoreconf -fi
+    export LD_LIBRARY_PATH=$HOME/code/openssl
+    LDFLAGS="-L$HOME/code/openssl" ./configure --with-ssl=$HOME/code/openssl --enable-ech --enable-httpsrr
+    ...lots of output...
+    WARNING: ech ECH HTTPSRR enabled but marked EXPERIMENTAL...
+    make
+    ...lots more output...
+```
+
+If you do not get that WARNING at the end of the ``configure`` command, then ECH
+is not enabled, so go back some steps and re-do whatever needs re-doing:-) If you
+want to debug curl then you should add ``--enable-debug`` to the ``configure``
+command.
+
+You may need to install some libraries to get ``configrure`` to
+work, e.g. I recently had to add  ``sudo apt install libpsl-dev``
+
+## Building with cmake
+
+This is not working cleanly yet, but to build with cmake:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/curl
+    cd curl
+    mkdir build
+    cd build
+    cmake -DOPENSSL_ROOT_DIR=$HOME/code/openssl -DUSE_ECH=1 -DUSE_HTTPSRR=1 -DUSE_MANUAL=1 ..
+    ...
+    make
+    ...
+    [85%] Generating ../curl.1
+    .../code/curl/docs/cmdline-opts::1:ERROR: unrecognized Multi: ''
+```
+
+The ``USE_MANUAL`` above avoids what seems an odd error with
+``tool_hugehelp.c`` The build still however fails when trying to make
+``docs/curl.1`` so I fixed that manually for now:
+
+```bash
+    cd $HOME/code/curl/build
+    $HOME/code/curl/docs/cmdline-opts/gen.pl mainpage $HOME/code/ $HOME/code/curl/docs/cmdline-opts/*.d >docs/curl.1
+    make
+    ...
+    [100%] Built target curl
+```
+
+We finally get a binary, and our ``tests/ech_test.sh`` script seems happy.
+
+## Using ECH and DoH
+
+Curl supports using DoH for A/AAAA lookups so it was relatively easy to add
+retrieval of HTTPS RRs in that situation. To use ECH and DoH together:
+
+```bash
+    cd $HOME/code/curl
+    LD_LIBRARY_PATH=$HOME/code/openssl ./src/curl --ech true --doh-url https://1.1.1.1/dns-query https://defo.ie/ech-check.php
+    ...
+    SSL_ECH_STATUS: success <img src="greentick-small.png" alt="good" /> <br/>
+    ...
+```
+
+The output snippet above is within the HTML for the webpage, when things work.
+
+The above works for these test sites:
+
+```bash
+    https://defo.ie/ech-check.php
+    https://draft-13.esni.defo.ie:8413/stats
+    https://draft-13.esni.defo.ie:8414/stats
+    https://crypto.cloudflare.com/cdn-cgi/trace
+    https://tls-ech.dev
+```
+
+We seem to have the basic thing functioning now. That list has 4 different
+server technologies, implemented by 3 different parties, and includes a case
+(the port 8414 server) where HelloRetryRequest (HRR) is forced.
+
+We currently support the following new curl command line arguments/options:
+
+- ``--ech <config>`` - the ``config`` value can be one of:
+    - ``false`` says to not attempt ECH
+    - ``true`` says to attempt ECH, if possible
+    - ``grease`` if attempting ECH is not possible, then send a GREASE ECH extension
+    - ``hard`` hard-fail the connection if ECH cannot be attempted
+    - ``ecl:<b64value>`` a base64 encoded ECHConfigList, rather than one accessed from the DNS
+    - ``pn:<name>`` over-ride the ``public_name`` from an ECHConfigList
+
+Note that in the above "attempt ECH" means the client emitting a TLS
+ClientHello with a "real" ECH extension, but that does not mean that the
+relevant server can succeed in decrypting, as things can fail for other
+reasons.
+
+## Supplying an ECHConfigList on the command line
+
+To supply the ECHConfigList on the command line, you might need a bit of
+cut-and-paste, e.g.:
+
+```bash
+    dig +short https defo.ie
+    1 . ipv4hint=213.108.108.101 ech=AED+DQA8PAAgACD8WhlS7VwEt5bf3lekhHvXrQBGDrZh03n/LsNtAodbUAAEAAEAAQANY292ZXIuZGVmby5pZQAA ipv6hint=2a00:c6c0:0:116:5::10
+```
+
+Then paste the base64 encoded ECHConfigList onto the curl command line:
+
+```bash
+    LD_LIBRARY_PATH=$HOME/code/openssl ./src/curl --ech ecl:AED+DQA8PAAgACD8WhlS7VwEt5bf3lekhHvXrQBGDrZh03n/LsNtAodbUAAEAAEAAQANY292ZXIuZGVmby5pZQAA https://defo.ie/ech-check.php
+    ...
+    SSL_ECH_STATUS: success <img src="greentick-small.png" alt="good" /> <br/>
+    ...
+```
+
+The output snippet above is within the HTML for the webpage.
+
+If you paste in the wrong ECHConfigList (it changes hourly for ``defo.ie``) you
+should get an error like this:
+
+```bash
+    LD_LIBRARY_PATH=$HOME/code/openssl ./src/curl -vvv --ech ecl:AED+DQA8yAAgACDRMQo+qYNsNRNj+vfuQfFIkrrUFmM4vogucxKj/4nzYgAEAAEAAQANY292ZXIuZGVmby5pZQAA https://defo.ie/ech-check.php
+    ...
+    * OpenSSL/3.2.0: error:0A00054B:SSL routines::ech required
+    ...
+```
+
+There is a reason to keep this command line option - for use before publishing
+the ECHConfigList in the DNS (e.g. as per the Internet-draft
+[A well-known URI for publishing ECHConfigList values](https://datatracker.ietf.org/doc/draft-ietf-tls-wkech/).
+
+If you do use a wrong ECHConfigList value, then the server might return a
+good value, via the ``retry_configs`` mechanism. You can see that value in
+the verbose output, e.g.:
+
+```bash
+    LD_LIBRARY_PATH=$HOME/code/openssl ./src/curl -vvv --ech ecl:AED+DQA8yAAgACDRMQo+qYNsNRNj+vfuQfFIkrrUFmM4vogucxKj/4nzYgAEAAEAAQANY292ZXIuZGVmby5pZQAA https://defo.ie/ech-check.php
+    ...
+* ECH: retry_configs AQD+DQA8DAAgACBvYqJy+Hgk33wh/ZLBzKSPgwxeop7gvojQzfASq7zeZQAEAAEAAQANY292ZXIuZGVmby5pZQAA/g0APEMAIAAgXkT5r4cYs8z19q5rdittyIX8gfQ3ENW4wj1fVoiJZBoABAABAAEADWNvdmVyLmRlZm8uaWUAAP4NADw2ACAAINXSE9EdXzEQIJZA7vpwCIQsWqsFohZARXChgPsnfI1kAAQAAQABAA1jb3Zlci5kZWZvLmllAAD+DQA8cQAgACASeiD5F+UoSnVoHvA2l1EifUVMFtbVZ76xwDqmMPraHQAEAAEAAQANY292ZXIuZGVmby5pZQAA
+* ECH: retry_configs for defo.ie from cover.defo.ie, 319
+    ...
+```
+
+At that point, you could copy the base64 encoded value above and try again.
+For now, this only works for the OpenSSL and boringssl builds.
+
+## Default settings
+
+Curl has various ways to configure default settings, e.g. in ``$HOME/.curlrc``,
+so one can set the DoH URL and enable ECH that way:
+
+```bash
+    cat ~/.curlrc
+    doh-url=https://one.one.one.one/dns-query
+    silent
+    ech=TRUE
+```
+
+Note that when you use the system's curl command (rather than our ECH-enabled
+build), it is liable to warn that ``ech`` is an unknown option. If that is an
+issue (e.g. if some script re-directs stdout and stderr somewhere) then adding
+the ``silent`` line above seems to be a good enough fix. (Though of
+course, yet another script could depend on non-silent behavior, so you may have
+to figure out what you prefer yourself.) That seems to have changed with the
+latest build, previously ``silent=TRUE`` was what I used in ``~/.curlrc`` but
+now that seems to cause a problem, so that the following line(s) are ignored.
+
+If you want to always use our OpenSSL build you can set ``LD_LIBRARY_PATH``
```

</details>

---
#### #135 — @bagder ★ High-Quality

- **File:** `docs/libcurl/opts/CURLOPT_ECH.md`
- **Line:** 10
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561191444
- **Posted:** 2024-04-11T15:06:39Z

<details open>
<summary><b>Original (English)</b></summary>

This is `TLS` rather than `HTTPS`, isn't it? Is there anything preventing ECH from being used with other TLS based protocols?

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,72 @@
+---
+c: Copyright (C) Daniel Stenberg, <daniel.se>, et al.
+SPDX-License-Identifier: curl
+Title: CURLOPT_ECH
+Section: 3
+Source: libcurl
+See-also:
+  - CURLOPT_DOH_URL (3)
+Protocol:
+  - HTTPS
```

</details>

---
#### #136 — @bagder

- **File:** `docs/libcurl/opts/CURLOPT_ECH.md`
- **Line:** 68
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561196075
- **Posted:** 2024-04-11T15:09:46Z

<details open>
<summary><b>Original (English)</b></summary>

We might get it into 8.8.0 if we are fast enough!

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,72 @@
+---
+c: Copyright (C) Daniel Stenberg, <daniel.se>, et al.
+SPDX-License-Identifier: curl
+Title: CURLOPT_ECH
+Section: 3
+Source: libcurl
+See-also:
+  - CURLOPT_DOH_URL (3)
+Protocol:
+  - HTTPS
+---
+
+# NAME
+
+CURLOPT_ECH - configuration for Encrypted Client Hello
+
+# SYNOPSIS
+
+~~~c
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+~~~
+
+# DESCRIPTION
+
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
+
+## false
+Turns off ECH.
+## grease
+Instructs client to emit a GREASE ECH extension.
+(The connection fails if ECH is attempted but fails.)
+## true
+Instructs client to attempt ECH, if possible, but to not fail if attempting ECH is not possible.
+## hard
+Instructs client to attempt ECH and fail if if attempting ECH is not possible.
+## ecl:\<base64-value\>
+If the string starts with "ecl:" then the remainder of the string should be a base64-encoded
+ECHConfigList that is used for ECH rather than attempting to download such a value from
+the DNS.
+## pn:\<name\>
+If the string starts with "pn:" then the remainder of the string should be a DNS/hostname
+that is used to over-ride the public_name field of the ECHConfigList that is used
+for ECH.
+
+# DEFAULT
+
+NULL, meaning ECH is disabled.
+
+# EXAMPLE
+
+~~~c
+CURL *curl = curl_easy_init();
+
+const char *config ="ecl:AED+DQA87wAgACB/RuzUCsW3uBbSFI7mzD63TUXpI8sGDTnFTbFCDpa+CAAEAAEAAQANY292ZXIuZGVmby5pZQAA";
+if(curl) {
+  curl_easy_setopt(curl, CURLOPT_ECH, config);
+  curl_easy_perform(curl);
+}
+~~~
+
+
+# AVAILABILITY
+
+Added in 8.6.0
```

</details>

---
#### #137 — @bagder ★ High-Quality

- **File:** `docs/libcurl/symbols-in-versions`
- **Line:** 343
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561196524
- **Posted:** 2024-04-11T15:10:06Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
CURLE_ECH_REQUIRED              8.8.0
```
This change can also be applied on a few more places.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -340,6 +340,7 @@ CURLE_URL_MALFORMAT_USER        7.1           7.17.0
 CURLE_USE_SSL_FAILED            7.17.0
 CURLE_WEIRD_SERVER_REPLY        7.51.0
 CURLE_WRITE_ERROR               7.1
+CURLE_ECH_REQUIRED              8.6.1
```

</details>

---
#### #138 — @bagder ★ High-Quality

- **File:** `docs/cmdline-opts/ech.md`
- **Line:** 21
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1561209077
- **Posted:** 2024-04-11T15:18:56Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
Specifies how to do ECH (Encrypted Client Hello).
```

What happens on multiple uses is already inserted by the managen tool.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,56 @@
+---
+c: Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+SPDX-License-Identifier: curl
+Long: ech
+Arg: <config>
+Help: Configure Encrypted Client Hello (ECH) for use with the TLS session
+Added: 8.6.1
+Category: tls ECH
+Multi: single
+See-also:
+  - doh-url
+Example:
+  - --ech true $URL
+---
+
+# `--ech`
+
+When multiple ``--ech`` options are supplied then the most-recent value for
+true/false/hard/grease value is used, as is the most-recent
+``ecl:\<b64string\>`` value, and ``pn:\<name\>`` value, if either of those were
+provided.
```

</details>

---
#### #139 — @sftcd

- **File:** `docs/ECH.md`
- **Line:** 39
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1562495650
- **Posted:** 2024-04-12T12:40:01Z

<details open>
<summary><b>Original (English)</b></summary>

indeed - now fixed locally (will commit in a bit)

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,499 @@
+<!--
+Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+
+SPDX-License-Identifier: curl
+-->
+
+# Building curl with HTTPS-RR and ECH support
+
+We've added support for ECH to a recent curl build. That can use HTTPS RRs
+published in the DNS, if curl is using DoH, or else can accept the relevant
+ECHConfigList values from the command line. That works with OpenSSL,
+WolfSSL or boringssl as the TLS provider, depending on how you build curl.
+
+This has not been tested. DO NOT USE.
+
+This should however provide enough of a proof-of-concept to prompt an informed
+discussion about a good path forward for ECH support in curl, when using
+OpenSSL, or other TLS libraries, as those add ECH support.
+
+## OpenSSL Build
+
+To build our ECH-enabled OpenSSL fork:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/openssl
+    cd openssl
+    git checkout ECH-draft-13c
+    ./config
+    ...stuff...
+    make -j8
+    ...stuff (maybe go for coffee)...
+```
+
+To build our ECH-enabled curl fork, making use of the above:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/curl
```

</details>

---
#### #140 — @sftcd

- **File:** `docs/ECH.md`
- **Line:** 57
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1562496392
- **Posted:** 2024-04-12T12:40:41Z

<details open>
<summary><b>Original (English)</b></summary>

sure, deleted (will commit in a bit)

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,499 @@
+<!--
+Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+
+SPDX-License-Identifier: curl
+-->
+
+# Building curl with HTTPS-RR and ECH support
+
+We've added support for ECH to a recent curl build. That can use HTTPS RRs
+published in the DNS, if curl is using DoH, or else can accept the relevant
+ECHConfigList values from the command line. That works with OpenSSL,
+WolfSSL or boringssl as the TLS provider, depending on how you build curl.
+
+This has not been tested. DO NOT USE.
+
+This should however provide enough of a proof-of-concept to prompt an informed
+discussion about a good path forward for ECH support in curl, when using
+OpenSSL, or other TLS libraries, as those add ECH support.
+
+## OpenSSL Build
+
+To build our ECH-enabled OpenSSL fork:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/openssl
+    cd openssl
+    git checkout ECH-draft-13c
+    ./config
+    ...stuff...
+    make -j8
+    ...stuff (maybe go for coffee)...
+```
+
+To build our ECH-enabled curl fork, making use of the above:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/curl
+    cd curl
+    git checkout ECH-experimental
+    autoreconf -fi
+    export LD_LIBRARY_PATH=$HOME/code/openssl
+    LDFLAGS="-L$HOME/code/openssl" ./configure --with-ssl=$HOME/code/openssl --enable-ech --enable-httpsrr
+    ...lots of output...
+    WARNING: ech ECH HTTPSRR enabled but marked EXPERIMENTAL...
+    make
+    ...lots more output...
+```
+
+If you do not get that WARNING at the end of the ``configure`` command, then ECH
+is not enabled, so go back some steps and re-do whatever needs re-doing:-) If you
+want to debug curl then you should add ``--enable-debug`` to the ``configure``
+command.
+
+You may need to install some libraries to get ``configrure`` to
+work, e.g. I recently had to add  ``sudo apt install libpsl-dev``
```

</details>

---
#### #141 — @sftcd

- **File:** `docs/ECH.md`
- **Line:** 65
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1562497920
- **Posted:** 2024-04-12T12:42:07Z

<details open>
<summary><b>Original (English)</b></summary>

as above

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,499 @@
+<!--
+Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+
+SPDX-License-Identifier: curl
+-->
+
+# Building curl with HTTPS-RR and ECH support
+
+We've added support for ECH to a recent curl build. That can use HTTPS RRs
+published in the DNS, if curl is using DoH, or else can accept the relevant
+ECHConfigList values from the command line. That works with OpenSSL,
+WolfSSL or boringssl as the TLS provider, depending on how you build curl.
+
+This has not been tested. DO NOT USE.
+
+This should however provide enough of a proof-of-concept to prompt an informed
+discussion about a good path forward for ECH support in curl, when using
+OpenSSL, or other TLS libraries, as those add ECH support.
+
+## OpenSSL Build
+
+To build our ECH-enabled OpenSSL fork:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/openssl
+    cd openssl
+    git checkout ECH-draft-13c
+    ./config
+    ...stuff...
+    make -j8
+    ...stuff (maybe go for coffee)...
+```
+
+To build our ECH-enabled curl fork, making use of the above:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/curl
+    cd curl
+    git checkout ECH-experimental
+    autoreconf -fi
+    export LD_LIBRARY_PATH=$HOME/code/openssl
+    LDFLAGS="-L$HOME/code/openssl" ./configure --with-ssl=$HOME/code/openssl --enable-ech --enable-httpsrr
+    ...lots of output...
+    WARNING: ech ECH HTTPSRR enabled but marked EXPERIMENTAL...
+    make
+    ...lots more output...
+```
+
+If you do not get that WARNING at the end of the ``configure`` command, then ECH
+is not enabled, so go back some steps and re-do whatever needs re-doing:-) If you
+want to debug curl then you should add ``--enable-debug`` to the ``configure``
+command.
+
+You may need to install some libraries to get ``configrure`` to
+work, e.g. I recently had to add  ``sudo apt install libpsl-dev``
+
+## Building with cmake
+
+This is not working cleanly yet, but to build with cmake:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/curl
```

</details>

---
#### #142 — @sftcd ★ High-Quality

- **File:** `docs/libcurl/opts/CURLOPT_ECH.md`
- **Line:** 68
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1562529663
- **Posted:** 2024-04-12T13:09:58Z

<details open>
<summary><b>Original (English)</b></summary>

Ack, and that'd be great. What's the rough timeline for "fast enough"? I'm happy to try meet it anyway, whatever it is:-)

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,72 @@
+---
+c: Copyright (C) Daniel Stenberg, <daniel.se>, et al.
+SPDX-License-Identifier: curl
+Title: CURLOPT_ECH
+Section: 3
+Source: libcurl
+See-also:
+  - CURLOPT_DOH_URL (3)
+Protocol:
+  - HTTPS
+---
+
+# NAME
+
+CURLOPT_ECH - configuration for Encrypted Client Hello
+
+# SYNOPSIS
+
+~~~c
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+~~~
+
+# DESCRIPTION
+
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
+
+## false
+Turns off ECH.
+## grease
+Instructs client to emit a GREASE ECH extension.
+(The connection fails if ECH is attempted but fails.)
+## true
+Instructs client to attempt ECH, if possible, but to not fail if attempting ECH is not possible.
+## hard
+Instructs client to attempt ECH and fail if if attempting ECH is not possible.
+## ecl:\<base64-value\>
+If the string starts with "ecl:" then the remainder of the string should be a base64-encoded
+ECHConfigList that is used for ECH rather than attempting to download such a value from
+the DNS.
+## pn:\<name\>
+If the string starts with "pn:" then the remainder of the string should be a DNS/hostname
+that is used to over-ride the public_name field of the ECHConfigList that is used
+for ECH.
+
+# DEFAULT
+
+NULL, meaning ECH is disabled.
+
+# EXAMPLE
+
+~~~c
+CURL *curl = curl_easy_init();
+
+const char *config ="ecl:AED+DQA87wAgACB/RuzUCsW3uBbSFI7mzD63TUXpI8sGDTnFTbFCDpa+CAAEAAEAAQANY292ZXIuZGVmby5pZQAA";
+if(curl) {
+  curl_easy_setopt(curl, CURLOPT_ECH, config);
+  curl_easy_perform(curl);
+}
+~~~
+
+
+# AVAILABILITY
+
+Added in 8.6.0
```

</details>

---
#### #143 — @sftcd

- **File:** `docs/libcurl/symbols-in-versions`
- **Line:** 343
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1562579821
- **Posted:** 2024-04-12T13:46:53Z

<details open>
<summary><b>Original (English)</b></summary>

ack, fixed locally (will commit in a bit)

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -340,6 +340,7 @@ CURLE_URL_MALFORMAT_USER        7.1           7.17.0
 CURLE_USE_SSL_FAILED            7.17.0
 CURLE_WEIRD_SERVER_REPLY        7.51.0
 CURLE_WRITE_ERROR               7.1
+CURLE_ECH_REQUIRED              8.6.1
```

</details>

---
#### #144 — @sftcd

- **File:** `docs/ECH.md`
- **Line:** 241
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1562580401
- **Posted:** 2024-04-12T13:47:18Z

<details open>
<summary><b>Original (English)</b></summary>

changed locally (will commit in a bit)

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,499 @@
+<!--
+Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+
+SPDX-License-Identifier: curl
+-->
+
+# Building curl with HTTPS-RR and ECH support
+
+We've added support for ECH to a recent curl build. That can use HTTPS RRs
+published in the DNS, if curl is using DoH, or else can accept the relevant
+ECHConfigList values from the command line. That works with OpenSSL,
+WolfSSL or boringssl as the TLS provider, depending on how you build curl.
+
+This has not been tested. DO NOT USE.
+
+This should however provide enough of a proof-of-concept to prompt an informed
+discussion about a good path forward for ECH support in curl, when using
+OpenSSL, or other TLS libraries, as those add ECH support.
+
+## OpenSSL Build
+
+To build our ECH-enabled OpenSSL fork:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/openssl
+    cd openssl
+    git checkout ECH-draft-13c
+    ./config
+    ...stuff...
+    make -j8
+    ...stuff (maybe go for coffee)...
+```
+
+To build our ECH-enabled curl fork, making use of the above:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/curl
+    cd curl
+    git checkout ECH-experimental
+    autoreconf -fi
+    export LD_LIBRARY_PATH=$HOME/code/openssl
+    LDFLAGS="-L$HOME/code/openssl" ./configure --with-ssl=$HOME/code/openssl --enable-ech --enable-httpsrr
+    ...lots of output...
+    WARNING: ech ECH HTTPSRR enabled but marked EXPERIMENTAL...
+    make
+    ...lots more output...
+```
+
+If you do not get that WARNING at the end of the ``configure`` command, then ECH
+is not enabled, so go back some steps and re-do whatever needs re-doing:-) If you
+want to debug curl then you should add ``--enable-debug`` to the ``configure``
+command.
+
+You may need to install some libraries to get ``configrure`` to
+work, e.g. I recently had to add  ``sudo apt install libpsl-dev``
+
+## Building with cmake
+
+This is not working cleanly yet, but to build with cmake:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/curl
+    cd curl
+    mkdir build
+    cd build
+    cmake -DOPENSSL_ROOT_DIR=$HOME/code/openssl -DUSE_ECH=1 -DUSE_HTTPSRR=1 -DUSE_MANUAL=1 ..
+    ...
+    make
+    ...
+    [85%] Generating ../curl.1
+    .../code/curl/docs/cmdline-opts::1:ERROR: unrecognized Multi: ''
+```
+
+The ``USE_MANUAL`` above avoids what seems an odd error with
+``tool_hugehelp.c`` The build still however fails when trying to make
+``docs/curl.1`` so I fixed that manually for now:
+
+```bash
+    cd $HOME/code/curl/build
+    $HOME/code/curl/docs/cmdline-opts/gen.pl mainpage $HOME/code/ $HOME/code/curl/docs/cmdline-opts/*.d >docs/curl.1
+    make
+    ...
+    [100%] Built target curl
+```
+
+We finally get a binary, and our ``tests/ech_test.sh`` script seems happy.
+
+## Using ECH and DoH
+
+Curl supports using DoH for A/AAAA lookups so it was relatively easy to add
+retrieval of HTTPS RRs in that situation. To use ECH and DoH together:
+
+```bash
+    cd $HOME/code/curl
+    LD_LIBRARY_PATH=$HOME/code/openssl ./src/curl --ech true --doh-url https://1.1.1.1/dns-query https://defo.ie/ech-check.php
+    ...
+    SSL_ECH_STATUS: success <img src="greentick-small.png" alt="good" /> <br/>
+    ...
+```
+
+The output snippet above is within the HTML for the webpage, when things work.
+
+The above works for these test sites:
+
+```bash
+    https://defo.ie/ech-check.php
+    https://draft-13.esni.defo.ie:8413/stats
+    https://draft-13.esni.defo.ie:8414/stats
+    https://crypto.cloudflare.com/cdn-cgi/trace
+    https://tls-ech.dev
+```
+
+We seem to have the basic thing functioning now. That list has 4 different
+server technologies, implemented by 3 different parties, and includes a case
+(the port 8414 server) where HelloRetryRequest (HRR) is forced.
+
+We currently support the following new curl command line arguments/options:
+
+- ``--ech <config>`` - the ``config`` value can be one of:
+    - ``false`` says to not attempt ECH
+    - ``true`` says to attempt ECH, if possible
+    - ``grease`` if attempting ECH is not possible, then send a GREASE ECH extension
+    - ``hard`` hard-fail the connection if ECH cannot be attempted
+    - ``ecl:<b64value>`` a base64 encoded ECHConfigList, rather than one accessed from the DNS
+    - ``pn:<name>`` over-ride the ``public_name`` from an ECHConfigList
+
+Note that in the above "attempt ECH" means the client emitting a TLS
+ClientHello with a "real" ECH extension, but that does not mean that the
+relevant server can succeed in decrypting, as things can fail for other
+reasons.
+
+## Supplying an ECHConfigList on the command line
+
+To supply the ECHConfigList on the command line, you might need a bit of
+cut-and-paste, e.g.:
+
+```bash
+    dig +short https defo.ie
+    1 . ipv4hint=213.108.108.101 ech=AED+DQA8PAAgACD8WhlS7VwEt5bf3lekhHvXrQBGDrZh03n/LsNtAodbUAAEAAEAAQANY292ZXIuZGVmby5pZQAA ipv6hint=2a00:c6c0:0:116:5::10
+```
+
+Then paste the base64 encoded ECHConfigList onto the curl command line:
+
+```bash
+    LD_LIBRARY_PATH=$HOME/code/openssl ./src/curl --ech ecl:AED+DQA8PAAgACD8WhlS7VwEt5bf3lekhHvXrQBGDrZh03n/LsNtAodbUAAEAAEAAQANY292ZXIuZGVmby5pZQAA https://defo.ie/ech-check.php
+    ...
+    SSL_ECH_STATUS: success <img src="greentick-small.png" alt="good" /> <br/>
+    ...
+```
+
+The output snippet above is within the HTML for the webpage.
+
+If you paste in the wrong ECHConfigList (it changes hourly for ``defo.ie``) you
+should get an error like this:
+
+```bash
+    LD_LIBRARY_PATH=$HOME/code/openssl ./src/curl -vvv --ech ecl:AED+DQA8yAAgACDRMQo+qYNsNRNj+vfuQfFIkrrUFmM4vogucxKj/4nzYgAEAAEAAQANY292ZXIuZGVmby5pZQAA https://defo.ie/ech-check.php
+    ...
+    * OpenSSL/3.2.0: error:0A00054B:SSL routines::ech required
+    ...
+```
+
+There is a reason to keep this command line option - for use before publishing
+the ECHConfigList in the DNS (e.g. as per the Internet-draft
+[A well-known URI for publishing ECHConfigList values](https://datatracker.ietf.org/doc/draft-ietf-tls-wkech/).
+
+If you do use a wrong ECHConfigList value, then the server might return a
+good value, via the ``retry_configs`` mechanism. You can see that value in
+the verbose output, e.g.:
+
+```bash
+    LD_LIBRARY_PATH=$HOME/code/openssl ./src/curl -vvv --ech ecl:AED+DQA8yAAgACDRMQo+qYNsNRNj+vfuQfFIkrrUFmM4vogucxKj/4nzYgAEAAEAAQANY292ZXIuZGVmby5pZQAA https://defo.ie/ech-check.php
+    ...
+* ECH: retry_configs AQD+DQA8DAAgACBvYqJy+Hgk33wh/ZLBzKSPgwxeop7gvojQzfASq7zeZQAEAAEAAQANY292ZXIuZGVmby5pZQAA/g0APEMAIAAgXkT5r4cYs8z19q5rdittyIX8gfQ3ENW4wj1fVoiJZBoABAABAAEADWNvdmVyLmRlZm8uaWUAAP4NADw2ACAAINXSE9EdXzEQIJZA7vpwCIQsWqsFohZARXChgPsnfI1kAAQAAQABAA1jb3Zlci5kZWZvLmllAAD+DQA8cQAgACASeiD5F+UoSnVoHvA2l1EifUVMFtbVZ76xwDqmMPraHQAEAAEAAQANY292ZXIuZGVmby5pZQAA
+* ECH: retry_configs for defo.ie from cover.defo.ie, 319
+    ...
+```
+
+At that point, you could copy the base64 encoded value above and try again.
+For now, this only works for the OpenSSL and boringssl builds.
+
+## Default settings
+
+Curl has various ways to configure default settings, e.g. in ``$HOME/.curlrc``,
+so one can set the DoH URL and enable ECH that way:
+
+```bash
+    cat ~/.curlrc
+    doh-url=https://one.one.one.one/dns-query
+    silent
+    ech=TRUE
+```
+
+Note that when you use the system's curl command (rather than our ECH-enabled
+build), it is liable to warn that ``ech`` is an unknown option. If that is an
+issue (e.g. if some script re-directs stdout and stderr somewhere) then adding
+the ``silent`` line above seems to be a good enough fix. (Though of
+course, yet another script could depend on non-silent behavior, so you may have
+to figure out what you prefer yourself.) That seems to have changed with the
+latest build, previously ``silent=TRUE`` was what I used in ``~/.curlrc`` but
+now that seems to cause a problem, so that the following line(s) are ignored.
+
+If you want to always use our OpenSSL build you can set ``LD_LIBRARY_PATH``
+in the environment:
+
+```bash
+    export LD_LIBRARY_PATH=$HOME/code/openssl
+```
+
+Note that when you do that, there can be a mismatch between OpenSSL versions
+for applications that check that. A ``git push`` for example fails so you
+should unset ``LD_LIBRARY_PATH`` before doing that or use a different shell.
+
+```bash
+    git push
+    OpenSSL version mismatch. Built against 30000080, you have 30200000
+    ...
+```
+
+With all that setup as above the command line gets simpler:
+
+```bash
+    ./src/curl https://defo.ie/ech-check.php
+    ...
+    SSL_ECH_STATUS: success <img src="greentick-small.png" alt="good" /> <br/>
+    ...
+```
+
+The ``--ech true`` option is opportunistic, so tries to do ECH but does not fail if
+the client for example cannot find any ECHConfig values. The ``--ech hard``
+option hard-fails if there is no ECHConfig found in DNS, so for now, that is not
+a good option to set as a default.
+
+## Code changes for ECH support when using DoH
+
+All code changes are in a new ``ECH-experimental`` branch of our fork
+([here](https://github.com/sftcd/curl/tree/ECH-experimental)) and are
+``#ifdef`` protected via ``USE_ECH`` or ``USE_HTTPSRR``:
```

</details>

---
#### #145 — @bagder ★ High-Quality

- **File:** `docs/libcurl/opts/CURLOPT_ECH.md`
- **Line:** 68
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1562817217
- **Posted:** 2024-04-12T16:35:32Z

<details open>
<summary><b>Original (English)</b></summary>

The feature window closes on April 27 for this cycle. So we have two long weeks! :grinning:

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,72 @@
+---
+c: Copyright (C) Daniel Stenberg, <daniel.se>, et al.
+SPDX-License-Identifier: curl
+Title: CURLOPT_ECH
+Section: 3
+Source: libcurl
+See-also:
+  - CURLOPT_DOH_URL (3)
+Protocol:
+  - HTTPS
+---
+
+# NAME
+
+CURLOPT_ECH - configuration for Encrypted Client Hello
+
+# SYNOPSIS
+
+~~~c
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+~~~
+
+# DESCRIPTION
+
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
+
+## false
+Turns off ECH.
+## grease
+Instructs client to emit a GREASE ECH extension.
+(The connection fails if ECH is attempted but fails.)
+## true
+Instructs client to attempt ECH, if possible, but to not fail if attempting ECH is not possible.
+## hard
+Instructs client to attempt ECH and fail if if attempting ECH is not possible.
+## ecl:\<base64-value\>
+If the string starts with "ecl:" then the remainder of the string should be a base64-encoded
+ECHConfigList that is used for ECH rather than attempting to download such a value from
+the DNS.
+## pn:\<name\>
+If the string starts with "pn:" then the remainder of the string should be a DNS/hostname
+that is used to over-ride the public_name field of the ECHConfigList that is used
+for ECH.
+
+# DEFAULT
+
+NULL, meaning ECH is disabled.
+
+# EXAMPLE
+
+~~~c
+CURL *curl = curl_easy_init();
+
+const char *config ="ecl:AED+DQA87wAgACB/RuzUCsW3uBbSFI7mzD63TUXpI8sGDTnFTbFCDpa+CAAEAAEAAQANY292ZXIuZGVmby5pZQAA";
+if(curl) {
+  curl_easy_setopt(curl, CURLOPT_ECH, config);
+  curl_easy_perform(curl);
+}
+~~~
+
+
+# AVAILABILITY
+
+Added in 8.6.0
```

</details>

---
#### #146 — @sftcd ★ High-Quality

- **File:** `docs/libcurl/opts/CURLOPT_ECH.md`
- **Line:** 10
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1562961421
- **Posted:** 2024-04-12T17:57:22Z

<details open>
<summary><b>Original (English)</b></summary>

Sure, I'll make it say "TLS" and "OpenSSL, boringssl, WolfSSL" and try craft text to explain the actual status. I guess that's ok as it'd also appear as experimental on the web page you mention? Or can say that in text.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,72 @@
+---
+c: Copyright (C) Daniel Stenberg, <daniel.se>, et al.
+SPDX-License-Identifier: curl
+Title: CURLOPT_ECH
+Section: 3
+Source: libcurl
+See-also:
+  - CURLOPT_DOH_URL (3)
+Protocol:
+  - HTTPS
```

</details>

---
#### #147 — @sftcd ★ High-Quality

- **File:** `lib/urldata.h`
- **Line:** 64
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1563120834
- **Posted:** 2024-04-12T19:58:46Z

<details open>
<summary><b>Original (English)</b></summary>

yep, a bitmask is right here - you can definitely get e.g. "hard" and have an ECHConfig provided from the command line (CLA_CFG). Will change to (1<<2) etc.

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -55,6 +55,15 @@
 
 struct curl_trc_featt;
 
+#ifdef USE_ECH
+/* CURLECH_ bits for the tls_ech option */
+# define CURLECH_DISABLE    0
+# define CURLECH_GREASE     1
+# define CURLECH_ENABLE     2
+# define CURLECH_HARD       3
+# define CURLECH_CLA_CFG    4
```

</details>

---
#### #148 — @sftcd ★ High-Quality

- **File:** `lib/setopt.c`
- **Line:** 3162
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1563251671
- **Posted:** 2024-04-12T21:49:11Z

<details open>
<summary><b>Original (English)</b></summary>

fair 'nuff - changed to case sensitive 

The ``plen == 5`` stuff is just belt'n'braces - prefer wearing those when parsing inputs:-)

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -3141,6 +3141,49 @@ CURLcode Curl_vsetopt(struct Curl_easy *data, CURLoption option, va_list param)
     data->set.ws_raw_mode = raw;
     break;
   }
+#endif
+#ifdef USE_ECH
+  case CURLOPT_ECH: {
+    size_t plen = 0;
+
+    argptr = va_arg(param, char *);
+    if(!argptr) {
+      data->set.tls_ech = CURLECH_DISABLE;
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      return result;
+    }
+    plen = strlen(argptr);
+    if(plen > CURL_MAX_INPUT_LENGTH) {
+      data->set.tls_ech = CURLECH_DISABLE;
+      result = CURLE_BAD_FUNCTION_ARGUMENT;
+      return result;
+    }
+    /* set tls_ech flag value, preserving CLA_CFG bit */
+    if(plen == 5 && strcasecompare(argptr, "FALSE"))
```

</details>

---
#### #149 — @sftcd

- **File:** `docs/ECH.md`
- **Line:** 44
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1564081300
- **Posted:** 2024-04-13T14:59:48Z

<details open>
<summary><b>Original (English)</b></summary>

tried that just now but didn't immediately work, will come back to it

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,499 @@
+<!--
+Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+
+SPDX-License-Identifier: curl
+-->
+
+# Building curl with HTTPS-RR and ECH support
+
+We've added support for ECH to a recent curl build. That can use HTTPS RRs
+published in the DNS, if curl is using DoH, or else can accept the relevant
+ECHConfigList values from the command line. That works with OpenSSL,
+WolfSSL or boringssl as the TLS provider, depending on how you build curl.
+
+This has not been tested. DO NOT USE.
+
+This should however provide enough of a proof-of-concept to prompt an informed
+discussion about a good path forward for ECH support in curl, when using
+OpenSSL, or other TLS libraries, as those add ECH support.
+
+## OpenSSL Build
+
+To build our ECH-enabled OpenSSL fork:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/openssl
+    cd openssl
+    git checkout ECH-draft-13c
+    ./config
+    ...stuff...
+    make -j8
+    ...stuff (maybe go for coffee)...
+```
+
+To build our ECH-enabled curl fork, making use of the above:
+
+```bash
+    cd $HOME/code
+    git clone https://github.com/sftcd/curl
+    cd curl
+    git checkout ECH-experimental
+    autoreconf -fi
+    export LD_LIBRARY_PATH=$HOME/code/openssl
+    LDFLAGS="-L$HOME/code/openssl" ./configure --with-ssl=$HOME/code/openssl --enable-ech --enable-httpsrr
```

</details>

---
#### #150 — @sftcd

- **File:** `docs/libcurl/opts/CURLOPT_ECH.md`
- **Line:** 10
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1564084433
- **Posted:** 2024-04-13T15:05:59Z

<details open>
<summary><b>Original (English)</b></summary>

made that change, will push shortly

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,72 @@
+---
+c: Copyright (C) Daniel Stenberg, <daniel.se>, et al.
+SPDX-License-Identifier: curl
+Title: CURLOPT_ECH
+Section: 3
+Source: libcurl
+See-also:
+  - CURLOPT_DOH_URL (3)
+Protocol:
+  - HTTPS
```

</details>

---
#### #151 — @sftcd

- **File:** `docs/libcurl/opts/CURLOPT_ECH.md`
- **Line:** 42
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1564084539
- **Posted:** 2024-04-13T15:06:16Z

<details open>
<summary><b>Original (English)</b></summary>

this is still TBD

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,72 @@
+---
+c: Copyright (C) Daniel Stenberg, <daniel.se>, et al.
+SPDX-License-Identifier: curl
+Title: CURLOPT_ECH
+Section: 3
+Source: libcurl
+See-also:
+  - CURLOPT_DOH_URL (3)
+Protocol:
+  - HTTPS
+---
+
+# NAME
+
+CURLOPT_ECH - configuration for Encrypted Client Hello
+
+# SYNOPSIS
+
+~~~c
+#include <curl/curl.h>
+
+CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ECH, char *config);
+~~~
+
+# DESCRIPTION
+
+Pass a string that specifies configuration details for ECH.
+In all cases, if ECH is attempted, it may fail for various reasons.
+The keywords supported are:
```

</details>

---
#### #152 — @sftcd

- **File:** `lib/connect.c`
- **Line:** 701
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1564119215
- **Posted:** 2024-04-13T16:16:50Z

<details open>
<summary><b>Original (English)</b></summary>

that seems to have gotten fixed along the way

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -693,7 +693,12 @@ static CURLcode is_connected(struct Curl_cfilter *cf,
   for(i = 0; i < sizeof(ctx->baller)/sizeof(ctx->baller[0]); i++) {
     struct eyeballer *baller = ctx->baller[i];
     CURL_TRC_CF(data, cf, "%s assess started=%d, result=%d",
+#ifdef USE_HTTPSRR
+                /* not an HTTPS RR issue but may as well fix */
+                baller?baller->name:"NULL",
+#else
                 baller?baller->name:NULL,
+#endif
```

</details>

---
#### #153 — @bagder

- **File:** `docs/cmdline-opts/ech.md`
- **Line:** 7
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1565970240
- **Posted:** 2024-04-15T15:18:51Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
Added: 8.8.0
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,53 @@
+---
+c: Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+SPDX-License-Identifier: curl
+Long: ech
+Arg: <config>
+Help: Configure Encrypted Client Hello (ECH) for use with the TLS session
+Added: 8.6.1
```

</details>

---
#### #154 — @bagder

- **File:** `docs/options-in-versions`
- **Line:** 58
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1565971031
- **Posted:** 2024-04-15T15:19:22Z

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
--ech                                8.8.0
```

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -55,6 +55,7 @@
 --doh-insecure                       7.76.0
 --doh-url                            7.62.0
 --dump-header (-D)                   5.7
+--ech                                8.6.1
```

</details>

---
#### #155 — @bagder

- **File:** `docs/cmdline-opts/ech.md`
- **Line:** 8
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1565972394
- **Posted:** 2024-04-15T15:20:24Z

<details open>
<summary><b>Original (English)</b></summary>

I think you can also add a line like this:

`Protocols: HTTPS`

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,53 @@
+---
+c: Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+SPDX-License-Identifier: curl
+Long: ech
+Arg: <config>
+Help: Configure Encrypted Client Hello (ECH) for use with the TLS session
+Added: 8.6.1
+Category: tls ECH
```

</details>

---
#### #156 — @sftcd

- **File:** `docs/cmdline-opts/ech.md`
- **Line:** 8
- **Comment URL:** https://github.com/curl/curl/pull/11922#discussion_r1565998357
- **Posted:** 2024-04-15T15:39:29Z

<details open>
<summary><b>Original (English)</b></summary>

just did that

</details>

<details>
<summary><b>Diff Context</b></summary>

```diff
@@ -0,0 +1,53 @@
+---
+c: Copyright (C) Daniel Stenberg, <daniel@haxx.se>, et al.
+SPDX-License-Identifier: curl
+Long: ech
+Arg: <config>
+Help: Configure Encrypted Client Hello (ECH) for use with the TLS session
+Added: 8.6.1
+Category: tls ECH
```

</details>


### ★ High-Quality

*61 comments*

These comments are longer or contain substantive review keywords.

#### HQ-1 — @bagder [Documentation]

- https://github.com/curl/curl/pull/11922#pullrequestreview-1691770966

<details open>
<summary><b>Original (English)</b></summary>

A bunch of comments of mine. Most of them are plain *opinions* so do take them as proposals, not strict requirements.

</details>


#### HQ-2 — @bagder [Other]

- File: `include/curl/curl.h`
- Line: 2221
- https://github.com/curl/curl/pull/11922#discussion_r1335723713

<details open>
<summary><b>Original (English)</b></summary>

These two could be combined into a single option quite easily and comfortable with a bitmask, right?

</details>


#### HQ-3 — @bagder [Naming]

- File: `include/curl/curl.h`
- Line: 3082
- https://github.com/curl/curl/pull/11922#discussion_r1335725793

<details open>
<summary><b>Original (English)</b></summary>

This is a public struct, you cannot change it like this.

The man page also says:

> The  use of this field is deprecated: use `feature_names` instead. The feature names description below lists the associated bits.

</details>


#### HQ-4 — @bagder [Other]

- File: `lib/doh.c`
- Line: 203
- https://github.com/curl/curl/pull/11922#discussion_r1335728472

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
    *ptr++ = BIN2HEXDIGIT(buf[j] >> 4);
    *ptr++ = BIN2HEXDIGIT(buf[j] & 0x0f);
```

Personally I find that better showing that we are rotating and masking out bits.

</details>


#### HQ-5 — @bagder [Bug]

- File: `lib/doh.c`
- Line: 198
- https://github.com/curl/curl/pull/11922#discussion_r1335731548

<details open>
<summary><b>Original (English)</b></summary>

I don't think the tab should be there. We don't use tabs anywhere else in infof() calls. This goes for the other infof() calls as well.

Since this is more of an internal error than anything else, does it really need an error message at all?

</details>


#### HQ-6 — @bagder [Bug]

- File: `lib/doh.c`
- Line: 457
- https://github.com/curl/curl/pull/11922#discussion_r1335735228

<details open>
<summary><b>Original (English)</b></summary>

The port number will be legit, no need to `% 0xffff` it. Which is wrong anyway since 0xffff is a legitimate port number.

Also: I prefer using `aprintf()` directly for things like this instead of calloc + msnprintf, as then you don't have to calculate the max space like this.

</details>


#### HQ-7 — @bagder [Naming]

- File: `lib/doh.c`
- Line: 1318
- https://github.com/curl/curl/pull/11922#discussion_r1335746500

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
      CURLcode result;
```

We try to use the variable name `result` for the generic local variable that holds return code from functions returning `CURLcode`.

</details>


#### HQ-8 — @bagder [Other]

- File: `lib/doh.c`
- Line: 1321
- https://github.com/curl/curl/pull/11922#discussion_r1335747188

<details open>
<summary><b>Original (English)</b></summary>

We typically check for errors without comparing and just do it if `result` is non-zero:

```suggestion
      if(result) {
```

</details>


#### HQ-9 — @bagder [Other]

- File: `lib/doh.h`
- Line: 131
- https://github.com/curl/curl/pull/11922#discussion_r1335748038

<details open>
<summary><b>Original (English)</b></summary>

What is the maximum length of these RR fields? Maybe we can save a few bytes by using something smaller than `size_t` ?

</details>


#### HQ-10 — @bagder [Bug]

- File: `lib/doh.c`
- Line: 1109
- https://github.com/curl/curl/pull/11922#discussion_r1335750259

<details open>
<summary><b>Original (English)</b></summary>

Would this not avoid the need for several typecasts if you make it a `size_t`  here?

</details>


#### HQ-11 — @sftcd [Other]

- File: `lib/connect.c`
- Line: 701
- https://github.com/curl/curl/pull/11922#discussion_r1336420880

<details open>
<summary><b>Original (English)</b></summary>

It just removed a compile warning for me. Now that I know better what warning's are what, happy to revert;-)

</details>


#### HQ-12 — @sftcd [Other]

- File: `include/curl/curl.h`
- Line: 3082
- https://github.com/curl/curl/pull/11922#discussion_r1336469371

<details open>
<summary><b>Original (English)</b></summary>

I did that (I thnik) but get a warning about (1<<31) being too big, though things work ok. I guess I'm wondering if it's worthwhile have ECH as a "feature" like that anyway.

</details>


#### HQ-13 — @sftcd [Other]

- File: `lib/doh.c`
- Line: 204
- https://github.com/curl/curl/pull/11922#discussion_r1336474280

<details open>
<summary><b>Original (English)</b></summary>

yep, could be cleaned up, but is there an existing function to use instead of adding a new ``local_print_buf()`` ? If so, I'd use that and get rid of this entirely.

</details>


#### HQ-14 — @sftcd [Other]

- File: `lib/doh.c`
- Line: 198
- https://github.com/curl/curl/pull/11922#discussion_r1336475941

<details open>
<summary><b>Original (English)</b></summary>

was helpful for me debugging to see the RR and ECHConfig values, but got rid of the tab and see above also

</details>


#### HQ-15 — @sftcd [Design]

- File: `lib/doh.h`
- Line: 131
- https://github.com/curl/curl/pull/11922#discussion_r1336502716

<details open>
<summary><b>Original (English)</b></summary>

16  bits max as per [this](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https#section-2.2) - I changed to ``uint16_t`` for the struct.

Is the concern to make the array of those structs smaller? If so, then the above is probably an ok change though those values get mapped to ``size_t`` in some API calls, which I'm guessing is ok?

</details>


#### HQ-16 — @sftcd [Other]

- File: `lib/doh.c`
- Line: 1109
- https://github.com/curl/curl/pull/11922#discussion_r1336504865

<details open>
<summary><b>Original (English)</b></summary>

I think ``int remaining`` is maybe safer here - with some badly encoded ALPN values, ``remaining``  might go negative so not sure the typecasts are avoidable though doubtless the code could look nicer.

</details>


#### HQ-17 — @sftcd [Bug]

- File: `lib/connect.c`
- Line: 701
- https://github.com/curl/curl/pull/11922#discussion_r1336507080

<details open>
<summary><b>Original (English)</b></summary>

As an FYI, the compile warning happens for me when I don't enable debug and then I get:
```
In file included from sendf.h:29,
                 from connect.c:57:
In function 'is_connected',
    inlined from 'cf_he_connect' at connect.c:906:16:
connect.c:695:27: warning: '%s' directive argument is null [-Wformat-overflow=]
  695 |     CURL_TRC_CF(data, cf, "%s assess started=%d, result=%d",
      |                           ^~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
curl_trc.h:123:38: note: in definition of macro 'CURL_TRC_CF'
  123 |          Curl_trc_cf_infof(data, cf, __VA_ARGS__); } while(0)
      |                                      ^~~~~~~~~~~
connect.c: In function 'cf_he_connect':
connect.c:695:28: note: format string is defined here
  695 |     CURL_TRC_CF(data, cf, "%s assess started=%d, result=%d",
      |                            ^~
```

</details>


#### HQ-18 — @sftcd [Other]

- File: `include/curl/curl.h`
- Line: 3082
- https://github.com/curl/curl/pull/11922#discussion_r1337156931

<details open>
<summary><b>Original (English)</b></summary>

Since that (1<<31) seems to make many of the CI builds unhappy, and since DoH and HTTPS RR support aren't listed as "features," I'll take that out for now. Can be added back if/when I figure out how to do it right:-)

</details>


#### HQ-19 — @bagder [Bug]

- File: `docs/libcurl/opts/CURLOPT_ECH_PUBLIC.3`
- Line: 61
- https://github.com/curl/curl/pull/11922#discussion_r1341506851

<details open>
<summary><b>Original (English)</b></summary>

While you were working on this, we changed how these references should be formatted and they are now verified to follow this format by test 1173. Now they should be:

~~~
.BR CURLOPT_ECH_CONFIG (3),
.BR CURLOPT_ECH_STATUS (3)

</details>


#### HQ-20 — @bagder [Other]

- File: `docs/cmdline-opts/echconfig.d`
- Line: 3
- https://github.com/curl/curl/pull/11922#discussion_r1341512238

<details open>
<summary><b>Original (English)</b></summary>

Maybe use a dash after `ech` to make it a little easier on the eye and follow the `--ech-hard` style?

```suggestion
Long: ech-config
```

</details>


#### HQ-21 — @bagder [Other]

- File: `docs/cmdline-opts/ech-hard.d`
- Line: 13
- https://github.com/curl/curl/pull/11922#discussion_r1341516977

<details open>
<summary><b>Original (English)</b></summary>

Do you think it could be worth instead doing a `--ech [mode]` option that could support `soft` and `hard` ? That way you would only add one option instead of two.

Perhaps you could even add the `--ech-config` functionality into this option, but I haven't really thought this through.

Basically, it is worth considering what we can do to keep the number of command line options from exploding.

</details>


#### HQ-22 — @bagder [Naming]

- File: `docs/libcurl/curl_easy_setopt.3`
- Line: 721
- https://github.com/curl/curl/pull/11922#discussion_r1341521867

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
.IP CURLOPT_ECH_OPTIONS
```

Simply because we have several other options already in the same style and they are named _*OPTIONS. Like `CURLOPT_SSL_OPTIONS`, `CURLOPT_MIME_OPTIONS` and `CURLOPT_WS_OPTIONS`.

</details>


#### HQ-23 — @bagder [Other]

- File: `lib/doh.c`
- Line: 204
- https://github.com/curl/curl/pull/11922#discussion_r1341557648

<details open>
<summary><b>Original (English)</b></summary>

libcurl does not have any generic "hex encode" function, but I agree it would make sense. I'll make one in a separate PR! See  #11990

</details>


#### HQ-24 — @bagder [Bug]

- File: `lib/doh.c`
- Line: 466
- https://github.com/curl/curl/pull/11922#discussion_r1341560752

<details open>
<summary><b>Original (English)</b></summary>

shouldn't hard imply that `data->set.tls_enable_ech` is set? Possibly even using the same variable but use different values for the different levels?

</details>


#### HQ-25 — @vszakats [Other]

- File: `configure.ac`
- Line: 4403
- https://github.com/curl/curl/pull/11922#discussion_r1350860096

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
      ECH_SUPPORT="ECH support available via boringssl with SSL_set1_ech_config_list"
```
Minor typo in the text output.

</details>


#### HQ-26 — @bagder [Other]

- File: `docs/libcurl/opts/CURLOPT_ECH.3`
- Line: 48
- https://github.com/curl/curl/pull/11922#discussion_r1368170720

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
ECHConfigList that is used for ECH rather than attempting to download such a value from
```

</details>


#### HQ-27 — @bagder [Other]

- File: `docs/libcurl/opts/CURLOPT_ECH.3`
- Line: 52
- https://github.com/curl/curl/pull/11922#discussion_r1368171009

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
that will be used to over-ride the public_name field of the ECHConfigList that is used
```

</details>


#### HQ-28 — @bagder [Other]

- File: `include/curl/curl.h`
- Line: 644
- https://github.com/curl/curl/pull/11922#discussion_r1368175861

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
  CURLE_ECH_FAILED      ,      /* 100 - ECH tried but failed */
```

Mostly because this makes the error code spell out what actually happened.

</details>


#### HQ-29 — @bagder [Bug]

- File: `lib/doh.c`
- Line: 47
- https://github.com/curl/curl/pull/11922#discussion_r1368176649

<details open>
<summary><b>Original (English)</b></summary>

No need to ifdef this for just an include. Minimizing the amount of ifdefs makes the code easier on the eye.

</details>


#### HQ-30 — @bagder [Bug]

- File: `lib/doh.c`
- Line: 54
- https://github.com/curl/curl/pull/11922#discussion_r1368176985

<details open>
<summary><b>Original (English)</b></summary>

Same here, just for a define that is not used otherwise anyway I don't think ifdef is needed but instead just makes it harder to read.

</details>


#### HQ-31 — @bagder [Performance]

- File: `lib/doh.c`
- Line: 1115
- https://github.com/curl/curl/pull/11922#discussion_r1368181148

<details open>
<summary><b>Original (English)</b></summary>

Can I propose that the above loop and decode is done into a dynbuf instead of this custom calloc + memcpy logic? dynbufs generally make it harder to mess up the memory fiddling.

</details>


#### HQ-32 — @bagder [Bug]

- File: `lib/doh.c`
- Line: 1242
- https://github.com/curl/curl/pull/11922#discussion_r1368186574

<details open>
<summary><b>Original (English)</b></summary>

If `remaining` is non-zero at this point, something is likely wrong in the parser, right? Maybe you can just add a `DEBUGASSERT(!remaining);` there to trigger a debug build to notice this for further research?

</details>


#### HQ-33 — @bagder [Other]

- File: `lib/doh.c`
- Line: 1007
- https://github.com/curl/curl/pull/11922#discussion_r1368191342

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
  switch(dnstype) {
    case DNS_TYPE_A:
      return "A";
    case DNS_TYPE_AAAA:
      return "AAAA";
#ifndef USE_HTTPSRR
    case DNS_TYPE_HTTPS:
      return "HTTPS";
#endif
    default:
       return "unknown";
  }
```

</details>


#### HQ-34 — @sftcd [Other]

- File: `docs/libcurl/opts/CURLOPT_ECH.3`
- Line: 57
- https://github.com/curl/curl/pull/11922#discussion_r1369424073

<details open>
<summary><b>Original (English)</b></summary>

To be honest: no idea;-( 

Since QUIC is still very much in-development within OpenSSL (IIUC), I've not gone near that yet. It is a good question though I suspect will come up once I make an ECH PR for OpenSSL. I've also no real idea how ECH is or is not supported for QUIC with boringssl nor wolfSSL so that's also to be investigated.

So I think the current answer is that's a quite large TODO. I don't know if that'd be better handled via a separate PR (both for curl and OpenSSL), but that's my current guess. If that's an ok guess, then probably the best answer for now is: "later."

</details>


#### HQ-35 — @sftcd [Bug]

- File: `include/curl/curl.h`
- Line: 644
- https://github.com/curl/curl/pull/11922#discussion_r1369430758

<details open>
<summary><b>Original (English)</b></summary>

I need to look at this some more. The ECH spec defines the new "ech_required" alert that clients use to close the connection in this case, which is why I used that. OTOH, boringssl does differentiate between that and an "ech failed" API error code, so there's a possibly silly divergence between my OpenSSL fork and boringssl there. As @davidben is smarter than me he's probably correct there, so that's one I'll revisit, but not right now.

So, I've left this as-is for the moment.

</details>


#### HQ-36 — @sftcd [Other]

- File: `lib/doh.c`
- Line: 1115
- https://github.com/curl/curl/pull/11922#discussion_r1369432471

<details open>
<summary><b>Original (English)</b></summary>

sounds right, but I'll revisit later, and there's still an escaping TODO as well, so leaving this unresolved for now.

</details>


#### HQ-37 — @sftcd [Other]

- File: `lib/doh.c`
- Line: 1214
- https://github.com/curl/curl/pull/11922#discussion_r1369892024

<details open>
<summary><b>Original (English)</b></summary>

Can probably only happen with code changes, so yep, made it a ``DEBUGASSERT()``.

</details>


#### HQ-38 — @sftcd [Other]

- File: `lib/doh.c`
- Line: 1115
- https://github.com/curl/curl/pull/11922#discussion_r1370235251

<details open>
<summary><b>Original (English)</b></summary>

took a stab at that in https://github.com/curl/curl/pull/11922/commits/ecf5952a8b668d59f7da4d082c91d555f3689aec - could be better if ``dynbuf`` percolates upwards in the data structure but this seems at least to work:-)

</details>


#### HQ-39 — @sftcd [Other]

- File: `include/curl/curl.h`
- Line: 644
- https://github.com/curl/curl/pull/11922#discussion_r1372450879

<details open>
<summary><b>Original (English)</b></summary>

I had a look at this. While I could make a change like that, I reckon it's likely better to leave this as-is for now on the basis that once there's a PR submitted to the OpenSSL maintainers, I'm pretty sure they'll want changes in OpenSSL error codes, maybe that one, but probably others as well, and those changes would likely percolate up to the curl code too, so a change now probably isn't worth it for now.

</details>


#### HQ-40 — @bagder [Design]

- File: `CMakeLists.txt`
- Line: 40
- https://github.com/curl/curl/pull/11922#discussion_r1561165736

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
#   HAVE_ECH: ECH API checks for OpenSSL, boringssl or wolfSSL
```

</details>


#### HQ-41 — @bagder [Bug]

- File: `docs/ECH.md`
- Line: 39
- https://github.com/curl/curl/pull/11922#discussion_r1561179111

<details open>
<summary><b>Original (English)</b></summary>

Since this PR and docs are meant to get merged into master, this clone command should probably ... not be needed?

</details>


#### HQ-42 — @bagder [Other]

- File: `docs/ECH.md`
- Line: 44
- https://github.com/curl/curl/pull/11922#discussion_r1561187051

<details open>
<summary><b>Original (English)</b></summary>

Using `LDFLAGS="-Wl,-rpath,<somewhere>/lib"` to configure is normally a more convenient way than using `LD_LIBRARY_PATH` as it builds the alternate path into the executable.

</details>


#### HQ-43 — @bagder [Other]

- File: `docs/ECH.md`
- Line: 174
- https://github.com/curl/curl/pull/11922#discussion_r1561189477

<details open>
<summary><b>Original (English)</b></summary>

As mentioned above, this really is not the recommended way to play with alternative library builds.

</details>


#### HQ-44 — @bagder [Other]

- File: `docs/libcurl/opts/CURLOPT_ECH.md`
- Line: 10
- https://github.com/curl/curl/pull/11922#discussion_r1561191444

<details open>
<summary><b>Original (English)</b></summary>

This is `TLS` rather than `HTTPS`, isn't it? Is there anything preventing ECH from being used with other TLS based protocols?

</details>


#### HQ-45 — @bagder [Other]

- File: `docs/libcurl/symbols-in-versions`
- Line: 343
- https://github.com/curl/curl/pull/11922#discussion_r1561196524

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
CURLE_ECH_REQUIRED              8.8.0
```
This change can also be applied on a few more places.

</details>


#### HQ-46 — @bagder [Bug]

- File: `docs/ECH.md`
- Line: 241
- https://github.com/curl/curl/pull/11922#discussion_r1561202267

<details open>
<summary><b>Original (English)</b></summary>

This documentation needs to be written for when this is included in curl, not refer to something else.

</details>


#### HQ-47 — @bagder [Other]

- File: `docs/cmdline-opts/ech.md`
- Line: 21
- https://github.com/curl/curl/pull/11922#discussion_r1561209077

<details open>
<summary><b>Original (English)</b></summary>

```suggestion
Specifies how to do ECH (Encrypted Client Hello).
```

What happens on multiple uses is already inserted by the managen tool.

</details>


#### HQ-48 — @bagder [Performance]

- File: `lib/hostip.h`
- Line: 91
- https://github.com/curl/curl/pull/11922#discussion_r1561213101

<details open>
<summary><b>Original (English)</b></summary>

The recommendation is to put struct fields in (roughly) size order. Biggest on top. This makes the struct end up with the least amount of holes in memory.

</details>


#### HQ-49 — @bagder [Bug]

- File: `lib/urldata.h`
- Line: 64
- https://github.com/curl/curl/pull/11922#discussion_r1561218058

<details open>
<summary><b>Original (English)</b></summary>

First: can these options really be combined? If not, we don't need to make it a bitmask.

If a bitmask, I propose you define them as (1<<1), (1<<2) etc as that makes the code using them much easier as you then don't have to do `1 <<`  everywhere.

</details>


#### HQ-50 — @bagder [Documentation]

- File: `lib/setopt.c`
- Line: 3162
- https://github.com/curl/curl/pull/11922#discussion_r1561221366

<details open>
<summary><b>Original (English)</b></summary>

The documentation defines these as lowercase and it says nothing about them being case insensitive. I think sticking to case sensitivity is fine and thern you can use plain `strcmp` here.

Why the `plen == 5` check first?

</details>


#### HQ-51 — @sftcd [Bug]

- File: `docs/libcurl/opts/CURLOPT_ECH.md`
- Line: 10
- https://github.com/curl/curl/pull/11922#discussion_r1562527740

<details open>
<summary><b>Original (English)</b></summary>

At one level, TLS would be more correct. However, for now, ECH support that fetches ECHConfig values (the public keys needed) from the DNS (via DoH), only supports use of the HTTPS RR, which is intended only for HTTPS. At the command-line or library level, if an application finds and supplies the right ECHConfig value, then that should work ok, but I've only done tests of that with web servers on the other side, those being the only ECH-enabled servers with which I can currently test. (Well, haproxy is a little different, not being a web server, but the only protocol tested so far was still HTTPS.)

I'd be happy to test with some other protocol on top of TLS if/when possible.

In summary, I'd say for now, HTTPS is more accurate but it could sensibly change to TLS in future.

</details>


#### HQ-52 — @sftcd [Other]

- File: `docs/libcurl/opts/CURLOPT_ECH.md`
- Line: 68
- https://github.com/curl/curl/pull/11922#discussion_r1562529663

<details open>
<summary><b>Original (English)</b></summary>

Ack, and that'd be great. What's the rough timeline for "fast enough"? I'm happy to try meet it anyway, whatever it is:-)

</details>


#### HQ-53 — @sftcd [Testing]

- File: `docs/libcurl/opts/CURLOPT_ECH.md`
- Line: 42
- https://github.com/curl/curl/pull/11922#discussion_r1562578266

<details open>
<summary><b>Original (English)</b></summary>

Yeah, that's probably phrased too much like the related command line argument text. I'll take a look at making it better, and maybe make a test.

</details>


#### HQ-54 — @bagder [Other]

- File: `docs/libcurl/opts/CURLOPT_ECH.md`
- Line: 68
- https://github.com/curl/curl/pull/11922#discussion_r1562817217

<details open>
<summary><b>Original (English)</b></summary>

The feature window closes on April 27 for this cycle. So we have two long weeks! :grinning:

</details>


#### HQ-55 — @bagder [Bug]

- File: `docs/libcurl/opts/CURLOPT_ECH.md`
- Line: 10
- https://github.com/curl/curl/pull/11922#discussion_r1562826564

<details open>
<summary><b>Original (English)</b></summary>

Ok, thanks for the additional info. There is however a subtle extra detail that I think still argues for this to be marked as `TLS` in this file: we have extra special magic for options that are for TLS, as they also need to specify for which TLS backends they work - which then by extension ends up visible in a [table of TLS options on the webpage](https://curl.se/libcurl/c/tls-options.html).

In that regard this is a TLS option that depends on the specific TLS backend if it is supported or not in curl.

The caveat that this feature probably only works for HTTPS for the moment should probably then be added in the description.

Of course, this feature has the additional complexity documentation wise that it also requires a patch on OpenSSL to work with it, but maybe we can add that in text and yet claim OpenSSL support in the meta-data...

</details>


#### HQ-56 — @sftcd [Other]

- File: `docs/libcurl/opts/CURLOPT_ECH.md`
- Line: 10
- https://github.com/curl/curl/pull/11922#discussion_r1562961421

<details open>
<summary><b>Original (English)</b></summary>

Sure, I'll make it say "TLS" and "OpenSSL, boringssl, WolfSSL" and try craft text to explain the actual status. I guess that's ok as it'd also appear as experimental on the web page you mention? Or can say that in text.

</details>


#### HQ-57 — @sftcd [Testing]

- File: `docs/libcurl/opts/CURLOPT_ECH.md`
- Line: 68
- https://github.com/curl/curl/pull/11922#discussion_r1562968524

<details open>
<summary><b>Original (English)</b></summary>

Well, that timing's not too bad - after the 29th I'll be marking a lot of exam scripts so between now and then is a good time to try get it over the line:-)

I plan to try address all these comments and re-do all the tests (with boring/wolf etc) next few days so whether this makes it will likely depend on whether your or others' reviews find problems mostly.

</details>


#### HQ-58 — @sftcd [Documentation]

- File: `lib/hostip.h`
- Line: 91
- https://github.com/curl/curl/pull/11922#discussion_r1563097710

<details open>
<summary><b>Original (English)</b></summary>

Not sure I'm following the comment tbh. 

Currently, the fields are the mandatory ones, then the optional ones in the order of their IANA codepoints. I've added a comment to that effect that may be a good enough reason to keep the ordering. (Might make debugging a teeny tiny bit easier maybe.)

But, happy to re-order if that makes sense, though in that case, could do with a better hint as to what order. (Do you consider a ``size_t`` bigger or smaller than an ``unsigned char *`` ?)

</details>


#### HQ-59 — @sftcd [Other]

- File: `lib/urldata.h`
- Line: 64
- https://github.com/curl/curl/pull/11922#discussion_r1563120834

<details open>
<summary><b>Original (English)</b></summary>

yep, a bitmask is right here - you can definitely get e.g. "hard" and have an ECHConfig provided from the command line (CLA_CFG). Will change to (1<<2) etc.

</details>


#### HQ-60 — @sftcd [Other]

- File: `lib/setopt.c`
- Line: 3162
- https://github.com/curl/curl/pull/11922#discussion_r1563251671

<details open>
<summary><b>Original (English)</b></summary>

fair 'nuff - changed to case sensitive 

The ``plen == 5`` stuff is just belt'n'braces - prefer wearing those when parsing inputs:-)

</details>


#### HQ-61 — @davidben [Naming]

- File: `include/curl/curl.h`
- Line: 644
- https://github.com/curl/curl/pull/11922#discussion_r1564083791

<details open>
<summary><b>Original (English)</b></summary>

"Required" was named that way because failure to decrypt in ECH isn't immediately fatal to the protocol. You just handshake with ClientHelloOuter instead. That's what allows ECH GREASE to work. Of course, the client has an opinion as to which of ClientHelloOuter or ClientHelloInner it wants, but the server doesn't know that. So the intended read of the alert was "hey, you (server) didn't decrypt ECH and I (client) required it to accept this connection".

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

*Report generated by PR Review Analyzer • [curl/curl#11922](https://github.com/curl/curl/pull/11922)*

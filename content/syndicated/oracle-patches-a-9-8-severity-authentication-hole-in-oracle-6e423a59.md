---
title: "Oracle patches a 9.8 severity authentication hole in Oracle Database Server"
date: 2026-12-16T20:43:18+00:00
publisher: "CSO Online"
feed: "CSO Online"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://www.csoonline.com/article/4262029/oracle-patches-a-9-8-severity-authentication-hole-in-oracle-database-server.html"
site: "https://www.csoonline.com/"
teaser: "Oracle on Tuesday patched a 9.8 severity authentication hole that would allow an attacker to perform remote code execution (RCE) without using any credentials, which has apparently existed within the default configuration of Oracle Database since 2002. Oracle said the flaw, dubbed Oracle24Shell, …"
draft: false
---
<p class="synd-byline">From <a href="https://www.csoonline.com/">CSO Online</a> &middot; December 16, 2026 &middot; via CSO Online</p>

<p>Oracle on Tuesday patched a 9.8 severity authentication hole that would allow an attacker to perform remote code execution (RCE) without using any credentials, which has apparently existed within the default configuration of Oracle Database since 2002.</p>

<p>Oracle said the flaw, dubbed Oracle24Shell, was reported to them on October 28 by a security researcher from Xint, via Trend Micro&#x27;s Zero Day Initiative.</p>

<p>Xint said that the vulnerability occurs in the authentication handling in Oracle XML DB (XDB), a component of Oracle Database.</p>

<p>&quot;An unauthenticated remote user who sends a malformed Authorization header triggers an out-of-bounds write … this can be used to run commands as the Oracle operating-system account without any database account or password,&quot; Xint wrote in <a href="https://xint.io/blog/oracle24shell-remote-code-execution" target="_blank" rel="noopener">a post describing the hole</a>. &quot;That such a serious vulnerability went undiscovered for 24 years is likely because the flaw lived in XDB&#x27;s HTTP Authorization parser rather than Oracle Database&#x27;s usual login path. Most research has concentrated on Oracle&#x27;s core functionality, leaving this area comparatively unexamined.&quot;</p>

<p>The post pointed out that attackers do need some internal details about the victim for this bug to be leveraged.</p>

<p class="synd-source">Originally published by <a href="https://www.csoonline.com/">CSO Online</a>. Read the full story at <a href="https://www.csoonline.com/article/4262029/oracle-patches-a-9-8-severity-authentication-hole-in-oracle-database-server.html">CSO Online</a>.</p>

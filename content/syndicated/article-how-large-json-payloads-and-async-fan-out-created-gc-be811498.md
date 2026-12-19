---
title: "Article: How Large JSON Payloads and Async Fan-Out Created GC Spikes During Performance Testing"
date: 2026-12-18T09:00:00+00:00
publisher: "InfoQ"
feed: "InfoQ"
topic: software-developers
class: "EXCERPT + LINK"
original_url: "https://www.infoq.com/articles/large-json-payloads-async-fan-out-gc-spikes/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global"
site: "https://feed.infoq.com/"
teaser: "During a migration from WebSphere on Java 8 to Tomcat on OpenShift, sustained load testing revealed garbage collection pauses of about 500 ms and erratic p99 response times. The authors trace the problem to CompletableFuture fan-out without a dedicated executor, MDC context left on pooled threads, …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/article-how-large-json-payloads-and-async-fan-out-created-gc-be811498/header-1797332956006.jpg"
image_credit: "InfoQ"
image_license: "Source image"
image_source_url: "https://www.infoq.com/articles/large-json-payloads-async-fan-out-gc-spikes/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global"
image_source_label: "InfoQ"

---
<p class="synd-byline">From <a href="https://feed.infoq.com/">InfoQ</a> &middot; December 18, 2026 &middot; via InfoQ</p>

<p>During a migration from WebSphere on Java 8 to Tomcat on OpenShift, sustained load testing revealed garbage collection pauses of about 500 ms and erratic p99 response times. The authors trace the problem to CompletableFuture fan-out without a dedicated executor, MDC context left on pooled threads, and a non-thread-safe HashSet, then walk through the three targeted fixes.</p>

<p>By Raju Challagundla, Dharma Gorja</p>

<p class="synd-source">Originally published by <a href="https://feed.infoq.com/">InfoQ</a>. Read the full story at <a href="https://www.infoq.com/articles/large-json-payloads-async-fan-out-gc-spikes/?utm_campaign=infoq_content&amp;utm_source=infoq&amp;utm_medium=feed&amp;utm_term=global">InfoQ</a>.</p>

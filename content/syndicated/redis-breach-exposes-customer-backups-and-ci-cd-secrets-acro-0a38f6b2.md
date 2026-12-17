---
title: "Redis breach exposes customer backups and CI/CD secrets across GitHub repos"
date: 2026-12-17T14:42:10+00:00
publisher: "CSO Online"
feed: "CSO Online"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://www.csoonline.com/article/4262596/redis-breach-exposes-customer-backups-and-ci-cd-secrets-across-github-repos.html"
site: "https://www.csoonline.com/"
teaser: "Redis has disclosed a breach of its development systems in which an attacker took backup data from 26 customer databases and ran secret-stealing workflows in its GitHub repositories. The intrusion began in a service the company uses to manage software test results. \"To date, we have no confirmed …"
draft: false
---
<p class="synd-byline">From <a href="https://www.csoonline.com/">CSO Online</a> &middot; December 17, 2026 &middot; via CSO Online</p>

<p>Redis has disclosed a breach of its development systems in which an attacker took backup data from 26 customer databases and ran secret-stealing workflows in its GitHub repositories.</p>

<p>The intrusion began in a service the company uses to manage software test results.</p>

<p>&quot;To date, we have no confirmed tampering of Redis packages or container images in the distribution logs and Docker Hub activity we reviewed,&quot; Redis said in a <a href="https://redis.io/blog/security-incident-redis-development-systems-122026/" target="_blank" rel="noopener">blog post</a> describing the incident.</p>

<p>According to the post, the attacker retrieved 8.4 MB of backup data from 26 entry-level databases that customers had bought through third party services and that were held in Redis-managed storage. Redis said the exposure does not extend to any other tier, and that it has contacted the owners of all affected databases directly.</p>

<p>The attacker also used compromised GitHub tokens to plant malicious workflows in nine public repositories, including projects that provide features in Redis 8 and Redis Stack.</p>

<p>Attack moved from a test service into GitHub</p>

<p>Redis said the attacker gained access to the test results service on December 13, and later that day used a compromised access key to read stored credentials. The company did not say how the attacker got into the service.</p>

<p class="synd-source">Originally published by <a href="https://www.csoonline.com/">CSO Online</a>. Read the full story at <a href="https://www.csoonline.com/article/4262596/redis-breach-exposes-customer-backups-and-ci-cd-secrets-across-github-repos.html">CSO Online</a>.</p>

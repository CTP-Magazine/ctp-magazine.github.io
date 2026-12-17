---
title: "[$] The trouble with FUSE mounts in user namespaces"
date: 2026-12-17T15:27:30+00:00
publisher: "LWN.net"
feed: "LWN.net"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://lwn.net/Articles/1112005/"
site: "https://lwn.net/headlines/"
teaser: "Many security vulnerabilities are the result of race conditions, usually stemming from incompletely controlled concurrent access to resources. Exploiting race conditions can be difficult, requiring the creation of multiple events, in the correct order, within a tight time window. Life gets easier …"
draft: false
---
<p class="synd-byline">From <a href="https://lwn.net/headlines/">LWN.net</a> &middot; December 17, 2026 &middot; via LWN.net</p>

<p>Many security vulnerabilities are the result of race conditions, usually stemming from incompletely controlled concurrent access to resources. Exploiting race conditions can be difficult, requiring the creation of multiple events, in the correct order, within a tight time window. Life gets easier for attackers, though, if that time window can be widened.</p>

<p>Over the years, various kernel features have proved to be useful for attackers in this way, leading to efforts to lock them down. Most recently, according to <a href="https://lwn.net/ml/all/20261207-work-fuse-userns_sysctl-v1-0-80c8613af5f9@kernel.org" target="_blank" rel="noopener">this
patch series</a> from Christian Brauner, the <a href="https://docs.kernel.org/filesystems/fuse/fuse.html" target="_blank" rel="noopener">FUSE</a> subsystem has been favored by those who would compromise systems. Brauner is proposing a change to give administrators a bit more control over where FUSE can be used.</p>

<p class="synd-source">Originally published by <a href="https://lwn.net/headlines/">LWN.net</a>. Read the full story at <a href="https://lwn.net/Articles/1112005/">LWN.net</a>.</p>

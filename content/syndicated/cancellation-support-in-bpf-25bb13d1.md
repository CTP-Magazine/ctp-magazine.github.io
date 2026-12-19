---
title: "[$] Cancellation support in BPF"
date: 2026-12-15T14:50:44+00:00
publisher: "LWN.net"
feed: "LWN.net"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://lwn.net/Articles/1112695/"
site: "https://lwn.net/headlines/"
teaser: "BPF programs can exit abnormally for many reasons: a loop that runs too long, a recursive function that uses too much stack, or an explicit call to 764. Until now, those eventualities have all been implemented in different ways. Now, Kumar Kartikeya Dwivedi has shared 765 that implements a …"
draft: false
---
<p class="synd-byline">From <a href="https://lwn.net/headlines/">LWN.net</a> &middot; December 15, 2026 &middot; via LWN.net</p>

<p>BPF programs can exit abnormally for many reasons: a loop that runs too long, a recursive function that uses too much stack, or an explicit call to <a href="https://lwn.net/Articles/938435/" target="_blank" rel="noopener">bpf_throw()</a>. Until now, those eventualities have all been implemented in different ways. Now, Kumar Kartikeya Dwivedi has shared <a href="https://lwn.net/ml/all/cover.1796099737.git.memxor@gmail.com/" target="_blank" rel="noopener">a patch set</a> that implements a uniform way for BPF programs to be canceled mid-execution. This mechanism includes a way for the kernel to automatically release resources held by BPF programs, opening the possibility of such programs being canceled in more circumstances than is currently possible, but also introduces a security restriction on how such programs can be loaded.</p>

<p class="synd-source">Originally published by <a href="https://lwn.net/headlines/">LWN.net</a>. Read the full story at <a href="https://lwn.net/Articles/1112695/">LWN.net</a>.</p>

---
title: "OpenBSD 64 bit architectures now randomize kernel virtual address space"
date: 2026-12-17T09:04:50+00:00
publisher: "Undeadly"
feed: "Undeadly (OpenBSD Journal)"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://undeadly.org/cgi?action=article;sid=20261217090450"
site: "https://undeadly.org/cgi/"
teaser: "With this commit, Mark Kettenis (kettenis@ ) made 2578's 64-bit architecture randomize the kernel virtual address space (KVA). The 2579 reads, CVSROOT: /cvs Module name: src Changes by: kette…@cvs.openbsd.org 2026/12/15 04:33:19 Modified files: sys/arch/amd64/amd64: machdep.c …"
draft: false
---
<p class="synd-byline">From <a href="https://undeadly.org/cgi/">Undeadly</a> &middot; December 17, 2026 &middot; via Undeadly (OpenBSD Journal)</p>

<p>With this commit, Mark Kettenis (kettenis@ ) made <a href="https://www.openbsd.org" target="_blank" rel="noopener">OpenBSD</a>&#x27;s 64-bit architecture randomize the kernel virtual address space (KVA).</p>

<p>The <a href="https://www.mail-archive.com/source-changes@openbsd.org/msg166668.html" target="_blank" rel="noopener">commit message</a> reads,</p>

<p>CVSROOT: /cvs Module name: src Changes by: kette…<a href="https://twitter.com/cvs" target="_blank" rel="noopener">@cvs</a>.openbsd.org 2026/12/15 04:33:19 Modified files: sys/arch/amd64/amd64: machdep.c sys/arch/arm64/arm64: machdep.c sys/arch/i386/i386: machdep.c sys/kern: kern_malloc.c sys/uvm: uvm_addr.c uvm_init.c uvm_km.c uvm_map.c</p>

<p><a href="https://undeadly.org/cgi?action=article;sid=20261217090450" target="_blank" rel="noopener">Read more…</a></p>

<p class="synd-source">Originally published by <a href="https://undeadly.org/cgi/">Undeadly</a>. Read the full story at <a href="https://undeadly.org/cgi?action=article;sid=20261217090450">Undeadly</a>.</p>

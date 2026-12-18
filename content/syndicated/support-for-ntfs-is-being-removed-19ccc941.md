---
title: "Support for NTFS is being removed"
date: 2026-12-05T10:49:54+00:00
publisher: "Undeadly"
feed: "Undeadly (OpenBSD Journal)"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://undeadly.org/cgi?action=article;sid=20261205104954"
site: "https://undeadly.org/cgi/"
teaser: "Support [which is read-only] for NTFS is being removed from the kernel and base system. Renaud Allard (renaud@ ) 1847: CVSROOT: /cvs Module name: src Changes by: renaud@cvs.openbsd.org 2026/12/04 07:05:43 Modified files: sys/arch/i386/conf: GENERIC sys/arch/amd64/conf: GENERIC Log message: …"
draft: false
---
<p class="synd-byline">From <a href="https://undeadly.org/cgi/">Undeadly</a> &middot; December 5, 2026 &middot; via Undeadly (OpenBSD Journal)</p>

<p>Support [which is read-only] for NTFS is being removed from the kernel and base system. Renaud Allard (renaud@ ) <a href="https://marc.info/?l=openbsd-cvs&amp;m=179638955816552&amp;w=2" target="_blank" rel="noopener">struck the initial blow</a>:</p>

<p>CVSROOT: /cvs Module name: src Changes by: <a href="mailto:renaud@cvs.openbsd.org">renaud@cvs.openbsd.org</a> 2026/12/04 07:05:43 Modified files: sys/arch/i386/conf: GENERIC sys/arch/amd64/conf: GENERIC Log message: Disable in-kernel NTFS for i386 and amd64 That&#x27;s step 1 from a complete NTFS removal OK sthen@</p>

<p>Access via <a href="https://man.openbsd.org/fuse.4" target="_blank" rel="noopener">FUSE</a> (e.g. using port <a href="https://cvsweb.openbsd.org/ports/sysutils/ntfs-3g" target="_blank" rel="noopener">sysutils/ntfs-3g</a>) can be expected to remain.</p>

<p class="synd-source">Originally published by <a href="https://undeadly.org/cgi/">Undeadly</a>. Read the full story at <a href="https://undeadly.org/cgi?action=article;sid=20261205104954">Undeadly</a>.</p>

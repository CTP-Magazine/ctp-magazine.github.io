---
title: "Backporting security fixes at scale with Codex"
date: 2026-11-02T12:00:00+00:00
publisher: "Trail of Bits Blog"
feed: "Trail of Bits Blog"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://blog.trailofbits.com/2026/11/02/backporting-security-fixes-at-scale-with-codex/"
site: "https://blog.trailofbits.com/"
teaser: "Stable Linux releases lack existing security fixes because backporting them is time-consuming and often thankless work. We're using Codex to reduce the backporting process time from days to hours per fix, empowering human patch reviewers to rapidly submit fixes for critical software like Ubuntu …"
draft: false
---
<p class="synd-byline">From <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a> &middot; November 2, 2026 &middot; via Trail of Bits Blog</p>

<p>Stable Linux releases lack existing security fixes because backporting them is time-consuming and often thankless work. We&#x27;re using Codex to reduce the backporting process time from days to hours per fix, empowering human patch reviewers to rapidly submit fixes for critical software like Ubuntu Long Term Support, Fedora, and the Linux kernel. By October 29, our project helped deliver fixes for <a href="https://trailofbits.github.io/ptp-linux-stable-cve-dashboard/" target="_blank" rel="noopener">149 distinct CVEs</a> into stable Linux kernel releases, and <a href="https://bugzilla.redhat.com/show_bug.cgi?id=2520165" target="_blank" rel="noopener">several</a> <a href="https://bugzilla.redhat.com/show_bug.cgi?id=2531860" target="_blank" rel="noopener">fixes</a> to Fedora and Ubuntu packages.</p>

<p>Deploying fixes to older software requires multiple steps, including adapting fixes to older code, checking dependencies, and ensuring the fix did not introduce new bugs. A single task (like tracking down a bug in a bad commit) can take <a href="https://lkml.rescloud.iu.edu/hypermail/linux/kernel/2610.1/04212.html" target="_blank" rel="noopener">a week or more</a> of effort that no one sees or appreciates.</p>

<p>Our Codex workflow has reduced the human effort required to prepare and review fixes. Excluding project-specific initial setup, preparing and reviewing a straightforward backport takes about 30 minutes of human attention; a more involved case can take around three hours. The workflow&#x27;s approach is twofold: agents perform activities like identifying missing fixes, adapting patches, assembling validation evidence, running tests, and preparing submission packets, while engineers review the patches and submit them to maintainers.</p>

<p class="synd-source">Originally published by <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a>. Read the full story at <a href="https://blog.trailofbits.com/2026/11/02/backporting-security-fixes-at-scale-with-codex/">Trail of Bits Blog</a>.</p>

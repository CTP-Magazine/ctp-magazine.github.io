---
title: "Copy Fail, Dirty Frag, and Fragnesia kernel vulnerabilities"
date: 2026-05-19T05:00:00+00:00
publisher: "Gentoo"
feed: "Gentoo"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://www.gentoo.org/news/2026/05/19/copy-fail-fragnesia-vulnerabilities.html"
site: "https://www.gentoo.org/"
teaser: "The Linux kernel has recently been facing a series of discovered privilege escalation vulnerabilities, starting with the Copy Fail vulnerability and followed by subsequent vulnerabilities in the same spirit (Dirty Frag, Fragnesia). This development is part of a general trend where vulnerabilities …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/copy-fail-dirty-frag-and-fragnesia-kernel-vulnerabilities-10364858/fragnesia.jpg"
image_credit: "Gentoo"
image_license: "Source image"
image_source_url: "https://www.gentoo.org/news/2026/05/19/copy-fail-fragnesia-vulnerabilities.html"
image_source_label: "Gentoo"

---
<p class="synd-byline">From <a href="https://www.gentoo.org/">Gentoo</a> &middot; May 19, 2026 &middot; via Gentoo</p>

<p>The Linux kernel has recently been facing a series of discovered privilege escalation vulnerabilities, starting with the Copy Fail vulnerability and followed by subsequent vulnerabilities in the same spirit (Dirty Frag, Fragnesia). This development is part of a general trend where vulnerabilities are being found - and disclosed - faster than before.</p>

<p>We expect it to continue, at least for the short-term. The Gentoo Linux Kernel and Distribution Kernel teams are doing their best to keep Gentoo kernels secure. This includes both packaging the latest upstream releases as soon as possible, and backporting additional vulnerability fixes or mitigations whenever they become available.</p>

<p>As example, while upstream kernel releases are still vulnerable to Fragnesia, the respective Gentoo kernels feature fixes from day one. At the time of writing, all supported Gentoo kernels feature the latest Fragnesia v5 patch. Please expect more updates. We recommend exploring ways to automate upgrading your kernel.</p>

<p>Please note that only sys-kernel/gentoo-kernel, sys-kernel/gentoo-kernel-bin and sys-kernel/gentoo-sources packages are security-supported. The vanilla kernel packages are vulnerable at the moment. Other kernel packages may carry fixes, but they usually are slower to be updated. Additionally, we recommend running the latest kernel version (~arch or latest stable LTS), as upstream does …</p>

<p class="synd-source">Originally published by <a href="https://www.gentoo.org/">Gentoo</a>. Read the full story at <a href="https://www.gentoo.org/news/2026/05/19/copy-fail-fragnesia-vulnerabilities.html">Gentoo</a>.</p>

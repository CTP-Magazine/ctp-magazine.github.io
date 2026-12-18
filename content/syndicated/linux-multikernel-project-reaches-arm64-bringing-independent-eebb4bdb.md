---
title: "Linux Multikernel Project Reaches ARM64, Bringing Independent Kernels to the Same Physical Machine"
date: 2026-11-19T17:00:00+00:00
publisher: "Linux Journal"
feed: "Linux Journal"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://www.linuxjournal.com/content/linux-multikernel-project-reaches-arm64-bringing-independent-kernels-same-physical-machine"
site: "https://www.linuxjournal.com/"
teaser: "by 1687 The Multikernel Linux project has reached an important milestone with the release of mklinux 7.0-mk5, introducing native ARM64 support and expanding its experimental architecture beyond traditional x86-64 systems. Announced by developer Cong Wang on November 17, 2026, the release allows …"
draft: false
---
<p class="synd-byline">From <a href="https://www.linuxjournal.com/">Linux Journal</a> &middot; November 19, 2026 &middot; via Linux Journal</p>

<p>by <a href="https://www.linuxjournal.com/users/george-whittaker" target="_blank" rel="noopener">George Whittaker</a></p>

<p>The Multikernel Linux project has reached an important milestone with the release of mklinux 7.0-mk5, introducing native ARM64 support and expanding its experimental architecture beyond traditional x86-64 systems. Announced by developer Cong Wang on November 17, 2026, the release allows multiple independent Linux kernels to operate simultaneously on a single physical machine without relying on a conventional hypervisor. Each kernel receives its own allocation of processor cores, memory, and hardware devices, allowing it to execute directly on the underlying system.</p>

<p>The new release builds on Linux kernel 7.0 and introduces 114 additional patches compared with the previous mklinux 7.0-mk4 version. The complete development tree now contains approximately 330 patches beyond the upstream kernel. Although ARM64 compatibility is the most significant addition, the update also improves PCI device isolation, DMA protection, interrupt management, communication between kernel instances, and mechanisms for transferring control of a machine from one kernel to another.</p>

<p>Multikernel Linux remains an experimental project rather than a feature available in standard Linux distributions. However, its continued development demonstrates an alternative approach to operating-system architecture, particularly for environments where fault isolation, predictable performance, and recovery from kernel failures are important.</p>

<p>Understanding the Multikernel Linux Architecture</p>

<p class="synd-source">Originally published by <a href="https://www.linuxjournal.com/">Linux Journal</a>. Read the full story at <a href="https://www.linuxjournal.com/content/linux-multikernel-project-reaches-arm64-bringing-independent-kernels-same-physical-machine">Linux Journal</a>.</p>

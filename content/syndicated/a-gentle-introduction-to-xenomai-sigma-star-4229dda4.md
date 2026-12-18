---
title: "A Gentle Introduction to Xenomai (Sigma Star)"
date: 2026-12-16T15:07:32+00:00
publisher: "LWN.net"
feed: "LWN.net"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://lwn.net/Articles/1114418/"
site: "https://lwn.net/headlines/"
teaser: "The Sigma Star blog is carrying 1673 about the Xenomai realtime system. Xenomai doesn't try to make Linux a realtime kernel. It tames Linux instead. From an application's point of view, it still feels like programming for Linux. Xenomai places its own realtime kernel, called Cobalt, inside the …"
draft: false
---
<p class="synd-byline">From <a href="https://lwn.net/headlines/">LWN.net</a> &middot; December 16, 2026 &middot; via LWN.net</p>

<p>The Sigma Star blog is carrying <a href="https://sigma-star.at/blog/2026/12/xenomai-intro/" target="_blank" rel="noopener">an article by
Richard Weinberger</a> about the Xenomai realtime system.</p>

<p>Xenomai doesn&#x27;t try to make Linux a realtime kernel. It tames Linux instead. From an application&#x27;s point of view, it still feels like programming for Linux.</p>

<p>Xenomai places its own realtime kernel, called Cobalt, inside the Linux kernel and lets it run side by side with Linux.</p>

<p>Both kernels share the same hardware, so somebody has to decide who gets to handle an interrupt first. That&#x27;s the job of the interrupt pipeline. It&#x27;s what makes realtime happen on a Xenomai system.</p>

<p class="synd-source">Originally published by <a href="https://lwn.net/headlines/">LWN.net</a>. Read the full story at <a href="https://lwn.net/Articles/1114418/">LWN.net</a>.</p>

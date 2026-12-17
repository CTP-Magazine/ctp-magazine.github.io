---
title: "Realtime Linux beyond PREEMPT_RT: a gentle introduction to Xenomai"
date: 2026-12-16T23:10:44+00:00
publisher: "OSNews"
feed: "OSNews"
topic: computing
class: "EXCERPT + LINK"
original_url: "https://www.osnews.com/story/146823/realtime-linux-beyond-preempt_rt-a-gentle-introduction-to-xenomai/"
site: "https://www.osnews.com/"
teaser: "PREEMPT_RT has been part of the mainline kernel since Linux v6.12. So is realtime on Linux a solved problem now? For many projects, yes. But PREEMPT_RT is not the only way to turn Linux into a realtime operating system. In this post we give a gentle introduction to Xenomai. It takes a different …"
draft: false
---
<p class="synd-byline">From <a href="https://www.osnews.com/">OSNews</a> &middot; December 16, 2026 &middot; via OSNews</p>

<p>PREEMPT_RT has been part of the mainline kernel since Linux v6.12. So is realtime on Linux a solved problem now? For many projects, yes. But PREEMPT_RT is not the only way to turn Linux into a realtime operating system.</p>

<p>In this post we give a gentle introduction to Xenomai. It takes a different route and puts a second, small realtime kernel next to Linux. We explain how this dual-kernel approach works, how to get a first program running, and where it differs from PREEMPT_RT.</p>

<p>Both Xenomai and PREEMPT_RT have pros and cons. Depending on your use case, one or the other gives better results. The important point is that you know about both. ↫ Sigma star&#x27;s website This effort runs a realtime kernel called Cobalt alongside the Linux kernel, and as long as your realtime code path does not use any Linux system calls, it will continue to run in realtime.</p>

<p class="synd-source">Originally published by <a href="https://www.osnews.com/">OSNews</a>. Read the full story at <a href="https://www.osnews.com/story/146823/realtime-linux-beyond-preempt_rt-a-gentle-introduction-to-xenomai/">OSNews</a>.</p>

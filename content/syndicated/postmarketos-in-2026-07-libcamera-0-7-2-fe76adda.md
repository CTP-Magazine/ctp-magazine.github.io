---
title: "postmarketOS in 2026-07: libcamera 0.7.2"
date: 2026-08-06T00:00:00+00:00
publisher: "postmarketOS"
feed: "postmarketOS"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://nura.eco/blog/2026/08/06/pmOS-update-2026-07/"
site: "https://postmarketos.org/blog/"
teaser: "1599 The artwork above is a variation of a rollup banner for the upcoming FrOSCon event that Ranny has been working on. He shared a behind the scenes screenshot on 1600. Unless you are very familiar with the 1601 graphics toolbox, you probably cannot imagine how complicated it looks. We are …"
draft: false
---
<p class="synd-byline">From <a href="https://postmarketos.org/blog/">postmarketOS</a> &middot; August 6, 2026 &middot; via postmarketOS</p>

<p><a href="/static/img/2026-07/monthly.png" target="_blank" rel="noopener"></a></p>

<p>The artwork above is a variation of a rollup banner for the upcoming FrOSCon event that Ranny has been working on. He shared a behind the scenes screenshot on <a href="https://social.garudalinux.org/@RannyBergamotte/116926407715705464" target="_blank" rel="noopener">Mastodon</a>. Unless you are very familiar with the <a href="https://github.com/GraphiteEditor/Graphite" target="_blank" rel="noopener">graphite</a> graphics toolbox, you probably cannot imagine how complicated it looks.</p>

<p>We are at <a href="https://social.garudalinux.org/@RannyBergamotte/117044785725174031" target="_blank" rel="noopener">DEFCON</a> and <a href="https://chaos.social/@sajattack/117050258391945298" target="_blank" rel="noopener">FOSSY</a> right now and will soon be at FrOSCon as well as our very own postmarketOS and Alpine Linux Conference. More on that as usual in the <a href="#and-whats-next" target="_blank" rel="noopener">and what&#x27;s next?</a> section further below.</p>

<p><a href="#organizational" target="_blank" rel="noopener">Organizational</a></p>

<p>Alicja is now a trusted contributor in postmarketOS!</p>

<p><a href="#libcamera-072-and-video-calls" target="_blank" rel="noopener">Libcamera 0.7.2 and video calls</a></p>

<p>One of the most noticeable things that happened last month is the <a href="https://gitlab.freedesktop.org/camera/libcamera/-/releases/v0.7.2" target="_blank" rel="noopener">libcamera 0.7.2</a> release. Robert M. upgraded the postmarketOS edge package in!8991, dropping 11 (!) patches that he managed to upstream in the process. &quot;The release notably includes fixes that allow us to start shipping color correction matrices in tuning files.</p>

<p>This commit includes the current tuning iterations for the imx363 (used e.g. as Pixel 3a rear camera) and the s5kjn1 (used on e.g. as FairPhone 5 front camera). The later is also used for the other corresponding cameras on the mentioned devices, as they improve the quality over the default.</p>

<p>support us, <a href="https://nura.eco/donate" target="_blank" rel="noopener">consider contributing financially via OpenCollective</a>.</p>

<p>This blog post was written by Oliver. Header image by Ranny, Oliver.</p>

<p class="synd-source">Originally published by <a href="https://postmarketos.org/blog/">postmarketOS</a>. Read the full story at <a href="https://nura.eco/blog/2026/08/06/pmOS-update-2026-07/">postmarketOS</a>.</p>

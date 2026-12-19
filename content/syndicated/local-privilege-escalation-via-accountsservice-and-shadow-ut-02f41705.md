---
title: "Local privilege escalation via AccountsService and shadow-utils"
date: 2026-12-15T14:56:23+00:00
publisher: "LWN.net"
feed: "LWN.net"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://lwn.net/Articles/1114185/"
site: "https://lwn.net/headlines/"
teaser: "Alejandro Colomar has 761 a local-privilege escalation (LPE) vulnerability in 762 when used with the 763 D-Bus service. I've released publicly shadow-utils versions: 4.20.5, 4.19.5, 4.18.1, 4.17.5, 4.16.1, 4.15.4, 4.14.9, and 4.13.1. Upgrade immediately if you're using AccountsService (quite …"
draft: false
---
<p class="synd-byline">From <a href="https://lwn.net/headlines/">LWN.net</a> &middot; December 15, 2026 &middot; via LWN.net</p>

<p>Alejandro Colomar has <a href="https://lists.sr.ht/~hallyn/shadow/%3CayEjuFdYT7j0_IQ_@devuan%3E" target="_blank" rel="noopener">announced</a> a local-privilege escalation (LPE) vulnerability in <a href="https://github.com/shadow-maint/shadow#shadow-utils" target="_blank" rel="noopener">shadow-utils</a> when used with the <a href="https://wiki.freedesktop.org/Software/AccountsService/" target="_blank" rel="noopener">AccountsService</a> D-Bus service.</p>

<p>I&#x27;ve released publicly shadow-utils versions: 4.20.5, 4.19.5, 4.18.1, 4.17.5, 4.16.1, 4.15.4, 4.14.9, and 4.13.1. Upgrade immediately if you&#x27;re using AccountsService (quite likely, these days), and consider upgrading soon if you&#x27;re not.</p>

<p>The bug that enables this LPE is decades old, so you can assume your version of shadow-utils is vulnerable.</p>

<p class="synd-source">Originally published by <a href="https://lwn.net/headlines/">LWN.net</a>. Read the full story at <a href="https://lwn.net/Articles/1114185/">LWN.net</a>.</p>

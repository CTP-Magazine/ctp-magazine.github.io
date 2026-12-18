---
title: "iptables now defaults to the nft backend"
date: 2026-04-05T18:28:33+00:00
publisher: "Arch Linux"
feed: "Arch Linux"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://archlinux.org/news/iptables-now-defaults-to-the-nft-backend/"
site: "https://archlinux.org/"
teaser: "The old iptables-nft package name is replaced by iptables, and the legacy backend is available as iptables-legacy. When switching packages (among iptables-nft, iptables, iptables-legacy), check for.pacsave files in /etc/iptables/ and restore your rules if needed: …"
draft: false
---
<p class="synd-byline">From <a href="https://archlinux.org/">Arch Linux</a> &middot; April 5, 2026 &middot; via Arch Linux</p>

<p>The old iptables-nft package name is replaced by iptables, and the legacy backend is available as iptables-legacy.</p>

<p>When switching packages (among iptables-nft, iptables, iptables-legacy), check for.pacsave files in /etc/iptables/ and restore your rules if needed:</p>

<p>/etc/iptables/iptables.rules.pacsave</p>

<p>/etc/iptables/ip6tables.rules.pacsave</p>

<p>Most setups should work unchanged, but users relying on uncommon xtables extensions or legacy-only behavior should test carefully and use iptables-legacy if required.</p>

<p class="synd-source">Originally published by <a href="https://archlinux.org/">Arch Linux</a>. Read the full story at <a href="https://archlinux.org/news/iptables-now-defaults-to-the-nft-backend/">Arch Linux</a>.</p>

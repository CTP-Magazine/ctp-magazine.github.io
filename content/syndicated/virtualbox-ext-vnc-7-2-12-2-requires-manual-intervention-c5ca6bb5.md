---
title: "virtualbox-ext-vnc >= 7.2.12-2 requires manual intervention"
date: 2026-07-21T13:01:46+00:00
publisher: "Arch Linux"
feed: "Arch Linux"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://archlinux.org/news/virtualbox-ext-vnc-7212-2-requires-manual-intervention/"
site: "https://archlinux.org/"
teaser: "Previously, we installed its contents in a way that made pacman not aware of the files (using VBoxManage extpack install … from an install script). To mitigate issues during upgrade, you can use one of the following methods: Uninstall virtualbox-ext-vnc before upgrading the system, then installing …"
draft: false
---
<p class="synd-byline">From <a href="https://archlinux.org/">Arch Linux</a> &middot; July 21, 2026 &middot; via Arch Linux</p>

<p>Previously, we installed its contents in a way that made pacman not aware of the files (using VBoxManage extpack install … from an install script). To mitigate issues during upgrade, you can use one of the following methods:</p>

<p>Uninstall virtualbox-ext-vnc before upgrading the system, then installing it again.</p>

<p>Run VBoxManage extpack uninstall &#x27;VNC&#x27; as root before upgrading the system.</p>

<p>Instruct pacman once to overwrite the existing files:</p>

<p>pacman -Syu --overwrite &#x27;/usr/lib/virtualbox/ExtensionPacks/VNC/*&#x27;</p>

<p class="synd-source">Originally published by <a href="https://archlinux.org/">Arch Linux</a>. Read the full story at <a href="https://archlinux.org/news/virtualbox-ext-vnc-7212-2-requires-manual-intervention/">Arch Linux</a>.</p>

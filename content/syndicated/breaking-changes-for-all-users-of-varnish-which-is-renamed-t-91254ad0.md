---
title: "Breaking changes for all users of `varnish`, which is renamed to `vinyl-cache`"
date: 2026-05-25T04:58:52+00:00
publisher: "Arch Linux"
feed: "Arch Linux"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://archlinux.org/news/breaking-changes-for-all-users-of-varnish-which-is-renamed-to-vinyl-cache/"
site: "https://archlinux.org/"
teaser: "The Varnish project has 2021. We followed this rename with a 2022. This upgrade results in 2023 and users are advised to study these changes and how it affects them before following the replacement. All references to \"varnish \"have been changed to \"vinyl \"in all binaries and directories. At …"
draft: false
---
<p class="synd-byline">From <a href="https://archlinux.org/">Arch Linux</a> &middot; May 25, 2026 &middot; via Arch Linux</p>

<p>The Varnish project has <a href="https://vinyl-cache.org/organization/on_vinyl_cache_and_varnish_cache.html#org-vinyl-varnish" target="_blank" rel="noopener">renamed itself to Vinyl Cache</a>. We followed this rename with a <a href="https://gitlab.archlinux.org/archlinux/packaging/packages/vinyl-cache" target="_blank" rel="noopener">new vinyl-cache package</a>. This upgrade results in <a href="https://vinyl-cache.org/docs/9.0/whats-new/upgrading-9.0.html" target="_blank" rel="noopener">breaking changes</a> and users are advised to study these changes and how it affects them before following the replacement. All references to &quot;varnish &quot;have been changed to &quot;vinyl &quot;in all binaries and directories.</p>

<p>At minimum, users will have to:</p>

<p>rename /etc/varnish to /etc/vinyl-cache</p>

<p>rename /var/lib/varnish to /var/lib/vinyl-cache</p>

<p>fix up ownership of files inside /var/lib/varnish</p>

<p>user varnish becomes vinyl</p>

<p>group varnish becomes vinyl</p>

<p>user varnishlog becomes vinyllog</p>

<p>user vcache remains the same</p>

<p>disable the old <a href="https://varnish.se" target="_blank" rel="noopener">varnish.se</a>rvice and <a href="https://varnishncsa.se" target="_blank" rel="noopener">varnishncsa.se</a>rvice systemd units</p>

<p>enable the new <a href="https://vinyl-cache.se" target="_blank" rel="noopener">vinyl-cache.se</a>rvice and <a href="https://vinylncsa.se" target="_blank" rel="noopener">vinylncsa.se</a>rvice systemd units</p>

<p>Meanwhile, the varnish package has been dropped from [extra]. We&#x27;re not currently planning to maintain a new varnish package as it&#x27;s a different upstream project.</p>

<p class="synd-source">Originally published by <a href="https://archlinux.org/">Arch Linux</a>. Read the full story at <a href="https://archlinux.org/news/breaking-changes-for-all-users-of-varnish-which-is-renamed-to-vinyl-cache/">Arch Linux</a>.</p>

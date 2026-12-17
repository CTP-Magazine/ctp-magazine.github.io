---
title: "kea >= 1:3.0.3-6 update requires manual intervention"
date: 2026-04-07T16:50:29+00:00
publisher: "Arch Linux"
feed: "Arch Linux"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://archlinux.org/news/kea-1303-6-update-requires-manual-intervention/"
site: "https://archlinux.org/"
teaser: "The kea package has moved all services to run as a dedicated kea user (instead of root ) for improved security. This change requires permission updates to the runtime files created by the kea services. Users upgrading from an existing kea installation should therefore run the following commands …"
draft: false
---
<p class="synd-byline">From <a href="https://archlinux.org/">Arch Linux</a> &middot; April 7, 2026 &middot; via Arch Linux</p>

<p>The kea package has moved all services to run as a dedicated kea user (instead of root ) for improved security. This change requires permission updates to the runtime files created by the kea services.</p>

<p>Users upgrading from an existing kea installation should therefore run the following commands after the upgrade:</p>

<p>chown kea: /var/lib/kea/* /var/log/kea/* /run/lock/kea/logger_lockfile</p>

<p>systemctl try-restart <a href="https://kea-ctrl-agent.se" target="_blank" rel="noopener">kea-ctrl-agent.se</a>rvice kea-dhcp{4,6,-ddns}.service</p>

<p>Accounts that need to interact with kea services files (e.g. lease files under /var/lib/kea, log files under /var/log/kea or configuration files under /etc/kea ) should be added to the kea group.</p>

<p class="synd-source">Originally published by <a href="https://archlinux.org/">Arch Linux</a>. Read the full story at <a href="https://archlinux.org/news/kea-1303-6-update-requires-manual-intervention/">Arch Linux</a>.</p>

---
title: "How to upgrade to Ubuntu 26.10 from 26.04"
date: 2026-12-09T16:00:49+00:00
publisher: "OMG! Ubuntu"
feed: "OMG! Ubuntu"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://www.omgubuntu.co.uk/2026/12/upgrade-to-ubuntu-2610"
site: "https://www.omgubuntu.co.uk/"
teaser: "Upgrades from Ubuntu 26.04 LTS to Ubuntu 26.10 are now live, but don't wait for your system to tell you about it because it won't. By default, Ubuntu's long-term support (LTS) releases only check for and notify you about new LTS releases. The next one of those isn't out until April 2018, so that'll …"
draft: false
---
<p class="synd-byline">From <a href="https://www.omgubuntu.co.uk/">OMG! Ubuntu</a> &middot; December 9, 2026 &middot; via OMG! Ubuntu</p>

<p>Upgrades from Ubuntu 26.04 LTS to Ubuntu 26.10 are now live, but don&#x27;t wait for your system to tell you about it because it won&#x27;t. By default, Ubuntu&#x27;s long-term support (LTS) releases only check for and notify you about new LTS releases.</p>

<p>The next one of those isn&#x27;t out until April 2018, so that&#x27;ll be quite the wait. Instead, you&#x27;ll need to manually opt in. This command does that: sudo sed -i &#x27;s/^Prompt=lts$/Prompt=normal/&#x27; /etc/update-manager/release-upgrades Why is this needed? Ubuntu 26.10 is an interim release and receives just 9 months of support (with a direct upgrade to 27.04 after 6 months).</p>

<p>[…]</p>

<p>You&#x27;re reading <a href="https://www.omgubuntu.co.uk/2026/12/upgrade-to-ubuntu-2610" target="_blank" rel="noopener">How to upgrade to Ubuntu 26.10 from 26.04</a>, a blog post from <a href="https://www.omgubuntu.co.uk" target="_blank" rel="noopener">OMG! Ubuntu</a>. Do not reproduce elsewhere without permission.</p>

<p class="synd-source">Originally published by <a href="https://www.omgubuntu.co.uk/">OMG! Ubuntu</a>. Read the full story at <a href="https://www.omgubuntu.co.uk/2026/12/upgrade-to-ubuntu-2610">OMG! Ubuntu</a>.</p>

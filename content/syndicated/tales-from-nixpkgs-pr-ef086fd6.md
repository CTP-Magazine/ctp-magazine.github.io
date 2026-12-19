---
title: "Tales from Nixpkgs - PR"
date: 2023-03-04T23:00:00+00:00
publisher: "NixOS"
feed: "NixOS"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://nixos.org/blog/stories/2023/tales-001/"
site: "https://nixos.org/blog/"
teaser: "This is the first in a new series of posts called \"Tales from Nixpkgs\" where we examine Nixpkgs commits to understand how this ecosystem works and provide a bit of visibility into the process. This also gives us a chance to show appreciation for the maintainers and perhaps also uncover interesting …"
draft: false
---
<p class="synd-byline">From <a href="https://nixos.org/blog/">NixOS</a> &middot; March 4, 2023 &middot; via NixOS</p>

<p>This is the first in a new series of posts called &quot;Tales from Nixpkgs&quot; where we examine Nixpkgs commits to understand how this ecosystem works and provide a bit of visibility into the process. This also gives us a chance to show appreciation for the maintainers and perhaps also uncover interesting stories along the way.</p>

<p>Let&#x27;s take a look at a randomly picked commit from the last year of Nixpkgs:</p>

<p>git log --pretty=oneline --since 1y | shuf | head -n1 | cut -f1 -d&#x27; &#x27; | xargs git show commit 785bafc33818503172c7eecb60af711d794195b3 Merge: e7d00dfbd39 1e69e5c4280 Author: Fabian Affolter &lt;<a href="mailto:mail@fabian-affolter.ch">mail@fabian-affolter.ch</a>&gt; Date: Fri Mar 3 15:05:51 2023 +0100 Merge pull request #219037 from fabaff/openai-bump python310Packages.openai: 0.26.5 -&gt; 0.27.0</p>

<p>The original PR for this is <a href="https://github.com/NixOS/nixpkgs/pull/219037" target="_blank" rel="noopener">#219037</a>. The motivation is to update the version of the openai Python package. It looks like along the way there is also a related update to shell-genie and some improvements to the metadata in Nixpkgs. A simple version bump is usually simpler, but this example is good because it will help us explain a few things along the way.</p>

<p>The entails taking a look at the build recipe and updating a few things:</p>

<p class="synd-source">Originally published by <a href="https://nixos.org/blog/">NixOS</a>. Read the full story at <a href="https://nixos.org/blog/stories/2023/tales-001/">NixOS</a>.</p>

---
title: "Debug packages changes"
date: 2026-12-15T11:15:46+00:00
publisher: "Undeadly"
feed: "Undeadly (OpenBSD Journal)"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://undeadly.org/cgi?action=article;sid=20261215111546"
site: "https://undeadly.org/cgi/"
teaser: "Changes are coming to debug packages, with some renaming fallout but likely improved mirroring, says Marc Espie (espie@ ), who writes in: debug packages names have just changed from, e.g., debug-firefox to firefox.dbg. This was done for two reasons: - package naming rules would prevent 7zip from …"
draft: false
---
<p class="synd-byline">From <a href="https://undeadly.org/cgi/">Undeadly</a> &middot; December 15, 2026 &middot; via Undeadly (OpenBSD Journal)</p>

<p>Changes are coming to debug packages, with some renaming fallout but likely improved mirroring, says Marc Espie (espie@ ), who writes in:</p>

<p>debug packages names have just changed from, e.g.,</p>

<p>debug-firefox to firefox.dbg.</p>

<p>This was done for two reasons:</p>

<p>- package naming rules would prevent 7zip from getting a debug package (as a -&lt;digit&gt; signifies a version number, thus debug-7zip would have been version 7zip of the &quot;debug&quot; software)</p>

<p>- synching mirrors happen alphabetically. With the large size of package snapshots, debug packages would often be out of synch.</p>

<p>Note that in order to use debug packages, you still need to install the debug package that matches your software precisely, as the tooling requires debug information that was emitted during the same build, and that you need the newer gdb program that comes from a package, as the old GPLv2 gdb in base doesn&#x27;t support separate debug information.</p>

<p><a href="https://undeadly.org/cgi?action=article;sid=20261215111546" target="_blank" rel="noopener">Read more…</a></p>

<p class="synd-source">Originally published by <a href="https://undeadly.org/cgi/">Undeadly</a>. Read the full story at <a href="https://undeadly.org/cgi?action=article;sid=20261215111546">Undeadly</a>.</p>

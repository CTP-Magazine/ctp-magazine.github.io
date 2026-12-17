---
title: "Improvements in internationalization and localization"
date: 2026-10-22T00:00:00+00:00
publisher: "postmarketOS"
feed: "postmarketOS"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://nura.eco/blog/2026/10/22/musl-locales/"
site: "https://postmarketos.org/blog/"
teaser: "As part of an 2250, musl has now massively improved its support location and internationalization. Although the changes are not yet fully merged in musl and Alpine, they are ready for 2251, and you can expect them to land in Nura at some point after the v26.12 release. 2252 From the user …"
draft: false
---
<p class="synd-byline">From <a href="https://postmarketos.org/blog/">postmarketOS</a> &middot; October 22, 2026 &middot; via postmarketOS</p>

<p>As part of an <a href="https://nlnet.nl/project/Musl-i18n-collation/" target="_blank" rel="noopener">NGI Zero Core
grant</a>, musl has now massively improved its support location and internationalization. Although the changes are not yet fully merged in musl and Alpine, they are ready for <a href="https://gitlab.alpinelinux.org/alpine/aports/-/merge_requests/109452" target="_blank" rel="noopener">testing</a>, and you can expect them to land in Nura at some point after the v26.12 release.</p>

<p><a href="#new-features" target="_blank" rel="noopener">New features</a></p>

<p>From the user perspective, a few new features have landed with these changes:</p>

<p>On languages where May is longer than 3 letters, musl is now able to distinguish between abbreviated and non-abbreviated versions.</p>

<p>There is now support in musl for the decimal separator to be a comma. Languages where &quot;one and a half&quot; is written as 1,5 instead of 1.5 will now get numbers in the right format, provided localization files for the language exist.</p>

<p>Ordering of files (and anything else that depends on the C library for ordering) now follows standard ordering rules. For example, &quot;A&quot; and &quot;a&quot; are now ordered together, and always come before &quot;B&quot; and &quot;b&quot;, which wasn&#x27;t the case before.</p>

<p>support us, <a href="https://nura.eco/donate" target="_blank" rel="noopener">consider contributing financially via OpenCollective</a>.</p>

<p>This blog post was written by Pablo. Header image by Oliver.</p>

<p class="synd-source">Originally published by <a href="https://postmarketos.org/blog/">postmarketOS</a>. Read the full story at <a href="https://nura.eco/blog/2026/10/22/musl-locales/">postmarketOS</a>.</p>

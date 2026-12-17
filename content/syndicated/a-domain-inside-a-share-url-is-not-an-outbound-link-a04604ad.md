---
title: "A domain inside a share URL is not an outbound link"
date: 2026-12-17T14:46:02+00:00
publisher: "DEV Community"
feed: "DEV.to"
topic: computing
class: "EXCERPT + LINK"
original_url: "https://dev.to/laconicleon/a-domain-inside-a-share-url-is-not-an-outbound-link-2ghf"
site: "https://dev.to/"
teaser: "When checking links in an HTML page, a substring test is tempting: if \"publisher.example\" in href: count += 1 That can count a social-share URL, a query parameter, a fragment, or a different hostname. The page may mention the publisher many times while offering only one actual link to it. A useful …"
draft: false
---
<p class="synd-byline">From <a href="https://dev.to/">DEV Community</a> &middot; December 17, 2026 &middot; via DEV.to</p>

<p>When checking links in an HTML page, a substring test is tempting:</p>

<p>if &quot;publisher.example&quot; in href: count += 1</p>

<p>That can count a social-share URL, a query parameter, a fragment, or a different hostname. The page may mention the publisher many times while offering only one actual link to it. A useful audit needs to preserve what the browser will navigate to, rather than treating every appearance of a string as a placement.</p>

<p>Disclosure: this article and its independently written Python example were generated with an AI agent for the Riddle List project. The finite checks were run before publication. I operate Riddle List; this is an engineering note, not a publisher endorsement or an indexing claim.</p>

<p>Start with a negative example</p>

<p>Consider <a href="https://social.example/share?url=https://publisher.example/play/" target="_blank" rel="noopener">https://social.example/share?url=https://publisher.example/play/</a>. The hostname is social.example. The publisher address is a value carried by that other site&#x27;s request. A substring test says yes; a direct-destination check should say no.</p>

<p>An equally misleading example is <a href="https://publisher.example.evil.example/play/" target="_blank" rel="noopener">https://publisher.example.evil.example/play/</a>. The left part looks familiar, but the complete hostname differs. In <a href="mailto:https://publisher.example@evil.example/play/,">https://publisher.example@evil.example/play/,</a> the apparently familiar domain is user-info rather than the host. Do not strip the suspicious part and then label the remainder as a verified publisher link.</p>

<p class="synd-source">Originally published by <a href="https://dev.to/">DEV Community</a>. Read the full story at <a href="https://dev.to/laconicleon/a-domain-inside-a-share-url-is-not-an-outbound-link-2ghf">DEV Community</a>.</p>

---
title: "1Password's AI patching benchmark is misleading"
date: 2026-09-15T11:00:00+00:00
publisher: "Trail of Bits Blog"
feed: "Trail of Bits Blog"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://blog.trailofbits.com/2026/09/15/1passwords-ai-patching-benchmark-is-misleading/"
site: "https://blog.trailofbits.com/"
teaser: "1Password's 1970, published on August 6, 2026, gives defenders a misleading picture of AI patching. Its headline says models produced clean fixes only 26% of the time. That figure includes experiments that deliberately instructed agents to apply the wrong fix, along with experiments in which …"
draft: false
---
<p class="synd-byline">From <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a> &middot; September 15, 2026 &middot; via Trail of Bits Blog</p>

<p>1Password&#x27;s <a href="https://1password.com/blog/why-ai-generated-patches-still-require-human-review" target="_blank" rel="noopener">FLAWED report</a>, published on August 6, 2026, gives defenders a misleading picture of AI patching. Its headline says models produced clean fixes only 26% of the time. That figure includes experiments that deliberately instructed agents to apply the wrong fix, along with experiments in which agents could not compile or test their patches.</p>

<p>The report risks making defenders less effective by discouraging them from using technology that could help them fix more vulnerabilities. Teams that take its headline at face value may leave repairable vulnerabilities unaddressed.</p>

<p>We want our work to help defenders fix more vulnerabilities. This post shares real-world data on human and agent patch quality from our consulting projects and Patch the Planet. We&#x27;re also releasing two agent skills: <a href="https://github.com/trailofbits/skills/tree/main/plugins/post-patch-validation" target="_blank" rel="noopener">post-patch-validation</a> to help agents test fixes, and <a href="https://github.com/trailofbits/skills/tree/main/plugins/review-walkthrough" target="_blank" rel="noopener">review-walkthrough</a> to help engineers review them.</p>

<p>How the experiment produces a misleading headline</p>

<p>Our review of 1Password&#x27;s <a href="https://github.com/Off-by-1-Labs/FLAWED/tree/2d3d15693b155873709bcf0daa247c2f0221d694" target="_blank" rel="noopener">code and data</a> found four choices that make its 26% clean-fix rate a misleading guide to ordinary patching work. <a href="#fn:1" target="_blank" rel="noopener">1</a></p>

<p class="synd-source">Originally published by <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a>. Read the full story at <a href="https://blog.trailofbits.com/2026/09/15/1passwords-ai-patching-benchmark-is-misleading/">Trail of Bits Blog</a>.</p>

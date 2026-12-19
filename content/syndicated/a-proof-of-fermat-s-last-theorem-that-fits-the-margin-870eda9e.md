---
title: "A “proof” of Fermat’s Last Theorem that fits the margin"
date: 2026-09-09T11:00:00+00:00
publisher: "Trail of Bits Blog"
feed: "Trail of Bits Blog"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://blog.trailofbits.com/2026/09/09/a-proof-of-fermats-last-theorem-that-fits-the-margin/"
site: "https://blog.trailofbits.com/"
teaser: "Fermat famously claimed to have a \"truly marvelous proof\" of his 2002, but he never wrote it down, insisting the margin of his page was too narrow to contain it. A few centuries later, Anthropic announced a complete 2003 of Lean code (clearly not what Fermat intended). Luckily, we found a …"
draft: false
---
<p class="synd-byline">From <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a> &middot; September 9, 2026 &middot; via Trail of Bits Blog</p>

<p>Fermat famously claimed to have a &quot;truly marvelous proof&quot; of his <a href="https://en.wikipedia.org/wiki/Fermat%27s_Last_Theorem" target="_blank" rel="noopener">Last Theorem</a>, but he never wrote it down, insisting the margin of his page was too narrow to contain it. A few centuries later, Anthropic announced a complete <a href="https://www.anthropic.com/research/formalizing-fermats-last-theorem" target="_blank" rel="noopener">formalization of Fermat’s Last Theorem using 13 million lines</a> of Lean code (clearly not what Fermat intended).</p>

<p>Luckily, we found a wonderfully cursed <a href="https://github.com/leanprover/lean4/issues/14684" target="_blank" rel="noopener">Lean bug</a>, shown below, that suggests the proof may have fit the margin after all. The issue affects all stable versions of Lean up to 4.33.1, and the patch is incorporated in v4.34.0-rc1.</p>

<p>A &quot;checked&quot; proof of Fermat&#x27;s Last Theorem using Lean 4.33.1</p>

<p>The blue checkmarks in the screenshot above would suggest that Lean considers this proof correct. This seems odd given the amount of work Sir Andrew Wiles put into this problem and the vast size of Claude&#x27;s proof. So what is going on?</p>

<p>The &quot;proof&quot; clearly doesn&#x27;t make any sense and exploits an issue in Lean. We found the issue while using GPT-5.6 to experiment with a new skill for code review. We want to clarify up front that the issue is not a kernel <a href="https://github.com/leanprover/lean4/pull/14806" target="_blank" rel="noopener">soundness issue</a>, but it happens to nicely fit any discussion of strings, lengths, and substrings.</p>

<p class="synd-source">Originally published by <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a>. Read the full story at <a href="https://blog.trailofbits.com/2026/09/09/a-proof-of-fermats-last-theorem-that-fits-the-margin/">Trail of Bits Blog</a>.</p>

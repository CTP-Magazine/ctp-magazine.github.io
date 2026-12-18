---
title: "Monotonic Stack: Next Greater Element and Histogram"
date: 2026-12-09T04:31:28+00:00
publisher: "DEV Community"
feed: "DEV.to"
topic: computing
class: "EXCERPT + LINK"
original_url: "https://dev.to/codekairo/monotonic-stack-next-greater-element-and-histogram-1jd0"
site: "https://dev.to/"
teaser: "First published on CodeKairo, where the figures in this lesson are animated step by step. In short: A monotonic stack is a stack whose values are kept in sorted order — always increasing or always decreasing from bottom to top. Before pushing a new element you pop everything that would break the …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/monotonic-stack-next-greater-element-and-histogram-12d001dd/https-3A-2F-2Fapi.codekairo.com-2Fapi-2Fseo-2Fcard.png-3Fpath-3D-252Froadmap-252.jpg"
image_credit: "DEV Community"
image_license: "Source image"
image_source_url: "https://dev.to/codekairo/monotonic-stack-next-greater-element-and-histogram-1jd0"
image_source_label: "DEV Community"
---
<p class="synd-byline">From <a href="https://dev.to/">DEV Community</a> &middot; December 9, 2026 &middot; via DEV.to</p>

<p>First published on CodeKairo, where the figures in this lesson are animated step by step. In short: A monotonic stack is a stack whose values are kept in sorted order — always increasing or always decreasing from bottom to top.</p>

<p>Before pushing a new element you pop everything that would break the order, and each pop answers a question such as &quot;what is the next greater element?&quot;. Every index is pushed and popped at most once, so a whole pass takes O(n) time.</p>

<p>Some questions ask the same thing about every element of an array: what is the first larger number to its right? How many days until a warmer one? What is the nearest smaller value to its left? Answering each separately costs O(n²) in all.</p>

<p>A monotonic stack answers all of them in one pass, and pushed a little further it solves a classic hard problem: the largest rectangle in a histogram. A monotonic stack is an ordinary stack with one rule: its values are always sorted, increasing or decreasing from bottom to top. Why checking every pair is too slow Take the next greater element: for each position, the first value to its right that …</p>

<p class="synd-source">Originally published by <a href="https://dev.to/">DEV Community</a>. Read the full story at <a href="https://dev.to/codekairo/monotonic-stack-next-greater-element-and-histogram-1jd0">DEV Community</a>.</p>

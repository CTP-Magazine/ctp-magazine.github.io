---
title: "Efficient Mixture-of-Experts with Speculative Decoding via Expert Coactivation"
date: 2026-12-17T00:00:00+00:00
publisher: "Apple"
feed: "Apple Machine Learning Journal"
topic: technology-ai
class: "EXCERPT + LINK"
original_url: "https://machinelearning.apple.com/research/efficient-mixture-experts-speculative-decoding"
site: "https://machinelearning.apple.com/"
teaser: "Mixture-of-Experts (MoE) models are increasingly deployed alongside Speculative Decoding (SD) to accelerate inference, but combining the two is challenging. SD improves the inference speed of dense models by verifying groups of tokens in parallel. However, the inference speedup for SD with MoEs …"
draft: false
---
<p class="synd-byline">From <a href="https://machinelearning.apple.com/">Apple</a> &middot; December 17, 2026 &middot; via Apple Machine Learning Journal</p>

<p>Mixture-of-Experts (MoE) models are increasingly deployed alongside Speculative Decoding (SD) to accelerate inference, but combining the two is challenging. SD improves the inference speed of dense models by verifying groups of tokens in parallel. However, the inference speedup for SD with MoEs depends heavily on the number of tokens being verified.</p>

<p>Using more verification tokens results in more experts being transferred from DRAM to the Neural Processing Unit (NPU), which increases the memory transfer cost. This negatively impacts model runtime, as memory transfer is typically the bottleneck…</p>

<p class="synd-source">Originally published by <a href="https://machinelearning.apple.com/">Apple</a>. Read the full story at <a href="https://machinelearning.apple.com/research/efficient-mixture-experts-speculative-decoding">Apple</a>.</p>

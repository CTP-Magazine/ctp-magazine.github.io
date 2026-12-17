---
title: "Knack: Sample-Efficient On-the-Job Learning for Fixed-Option and Ranking Tasks"
date: 2026-12-10T00:00:00+00:00
publisher: "Apple"
feed: "Apple Machine Learning Journal"
topic: technology-ai
class: "EXCERPT + LINK"
original_url: "https://machinelearning.apple.com/research/knack-sample-efficient-learning"
site: "https://machinelearning.apple.com/"
teaser: "Small language models rarely run production decisions because they trail large models without fine-tuning. Yet parameter count mainly limits knowledge and single-pass depth limits multi-step reasoning. For classification, tagging and reranking, a 0.8B model's pretrained features already suffice and …"
draft: false
---
<p class="synd-byline">From <a href="https://machinelearning.apple.com/">Apple</a> &middot; December 10, 2026 &middot; via Apple Machine Learning Journal</p>

<p>Small language models rarely run production decisions because they trail large models without fine-tuning. Yet parameter count mainly limits knowledge and single-pass depth limits multi-step reasoning. For classification, tagging and reranking, a 0.8B model&#x27;s pretrained features already suffice and need only supervision.</p>

<p>We present Knack (Qwen3.5-0.8B), which learns online while serving inputs with no human labels. System 1 fetches 50 candidates from a frozen layer-7 bank, aligns them via a contextualizer, and ranks all 50 in one pass, while an asynchronous teacher labels a shift-aware subset…</p>

<p class="synd-source">Originally published by <a href="https://machinelearning.apple.com/">Apple</a>. Read the full story at <a href="https://machinelearning.apple.com/research/knack-sample-efficient-learning">Apple</a>.</p>

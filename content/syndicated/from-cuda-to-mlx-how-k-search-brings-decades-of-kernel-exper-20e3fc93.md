---
title: "From CUDA to MLX: How K-Search Brings Decades of Kernel Expertise to Apple Silicon"
date: 2026-07-29T09:00:00+00:00
publisher: "Berkeley AI Research"
feed: "BAIR"
topic: technology-ai
class: "EXCERPT + LINK"
original_url: "https://bair.berkeley.edu/blog/2026/07/29/cuda-to-mlx-k-search/"
site: "https://bair.berkeley.edu/blog/"
teaser: "Figure 1: CUDA-to-MLX optimization translation map. CUDA optimization knowledge can be translated into architecture-native MLX strategies rather than copied instruction-for-instruction. We face a new epoch in computing. Hardware is changing rapidly — not just faster GPUs, but a growing range of …"
draft: false
---
<p class="synd-byline">From <a href="https://bair.berkeley.edu/blog/">Berkeley AI Research</a> &middot; July 29, 2026 &middot; via BAIR</p>

<p>Figure 1: CUDA-to-MLX optimization translation map. CUDA optimization knowledge can be translated into architecture-native MLX strategies rather than copied instruction-for-instruction.</p>

<p>We face a new epoch in computing. Hardware is changing rapidly — not just faster GPUs, but a growing range of chips from different vendors, each with its own architecture and often tailored to specific AI workloads. Software is changing just as fast, and AI coding tools now generate in minutes what took months of effort a few years ago.</p>

<p>With so much of computing now centered on AI, GPU kernels are a crucial component of its success. These are the low-level programs that run inside the GPU, and writing efficient ones is far from obvious — it takes years of expertise to get right.</p>

<p>Transferring a kernel from one vendor&#x27;s hardware to another is harder still, and often means rediscovering the same optimizations from scratch. The CUDA ecosystem, for example, has accumulated decades of hard-won kernel expertise: hand-tuned implementations of attention, state space models, and other critical operations representing thousands of engineering hours. Newer hardware ecosystems (Apple Silicon, custom AI accelerators, and others) are growing fast but lack this depth.</p>

<p class="synd-source">Originally published by <a href="https://bair.berkeley.edu/blog/">Berkeley AI Research</a>. Read the full story at <a href="https://bair.berkeley.edu/blog/2026/07/29/cuda-to-mlx-k-search/">Berkeley AI Research</a>.</p>

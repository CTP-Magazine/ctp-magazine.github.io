---
title: "Scaling Laws for Rosetta Neurons: Universality, Superposition, and Specialization"
date: 2026-12-14T08:00:00+00:00
publisher: "Berkeley AI Research"
feed: "BAIR"
topic: technology-ai
class: "EXCERPT + LINK"
original_url: "https://bair.berkeley.edu/blog/2026/12/14/rosetta-neuron-scaling/"
site: "https://bair.berkeley.edu/blog/"
teaser: "Figure 1. A neuron-level scaling law. We study how neuron populations scale using Rosetta Neurons (1024): \"universal\" MLP neurons that recur across different models. We identify these neurons separately within language and vision models, and observe that their population follows a sublinear power …"
draft: false
---
<p class="synd-byline">From <a href="https://bair.berkeley.edu/blog/">Berkeley AI Research</a> &middot; December 14, 2026 &middot; via BAIR</p>

<p>Figure 1. A neuron-level scaling law. We study how neuron populations scale using Rosetta Neurons (<a href="https://arxiv.org/abs/2306.09346" target="_blank" rel="noopener">Dravid*, Gandelsman* et al., 2023</a>): &quot;universal&quot; MLP neurons that recur across different models. We identify these neurons separately within language and vision models, and observe that their population follows a sublinear power law in model size (total number of MLP neurons).</p>

<p>This means they grow in absolute count but occupy a shrinking fraction of the total neuron population. We further observe a Neuron Polarization Effect: Rosetta Neurons become more selective with scale, consistent with increasing monosemanticity, separating from a growing non-Rosetta population that remains polysemantic.</p>

<p>We develop an analytical model tying these trends to superposition. Each cloud represents the neurons in one model. Blue dots are Rosetta Neurons, each connected to its match in the other model. Hover or click on the blue dots to visualize some of them.</p>

<p>0 Overview</p>

<p class="synd-source">Originally published by <a href="https://bair.berkeley.edu/blog/">Berkeley AI Research</a>. Read the full story at <a href="https://bair.berkeley.edu/blog/2026/12/14/rosetta-neuron-scaling/">Berkeley AI Research</a>.</p>

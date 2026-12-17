---
title: "Local Cost Observable Circuits for Loss Signal Supervision in Quantum Siamese Networks"
date: 2026-12-17T05:00:00+00:00
publisher: "arXiv / Cornell"
feed: "arXiv — Quantum Physics (quant-ph)"
topic: physics
class: "ABSTRACT + LINK"
original_url: "https://arxiv.org/abs/2612.25171"
site: "https://arxiv.org/"
teaser: "arXiv:2612.25171v1 Announce Type: new Abstract: Quantum siamese networks provide a parameter-efficient way to learn pairwise similarity, but switch-multiplexed designs trained only with final global measurements can lose useful VQC-dependent signal or rely on post-quantum classical heads. We …"
draft: false
---
<p class="synd-byline">From <a href="https://arxiv.org/">arXiv / Cornell</a> &middot; December 17, 2026 &middot; via arXiv — Quantum Physics (quant-ph)</p>

<p>arXiv:2612.25171v1 Announce Type: new Abstract: Quantum siamese networks provide a parameter-efficient way to learn pairwise similarity, but switch-multiplexed designs trained only with final global measurements can lose useful VQC-dependent signal or rely on post-quantum classical heads. We propose a local-cost-supervised quantum siamese architecture.</p>

<p>The method introduces switch-controlled local observable blocks for intermediate quantum embeddings distance/overlap supervision and a weighted aggregation circuit that estimates a combined local-global cost term using a single circuit run. This would otherwise have required multiple circuit runs for each of the local cost terms as the state of the circuit collapses after each measurement for the local cost terms.</p>

<p>On the BindingDB drug-protein interaction benchmark using the Gao/BridgeDPI split, our method improves unseen-protein generalization without a post-quantum classical head, achieving 89.99 ACC and 94.54 AUROC as compared to 87.71 ACC and 93.11 AUROC for the best Qiamese with post-quantum classical head baseline. We also conduct testing on the PneumoniaMNIST dataset and achieve best metrics of 86.80 ACC and 90.24 AUROC. The results suggest that local observable supervision can improve trainability and reduce dependence on classical post-processing in quantum siamese models.</p>

<p class="synd-source">Originally published by <a href="https://arxiv.org/">arXiv / Cornell</a>. This is the abstract only. Read the full paper at <a href="https://arxiv.org/abs/2612.25171">arXiv / Cornell</a>.</p>

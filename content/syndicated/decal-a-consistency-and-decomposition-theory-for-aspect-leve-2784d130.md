---
title: "DECAL: A Consistency and Decomposition Theory for Aspect-Level Alignment Evaluation of Multi-Modal Image Generation"
date: 2026-12-08T05:00:00+00:00
publisher: "arXiv / Cornell"
feed: "arXiv — Computer Science, Computation and Language (cs.CL)"
topic: technology-ai
class: "ABSTRACT + LINK"
original_url: "https://arxiv.org/abs/2612.07999"
site: "https://arxiv.org/"
teaser: "arXiv:2612.07999v1 Announce Type: new Abstract: Multi-modal image generation models are increasingly evaluated by vision-language model (VLM) judges that score the alignment between a generated image and its conditioning prompt. While recent benchmarks report strong human correlation for such …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/decal-a-consistency-and-decomposition-theory-for-aspect-leve-2784d130/JWST-Telescope-alignment-evaluation-image-labeled.jpg"
image_credit: "NASA/STScI"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AJWST_Telescope_alignment_evaluation_image_labeled.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://arxiv.org/">arXiv / Cornell</a> &middot; December 8, 2026 &middot; via arXiv — Computer Science, Computation and Language (cs.CL)</p>

<p>arXiv:2612.07999v1 Announce Type: new Abstract: Multi-modal image generation models are increasingly evaluated by vision-language model (VLM) judges that score the alignment between a generated image and its conditioning prompt. While recent benchmarks report strong human correlation for such judges, the theoretical status of these estimators has remained opaque: no formal consistency guarantee exists, the empirical advantage of aspect-level decomposition over holistic scoring lacks an explanation, and the stability of generator rankings under judge perturbation is unknown.</p>

<p>We propose DECAL, a decomposition-aware consistency theory for aspect-level alignment evaluation. We model the alignment score as a latent functional and the VLM judge as a bounded-bias estimator, then prove a finite-sample concentration inequality with an explicit consistency rate, a variance-reduction theorem showing that aspect decomposition reduces estimation variance continuously in the cross-aspect query-noise correlation, and a ranking-stability theorem with an explicit sample-complexity bound for reliable ranking.</p>

<p>We further connect evaluation-side variance reduction to generation-side entropy-guided exploration and representation compression through a mutual-information view. Synthetic and reference-based experiments on four alignment benchmarks against eight baselines confirm the predicted rates and show that DECAL-guided estimator choices yield up to 18.6\% relative variance reduction and 5.2 points higher human-preference correlation than the strongest holistic baseline.</p>

<p class="synd-source">Originally published by <a href="https://arxiv.org/">arXiv / Cornell</a>. This is the abstract only. Read the full paper at <a href="https://arxiv.org/abs/2612.07999">arXiv / Cornell</a>.</p>

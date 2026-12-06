---
title: "Systematic comparison of color representations between humans and deep neural networks: Towards predicting human color perception in a vast color space"
date: 2026-12-03T14:00:00+00:00
publisher: "PLOS"
feed: "PLOS Computational Biology"
topic: nbic
class: "FULL TEXT"
original_url: "https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1013855"
site: "https://journals.plos.org/ploscompbiol/"
teaser: "by Nipun Ravindu Wickramanayaka, Masafumi Oizumi The representational structure of human color perception across a vast color space remains incompletely understood. While classical studies measured numerous color pairs, these measurements compared only similar colors, and exploring the global …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/systematic-comparison-of-color-representations-between-human-65974775/Color-temperature-comparison-of-5-CFLs.jpg"
image_credit: "User:Splarka"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AColor_temperature_comparison_of_5_CFLs.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://journals.plos.org/ploscompbiol/">PLOS</a> &middot; December 3, 2026 &middot; via PLOS Computational Biology</p>

<p>by Nipun Ravindu Wickramanayaka, Masafumi Oizumi</p>

The representational structure of human color perception across a vast color space remains incompletely understood. While classical studies measured numerous color pairs, these measurements compared only similar colors, and exploring the global relationships among thousands of colors has been infeasible due to the time costs of psychophysical experiments. Given these constraints, deep neural networks (DNNs) have attracted attention as a promising tool for providing proxies or predictions of human perception beyond psychophysical experiments. However, it remains unclear which DNNs possess embeddings that geometrically align with human color perception. Furthermore, it is unclear which learning paradigm enables DNNs to acquire a color representation that aligns with that of humans. Here, we systematically investigate which learning paradigm enables DNNs to produce a color representation that is structurally congruent with that of humans, with a focus on three types: self-supervised learning (SSL) that trains on images alone by image reconstruction, supervised learning (SL) that trains on images with category labels, and contrastive language-image pre-training (CLIP) that trains on image-text pairs. We compared the embeddings of DNNs with the human similarity judgments of 93 colors using a rigorous unsupervised method, Gromov-Wasserstein Optimal Transport (GWOT). Our results show that, while each learning paradigm acquires color representations that strongly align with human data at the fine-item level in early layers, only CLIP sustains such a representation at the output. Furthermore, when we leveraged a key advantage of DNNs and investigated the representational structure of 4096 colors, the early layers of each learning paradigm and the output of CLIP consistently converged on their own characteristic structures. These structures present plausible predictions for the large-scale human color representation. Our work demonstrates an approach for exploring unknown territories of human perception using computational models validated in a limited empirical space, and provides predictions for future large-scale psychophysical experiments.

<p class="synd-source">Originally published by <a href="https://journals.plos.org/ploscompbiol/">PLOS</a>. Read the original at <a href="https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1013855">PLOS</a>.</p>

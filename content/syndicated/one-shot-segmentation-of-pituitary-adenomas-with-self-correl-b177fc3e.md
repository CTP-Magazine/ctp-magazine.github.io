---
title: "One-shot segmentation of pituitary adenomas with self-correlation and cross-correlation learning: a cross-center study"
date: 2026-12-18T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Neuroscience"
topic: consciousness
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fnins.2026.1948432"
site: "https://www.frontiersin.org/journals/neuroscience/"
teaser: "Accurate magnetic resonance imaging (MRI) segmentation of pituitary adenomas is essential for managing neurological diseases. Conventional deep neural networks require extensive annotated data and their performance often decreases when they are deployed at a new center. Few-shot segmentation can …"
draft: false
image: "https://ctp-magazine.github.io/syndicated/images/one-shot-segmentation-of-pituitary-adenomas-with-self-correl-b177fc3e/Gut-brain-microbiome-axis.jpg"
image_credit: "U3239091"
image_license: "CC0"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AGut-brain-microbiome_axis.png"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/neuroscience/">Frontiers Media</a> &middot; December 18, 2026 &middot; via Frontiers in Neuroscience</p>

Accurate magnetic resonance imaging (MRI) segmentation of pituitary adenomas is essential for managing neurological diseases. Conventional deep neural networks require extensive annotated data and their performance often decreases when they are deployed at a new center. Few-shot segmentation can address this limitation. This study adapted the Self-Correlation and Cross-Correlation Learning Network (SCCNet), originally developed for remote sensing images, to pituitary MRI (MRI-SCCNet). The cross-matching and self-matching modules of the original framework were retained and its spectral module was redesigned for single-channel MRI. The affinity matrix combines DINOv2 semantic features with pixel intensity and gradient information. The model was trained at one center and deployed at a second center using only one annotated support image, without retraining or fine-tuning. A total of 170 patients with pituitary adenomas from two medical centers were included. Under the one-shot setting, MRI-SCCNet achieved mDice values of 77.35% on the Center A validation set and 71.12% on the independent external test set, higher than those of the compared few-shot methods. For the clinically challenging microadenoma subgroup at the external center, the model achieved an mDice of 62.96%. Ablation studies showed that both the self-matching module and MRI-adapted spectral module contributed to performance and the MRI-adapted spectral module achieved a higher mDice than the original spectral module. These results suggest that self- and cross-correlation learning, once adapted to MRI characteristics, can support pituitary adenoma segmentation at a new center with minimal annotation and may assist radiological diagnosis and preoperative planning.

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/neuroscience/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fnins.2026.1948432">Frontiers Media</a>.</p>

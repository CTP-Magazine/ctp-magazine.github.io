---
title: "Dual-scale feature fusion network for industrial unmanned aerial vehicle propeller fault diagnosis"
date: 2026-12-17T14:00:00+00:00
publisher: "PLOS"
feed: "PLOS ONE"
topic: consciousness
class: "FULL TEXT"
original_url: "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0364700"
site: "https://journals.plos.org/plosone/"
teaser: "by Jiejing Li, Weishan Dou, Qian Wu Abnormal vibration caused by propeller faults is a major contributor to multi-rotor unmanned aerial vehicle (UAV) accidents. Discrete wavelet transform (DWT) features have a channel–coefficient structure that can be retained during input organization and …"
draft: false
image: "https://ctp-magazine.github.io/syndicated/images/dual-scale-feature-fusion-network-for-industrial-unmanned-ae-b55d4fba/Solar-System-planets-dual-scale.jpg"
image_credit: "NASAEdited by Jonathan Chone and PlanetUser"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3ASolar_System_planets%2C_dual_scale.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://journals.plos.org/plosone/">PLOS</a> &middot; December 17, 2026 &middot; via PLOS ONE</p>

<p>by Jiejing Li, Weishan Dou, Qian Wu</p>

Abnormal vibration caused by propeller faults is a major contributor to multi-rotor unmanned aerial vehicle (UAV) accidents. Discrete wavelet transform (DWT) features have a channel–coefficient structure that can be retained during input organization and sensor-channel modeling. To use this structure, this paper proposes a Dual-Scale Feature Fusion Network for UAV propeller fault diagnosis. A physics-aware reshaping module maps feature vectors into two-dimensional feature maps according to the sensor configuration. A dual-branch Depthwise CNN separately processes low- and high-frequency components, while FreqDropout applies channel masking to the high-frequency input during training. Dual-Axis Attention (DAA) extends the attention sequence through feature-axis transposition and uses stochastic depth to mitigate overfitting, modeling learned-feature correlations along the feature axis and associations among sensor channels along the channel axis. The original evaluation reported 12,096 windows from nine 3DR Solo classes, with a class-stratified 70:15:15 window-level split and 1,815 test windows. The proposed model achieved 99.45% accuracy, compared with 95.81% for MLP. The reported F1-score was 99.45%, and the accuracy exceeded that of MLP by 3.64 percentage points. A separate five-seed experiment with 264-dimensional inputs achieved 99.06 ± 0.10% accuracy, compared with 99.33 ± 0.05% for MLP. These evaluations use different feature sets. The additional ablations quantify training-seed variation; the evaluation does not measure generalization to independent flights. The source code is publicly available at https://github.com/Firefly-zoo/PLos_One.git.

<p class="synd-source">Originally published by <a href="https://journals.plos.org/plosone/">PLOS</a>. Read the original at <a href="https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0364700">PLOS</a>.</p>

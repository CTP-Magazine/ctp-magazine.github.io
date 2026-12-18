---
title: "Multimodal MRI brain lesion segmentation using parallel autoencoder gateways for orthogonally diffused augmentation network"
date: 2026-12-02T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Computer Science"
topic: technology-ai
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fcomp.2026.1978148"
site: "https://www.frontiersin.org/journals/computer-science/"
teaser: "In neuroimaging, precise segmentation of brain lesions remains challenging, especially for small and heterogeneous abnormalities in multimodal magnetic resonance imaging (MRI), and no single automated method has become standard. This study introduces Parallel Autoencoder Gateways for Orthogonally …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/multimodal-mri-brain-lesion-segmentation-using-parallel-auto-0c9747c1/Belgrad-Museum-of-Science-and-Technology-Bull-computer-rack.jpg"
image_credit: "Александр Сигачёв"
image_license: "CC0"
image_source_url: "https://commons.wikimedia.org/wiki/File%3ABelgrad_-_Museum_of_Science_and_Technology_-_Bull_computer_rack.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/computer-science/">Frontiers Media</a> &middot; December 2, 2026 &middot; via Frontiers in Computer Science</p>

<p>In neuroimaging, precise segmentation of brain lesions remains challenging, especially for small and heterogeneous abnormalities in multimodal magnetic resonance imaging (MRI), and no single automated method has become standard. This study introduces Parallel Autoencoder Gateways for Orthogonally Diffused Augmentation Network (PAGODA-Net), a dual-encoder framework that learns 7 T-informed representations from standard 3 T images to improve lesion segmentation, with atlas-based estimation of lesion overlap with functional territories available as a post-hoc output, illustrated qualitatively.</p>

<p>It uses Information-Linked Attenuation Gateways (ILAG) and Residual Adaptor (RA) modules for multi-scale feature fusion, within a pipeline that combines automated labeling, image augmentation, and wavelet-affine transformation. PAGODA-Net was evaluated in three independent segmentation experiments: enhancing-tumor segmentation on a volume-stratified BraTS 2021 cohort (n = 120), whole-tumor segmentation on an independent BraTS 2022 cohort (n = 130), delineation of Brodmann area 4 motor territories in a 7 T motor cohort that includes GAN-synthesized 7 T inputs (98 subjects; held-out test n = 15), and its specificity was tested on 110 cognitively normal adults from the Dallas Lifespan Brain Study.</p>

<p>The BraTS experiments use 3 T input only, whereas the 7 T motor experiment supplies a 7 T image at inference. Averaged over three inference runs, the RA-I(4 × 6) configuration achieved Dice scores of 0.918 (BraTS 2021, enhancing tumor; all 120 cases), 0.926 (BraTS 2022, whole tumor), and 0.816–0.909 across the three motor territories, and it had the highest specificity on healthy adults (89.7–93.3% of subjects free of false positives), significantly higher than IEGResUNet.</p>

<p>A capacity-matched control in which both streams received the same 3 T input performed significantly worse (enhancing-tumor Dice 0.858 vs. 0.911 on the 103 tumor-present cases), supporting the contribution of the 7 T-informed representation. Improvements over nnU-Net-based and other baselines were statistically significant on Dice and HD95 in most comparisons (two-sided Wilcoxon signed-rank tests, Holm-corrected), whereas several boundary-metric differences in the BraTS 2022 cohort were not. These results indicate that 7 T-informed representation learning can improve lesion segmentation in settings with limited access to ultra-high-field MRI.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/computer-science/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fcomp.2026.1978148">Frontiers Media</a>.</p>

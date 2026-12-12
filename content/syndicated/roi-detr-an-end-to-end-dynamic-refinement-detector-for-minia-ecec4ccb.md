---
title: "RoI-DETR: An end-to-end dynamic refinement detector for miniature drone detection"
date: 2026-12-08T14:00:00+00:00
publisher: "PLOS"
feed: "PLOS ONE"
topic: consciousness
class: "FULL TEXT"
original_url: "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0364398"
site: "https://journals.plos.org/plosone/"
teaser: "by Hongyang Li, Lianghua Wen, Rui Song, Jiahao Ma, Sanxiu Jiao, Junjiang Lu, Zhengcong Du Driven by the rapid expansion of the low-altitude economy, efficient surveillance of low-altitude, slow-speed, and miniature drones has become increasingly important for public safety. However, under …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/roi-detr-an-end-to-end-dynamic-refinement-detector-for-minia-ecec4ccb/Strengthening-Security-U-S-and-local-German-Law-Enforcement-Conduct-Drone-Detect.jpg"
image_credit: "U.S. Air Force photo by Airman 1st Class Sydney Franklin"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AStrengthening_Security-_U_S_and_local_German_Law_Enforcement_Conduct_Drone_Detection_Exercise_%288874580%29.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://journals.plos.org/plosone/">PLOS</a> &middot; December 8, 2026 &middot; via PLOS ONE</p>

<p>by Hongyang Li, Lianghua Wen, Rui Song, Jiahao Ma, Sanxiu Jiao, Junjiang Lu, Zhengcong Du</p>

Driven by the rapid expansion of the low-altitude economy, efficient surveillance of low-altitude, slow-speed, and miniature drones has become increasingly important for public safety. However, under long-range monitoring conditions, UAVs often appear as tiny targets with limited texture and are easily confused with visually similar objects or complex backgrounds. Existing generic detectors, including the YOLO family and RT-DETRv2, commonly rely on deeply downsampled feature pyramids, which can weaken the geometric information required for miniature target detection. To address this limitation, we propose RoI-DETR, an end-to-end detector tailored to miniature UAV detection. Its core component is a Dynamic Refinement Decoder that combines high-resolution S<sub>2</sub> features with RoIAlign-based local feature extraction and iterative box refinement. Guided by the current bounding-box estimates, the decoder dynamically retrieves target-specific features from the multi-scale backbone, fuses them with semantic query representations, and progressively refines the detection results across decoding layers. Extensive experiments on the NPS-Drones dataset show that RoI-DETR achieves an mAP@0.5:0.95 of 59.7%, outperforming YOLOv11s and the RT-DETRv2 baseline by 23.0 and 16.3 percentage points, respectively. Additional evaluations on the Drone vs Bird and larger DUT Anti-UAV datasets further demonstrate consistent performance improvements under inter-class interference, miniature-target conditions, and complex backgrounds. On DUT Anti-UAV, RoI-DETR achieves an mAP@0.5:0.95 of 57.4%, exceeding the strongest competing baseline, Deformable-DETR, by 2.0 percentage points. The source code has been made publicly available at <a href="https://github.com/xueqianxun-tech/RoI-DETR" target="_blank" rel="noopener">https://github.com/xueqianxun-tech/RoI-DETR</a>.

<p class="synd-source">Originally published by <a href="https://journals.plos.org/plosone/">PLOS</a>. Read the original at <a href="https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0364398">PLOS</a>.</p>

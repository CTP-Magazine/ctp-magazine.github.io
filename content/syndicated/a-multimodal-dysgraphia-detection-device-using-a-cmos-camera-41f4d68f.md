---
title: "A multimodal dysgraphia detection device using a CMOS camera to monitor hand pressure and handwriting kinematics through temporal video imaging"
date: 2026-12-18T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Human Neuroscience"
topic: consciousness
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fnhum.2026.1959949"
site: "https://www.frontiersin.org/journals/human-neuroscience/"
teaser: "IntroductionDysgraphia (DG) has been detected till now using static handwriting images. Existing DG methods did not combine text and kinematic feature data. Text features are stroke thickness, stroke width, and spacing. Kinematic features include hand pressure, writing speed, direction of movement, …"
draft: false
image: "https://ctp-magazine.github.io/syndicated/images/a-multimodal-dysgraphia-detection-device-using-a-cmos-camera-41f4d68f/Slow-Down-Road-Ends-Quickly-sign-Gould-Road-Charlton-MA-2026-04-20.jpg"
image_credit: "Peter Cooper Jr."
image_license: "CC0"
image_source_url: "https://commons.wikimedia.org/wiki/File%3ASlow_Down_Road_Ends_Quickly_sign%2C_Gould_Road%2C_Charlton_MA_2026-04-20.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/human-neuroscience/">Frontiers Media</a> &middot; December 18, 2026 &middot; via Frontiers in Human Neuroscience</p>

IntroductionDysgraphia (DG) has been detected till now using static handwriting images. Existing DG methods did not combine text and kinematic feature data. Text features are stroke thickness, stroke width, and spacing. Kinematic features include hand pressure, writing speed, direction of movement, acceleration/jerk, and tremor or instability.MethodsIn this study, a multimodal dysgraphia detection (MDD) device is proposed. MDD continuously monitors handwriting for dysgraphia detection and classification, including motor dysgraphia, spatial dysgraphia, and dysgraphia stages. MDD device comprises a NodeMCU microcontroller and an ESP32 Camera Wi-Fi Module fixed in a writing pen. MDD device predicts dysgraphia at an earlier stage using text features such as text structure Q17 and kinematic features, that is, motion-based properties of handwriting from temporal video images, and obtains the Motor Instability (MI), Spatial Irregularity (SI), and Pressure Instability (PI) data. Initially, the camera captures video of hand movement and written text and transmits the footage to Google Drive. Temporal video images are processed with a Gaussian filter, Contrast Limited Adaptive Histogram Equalization (CLAHE), Multi-Level Otsu Thresholding segmentation, morphological closing, and the Zhang-Suen thinning algorithm-based skeletonization applied to text, and text features are extracted from video images. Furthermore, temporal video images are processed using the proposed Vision Transformer (ViT) – Graph Neural Network (GNN) hybrid algorithm to extract text and kinematic features. Extracted features are processed using the Cross-Validation-based Extreme Gradient Boosting (CV-XG Boost) algorithm for Dysgraphia Classification, including motor dysgraphia, spatial dysgraphia, and dysgraphia stages.Results and discussionsFinally, video images are applied with the proposed Gradient-weighted Class Activation Mapping (Grad-CAM) and attention maps, highlighting handwriting regions for dysgraphia prediction. Spatial dysgraphia is detected with visual features, that is, text features such as spacing and alignment. Motor dysgraphia is detected with kinematic features. Pressure Instability is measured with pen pressure. The MDD provides 94% accuracy in Dysgraphia Classification.

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/human-neuroscience/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fnhum.2026.1959949">Frontiers Media</a>.</p>

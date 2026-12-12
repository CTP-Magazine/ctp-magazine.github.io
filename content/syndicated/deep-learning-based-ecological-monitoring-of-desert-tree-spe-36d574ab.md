---
title: "Deep learning-based ecological monitoring of desert tree species using UAV imagery"
date: 2026-12-02T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Ecology and Evolution"
topic: nature-wildlife
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fevo.2026.2019474"
site: "https://www.frontiersin.org/journals/ecology-and-evolution/"
teaser: "In this study, we investigated the use of lightweight object-detection models to identify three desert tree taxa from unmanned aerial vehicle (UAV) images collected in the Dubai Desert Conservation Reserve (DDCR), United Arab Emirates: Ghaf (Prosopis cineraria (L.) Druce), Date Palm (Phoenix …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/deep-learning-based-ecological-monitoring-of-desert-tree-spe-36d574ab/Flickr-Official-U.S.-Navy-Imagery-A-Scan-Eagle-UAV-is-launched-from-USS-Gunston-.jpg"
image_credit: "Official Navy Page from United States of America

Mass Communication Specialist 3r/U.S. Navy"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AFlickr_-_Official_U.S._Navy_Imagery_-_A_Scan_Eagle_UAV_is_launched_from_USS_Gunston_Hall..jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/ecology-and-evolution/">Frontiers Media</a> &middot; December 2, 2026 &middot; via Frontiers in Ecology and Evolution</p>

<p>In this study, we investigated the use of lightweight object-detection models to identify three desert tree taxa from unmanned aerial vehicle (UAV) images collected in the Dubai Desert Conservation Reserve (DDCR), United Arab Emirates: Ghaf (Prosopis cineraria (L.) Druce), Date Palm (Phoenix dactylifera L.), and Umbrella Thorn Acacia (Vachellia tortilis (Forssk.) Galasso &amp; Banfi). This study was motivated by the challenge of monitoring individual tree species in arid environments, where sparse vegetation, broad spatial distribution, and difficult field conditions make conventional surveys labor-intensive and impractical, especially over large areas.</p>

<p>The UAV imagery dataset comprised 721 images containing 1,270 annotated tree instances (704 Ghaf, 442 Date Palm, and 124 Umbrella Thorn Acacia). Five detection models, including YOLOv5n, YOLOv7, YOLOv8n, YOLOv12n, and Faster R-CNN, were then trained and evaluated. Overall, YOLOv8n achieved the best balance between detection accuracy and computational efficiency, achieving an mAP@0.5 of 0.855, an mAP@0.5:0.95 of 0.580, as well as an inference time of 0.9 ms per image.</p>

<p>Results further show that detection performance varied among the three taxa, with Date Palm being identified most accurately by YOLOv8n, achieving an mAP@0.5 of 0.971. The Ghaf, on the other hand, was more difficult to distinguish, with the best result obtained by YOLOv12n at an mAP@0.5 of 0.739.</p>

<p>Despite having the fewest annotated instances, Umbrella Thorn Acacia achieved an mAP@0.5 of 0.882 with YOLOv8n. The higher Date Palm accuracy likely reflects its larger and more distinctive crown structure, whereas Ghaf canopies are less visually distinct from surrounding desert vegetation.</p>

<p>These findings show that lightweight UAV-based detectors can support species-level tree detection and occurrence mapping under comparable UAV-imaging conditions. However, reliable abundance or density estimation requires spatially independent validation, georeferenced deduplication, and field-based validation. Moreover, species-specific performance should also be interpreted considering differences among acquisition missions in UAV platform, camera, flight altitude, and ground sampling distance.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/ecology-and-evolution/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fevo.2026.2019474">Frontiers Media</a>.</p>

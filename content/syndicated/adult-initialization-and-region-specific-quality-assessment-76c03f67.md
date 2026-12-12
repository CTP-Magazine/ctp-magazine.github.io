---
title: "Adult initialization and region-specific quality assessment for pediatric high-grade glioma segmentation with nnU-Net"
date: 2026-12-07T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Neurology"
topic: psychology-neuroscience
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fneur.2026.2009806"
site: "https://www.frontiersin.org/journals/neurology/"
teaser: "BackgroundSegmentation of pediatric high-grade gliomas requires delineation of individual tumor regions and the whole tumor. We evaluated adult initialization and regional quality assessment using a standard residual-encoder nnU-Net configuration.MethodsThis retrospective analysis included 257 …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/adult-initialization-and-region-specific-quality-assessment-76c03f67/Share-of-adult-population-by-country-with-net-assets-above-US-100-000.jpg"
image_credit: "UBS"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AShare_of_adult_population_by_country_with_net_assets_above_US_%24100%2C000.png"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/neurology/">Frontiers Media</a> &middot; December 7, 2026 &middot; via Frontiers in Neurology</p>

<p>BackgroundSegmentation of pediatric high-grade gliomas requires delineation of individual tumor regions and the whole tumor. We evaluated adult initialization and regional quality assessment using a standard residual-encoder nnU-Net configuration.MethodsThis retrospective analysis included 257 annotated BraTS-PEDs MRI examinations from three sources.</p>

<p>Pediatric-only training was compared with fine-tuning from one fixed adult-pretrained checkpoint using matched source folds, training budgets, and three pediatric seeds. Model fitting held out each source in turn; earlier development had included access to DIPGr, and historical geometric planning used the full cohort.</p>

<p>Evaluation separated reference-positive segmentation from correct absence and tracked shared enhancing-tumor (ET) omissions.ResultsThe pediatric probability ensemble achieved whole-tumor (WT) Dice 0.864 and tumor-core Dice 0.833. Across 171 ET-positive examinations, the three-seed mean Dice increased from 0.5897 to 0.6086 (paired difference 0.0189; 95% case-bootstrap interval, 0.0054–0.0322).</p>

<p>The two additional seeds yielded a difference of 0.0172 (0.0007–0.0327), with the clearest source-level gain in DIPGr. WT disagreement discriminated the 12 observed severe WT failures among 257 examinations (AUROC 0.992), whereas ET-positive disagreement achieved AUROC 0.541. Among 136 ET-positive examinations in the changed-plan sources, 14 had shared omissions under both plans, including nine with WT Dice at least 0.90 under both.ConclusionAdult initialization increased mean ET-positive Dice under matched training conditions, with the largest additional-seed gain in DIPGr.</p>

<p>Prior development access limits independent confirmation of that source-level gain. Persistent ET omissions despite high WT overlap support evaluating regional completeness alongside average segmentation accuracy.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/neurology/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fneur.2026.2009806">Frontiers Media</a>.</p>

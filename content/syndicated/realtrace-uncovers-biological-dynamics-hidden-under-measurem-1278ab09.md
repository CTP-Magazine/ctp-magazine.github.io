---
title: "RealTrace uncovers biological dynamics hidden under measurement noise in time-lapse microscopy data"
date: 2026-12-08T14:00:00+00:00
publisher: "PLOS"
feed: "PLOS Biology"
topic: nbic
class: "FULL TEXT"
original_url: "https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.3004142"
site: "https://journals.plos.org/plosbiology/"
teaser: "by Bjoern Kscheschinski, Athos Fiori, Dany Chauvin, Benjamin Martin, David M. Suter, Benjamin D. Towbin, Thomas Julou, Erik van Nimwegen Directly tracking the behaviors of single cells in time has proven to be a much more powerful approach for identifying the mechanisms underlying complex …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/realtrace-uncovers-biological-dynamics-hidden-under-measurem-1278ab09/Making-a-noise-measurement-using-the-NIOSH-SLM-app.jpg"
image_credit: "Bryan Beamer"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AMaking_a_noise_measurement_using_the_NIOSH_SLM_app.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://journals.plos.org/plosbiology/">PLOS</a> &middot; December 8, 2026 &middot; via PLOS Biology</p>

<p>by Bjoern Kscheschinski, Athos Fiori, Dany Chauvin, Benjamin Martin, David M. Suter, Benjamin D. Towbin, Thomas Julou, Erik van Nimwegen</p>

Directly tracking the behaviors of single cells <i>in time</i> has proven to be a much more powerful approach for identifying the mechanisms underlying complex biological phenomena than bulk population measurements or even single-cell snapshots. Indeed, there has been a steep rise in the use of fluorescence time-lapse microscopy to quantify single-cell time dynamics in many different biological systems. However, since biological changes are inherently small on short time scales, much of the true dynamics is hidden under unavoidable measurement noise in these data, and smoothing procedures cannot recover such hidden dynamics. We present RealTrace, a Bayesian method that rigorously solves this challenge using only the assumption that, while true biological fluctuations are correlated on short time scales, measurement errors are uncorrelated. We show how this assumption can be formalized in a Bayesian model using maximum entropy process priors and how this model can be accurately solved by recursively approximating the non-linear dynamics over short time intervals. From the raw input measurements, RealTrace calculates posterior distributions of true cell sizes and GFP contents, instantaneous growth rates, protein production rates, time-dependent correlation functions, etc. We demonstrate RealTrace’s broad applicability by analyzing time-lapse microscopy datasets of bacteria, mouse embryonic stem cells, and <i>C. elegans</i> larvae. In addition, an in-depth study of <i>E. coli</i> cells carrying fluorescent reporters for constitutive and ribosomal promoters across multiple growth conditions uncovers fundamental new insights into the single-cell physiology of bacteria, including: how instantaneous growth-rate fluctuations vary with average growth rate across conditions, how growth and gene expression vary across the cell cycle in different conditions, and how growth and gene expression relax to a new steady state upon a sudden change in nutrients. RealTrace is a highly versatile method that accurately removes measurement noise from any fluorescence time-lapse microscopy data, enabling the identification and quantification of subtle features in the biological dynamics that would otherwise be hidden under measurement noise.

<p class="synd-source">Originally published by <a href="https://journals.plos.org/plosbiology/">PLOS</a>. Read the original at <a href="https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.3004142">PLOS</a>.</p>

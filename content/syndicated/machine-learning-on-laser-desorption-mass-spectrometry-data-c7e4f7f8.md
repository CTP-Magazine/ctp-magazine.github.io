---
title: "Machine learning on laser desorption mass spectrometry data collected on compounds relevant to the Dragonfly mission to Titan"
date: 2026-11-23T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers — Astronomy and Space Sciences"
topic: physics
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fspas.2026.1781509"
site: "https://www.frontiersin.org/journals/astronomy-and-space-sciences/"
teaser: "Titan is a moon of Saturn that hosts complex organic matter that may directly inform the organic inventory of early Earth as well as the formation of life. The Dragonfly mission will analyze the surface composition of Titan using the Dragonfly Mass Spectrometer (DraMS) including via laser …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/machine-learning-on-laser-desorption-mass-spectrometry-data-c7e4f7f8/Machine-Learning-cookies.jpg"
image_credit: "Syced"
image_license: "CC0"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AMachine_Learning_cookies.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/astronomy-and-space-sciences/">Frontiers Media</a> &middot; November 23, 2026 &middot; via Frontiers — Astronomy and Space Sciences</p>

<p>Titan is a moon of Saturn that hosts complex organic matter that may directly inform the organic inventory of early Earth as well as the formation of life. The Dragonfly mission will analyze the surface composition of Titan using the Dragonfly Mass Spectrometer (DraMS) including via laser desorption mass spectrometry (LDMS).</p>

<p>LDMS is a direct-sampling technique requiring little-to-no sample preparation that can detect moderate-to-low volatility compounds. Any prebiotic compounds on the surface of Titan could produce complex LDMS spectra making chemical identification difficult. Here, we produce a dataset of tens of thousands of LDMS spectra from 41 DraMS-relevant CHNOPS compounds using the DraMS LDMS breadboard at NASA Goddard Space Flight Center.</p>

<p>We then apply preprocessing techniques including spectra averaging, normalization, and calculating autocorrelation coefficients for machine learning (ML) applications. The unsupervised ML technique t-SNE is used to explore patterns in the CHNOPS LDMS spectra. Then, Macro F1 scores of six supervised ML models show that the most effective base algorithms for the classification of compounds as amino acids, amines, fatty acids, nucleobases, nucleosides, nucleotides, phospholipids, or sugars, are the Gradient Boost and the XGBoost models trained on autocorrelation datasets from individual spectra, the Linear SVC model trained on averaged spectra, and the Linear SVC model trained on normalized then averaged spectra.</p>

<p>Models trained for simpler classification tasks also classify saturated vs. unsaturated compounds, O-vs. Non-O-bearing compounds, and N-vs. Non-N-bearing compounds with &gt;90% Macro F1 scores; however, data limitations require the same compounds to be included in the training and testing set making observed Macro F1 scores valid only for the tested compounds. Leave-one-out validation then tested model generalizability for all tasks except compound class classification with results indicating lower and more variable performance (Macro F1 34.0%–73.5%).</p>

<p>This highlights the need for larger training datasets to achieve robust generalization to unseen compounds. Future work will focus on increasing model robustness for the classification of unknown compounds, including optimizing select models for both broad and focused classifications to produce a suite of models that are robust and accurate for the classification of potential CHNOPS compounds analyzed on the surface of Titan.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/astronomy-and-space-sciences/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fspas.2026.1781509">Frontiers Media</a>.</p>

---
title: "Blood-based neurodegenerative diseases assessment using a multi-scale parallel attention network and gene expression profiling"
date: 2026-11-25T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Computer Science"
topic: technology-ai
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fcomp.2026.1985462"
site: "https://www.frontiersin.org/journals/computer-science/"
teaser: "Neurodegenerative diseases such as Alzheimer's and Parkinson's remain difficult to detect early, and today's tests are invasive, slow, or performed only once symptoms are evident. Blood gene expression profiles offer a simpler alternative, since blood samples are already part of routine care and …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/blood-based-neurodegenerative-diseases-assessment-using-a-mu-1fc82431/Neurodegenerative-Disease-with-Monilethrix-2.jpg"
image_credit: "Sydney S. Gellis and Murray Feingold"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3ANeurodegenerative_Disease_with_Monilethrix_2.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/computer-science/">Frontiers Media</a> &middot; November 25, 2026 &middot; via Frontiers in Computer Science</p>

<p>Neurodegenerative diseases such as Alzheimer&#x27;s and Parkinson&#x27;s remain difficult to detect early, and today&#x27;s tests are invasive, slow, or performed only once symptoms are evident. Blood gene expression profiles offer a simpler alternative, since blood samples are already part of routine care and machine learning can extract diagnostic signal from them.</p>

<p>A classifier alone, however, does not make a clinical instrument: it must also explain its predictions, behave consistently across patient groups and platforms, and be reproducible by others. Current deep learning approaches fall short on both fronts, they treat a gene expression profile as a flat list of values, losing the relationships among genes at different scales, and they report how well patients are separated from controls without giving the clinician anything to inspect.</p>

<p>To address both gaps, this paper introduces the Multi-Scale with Parallel Attention network, which examines a profile at several levels of detail at once, using one branch to attend to groups of genes and another to capture local patterns of varying width. The network is paired with Class-Guided Integrated Gradients, an explanation method that identifies the genes driving the prediction for a specific disease rather than for all classes together.</p>

<p>Evaluated on six whole-blood cohorts against established classical and deep learning baselines, the framework outperformed them on every cohort of adequate size; on the smallest, simpler models remained preferable, which marks a clear boundary for the architecture&#x27;s usefulness. Its explanations were also more stable across data splits than those of standard Integrated Gradients, and the genes they highlighted were consistent with independently published signatures for the same cohorts. Modeling gene expression at multiple scales thus improves classification while producing explanations that a clinician can question.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/computer-science/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fcomp.2026.1985462">Frontiers Media</a>.</p>

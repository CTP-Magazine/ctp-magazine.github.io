---
title: "Rawk: Metabolic pathway local enrichment analysis via random walks on metabolic reaction network"
date: 2026-12-17T14:00:00+00:00
publisher: "PLOS"
feed: "PLOS Computational Biology"
topic: nbic
class: "FULL TEXT"
original_url: "https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014973"
site: "https://journals.plos.org/ploscompbiol/"
teaser: "by Yuanchao Zhang, Benjamin J. Stear, Kelsey Keith, Dana V. Mitchell, Aditya Lahiri, Taha Mohseni Ahooyi, Deanne M. Taylor Background In metabolic reaction networks (MRNs), the local enrichment of a biologically regulated property, such as gene transcription level, within a metabolic pathway …"
draft: false
---
<p class="synd-byline">From <a href="https://journals.plos.org/ploscompbiol/">PLOS</a> &middot; December 17, 2026 &middot; via PLOS Computational Biology</p>

<p>by Yuanchao Zhang, Benjamin J. Stear, Kelsey Keith, Dana V. Mitchell, Aditya Lahiri, Taha Mohseni Ahooyi, Deanne M. Taylor</p>
Background <p>In metabolic reaction networks (MRNs), the local enrichment of a biologically regulated property, such as gene transcription level, within a metabolic pathway indicates that the pathway is preferentially regulated over its neighboring pathways. However, present pathway enrichment analysis methods generally compare a pathway of genes to a background distribution constructed by resampling all genes and therefore lack the sensitivity and specificity to identify locally enriched pathways. To improve the performance for analyzing local enrichment, we present Rawk.</p> Methods <p>Rawk compares a pathway to a background, constructed via biased random walks, that represents the local neighborhood of the pathway in an MRN, to test whether the pathway is locally enriched. We constructed mouse and human MRNs from publicly available genome-scale metabolic models (GEMs). We applied Rawk to three previously published datasets of gene transcription levels profiled using bulk RNA-seq, single-cell RNA-seq, or L1000 assay. Additionally, we evaluated Rawk on two simulated datasets, which include synthetic samples with predefined significant or non-significant local enrichment generated via stratified gene-label permutation of the empirical data. We also conducted a parameter sweep for Rawk.</p> Results <p>We show that Rawk has higher sensitivity and specificity to identify locally enriched metabolic pathways in the simulated datasets than commonly used methods. From the empirical datasets, Rawk identified locally enriched metabolic pathways with both biologically validated and relatively less well-characterized links to the studied perturbations. The local enrichments based on gene transcription levels could be interpreted as metabolic capacities, considering that actual metabolic activities are regulated by various other factors, such as metabolite concentrations. The parameter sweep confirmed that Rawk is robust yet adaptable to parameter variations.</p> Conclusion <p>Rawk is a new method for analyzing metabolic pathway local enrichment, which can facilitate the functional characterizations of metabolic variations using genomics data. Rawk is available as a Python software package at https://github.com/TaylorResearchLab/Rawk.</p>

<p class="synd-source">Originally published by <a href="https://journals.plos.org/ploscompbiol/">PLOS</a>. Read the original at <a href="https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014973">PLOS</a>.</p>

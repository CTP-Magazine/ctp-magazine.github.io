---
title: "KAN for disturbance compensation in spacecraft trajectory tracking: a proof-of-concept application"
date: 2026-11-25T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Space Technologies"
topic: space
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/frspt.2026.2015489"
site: "https://www.frontiersin.org/journals/space-technologies/"
teaser: "Artificial Intelligence techniques are increasingly being investigated for spacecraft Guidance, Navigation, and Control (GNC) applications. However, many contemporary machine-learning approaches rely on complex neural-network architectures whose lack of interpretability limits their adoption in …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/kan-for-disturbance-compensation-in-spacecraft-trajectory-tr-eb964b67/US-Navy-060429-N-8959T-088-Two-offshore-skimmers-tow-an-oil-containment-boom-acr.jpg"
image_credit: "U.S. Navy photo by Journalist 2nd Class Cassandra Thompson"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AUS_Navy_060429-N-8959T-088_Two_offshore_skimmers_tow_an_oil_containment_boom_across_the_water_during_an_oil_spill_and_recovery_proof_of_concept_demonstration.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/space-technologies/">Frontiers Media</a> &middot; November 25, 2026 &middot; via Frontiers in Space Technologies</p>

<p>Artificial Intelligence techniques are increasingly being investigated for spacecraft Guidance, Navigation, and Control (GNC) applications. However, many contemporary machine-learning approaches rely on complex neural-network architectures whose lack of interpretability limits their adoption in safety-critical aerospace systems. This work investigates the potential of Kolmogorov-Arnold Networks (KANs) for spacecraft trajectory-tracking applications.</p>

<p>KANs represent complex functions as combinations of simpler univariate functions, offering improved interpretability and modularity compared with conventional multilayer perceptrons. A proof-of-concept study is presented in which orbital disturbances associated with modelling approximations, atmospheric drag effects, and estimation uncertainties are represented through a set of non-linear functions.</p>

<p>Individual KAN architectures are trained to approximate these disturbance components using a symbolic library of elementary functions. The trained architectures are subsequently combined into a feed-forward compensation architecture and integrated with a conventional state-feedback controller. Simulation results demonstrate that the proposed KAN-based compensation significantly improves trajectory-tracking performance in the presence of large non-linear disturbances, maintaining the tracking error close to zero while the baseline state-feedback controller exhibits degraded performance.</p>

<p>Although the considered scenario is intentionally simplified, the results highlight the potential of KANs as interpretable and computationally efficient tools for disturbance modelling and control augmentation in spacecraft guidance applications. Future work will focus on deeper architectures, simultaneous learning of multiple disturbance classes, and validation in high-fidelity orbital-dynamics environments.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/space-technologies/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/frspt.2026.2015489">Frontiers Media</a>.</p>

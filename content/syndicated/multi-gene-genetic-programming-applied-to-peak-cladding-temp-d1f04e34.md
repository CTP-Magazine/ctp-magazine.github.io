---
title: "Multi-gene genetic programming applied to peak cladding temperature and surface dose rate for spent fuel canister loading optimization"
date: 2026-12-11T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Energy Research"
topic: energy-sustainability
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fenrg.2026.1955619"
site: "https://www.frontiersin.org/journals/energy-research/"
teaser: "Spent nuclear fuel is loaded into one dry-storage canister at a time, and each must satisfy a cladding temperature limit, a surface dose limit, and a subcriticality requirement at once. Which basket cell an assembly occupies matters as much as which assemblies share it, so loading is an …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/multi-gene-genetic-programming-applied-to-peak-cladding-temp-d1f04e34/El-Nino-Southern-Osscilation-1997-1998-Sea-Surface-Temperatures.jpg"
image_credit: "Charles Thompson"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AEl_Nino_Southern_Osscilation_1997-1998_Sea_Surface_Temperatures.png"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/energy-research/">Frontiers Media</a> &middot; December 11, 2026 &middot; via Frontiers in Energy Research</p>

<p>Spent nuclear fuel is loaded into one dry-storage canister at a time, and each must satisfy a cladding temperature limit, a surface dose limit, and a subcriticality requirement at once. Which basket cell an assembly occupies matters as much as which assemblies share it, so loading is an optimization problem.</p>

<p>Scoring a plan also needs a thermal solve, which is too slow for a population-based search. A cross-sectional conduction solve, calibrated on a published 37-cell cask analysis, gives peak cladding temperature, and a radial attenuation model estimates surface dose rate.</p>

<p>The two vary in opposite directions when hot assemblies are shifted outward, which is what makes the problem multi-objective. This work uses multi-gene genetic programming to fit an empirical closed-form expression for peak cladding temperature, then plans campaigns of up to 1110 assemblies.</p>

<p>Assembly decay heat, photon emission, and neutron emission come from a reduced-order depletion and decay model calibrated for decay heat on one subset of the Clab calorimetric measurements and tested on 17 held-out records from 16 assemblies of a different lattice from a different reactor, spanning 20 GWd/tU to 51 GWd/tU and 13–23 years of cooling. Eight optimizers and three loading heuristics are compared with 15 seeds per optimizer using feasibility-conditioned Friedman and Holm-adjusted tests, and the main optimization archives are re-scored with the direct reduced models.</p>

<p>The optimized plans simultaneously outperform the peripheral-loading heuristic on model temperature and dose, at the same canister count, and they meet the model thresholds on the smaller campaign where that rule does not apply. The multi-gene genetic programming closed-form expression reaches a test coefficient of determination (R2) of 0.993 and a mean absolute error of 2.4 K against the finite-volume solve, while predicting 138 times faster than a Gaussian process, and remaining an inspectable and somewhat interpretable (compared to other black-box techniques) empirical fit.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/energy-research/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fenrg.2026.1955619">Frontiers Media</a>.</p>

---
title: "OOD-Aware Joint Prediction and Planning for Autonomous Driving with Contrastive Learning and Reconstruction-Based Filtering"
date: 2026-12-11T05:00:00+00:00
publisher: "arXiv / Cornell"
feed: "arXiv — Computer Science, Robotics (cs.RO)"
topic: technology-ai
class: "ABSTRACT + LINK"
original_url: "https://arxiv.org/abs/2612.15629"
site: "https://arxiv.org/"
teaser: "arXiv:2612.15629v1 Announce Type: new Abstract: Data-driven approaches demonstrate significant potential in comprehending complex traffic scenarios and endowing driving with advanced intelligence. However, deploying agents trained exclusively on clean datasets, without sufficient exposure to …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/ood-aware-joint-prediction-and-planning-for-autonomous-drivi-e3193c66/Afghans-learn-counter-improvised-explosive-device-tactics-120405-M-GN937-005.jpg"
image_credit: "Cpl. Kenneth Jasik"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AAfghans_learn_counter-improvised_explosive_device_tactics_120405-M-GN937-005.jpg"
image_source_label: "Wikimedia Commons"
---
<p class="synd-byline">From <a href="https://arxiv.org/">arXiv / Cornell</a> &middot; December 11, 2026 &middot; via arXiv — Computer Science, Robotics (cs.RO)</p>

<p>arXiv:2612.15629v1 Announce Type: new Abstract: Data-driven approaches demonstrate significant potential in comprehending complex traffic scenarios and endowing driving with advanced intelligence. However, deploying agents trained exclusively on clean datasets, without sufficient exposure to critical or hazardous situations, poses significant safety risks.</p>

<p>Collecting balanced, diverse, and safety-critical data remains prohibitively expensive in practice. Furthermore, learning-based models often struggle with out-of-distribution scenarios, leading to overconfident and unreliable predictions despite extensive training. To address these challenges, we propose a prediction and planning framework that uses Stackelberg-inspired sequential optimization and diffusion models to generate counterfactual samples.</p>

<p>The encoder is trained on both positive and generated counterfactual samples, while the decoder is trained to reconstruct the anchors from the real dataset. During inference, joint prediction-and-planning candidates are filtered using their contrastive similarity scores and reconstruction errors, and a contingency plan is used when no candidate satisfies the filtering criteria.</p>

<p>We trained our agent using the Argoverse 2 dataset and evaluated its performance across diverse datasets, including the Argoverse 2 test set, HighD, RounD, NGSIM, and NuScenes, under log replay, cooperative, hybrid cooperative, and adversarial environments in a closed-loop fashion. The best-performing variant achieves an overall successful-accomplishment rate of 85.3% in the aggregated evaluation results. A limitation of the current contingency mechanism is that it may respond conservatively to OOD cases and cause unnecessary stops.</p>

<p class="synd-source">Originally published by <a href="https://arxiv.org/">arXiv / Cornell</a>. This is the abstract only. Read the full paper at <a href="https://arxiv.org/abs/2612.15629">arXiv / Cornell</a>.</p>

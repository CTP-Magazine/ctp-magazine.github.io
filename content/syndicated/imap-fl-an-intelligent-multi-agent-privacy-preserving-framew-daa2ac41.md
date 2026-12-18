---
title: "IMAP-FL: an intelligent multi-agent privacy-preserving framework for federated learning combining client-side differential privacy and secure aggregation"
date: 2026-11-25T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Computer Science"
topic: technology-ai
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fcomp.2026.1927143"
site: "https://www.frontiersin.org/journals/computer-science/"
teaser: "Federated learning (FL) allows hospitals to train a shared diagnostic model without pooling patient data, but client updates can still leak information through gradient inversion and membership inference, and adversarial clients can degrade the model through poisoning. Differential privacy (DP) and …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/imap-fl-an-intelligent-multi-agent-privacy-preserving-framew-daa2ac41/Belgrad-Museum-of-Science-and-Technology-Bull-computer-rack.jpg"
image_credit: "Александр Сигачёв"
image_license: "CC0"
image_source_url: "https://commons.wikimedia.org/wiki/File%3ABelgrad_-_Museum_of_Science_and_Technology_-_Bull_computer_rack.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/computer-science/">Frontiers Media</a> &middot; November 25, 2026 &middot; via Frontiers in Computer Science</p>

<p>Federated learning (FL) allows hospitals to train a shared diagnostic model without pooling patient data, but client updates can still leak information through gradient inversion and membership inference, and adversarial clients can degrade the model through poisoning. Differential privacy (DP) and secure aggregation (SecAgg) address different aspects of this problem: DP limits what the trained model and transmitted updates reveal about any single training record, while SecAgg conceals each client&#x27;s update from the server.</p>

<p>We present IMAP-FL, an Intelligent Multi-Agent Privacy-Preserving framework for Federated Learning that integrates client-side DP-SGD, Bonawitz-inspired pairwise masking, and agent-level privacy-budget management in a zero-trust setting. The contribution is an architectural integration of established mechanisms rather than a new privacy primitive.</p>

<p>We prove record-level (ε,δ)-DP for a fixed noise schedule using Rényi DP accounting; the adaptive, validation-loss-driven scheduler used in the main experiments is evaluated empirically and is not covered by this guarantee. Experiments use the three-class COVID-19 Radiography Dataset (15,153 chest X-rays) split across five simulated hospital clients with a Dirichlet non-IID partition.</p>

<p>Because SecAgg returns the exact sum of client updates, fixed-schedule IMAP-FL has the same utility as the DP-only baseline (F1 = 71.2% at ε = 1 and 80.1% at ε = 2). The adaptive configuration achieved 90.19% and 95.30% at the same target budgets; this was not a controlled ablation, and the source of the gain could not be isolated.</p>

<p>The adaptive configuration produced membership-inference AUCs of 0.563 ± 0.019 (ε = 1) and 0.581 ± 0.022 (ε = 2). Gradient inversion against masked updates failed (SSIM 0.09 ± 0.02), reflecting the attacker&#x27;s loss of access to individual updates rather than resistance under equal access.</p>

<p>Neither DP nor SecAgg is a Byzantine-robust defense, and label-flipping results are reported as a stress test only. All results come from one public benchmark and do not establish clinical readiness.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/computer-science/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fcomp.2026.1927143">Frontiers Media</a>.</p>

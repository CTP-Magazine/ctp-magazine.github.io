---
title: "Sim-to-real transfer for manipulation with zero-shot embodiment augmentation via mechanical compliance"
date: 2026-12-08T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Robotics and AI"
topic: technology-ai
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/frobt.2026.1942059"
site: "https://www.frontiersin.org/journals/robotics-and-ai/"
teaser: "Sim-to-real transfer enables policies trained in a scalable, cost-effective simulation environment to be deployed in the real world. However, even with state-of-the-art techniques, such as domain randomization, it remains challenging to close the \"last centimeter gap\" of contact-rich manipulation; …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/sim-to-real-transfer-for-manipulation-with-zero-shot-embodim-2cd58f0a/Collimation-diagram-and-real-sim.jpg"
image_credit: "Ian W Strachan"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3ACollimation_-_diagram_and_real_sim.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/robotics-and-ai/">Frontiers Media</a> &middot; December 8, 2026 &middot; via Frontiers in Robotics and AI</p>

<p>Sim-to-real transfer enables policies trained in a scalable, cost-effective simulation environment to be deployed in the real world. However, even with state-of-the-art techniques, such as domain randomization, it remains challenging to close the &quot;last centimeter gap&quot; of contact-rich manipulation; small end-effector pose or contact errors that result in task failure or unsafe collisions.</p>

<p>To address this gap, we propose to use mechanical compliance as a zero-shot embodiment augmentation, with the learning pipeline remaining unchanged, the policy trained in rigid-body simulation, and compliant embodiment introduced only at deployment. We first build a sim-to-real training pipeline based on domain randomization, vision distillation, and curriculum learning to minimize the sim-to-real gap first and then leverage mechanical compliance to deal with the remaining &quot;last centimeter gap.&quot; Across pick-and-lift experiments with environmental perturbations and unseen object geometries, compliance generally improves real-world performance and safety compared with its rigid baseline.</p>

<p>In particular, under a +6-mm table-height perturbation, the compliant gripper increased the percentage of achieving a lift from 36.7% to 63.3% and reduced safety-stop occurrence from 53.3% to 16.7%. These results demonstrate the effectiveness of our method and show that mechanical compliance is a complementary direction to conventional sim-to-real efforts.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/robotics-and-ai/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/frobt.2026.1942059">Frontiers Media</a>.</p>

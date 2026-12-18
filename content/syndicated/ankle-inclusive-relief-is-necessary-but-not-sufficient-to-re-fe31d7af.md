---
title: "Ankle-inclusive relief is necessary but not sufficient to restore gait stability under multi-joint impedance perturbations in a feedforward bipedal locomotion policy"
date: 2026-12-01T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Robotics and AI"
topic: technology-ai
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/frobt.2026.1959286"
site: "https://www.frontiersin.org/journals/robotics-and-ai/"
teaser: "When several joints of a limb are simultaneously impaired, which joint must be relieved to restore function is a recurring question in rehabilitation, and it can be posed under fully controlled conditions in a simulated controller. We applied two joint-level impedance perturbations to the hip, knee …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/ankle-inclusive-relief-is-necessary-but-not-sufficient-to-re-fe31d7af/Belgrad-Museum-of-Science-and-Technology-Bull-computer-rack.jpg"
image_credit: "Александр Сигачёв"
image_license: "CC0"
image_source_url: "https://commons.wikimedia.org/wiki/File%3ABelgrad_-_Museum_of_Science_and_Technology_-_Bull_computer_rack.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/robotics-and-ai/">Frontiers Media</a> &middot; December 1, 2026 &middot; via Frontiers in Robotics and AI</p>

<p>When several joints of a limb are simultaneously impaired, which joint must be relieved to restore function is a recurring question in rehabilitation, and it can be posed under fully controlled conditions in a simulated controller. We applied two joint-level impedance perturbations to the hip, knee and ankle of one leg of a trained, unmodified feedforward locomotion policy for the Unitree G1 humanoid (eight independently trained policies): a symmetric actuator-damping increase (×10,000), which behaves as a severe, contracture-like state, and a direction-selective, velocity-dependent resistance that opposes joint motion only in the direction that would stretch a modeled spastic muscle group.</p>

<p>From each three-joint perturbed state we relieved every subset of joints (eight conditions), and estimated fall probability from 10 randomized rollouts per policy at four commanded speeds (0.3–0.9 m/s), together with kinematic and actuator measures. Under the contracture-like model, perturbing the hip or knee alone produced few falls, whereas ankle perturbation produced dose-dependent falls, more on the right than the left.</p>

<p>In both perturbation models, no relief condition that left the ankle perturbed restored fall probability to the unperturbed reference above 0.3 m/s, whereas relieving the ankle together with the knee restored it at every speed on both sides. Relieving the ankle alone reduced falls, mainly at 0.3–0.5 m/s, but did not restore the reference at 0.5 m/s or faster.</p>

<p>Relieving only the hip or only the knee increased fall probability, but only under the contracture-like model and at 0.3–0.5 m/s (+41.2 percentage points for right hip relief at 0.3 m/s, 95% confidence interval 22–60); under the direction-selective model it never did so. Kinematic analysis linked this paradoxical worsening to large uncontrolled excursions of the newly freed joint and a 1.8- to 4.7-fold increase in trunk roll variability.</p>

<p>These results are a computational analogy, not a model of clinical spasticity or its treatment: the policy has no musculotendon dynamics, reflexes or biarticular muscles, and part of the ankle&#x27;s prominence may reflect the robot&#x27;s lower ankle torque limit. They identify a testable hypothesis, ankle-inclusive relief as necessary but not sufficient, for muscle-driven simulation.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/robotics-and-ai/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/frobt.2026.1959286">Frontiers Media</a>.</p>

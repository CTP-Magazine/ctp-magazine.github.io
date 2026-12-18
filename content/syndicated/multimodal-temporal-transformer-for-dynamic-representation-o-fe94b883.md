---
title: "Multimodal temporal transformer for dynamic representation of the approach run and prediction of takeoff kinematics and jump performance in athletics"
date: 2026-12-18T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Bioengineering and Biotechnology"
topic: nbic
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fbioe.2026.2002294"
site: "https://www.frontiersin.org/journals/bioengineering-and-biotechnology/"
teaser: "IntroductionThe approach run largely determines takeoff mechanics and performance in athletic jumps, yet wearable sensor data are rarely linked to takeoff variables in a physically interpretable way.MethodsWe developed a biomechanically constrained multimodal deep learning framework that estimates …"
draft: false
image: "https://ctp-magazine.github.io/syndicated/images/multimodal-temporal-transformer-for-dynamic-representation-o-fe94b883/Brain-model-in-Louis-Auzoux-Anatomie-clastique-catalogue-1869-.jpg"
image_credit: "Louis Auzoux (catalogue and signed note)"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3ABrain_model_in_Louis_Auzoux%2C_Anatomie_clastique_catalogue_%281869%29.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/bioengineering-and-biotechnology/">Frontiers Media</a> &middot; December 18, 2026 &middot; via Frontiers in Bioengineering and Biotechnology</p>

IntroductionThe approach run largely determines takeoff mechanics and performance in athletic jumps, yet wearable sensor data are rarely linked to takeoff variables in a physically interpretable way.MethodsWe developed a biomechanically constrained multimodal deep learning framework that estimates takeoff velocity, angle and center of mass height and composes them into the jump result through projectile mechanics. Inertial, plantar pressure and video pose signals were indexed by stride number and intra-stride phase using detected foot contacts and fused according to their predicted reliability. Forty-seven athletes contributed 1,138 approach trials in long jump, triple jump, high jump and pole vault, with force plate and high-speed camera references for 312 trials.ResultsUnder leave-one-subject-out validation, the framework reduced normalized mean absolute error relative to the strongest of ten comparison methods by 12.4% when no method was calibrated to the test athlete and by 15.1% when all methods received the same three calibration trials, reaching, with calibration, R2 = 0.859 and an intraclass correlation coefficient of 0.911 against official results (strongest calibrated comparison method: 0.791 and 0.879). Within athletes, the framework explained 57% of the attempt-to-attempt variance (repeated-measures r = 0.77), against 21% for an approach-velocity model with an athlete intercept. With auxiliary supervision, estimated takeoff variables agreed with reference measurements (R2 = 0.70–0.81; mean angle error 1.4°), and when all methods were trained with the same random modality dropout, the advantage was retained or widened (15.1%–17.5%) after removal of a sensor stream. With inputs truncated at touchdown of the takeoff contact, so that only the approach run was used, the error rose by 20% but the advantage over the strongest comparison method truncated identically was retained (11.5%).DiscussionEmbedding stride structure and projectile mechanics into multimodal field sensing enables field estimation of physically meaningful takeoff variables, although technique assessment itself was not validated.

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/bioengineering-and-biotechnology/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fbioe.2026.2002294">Frontiers Media</a>.</p>

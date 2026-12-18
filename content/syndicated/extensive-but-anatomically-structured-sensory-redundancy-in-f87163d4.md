---
title: "Extensive but anatomically structured sensory redundancy in a feedforward bipedal locomotion policy"
date: 2026-12-11T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Robotics and AI"
topic: technology-ai
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/frobt.2026.1958210"
site: "https://www.frontiersin.org/journals/robotics-and-ai/"
teaser: "Motor-output ablation studies on trained locomotion policies have identified small numbers of disproportionately critical network units, but the analogous question for sensory input—how much proprioceptive information can be lost before a policy fails, and whether this loss is distributed evenly …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/extensive-but-anatomically-structured-sensory-redundancy-in-f87163d4/Khandaker-Abdul-Muktadir-at-BGMEA-Complex-industrial-employment-and-skills-devel.jpg"
image_credit: "Press Information Department"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AKhandaker_Abdul_Muktadir_at_BGMEA_Complex_industrial_employment_and_skills_development_discussion%2C_Dhaka%2C_2026-06-27.jpg"
image_source_label: "Wikimedia Commons"
---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/robotics-and-ai/">Frontiers Media</a> &middot; December 11, 2026 &middot; via Frontiers in Robotics and AI</p>

<p>Motor-output ablation studies on trained locomotion policies have identified small numbers of disproportionately critical network units, but the analogous question for sensory input—how much proprioceptive information can be lost before a policy fails, and whether this loss is distributed evenly across the body—has received less systematic attention, particularly with the cross-seed replication needed to establish that a finding is general rather than a one-off. We address this using the Unitree G1 humanoid, applying joint-state ablation (zeroing joint-position and joint-velocity observations for specified joints, leaving motor output untouched) across a systematically widening set of conditions, tested across eight independently trained policies.</p>

<p>Single-joint joint-state ablation and small paired combinations uniformly did not produce a fall within the 5.0-s evaluation horizon (250 control steps at the task&#x27;s 50 Hz control frequency). Unexpectedly, ablation of the joint-position and joint-velocity channels for an entire body-half (13 of 29 joints, approximately half) also did not produce a fall within the evaluation horizon in any trial, as did the same ablation restricted to the trunk&#x27;s three joints alone.</p>

<p>Combining a lost half-body with trunk loss (16 joints) produced a sharp increase in the proportion of trials with a fall, pooled across seeds and speeds that depended on the anatomical identity of the removed joints rather than on joint count alone: 10 randomly chosen 16-joint subsets produced proportions of trials with a fall, pooled across seeds and speeds ranging from 0.0% to 93.1% (mean 33.9%, SD 37.8%). Within the two anatomically defined 16-joint conditions, losing the right half-body plus trunk produced falls in 65.3% of trials under the single initial condition originally evaluated, versus 19.4% for the mirror-image loss, directionally consistent in seven of eight seeds; a repeated-measures re-evaluation across five additional initial conditions substantially attenuated this difference (49.4% vs. 43.1%, overlapping 95% confidence intervals), and a mirrored-initial-state manipulation confirmed that the direction, though not the precise magnitude, of the asymmetry is preserved.</p>

<p>An alternative fault model (freezing the last true reading, rather than zeroing) produced no falls in either 16-joint condition, showing that the transition is specific to zero-substitution rather than a general property of sensory loss. This asymmetry did not persist in the same form at a further-degraded 19-joint condition, where the proportions of trials with a fall, pooled across seeds and speeds, were high and comparable on both sides.</p>

<p>Conditions removing 22 or more of 29 joints&#x27; proprioception were almost uniformly fatal (98.6%–100%). Continuous performance metrics confirmed that the 12 single-joint ablations tested, none of which produced a fall, also caused only minor (within approximately 10%–15%) degradation rather than a floor effect masked by the binary fall outcome.</p>

<p>Analysis of falls under the 16-joint condition found terminal joint angles diverged substantially from the policy&#x27;s default configuration in every instance examined—by a mean of approximately 25° for joints whose proprioception had been ablated and approximately 16° for joints with fully intact proprioception, compared with approximately 3° during normal walking—indicating that joint-state-ablation falls involve an active, dynamically evolving failure rather than passive convergence to a resting configuration. These results indicate that this policy&#x27;s tolerance for joint-state ablation depends sharply on which anatomical structures are affected rather than on joint count alone—tolerating loss of an entire body-half but not markedly more—and that a left–right asymmetry is detectable near this transition whose direction, but not precise magnitude, is consistent across the initial conditions under which it is evaluated.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/robotics-and-ai/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/frobt.2026.1958210">Frontiers Media</a>.</p>

---
title: "A single critical output unit in a feedforward bipedal locomotion policy: cross-seed replication and mechanism analysis in the Unitree G1 humanoid"
date: 2026-12-07T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Robotics and AI"
topic: technology-ai
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/frobt.2026.1957291"
site: "https://www.frontiersin.org/journals/robotics-and-ai/"
teaser: "Ablation studies on trained locomotion policies have identified individual network units whose removal causes balance failure, but such findings are typically derived from a single trained model. We evaluated whether they generalize across training runs, using eight independently seeded feedforward …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/a-single-critical-output-unit-in-a-feedforward-bipedal-locom-c2d3f853/2026-05-19-Sardar-Md.-Shakhawat-Hossain-Minister-of-Health-and-Family-Welfare-at.jpg"
image_credit: "Press Information Department"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3A2026-05-19_Sardar_Md._Shakhawat_Hossain%2C_Minister_of_Health_and_Family_Welfare%2C_at_Monaajat_after_Critical_Care_Unit_inauguration%2C_Universal_Medical_College_Hospital%2C_Mohakhali%2C_Dhaka.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/robotics-and-ai/">Frontiers Media</a> &middot; December 7, 2026 &middot; via Frontiers in Robotics and AI</p>

<p>Ablation studies on trained locomotion policies have identified individual network units whose removal causes balance failure, but such findings are typically derived from a single trained model. We evaluated whether they generalize across training runs, using eight independently seeded feedforward policies for the Unitree G1 humanoid, trained with proximal policy optimization under identical conditions, and zeroing each of the 29 output-layer units in turn.</p>

<p>A screen of all eight policies at 0.5 m/s found that 5 of 29 joints (17%) produced at least one fall; a screen of three policies would have missed two of them. A repeated screen at 1.0 m/s found the same five joints, and no others, with falls in 4–8 of the 8 policies.</p>

<p>For ankle pitch, right-side ablation was consistently more severe: at 0.2 m/s, it led to a fall sooner than left-side ablation in seven of eight policies (Wilcoxon signed-rank test, p = 0.023). For hip pitch, the right side failed at a lower speed in five of eight policies, and the left side failed in one policy, a tendency that did not reach significance (sign test, p = 0.22).</p>

<p>Kinematics recorded at fall onset, before the simulator&#x27;s automatic reset, showed that falls were not a local failure of the ablated joint: during the last ≈0.5 s, both knees flexed deeply, and the non-ablated joints were driven away from their default posture by the policy&#x27;s own commands (mean deviation of 19°–25° at fall onset, compared with 2°–4° during normal walking). Graded attenuation showed that ankle pitch fragility increased smoothly with output loss, with an earlier onset on the right, whereas hip pitch failed only at complete ablation at 0.5 m/s. A small, asymmetrically distributed set of output units is thus critical to bipedal balance in a non-recurrent policy, and this pattern replicates across independently trained policies.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/robotics-and-ai/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/frobt.2026.1957291">Frontiers Media</a>.</p>

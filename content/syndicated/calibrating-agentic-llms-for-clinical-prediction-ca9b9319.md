---
title: "Calibrating Agentic LLMs for Clinical Prediction"
date: 2026-12-17T05:00:00+00:00
publisher: "arXiv / Cornell"
feed: "arXiv — Computer Science, Artificial Intelligence (cs.AI)"
topic: technology-ai
class: "ABSTRACT + LINK"
original_url: "https://arxiv.org/abs/2612.25160"
site: "https://arxiv.org/"
teaser: "arXiv:2612.25160v1 Announce Type: new Abstract: Agentic Large Language Models (LLMs) show great promise in clinical prediction using real-world clinical data. While recent studies have primarily examined their discrimination performance, their calibration performance (that is, whether predicted …"
draft: false
---
<p class="synd-byline">From <a href="https://arxiv.org/">arXiv / Cornell</a> &middot; December 17, 2026 &middot; via arXiv — Computer Science, Artificial Intelligence (cs.AI)</p>

<p>arXiv:2612.25160v1 Announce Type: new Abstract: Agentic Large Language Models (LLMs) show great promise in clinical prediction using real-world clinical data. While recent studies have primarily examined their discrimination performance, their calibration performance (that is, whether predicted probabilities accurately reflect absolute clinical risk) remains largely unknown.</p>

<p>This gap limits their use in high-stakes medical settings, where well-calibrated risk estimates are essential for guiding treatment and prevention decision-making. In this work, we provide conditional theoretical analyses of how agentic LLM architectures, task knowledge, and tool use affect calibration performance in clinical prediction.</p>

<p>Motivated by these analyses, we propose $C^2$Align, a Calibrated and Clinically Aligned framework, to optimize calibration while maintaining or even improving discrimination. $C^2$Align aligns two complementary agent branches: an ensemble of task-homogeneous LLM agents and a set of clinical task-inspired LLM agents. This alignment is achieved through a novel discrimination- and calibration-aware loss that encourages clinically meaningful agreement while controlling probabilistic miscalibration.</p>

<p>We evaluate this framework on four clinical prediction benchmarks (spanning prognostic prediction and disease diagnosis tasks) using diverse LLMs, agent architectures, and calibration methods over both MIMIC-III and MIMIC-IV datasets, and on an external in-hospital mortality cohort from an independent hospital (TJH). Extensive experiments, supported by theoretical motivation under assumptions, demonstrate that $C^2$Align improves calibration while maintaining or enhancing discrimination. Our work provides a theoretical, methodological, and benchmark reference for developing well-calibrated agentic LLMs for trustworthy clinical prediction.</p>

<p class="synd-source">Originally published by <a href="https://arxiv.org/">arXiv / Cornell</a>. This is the abstract only. Read the full paper at <a href="https://arxiv.org/abs/2612.25160">arXiv / Cornell</a>.</p>

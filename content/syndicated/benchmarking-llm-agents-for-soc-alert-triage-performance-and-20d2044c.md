---
title: "Benchmarking LLM Agents for SOC Alert Triage: Performance and Failure Modes"
date: 2026-12-08T05:00:00+00:00
publisher: "arXiv / Cornell"
feed: "arXiv — Computer Science, Cryptography and Security (cs.CR)"
topic: technology-ai
class: "ABSTRACT + LINK"
original_url: "https://arxiv.org/abs/2612.08243"
site: "https://arxiv.org/"
teaser: "arXiv:2612.08243v1 Announce Type: new Abstract: Tool-using large language model (LLM) agents are being explored for security operations, yet how different reasoning strategies perform and fail in end-to-end security operations center (SOC) alert triage remains unclear. A detector alert rarely …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/benchmarking-llm-agents-for-soc-alert-triage-performance-and-20d2044c/Belgrad-Museum-of-Science-and-Technology-Bull-computer-rack.jpg"
image_credit: "Александр Сигачёв"
image_license: "CC0"
image_source_url: "https://commons.wikimedia.org/wiki/File%3ABelgrad_-_Museum_of_Science_and_Technology_-_Bull_computer_rack.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://arxiv.org/">arXiv / Cornell</a> &middot; December 8, 2026 &middot; via arXiv — Computer Science, Cryptography and Security (cs.CR)</p>

<p>arXiv:2612.08243v1 Announce Type: new Abstract: Tool-using large language model (LLM) agents are being explored for security operations, yet how different reasoning strategies perform and fail in end-to-end security operations center (SOC) alert triage remains unclear. A detector alert rarely contains enough context to resolve a case.</p>

<p>The agent must retrieve surrounding telemetry and judge when it has enough information to dismiss the alert or escalate it to an analyst. An evaluation must therefore begin with the alert and examine both what the agent retrieves and when it ends the investigation.</p>

<p>We introduce Alert-Bench, an interactive benchmark in which each investigation begins with one detector-generated alert and no predefined investigation question or preselected telemetry records. The agent searches surrounding telemetry through a fixed tool interface and returns a dismiss-or-escalate decision when it considers the investigation complete.</p>

<p>The benchmark records the investigation trajectory. With the alerts, task instructions, tools, and telemetry access held fixed, we compare five tool-using configurations with three models on two multi-stage attack scenarios, in 24,960 investigations over 1,664 alerts. No configuration is best across models and scenarios, and a configuration that revises its initial decision is last in five of the six model-scenario pairs.</p>

<p>Greater computational effort does not correspond to better triage. Attack-related alerts are dismissed more often as queries return more empty results. When revision changes a decision, it usually overturns a correct one. Yet only one of 325 attacks is missed by every configuration and model, showing that failures differ across reasoning strategies. These findings indicate that alert-triage evaluation should examine investigation trajectories alongside final decisions.</p>

<p class="synd-source">Originally published by <a href="https://arxiv.org/">arXiv / Cornell</a>. This is the abstract only. Read the full paper at <a href="https://arxiv.org/abs/2612.08243">arXiv / Cornell</a>.</p>

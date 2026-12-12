---
title: "Sink-Scoped Control and Recovery for LLM Agents under Indirect Prompt Injection"
date: 2026-12-11T05:00:00+00:00
publisher: "arXiv / Cornell"
feed: "arXiv — Computer Science, Cryptography and Security (cs.CR)"
topic: technology-ai
class: "ABSTRACT + LINK"
original_url: "https://arxiv.org/abs/2612.15592"
site: "https://arxiv.org/"
teaser: "arXiv:2612.15592v1 Announce Type: new Abstract: Indirect prompt injection can redirect tool-using LLM agents toward unintended execution targets. Blocking unsafe actions may prevent misuse but also disrupt legitimate tasks, while trusted targets need not be task-correct. We present sink-scoped …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/sink-scoped-control-and-recovery-for-llm-agents-under-indire-b98a47c9/Google-Translate-prompt-injection.jpg"
image_credit: "u/vk6_, Google"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AGoogle_Translate_prompt_injection.png"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://arxiv.org/">arXiv / Cornell</a> &middot; December 11, 2026 &middot; via arXiv — Computer Science, Cryptography and Security (cs.CR)</p>

<p>arXiv:2612.15592v1 Announce Type: new Abstract: Indirect prompt injection can redirect tool-using LLM agents toward unintended execution targets. Blocking unsafe actions may prevent misuse but also disrupt legitimate tasks, while trusted targets need not be task-correct. We present sink-scoped provenance-aware minting, a runtime that checks authority-bearing tool arguments and recovers rejected values through trusted-reference resolution or candidate-based state matching, without an external judge LLM.</p>

<p>We evaluate the approach using ScopeBench, a controlled benchmark with simulated tools that separates fixed-action replay (SinkPoison) from live recovery under varying trusted-source conditions (RecoveryBoundary). Across five planners in SinkPoison, minting with recovery achieves 100.0% clean and attacked utility with 0.0% unsafe execution under supplied trusted mappings, whereas blocking-only policies eliminate task completion.</p>

<p>In the three-planner live comparison, resolver access enables complete attacked utility, while state matching can select wrong but trusted targets despite zero malicious-target execution. In the evaluated no-source condition, execution is withheld at a clean-utility cost. These findings highlight the need to evaluate recovery through both task completion and target correctness.</p>

<p class="synd-source">Originally published by <a href="https://arxiv.org/">arXiv / Cornell</a>. This is the abstract only. Read the full paper at <a href="https://arxiv.org/abs/2612.15592">arXiv / Cornell</a>.</p>

---
title: "Right Answer, Wrong Register: Evaluating Frontier LLMs on Code-Switched Moroccan Darija"
date: 2026-12-11T05:00:00+00:00
publisher: "arXiv / Cornell"
feed: "arXiv — Computer Science, Computation and Language (cs.CL)"
topic: technology-ai
class: "ABSTRACT + LINK"
original_url: "https://arxiv.org/abs/2612.15506"
site: "https://arxiv.org/"
teaser: "arXiv:2612.15506v1 Announce Type: new Abstract: Published benchmarks for Moroccan Arabic (Darija) evaluate large language models (LLMs) on clean, single-register input: a prompt written wholly in Darija, wholly in Modern Standard Arabic (MSA), or wholly in Latin-script Arabizi. Real Moroccan …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/right-answer-wrong-register-evaluating-frontier-llms-on-code-375dabb0/Answer-the-call-right-quickly-LCCN2003663151.jpg"
image_credit: "Unknown authorUnknown author"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AAnswer_the_call_right_quickly_LCCN2003663151.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://arxiv.org/">arXiv / Cornell</a> &middot; December 11, 2026 &middot; via arXiv — Computer Science, Computation and Language (cs.CL)</p>

<p>arXiv:2612.15506v1 Announce Type: new Abstract: Published benchmarks for Moroccan Arabic (Darija) evaluate large language models (LLMs) on clean, single-register input: a prompt written wholly in Darija, wholly in Modern Standard Arabic (MSA), or wholly in Latin-script Arabizi. Real Moroccan messaging does none of these consistently; it code-switches between French, Arabic-script Darija, and Arabizi, often within a single sentence.</p>

<p>We introduce a small, native-reviewed diagnostic benchmark of 60 items that targets this gap, spanning three registers (French-Darija code-switch, Arabizi, Arabic-script Darija) and three task categories (factual QA, reasoning, instruction-following). Evaluating two frontier models from different families (Gemini 3.1 Flash-Lite and Claude Sonnet 5) with an LLM-judge protocol and manual spot-checks, we find that the dominant non-content failure is register infidelity: models frequently recover the correct content while answering in the wrong register, most clearly by collapsing an Arabizi prompt into formal MSA.</p>

<p>A related pattern is that both models tend to follow the surface presence of French in a prompt, answering French-containing code-switched items entirely in French even when the question is about Morocco. We also present a case in which a model reproduces exactly a lexical confusion documented in our native-review log, suggesting the by-products of dataset construction are themselves a diagnostic resource.</p>

<p>We release the items, the evaluation harness, and the running style guide. We frame this as a diagnostic probe, not a large-scale benchmark, and discuss its limitations candidly, including the absence of controlled single-register baselines needed to isolate code-switching as a causal factor.</p>

<p class="synd-source">Originally published by <a href="https://arxiv.org/">arXiv / Cornell</a>. This is the abstract only. Read the full paper at <a href="https://arxiv.org/abs/2612.15506">arXiv / Cornell</a>.</p>

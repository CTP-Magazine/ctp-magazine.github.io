---
title: "CulTURLU: Learning Turkish Culture, Keeping General Skills"
date: 2026-12-17T05:00:00+00:00
publisher: "arXiv / Cornell"
feed: "arXiv — Computer Science, Computation and Language (cs.CL)"
topic: technology-ai
class: "ABSTRACT + LINK"
original_url: "https://arxiv.org/abs/2612.25428"
site: "https://arxiv.org/"
teaser: "arXiv:2612.25428v1 Announce Type: new Abstract: Open language models are trained mostly on English text and often give fluent but incorrect answers about the culture of less-represented languages such as Turkish. The goal was to produce small open models with strong knowledge of Turkish culture …"
draft: false
---
<p class="synd-byline">From <a href="https://arxiv.org/">arXiv / Cornell</a> &middot; December 17, 2026 &middot; via arXiv — Computer Science, Computation and Language (cs.CL)</p>

<p>arXiv:2612.25428v1 Announce Type: new Abstract: Open language models are trained mostly on English text and often give fluent but incorrect answers about the culture of less-represented languages such as Turkish. The goal was to produce small open models with strong knowledge of Turkish culture that keep their general skills.</p>

<p>A Turkish culture dataset, CulTURLU-Corpus, was built from Wikipedia, textbooks, news texts and dictionaries, with every example generated from a source text and verified by a separate model or by a program. Gemma models with 1, 2 (effective) and 4 billion parameters were trained on this data mixed with English and general Turkish data, and the weakened skills were recovered with reinforcement learning, distillation from a larger teacher model, and weight merging with the original instruction-tuned model.</p>

<p>Accuracy on CulTURLU-Bench, a 1,000-question Turkish culture test, rose from 0.528 to 0.653 for the 4-billion-parameter model, from 0.498 to 0.588 for the 2-billion-effective-parameter model, and from 0.365 to 0.445 for the 1-billion model, while mathematics and instruction following were largely restored. Small open models can thus gain substantial cultural knowledge without training from scratch while largely keeping their general skills. The datasets CulTURLU-Corpus and CulTURLU-Bench are publicly released together with the models <a href="https://huggingface.co/collections/ytu-ce-cosmos/culturlu" target="_blank" rel="noopener">https://huggingface.co/collections/ytu-ce-cosmos/culturlu</a></p>

<p class="synd-source">Originally published by <a href="https://arxiv.org/">arXiv / Cornell</a>. This is the abstract only. Read the full paper at <a href="https://arxiv.org/abs/2612.25428">arXiv / Cornell</a>.</p>

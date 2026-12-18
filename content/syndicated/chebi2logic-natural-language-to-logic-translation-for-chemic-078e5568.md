---
title: "ChEBI2Logic: Natural Language to Logic Translation for Chemical Classification"
date: 2026-12-11T05:00:00+00:00
publisher: "arXiv / Cornell"
feed: "arXiv — Computer Science, Artificial Intelligence (cs.AI)"
topic: technology-ai
class: "ABSTRACT + LINK"
original_url: "https://arxiv.org/abs/2612.15625"
site: "https://arxiv.org/"
teaser: "arXiv:2612.15625v1 Announce Type: new Abstract: Chemical ontologies such as the Chemical Entities of Biological Interest (ChEBI) provide structured taxonomies for organizing chemical knowledge, but manually extending these taxonomies to new molecules remains a scalability challenge. We propose …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/chebi2logic-natural-language-to-logic-translation-for-chemic-078e5568/Uncle-Sam-says-garden-to-cut-food-costs-LCCN00653180.jpg"
image_credit: "Unknown authorUnknown author"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AUncle_Sam_says_-_garden_to_cut_food_costs_LCCN00653180.jpg"
image_source_label: "Wikimedia Commons"
---
<p class="synd-byline">From <a href="https://arxiv.org/">arXiv / Cornell</a> &middot; December 11, 2026 &middot; via arXiv — Computer Science, Artificial Intelligence (cs.AI)</p>

<p>arXiv:2612.15625v1 Announce Type: new Abstract: Chemical ontologies such as the Chemical Entities of Biological Interest (ChEBI) provide structured taxonomies for organizing chemical knowledge, but manually extending these taxonomies to new molecules remains a scalability challenge. We propose ChEBI2Logic, a pipeline for automatically translating natural language definitions of chemical classes in ChEBI into formal logic for rule-based and explainable chemical classification.</p>

<p>ChEBI2Logic uses multi-shot LLM prompts with multiple feedback loops to generate and automatically validate logical definitions. As logical formalisms, ChEBI2Logic uses first-order logic (FOL) with TPTP syntax or ASP with gringo syntax. The result is a classification system that is by design modular (auxiliary predicates are automatically generated and shared across definitions) and platform-independent (the definitions come in a standardized syntax which can be parsed by various tools).</p>

<p>Besides classification, the definitions can also be used to verify ontological relations directly and identify new relations. We evaluate ChEBI2Logic on 367 ChEBI classes using different LLMs. Among these models, Claude Opus 5.5 with gringo syntax achieves the strongest performance.</p>

<p>In comparison to C3PO, a suite of LLM-generated Python classifiers, ChEBI2Logic achieves a higher F1 score (+17.4 pp macro F1 comparing the best individual runs, +5.4 pp comparing the ensembles). Our analysis identifies challenges for logic-based chemical classification. Overall, these results demonstrate the feasibility of natural language to logic translation for chemical classification.</p>

<p class="synd-source">Originally published by <a href="https://arxiv.org/">arXiv / Cornell</a>. This is the abstract only. Read the full paper at <a href="https://arxiv.org/abs/2612.15625">arXiv / Cornell</a>.</p>

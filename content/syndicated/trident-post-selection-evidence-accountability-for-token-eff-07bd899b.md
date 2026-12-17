---
title: "TRIDENT: Post-Selection Evidence Accountability for Token-Efficient RAG"
date: 2026-12-17T05:00:00+00:00
publisher: "arXiv / Cornell"
feed: "arXiv — Computer Science, Computation and Language (cs.CL)"
topic: technology-ai
class: "ABSTRACT + LINK"
original_url: "https://arxiv.org/abs/2612.25259"
site: "https://arxiv.org/"
teaser: "arXiv:2612.25259v1 Announce Type: new Abstract: RAG systems often verify citations only after retrieval and shortlisting have selected which passages will be tested. A verifier calibrated on random passage--claim pairs is therefore applied to a different population: shortlisted pairs chosen by the …"
draft: false
---
<p class="synd-byline">From <a href="https://arxiv.org/">arXiv / Cornell</a> &middot; December 17, 2026 &middot; via arXiv — Computer Science, Computation and Language (cs.CL)</p>

<p>arXiv:2612.25259v1 Announce Type: new Abstract: RAG systems often verify citations only after retrieval and shortlisting have selected which passages will be tested. A verifier calibrated on random passage--claim pairs is therefore applied to a different population: shortlisted pairs chosen by the retrieval policy.</p>

<p>This makes support verification a post-selection inference problem. We introduce TRIDENT, a contract-scoped framework for post-selection evidence accountability. Safe-Cover emits structural-facet support certificates with query-level Bonferroni FWER control, or abstains when the logged contract cannot certify support. Pareto-Knapsack relaxes certification and uses the same frozen facet table as a token-efficient multi-hop QA selector.</p>

<p>Across HotpotQA, 2Wiki, and MuSiQue, TRIDENT controls false certificates under deployed contracts, identifies higher-quality answer-linked slices when certificates are emitted, and improves the matched-budget multi-hop QA frontier. The accountable unit is therefore not a retrieved passage or generated citation, but a support claim calibrated under the policy that selected it.</p>

<p class="synd-source">Originally published by <a href="https://arxiv.org/">arXiv / Cornell</a>. This is the abstract only. Read the full paper at <a href="https://arxiv.org/abs/2612.25259">arXiv / Cornell</a>.</p>

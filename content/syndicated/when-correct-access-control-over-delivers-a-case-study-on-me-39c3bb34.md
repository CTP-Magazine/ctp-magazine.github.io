---
title: "When Correct Access Control Over-Delivers: A Case Study on Measuring Information-Type Exposure in LLM-Based Document Retrieval"
date: 2026-12-11T05:00:00+00:00
publisher: "arXiv / Cornell"
feed: "arXiv — Computer Science, Cryptography and Security (cs.CR)"
topic: technology-ai
class: "ABSTRACT + LINK"
original_url: "https://arxiv.org/abs/2612.15633"
site: "https://arxiv.org/"
teaser: "arXiv:2612.15633v1 Announce Type: new Abstract: Document-level access control may authorize retrieval while exposing information beyond a recipient's permissions, as access decisions apply to entire documents rather than individual information types. We study this over-delivery in a large language …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/when-correct-access-control-over-delivers-a-case-study-on-me-39c3bb34/Access-control-solutions-from-Axis-Communications.jpg"
image_credit: "Lindiloue"
image_license: "CC0"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AAccess_control_solutions_from_Axis_Communications.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://arxiv.org/">arXiv / Cornell</a> &middot; December 11, 2026 &middot; via arXiv — Computer Science, Cryptography and Security (cs.CR)</p>

<p>arXiv:2612.15633v1 Announce Type: new Abstract: Document-level access control may authorize retrieval while exposing information beyond a recipient&#x27;s permissions, as access decisions apply to entire documents rather than individual information types. We study this over-delivery in a large language model (LLM) retrieval system governed by a deterministic Contextual Integrity (CI) gate in a clinical setting.</p>

<p>We quantify unauthorized information types admitted into the LLM&#x27;s context, without assessing their disclosure in generated responses. We extend the CI gate with an externally enforced, subject-aware constraint that permits retrieval only when the information types about a document&#x27;s subject are a subset of those authorized for the requester&#x27;s role.</p>

<p>We construct a document-content inventory using a 16-type information vocabulary, a rule-based extractor, and a subject-linkage classifier, evaluated against human annotations from the corpus used for rule development. On a synthetic clinic corpus of 105 documents and 24 requesters (2,520 requester-document flows), 81 of the 259 flows (31.3%) authorized by the baseline gate contain at least one information type prohibited for the recipient&#x27;s role.</p>

<p>In the 600 flows with human-annotated subject linkages, none of the 16 type-check denials is attributable to linkage errors. An ablation shows role-based and type-level enforcement are complementary: with the role check active, the type check denies those 81 flows, and with the type check active, the role check denies 100 others.</p>

<p>However, joint enforcement renders 67 of the 105 documents inaccessible to every role their labels admit. Bundle-coverage analysis shows this restriction grows more likely as documents combine more information types, pointing to redaction or document decomposition. While the magnitudes are specific to this corpus and policy, the findings show a limit of document-level authorization in LLM-based retrieval systems.</p>

<p class="synd-source">Originally published by <a href="https://arxiv.org/">arXiv / Cornell</a>. This is the abstract only. Read the full paper at <a href="https://arxiv.org/abs/2612.15633">arXiv / Cornell</a>.</p>

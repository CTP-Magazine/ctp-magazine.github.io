---
title: "ChronoRAG-G: Slot-Grounded Temporal Evidence Resolution With Ordered Obligations Over a Graph-Structured Context Corpus"
date: 2026-12-11T05:00:00+00:00
publisher: "arXiv / Cornell"
feed: "arXiv — Computer Science, Computation and Language (cs.CL)"
topic: technology-ai
class: "ABSTRACT + LINK"
original_url: "https://arxiv.org/abs/2612.15511"
site: "https://arxiv.org/"
teaser: "arXiv:2612.15511v1 Announce Type: new Abstract: Temporal questions fail when retrieval loses one entity, metric, or period even though the corpus contains every required fact. Pooled queries favor dominant passages, while early conflict resolution can collapse revisions, guidance, or historical …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/chronorag-g-slot-grounded-temporal-evidence-resolution-with-b8625410/EOD-airmen-train-with-robot-technology-120723-F-GR962-206.jpg"
image_credit: "Staff Sgt. Stefanie Torres"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AEOD_airmen_train_with_robot_technology_120723-F-GR962-206.jpg"
image_source_label: "Wikimedia Commons"
---
<p class="synd-byline">From <a href="https://arxiv.org/">arXiv / Cornell</a> &middot; December 11, 2026 &middot; via arXiv — Computer Science, Computation and Language (cs.CL)</p>

<p>arXiv:2612.15511v1 Announce Type: new Abstract: Temporal questions fail when retrieval loses one entity, metric, or period even though the corpus contains every required fact. Pooled queries favor dominant passages, while early conflict resolution can collapse revisions, guidance, or historical values that remain valid for different periods.</p>

<p>ChronoRAG-G converts a question into ordered evidence obligations, where each obligation names one required answer fact, and preserves a stable slot identity for that fact through retrieval, allocation, and grounding. Its Graph Temporal Context Corpus (GTCC) stores linked temporal records, stable identities, provenance, and unresolved alternatives.</p>

<p>The graph structure organizes relational and temporal context, while the frozen path expands underfilled obligations through additional dense retrieval rather than unrestricted graph traversal. Temporal and semantic compatibility checks, slot-preserving allocation, structured generation, and a single bounded correction step then produce the answer.</p>

<p>On 1,005 questions over 480 updated earnings-call transcripts, ChronoRAG-G reached 80.70% audited answer accuracy (95% Wilson confidence interval (CI): 78.14%-83.02%), 95.92% strict trace-derived slot coverage (94.40%-97.04%), 98.66% micro required-slot coverage (98.25%-98.98%), and 97.31% hybrid evidence resolution (96.12%-98.15%). Strict coverage requires every required fact to resolve per question; micro coverage counts resolved facts across all required facts; hybrid resolution counts an accepted answer or a complete evidence trace.</p>

<p>Complete traces still accompanied 167 rejected answers, locating the main remaining failure in answer construction. ChronoRAG-G treats temporal inconsistency as evidence to organize, not noise to erase before the question defines which state matters.</p>

<p class="synd-source">Originally published by <a href="https://arxiv.org/">arXiv / Cornell</a>. This is the abstract only. Read the full paper at <a href="https://arxiv.org/abs/2612.15511">arXiv / Cornell</a>.</p>

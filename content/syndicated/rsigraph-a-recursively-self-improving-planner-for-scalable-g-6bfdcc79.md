---
title: "RSIGraph: A Recursively Self-Improving Planner for Scalable Graph Reasoning"
date: 2026-12-17T05:00:00+00:00
publisher: "arXiv / Cornell"
feed: "arXiv — Computer Science, Artificial Intelligence (cs.AI)"
topic: technology-ai
class: "ABSTRACT + LINK"
original_url: "https://arxiv.org/abs/2612.25152"
site: "https://arxiv.org/"
teaser: "arXiv:2612.25152v1 Announce Type: new Abstract: Large language models (LLMs) have demonstrated strong capabilities in mathematical reasoning, yet graph algorithmic tasks remain challenging, particularly as graph size and topological complexity increase. A natural approach is to partition a graph …"
draft: false
---
<p class="synd-byline">From <a href="https://arxiv.org/">arXiv / Cornell</a> &middot; December 17, 2026 &middot; via arXiv — Computer Science, Artificial Intelligence (cs.AI)</p>

<p>arXiv:2612.25152v1 Announce Type: new Abstract: Large language models (LLMs) have demonstrated strong capabilities in mathematical reasoning, yet graph algorithmic tasks remain challenging, particularly as graph size and topological complexity increase. A natural approach is to partition a graph into subgraphs and distribute the resulting reasoning subtasks across a multi-agent system.</p>

<p>However, the effectiveness of this divide-and-conquer strategy depends critically on graph partitioning and task decomposition. The structural information needed for reasoning varies with both the graph topology and the query, making a single fixed decomposition strategy poorly suited to diverse tasks.</p>

<p>To address this challenge, we propose RSIGraph, a recursively self-improving planner that refines explicit agent skills for graph partitioning through execution feedback. Specifically, the planner produces task-aware partitions, decomposes the original problem into subgraph-specific questions, and assigns these questions to specialized agents for local reasoning.</p>

<p>A master agent then combines their outputs with inter-subgraph information to reconstruct the final solution. Through successive rounds of skill evolution, RSIGraph improves how reasoning is organized, reducing the burden on individual agents while preserving the structural relationships required for global inference. Extensive experiments show that RSIGraph consistently outperforms existing methods across diverse tasks and scales, especially on larger instances where direct end-to-end reasoning is less reliable.</p>

<p class="synd-source">Originally published by <a href="https://arxiv.org/">arXiv / Cornell</a>. This is the abstract only. Read the full paper at <a href="https://arxiv.org/abs/2612.25152">arXiv / Cornell</a>.</p>

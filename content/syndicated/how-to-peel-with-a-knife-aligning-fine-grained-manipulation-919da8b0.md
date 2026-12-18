---
title: "How to Peel with a Knife: Aligning Fine-Grained Manipulation with Human Preference"
date: 2026-12-02T09:00:00+00:00
publisher: "Berkeley AI Research"
feed: "BAIR"
topic: technology-ai
class: "EXCERPT + LINK"
original_url: "https://bair.berkeley.edu/blog/2026/12/02/peel/"
site: "https://bair.berkeley.edu/blog/"
teaser: "Many essential robotic manipulation tasks – ranging from food preparation to surgery and craftsmanship – remain stubbornly out of reach for autonomous systems. What makes these tasks so difficult? Unlike standard operations (e.g. pick-and-place) where success is binary, tasks like peeling a potato …"
draft: false
---
<p class="synd-byline">From <a href="https://bair.berkeley.edu/blog/">Berkeley AI Research</a> &middot; December 2, 2026 &middot; via BAIR</p>

<p>Many essential robotic manipulation tasks – ranging from food preparation to surgery and craftsmanship – remain stubbornly out of reach for autonomous systems. What makes these tasks so difficult?</p>

<p>Unlike standard operations (e.g. pick-and-place) where success is binary, tasks like peeling a potato are characterized by contact-rich, force-sensitive dynamics and defined by implicit success criteria. In these domains, the notion of &quot;success&quot; is continuous and highly subjective (e.g. smoothness of motion, aesthetics of peel). The difficulty of collecting high-quality demonstration data and explicitly engineering a reward function for these fine-grained tasks thus presents a massive challenge for robot learning.</p>

<p>In our recent paper – <a href="https://toruowo.github.io/peel/" target="_blank" rel="noopener">“How to Peel with a Knife: Aligning Fine-Grained Manipulation with Human Preference”</a> – we tackle this challenge using peeling with a real kitchen knife as a representative example. We introduce a two-stage learning framework that combines force-aware imitation learning with preference-based finetuning, enabling a robot to peel various produce with over 90% success rates and remarkable zero-shot generalization capabilities.</p>

<p>A Simple Idea: Learn Physics First, Then Learn Taste</p>

<p>Our key idea is straightforward: first learn how to do the task, then learn what good looks like.</p>

<p class="synd-source">Originally published by <a href="https://bair.berkeley.edu/blog/">Berkeley AI Research</a>. Read the full story at <a href="https://bair.berkeley.edu/blog/2026/12/02/peel/">Berkeley AI Research</a>.</p>

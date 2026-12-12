---
title: "SKILLTIDE: Managing the Tencent Machine Learning Platform Agent with Evolving Skills"
date: 2026-12-04T05:00:00+00:00
publisher: "arXiv / Cornell"
feed: "arXiv — Computer Science, Artificial Intelligence (cs.AI)"
topic: technology-ai
class: "ABSTRACT + LINK"
original_url: "https://arxiv.org/abs/2612.04441"
site: "https://arxiv.org/"
teaser: "arXiv:2612.04441v1 Announce Type: new Abstract: At Tencent, a large language model (LLM) agent automates training, evaluation, and deployment workflows on an enterprise machine learning (ML) platform. Its skills encode reusable task procedures, which must continually adapt to evolving tools, …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/skilltide-managing-the-tencent-machine-learning-platform-age-6fd37cd6/Machine-Learning-cookies.jpg"
image_credit: "Syced"
image_license: "CC0"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AMachine_Learning_cookies.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://arxiv.org/">arXiv / Cornell</a> &middot; December 4, 2026 &middot; via arXiv — Computer Science, Artificial Intelligence (cs.AI)</p>

<p>arXiv:2612.04441v1 Announce Type: new Abstract: At Tencent, a large language model (LLM) agent automates training, evaluation, and deployment workflows on an enterprise machine learning (ML) platform. Its skills encode reusable task procedures, which must continually adapt to evolving tools, resources, and user requirements in production.</p>

<p>Existing skill optimization methods assume clean task cases, directly actionable feedback, and a fixed evaluation set, none of which production provides. In this paper, we present SkillTide, which manages this platform agent by evolving its skills from production feedback. To address fragmented and unlabeled feedback, we use evidence-based case construction, which recovers task boundaries from multi-turn sessions and judges task completion from the execution records that confirm the requested outcome.</p>

<p>To address unscoped skill edits, we use governed skill evolution, which standardizes skill structure, attributes each discrepancy to its cause, and applies localized corrections to skill specifications and code. To address evaluation sets that decay and cannot be replayed, we use continual evaluation, which replays read-only tasks against refreshed resources, simulates state-changing tasks from execution history, and checks regressions against historical behavior.</p>

<p>Post-release executions then supply cases for the next round, forming a data flywheel. In a six-month deployment serving 1,277 monthly active users across 30 teams, tasks with skill-related deficiencies fall from 15.29% to 3.05% over the latest three months. Over the same period, the share of tasks handled without any deficiency rises from 68.75% to 89.19% within six weeks and stays above 87%. In a one-week comparison involving ten engineers, SkillTide reduces mean repair effort by 89.8%, with production-confirmed repair rates above 97%.</p>

<p class="synd-source">Originally published by <a href="https://arxiv.org/">arXiv / Cornell</a>. This is the abstract only. Read the full paper at <a href="https://arxiv.org/abs/2612.04441">arXiv / Cornell</a>.</p>

---
title: "Where LLM Cold Start Time Goes: A Model-Loading Benchmark"
date: 2026-12-17T15:11:54+00:00
publisher: "DZone"
feed: "DZone"
topic: software-developers
class: "EXCERPT + LINK"
original_url: "https://dzone.com/articles/llm-cold-start-model-loading"
site: "https://feeds.dzone.com/"
teaser: "The standard advice for serverless LLM inference is to put your model weights on a network volume so a new worker skips the Hugging Face download. We tested that advice, and it doesn't hold up. Loading weights directly from a network volume was 2.2 to 2.5 times slower than copying the same files to …"
draft: false
---
<p class="synd-byline">From <a href="https://feeds.dzone.com/">DZone</a> &middot; December 17, 2026 &middot; via DZone</p>

<p>The standard advice for serverless LLM inference is to put your model weights on a network volume so a new worker skips the Hugging Face download. We tested that advice, and it doesn&#x27;t hold up. Loading weights directly from a network volume was 2.2 to 2.5 times slower than copying the same files to local disk and loading from there, and for a 7B model it was slower than downloading the weights from Hugging Face again.</p>

<p>We benchmarked six ways of getting a <a href="https://dzone.com/articles/how-to-train-evaluate-and-deploy-a-hugging-face-mo" target="_blank" rel="noopener">Hugging Face model</a> onto a serverless GPU worker and timed every phase of each cold start. The storage choice changed the weight-loading phase by more than an order of magnitude. It made no difference once the model was in GPU memory, because every strategy served warm requests at the speed of its host. The harness is public; it tears down everything it creates, and you can rerun it against your own model.</p>

<p class="synd-source">Originally published by <a href="https://feeds.dzone.com/">DZone</a>. Read the full story at <a href="https://dzone.com/articles/llm-cold-start-model-loading">DZone</a>.</p>

---
title: "Bliki: Generated Glossary"
date: 2026-11-12T14:15:00+00:00
publisher: "Martin Fowler"
feed: "Martin Fowler"
topic: computing
class: "EXCERPT + LINK"
original_url: "https://martinfowler.com/bliki/GeneratedGlossary.html"
site: "https://martinfowler.com/"
teaser: "When we use LLMs in a specialized domain, such as the operations of any reasonably-large organization, there is a lot of specialized vocabulary. Such words and specialized meanings will be foreign to an LLM because they aren't in its training set, making it harder for the LLM to be effective when …"
draft: false
---
<p class="synd-byline">From <a href="https://martinfowler.com/">Martin Fowler</a> &middot; November 12, 2026 &middot; via Martin Fowler</p>

<p>When we use LLMs in a specialized domain, such as the operations of any reasonably-large organization, there is a lot of specialized vocabulary. Such words and specialized meanings will be foreign to an LLM because they aren&#x27;t in its training set, making it harder for the LLM to be effective when doing tasks in that domain. One technique to aid this is to use an LLM to generate a glossary of the terminology in that domain, and make this glossary available for any LLMs doing work in those circumstances.</p>

<p>The sources for the LLM can be any material within the organization concerned such as documents, emails, and chat logs. In some cases getting transcripts of audio or video may be helpful, although most organizations generate enough text to do the job.</p>

<p>The glossary-generating LLM should look for single words, and phrases of several words that regularly hang out together to form a meaningful term. The generator should be asked to identify terms that are new to it, but also known terms that are being used in unfamiliar ways. The latter can often cause the most confusion.</p>

<p class="synd-source">Originally published by <a href="https://martinfowler.com/">Martin Fowler</a>. Read the full story at <a href="https://martinfowler.com/bliki/GeneratedGlossary.html">Martin Fowler</a>.</p>

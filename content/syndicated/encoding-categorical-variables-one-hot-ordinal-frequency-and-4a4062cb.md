---
title: "Encoding Categorical Variables: One-Hot, Ordinal, Frequency, and Target Encoding Compared"
date: 2026-12-17T13:00:04+00:00
publisher: "DZone"
feed: "DZone"
topic: software-developers
class: "EXCERPT + LINK"
original_url: "https://dzone.com/articles/encoding-categorical-data-for-ml"
site: "https://feeds.dzone.com/"
teaser: "Most tabular models can't read strings, so every categorical column has to become numbers first. The encoder you pick decides how wide your feature matrix gets, what happens when production sends a category you never trained on, whether a stakeholder can read the model, and whether your validation …"
draft: false
---
<p class="synd-byline">From <a href="https://feeds.dzone.com/">DZone</a> &middot; December 17, 2026 &middot; via DZone</p>

<p>Most tabular models can&#x27;t read strings, so every categorical column has to become numbers first. The encoder you pick decides how wide your feature matrix gets, what happens when production sends a category you never trained on, whether a stakeholder can read the model, and whether your validation score is real or quietly inflated by leakage.</p>

<p>This article benchmarks four strategies on 100,000 synthetic rows that mix low-cardinality columns (4 to 8 levels) with high-cardinality ones (5,000 and 20,000 levels): <a href="https://dzone.com/articles/handling-character-data-for-machine-learning" target="_blank" rel="noopener">one-hot, ordinal, frequency, and target encoding</a>. Everything uses Pandas, Scikit-learn, and category_encoders, and the full script is included so you can rerun it on your own data.</p>

<p class="synd-source">Originally published by <a href="https://feeds.dzone.com/">DZone</a>. Read the full story at <a href="https://dzone.com/articles/encoding-categorical-data-for-ml">DZone</a>.</p>

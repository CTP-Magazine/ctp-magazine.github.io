---
title: "Joint Embedding with Dynamic Integration network (JEDI-net)"
date: 2026-12-16T14:00:00+00:00
publisher: "PLOS"
feed: "PLOS ONE"
topic: consciousness
class: "FULL TEXT"
original_url: "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0364667"
site: "https://journals.plos.org/plosone/"
teaser: "by Rishav Mukherjee, Jeffrey Ahearn Thompson Deep learning has become the dominant form of machine learning due, in part, to its ability to automatically engineer complex meta features from data. However, even with deep learning, such features can perform erratically due to the presence of …"
draft: false
---
<p class="synd-byline">From <a href="https://journals.plos.org/plosone/">PLOS</a> &middot; December 16, 2026 &middot; via PLOS ONE</p>

<p>by Rishav Mukherjee, Jeffrey Ahearn Thompson</p>

Deep learning has become the dominant form of machine learning due, in part, to its ability to automatically engineer complex meta features from data. However, even with deep learning, such features can perform erratically due to the presence of unobserved latent factors. Incorporating more explicit latent feature structure into deep learning can improve model performance by allowing the model to alter its behavior based on these inferred latent features While traditional approaches rely on clustering the original feature space, neural networks often capture such complexity inherently, limiting the benefit of external clusteringClustering observations by their feature importance profile, rather than raw features, offers a principled way to uncover such latent structures as observations grouped by similar importance patterns may share underlying predictive dynamics.In a prior work, Feature Oriented Representation with Clustering and Explanation (FORCE), we have established that this approach leads to measurable improvement in neural network performance. In this article, we present JEDI-net (Joint Embedding with Dynamic Integration Network), a unified neural architecture that periodically computes SHAP values during optimization to identify latent subgroups based on similar patterns of feature importance and embeds these subgroups identities directly into the network, allowing predictions to adapt based on an observation’s underlying predictive structure. This eliminates the need for separate explainers or attention components, allowing the model to learn and integrate feature importance in a more efficient and interpretable way. We evaluate JEDI-net on three benchmark datasets and show that it consistently matches or surpasses the performance of FORCE, while reducing complexity. By embedding explanation directly into the learning loop, JEDI-net advances a more integrated and scalable approach to deep model interpretation and prediction.

<p class="synd-source">Originally published by <a href="https://journals.plos.org/plosone/">PLOS</a>. Read the original at <a href="https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0364667">PLOS</a>.</p>

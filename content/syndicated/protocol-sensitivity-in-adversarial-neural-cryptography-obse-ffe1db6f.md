---
title: "Protocol sensitivity in adversarial neural cryptography: observation rules, ciphertext representation, and independent adversary testing"
date: 2026-12-17T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Computer Science"
topic: technology-ai
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fcomp.2026.2001537"
site: "https://www.frontiersin.org/journals/computer-science/"
teaser: "IntroductionAdversarial neural cryptography (ANC) is commonly evaluated by training Alice, Bob, and Eve jointly and interpreting the resulting adversarial error as a property of the learned system. We investigate the protocol dependence of this interpretation in a 16-bit symmetric ANC …"
draft: false
---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/computer-science/">Frontiers Media</a> &middot; December 17, 2026 &middot; via Frontiers in Computer Science</p>

IntroductionAdversarial neural cryptography (ANC) is commonly evaluated by training Alice, Bob, and Eve jointly and interpreting the resulting adversarial error as a property of the learned system. We investigate the protocol dependence of this interpretation in a 16-bit symmetric ANC baseline.MethodsWe conducted a prospectively logged ReLU replication using five prespecified runs. The first prespecified converged Alice (seed 201) was frozen and evaluated using 10 matched post-hoc adversary restarts on continuous tanh and sign-quantized ciphertext representations. A 2 × 2 depth × width grid on the same frozen Alice was used to investigate finite-horizon evaluator sensitivity.ResultsFour of the five prespecified runs met the Bob convergence criterion, with co-trained Eve errors of 6.798–7.037 wrong bits (mean: 6.931). The independent post-hoc adversary produced 0.347 ± 0.224 wrong bits on the continuous tanh output versus 7.379 ± 0.042 after sign quantization to {−1,+1}. The matched mean representation gap was 7.032 bits (95% confidence interval [6.863, 7.201]; paired Wilcoxon p = 0.00195). This prospectively logged result independently reproduces the large representation dependence observed in the archived SEED = 24 analysis. The architecture grid further demonstrates finite-horizon evaluator sensitivity when depth or width is varied while the other factor is held fixed.DiscussionSuccessful attacks on continuous amplitudes should not automatically be interpreted as breaks of the evaluated binary channel. Conversely, near-chance performance after quantization is not a cryptographic security proof. Archived observation-time evidence is retained only as an illustrative historical example. ANC security-related claims should specify the representation exposed to the attacker, attack model and budget, observation rule, implementation provenance, and reproducibility status of the evaluated evidence.

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/computer-science/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fcomp.2026.2001537">Frontiers Media</a>.</p>

---
title: "Reduced-precision stochastic simulation for mathematical biology"
date: 2026-12-17T14:00:00+00:00
publisher: "PLOS"
feed: "PLOS Computational Biology"
topic: nbic
class: "FULL TEXT"
original_url: "https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014286"
site: "https://journals.plos.org/ploscompbiol/"
teaser: "by Tom Kimpson, Mark B. Flegg, Jennifer A. Flegg The stochastic simulation algorithm (SSA) is widely used to perform exact forward simulation of discrete stochastic processes in biology. However, its cost, driven by sequential event-by-event sampling across large ensembles, remains a computational …"
draft: false
---
<p class="synd-byline">From <a href="https://journals.plos.org/ploscompbiol/">PLOS</a> &middot; December 17, 2026 &middot; via PLOS Computational Biology</p>

<p>by Tom Kimpson, Mark B. Flegg, Jennifer A. Flegg</p>

The stochastic simulation algorithm (SSA) is widely used to perform exact forward simulation of discrete stochastic processes in biology. However, its cost, driven by sequential event-by-event sampling across large ensembles, remains a computational barrier. We investigate whether reduced-precision floating-point arithmetic can be used in the SSA without degrading statistical fidelity, drawing on the success of reduced-precision methods in weather and climate modelling. We evaluate two strategies across five canonical models (birth–death, Schlögl, Telegraph, dimerisation, repressilator): (i) mixed precision, computing propensities in 16-bit while accumulating the propensity summation and simulation clock in 32- and 64-bit; and (ii) uniform precision, performing all arithmetic in 16-bit. Mixed precision with either IEEE half precision (fp16) or bfloat16 reproduced the ensemble statistics of the 64-bit reference for four of the five models. For the bistable Schlögl model, fp16 overflowed until the model was rescaled, and both 16-bit formats shifted the occupancy of the two wells, which we trace to parameter-representation error where large propensities nearly cancel. Under uniform precision, round-to-nearest failed for almost every model, in most cases because the 16-bit simulation clock stalls. Stochastic rounding (SR) removed most of these failures: fp16 plus SR passed Kolmogorov–Smirnov tests for every model once the Schlögl model was rescaled, whereas bfloat16 plus SR failed for the oscillatory repressilator. Compensating only the clock with Kahan summation was equally effective for fp16, without any randomness. We identify the floating-point mechanism behind most of these failures. On a CPU with scalar code, reduced precision was at best cost-neutral (fp16 ran at 0.9–1.3 times the speed of 64-bit arithmetic), while emulated bfloat16 and software SR were up to 4.5 times slower. Reduced precision is complementary to algorithmic acceleration such as tau-leaping and multilevel Monte Carlo; whether it yields speedups will depend on vectorised or GPU implementations and on hardware support for 16-bit arithmetic and stochastic rounding.

<p class="synd-source">Originally published by <a href="https://journals.plos.org/ploscompbiol/">PLOS</a>. Read the original at <a href="https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014286">PLOS</a>.</p>

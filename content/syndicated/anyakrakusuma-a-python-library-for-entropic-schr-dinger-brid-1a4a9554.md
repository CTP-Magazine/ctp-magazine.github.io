---
title: "anyakrakusuma: a Python library for entropic Schrödinger bridges on idealized geometries"
date: 2026-12-14T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Computer Science"
topic: technology-ai
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fcomp.2026.1966270"
site: "https://www.frontiersin.org/journals/computer-science/"
teaser: "We present anyakrakusuma, a Python library that solves the discrete static Schrödinger bridge problem via a log-domain Sinkhorn–Knopp iteration and reconstructs the entropic interpolation between two empirical point clouds, together with a diagnostic pipeline that combines information-theoretic and …"
draft: false
---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/computer-science/">Frontiers Media</a> &middot; December 14, 2026 &middot; via Frontiers in Computer Science</p>

We present anyakrakusuma, a Python library that solves the discrete static Schrödinger bridge problem via a log-domain Sinkhorn–Knopp iteration and reconstructs the entropic interpolation between two empirical point clouds, together with a diagnostic pipeline that combines information-theoretic and geometric descriptors. The library is exercised on four idealized planar cases spanning a circle-to-circle dilation, a spiral-to-mixture fragmentation, a rigid reorientation of two moons, and a Lissajous-to-trefoil deformation. The log-domain formulation is necessary rather than merely convenient at the parameters studied, where the cost-to-regularization ratio reaches four hundred and fifty, and the Gibbs kernel underflows double precision across most of its range: the iteration reaches a marginal residual of 10−9 and unit marginal fidelity in every case, with geometric residual decay over approximately eight decades at per-iteration contraction factors between 0.966 and 0.976. These are local rates attained near the fixed point and lie many orders of magnitude below the worst-case Hilbert-metric bound. The circle-to-circle case converges in a single sweep because its equispaced angular sampling renders the cost matrix circulant. The covariance analysis recovers the imposed ninety-degree reorientation of the two-moons case to within 0.07°, roughly forty times smaller than the estimator's uncertainty. The analysis also delimits what the diagnostics cannot support: the differential entropy is well-defined only on the open interpolation interval, and the endpoint estimates of the two noiseless cases measure curve length rather than entropy. The software, configurations, and diagnostic scripts are released openly so that the results can be reproduced and extended.

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/computer-science/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fcomp.2026.1966270">Frontiers Media</a>.</p>

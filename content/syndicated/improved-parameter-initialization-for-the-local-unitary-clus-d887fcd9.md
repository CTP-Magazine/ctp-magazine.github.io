---
title: "Improved parameter initialization for the (local) unitary cluster Jastrow ansatz"
date: 2026-11-19T11:21:09+00:00
publisher: "Quantum (journal)"
feed: "Quantum"
topic: physics
class: "FULL TEXT"
original_url: "https://quantum-journal.org/papers/q-2026-11-19-2278/"
site: "https://quantum-journal.org/"
teaser: "Quantum 10, 2278 (2026). https://doi.org/10.22331/q-2026-11-19-2278 The unitary cluster Jastrow (UCJ) ansatz and its variant known as local UCJ (LUCJ) are promising choices for variational quantum algorithms for chemistry due to their combination of physical motivation and hardware efficiency. The …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/improved-parameter-initialization-for-the-local-unitary-clus-d887fcd9/quantum-image.jpg"
image_credit: "Quantum (journal)"
image_license: "Source image"
image_source_url: "https://quantum-journal.org/papers/q-2026-11-19-2278/"
image_source_label: "Quantum (journal)"

---
<p class="synd-byline">From <a href="https://quantum-journal.org/">Quantum (journal)</a> &middot; November 19, 2026 &middot; via Quantum</p>

<p>Quantum 10, 2278 (2026).</p><a href="https://doi.org/10.22331/q-2026-11-19-2278">https://doi.org/10.22331/q-2026-11-19-2278</a><p class="abstract">The unitary cluster Jastrow (UCJ) ansatz and its variant known as local UCJ (LUCJ) are promising choices for variational quantum algorithms for chemistry due to their combination of physical motivation and hardware efficiency. The parameters of these ansatzes can be initialized from the output of a coupled cluster, singles and doubles (CCSD) calculation performed on a classical computer. However, truncating the number of repetitions of the ansatz, as well as discarding interactions to accommodate the connectivity constraints of near-term quantum processors, degrade the approximation to CCSD and the resulting energy accuracy. In this work, we propose two methods to improve the parameter initialization. The first method, which is applicable to both expectation value- and sample-based algorithms, uses compressed double factorization of the CCSD amplitudes to improve or recover the CCSD approximation. The second method, which is applicable to sample-based algorithms, uses approximate tensor network simulation to improve the quality of samples produced by the ansatz circuit. Both methods perform classical preprocessing to construct the initial circuit parameters and can be followed by parameter optimization using quantum measurements, although we do not perform such optimization in this work. We validate our methods using exact state vector simulation on systems of up to 52 qubits, as well as experiments on superconducting quantum processors using up to 65 qubits. Our results indicate that our methods can significantly improve the output of both expectation value- and sample-based quantum algorithms.</p>

<p class="synd-source">Originally published by <a href="https://quantum-journal.org/">Quantum (journal)</a>. Read the original at <a href="https://quantum-journal.org/papers/q-2026-11-19-2278/">Quantum (journal)</a>.</p>

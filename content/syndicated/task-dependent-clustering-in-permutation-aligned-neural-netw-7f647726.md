---
title: "Task-dependent clustering in permutation-aligned neural network weights"
date: 2026-10-26T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Cognition"
topic: psychology-neuroscience
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fcogn.2026.1960468"
site: "https://www.frontiersin.org/journals/cognition/"
teaser: "IntroductionAcross biology, physics and computation, complex systems can occupy reproducible regions of state space despite different microscopic histories. Attractor concepts provide one framework for understanding how diverse trajectories may become confined to a limited set of outcomes. Whether …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/task-dependent-clustering-in-permutation-aligned-neural-netw-7f647726/Histology-of-thalamic-neuron.jpg"
image_credit: "Mikael Häggström, M.D. Author info - Reusing images- Conflicts of interest: None Mikael Häggström, M.D.Consent note: Consent from the patient or patient's relatives is regarded as redundant, because of absence of identifiable features (List of HIPAA identifiers) in the media and case information (See also HIPAA case reports guidance)."
image_license: "CC0"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AHistology_of_thalamic_neuron.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/cognition/">Frontiers Media</a> &middot; October 26, 2026 &middot; via Frontiers in Cognition</p>

<p>IntroductionAcross biology, physics and computation, complex systems can occupy reproducible regions of state space despite different microscopic histories. Attractor concepts provide one framework for understanding how diverse trajectories may become confined to a limited set of outcomes. Whether stochastic neural-network training similarly organizes models into reproducible, task-dependent regions is difficult to test because functionally equivalent networks can differ through hidden-unit permutations and rectified linear unit (ReLU) rescalings.MethodsHere, we followed independently initialized shallow networks trained on several image-classification problems and aligned their hidden units before comparing their weights.ResultsNetworks trained on the same dataset developed more similar weight structure than networks trained on different datasets.</p>

<p>During the first few stochastic gradient descent (SGD) updates, accuracy improved sharply while displacement from initialization remained small. These small movements were not structurally neutral: dataset-dependent separation emerged almost immediately in both aligned weights and hidden representations. Changing the prediction rule while holding the input images fixed produced a corresponding task-dependent separation, showing that the organization reflected the learning objective rather than the image distribution alone.</p>

<p>The principal finding persisted after removing ReLU scaling freedom. Git Re-Basin yielded stronger neuronal correspondence than our independently developed Hungarian procedure, although the latter still recovered functionally meaningful alignments.DiscussionTogether, the results show that training can rapidly organize small parameter changes into dataset- and task-dependent clusters. The effectiveness of small early updates also motivates a target-rich landscape hypothesis in which useful solution regions are locally accessible despite non-unique parameterizations.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/cognition/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fcogn.2026.1960468">Frontiers Media</a>.</p>

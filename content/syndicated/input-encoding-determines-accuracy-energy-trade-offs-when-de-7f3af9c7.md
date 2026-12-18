---
title: "Input encoding determines accuracy–energy trade-offs when deploying spiking neural networks to SpiNNaker: a case study on in-car aggression detection"
date: 2026-12-18T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Computational Neuroscience"
topic: nbic
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fncom.2026.2001615"
site: "https://www.frontiersin.org/journals/computational-neuroscience/"
teaser: "Deploying on neuromorphic hardware a spiking neural network (SNN) that was trained in software requires decisions on input encoding, neuron-model mapping and weight scaling, whose effect on accuracy, energy and run time is rarely measured end to end. We study these decisions using in-car aggression …"
draft: false
image: "https://ctp-magazine.github.io/syndicated/images/input-encoding-determines-accuracy-energy-trade-offs-when-de-7f3af9c7/Extracellular-Matrix-gl.jpg"
image_credit: "Wikimedia Commons contributor"
image_license: "CC0"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AExtracellular_Matrix_gl.png"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/computational-neuroscience/">Frontiers Media</a> &middot; December 18, 2026 &middot; via Frontiers in Computational Neuroscience</p>

Deploying on neuromorphic hardware a spiking neural network (SNN) that was trained in software requires decisions on input encoding, neuron-model mapping and weight scaling, whose effect on accuracy, energy and run time is rarely measured end to end. We study these decisions using in-car aggression detection as a case study, with event frames computed from RGB video by frame differencing and a subject-independent four-fold protocol in which the weight scaling and decision rule of each platform are selected on validation recordings, never on test data. A 256–256–2 network trained in snnTorch was evaluated in Nengo (through the Neuromorphic Intermediate Representation, NIR), in PyNN/NEST and on a SpiNNaker board, with the same rate-coded input on every platform. Balanced accuracy was preserved across platforms (0.893 in snnTorch, 0.896 in NEST and 0.882 on SpiNNaker on the same test frames), and with identical configurations SpiNNaker and NEST differed by at most 0.003 in every fold. In Nengo, two neuron-model conventions not captured by NIR had to be matched. Whether accuracy survived deployment depended on reproducing both the input encoding and the neuron dynamics of training: feeding latency-coded input to a network trained on rate-coded input lowered balanced accuracy in NEST from 0.893 to 0.599, whereas a network trained on latency-coded inputs reached 0.901 in NEST and on SpiNNaker when its membrane time constant matched that of training (0.807 in NEST otherwise). With input spikes spread in time, no synaptic events were dropped on the SpiNNaker cores with either encoding. An operation-count model places the hardware network 2.0 × (rate) and 5.0 × (latency) below an equivalent artificial neural network in arithmetic energy, an advantage that disappears above about five input spikes per neuron; on SpiNNaker, the time per inference was dominated by host-side mapping and loading. A simple threshold on the amount of motion in each frame reaches a balanced accuracy of 0.919, so the task does not test whether the network recognizes aggression; the results characterize the deployment pipeline.

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/computational-neuroscience/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fncom.2026.2001615">Frontiers Media</a>.</p>

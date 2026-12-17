---
title: "Beyond CPU Utilization: Using PSI to Diagnose Kubernetes Resource Contention"
date: 2026-12-01T18:00:00+00:00
publisher: "Kubernetes Blog"
feed: "Kubernetes Blog"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://kubernetes.io/blog/2026/12/01/using-psi-to-diagnose-kubernetes-resource-contention/"
site: "https://kubernetes.io/"
teaser: "I work on latency-sensitive AI inference services, where understanding why requests slow down matters. CPU utilization is one of the first things I check when investigating performance issues. But it doesn't tell me whether workloads are waiting for CPU time. That distinction made me interested in …"
draft: false
---
<p class="synd-byline">From <a href="https://kubernetes.io/">Kubernetes Blog</a> &middot; December 1, 2026 &middot; via Kubernetes Blog</p>

<p>I work on latency-sensitive AI inference services, where understanding why requests slow down matters. CPU utilization is one of the first things I check when investigating performance issues. But it doesn&#x27;t tell me whether workloads are waiting for CPU time.</p>

<p>That distinction made me interested in Linux Pressure Stall Information (PSI). A node can be fully utilized with two tasks running on two CPUs, or with six tasks competing for those same CPUs. CPU utilization looks similar in both cases, but the amount of waiting can be very different.</p>

<p>PSI measures that waiting. Kubernetes exposes PSI through the kubelet, and the metrics are <a href="https://kubernetes.io/blog/2026/05/12/kubernetes-v1-36-psi-metrics-ga/" target="_blank" rel="noopener">stable from Kubernetes v1.36</a>.</p>

<p>I wanted to see the difference for myself, so I ran the same workload in two configurations on a Kubernetes node restricted to two CPUs. In both runs, kubectl top showed the node using 2001m of CPU, meaning both CPUs were fully busy. But CPU pressure was 0.33% in the first run and 99.63% in the second.</p>

<p>What CPU pressure means<a href="#what-cpu-pressure-means" target="_blank" rel="noopener"></a></p>

<p class="synd-source">Originally published by <a href="https://kubernetes.io/">Kubernetes Blog</a>. Read the full story at <a href="https://kubernetes.io/blog/2026/12/01/using-psi-to-diagnose-kubernetes-resource-contention/">Kubernetes Blog</a>.</p>

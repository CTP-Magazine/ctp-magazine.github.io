---
title: "Kueue Now Works with Karpenter: Capacity-Aware Admission with CapacityBuffers"
date: 2026-12-08T18:00:00+00:00
publisher: "Kubernetes Blog"
feed: "Kubernetes Blog"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://kubernetes.io/blog/2026/12/08/kueue-karpenter-capacitybuffers/"
site: "https://kubernetes.io/"
teaser: "Many teams run batch and AI/ML workloads on clusters that grow and shrink with demand. 2516 decides when those workloads can start, and an autoscaler such as 2517 adds the nodes they need. Until now, Kueue could admit a job before Karpenter had the nodes for it, because Kueue had no way to ask …"
draft: false
---
<p class="synd-byline">From <a href="https://kubernetes.io/">Kubernetes Blog</a> &middot; December 8, 2026 &middot; via Kubernetes Blog</p>

<p>Many teams run batch and AI/ML workloads on clusters that grow and shrink with demand. <a href="https://kueue.sigs.k8s.io/" target="_blank" rel="noopener">Kueue</a> decides when those workloads can start, and an autoscaler such as <a href="https://karpenter.sh/" target="_blank" rel="noopener">Karpenter</a> adds the nodes they need. Until now, Kueue could admit a job before Karpenter had the nodes for it, because Kueue had no way to ask Karpenter for capacity and wait until it was ready.</p>

<p>Kueue v0.21 adds a <a href="https://kueue.sigs.k8s.io/docs/concepts/admission_check/capacity_buffer/" target="_blank" rel="noopener">CapacityBuffer admission check</a>, an alpha feature that closes this gap. Kueue now asks the autoscaler for capacity through the <a href="https://github.com/kubernetes/autoscaler/tree/master/cluster-autoscaler/apis/capacitybuffer" target="_blank" rel="noopener">CapacityBuffer</a> API, which Karpenter supports, and admits a workload only after Karpenter reports that it has room for it.</p>

<p>Quota is not capacity<a href="#quota-is-not-capacity" target="_blank" rel="noopener"></a></p>

<p>Kueue admits a workload when its ClusterQueue has enough quota for it. Quota is a budget: it says how much CPU, GPUs, or other resources a team may use, not how many nodes exist right now. On a cluster that scales with demand, the nodes for that quota may not exist yet. For example, a team can have quota for 16 GPUs while the cluster has no GPU nodes at all, because they are only added when needed.</p>

<p class="synd-source">Originally published by <a href="https://kubernetes.io/">Kubernetes Blog</a>. Read the full story at <a href="https://kubernetes.io/blog/2026/12/08/kueue-karpenter-capacitybuffers/">Kubernetes Blog</a>.</p>

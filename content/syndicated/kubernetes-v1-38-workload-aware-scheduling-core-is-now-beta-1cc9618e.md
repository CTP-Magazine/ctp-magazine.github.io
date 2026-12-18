---
title: "Kubernetes v1.38: Workload-Aware Scheduling Core Is Now Beta"
date: 2026-12-17T18:30:00+00:00
publisher: "Kubernetes Blog"
feed: "Kubernetes Blog"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://kubernetes.io/blog/2026/12/17/kubernetes-v1-38-workload-aware-scheduling/"
site: "https://kubernetes.io/"
teaser: "AI/ML training, batch processing and other distributed workloads need the scheduler to treat a group of Pods as one unit: place all of it or none of it, keep it close together on the network, and preempt it as a whole rather than Pod by Pod. Since Kubernetes v1.35, the Workload-Aware Scheduling …"
draft: false
---
<p class="synd-byline">From <a href="https://kubernetes.io/">Kubernetes Blog</a> &middot; December 17, 2026 &middot; via Kubernetes Blog</p>

<p>AI/ML training, batch processing and other distributed workloads need the scheduler to treat a group of Pods as one unit: place all of it or none of it, keep it close together on the network, and preempt it as a whole rather than Pod by Pod. Since Kubernetes v1.35, the Workload-Aware Scheduling (WAS) effort has been building these capabilities into kube-scheduler, one release at a time.</p>

<p>In Kubernetes v1.38, topology-aware scheduling and the CompositePodGroup API graduate to Beta. They join gang scheduling and workload-aware preemption, which got there in v1.37, so for the first time the entire WAS core is in Beta. Workload controllers get a common language for these features, too: the building blocks they embed in their own APIs graduate alongside the core, so gang scheduling or a topology constraint looks the same on a Job, a Deployment, or any other workload whose controller adopts them. The Job integration built on them is Beta, and the Deployment integration debuts in Alpha.</p>

<p class="synd-source">Originally published by <a href="https://kubernetes.io/">Kubernetes Blog</a>. Read the full story at <a href="https://kubernetes.io/blog/2026/12/17/kubernetes-v1-38-workload-aware-scheduling/">Kubernetes Blog</a>.</p>

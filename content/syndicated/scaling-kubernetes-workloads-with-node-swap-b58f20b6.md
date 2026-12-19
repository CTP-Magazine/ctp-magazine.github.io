---
title: "Scaling Kubernetes Workloads with Node Swap"
date: 2026-10-05T18:00:00+00:00
publisher: "Kubernetes Blog"
feed: "Kubernetes Blog"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://kubernetes.io/blog/2026/10/05/scaling-kubernetes-workloads-with-node-swap/"
site: "https://kubernetes.io/"
teaser: "Memory is often the first hard limit a Kubernetes cluster hits. Nodes run out of RAM long before they run out of CPU, and the new wave of agentic AI workloads makes this worse. These workloads demand large memory footprints to start up and run untrusted code, then sit idle waiting for the next …"
draft: false
---
<p class="synd-byline">From <a href="https://kubernetes.io/">Kubernetes Blog</a> &middot; October 5, 2026 &middot; via Kubernetes Blog</p>

<p>Memory is often the first hard limit a Kubernetes cluster hits. Nodes run out of RAM long before they run out of CPU, and the new wave of agentic AI workloads makes this worse. These workloads demand large memory footprints to start up and run untrusted code, then sit idle waiting for the next prompt.</p>

<p>That idle but resident memory is expensive, and it caps how many pods a node can hold. This is where swap helps. Kubernetes support for running nodes with swap enabled reached General Availability in v1.34, and by backing that swap with fast NVMe solid state drives (SSDs), a node can page out dormant memory and pack in far more pods. This post explains how we benchmarked that approach across three workloads, including CI/CD kernel builds, sandboxed headless browsers, and isolated Python runtimes; we found density gains of up to 3×, often with little or no latency cost.</p>

<p>The node density problem<a href="#the-node-density-problem" target="_blank" rel="noopener"></a></p>

<p>The Kubernetes ecosystem has reached a fundamental physical resource constraint: the strict limits of hardware memory versus the growing demand for dynamic, bursty workloads in the new agentic era.</p>

<p class="synd-source">Originally published by <a href="https://kubernetes.io/">Kubernetes Blog</a>. Read the full story at <a href="https://kubernetes.io/blog/2026/10/05/scaling-kubernetes-workloads-with-node-swap/">Kubernetes Blog</a>.</p>

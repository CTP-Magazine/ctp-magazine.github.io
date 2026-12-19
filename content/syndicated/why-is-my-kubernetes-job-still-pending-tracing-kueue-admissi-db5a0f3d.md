---
title: "Why Is My Kubernetes Job Still Pending? Tracing Kueue Admission with Headlamp"
date: 2026-10-14T18:35:00+00:00
publisher: "Kubernetes Blog"
feed: "Kubernetes Blog"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://kubernetes.io/blog/2026/10/14/tracing-kueue-admission-with-headlamp/"
site: "https://kubernetes.io/"
teaser: "You submit a 1311 and wait for its Pods to appear. A minute passes. Then another. The Job is still suspended, there are no application logs, and there may not even be a Pod to inspect. In a cluster managed by 1312, this can be completely normal. Kueue may still be deciding whether the Job can …"
draft: false
---
<p class="synd-byline">From <a href="https://kubernetes.io/">Kubernetes Blog</a> &middot; October 14, 2026 &middot; via Kubernetes Blog</p>

<p>You submit a <a href="https://kubernetes.io/docs/concepts/workloads/controllers/job/" target="_blank" rel="noopener">Kubernetes Job</a> and wait for its Pods to appear. A minute passes. Then another. The Job is still suspended, there are no application logs, and there may not even be a Pod to inspect.</p>

<p>In a cluster managed by <a href="https://kueue.sigs.k8s.io/" target="_blank" rel="noopener">Kueue</a>, this can be completely normal. Kueue may still be deciding whether the Job can use the requested resources. The useful question is not only &quot;Why is the Pod pending?&quot; It is first &quot;Has Kueue admitted the Workload?&quot;</p>

<p>The <a href="https://github.com/headlamp-k8s/plugins/tree/main/kueue" target="_blank" rel="noopener">Kueue plugin for Headlamp</a> brings that investigation into the Headlamp UI. Instead of reconstructing the admission path from several commands and large YAML objects, you can begin with the Workload, read its condition message, and follow links through the LocalQueue, ClusterQueue, ResourceFlavor, and Cohort.</p>

<p>This article follows that Headlamp-first path. The command line appears only in a short optional section for reproducing the example.</p>

<p>Before you begin<a href="#before-you-begin" target="_blank" rel="noopener"></a></p>

<p>You need a Kubernetes cluster with <a href="https://kueue.sigs.k8s.io/docs/installation/" target="_blank" rel="noopener">Kueue installed</a>, a <a href="https://headlamp.dev/docs/latest/installation/" target="_blank" rel="noopener">Headlamp installation</a>, and the <a href="https://github.com/headlamp-k8s/plugins/tree/main/kueue/0.1.0-alpha" target="_blank" rel="noopener">0.1.0-alpha Kueue plugin</a>. Your Kubernetes identity must be allowed to read the Kueue resources used in this article.</p>

<p class="synd-source">Originally published by <a href="https://kubernetes.io/">Kubernetes Blog</a>. Read the full story at <a href="https://kubernetes.io/blog/2026/10/14/tracing-kueue-admission-with-headlamp/">Kubernetes Blog</a>.</p>

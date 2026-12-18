---
title: "Announcing the Workload Conformance Working Group"
date: 2026-10-27T04:30:00+00:00
publisher: "Kubernetes Blog"
feed: "Kubernetes Blog"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://kubernetes.io/blog/2026/10/27/announcing-workload-conformance-wg/"
site: "https://kubernetes.io/"
teaser: "We are excited to announce that the Kubernetes community now has a 1798. The working group is writing a shared standard for how 1799 behave at runtime on Kubernetes. To get it right, we need input from the people who build those workloads and from the people who run the clusters they're …"
draft: false
---
<p class="synd-byline">From <a href="https://kubernetes.io/">Kubernetes Blog</a> &middot; October 27, 2026 &middot; via Kubernetes Blog</p>

<p>We are excited to announce that the Kubernetes community now has a <a href="https://www.kubernetes.dev/community/community-groups/wg/workload-conformance/" target="_blank" rel="noopener">Workload Conformance Working Group</a>. The working group is writing a shared standard for how <a href="https://kubernetes.io/docs/concepts/workloads/" target="_blank" rel="noopener">workloads</a> behave at runtime on Kubernetes. To get it right, we need input from the people who build those workloads and from the people who run the clusters they&#x27;re deployed on.</p>

<p>Why workloads need a shared standard<a href="#why-workloads-need-a-shared-standard" target="_blank" rel="noopener"></a></p>

<p><a href="https://www.cncf.io/training/certification/software-conformance/" target="_blank" rel="noopener">Certified Kubernetes</a> tests the cluster, and <a href="https://github.com/cncf/k8s-ai-conformance" target="_blank" rel="noopener">Kubernetes AI Conformance</a> tests whether a cluster can run AI and ML workloads. Nothing comparable exists for the workloads themselves, so cluster operators still check each application by hand before routine maintenance or a Kubernetes upgrade.</p>

<p>The problems they find are familiar. A routine <a href="https://kubernetes.io/docs/tasks/administer-cluster/safely-drain-node/" target="_blank" rel="noopener">node drain</a> is often how you discover that an application can&#x27;t tolerate disruption. An upgrade can break an application that still depends on a <a href="https://kubernetes.io/docs/reference/using-api/deprecation-guide/" target="_blank" rel="noopener">removed API version</a>. Others show up in day-to-day operation: workloads that ask for privileges they don&#x27;t need, or reserve resources they never use.</p>

<p>Kubernetes already documents much of this, including <a href="https://kubernetes.io/docs/concepts/security/" target="_blank" rel="noopener">security</a> and <a href="https://kubernetes.io/docs/concepts/workloads/pods/disruptions/" target="_blank" rel="noopener">handling disruptions</a>. Even so, every cluster operator ends up repeating the same assessment, and application maintainers get the same questions from each environment they support. A common specification with repeatable tests would give both groups the same baseline to start from.</p>

<p class="synd-source">Originally published by <a href="https://kubernetes.io/">Kubernetes Blog</a>. Read the full story at <a href="https://kubernetes.io/blog/2026/10/27/announcing-workload-conformance-wg/">Kubernetes Blog</a>.</p>

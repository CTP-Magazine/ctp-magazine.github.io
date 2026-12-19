---
title: "The Shift to cgroup v2 in Kubernetes: What You Need to Know"
date: 2026-10-06T18:00:00+00:00
publisher: "Kubernetes Blog"
feed: "Kubernetes Blog"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://kubernetes.io/blog/2026/10/06/kubernetes-cgroups-v2-shift/"
site: "https://kubernetes.io/"
teaser: "In Linux, cgroups (control groups) are a kernel feature used for managing system resources. Kubernetes uses cgroups to allocate resources like CPU and memory to containers, ensuring that applications run smoothly without interfering with each other. With the release of Kubernetes v1.31, support for …"
draft: false
---
<p class="synd-byline">From <a href="https://kubernetes.io/">Kubernetes Blog</a> &middot; October 6, 2026 &middot; via Kubernetes Blog</p>

<p>In Linux, cgroups (control groups) are a kernel feature used for managing system resources. Kubernetes uses cgroups to allocate resources like CPU and memory to containers, ensuring that applications run smoothly without interfering with each other. With the release of Kubernetes v1.31, support for v1 cgroup management moved into <a href="https://kubernetes.io/blog/2024/08/14/kubernetes-1-31-moving-cgroup-v1-support-maintenance-mode/" target="_blank" rel="noopener">maintenance mode</a>. Support for v2 cgroup management has been stable since Kubernetes v1.25.</p>

<p>Compared with cgroup v1, cgroup v2 provides a single unified hierarchy, a more consistent interface, and a stronger foundation for resource isolation and modern resource-management features.</p>

<p>Deprecation of cgroup v1<a href="#deprecation-of-cgroup-v1" target="_blank" rel="noopener"></a></p>

<p>Kubernetes has <a href="https://kubernetes.io/docs/concepts/architecture/cgroups/#deprecation-of-cgroup-v1" target="_blank" rel="noopener">deprecated cgroup v1</a>. Starting with Kubernetes v1.35, failCgroupV1 defaults to true, so the kubelet does not start on a cgroup v1 node by default. Administrators can temporarily set failCgroupV1: false in the <a href="https://kubernetes.io/docs/tasks/administer-cluster/kubelet-config-file/" target="_blank" rel="noopener">kubelet configuration file</a>, but removal will follow the <a href="https://kubernetes.io/docs/reference/using-api/deprecation-policy/" target="_blank" rel="noopener">Kubernetes deprecation policy</a>. Further removal work is tracked in <a href="https://www.kubernetes.dev/resources/keps/5573" target="_blank" rel="noopener">KEP-5573: Remove cgroup v1 support</a>.</p>

<p class="synd-source">Originally published by <a href="https://kubernetes.io/">Kubernetes Blog</a>. Read the full story at <a href="https://kubernetes.io/blog/2026/10/06/kubernetes-cgroups-v2-shift/">Kubernetes Blog</a>.</p>

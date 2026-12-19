---
title: "Kubernetes v1.37: Tracking When a PersistentVolumeClaim Was Last Used (Beta)"
date: 2026-09-21T18:30:00+00:00
publisher: "Kubernetes Blog"
feed: "Kubernetes Blog"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://kubernetes.io/blog/2026/09/21/kubernetes-v1-37-pvc-last-used-time/"
site: "https://kubernetes.io/"
teaser: "Kubernetes v1.37 promotes the PersistentVolumeClaimUnusedSinceTime feature gate to Beta (enabled by default). With this feature, the PersistentVolumeClaim (PVC) protection controller adds an Unused condition to each PVC, telling you whether any running pod currently references it — no custom …"
draft: false
---
<p class="synd-byline">From <a href="https://kubernetes.io/">Kubernetes Blog</a> &middot; September 21, 2026 &middot; via Kubernetes Blog</p>

<p>Kubernetes v1.37 promotes the PersistentVolumeClaimUnusedSinceTime feature gate to Beta (enabled by default). With this feature, the PersistentVolumeClaim (PVC) protection controller adds an Unused condition to each PVC, telling you whether any running pod currently references it — no custom tooling or cross-referencing required.</p>

<p>For the API definition of PVC conditions, see the <a href="https://kubernetes.io/docs/reference/kubernetes-api/core/persistent-volume-claim-v1/#PersistentVolumeClaimCondition" target="_blank" rel="noopener">PersistentVolumeClaim API reference</a>. Read on to learn how the Unused condition works and how to use it.</p>

<p>Why track PVC usage?<a href="#why-track-pvc-usage" target="_blank" rel="noopener"></a></p>

<p>In large-scale Kubernetes clusters, it is common for users to create PVCs and then delete the associated pods without cleaning up the storage, because Kubernetes does not automatically delete PVCs when their pods are removed (to protect against accidental data loss). Over time, these orphaned PVCs may accumulate, silently consuming storage capacity and driving up cloud costs.</p>

<p>Before Kubernetes v1.37, it was easy to identify an unused PersistentVolume, but much harder to determine whether a PVC was still being used. Doing so required cross-referencing pods, PersistentVolumes, and PVCs over a potentially large window of time. Administrators often resorted to custom monitoring pipelines or scripts to answer a seemingly simple question: &quot;Is anything actually using this volume?&quot;</p>

<p class="synd-source">Originally published by <a href="https://kubernetes.io/">Kubernetes Blog</a>. Read the full story at <a href="https://kubernetes.io/blog/2026/09/21/kubernetes-v1-37-pvc-last-used-time/">Kubernetes Blog</a>.</p>

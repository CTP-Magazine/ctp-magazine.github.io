---
title: "Kubernetes v1.38: A Better Way to Configure File Owner of Volume Files"
date: 2026-12-18T18:30:00+00:00
publisher: "Kubernetes Blog"
feed: "Kubernetes Blog"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://kubernetes.io/blog/2026/12/18/kubernetes-v1-38-atomic-write-volume-user-fields-beta/"
site: "https://kubernetes.io/"
teaser: "With the recent release Kubernetes v1.38, file user ownership (UID) fields for configMap, secret, downwardAPI and projected volumes were promoted to beta. This feature is enabled by default via the AtomicWriteVolumeUserFields feature gate. The problem1303 Many popular software requires strict …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/kubernetes-v1-38-a-better-way-to-configure-file-owner-of-vol-59d6a3b9/Code-on-computer-monitor-Unsplash-.jpg"
image_credit: "Markus Spiske markusspiske"
image_license: "CC0"
image_source_url: "https://commons.wikimedia.org/wiki/File%3ACode_on_computer_monitor_%28Unsplash%29.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://kubernetes.io/">Kubernetes Blog</a> &middot; December 18, 2026 &middot; via Kubernetes Blog</p>

<p>With the recent release Kubernetes v1.38, file user ownership (UID) fields for configMap, secret, downwardAPI and projected volumes were promoted to beta.</p>

<p>This feature is enabled by default via the AtomicWriteVolumeUserFields feature gate.</p>

<p>The problem<a href="#the-problem" target="_blank" rel="noopener"></a></p>

<p>Many popular software requires strict file ownerships, such as MongoDB replica set <a href="https://www.mongodb.com/docs/manual/tutorial/enforce-keyfile-access-control-in-existing-replica-set/#enforce-keyfile-access-control-on-existing-replica-set" target="_blank" rel="noopener">key files</a> and SSHD <a href="https://man.openbsd.org/sshd_config#HostKey" target="_blank" rel="noopener">host keys</a>. The existing implementation creates files owned by root and therefore not satisfying such ownership requirements. A known workaround involves running initContainers as root to perform chown.</p>

<p>However, this workaround is not feasible in clusters that enforce Pods to meet the <a href="https://kubernetes.io/docs/concepts/security/pod-security-standards/#restricted" target="_blank" rel="noopener">restricted</a> Pod Security Standard. Requiring that Pods meet the restricted standard means that all of their containers, even init containers and sidecars, must run as non-root and drop all capabilities, therefore rendering the workaround impossible.</p>

<p>Even in less hardened clusters, this init containers workaround still adds unnecessary friction and maintenance overhead.</p>

<p>How it works<a href="#how-it-works" target="_blank" rel="noopener"></a></p>

<p>When defaultUser is specified at the volume level, it sets the owner UID for all its data files at creation time. At the item level, the user field controls owner UID of an individual file and takes precedence over defaultUser.</p>

<p class="synd-source">Originally published by <a href="https://kubernetes.io/">Kubernetes Blog</a>. Read the full story at <a href="https://kubernetes.io/blog/2026/12/18/kubernetes-v1-38-atomic-write-volume-user-fields-beta/">Kubernetes Blog</a>.</p>

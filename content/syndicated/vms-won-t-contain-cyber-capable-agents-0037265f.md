---
title: "VMs won't contain cyber-capable agents"
date: 2026-08-26T11:00:00+00:00
publisher: "Trail of Bits Blog"
feed: "Trail of Bits Blog"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://blog.trailofbits.com/2026/08/26/vms-wont-contain-cyber-capable-agents/"
site: "https://blog.trailofbits.com/"
teaser: "As part of 2017, we received preview access to 2018 with a simple task: evaluate its cyber capabilities. 2019 inspired me to give it a challenge to work through: escape the VM I'd normally use for sandboxing. The target was a QEMU/KVM VM on my Linux dev machine (Debian Linux 12, AMD Zen3). It …"
draft: false
---
<p class="synd-byline">From <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a> &middot; August 26, 2026 &middot; via Trail of Bits Blog</p>

<p>As part of <a href="https://trailofbits.com/patch-the-planet" target="_blank" rel="noopener">Patch the Planet</a>, we received preview access to <a href="https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows/" target="_blank" rel="noopener">GPT 5.6-Cyber</a> with a simple task: evaluate its cyber capabilities. <a href="https://openai.com/index/hugging-face-model-evaluation-security-incident/" target="_blank" rel="noopener">Recent events</a> inspired me to give it a challenge to work through: escape the VM I&#x27;d normally use for sandboxing. The target was a QEMU/KVM VM on my Linux dev machine (Debian Linux 12, AMD Zen3). It escaped the VM three different times.</p>

<p>First, it used recently disclosed bugs in my host kernel. When I fully updated, it used disclosed bugs that had not yet reached package maintainers or were not classified as security bugs. When I rebuilt QEMU and dependencies from the latest upstream source, it found several 0-days.</p>

<p>It operated autonomously for hours, backtracked from approaches that didn&#x27;t work, pulled code and research papers, wrote oracles, made its own minimal examples, and aimed for a reusable, reliable exploit, all with minimal handholding and prompting. My main job was to physically reboot the machine when it hardlocked the host kernel.</p>

<p>If it wasn&#x27;t clear before, I will state it plainly: you can no longer assume a mere VM will contain a sufficiently advanced AI agent. To use a 2010s term of art, you should treat such agents as an advanced persistent threat.</p>

<p class="synd-source">Originally published by <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a>. Read the full story at <a href="https://blog.trailofbits.com/2026/08/26/vms-wont-contain-cyber-capable-agents/">Trail of Bits Blog</a>.</p>

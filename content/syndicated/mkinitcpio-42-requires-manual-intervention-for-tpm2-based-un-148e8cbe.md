---
title: "Mkinitcpio >=42 requires manual intervention for TPM2-based unlocking of LUKS devices"
date: 2026-09-22T09:09:27+00:00
publisher: "Arch Linux"
feed: "Arch Linux"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://archlinux.org/news/mkinitcpio-42-requires-manual-intervention-for-tpm2-based-unlocking-of-luks-devices/"
site: "https://archlinux.org/"
teaser: "Starting with package version 42-1, the mkinitcpio systemd hook now includes systemd-pcrosseparator.service (as intended by systemd v261 ). This affects the measurements of PCR values 0-7, 9 and 12-14. If you configured the systemd hook and unlock LUKS partitions, that depend on these values, …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/mkinitcpio-42-requires-manual-intervention-for-tpm2-based-un-148e8cbe/Strinova-prohibited-software-and-hardware.jpg"
image_credit: "iDreamSky"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AStrinova_prohibited_software_and_hardware.png"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://archlinux.org/">Arch Linux</a> &middot; September 22, 2026 &middot; via Arch Linux</p>

<p>Starting with package version 42-1, the mkinitcpio systemd hook now includes <a href="https://systemd-pcrosseparator.se" target="_blank" rel="noopener">systemd-pcrosseparator.se</a>rvice (as intended by systemd v261 ). This affects the measurements of PCR values 0-7, 9 and 12-14. If you configured the systemd hook and unlock LUKS partitions, that depend on these values, you need to re-enroll the TPM2 in use.</p>

<p>For guidance, please refer to systemd-cryptenroll(1), or the ArchWiki article on systemd-cryptenroll, when using pinned values. Refer to systemd-pcrlock(8), when relying on custom policies and a disabled <a href="https://systemd-pcrlock-make-policy.se" target="_blank" rel="noopener">systemd-pcrlock-make-policy.se</a>rvice.</p>

<p class="synd-source">Originally published by <a href="https://archlinux.org/">Arch Linux</a>. Read the full story at <a href="https://archlinux.org/news/mkinitcpio-42-requires-manual-intervention-for-tpm2-based-unlocking-of-luks-devices/">Arch Linux</a>.</p>

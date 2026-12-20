---
title: "Critical VMware vulnerabilities allow code execution on the host"
date: 2026-12-18T19:55:35+00:00
publisher: "CSO Online"
feed: "CSO Online"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://www.csoonline.com/article/4263252/broadcom-issues-advisories-about-four-critical-vmware-vulnerabilities.html"
site: "https://www.csoonline.com/"
teaser: "Broadcom on Thursday published advisories about four critical vulnerabilities in VMware, but the good news is that there are no reports, yet, of active exploitation, and Broadcom has issued patches for three of the four. 1772 featured 13 fixes, including those for three critical issues: 1773, …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/critical-vmware-vulnerabilities-allow-code-execution-on-the-e5973550/4136954-0-05301200-1771981479-VMware-sign.jpg"
image_credit: "CSO Online"
image_license: "Source image"
image_source_url: "https://www.csoonline.com/article/4263252/broadcom-issues-advisories-about-four-critical-vmware-vulnerabilities.html"
image_source_label: "CSO Online"

---
<p class="synd-byline">From <a href="https://www.csoonline.com/">CSO Online</a> &middot; December 18, 2026 &middot; via CSO Online</p>

<p>Broadcom on Thursday published advisories about four critical vulnerabilities in VMware, but the good news is that there are no reports, yet, of active exploitation, and Broadcom has issued patches for three of the four.</p>

<p><a href="https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937" target="_blank" rel="noopener">The first advisory</a> featured 13 fixes, including those for three critical issues:</p>

<p><a href="https://nvd.nist.gov/vuln/detail/cve-2026-149556" target="_blank" rel="noopener">CVE-2026-149556</a>, severity 9.3: VMware ESX, Workstation, and Fusion contain a heap out-of-bounds memory access vulnerability in the SVGA device. A malicious actor with local administrative privileges on a virtual machine with 3D graphics acceleration enabled may exploit this issue to execute code on the host.</p>

<p><a href="https://nvd.nist.gov/vuln/detail/cve-2026-149557" target="_blank" rel="noopener">CVE-2026-149557</a>, severity 9.3: VMware Workstation and Fusion contain a heap-overflow vulnerability in the shared folders feature supporting 9PFS.</p>

<p>&quot;A malicious actor with local administrative privileges on a virtual machine that has shared folders enabled may exploit this issue to execute code on the host. The 9PFS feature is disabled by default.&quot;</p>

<p><a href="https://nvd.nist.gov/vuln/detail/cve-2026-149558" target="_blank" rel="noopener">CVE-2026-149558</a>, severity 9.3: Workstation and Fusion contain an out-of-bounds write vulnerability in the VMXNET3 virtual network adapter that could allow a malicious actor with administrative privileges to execute code on the host.</p>

<p>Of the remaining flaws, eight were rated Important in severity, and the remainder were considered Moderate.</p>

<p class="synd-source">Originally published by <a href="https://www.csoonline.com/">CSO Online</a>. Read the full story at <a href="https://www.csoonline.com/article/4263252/broadcom-issues-advisories-about-four-critical-vmware-vulnerabilities.html">CSO Online</a>.</p>

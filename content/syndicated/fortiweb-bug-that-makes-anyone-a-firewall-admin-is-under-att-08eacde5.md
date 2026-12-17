---
title: "FortiWeb bug that makes anyone a firewall admin is under attack"
date: 2026-12-17T14:20:17+00:00
publisher: "CSO Online"
feed: "CSO Online"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://www.csoonline.com/article/4262564/fortiweb-bug-that-makes-anyone-a-firewall-admin-is-under-attack.html"
site: "https://www.csoonline.com/"
teaser: "Unpatched Fortinet FortiWeb web application firewalls (2992) are under active attack, a week after the vendor supplied fixes for a critical path traversal flaw. Attackers have used the bug to create rogue admin accounts, steal sensitive configuration files and, in at least one observed attack, …"
draft: false
---
<p class="synd-byline">From <a href="https://www.csoonline.com/">CSO Online</a> &middot; December 17, 2026 &middot; via CSO Online</p>

<p>Unpatched Fortinet FortiWeb web application firewalls (<a href="https://www.csoonline.com/article/566615/what-is-a-waf-12-top-web-application-firewalls-compared.html" target="_blank" rel="noopener">WAFs</a>) are under active attack, a week after the vendor supplied fixes for a critical path traversal flaw. Attackers have used the bug to create rogue admin accounts, steal sensitive configuration files and, in at least one observed attack, gain access to applications sitting behind the firewall.</p>

<p>The vulnerability, tracked as <a href="https://nvd.nist.gov/vuln/detail/cve-2026-142383" target="_blank" rel="noopener">CVE-2026-142383</a>, carries a critical CVSS score of 9.8. Fortinet <a href="https://fortiguard.fortinet.com/psirt/FG-IR-26-280" target="_blank" rel="noopener">disclosed</a> the flaw and released patches on December 9, but the subsequent attacks and the level of access they allowed suggest organizations can&#x27;t simply install the latest firmware and call it a day.</p>

<p>&quot;Remove unknown administrators, since upgrading leaves them in place,&quot; warned Lava Security researchers Michael Katchinskiy and Shaul Rachmani, whose FortiWeb honeypot caught one such attack on December 15.</p>

<p>The flaw was first discovered by Fortinet Product Security researcher Gwendal Guegniaud, using Anthropic&#x27;s <a href="https://www.csoonline.com/article/4202920/mythos-takes-its-first-shot-at-post-quantum-cryptography.html" target="_blank" rel="noopener">Claude Mythos</a> AI model.</p>

<p>Administrative access gained without credentials</p>

<p>CVE-2026-142383 is a path traversal vulnerability (CWE-22) in the FortiWeb management GUI. It allows an unauthenticated remote attacker to bypass authentication and execute requests with administrator privileges.</p>

<p class="synd-source">Originally published by <a href="https://www.csoonline.com/">CSO Online</a>. Read the full story at <a href="https://www.csoonline.com/article/4262564/fortiweb-bug-that-makes-anyone-a-firewall-admin-is-under-attack.html">CSO Online</a>.</p>

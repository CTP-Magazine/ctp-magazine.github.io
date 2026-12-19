---
title: "AI-assisted attack poisons German engine software to hit hundreds of orgs"
date: 2026-12-16T00:39:46+00:00
publisher: "CSO Online"
feed: "CSO Online"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://www.csoonline.com/article/4261426/ai-assisted-attack-poisons-german-engine-software-to-hit-hundreds-of-orgs.html"
site: "https://www.csoonline.com/"
teaser: "Diagnostic software for DEUTZ AG industrial engines had its update mechanism hijacked earlier this month to deliver credential-stealing malware to more than 1,000 devices across hundreds of organizations. The attackers likely used an agentic offensive framework (AOF) derived from ARTEX to rapidly …"
draft: false
---
<p class="synd-byline">From <a href="https://www.csoonline.com/">CSO Online</a> &middot; December 16, 2026 &middot; via CSO Online</p>

<p>Diagnostic software for DEUTZ AG industrial engines had its update mechanism hijacked earlier this month to deliver credential-stealing malware to more than 1,000 devices across hundreds of organizations. The attackers likely used an agentic offensive framework (AOF) derived from ARTEX to rapidly adapt their malicious scripts and target a variety of credentials.</p>

<p>The rogue updates for DEUTZ&#x27;s SerDia software were first distributed on Dec. 2 as probes, with the credential-stealing components being delivered in the early hours of Dec. 3 in rapid succession, Microsoft researchers revealed in <a href="https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds" target="_blank" rel="noopener">an analysis</a> this week. MDR company Field Effect <a href="https://fieldeffect.com/blog/credential-stealing-vbs-malware-deutz" target="_blank" rel="noopener">detected the malware on customer endpoints</a> and reported the attack on Dec. 4, but was still investigating the source.</p>

<p>SerDia runs on Windows devices that technicians use to diagnose DEUTZ engines, which power machinery used in construction, agriculture, materials handling, rail, power generation, and defense. The malware&#x27;s collection scripts harvest credentials from various locations, including browsers, the Windows Credential Manager, SSH keys, DEUTZ configuration files, remote-access tools, VPN clients, and development tools. Those credentials could enable lateral movement from a compromised diagnostic laptop to systems on the company&#x27;s network and cloud infrastructure.</p>

<p class="synd-source">Originally published by <a href="https://www.csoonline.com/">CSO Online</a>. Read the full story at <a href="https://www.csoonline.com/article/4261426/ai-assisted-attack-poisons-german-engine-software-to-hit-hundreds-of-orgs.html">CSO Online</a>.</p>

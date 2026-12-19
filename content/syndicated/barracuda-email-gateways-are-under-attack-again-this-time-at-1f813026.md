---
title: "Barracuda email gateways are under attack again; this time, attackers can erase the logs"
date: 2026-12-18T23:49:24+00:00
publisher: "CSO Online"
feed: "CSO Online"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://www.csoonline.com/article/4263329/barracuda-email-gateways-are-under-attack-again-this-time-attackers-can-erase-the-logs.html"
site: "https://www.csoonline.com/"
teaser: "The very gateways meant to protect enterprise email continue to be active targets for threat actors in their own right. Case in point: Cybersecurity company Barracuda has disclosed yet another critical flaw affecting its Email Security Gateway (ESG) appliance. If exploited, it could allow a remote, …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/barracuda-email-gateways-are-under-attack-again-this-time-at-1f813026/4247162-0-30791500-1794372920-shutterstock_530331409.jpg"
image_credit: "CSO Online"
image_license: "Source image"
image_source_url: "https://www.csoonline.com/article/4263329/barracuda-email-gateways-are-under-attack-again-this-time-attackers-can-erase-the-logs.html"
image_source_label: "CSO Online"

---
<p class="synd-byline">From <a href="https://www.csoonline.com/">CSO Online</a> &middot; December 18, 2026 &middot; via CSO Online</p>

<p>The very gateways meant to protect enterprise email continue to be active targets for threat actors in their own right.</p>

<p>Case in point: Cybersecurity company Barracuda has disclosed yet another critical flaw affecting its Email Security Gateway (ESG) appliance.</p>

<p>If exploited, it could allow a remote, unauthenticated attacker to execute commands on the appliance and gain root access, install persistent malicious files, and delete log entries. <a href="https://trust.barracuda.com/security/cve-2026-151754" target="_blank" rel="noopener">Barracuda says</a> the vulnerability has been actively exploited in command injection attacks on a &quot;limited number&quot; of ESG appliances.</p>

<p>Barracuda has released security patches, and advises customers to confirm that their appliances are running the latest firmware version, and that the patch has been applied.</p>

<p>ESG customers should apply patch, upgrade old firmware</p>

<p>Barracuda ESG filters inbound and outbound email to protect against spam, viruses, worms, phishing, denial-of-service attacks, and other threats. In the case of this vulnerability, tracked as <a href="https://nvd.nist.gov/vuln/detail/cve-2026-151754" target="_blank" rel="noopener">CVE-2026-151754</a>, and rated 9.2 in severity, a component of the ESG web interface does not enforce authentication, and does not apply proper safeguards when handling data from the appliance&#x27;s own log files.</p>

<p>&quot;An attacker could place content into those logs and execute arbitrary commands,&quot; Barracuda explained.</p>

<p class="synd-source">Originally published by <a href="https://www.csoonline.com/">CSO Online</a>. Read the full story at <a href="https://www.csoonline.com/article/4263329/barracuda-email-gateways-are-under-attack-again-this-time-attackers-can-erase-the-logs.html">CSO Online</a>.</p>

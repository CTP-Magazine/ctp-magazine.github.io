---
title: "Microsoft 365 flaw let phishers impersonate over 100 brands with authenticated emails"
date: 2026-12-15T18:41:49+00:00
publisher: "Computerworld"
feed: "Computerworld"
topic: computing
class: "EXCERPT + LINK"
original_url: "https://www.computerworld.com/article/4261221/microsoft-365-flaw-let-phishers-impersonate-over-100-brands-with-authenticated-emails-2.html"
site: "https://www.computerworld.com/"
teaser: "A flaw in Microsoft 365 allowed attackers to impersonate more than 100 companies in phishing emails that passed authentication checks, even when the companies had properly configured their 2646, according to the cybersecurity firm Guardio. The campaign, which Guardio named 2647, began in …"
draft: false
---
<p class="synd-byline">From <a href="https://www.computerworld.com/">Computerworld</a> &middot; December 15, 2026 &middot; via Computerworld</p>

<p>A flaw in Microsoft 365 allowed attackers to impersonate more than 100 companies in phishing emails that passed authentication checks, even when the companies had properly configured their <a href="https://www.csoonline.com/article/3479050/phishers-exploited-proofpoint-weakness-to-spoof-emails-from-ibm-nike-and-more.html" target="_blank" rel="noopener">defenses against domain spoofing</a>, according to the cybersecurity firm Guardio.</p>

<p>The campaign, which Guardio named <a href="https://guard.io/labs/softseal---microsoft-365-flaw-let-attackers-forge-emails-from-major-brands" target="_blank" rel="noopener">SoftSeal</a>, began in October and impersonated companies including GitHub, Cisco, and Accenture. Researchers detected more than 50,000 fraudulent messages through their own monitoring and estimated that the campaign reached more than 10 million users worldwide.</p>

<p>Guardio reported the vulnerability to Microsoft on November 9, who deployed an emergency fix on December 6, a day after confirming the issue. Guardio said it observed no further campaign activity from that date.</p>

<p>The attack exploited the way Exchange Online Protection handled messages arriving through certain <a href="https://www.csoonline.com/article/4113746/microsoft-warns-of-a-surge-in-phishing-attacks-exploiting-email-routing-gaps.html" target="_blank" rel="noopener">inbound connector configurations</a>. It abused Enhanced Filtering for Connectors, a feature intended to help Microsoft identify the original source of messages routed through intermediary servers.</p>

<p>Operating from their own Microsoft 365 tenant, the attackers manipulated the authentication process using falsified sender information. Because the impersonated domains authorized Microsoft&#x27;s outbound mail infrastructure in their SPF records, the messages could pass Sender Policy Framework (SPF) and Domain-based Message Authentication, Reporting and Conformance (DMARC) <a href="https://www.csoonline.com/article/1269779/smtp-smuggling-enables-email-spoofing-while-passing-security-checks.html" target="_blank" rel="noopener">checks at receiving mail services</a> such as Gmail.</p>

<p class="synd-source">Originally published by <a href="https://www.computerworld.com/">Computerworld</a>. Read the full story at <a href="https://www.computerworld.com/article/4261221/microsoft-365-flaw-let-phishers-impersonate-over-100-brands-with-authenticated-emails-2.html">Computerworld</a>.</p>

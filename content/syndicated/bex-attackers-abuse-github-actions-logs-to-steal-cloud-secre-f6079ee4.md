---
title: "Bex attackers abuse GitHub Actions logs to steal cloud secrets"
date: 2026-12-16T14:14:48+00:00
publisher: "CSO Online"
feed: "CSO Online"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://www.csoonline.com/article/4261730/bex-attackers-abuse-github-actions-logs-to-steal-cloud-secrets.html"
site: "https://www.csoonline.com/"
teaser: "An attacker who gained the ability to push code to the Bex project's GitHub repository used the access to steal production credentials, including cloud infrastructure tokens and Kubernetes secrets, by modifying scripts executed by the project's 2827 workflows and abusing its publicly accessible …"
draft: false
---
<p class="synd-byline">From <a href="https://www.csoonline.com/">CSO Online</a> &middot; December 16, 2026 &middot; via CSO Online</p>

<p>An attacker who gained the ability to push code to the Bex project&#x27;s GitHub repository used the access to steal production credentials, including cloud infrastructure tokens and Kubernetes secrets, by modifying scripts executed by the project&#x27;s <a href="https://www.csoonline.com/article/4241625/gheist-turns-github-actions-into-a-secret-extraction-service.html" target="_blank" rel="noopener">GitHub Actions</a> workflows and abusing its publicly accessible build logs to leak sensitive information.</p>

<p><a href="https://github.com/bex-co/bex" target="_blank" rel="noopener">Bex</a> is an open-source, self-hosted deployment platform that describes itself as an AI-native alternative to Render. While the project&#x27;s GitHub repository has around 2,000 stars, the credentials exposed in the attack give the incident implications beyond its user base.</p>

<p>&quot;On December 15, 2026, malicious commits were pushed directly to the main branch of bex-co/bex; no package or dependency was involved,&quot; StepSecurity researcher Rohan Prabhu wrote in a blog <a href="https://www.stepsecurity.io/blog/bex-co-bex-compromise" target="_blank" rel="noopener">post</a>, adding that the attack ran in three stages over about two and a half hours.</p>

<p>Prabhu warned that some of the bad code introduced during the attack remains on the project&#x27;s main branch.</p>

<p>Researchers at Socket independently confirmed that an attacker assuming the Bex maintainer&#x27;s Git identity had pushed seven commits directly to its main branch that planted credential-stealing hooks in four continuous integration (CI) scripts and built an exfiltration channel to let the stolen data through.</p>

<p class="synd-source">Originally published by <a href="https://www.csoonline.com/">CSO Online</a>. Read the full story at <a href="https://www.csoonline.com/article/4261730/bex-attackers-abuse-github-actions-logs-to-steal-cloud-secrets.html">CSO Online</a>.</p>

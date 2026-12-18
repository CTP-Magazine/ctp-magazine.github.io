---
title: "Your AI agent fixed the bug, but what else did it change?"
date: 2026-10-21T15:00:00+00:00
publisher: "Trail of Bits Blog"
feed: "Trail of Bits Blog"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://blog.trailofbits.com/2026/10/21/your-ai-agent-fixed-the-bug-but-what-else-did-it-change/"
site: "https://blog.trailofbits.com/"
teaser: "Today we're publishing 2182 and 2183, two plugins that let engineers delegate patch development and regression checks to agents. Our patching-bugs plugin reproduces reported bugs, develops fixes, and tests them. The regression-hunt plugin checks whether any changes break previously working and …"
draft: false
---
<p class="synd-byline">From <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a> &middot; October 21, 2026 &middot; via Trail of Bits Blog</p>

<p>Today we&#x27;re publishing <a href="https://github.com/trailofbits/skills/tree/main/plugins/patching-bugs" target="_blank" rel="noopener">patching-bugs</a> and <a href="https://github.com/trailofbits/skills/tree/main/plugins/regression-hunt" target="_blank" rel="noopener">regression-hunt</a>, two plugins that let engineers delegate patch development and regression checks to agents. Our patching-bugs plugin reproduces reported bugs, develops fixes, and tests them. The regression-hunt plugin checks whether any changes break previously working and supported behavior. Engineers can direct the work and review their results; maintainers can supply their own security assumptions and patching requirements, so the agents work within the project&#x27;s rules.</p>

<p>We built patching-bugs and regression-hunt through <a href="https://trailofbits.com/patch-the-planet/" target="_blank" rel="noopener">Patch the Planet</a>, our joint initiative with OpenAI, where we&#x27;ve co-authored hundreds of security patches for widely used open-source projects. Motivated by our major successes on projects like <a href="https://github.com/trailofbits/publications/blob/master/presentations/Auditing%20Scapy%20With%20Agents/README.md" target="_blank" rel="noopener">Scapy</a>, our plugins draw on our analysis of merged patches and thousands of our engineers&#x27; Codex sessions.</p>

<p>The plugins provide maintainers with a structured workflow, evidence, independent checks, and best practices to improve their patching hygiene. In our preliminary evaluations, regression-hunt produces 25% fewer false-positive findings than a baseline Codex agent prompted to &quot;review the PR for regressions.&quot;</p>

<p>Standardizing the patching process</p>

<p class="synd-source">Originally published by <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a>. Read the full story at <a href="https://blog.trailofbits.com/2026/10/21/your-ai-agent-fixed-the-bug-but-what-else-did-it-change/">Trail of Bits Blog</a>.</p>

---
title: "Handing Claude's long, hard tasks to Codex: from hard to constrain to following instructions"
date: 2026-12-18T09:20:35+00:00
publisher: "DEV Community"
feed: "DEV.to"
topic: computing
class: "EXCERPT + LINK"
original_url: "https://dev.to/outfmur/handing-claudes-long-hard-tasks-to-codex-from-hard-to-constrain-to-following-instructions-2414"
site: "https://dev.to/"
teaser: "When a coding agent takes over a project that another agent has worked on for months, the hard part is rarely writing code. The hard part is getting the new agent to pick up where the old one stopped, stay inside the instructions for days, and report honestly when it fails. In early December 2026, …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/handing-claude-s-long-hard-tasks-to-codex-from-hard-to-const-fc09af3a/https-3A-2F-2Fdev-to-uploads.s3.us-east-2.amazonaws.com-2Fuploads-2Farticles-2Fg.jpg"
image_credit: "DEV Community"
image_license: "Source image"
image_source_url: "https://dev.to/outfmur/handing-claudes-long-hard-tasks-to-codex-from-hard-to-constrain-to-following-instructions-2414"
image_source_label: "DEV Community"

---
<p class="synd-byline">From <a href="https://dev.to/">DEV Community</a> &middot; December 18, 2026 &middot; via DEV.to</p>

<p>When a coding agent takes over a project that another agent has worked on for months, the hard part is rarely writing code. The hard part is getting the new agent to pick up where the old one stopped, stay inside the instructions for days, and report honestly when it fails.</p>

<p>In early December 2026, I moved three work lanes of a long-running job-application project from Claude to Codex. The lanes deal with structured form filling, reading application questions, and matching job requirements to a candidate&#x27;s experience. This post describes what went wrong at first, the handoff routine we built, and what 17 reviewed rounds between December 12 and December 18 show about whether it works.</p>

<p>The templates, checklists and a small checking script are public: <a href="https://github.com/outfmur/ai-agent-handoff-kit" target="_blank" rel="noopener">github.com/outfmur/ai-agent-handoff-kit</a>. The project&#x27;s own code and algorithms stay private.</p>

<p>The starting point</p>

<p>Codex is capable, and on small tasks it did fine. On the takeover, three problems showed up:</p>

<p>It did not reuse earlier work. By December 9, Codex was making slow progress on the takeover because it did not build on results Claude had already produced.</p>

<p>Follow us on social media&quot;. A quote check alone did not show that the sentence states a requirement.</p>

<p>Codex caught a lost definition. Asked to review a kickoff document, it found that the advisor had restated an earlier metric under a narrower name, which left out part of what the metric measured.</p>

<p>Codex enforced isolation on its own. The rejected review session and the probe checks on December 18 came from Codex itself.</p>

<p>Codex reported failure as failure. On December 17 a long research session improved several measures and still reported that the acceptance target was not met, then stopped at the decision point with its questions.</p>

<p>The method did not make the research problem easy. Several acceptance targets are still not met, and the rounds say so. What changed is the behaviour around the work: reuse of earlier results, scope, approvals, and honest reporting.</p>

<p>Sessions, quota and cost</p>

<p>Quota figures only mean something with the model, the mode, the session length and the plan. All figures below are for Codex running GPT-6.3-Astra on the $200/month ChatGPT plan, and they are rough readings of one account&#x27;s quota meter.</p>

<p>Session Mode Active run time Weekly quota used</p>

<p>Research lane, one long continuous session, December 16 to 17 Persistent about 22 hours (a network outage subtracted) about 57 percentage points</p>

<p>Research lane, next stage, December 18 Persistent about 3 hours 12 minutes 6 percentage points (35% to 29% remaining)</p>

<p>The long session&#x27;s consumption grew as the session grew. This effect is specific to GPT-6.3-Astra in Persistent mode, and other models or modes may behave differently. The practical result for us was to keep Persistent sessions shorter and start a fresh session for the next stage. Paid project model calls in the December 18 stage: 0, at a cost of 0.</p>

<p>What did not work well</p>

<p>Relying on the coding agent&#x27;s built-in memory. It held nothing useful for the project. We kept project memory as files, with a prompt instruction to read them at kickoff.</p>

<p>Rules tuned until the development set looked solved. One round scored almost perfectly on the development set and far lower on the held-out set. A new, independently labelled and sealed sample showed where the real level was.</p>

<p>Evaluation limits that stop too early. Codex read a limit on sealed evaluation runs as a limit on the whole round, and stopped while results were still improving. The prompt now separates sealed evaluations from local research.</p>

<p>Trusting a process verdict. An automatic pass or fail only shows whether process rules were followed.</p>

<p>Limits of this evidence</p>

<p>One project, one owner, 17 rounds over one week.</p>

<p>The reviewer is an assistant, and its reviews were checked against the reports and, where possible, against the repositories.</p>

<p>The routine controls how the agent works. It does not guarantee that the underlying technical problem gets solved.</p>

<p>Try it</p>

<p>The kit has the round prompt template, the kickoff template, the review checklist, the stop-point and forbidden-actions checklist, the isolation checklist with the file probes, the advisor-and-executor prompt workflow, the session and quota log, check_round.py with tests, and four sanitized examples from real rounds: <a href="https://github.com/outfmur/ai-agent-handoff-kit" target="_blank" rel="noopener">github.com/outfmur/ai-agent-handoff-kit</a>.</p>

<p class="synd-source">Originally published by <a href="https://dev.to/">DEV Community</a>. Read the full story at <a href="https://dev.to/outfmur/handing-claudes-long-hard-tasks-to-codex-from-hard-to-constrain-to-following-instructions-2414">DEV Community</a>.</p>

---
title: "A patching playbook built from 500+ merged fixes"
date: 2026-12-08T12:00:00+00:00
publisher: "Trail of Bits Blog"
feed: "Trail of Bits Blog"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://blog.trailofbits.com/2026/12/08/a-patching-playbook-built-from-500-merged-fixes/"
site: "https://blog.trailofbits.com/"
teaser: "Agents can rapidly exploit unpatched vulnerabilities to compromise the systems you depend on. Today we're sharing a patching playbook that helps you build, test, and review fixes more quickly, leading to faster merges that narrow the window for exploitation. We created the playbook using lessons …"
draft: false
---
<p class="synd-byline">From <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a> &middot; December 8, 2026 &middot; via Trail of Bits Blog</p>

<p>Agents can rapidly exploit unpatched vulnerabilities to compromise the systems you depend on. Today we&#x27;re sharing a patching playbook that helps you build, test, and review fixes more quickly, leading to faster merges that narrow the window for exploitation. We created the playbook using lessons we&#x27;ve learned from our work on Patch the Planet, which has produced over <a href="https://trailofbits.com/patch-the-planet/dashboard/" target="_blank" rel="noopener">500 merged fixes</a> for critical open-source software like PHP, Node.js, SQLite, and OpenSSL. At its core are plugins that streamline the essential workflows involved in patching: reproducing bugs, proving repairs, checking for regressions, and packaging evidence for reviewers.</p>

<p>Before you start, do the following:</p>

<p><a href="https://openai.com/daybreak/" target="_blank" rel="noopener">Apply for Daybreak access</a>. Choose one confirmed or suspected bug from your backlog to use with this workflow as a starting point.</p>

<p>Install the skills. Add <a href="https://github.com/trailofbits/skills/tree/main/plugins/patching-bugs" target="_blank" rel="noopener">patching-bugs</a>, <a href="https://github.com/trailofbits/skills/tree/main/plugins/regression-hunt" target="_blank" rel="noopener">regression-hunt</a>, and <a href="https://github.com/trailofbits/skills/tree/main/plugins/review-walkthrough" target="_blank" rel="noopener">review-walkthrough</a> from the <a href="https://github.com/trailofbits/skills" target="_blank" rel="noopener">Trail of Bits skills marketplace</a> as well as <a href="https://github.com/openai/plugins/blob/main/plugins/codex-security/skills/threat-model/SKILL.md" target="_blank" rel="noopener">$threat-model</a> from OpenAI.</p>

<p class="synd-source">Originally published by <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a>. Read the full story at <a href="https://blog.trailofbits.com/2026/12/08/a-patching-playbook-built-from-500-merged-fixes/">Trail of Bits Blog</a>.</p>

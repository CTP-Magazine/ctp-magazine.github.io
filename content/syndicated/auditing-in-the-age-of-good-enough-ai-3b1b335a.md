---
title: "Auditing in the age of (good enough) AI"
date: 2026-09-18T11:00:00+00:00
publisher: "Trail of Bits Blog"
feed: "Trail of Bits Blog"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://blog.trailofbits.com/2026/09/18/auditing-in-the-age-of-good-enough-ai/"
site: "https://blog.trailofbits.com/"
teaser: "Security firms have published numerous blog posts describing how they pointed their agent harness at a codebase and found dozens of bugs (1859). However, these posts tend to focus on agentic code review, which is just one aspect of how we use AI in our security reviews. We want to give a …"
draft: false
---
<p class="synd-byline">From <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a> &middot; September 18, 2026 &middot; via Trail of Bits Blog</p>

<p>Security firms have published numerous blog posts describing how they pointed their agent harness at a codebase and found dozens of bugs (<a href="https://blog.trailofbits.com/tags/patch-the-planet/" target="_blank" rel="noopener">we’re one of them</a>). However, these posts tend to focus on agentic code review, which is just one aspect of how we use AI in our security reviews. We want to give a different perspective: before code review even starts, agents now allow us to build custom tooling and formal models that improve the quality and depth of our reviews.</p>

<p>We recently reviewed the Miden VM, a new zero-knowledge VM with its own custom assembly language and almost no developer tooling. To prepare, we spent six months having our agents build an <a href="https://github.com/trailofbits/masm-lsp" target="_blank" rel="noopener">LSP server</a>, a <a href="https://github.com/trailofbits/masm-decompiler" target="_blank" rel="noopener">decompiler</a>, a <a href="https://github.com/trailofbits/masm-lsp/tree/main/crates/masm-analysis" target="_blank" rel="noopener">static analysis engine</a>, and a <a href="https://github.com/trailofbits/masm-lean" target="_blank" rel="noopener">Lean model of the VM executor</a> from scratch.</p>

<p>These tools found real security issues, like an unvalidated prover-supplied input that would let a malicious prover forge Falcon signatures and steal funds from Miden account holders. Additionally, the Lean work produced 95 machine-checked correctness proofs, covering a large component of the Miden core library.</p>

<p>Auditing the Miden zkVM</p>

<p class="synd-source">Originally published by <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a>. Read the full story at <a href="https://blog.trailofbits.com/2026/09/18/auditing-in-the-age-of-good-enough-ai/">Trail of Bits Blog</a>.</p>

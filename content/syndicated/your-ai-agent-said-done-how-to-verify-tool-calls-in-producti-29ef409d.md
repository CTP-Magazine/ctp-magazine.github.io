---
title: "Your AI Agent Said \"Done.\" How to Verify Tool Calls in Production Without an SDK"
date: 2026-12-19T16:06:23+00:00
publisher: "DEV Community"
feed: "DEV.to"
topic: science-the-future
class: "EXCERPT + LINK"
original_url: "https://dev.to/alopezari/your-ai-agent-said-done-how-to-verify-tool-calls-in-production-without-an-sdk-mcp"
teaser: "In distributed systems, we learned years ago not to trust a green 200 OK on its own. Somehow, the moment we put an LLM in front of our APIs, we forgot. A tool-calling agent built on LangGraph, OpenAI-compatible SSE, or FastAPI can stream a calm, polite \"Order #8841 has been cancelled\" all the way to"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/your-ai-agent-said-done-how-to-verify-tool-calls-in-producti-29ef409d/https-3A-2F-2Fdev-to-uploads.s3.us-east-2.amazonaws.com-2Fuploads-2Farticles-2Fp.jpg"
image_credit: "DEV Community"
image_license: "Source image"
image_source_url: "https://dev.to/alopezari/your-ai-agent-said-done-how-to-verify-tool-calls-in-production-without-an-sdk-mcp"
image_source_label: "DEV Community"

---
<p class="synd-byline">From DEV Community &middot; via DEV.to</p>

<p>In distributed systems, we learned years ago not to trust a green 200 OK on its own. Somehow, the moment we put an LLM in front of our APIs, we forgot.</p>

<p>A tool-calling agent built on LangGraph, OpenAI-compatible SSE, or FastAPI can stream a calm, polite &quot;Order #8841 has been cancelled&quot; all the way to [DONE] while the order sits untouched in your backend.</p>

<p>If you want to catch that before a customer opens a support ticket, you cannot grade the agent on what it says it did. You have to ask the destination system what actually changed…</p>

<p class="synd-source">Originally published by DEV Community. Read the full story at <a href="https://dev.to/alopezari/your-ai-agent-said-done-how-to-verify-tool-calls-in-production-without-an-sdk-mcp">DEV Community</a>.</p>

---
title: "Deterministic Simulation Testing"
date: 2026-11-17T14:33:00+00:00
publisher: "Martin Fowler"
feed: "Martin Fowler"
topic: computing
class: "EXCERPT + LINK"
original_url: "https://martinfowler.com/articles/deterministic-simulation-testing.html"
site: "https://martinfowler.com/"
teaser: "Distributed systems are hard to test because partial failures overlap with live traffic and the same fault can produce different execution traces on different runs. Unmesh Joshi describes how deterministic simulation testing addresses this by replacing real clocks, networks, and storage with …"
draft: false
---
<p class="synd-byline">From <a href="https://martinfowler.com/">Martin Fowler</a> &middot; November 17, 2026 &middot; via Martin Fowler</p>

<p>Distributed systems are hard to test because partial failures overlap with live traffic and the same fault can produce different execution traces on different runs. Unmesh Joshi describes how deterministic simulation testing addresses this by replacing real clocks, networks, and storage with simulated components driven by a single-threaded execution loop.</p>

<p>This allows simulating both hard failures and routine slowdowns—such as network and disk latency spikes—and more importantly makes every execution reproducible. This article explains the technique using a quorum key-value store as a running example, with code from Tickloom, a Java implementation of the approach.</p>

<p>more…</p>

<p class="synd-source">Originally published by <a href="https://martinfowler.com/">Martin Fowler</a>. Read the full story at <a href="https://martinfowler.com/articles/deterministic-simulation-testing.html">Martin Fowler</a>.</p>

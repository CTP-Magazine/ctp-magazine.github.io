---
title: "Tests as data: ensuring AI-generated code does what we want"
date: 2026-11-11T15:17:00+00:00
publisher: "Martin Fowler"
feed: "Martin Fowler"
topic: computing
class: "EXCERPT + LINK"
original_url: "https://martinfowler.com/articles/tests-as-data.html"
site: "https://martinfowler.com/"
teaser: "Automated testing in the age of AI coding assistants is problematic: when AI agents write both production and test code, developers risk losing the assurance that automated tests protect against functional errors. Matteo Vaccari makes three claims: (1) when AI writes the code, developers become its …"
draft: false
---
<p class="synd-byline">From <a href="https://martinfowler.com/">Martin Fowler</a> &middot; November 11, 2026 &middot; via Martin Fowler</p>

<p>Automated testing in the age of AI coding assistants is problematic: when AI agents write both production and test code, developers risk losing the assurance that automated tests protect against functional errors. Matteo Vaccari makes three claims: (1) when AI writes the code, developers become its customers; (2) therefore customer tests, not developer tests, become the primary contract between humans and AI; (3) moving that contract into test data rather than test code makes it easier to protect it from unexpected modifications by coding agents.</p>

<p>All of this optimizes for human-readable tests that establish a contract between humans and AI. While in the past DSL parsers and custom test runners were expensive to write and maintain, now AI makes them cheap.</p>

<p>more…</p>

<p class="synd-source">Originally published by <a href="https://martinfowler.com/">Martin Fowler</a>. Read the full story at <a href="https://martinfowler.com/articles/tests-as-data.html">Martin Fowler</a>.</p>

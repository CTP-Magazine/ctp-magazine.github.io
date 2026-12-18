---
title: "Long-horizon agents and durable execution"
date: 2026-11-10T14:10:00+00:00
publisher: "Martin Fowler"
feed: "Martin Fowler"
topic: computing
class: "EXCERPT + LINK"
original_url: "https://martinfowler.com/articles/durable-execution-agents.html"
site: "https://martinfowler.com/"
teaser: "Long-horizon agents can automate complex tasks that take days or weeks to complete and involve multiple exchanges with people and external systems. Many things can go wrong during this time, including process crashes, network failures, and unanticipated real-world behavior. Kiran Prakash explains …"
draft: false
---
<p class="synd-byline">From <a href="https://martinfowler.com/">Martin Fowler</a> &middot; November 10, 2026 &middot; via Martin Fowler</p>

<p>Long-horizon agents can automate complex tasks that take days or weeks to complete and involve multiple exchanges with people and external systems. Many things can go wrong during this time, including process crashes, network failures, and unanticipated real-world behavior. Kiran Prakash explains durable execution: an emerging pattern that helps agents recover from these failures and move towards their goal. In this programming model, the runtime keeps a record of the result of each step that interacts with the outside world so that, when a failure occurs, the program runs again, completed steps are skipped, and the program&#x27;s state is rebuilt from the record.</p>

<p>more…</p>

<p class="synd-source">Originally published by <a href="https://martinfowler.com/">Martin Fowler</a>. Read the full story at <a href="https://martinfowler.com/articles/durable-execution-agents.html">Martin Fowler</a>.</p>

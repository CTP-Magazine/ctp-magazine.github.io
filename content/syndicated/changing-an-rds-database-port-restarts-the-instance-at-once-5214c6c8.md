---
title: "Changing an RDS Database Port Restarts the Instance at Once and Strands the Security Group Rule"
date: 2026-12-17T14:46:41+00:00
publisher: "DEV Community"
feed: "DEV.to"
topic: computing
class: "EXCERPT + LINK"
original_url: "https://dev.to/kbytech/changing-an-rds-database-port-restarts-the-instance-at-once-and-strands-the-security-group-rule-3b21"
site: "https://dev.to/"
teaser: "Originally published on 2746. If you run RDS databases behind application servers and treat a port change as routine hardening, this is worth reading before you touch it. We would add the new security group rule first, so the apps have a door to come back to. Changing the port of an RDS database …"
draft: false
---
<p class="synd-byline">From <a href="https://dev.to/">DEV Community</a> &middot; December 17, 2026 &middot; via DEV.to</p>

<p>Originally published on <a href="https://www.kbytechnologies.com/config-traps/rds-port-change-restarts-instance-and-strands-security-group-rule" target="_blank" rel="noopener">KBY Technologies</a>.</p>

<p>If you run RDS databases behind application servers and treat a port change as routine hardening, this is worth reading before you touch it. We would add the new security group rule first, so the apps have a door to come back to.</p>

<p>Changing the port of an RDS database looks like a tidy hardening step. RDS then restarts the database straight away, whatever you chose for apply immediately. The security group rule that lets your applications in still names the old port, so the apps that come back are knocking on a door that no longer exists.</p>

<p>Symptom</p>

<p>Straight after the change the instance shows rebooting and then available, and every client drops its connections. When the database is back, new connections from the application servers time out or fail, even though nothing in the RDS console looks unhealthy. Connection tests from an application server show the split, with the old port first and the new port second:</p>

<p>nc -zv mydbinstance.example.eu-west-2.rds.amazonaws.com 5432 nc -zv mydbinstance.example.eu-west-2.rds.amazonaws.com 15432</p>

<p class="synd-source">Originally published by <a href="https://dev.to/">DEV Community</a>. Read the full story at <a href="https://dev.to/kbytech/changing-an-rds-database-port-restarts-the-instance-at-once-and-strands-the-security-group-rule-3b21">DEV Community</a>.</p>

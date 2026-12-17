---
title: "A hybrid sampling-based and reinforcement-learning pipeline for obstacle avoidance of an unmanned surface vehicle"
date: 2026-12-16T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Robotics and AI"
topic: technology-ai
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/frobt.2026.2036995"
site: "https://www.frontiersin.org/journals/robotics-and-ai/"
teaser: "Unmanned surface vehicles (USVs) operating in harbours and coastal waters must follow safe routes among docks and breakwaters and avoid obstacles that are not known in advance, both static and moving. We present a two-layer navigation pipeline, developed and evaluated in simulation for a small …"
draft: false
---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/robotics-and-ai/">Frontiers Media</a> &middot; December 16, 2026 &middot; via Frontiers in Robotics and AI</p>

Unmanned surface vehicles (USVs) operating in harbours and coastal waters must follow safe routes among docks and breakwaters and avoid obstacles that are not known in advance, both static and moving. We present a two-layer navigation pipeline, developed and evaluated in simulation for a small underactuated USV. The global layer builds an occupancy grid from OpenStreetMap coastline data and plans a reference path with sampling-based planners, using a cost that trades length against clearance from the coast. The local layer is a policy trained with proximal policy optimization that acts as the guidance law of the vehicle: every 100 m, it publishes speed and heading references to the vehicle’s guidance filter and controller, which are simulated, together with the three-degree-of-freedom Fossen dynamics, with the parameters of the real system; an incremental heading action keeps the reference continuous. The policy describes its surroundings as a set of entities obstacles, static or moving, with the position, velocity, and closest point of approach, and points of the coast taken from the map and reads them with a masked attention network, so that every obstacle is treated in the same way, whatever sensor detected it. We compare it with an agent that observes a forward-looking camera and with an agent that receives the same obstacles in a fixed number of slots under the same training and evaluation conditions. On 500 procedural test scenes, the entity-set policy reaches 95.6% success with static obstacles and 93.7% on the scenes with moving obstacles, where the two baselines reach 67.3% and 73.0%, respectively, and it reduces the collisions with moving obstacles by a factor of 10 with respect to the camera agent. Its attention weights rank the obstacles by collision risk rather than by distance. On two harbour maps and a synthetic channel, with random static and moving obstacles that it never saw in training, the complete pipeline completes 99.3% of 600 missions against 78.7% and 87.3%. The results indicate that, for learnt collision avoidance, the representation of the obstacles matters as much as the information it contains.

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/robotics-and-ai/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/frobt.2026.2036995">Frontiers Media</a>.</p>

---
title: "An end-to-end navigation decision-making method for UAVs based on improved TD3"
date: 2026-12-11T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Robotics and AI"
topic: technology-ai
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/frobt.2026.1974953"
site: "https://www.frontiersin.org/journals/robotics-and-ai/"
teaser: "IntroductionTo improve the autonomous navigation performance of unmanned aerial vehicles (UAVs) in a simulated obstacle environment, this paper proposes an end-to-end navigation policy learning method based on deep reinforcement learning (DRL). MethodsFirst, a multi-scale geometric perception …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/an-end-to-end-navigation-decision-making-method-for-uavs-bas-e3da5c9c/Composting-food-and-yard-waste-reduces-garbage-in-landfills-and-carbon-pollution.jpg"
image_credit: "USEPA Environmental-Protection-Agency"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AComposting_food_and_yard_waste_reduces_garbage_in_landfills_and_carbon_pollution._Try_it_for_yourself_and_-ActOnClimate%21_http---www.epa.gov-earthday-actonclimate-_%2813996045521%29.jpg"
image_source_label: "Wikimedia Commons"
---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/robotics-and-ai/">Frontiers Media</a> &middot; December 11, 2026 &middot; via Frontiers in Robotics and AI</p>

<p>IntroductionTo improve the autonomous navigation performance of unmanned aerial vehicles (UAVs) in a simulated obstacle environment, this paper proposes an end-to-end navigation policy learning method based on deep reinforcement learning (DRL). MethodsFirst, a multi-scale geometric perception encoder is designed to explicitly compress depth maps into physically interpretable distance statistics, which are then concatenated with the UAV state vector to form a joint feature input, thereby enhancing the perception of environmental information.</p>

<p>Second, the twin delayed deep deterministic policy gradient (TD3) algorithm is adopted as the core decision-making framework, which suppresses value estimation bias through twin Q-networks, improves training stability via target policy smoothing and delayed policy updates, and introduces an adaptive exploration mechanism based on the twin-Q discrepancy, which dynamically adjusts action noise intensity according to the discrepancy between the two Q-value estimates to promote early exploration and late fine-tuning. In terms of guidance signal design, a reward shaping function with physical consistency constraints is constructed, ensuring that the reward signal shares the same geometric and physical quantities with the perceptual information, and comprehensively balancing goal proximity, yaw angle error, and obstacle safety distance to achieve efficient and stable policy learning.</p>

<p>Results and DiscussionThe system is built on the AirSim high-fidelity simulation platform with a multi-rotor UAV dynamics model for experiments. Experimental results show that after training, the UAV is able to autonomously fly from its initial position to the target area with a success rate of 97%, and the number of steps required to reach the target is reduced compared with commonly used DRL-based path planning algorithms under the same evaluation protocol, further demonstrating the performance of the proposed method.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/robotics-and-ai/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/frobt.2026.1974953">Frontiers Media</a>.</p>

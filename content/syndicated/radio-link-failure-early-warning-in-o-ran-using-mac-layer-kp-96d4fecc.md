---
title: "Radio Link Failure early warning in O-RAN using MAC-layer KPIs and Near-RT RIC xApps"
date: 2026-12-14T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Computer Science"
topic: technology-ai
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fcomp.2026.1984308"
site: "https://www.frontiersin.org/journals/computer-science/"
teaser: "Radio Link Failures (RLFs) in 5G access networks are typically handled reactively, after connectivity has already been lost. Existing prediction approaches either target backhaul links with day-scale horizons or require measurement reports from the User Equipment (UE). This study presents a …"
draft: false
---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/computer-science/">Frontiers Media</a> &middot; December 14, 2026 &middot; via Frontiers in Computer Science</p>

Radio Link Failures (RLFs) in 5G access networks are typically handled reactively, after connectivity has already been lost. Existing prediction approaches either target backhaul links with day-scale horizons or require measurement reports from the User Equipment (UE). This study presents a UE-transparent early-warning system for access-link RLFs that operates entirely on the O-RAN Near-Real-Time RAN Intelligent Controller (Near-RT RIC), using only MAC-layer Key Performance Indicators (KPIs) that the gNB already exposes through the E2 interface (uplink SNR and BLER, power headroom, and throughput counters), without any measurement-reporting configuration or modification to the UE. We introduce an event-based labeling methodology that identifies RLFs directly from RAN telemetry through the staleness of E2 indications and the churn of Radio Network Temporary Identifiers (RNTIs), cast early warning as a prediction task over sliding KPI windows with a Random Forest classifier, and deploy the complete pipeline as a monitoring xApp coupled to an online inference module. The system is evaluated on two independent OpenAirInterface/FlexRIC testbeds, with an original capture with 14 RLF events, 10 of them long enough to be anticipated, and a second testbed with two commercial phones, independent UE-side measurements, and a preregistered live test with 10 further RLFs. The labels identify all the RLFs found in the gNB logs, and the model ranks pre-failure conditions consistently across testbeds, days, and phones, while deciding in milliseconds on a single CPU core and scaling to a thousand UEs. However, operating thresholds do not transfer between scenarios. These results show that the Near-RT RIC can act as a UE-transparent early-warning layer and identify per-cell calibration as the main step toward its use in proactive mobility management, but no mobility-control action is executed in this study.

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/computer-science/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fcomp.2026.1984308">Frontiers Media</a>.</p>

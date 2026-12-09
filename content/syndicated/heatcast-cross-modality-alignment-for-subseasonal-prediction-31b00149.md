---
title: "HeatCast: Cross-modality alignment for subseasonal prediction of temperature anomalies and heatwaves"
date: 2026-12-04T14:00:00+00:00
publisher: "PLOS"
feed: "PLOS Climate"
topic: environment-climate
class: "FULL TEXT"
original_url: "https://journals.plos.org/climate/article?id=10.1371/journal.pclm.0001125"
site: "https://journals.plos.org/climate/"
teaser: "by Jannatul Ferdous Jerin, Aishia Fyruz Aishi Heatwaves pose growing risks to public health in densely populated cities such as Dhaka, Bangladesh, yet skillful temperature prediction remains difficult at subseasonal lead times. We present HeatCast, a cross-modality alignment framework for …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/heatcast-cross-modality-alignment-for-subseasonal-prediction-31b00149/US-Average-Temperature-Anomalies-June-20-to-26-2021.jpg"
image_credit: "US Climate Prediction Center"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AUS_Average_Temperature_Anomalies_June_20_to_26%2C_2021.png"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://journals.plos.org/climate/">PLOS</a> &middot; December 4, 2026 &middot; via PLOS Climate</p>

<p>by Jannatul Ferdous Jerin, Aishia Fyruz Aishi</p>

Heatwaves pose growing risks to public health in densely populated cities such as Dhaka, Bangladesh, yet skillful temperature prediction remains difficult at subseasonal lead times. We present HeatCast, a cross-modality alignment framework for deterministic subseasonal prediction of weekly temperature anomalies and heatwave weeks in Dhaka. HeatCast encodes multivariate predictors, spanning local thermodynamic, land-surface, oceanic, and large-scale atmospheric drivers, through two branches: a numerical climate-pattern encoder and a frozen GPT-2 encoder that processes the same sequences as textual prompts. A cross-modality alignment module integrates the two representations through channel-wise similarity retrieval. A separate model is trained for each lead time to forecast a 7-day temperature-anomaly window 1–6 weeks ahead, and heatwave weeks are then identified from the predicted anomalies. Evaluated over 2015–2024 against the ECMWF real-time subseasonal-to-seasonal (S2S) ensemble mean, HeatCast achieved lower RMSE at all six lead times. At Lead-1 it discriminated heatwave weeks almost perfectly (AUC 0.98, EDI 0.87, compared with 0.74 and 0.36 for ECMWF). Its EDI remained positive throughout the subseasonal window, and its frequency bias was generally closer to unity than ECMWF’s persistent over-forecasting. An ablation study showed that the language-model branch reduced RMSE by 19.87% at Lead-1 but only 1.36% at Lead-6. However, ECMWF achieved higher temporal correlation and rare-event detection skill at Leads 2–4 and higher AUC at Leads 3–4. HeatCast’s forecasts also became increasingly smooth at longer leads, underestimating strong warm anomalies. These results show that aligning numerical climate sequences with frozen language-model representations can extract useful subseasonal signal, particularly at short leads. HeatCast is a promising complement to dynamical S2S forecasts for heat-risk preparedness in Dhaka, with sharper extreme prediction at extended leads as the key next step.

<p class="synd-source">Originally published by <a href="https://journals.plos.org/climate/">PLOS</a>. Read the original at <a href="https://journals.plos.org/climate/article?id=10.1371/journal.pclm.0001125">PLOS</a>.</p>

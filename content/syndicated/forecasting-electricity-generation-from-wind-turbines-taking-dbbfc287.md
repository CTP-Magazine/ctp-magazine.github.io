---
title: "Forecasting electricity generation from wind turbines, taking into account yaw misalignment, based on the integration of SCADA data and computer vision"
date: 2026-12-14T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Energy Research"
topic: energy-sustainability
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fenrg.2026.1998221"
site: "https://www.frontiersin.org/journals/energy-research/"
teaser: "IntroductionThis study addresses the modeling and forecasting of wind turbine electricity generation using meteorological data while accounting for yaw misalignment. It integrates SCADA-based machine learning with a computer vision approach for estimating the nacelle misalignment angle.MethodsThe …"
draft: false
---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/energy-research/">Frontiers Media</a> &middot; December 14, 2026 &middot; via Frontiers in Energy Research</p>

IntroductionThis study addresses the modeling and forecasting of wind turbine electricity generation using meteorological data while accounting for yaw misalignment. It integrates SCADA-based machine learning with a computer vision approach for estimating the nacelle misalignment angle.MethodsThe study used 14,608 records collected at 3-h intervals from 2021 to 2025. Electricity generation was calculated from the wind turbine power curve using measured wind speed. Four models were compared: linear regression, Ridge regression, Random Forest, and XGBoost. For yaw misalignment estimation, the nacelle and blades were segmented in wind turbine images using a YOLO model, and the angle was determined from the geometric characteristics of the resulting masks.ResultsRandom Forest demonstrated the highest estimation accuracy. On the test sample comprising the final year of observations, it achieved R2 = 0.9996, MAE=1.31 kWh, RMSE=11.98 kWh, and an annual electricity generation error of -0.20%. Cross-validation respecting the temporal order confirmed the result (R2=0.9991±0.0008). Linear models inadequately represented the nonlinear relationship between wind speed and electricity generation (R2 = 0.2653) and overestimated annual generation by 69%. All models produced negative R2 values for 3-h-ahead forecasting when future wind speed data were unavailable.DiscussionThe results demonstrate that ensemble models can accurately estimate expected wind turbine electricity generation and support the identification of generation losses. Reliable short-term forecasting requires numerical weather predictions or other information on future wind speed. The estimated losses associated with a 10-degree yaw misalignment were 22 times greater than the annual estimation error, indicating the practical importance of detecting and correcting nacelle misalignment.

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/energy-research/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fenrg.2026.1998221">Frontiers Media</a>.</p>

---
title: "LM-AFC-SMOTE: A novel oversampling method for binary rainfall prediction under severe class imbalance"
date: 2026-12-02T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Environmental Science"
topic: environment-climate
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fenvs.2026.1943442"
site: "https://www.frontiersin.org/journals/environmental-science/"
teaser: "Accurate rainfall prediction is essential for flood preparedness, agricultural planning and water resource management. A major challenge in this study arises due to highly imbalanced datasets, as rain events occur sporadically, with more dry days on calendar. The conventional standard classifiers …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/lm-afc-smote-a-novel-oversampling-method-for-binary-rainfall-a9ff7ab1/Weather-Prediction-Center-Excessive-Rainfall-Outlook-for-November-29-2022.jpg"
image_credit: "Weather Prediction Center"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AWeather_Prediction_Center_Excessive_Rainfall_Outlook_for_November_29%2C_2022.png"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/environmental-science/">Frontiers Media</a> &middot; December 2, 2026 &middot; via Frontiers in Environmental Science</p>

<p>Accurate rainfall prediction is essential for flood preparedness, agricultural planning and water resource management. A major challenge in this study arises due to highly imbalanced datasets, as rain events occur sporadically, with more dry days on calendar. The conventional standard classifiers are often biased towards the majority class leading to false detection of rainfall events.</p>

<p>Although established oversampling methods, such as Adaptive Synthetic Sampling (ADASYN), Borderline Synthetic Minority Over-Sampling Technique (B-SMOTE), Synthetic Minority Over-Sampling Technique (SMOTE), KMeans-SMOTE, and Geometric SMOTE (G-SMOTE) have minority class representation by generating synthetic samples through linear interpolation, they may produce meteorologically unrealistic samples in multi-station datasets by interpolating between climatologically different locations and by applying a uniform interpolation strategy across variables with distinct physical characteristics. To overcome these issues, this study proposed the Location-Matched and Adaptive Feature Constraints SMOTE (LM-AFC-SMOTE).</p>

<p>This proposed method incorporates a location-matched neighbour selection strategy to preserve local climatic characteristics and a feature-wise constrained interpolation mechanism to maintain the feature consistency of individual meteorological variables. Seven machine learning classifiers such as CatBoost, Decision Tree, Extra Trees, Light Gradient Boosting Machine (LightGBM), Logistic Regression, and Extreme Gradient Boosting (XGBoost) were evaluated using six oversampling techniques on three different rainfall datasets: Indian Monsoon Data Assimilation and Analysis ((IMDAA) (Weather_TN_PY dataset)), Bureau of Meteorology ((BOM) (WeatherAUS dataset)), and the Indian dataset (Weche_vitcc) resulting in 126 classifier oversampling combinations with training and testing performed sepeartely within each dataset.</p>

<p>Among the 126 evaluated combinations, the aggregation of Random Forest with LM-AFC-SMOTE on the Weather_TN_PY dataset was the only approach which has achieved improvised accuracy, precision, recall, and F1-score in comparison with SMOTE achieving 95.31% accuracy, F1-score of 0.384, and a Macro F1-score of 0.680. On the WeatherAUS dataset, the aggregation of LightGBM with LM-AFC-SMOTE achieved 86.30% accuracy and a ROC-AUC of 0.882.</p>

<p>On the Weche_vitcc dataset, LightGBM achieved the highest accuracy of 85.23% while the combination of LightGBM with G-SMOTE produced the highest F1-score of 0.642, Macro F1-score of 0.773 and weighted F1-score of 0.845. The LM-AFC-SMOTE demonstrated noticeable performance improvements on the most imbalanced datasets, suggesting its potential adaptability across different climatic regions and varying levels of class imbalance. These findings further support LM-AFC-SMOTE as a consistent and reliable oversampling framework for binary rainfall prediction in challenging imbalanced-learning environments.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/environmental-science/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fenvs.2026.1943442">Frontiers Media</a>.</p>

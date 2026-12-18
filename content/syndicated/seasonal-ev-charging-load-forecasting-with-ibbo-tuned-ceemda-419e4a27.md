---
title: "Seasonal EV charging-load forecasting with IBBO-tuned CEEMDAN and CBAM-informer"
date: 2026-12-02T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Energy Research"
topic: energy-sustainability
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fenrg.2026.1977456"
site: "https://www.frontiersin.org/journals/energy-research/"
teaser: "Short-term EV charging-load forecasting is challenging because charging demand exhibits pronounced nonstationarity, abrupt fluctuations, and strong temporal variability. To improve forecasting accuracy under such complex operating conditions, this study proposes an IBBO-CEEMDAN-CBAM-Informer …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/seasonal-ev-charging-load-forecasting-with-ibbo-tuned-ceemda-419e4a27/Power-County-Wind-Farm-002.jpg"
image_credit: "ENERGY.GOV"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3APower_County_Wind_Farm_002.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/energy-research/">Frontiers Media</a> &middot; December 2, 2026 &middot; via Frontiers in Energy Research</p>

<p>Short-term EV charging-load forecasting is challenging because charging demand exhibits pronounced nonstationarity, abrupt fluctuations, and strong temporal variability. To improve forecasting accuracy under such complex operating conditions, this study proposes an IBBO-CEEMDAN-CBAM-Informer framework that integrates data preprocessing, adaptive signal decomposition, feature refinement, and long-sequence forecasting.</p>

<p>First, Isolation Forest (IF) is employed to identify anomalous observations, while K-Nearest Neighbors (KNN) is used to reconstruct missing and abnormal values. Subsequently, the improved Bombardier Beetle Optimizer (IBBO) is introduced to adaptively determine the noise amplitude and ensemble size of CEEMDAN, enabling the charging-load series to be decomposed into components with distinct temporal characteristics.</p>

<p>Each decomposed component is then modeled independently. Before being fed into the Informer network, the component features are adaptively refined by the Convolutional Block Attention Module (CBAM) to emphasize informative temporal representations. Finally, the forecasts of all components are aggregated to reconstruct the overall charging-load prediction.</p>

<p>Experimental results across four seasonal test sets demonstrate that the proposed framework consistently outperforms the benchmark models. Compared with CEEMDAN-Informer, the proposed method reduces the four-season average MAE and RMSE by 20.17% and 19.61%, respectively, while achieving a maximum R2 of 0.987. The results indicate that, in the urban charging-station setting examined, the proposed framework provides accurate and stable short-term EV charging-load forecasts under seasonally varying operating conditions.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/energy-research/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fenrg.2026.1977456">Frontiers Media</a>.</p>

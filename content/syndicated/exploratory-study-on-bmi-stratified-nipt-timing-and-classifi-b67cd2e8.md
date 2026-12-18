---
title: "Exploratory study on BMI-stratified NIPT timing and classification of source-provided chromosomal abnormality labels"
date: 2026-12-02T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Bioengineering and Biotechnology"
topic: nbic
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fbioe.2026.1868196"
site: "https://www.frontiersin.org/journals/bioengineering-and-biotechnology/"
teaser: "ObjectiveTo conduct two complementary but analytically distinct exploratory analyses using a public non-invasive prenatal testing (NIPT) dataset: (1) to characterize longitudinal associations of male-fetus Y-chromosome fraction with gestational age and maternal body mass index (BMI) and derive …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/exploratory-study-on-bmi-stratified-nipt-timing-and-classifi-b67cd2e8/Micro-and-Nanotechnology-Laboratory-UIUC-UIUC-DSC09169.jpg"
image_credit: "Daderot"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AMicro_and_Nanotechnology_Laboratory_-_UIUC_-_UIUC_-_DSC09169.JPG"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/bioengineering-and-biotechnology/">Frontiers Media</a> &middot; December 2, 2026 &middot; via Frontiers in Bioengineering and Biotechnology</p>

<p>ObjectiveTo conduct two complementary but analytically distinct exploratory analyses using a public non-invasive prenatal testing (NIPT) dataset: (1) to characterize longitudinal associations of male-fetus Y-chromosome fraction with gestational age and maternal body mass index (BMI) and derive BMI-stratified, model-based risk-minimizing timing values; and (2) to evaluate internal machine-learning discrimination of source-provided chromosomal-abnormality labels among female-fetus records.MethodsThis retrospective secondary analysis used a publicly released, de-identified NIPT dataset containing 1,082 male-fetus testing records from 267 pregnant women and 605 female-fetus records. Multiple linear regression and generalized additive models were applied to analyze linear and non-linear associations of Y-chromosome fraction with gestational age and BMI.</p>

<p>Record-level ordinary least-squares analyses were treated as descriptive association models, whereas the mixed-effects model accounting for repeated measurements within women was designated as the principal longitudinal inferential analysis. A risk-optimization model with grid search was used to determine the model-derived risk-minimizing analytical time point stratified by BMI intervals.</p>

<p>A mixed-effects model with hierarchical multifactor optimization was adopted for male-fetus detection timing. Repeated measurements were modeled at the pregnant-woman level, and woman-level bootstrap and Monte Carlo analyses were used to quantify uncertainty. The completed timing-uncertainty analysis included 2,000 woman-level bootstrap resamples and 10,000 woman-level Monte Carlo iterations.</p>

<p>BMI cut-points, risk weights, and alternative Y-chromosome thresholds were examined through sensitivity analyses. For female-fetus source-label classification, a multifactor weighted discriminant model was constructed based on 9 standardized variables (including chromosome Z-score and GC content) using supervised learning; model development used pregnancy-level partitioning, repeated nested cross-validation, and an independent held-out test partition.</p>

<p>Outcome-guided feature screening was performed within the inner-training folds of nested cross-validation. Both conventional and sensitivity-prioritized operating thresholds were evaluated.ResultThe full record-level descriptive OLS model showed a negative BMI association (coefficient −0.0015) and a positive but statistically uncertain gestational-age association (coefficient 0.0004; p=0.055); a separate reduced descriptive characteristic model gave a BMI coefficient of −0.0012.</p>

<p>These coefficients arose from different model specifications. The principal mixed-effects analysis supported substantial woman-level heterogeneity, with marginal R2=0.297 and conditional R2=0.638. Model-derived risk-minimizing timing varied by BMI: BMI≥40.33 produced a value of 19.63 weeks, while moderate BMI (27.24≤BMI&lt;33.78) produced 16.53 weeks under the 4% operational Y-chromosome threshold and baseline risk-weight ratio of w1:w2=1:2.</p>

<p>The 10,000-iteration woman-level Monte Carlo analysis yielded 95% timing intervals of 16.46–17.94, 16.25–16.84, 17.12–18.04, and 18.71–20.76 weeks across the four final BMI groups. The completed 2,000-resample woman-level bootstrap analysis yielded corresponding 95% intervals of 16.02–18.74, 16.29–16.86, 17.14–18.10, and 18.09–21.28 weeks.</p>

<p>The extreme BMI strata contained only 8 and 17 records and had substantially wider uncertainty intervals. The random forest model achieved the highest ROC-AUC for internal classification of the source-provided female-fetus abnormality label at the original operating threshold (accuracy 0.9339, AUC 0.9326, precision 1.0000), but sensitivity was 0.2727, corresponding to classification of only 3 of 11 source-labeled abnormal cases as positive.</p>

<p>At the sensitivity-prioritized threshold of τ=0.18, sensitivity increased to 0.7273 with specificity of 0.9000.ConclusionThe model established in this paper provides a quantitative framework for BMI-stratified modeling of Y-chromosome threshold attainment and internal classification of source-provided chromosomal-abnormality labels in female-fetus records. The timing results are exploratory and dataset-specific and are conditional on the source dataset, the operational Y-chromosome threshold, and the decision-analytic risk function and should not be interpreted as a recommendation to delay routine clinical NIPT.</p>

<p>The female-fetus classifier showed strong internal ranking discrimination but substantially different sensitivity-specificity profiles across operating thresholds. The low sensitivity at the conventional operating threshold and the small number of abnormal cases preclude interpretation as validated screening or diagnostic performance. External clinical validation remains necessary before clinical application.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/bioengineering-and-biotechnology/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fbioe.2026.1868196">Frontiers Media</a>.</p>

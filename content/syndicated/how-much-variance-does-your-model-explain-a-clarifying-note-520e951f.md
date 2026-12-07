---
title: "How much variance does your model explain? A clarifying note on the use of split-half reliability for computing noise ceilings"
date: 2026-12-01T14:00:00+00:00
publisher: "PLOS"
feed: "PLOS Computational Biology"
topic: nbic
class: "FULL TEXT"
original_url: "https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014999"
site: "https://journals.plos.org/ploscompbiol/"
teaser: "by Sander van Bree, Malin Styrnal, Martin N. Hebart Noise ceilings estimated from a dataset’s split-half reliability offer a powerful way to quantify how much variance a model can in principle explain given the noise in the dataset, allowing researchers to assess model performance relative to an …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/how-much-variance-does-your-model-explain-a-clarifying-note-520e951f/Rebuilding-Zion-Lodge-after-fire-of-January-28-1966-walls-and-ceilings-of-much-o.jpg"
image_credit: "Carl E. Jepson"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3ARebuilding_Zion_Lodge_after_fire_of_January_28%2C_1966_-_walls_and_ceilings_of_much_of_lodge_in_place._%3B_ZION_Museum_and_Archives_%282bcf5375a46c4ebaa60d379773557118%29.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://journals.plos.org/ploscompbiol/">PLOS</a> &middot; December 1, 2026 &middot; via PLOS Computational Biology</p>

<p>by Sander van Bree, Malin Styrnal, Martin N. Hebart</p>

Noise ceilings estimated from a dataset’s split-half reliability offer a powerful way to quantify how much variance a model can in principle explain given the noise in the dataset, allowing researchers to assess model performance relative to an upper bound. In this work, we caution against a common pitfall in applying this well-established approach. Specifically, even though the split-half reliability is expressed as a correlation coefficient, it is an estimate of the noise ceiling for a model’s <i>explained variance</i>, <i>not</i> for its correlation. This subtle misinterpretation of the approach leads to artificially lower noise ceilings and, as a consequence, may inflate how close models appear to be to the noise ceiling. A systematic literature analysis suggests that this overly permissive ceiling is prevalent in practice. The purpose of this note is to explain when the mistake happens, why it happens, what its consequences are, and how to avoid it. Toward this end, we offer a general explanation showing how split-half reliabilities relate to the performance of a true, noise-free model, supplemented by simulations, and mathematical derivations. Overall, this clarifying piece is meant to help researchers better understand the statistical underpinnings of noise ceilings and support more consistent reporting across studies.

<p class="synd-source">Originally published by <a href="https://journals.plos.org/ploscompbiol/">PLOS</a>. Read the original at <a href="https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014999">PLOS</a>.</p>

---
title: "Alignment training via grafting avoids post-training erosion"
date: 2026-12-09T15:46:10+00:00
publisher: "LessWrong"
feed: "LessWrong"
topic: futurism-transhumanism
class: "EXCERPT + LINK"
original_url: "https://www.lesswrong.com/posts/ea43zomAe5zFCbsEN/alignment-training-via-grafting-avoids-post-training-erosion"
site: "https://www.lesswrong.com/"
teaser: "Post-training phases such as SFT and RLVR can erode the benefits of earlier alignment training phases, such as alignment midtraining. Building on work by Nutter and Roytburg et al., this post explores the idea of performing similar alignment training in a way that can't be eroded, via grafting. …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/alignment-training-via-grafting-avoids-post-training-erosion-48425602/Fire-Control-Alignment-Test-Training-8942152-.jpg"
image_credit: "U.S. Army 28PAD by Sgt. Christopher Smith"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AFire_Control_Alignment_Test_Training_%288942152%29.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.lesswrong.com/">LessWrong</a> &middot; December 9, 2026 &middot; via LessWrong</p>

<p>Post-training phases such as SFT and RLVR can erode the benefits of earlier alignment training phases, such as alignment midtraining. Building on work by Nutter and Roytburg et al., this post explores the idea of performing similar alignment training in a way that can&#x27;t be eroded, via grafting.</p>

<p>We repurposed an existing setup to perform an experiment in which grafting reduced RLVR-learned cheating attempts from 58/60 to 7/60, indicating that grafts can meaningfully affect post-trained behavior despite being trained independently. We then list potentially useful applications and make the point that alignment training that avoids post-training erosion could be very useful, whether through the basic version of grafting we cover here or something better.</p>

<p>Figure 1. Unlike the sequential training pipelines of midtraining and post-hoc SDF, a graft weight diff is trained in parallel with post-training and then added. The bottom row shows the simplest case where grafting is a full replacement for midtraining.</p>

<p>Various works, such as Cho et al., show that performing alignment-oriented SDF before post-training, such as alignment midtraining, improves alignment generalization. Certain subsequent post-training phases can interact positively with such training. Teaching Claude Why gives an example of this, in the context of …</p>

<p class="synd-source">Originally published by <a href="https://www.lesswrong.com/">LessWrong</a>. Read the full story at <a href="https://www.lesswrong.com/posts/ea43zomAe5zFCbsEN/alignment-training-via-grafting-avoids-post-training-erosion">LessWrong</a>.</p>

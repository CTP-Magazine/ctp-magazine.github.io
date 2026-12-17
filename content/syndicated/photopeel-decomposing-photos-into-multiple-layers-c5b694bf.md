---
title: "PhotoPeel: Decomposing Photos into Multiple Layers"
date: 2026-12-16T00:00:00+00:00
publisher: "Apple"
feed: "Apple Machine Learning Journal"
topic: technology-ai
class: "EXCERPT + LINK"
original_url: "https://machinelearning.apple.com/research/photopeel-layer-decomposition"
site: "https://machinelearning.apple.com/"
teaser: "Image layer decomposition converts an image into editable RGBA foreground layers and a background image. However, pretrained diffusion models typically use VAEs that encode only RGB images. Most decomposition methods therefore train a specialized RGBA-VAE or an additional alpha decoder, which adds …"
draft: false
---
<p class="synd-byline">From <a href="https://machinelearning.apple.com/">Apple</a> &middot; December 16, 2026 &middot; via Apple Machine Learning Journal</p>

<p>Image layer decomposition converts an image into editable RGBA foreground layers and a background image. However, pretrained diffusion models typically use VAEs that encode only RGB images. Most decomposition methods therefore train a specialized RGBA-VAE or an additional alpha decoder, which adds a separate training stage before adapting the diffusion backbone.</p>

<p>We introduce PhotoPeel, which adapts a pretrained diffusion transformer for multi-layer decomposition while keeping its original RGB-VAE frozen. Representing each foreground alpha matte as a grayscale image allows the same VAE to…</p>

<p class="synd-source">Originally published by <a href="https://machinelearning.apple.com/">Apple</a>. Read the full story at <a href="https://machinelearning.apple.com/research/photopeel-layer-decomposition">Apple</a>.</p>

---
title: "Measuring a Singer's Range in the Browser: Pitch Detection Is the Easy Part"
date: 2026-12-19T16:03:12+00:00
publisher: "DEV Community"
feed: "DEV.to"
topic: science-the-future
class: "EXCERPT + LINK"
original_url: "https://dev.to/byte2046/measuring-a-singers-range-in-the-browser-pitch-detection-is-the-easy-part-58ja"
teaser: "If you've ever wanted to build a \"find your vocal range\" feature, the pitch-detection part is well documented: grab the microphone with the Web Audio API, run an autocorrelation-style algorithm like YIN on each frame, and you get a frequency. The hard part is everything after that. Raw pitch reading"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/measuring-a-singer-s-range-in-the-browser-pitch-detection-is-030c3ac5/https-3A-2F-2Fdev-to-uploads.s3.us-east-2.amazonaws.com-2Fuploads-2Farticles-2Fm.jpg"
image_credit: "DEV Community"
image_license: "Source image"
image_source_url: "https://dev.to/byte2046/measuring-a-singers-range-in-the-browser-pitch-detection-is-the-easy-part-58ja"
image_source_label: "DEV Community"

---
<p class="synd-byline">From DEV Community &middot; via DEV.to</p>

<p>If you&#x27;ve ever wanted to build a &quot;find your vocal range&quot; feature, the pitch-detection part is well documented: grab the microphone with the Web Audio API, run an autocorrelation-style algorithm like YIN on each frame, and you get a frequency. The hard part is everything after that. Raw pitch readings from a human voice are full of cracks, octave jumps, breaths and room noise, and if you naively take the min and max you&#x27;ll tell a baritone he&#x27;s a soprano.</p>

<p>Here is the pipeline I&#x27;d use, from frames to a range a singer will actually agree with.</p>

<p>1. Get frames from the microphone…</p>

<p class="synd-source">Originally published by DEV Community. Read the full story at <a href="https://dev.to/byte2046/measuring-a-singers-range-in-the-browser-pitch-detection-is-the-easy-part-58ja">DEV Community</a>.</p>

---
title: "NVIDIA Arabic ASR: Why the Prompt Language Moves WER"
date: 2026-12-19T16:03:46+00:00
publisher: "DEV Community"
feed: "DEV.to"
topic: science-the-future
class: "EXCERPT + LINK"
original_url: "https://dev.to/ibrahim_moustafa_0b93eaa8/nvidia-arabic-asr-why-the-prompt-language-moves-wer-227l"
teaser: "The question sounds cosmetic: if the prompt already says \"use Arabic script only\", does it matter whether the prompt itself is written in English or in Arabic? NVIDIA tested exactly that on Nemotron 3.5 Transcribe, across 6,189 clips from the SADA test set, with the audio, the weights, the decoding "
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/nvidia-arabic-asr-why-the-prompt-language-moves-wer-7748db97/https-3A-2F-2Fai-gs.net-2Fimages-2Fblog-2Fnvidia-nemotron-arabic-asr-prompt-lang.jpg"
image_credit: "DEV Community"
image_license: "Source image"
image_source_url: "https://dev.to/ibrahim_moustafa_0b93eaa8/nvidia-arabic-asr-why-the-prompt-language-moves-wer-227l"
image_source_label: "DEV Community"

---
<p class="synd-byline">From DEV Community &middot; via DEV.to</p>

<p>The question sounds cosmetic: if the prompt already says &quot;use Arabic script only&quot;, does it matter whether the prompt itself is written in English or in Arabic? NVIDIA tested exactly that on Nemotron 3.5 Transcribe, across 6,189 clips from the SADA test set, with the audio, the weights, the decoding settings and the scorer held fixed. The answer: an Arabic prompt cut word error rate from 56.55% to 45.27%, a gap of 11.28 points, without changing a single weight.</p>

<p>- On 6,189 SADA clips, the Arabic instruction cut word error rate by 11.28 points and brought non-Arabic-script outputs down from 2,317 clips to 422.</p>

<p>- Most of the gain comes from what the prompt says, not from the word &quot;Arabic&quot;: translating the English instruction&#x27;s content into Arabic recovered 10.47 of the 11.28 points…</p>

<p class="synd-source">Originally published by DEV Community. Read the full story at <a href="https://dev.to/ibrahim_moustafa_0b93eaa8/nvidia-arabic-asr-why-the-prompt-language-moves-wer-227l">DEV Community</a>.</p>

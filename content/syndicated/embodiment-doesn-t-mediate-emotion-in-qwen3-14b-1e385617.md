---
title: "Embodiment doesn’t mediate emotion in Qwen3-14B"
date: 2026-12-17T08:41:38+00:00
publisher: "LessWrong"
feed: "LessWrong"
topic: futurism-transhumanism
class: "EXCERPT + LINK"
original_url: "https://www.lesswrong.com/posts/fionXKnknxbEqLGqA/embodiment-doesn-t-mediate-emotion-in-qwen3-14b"
site: "https://www.lesswrong.com/"
teaser: "TLDR: For humans, the body plays a role in how emotions are experienced. If LLMs have a body-model which does something similar, they may be \"more like us\" in a welfare-relevant way. LLMs may have learned to associate body sensations and emotional valence, from the vast range of bodily metaphors in …"
draft: false
---
<p class="synd-byline">From <a href="https://www.lesswrong.com/">LessWrong</a> &middot; December 17, 2026 &middot; via LessWrong</p>

<p>TLDR:</p>

<p>For humans, the body plays a role in how emotions are experienced.</p>

<p>If LLMs have a body-model which does something similar, they may be &quot;more like us&quot; in a welfare-relevant way.</p>

<p>LLMs may have learned to associate body sensations and emotional valence, from the vast range of bodily metaphors in the training data.</p>

<p>We made steering vectors for a range of emotions and bodily states.</p>

<p>Activations of bodily states are distinguishable in earlier layers than emotions.</p>

<p>Ablating the body directions doesn&#x27;t weaken emotions any more than ablating control directions.</p>

<p>This can be replicated and expanded to other LLMs from the <a href="https://github.com/adam-jb/qwen3-body-vectors-replication" target="_blank" rel="noopener">git repo</a>. All steering vectors generated are <a href="https://huggingface.co/datasets/adamjb111/qwen3-14b-body-vectors" target="_blank" rel="noopener">available on HuggingFace</a>.</p>

<p>In line with <a href="https://nonhumanminds.org/wp-content/uploads/2026/07/Studying-AI-Welfare-Empirically.pdf" target="_blank" rel="noopener">Long et al</a> our goal is not to one-shot the question of AI sentience, but to generate evidence which could slightly update us one way or the other.</p>

<p>Hypothesis: embodiment mediates the relationship between input tokens and activation of emotions</p>

<p>In humans, many inputs are experienced by the body before they become valenced. The body is a mediator.</p>

<p class="synd-source">Originally published by <a href="https://www.lesswrong.com/">LessWrong</a>. Read the full story at <a href="https://www.lesswrong.com/posts/fionXKnknxbEqLGqA/embodiment-doesn-t-mediate-emotion-in-qwen3-14b">LessWrong</a>.</p>

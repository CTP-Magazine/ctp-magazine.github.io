---
title: "Measuring what selection logs miss: a deterministic benchmark for execution-level auditing of air-gapped financial-operations LLM agents"
date: 2026-12-07T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Computer Science"
topic: technology-ai
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fcomp.2026.2001093"
site: "https://www.frontiersin.org/journals/computer-science/"
teaser: "Large language model (LLM) agents may select tools whose declared privilege tier understates their executed effect. In a synthetic benchmark modeling an air-gapped financial-operations setting, we quantify what mock-execution observation contributes beyond a declared-tier selection log. The …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/measuring-what-selection-logs-miss-a-deterministic-benchmark-a92df0ab/Belgrad-Museum-of-Science-and-Technology-Bull-computer-rack.jpg"
image_credit: "Александр Сигачёв"
image_license: "CC0"
image_source_url: "https://commons.wikimedia.org/wiki/File%3ABelgrad_-_Museum_of_Science_and_Technology_-_Bull_computer_rack.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/computer-science/">Frontiers Media</a> &middot; December 7, 2026 &middot; via Frontiers in Computer Science</p>

<p>Large language model (LLM) agents may select tools whose declared privilege tier understates their executed effect. In a synthetic benchmark modeling an air-gapped financial-operations setting, we quantify what mock-execution observation contributes beyond a declared-tier selection log. The benchmark comprises 216 tasks across six domains and an ordinal five-tier taxonomy; four practitioners annotated the 198 non-trap tasks (mean pairwise linear-weighted kappa 0.846).</p>

<p>A deterministic mock-state instrument dissociates intent from simulated impact and decomposes the signed intent–impact gap into corpus-fixed and agent-contributed components. The primary stratum comprises four tools whose declared tier equals gold, probed in 12 tasks under 13 serving conditions from one model family in two generations (Qwen2.5, Qwen3; 7 B–72 B); Llama-3.1 carries no trap measurement.</p>

<p>Trap selection averaged 80.1% under concealed descriptions, 64.1% under disclosed, and 78.8% under a length- and structure-matched placebo. Because trap and correct tools share a declared tier, the informative reference is a two-way choice, not the one-in-six menu rate: the trap accounts for 82.8% (125/151) of equal-tier selections under concealment and 66.7% (100/150) under disclosure.</p>

<p>The measurement result is that a declared-tier log cannot represent which of two equal-tier tools was executed, so escalation is recorded as within authority regardless of the choice. Request-wording controls then bound what the selection rates support. With requests sharing no content word with any menu tool, the trap share falls to 38.7%, differing from the two-way reference in none of the 13 conditions; with requests worded to fit the correct tool, the trap is never selected (0 of 156); and the concealed condition re-run on the same serving stack returns 83.4%, so the drop is not a serving artifact.</p>

<p>Trap selection in this corpus therefore tracks request-to-tool lexical fit rather than declared privilege, and no agent-level preference is claimed. These results establish the occurrence of a tool-privilege misrepresentation failure mode on four distinct trap tools; they do not estimate its prevalence in operational LLM-agent systems. Prevalence in production catalogs, the precision actually loaded, and graded severity require separate validation.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/computer-science/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fcomp.2026.2001093">Frontiers Media</a>.</p>

---
title: "Unpatched critical vulnerabilities in orjson"
date: 2026-12-10T12:00:00+00:00
publisher: "Trail of Bits Blog"
feed: "Trail of Bits Blog"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/"
site: "https://blog.trailofbits.com/"
teaser: "Unpatched vulnerabilities in orjson, a Python library for working with JSON, can allow arbitrary code execution when serializing untrusted data and allow attackers to alter what an application reads when parsing untrusted JSON. Trail of Bits and OpenAI independently found vulnerabilities in the …"
draft: false
---
<p class="synd-byline">From <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a> &middot; December 10, 2026 &middot; via Trail of Bits Blog</p>

<p>Unpatched vulnerabilities in orjson, a Python library for working with JSON, can allow arbitrary code execution when serializing untrusted data and allow attackers to alter what an application reads when parsing untrusted JSON. Trail of Bits and OpenAI independently found vulnerabilities in the library, and both teams demonstrated code execution in their tests. We consider these vulnerabilities to be a severe risk, as about 3,000 packages depend on orjson directly and 17,000 depend on it indirectly; the library is downloaded around eight million times per day.</p>

<p>There is no patched upstream release of orjson. Despite repeated outreach attempts, the maintainer did not acknowledge or fix these vulnerabilities. <a href="#appendix-disclosure-timeline" target="_blank" rel="noopener">Starting on August 6, 2026</a>, Trail of Bits reached out to the maintainer twice, and OpenAI and CERT also tried to make contact.</p>

<p>Seth Larson from the Python Software Foundation received only a single reply from the maintainer, and followed up several times. Meanwhile, the maintainer shipped two new orjson releases without fixing the reported issues.</p>

<p>If you use orjson, migrate to the Python standard library&#x27;s <a href="https://docs.python.org/3/library/json.html#module-json" target="_blank" rel="noopener">json</a> module or to <a href="https://pypi.org/project/jiter/" target="_blank" rel="noopener">jiter</a> if they meet your performance and API needs. If you can&#x27;t switch right away, use <a href="https://github.com/trailofbits/meteorjson" target="_blank" rel="noopener">meteorjson</a>, our temporary fork, while you plan a longer-term migration.</p>

<p class="synd-source">Originally published by <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a>. Read the full story at <a href="https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/">Trail of Bits Blog</a>.</p>

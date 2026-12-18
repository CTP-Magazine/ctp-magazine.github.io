---
title: "SequenceHash: multihashing for the rest of us"
date: 2026-10-02T11:00:00+00:00
publisher: "Trail of Bits Blog"
feed: "Trail of Bits Blog"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://blog.trailofbits.com/2026/10/02/sequencehash-multihashing-for-the-rest-of-us/"
site: "https://blog.trailofbits.com/"
teaser: "Multihashing is one of those cryptographic tasks that's easy not to think about too much. This is unfortunate, because multihashing is a 2319 when cryptographers try to use hashes. As part of our goal to \"fix software, not bugs,\" Trail of Bits is introducing 2320, a pair of related hash …"
draft: false
---
<p class="synd-byline">From <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a> &middot; October 2, 2026 &middot; via Trail of Bits Blog</p>

<p>Multihashing is one of those cryptographic tasks that&#x27;s easy not to think about too much. This is unfortunate, because multihashing is a <a href="https://blog.trailofbits.com/2024/08/21/yolo-is-not-a-valid-hash-construction/#yolomultihash" target="_blank" rel="noopener">common stumbling point</a> when cryptographers try to use hashes.</p>

<p>As part of our goal to &quot;fix software, not bugs,&quot; Trail of Bits is introducing <a href="https://github.com/C2SP/C2SP/blob/main/sequencehash.md" target="_blank" rel="noopener">SequenceHash and its sister function SequenceMAC</a>, a pair of related hash constructions that bring secure multihashing to developers using hash functions other than Keccak. We hope SequenceHash and SequenceMAC will help cryptographers avoid attacks that take advantage of ambiguous input encodings. The specification is open source, and is now a <a href="https://github.com/C2SP/C2SP/blob/main/sequencehash.md" target="_blank" rel="noopener">part</a> of the Community Cryptography Specification Project (C2SP).</p>

<p>SequenceHash and SequenceMAC behave similarly to NIST&#x27;s <a href="https://csrc.nist.gov/pubs/sp/800/185/final" target="_blank" rel="noopener">TupleHash</a>, but have the advantage of not being tied to a single hash function. They also don&#x27;t require developers to implement fiddly computations that aren&#x27;t byte-aligned. Instead, SequenceHash and SequenceMAC work out of the box with nearly any secure cryptographic hash function you care to use, including SHA256/384/512, BLAKE, and RIPEMD. SequenceMAC supports keys 32 bytes or longer (up to the ridiculous limit of ${2}^{128}-1$ bytes).</p>

<p class="synd-source">Originally published by <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a>. Read the full story at <a href="https://blog.trailofbits.com/2026/10/02/sequencehash-multihashing-for-the-rest-of-us/">Trail of Bits Blog</a>.</p>

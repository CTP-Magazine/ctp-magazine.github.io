---
title: "After Binance, check what your signing systems can approve"
date: 2026-11-06T12:00:00+00:00
publisher: "Trail of Bits Blog"
feed: "Trail of Bits Blog"
topic: cybersecurity-privacy
class: "EXCERPT + LINK"
original_url: "https://blog.trailofbits.com/2026/11/06/after-binance-check-what-your-signing-systems-can-approve/"
site: "https://blog.trailofbits.com/"
teaser: "Binance's 2839 raises an operational question for every organization holding user funds: Can your security controls recognize when a valid signature grants an attacker wallet authority? If an organization only monitors transfers and ownership changes, it may miss the shift in wallet authority …"
draft: false
---
<p class="synd-byline">From <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a> &middot; November 6, 2026 &middot; via Trail of Bits Blog</p>

<p>Binance&#x27;s <a href="https://www.coindesk.com/business/2026/10/30/binance-arranges-usd6-34-billion-to-cover-losses-from-record-crypto-hack" target="_blank" rel="noopener">October 2026 security incident</a> raises an operational question for every organization holding user funds: Can your security controls recognize when a valid signature grants an attacker wallet authority? If an organization only monitors transfers and ownership changes, it may miss the shift in wallet authority until assets move.</p>

<p>Binance&#x27;s <a href="https://www.binance.com/en/support/announcement/detail/c5a8729a97ac486d963784d96c5642d7" target="_blank" rel="noopener">initial update</a> about the incident suggested that a compromised DevOps laptop allowed an attacker to access a service container and submit unauthorized withdrawals. Its <a href="https://www.binance.com/en/support/announcement/detail/d3306d9dca5243548c813b605e1d1751" target="_blank" rel="noopener">second update</a> reported additional breaches but no evidence that wallet private keys had leaked. In its <a href="https://www.binance.com/en/blog/community/3229153443759566763" target="_blank" rel="noopener">November 3 report</a>, Binance described a broader attack involving social engineering, misuse of an internal AI tool, stolen credentials, and unauthorized access to its wallet-signing service. The attacker nevertheless obtained valid signatures, illustrating a major risk: a compromised server with permission to request signatures can misuse a protected key without extracting it.</p>

<p>The attacker used an <a href="https://eips.ethereum.org/EIPS/eip-7702" target="_blank" rel="noopener">EIP-7702</a> delegation that allows a wallet to sign a standing instruction: &quot;Use this code when my account is called.&quot; Ethereum keeps that instruction in place until it is changed or cleared using the wallet&#x27;s key. That enabled <a href="https://www.trmlabs.com/resources/blog/north-korea-steals-usd-6-36-billion-from-binance-in-the-largest-hack-in-history" target="_blank" rel="noopener">repeated transfers</a>, including funds deposited after the first theft, without further signatures from Binance. Other Binance wallets were drained through ordinary signed transfers.</p>

<p class="synd-source">Originally published by <a href="https://blog.trailofbits.com/">Trail of Bits Blog</a>. Read the full story at <a href="https://blog.trailofbits.com/2026/11/06/after-binance-check-what-your-signing-systems-can-approve/">Trail of Bits Blog</a>.</p>

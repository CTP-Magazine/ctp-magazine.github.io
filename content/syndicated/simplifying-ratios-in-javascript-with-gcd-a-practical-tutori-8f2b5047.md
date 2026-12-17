---
title: "Simplifying Ratios in JavaScript with GCD: A Practical Tutorial"
date: 2026-12-17T14:46:54+00:00
publisher: "DEV Community"
feed: "DEV.to"
topic: computing
class: "EXCERPT + LINK"
original_url: "https://dev.to/ratiocalculatorr/simplifying-ratios-in-javascript-with-gcd-a-practical-tutorial-269f"
site: "https://dev.to/"
teaser: "A ratio such as 12:18 or 12/18 compares two quantities. We simplify a ratio by dividing both sides by the same number, so the relationship stays exactly the same while the numbers become as small as possible. In this tutorial we will write a small, reusable JavaScript function that simplifies any …"
draft: false
---
<p class="synd-byline">From <a href="https://dev.to/">DEV Community</a> &middot; December 17, 2026 &middot; via DEV.to</p>

<p>A ratio such as 12:18 or 12/18 compares two quantities. We simplify a ratio by dividing both sides by the same number, so the relationship stays exactly the same while the numbers become as small as possible. In this tutorial we will write a small, reusable JavaScript function that simplifies any integer ratio using the greatest common divisor (GCD).</p>

<p>Why simplify a ratio?</p>

<p>12:18, 6:9, and 2:3 all describe the same relationship. The simplest form, 2:3, is easier to read, compare, and reuse in code. Simplifying is useful when you display proportions, scale recipes or designs, reduce fractions, or normalise values before comparing them.</p>

<p>The key idea is simple: find the largest number that divides both parts evenly — the GCD — then divide both parts by it.</p>

<p>Step 1: Find the GCD with Euclid&#x27;s algorithm</p>

<p>Euclid&#x27;s algorithm repeatedly replaces the larger number with the remainder until the remainder is zero. The last non-zero remainder is the GCD.</p>

<p>function gcd (a, b ) {a = Math. abs (a ); b = Math. abs (b ); while (b!== 0 ) {const remainder = a % b; a = b; b = remainder; } return a; }</p>

<p>Let us trace gcd(12, 18):</p>

<p class="synd-source">Originally published by <a href="https://dev.to/">DEV Community</a>. Read the full story at <a href="https://dev.to/ratiocalculatorr/simplifying-ratios-in-javascript-with-gcd-a-practical-tutorial-269f">DEV Community</a>.</p>

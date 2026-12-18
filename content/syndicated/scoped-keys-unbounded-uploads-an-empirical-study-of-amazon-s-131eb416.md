---
title: "Scoped keys, unbounded uploads: an empirical study of Amazon S3 presigned URL authority in open-source code"
date: 2026-11-30T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Computer Science"
topic: technology-ai
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fcomp.2026.2020795"
site: "https://www.frontiersin.org/journals/computer-science/"
teaser: "Presigned URLs give holders temporary, credential-free access to objects in Amazon S3. The authority each URL carries is fixed in application code when the URL is generated, where bucket-policy audits and cloud posture scanners cannot see it. A POST upload policy with a loose key condition can let …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/scoped-keys-unbounded-uploads-an-empirical-study-of-amazon-s-131eb416/Belgrad-Museum-of-Science-and-Technology-Bull-computer-rack.jpg"
image_credit: "Александр Сигачёв"
image_license: "CC0"
image_source_url: "https://commons.wikimedia.org/wiki/File%3ABelgrad_-_Museum_of_Science_and_Technology_-_Bull_computer_rack.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/computer-science/">Frontiers Media</a> &middot; November 30, 2026 &middot; via Frontiers in Computer Science</p>

<p>Presigned URLs give holders temporary, credential-free access to objects in Amazon S3. The authority each URL carries is fixed in application code when the URL is generated, where bucket-policy audits and cloud posture scanners cannot see it. A POST upload policy with a loose key condition can let its holder write anywhere in a bucket, but how often this or any other form of over-grant occurs in real code has not been measured.</p>

<p>This study mined public GitHub code in eight programming languages and screened 621 extracted call sites, drawn as a random sample and a targeted sample of POST upload policies; 491 were eligible presigned-URL generation sites. Each eligible site was coded for key scope, key origin, authorization, credential type, upload size bound, and expiry.</p>

<p>No determinable POST policy allowed writes to arbitrary keys (0 of 164; 95% upper bound 2.3%). By contrast, 29.3% of determinable upload sites set no size bound: 19.6% of POST policies and 82.9% of PUT URLs. Among sites whose authorization could be determined, 59.3% had no resource-level check.</p>

<p>An independent second coder agreed with the coding on a subset of 80 sites (Cohen&#x27;s kappa 0.89–0.97 across fields). Tests on an owned S3 bucket reproduced all five authority patterns. The rates are unweighted across repository strata, describe public GitHub code, and cover only the sites whose visible code settles each question; depending on the dimension, 31% to 93% of sites could not be decided. Over-grant in presigned URLs therefore comes mainly from optional controls that developers omit, not from loose key scope.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/computer-science/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fcomp.2026.2020795">Frontiers Media</a>.</p>

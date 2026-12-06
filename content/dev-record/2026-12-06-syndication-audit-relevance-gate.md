---
title: "Syndication audit, relevance gate, duplicate cleanup"
date: 2026-12-06
summary: "Full syndication audit: 764 articles, 708 with images. Deterministic relevance scorer added to the image pipeline; retry-on-rewrite and cap fix; 4 duplicate leftovers removed."
---

- Syndication audit: 764 articles on disk, 708 with images (92.7%), 56 imageless — 50 with no usable cleared image (47 no match, 3 truncated downloads), 6 never attempted.
- Image hook wired: tools/fetch-feeds.py calls find_image_for_article for every new article at publish.
- Relevance scorer added to tools/fetch-images.py: deterministic text scoring between article and image; pass is a shared distinctive word or two-word phrase; generic words ignored; on fail, the next candidate is tried, maximum 3; no passing image leaves the article a text card. Scorer error records no_match and never fails the run.
- Full audit of attached images: 388 scored, 5 weak (score 0), flagged only, not stripped.
- Retry on rewrite and cap fix: IMAGE_CAP raised from 60 to 300 per run; cap-skips logged as skipped_by_cap and retried on the next run; a rewrite of an imageless page gets one fresh attempt unless its slug is logged no_match or download_failed.
- Feed-image fallback, last resort only: when no cleared (public-domain / CC0 / NASA) image matches, the source feed's own image may be used — stored in this repo, never hotlinked, credited to the source. The fallback never fires when the cleared search or the scorer errored.
- Duplicate cleanup: 4 pre-fix Bing duplicate leftovers removed (near-death experiences, Jake Barber, Geminid meteor shower, Mike Love); each twin carrying an image kept. The 4 existed only on local disk, never in the remote repo.

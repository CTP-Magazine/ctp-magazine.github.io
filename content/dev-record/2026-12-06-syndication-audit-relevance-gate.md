---
title: "Image pipeline overhaul: hook, relevance gate, retry and fallback"
date: 2026-12-06
summary: "Three image-pipeline implementations: automatic image attachment at publish, a deterministic relevance gate, and retry, cap and feed-image fallback. Full syndication audit and duplicate cleanup."
---

- Automatic image attachment: tools/fetch-feeds.py calls find_image_for_article for every new article at publish. Images come from Wikimedia Commons (public domain / CC0) first, NASA own-images as fallback; stored in the media repo, never hotlinked; visible credit lines on every card.
- Media repo: article images live in the separate repo CTP-Magazine/ctp-magazine-images, not in the portal repo — the site repo stays light, the images are served from their own repo, and the fetcher pushes them there without touching the site.
- Relevance gate: deterministic text scorer added to tools/fetch-images.py. An image passes only on a shared distinctive word or a shared two-word phrase between article and image; generic words ignored; up to 3 candidates tried; no passing image leaves the article a text card. A scorer error records no_match and never fails the run.
- Retry, cap and feed-image fallback: IMAGE_CAP raised from 60 to 300 per run; cap-skips logged as skipped_by_cap and retried on the next run; a rewrite of an imageless page gets one fresh attempt unless its slug is logged no_match or download_failed. When no cleared image matches, the source feed's own image may be used as a last resort — stored in this repo, never hotlinked, credited to the source; never when the cleared search or the scorer errored.
- Full syndication audit: 764 articles on disk, 708 with images (92.7%), 56 imageless — 50 with no usable cleared image (47 no match, 3 truncated downloads), 6 never attempted.
- Attached-image audit: 388 scored, 5 weak (score 0), flagged only, not stripped.
- Duplicate cleanup: 4 pre-fix Bing duplicate leftovers removed (near-death experiences, Jake Barber, Geminid meteor shower, Mike Love); each twin carrying an image kept. The 4 existed only on local disk, never in the remote repo.

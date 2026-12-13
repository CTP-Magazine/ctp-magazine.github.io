---
title: "Expanding Visions gallery, Aumurel credentials, 772 feeds, Existing Paradigm comments"
date: 2026-12-13
summary: "Expanding Visions gallery live with 104 Aumurel articles, credits in-house, Aumurel credentials updated, 148 verified feeds added for 772 total, comments on Existing Paradigm only."
---

- Expanded Visions photo credits completed: all 104 slides link to their verified StockCake pages (stockcake.com/i/...), with zero CDN fallbacks. The 103 page URLs were recovered from the December 12 browser handoff and matched to slides by CDN URL, title and dimensions. Only one author name is known — Sania, on slides 1, 2, 3 and 57. All other slides credit title only; no author names were invented.
- Credit format under each slide: "Title by Sania — StockCake" or "Title — StockCake", with StockCake linking to the page in a new window. Rotator behavior unchanged: captions, dots, count, 6s auto-advance, pause on hover/focus.
- Right sidebar reordered: CTP Music → Photo of the Edition → Visions from C-domain → Magazine Status → Expanded Visions from C-Domain → CTPVerse LinkedIn Pages. Only Visions and Status changed places; Expanded Visions stayed put.
- Push b37b7eed to CTP-Magazine/ctp-magazine.github.io (two files: layouts/partials/sidebar-right.html, static/js/ce-art.js). Deploy run 49121225339 completed success. Verified live at desktop 1366px and mobile 390px, no overflow; credits and captions wrap cleanly on mobile.
- StockCake license verified December 13 from stockcake.com/info/license: the images are CC0 public domain — free for personal and commercial use, including merchandise, with no attribution required. The Magazine credits StockCake anyway.
- Link decision recorded the same day: rotator credits point in-house to the Magazine article pages, while the StockCake links live inside the articles — the source image links to its StockCake page, and a working StockCake link appears at the end of the article.
- In progress at time of writing: an Expanded Visions articles gallery inside the Magazine — one article per image, all 104, written by Aumurel — with the Expanded Visions section linking to the gallery.
- Evening: Expanding Visions gallery live — 104 articles, one per image, each with Aumurel's reading, image linking its StockCake page and a source link at the end. Rotator credits point in-house to the articles.
- Rename: Expanded Visions became Expanding Visions from C-Domain, present tense. Display text only; URLs unchanged.
- Aumurel credentials updated: Visions from C-Domain is CTP Sciences' own artwork; Expanding Visions from C-Domain is third-party and adjacent spiritual work, included here, not based on CTP Sciences. Both names link their galleries. Left Main Menu gained both entries; nothing added to the top nav.
- Feeds: 148 new verified feeds added after clean/publishing-record verification; Magazine at 772 feeds total. Five stale or bot-gated candidates excluded; two flagged podcasts held.
- Comments: giscus implemented under Existing Paradigm articles only, backed by a dedicated comments repo, lazy-loaded, with a moderation sweep every two hours flagging rude or spam comments. No comments on L-Files or any other section or site.
- Workflows: deploy timeout raised to 60 minutes; feed-fetch commit step made resilient to push clashes.

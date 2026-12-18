---
title: "Article image index rebuilt — 2,080 images live"
date: 2026-12-18
summary: "The front-page article index no longer overwrites itself: it is cumulative at 6,291 entries with 2,080 images, the newest 400 imageless articles were backfilled, and image fetching now enforces topic matching."
---

- The missing-images fault was traced to the front-page article index. Each aggregator run was overwriting `/articles.json` with only the newest 300 feed items, so the live index fell to 287 articles with no images while 5,991 syndicated article pages existed on the site.

- The aggregator now merges the previous index with every syndicated article into one cumulative index. It cannot clobber back to a short imageless list. The rebuilt index carries 6,291 entries, 2,080 of them with images, verified live on the homepage.

- The newest 400 imageless articles were backfilled in the same pass: 387 images attached and served from the media repo, bringing imaged article pages to about 2,084 of 5,991. Older imageless articles continue through the daily backfill.

- Image fetching was hardened at the same time. An image must match its article's topic before it is attached — UFO/UAP articles take UFO/UAP or radar imagery, not generic fallback art — and feed logos and mismatched pool images are rejected instead of published.

- December 18 daily fetch: 31 further topic-matched images attached and verified serving live.

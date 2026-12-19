# Overview

CTP Magazine is the news portal of the CTPVerse. It curates space, consciousness, and the beyond from around the internet — daily, automatically, from 359 verified RSS feeds — and publishes them as a Hugo site on GitHub Pages at [ctp-magazine.github.io](https://ctp-magazine.github.io/).

## What the site is

- **A syndication portal, not a newsroom.** There is no staff and no original reporting desk. Every article arrives through the feed engine (Chapter 2), is illustrated by the image pipeline (Chapter 3), and is published as a page under `content/syndicated/`.
- **Thirty-four topics.** Every article belongs to one of thirty-four topics, from Amiga to Virtual Reality & Augmented Reality. Chapter 5 accounts for all thirty-four.
- **The L-Files.** Alongside syndication, the Magazine carries the L-Files archive — Resofactor's LinkedIn archive, December 2021 to December 2026 — and the UFO feed. See Chapter 6.
- **The CTP lens.** The Magazine's purpose is promoting the science and the terminology: defining the phenomena it covers — space, consciousness, near-death experiences, UFOs and UAPs — through Conscious Translational Physics. The CTPSci science section (Chapter 4) is the reference for that.

## Numbers, verified December 8, 2026

| Measure | Count |
|---|---|
| Verified RSS feeds | 359 |
| Articles on the live site | 1,073 |
| Articles with images | 932 |
| Topics | 34 |
| L-Files posts live | 6,282 (Dec 2021 – Dec 2022) |
| L-Files posts in the archive | 25,897 (Dec 2021 – Dec 2026) |
| Fetch cycle | Every 12 hours |

The article count is a snapshot: it moves every twelve hours as the fetcher runs. The live count is always in the Magazine Status module, which reads the served `/articles.json`.

## Clearance classes

Every feed belongs to one clearance class, which decides how much of its content the Magazine may publish:

| Class | Feeds | What the Magazine publishes |
|---|---|---|
| FULL TEXT | 44 | The full text, with attribution |
| ABSTRACT + LINK | 8 | The abstract, plus a link |
| EXCERPT + LINK | 307 | A short excerpt (capped at 200 words), plus a link |

Commercial feeds go out as curated links only: headline, a line or two, and the link — never full commercial text. Public-domain and openly licensed feeds are free to publish in full, with attribution. The classes are enforced by the fetcher, not by convention. See Chapter 11 for the editorial policy behind them.

## The pieces

| Part | Where it lives |
|---|---|
| Site source (Hugo) | `CTP-Magazine/ctp-magazine.github.io` |
| Feed engine | `tools/fetch-feeds.py` |
| Image pipeline | `tools/fetch-images.py` |
| Article images | `CTP-Magazine/ctp-magazine-images` (media repo) |
| Articles | `content/syndicated/*.md` |
| Topics | `content/topics/*.md` |
| Live article index | `articles.json` (repo root) → served `/articles.json` |
| Fetch report | `data/fetch-report.json` |
| Downloadable assets | `CTP-Magazine/downloadable-assets` |

## What this book does not cover

The Magazine is one of twelve CTPVerse sites. The operating system (CTP-EOS), the music portal (CTP Music), the networking site (CTPENN), the project tool (CTPETEAMS) and the rest have their own documentation. This book covers the Magazine only — and the shared pieces (themes, CTPCEA, the CTPVerse Sites rotator) only as they appear on the Magazine.

## December 19, 2026 state

772 feeds. Live index 8,372 entries, 2,610 imaged at last check; repo HEAD 2,988 imaged, deploy queued — the gap is Hugo deploy lag (~2.5h full build), not missing work. New since December 8: Staff page + menu link + CTP Magazine™ hero/faces, CTP is Disclosure page second in menu, CTP Era article with videos, Expanding Visions / Visions from C-Domain galleries, hourly LinkedIn posting + comment moderation. See Chapter 16. One-page changes deploy locally (`tools/build-page-local.py`, `[skip ci]`); never rebuild ~25,000 pages for one page.
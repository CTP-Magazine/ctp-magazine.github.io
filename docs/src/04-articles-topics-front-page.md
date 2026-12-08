# Articles, Topics & the Front Page

## Articles

Every syndicated article is one page under `content/syndicated/`, named from its title plus a short hash of its source link (Chapter 2). Each page starts with a block of settings — title, date, publisher, which feed it came from, its topic, its clearance class, and its picture details. When the engine rewrites a page, it keeps every setting it did not itself write, so a hand-added field is never stripped by a rewrite.

The body is the excerpt or abstract plus a byline and a source line linking back to the publisher. The card picture, when the article has one, comes from the image pipeline (Chapter 3) and is credited visibly.

![An article page on desktop: the wallabies story with its picture, the credit line under it, and the share row below the text. Screenshot taken December 6, 2026.](assets/screenshots/article-desktop.jpg)

*An article page, desktop. The picture ("OPEN SEA") carries the credit line underneath — "Image: Benoît Prieur — Public domain, via Wikimedia Commons". Below the text sits the "SHARE THIS:" row. The share buttons load from ShareThis; this render was taken offline, so the row shows the label only — on a connected browser the four buttons appear beside it. Screenshot taken December 6, 2026.*

![The same article page on a phone: masthead, hero, title, picture and credit line stacked in one column. Screenshot taken December 6, 2026.](assets/screenshots/article-mobile.jpg)

*The same article page on a phone (390 pixels wide). The masthead, hero, title, picture and credit line stack in one column; the sidebars move below the article. Screenshot taken December 6, 2026.*

## The article index: articles.json

The live index is built by a chain with four links:

1. Repo-root `articles.json`, written by `tools/regen-articles.py` from the article pages at the end of every fetch run.
2. A setting in `hugo.toml` tells Hugo to treat that file as its data — so the site generator can read it.
3. `layouts/index.articles.json` turns it into the served `/articles.json`.
4. `static/js/articles.js` fetches the served file in the reader's browser and draws the cards.

The chain has one weak link, fixed December 6: the fetch workflow's save step did not include `articles.json`, so the rebuilt file was thrown away at the end of every run and the served index went stale — 339 articles with pictures on the live file against 708 in the repo. The fix (regenerate, and add `articles.json` to the workflow's save list) is in Chapter 8.

## /latest/

`/latest/` lists every syndicated page, newest first within each topic group, with the groups sorted largest-first. Each group is a module titled like "Space / Astronomy — N stories" with a full list of its items. There is no pagination on `/latest/` and no Show More control — verified by a search of the whole site. The only control is a List/Grid view toggle.

![The /latest/ page on desktop: the List/Grid toggle, then the master list — "LATEST ARTICLES — 760 STORIES" — and the first group, "AGGREGATOR & TOPIC-SEARCH FEEDS — 230 STORIES", with every story listed in full. Screenshot taken December 6, 2026.](assets/screenshots/latest-desktop.jpg)

*/latest/, desktop. The page lists every story in full — the master list of 760, then each topic group with its own count — and there is no Show More button anywhere; you scroll through the whole thing. The count says 760 here because the screenshot was taken December 6, 2026, from a local build; the live site now shows 1,073 stories. Screenshot taken December 6, 2026.*

![The /latest/ page on a phone: the same grouped modules stacked in one column. Screenshot taken December 6, 2026.](assets/screenshots/latest-mobile.jpg)

*/latest/ on a phone (390 pixels wide). Same grouped modules, stacked in one column. Screenshot taken December 6, 2026.*

## The front page

The homepage carries the hero rotator (Chapter 10), the Latest Articles module, and the sidebar modules. The Latest Articles module is drawn in the browser by `articles.js` from the served `/articles.json`, with Previous/Next buttons and a "Page N of M" label. The page size is not fixed: it starts at 10, never drops below 4, never goes above 60, and grows on its own (never shrinks) so the centre column fills down to the bottom of the right column, recalculated when the window is resized or the view changes.

## The status module

The Magazine Status module in the right sidebar reports five numbers live:

| Row | Source |
|---|---|
| Feeds | Live count from `data/fetch-report.json`; falls back to the value from the last build if the fetch fails |
| Updates | "Articles updated every 12 hours" |
| Articles | Live count from `articles.json` ("Loading…" until loaded) |
| Coverage | All 34 topic names |
| Publisher | "CTP Energy" |

The Articles row is only as fresh as the served `articles.json` — see the weak link above.

![The Magazine Status module in the right sidebar: Feeds, Updates, Articles, Coverage and Publisher rows. Screenshot taken December 6, 2026.](assets/screenshots/status-module.jpg)

*The Magazine Status module. Feeds reads the live fetch report — the "129 verified RSS feeds" here is the offline fallback this render fell back to, because the report could not be fetched while the screenshot was taken; on a connected browser the row shows the live count, 359. Articles reads `articles.json` and shows 1,073. Coverage lists all 34 topics. Counts move every twelve hours, so this is a dated snapshot. Screenshot taken December 6, 2026.*

## Search & discovery

Search runs in the reader's browser, in `static/js/articles.js`. The page downloads the served `articles.json` once, sorts the list newest-first, and draws the cards. Typing in the search box filters on every keystroke: a case-insensitive match on the article title only. The sidebar Topics menu and Tags cloud filter the same already-downloaded list by the article's topic — no new download. Two rules apply: in the All Topics view only, at most 4 arXiv preprint cards are shown (topic views are uncapped), and thumbnails appear only when the article carries a cleared picture. If the download fails, the list shows "The latest articles are loading — please refresh in a moment."

## The CTPSci science section

The Magazine's purpose is promoting the science and the terminology: defining the phenomena it covers through Conscious Translational Physics, and recording what CTP contributes to each. The section is live at `/ctpsci/`: 34 accordion sections, one per topic in the same alphabetical order as the sidebar, including NBIC. Each section carries the topic's phenomena defined in lexicon terms, and what CTP contributes toward each one, following the accordion pattern already on the CTPVerse site (Phase I archive). Where the science has not yet published an application, the section says so plainly instead of inventing one.

The page opens with a hero rotator — the three-orbs image, with the CTP Magazine lockup — built the same way as the homepage and topic rotators (Chapter 10). The left sidebar module is now "CTPSci & C-domain Topics": 34 links in the form "CTP: Topic" pointing to the page's anchors. The `CTP:` prefix marks where CTP explains its own accounting exclusively; CTPSci topics are not part of the aggregate or syndication. The module above it in the sidebar is "Existing Paradigm" — the world-paradigm syndication, content from around the world that doesn't know about CTP.

![The CTPSci sidebar module, "The Science · CTP Sci", in the left sidebar of the homepage. Screenshot taken December 6, 2026.](assets/screenshots/ctpsci-sidebar.jpg)

*The CTPSci sidebar module as it stood December 6, 2026 — "The Science · CTP Sci". The module is now "CTPSci & C-domain Topics" with CTP:-prefixed links, and the full 34-section page at /ctpsci/ is live. Screenshot taken December 6, 2026.*

The terms come from the CTP lexicon, compiled from Resofactor's and Drazen Premate's published words; no term is paraphrased from a voice transcript and none is invented. The core terms:

- **CTP — Conscious Translational Physics.** The science underneath space-time and its topographies; post-relativistic.
- **C-domain.** The spiritual domain, not visible from the physical realm, named from the first letter of Consciousness. A hyper-dimensional, non-physical realm where C-energy Units operate, independent of physical laws.
- **C-energy Units.** The basic building blocks of the C-body and all other C-energies in the C-domain — the units that make thinking. The correct term; never "senior units".
- **C-body.** Our spirit. It operates in the C-domain the way our physical body operates in the physical world.
- **T-energy Units (Translational).** They translate the "thoughts" of C-energy Units into vibrations of the physical worlds — "the printer cables of the C-world".
- **CTP Energy Cycle™.** The process of energy and information transfer between the C-domain and the P-domain via T-energy Units.
- **P-domain / P-energy.** The physical world, and the atoms and physical energies C-energy Units appear as there.

CTPSci is the science section. CTP-PSY is a separate thing — the music and psy portal site — and the two must not be confused.

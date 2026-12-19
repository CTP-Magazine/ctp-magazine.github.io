# Known Gaps

The gaps, stated plainly. Each one is either decided and owed, waiting on a decision, or waiting on a back end.

## Live status (dynamic — never hardcoded)

The table below is fetched from the live site when this page loads (`docs/live-status.js`, same origin, `cache: no-store`, auto-refresh every 5 minutes). Article counts, imaged/imageless totals, newest-100 coverage, and key page availability are computed from the live `/articles.json` and live page checks at view time — they cannot go stale in this document. If the fetch fails, the panel says so instead of showing old numbers.

<div id="ctp-live-status"><p><em>Loading live status…</em></p></div>

## The aggregator topic-page gap

230 articles carry `topic: aggregator` and 95 carry `topic: general`, but there is no `/topics/aggregator/` page — it 404s — and only the 20 topic pages exist. The articles are live and listed under `/latest/`; they just have no topic page of their own. The fix needs Resofactor's call.

## The 50 unmatchable articles

50 articles have no picture under the licence gate: 47 with no Commons match, 3 with truncated downloads. They are never re-run, by Resofactor's rule (Chapter 3).

## The 5 weak pictures

Five attached pictures scored 0 on the word checker (Chapter 3) and are flagged only. Whether they are stripped is Resofactor's call.

## Two articles only on local disk

Two articles exist only on the local checkout — Penrose quantum consciousness and the UAP materials / Congress piece — and are not in the live repo. They are not duplicates and they stay; they need pushing.

## The Club CTP sidebar tiers

The right sidebar's Club CTP module still shows the old tier names (Bronze, Silver, Gold). The current tiers are Explorer Free, Member $5 a month, Premium $15, Patron $50, Founder's Circle Custom. The module needs updating to the current names.

## Hero width and height labels

The homepage hero's width and height labels for slides 3–8 still carry the original source dimensions (for example 1920×1920 for the Helix), not the actual 1920×1080 file dimensions (Chapter 10).

## The ShareThis disclosure line

The privacy disclosure line for ShareThis is still owed: exact wording shown for approval, then pushed (Chapters 7 and 12).

## The black-or-white title

Making the Magazine title black-or-white by contrast was floated December 5. The recommendation is to keep the colored title with the negative box. Undecided (Chapter 9).

## LinkedIn — live, image download fixed December 19, 2026

The Magazine LinkedIn poster is live (hourly posts, comment monitor — Chapter 16). December 19, 2026 the hourly post failed because Python `urllib` through the proxy truncated GitHub Pages image bodies; the poster now downloads curl-first with retries and byte verification, and moves to the next article instead of losing the hour if an image still fails.

## The UFO tranche audit fixes

The tranche audit found count and agency mismatches in several of the 8 tranches (Chapter 6). The fixes are decided and owed on both CTPIDM and Space Systems.

## L-Files 2023

The 2023 set (4,427 files on disk) follows the live 2021–2022 set at one year a week, after the December 8 credit reset (Chapter 6).

## The Dev Record convention

Dev Record entries and the Friday articles only get an update when something major was done to the site. Small fixes can be mentioned in passing, but stylesheet edits and other minor work do not need logging. Entries are flat facts, no hype.

## December 19, 2026 gaps

- Imageless backlog: see the live-status table at the top of this chapter — the count is computed from the live index at view time, never hardcoded here. The image pipeline runs 6-hourly, batch 400, newest-first, with the December 19, 2026 sync/materialise permanent fix (Chapter 3). Top cards are the priority.
- Magazine Pages deploy decision still owed: stay on workflow builds (~2.5h) or switch to a legacy/gh-pages built tree after one full local build + full-tree push, making single-page local deploys live immediately. Do not switch without Resofactor's word.
- X lane: posting blocked (403 bot wall); drafts logged, post only from a signed-in @resofactor browser.
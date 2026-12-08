# The Feed Engine

The feed engine is the program that runs the Magazine's newsroom. Its file is `tools/fetch-feeds.py`. It reads 359 verified RSS feeds, turns each new item into an article page, and runs every twelve hours. Nothing is typed by hand.

## The cycle

Each run does six things, in order:

1. **Fetch.** Each feed is downloaded — up to three tries, with a 20-second limit per try and a 2 MB size cap. If a feed address returns a web page instead of a feed, the run rejects it rather than trying to read it as news.
2. **Read.** The feed's items are read out: title, link, description, and date. Both RSS and Atom feeds work.
3. **Deduplicate.** The same story must never get a new file every run (see below).
4. **Write.** New items become article pages under `content/syndicated/`. Each page starts with a block of settings — title, date, publisher, which feed it came from, its topic, its clearance class, and its image details. When an existing page is rewritten, the engine keeps any settings it did not itself write, so a hand-added field is never stripped by a rewrite.
5. **Illustrate.** Each new article is handed to the image pipeline (Chapter 3).
6. **Regenerate.** At the end of every run, `tools/regen-articles.py` rebuilds `articles.json` from the article pages. If that rebuild fails, the fetch itself still counts as done — a broken index must never lose a day's news.

## The schedule

The fetch workflow is `.github/workflows/fetch-feeds.yml`. It runs at 03:00 and 15:00 UTC every day, and can also be started by hand. It is deliberately offset from the aggregate schedule (00:00 and 12:00 UTC) so the two jobs never collide.

## Deduplication

Bing News items arrive disguised: their links are `apiclick.aspx` addresses carrying tracking tokens and the real destination hidden inside a parameter. The engine unwraps each link to its real destination and strips the tracking, then names the file from the title plus a short hash of that destination. Two items pointing at the same story get the same name, so the second is recognised as a duplicate of the first.

The engine also checks against the pages already on disk, so a story already published is never re-filed under a new name. Two cleanups removed the duplicates that predated this fix — 41 files in December 5, 4 more on December 6 — and both are recorded in `tools/dedup-cleanup-dec5.txt` and `tools/dedup-cleanup-dec6.txt`.

## Clearance classes in practice

The engine enforces the three classes from Chapter 1:

- **FULL TEXT:** the full item body is kept. Pictures inside full-text bodies are kept only for publishers on the approved list (for example PLOS, whose content is CC-BY).
- **ABSTRACT + LINK:** the abstract is kept, capped at 2,000 characters, plus the link.
- **EXCERPT + LINK:** the description is stripped of formatting and cut to 200 words, plus the link.

The engine reads no picture information from the feeds at all — no enclosures, no media tags. Every card image comes from the image pipeline's own search (Chapter 3), never from the feed.

## The fetch report

Every run writes `data/fetch-report.json`: when the run happened, how many feeds ran, how many succeeded, how many failed, and the error for each failure. The Magazine Status module reads this file live for its Feeds count. The latest full report at the time of writing (December 5, 19:12 UTC) reads: 220 feeds total, 207 succeeded, 13 failed, 621 pages written, 0 pages removed. The feed list grew to 359 feeds on December 7, 2026; the live count is in the Magazine Status module.

## Feed health & failure handling

One bad feed never stops the run. That is the rule, written in the engine's own documentation: feeds that still error — blocked, not found, timed out, bad formatting, a web page instead of a feed — are failed but not fatal. They are skipped, logged, and their existing pages are left in place.

Concretely:

- Each feed is handled on its own. A failure is added to the run's failed list and the run moves on to the next feed.
- A feed also fails if it downloads fine but contains no items, or no usable items.
- Inside the downloader, only blocked-access responses (403, 406, 415) get a retry with different request headers; other errors stop immediately. Retries wait 2, then 4, then 6 seconds.
- Failures are recorded three ways: printed in the run log, listed in the `failed` array of `data/fetch-report.json`, and the run's exit code is failure only if zero feeds succeeded.
- A failed feed is simply tried again on the next scheduled run. There is no retry between runs inside the program.
- **Archive policy: published pages are never deleted.** Once a page is published it stays — so a failed feed's existing pages remain live. The December 5 and 6 duplicate cleanups were explicit one-time exceptions to this policy, ordered by Resofactor.

The latest report's 13 failures were: NASA Science — Photojournal (no items parsed); seven arXiv feeds (five blocked with 403 Forbidden, two with no items parsed); AmericaSpace (no items parsed); Space Daily and Undark Magazine (403 Forbidden); Everyday Astronaut (returned a web page, not a feed). The arXiv 403s are the feed blocking the engine's requests; the advice recorded December 5 is to drop none of the feeds and keep all eight arXiv feeds.

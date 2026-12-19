# The Image Pipeline

The image pipeline attaches a picture to every article that can have one. It is three pieces of work from December 5–6, 2026: the hook, the relevance gate, and retry with a feed-image fallback. Together they are the reason the Magazine's cards carry images without a human checking each one.

## 1. The hook: pictures attached at publish

When the feed engine publishes a new article, it calls the image picker for that article right away. The picker searches Wikimedia Commons first for a public-domain or CC0 image — one anyone may use freely — with NASA's own images as fallback. The image is downloaded, shrunk to a sensible size, stored in the media repo (`CTP-Magazine/ctp-magazine-images`), and referenced from the article. It is never hotlinked — the Magazine serves its own copy, so a picture cannot vanish because the source site moved it. A visible credit line names the source on the card.

The rule is absolute: **every feed and syndication engine gets automatic image attachment wired in at build time.** Never land a batch of new articles without pictures and burn credits on an after-the-fact backfill.

## 2. The relevance gate: the word checker

The picker does not trust the search alone. Before an image is accepted, a checker compares the words in the article title and topic against the words in the image's title, description, and categories. It is plain word matching — no AI, no credits. An image passes only on:

- one shared distinctive word (four letters or more), or
- one shared two-word phrase where both words are distinctive, or the phrase is a known subject phrase such as "night sky", "dark sky", or "full moon".

Common words are ignored — star, photo, display, bright, space, science, nasa, sky, night, light, day, show, future, and the rest. Short words are allowed only when they are distinctive: `ufo`, `uap`, `sun`, `esa`.

On a fail, the next candidate is tried, up to 3 in total. If none passes, the article stays a text-only card, recorded as `no_match`. If the checker itself errors, that is also recorded as `no_match` and never stops the run.

The gate was built because the first version of the picker attached wrong pictures. A Geminid meteor-shower article got a U.S. Army BRIGHT STAR weapons-demonstration photo — a score of zero. A full audit of the 388 attached images found only 5 weak ones (score 0), flagged only, never stripped:

| Article | Picture attached |
|---|---|
| The Geminid meteor shower has begun | U.S. Army BRIGHT STAR 25 weapons demonstration photo |
| This bullet-stopping metal foam could make cars dramatically safer | A warning sign on a tree |
| A plan to light up the night with space mirrors | "Night light ball" image |
| Trump's Era of Space Colonization | Landsat-6 ground system diagram |
| Where does consciousness begin? | A CD promo cover |

Whether those five are stripped is Resofactor's call. The audit flags; it never strips.

## 3. Retry, cap, and the feed-image fallback

**Retry on rewrite.** When an imageless page is rewritten, it gets one fresh attempt at a picture — unless its record says `no_match` or `download_failed`. The 47 no-match and 3 download-failed articles from the December 5 backfill are never re-run, by Resofactor's rule.

**Cap.** No run tries more than 300 pictures (raised from 60). When the cap is hit, the skipped articles are logged as `skipped_by_cap` and are tried again on the next run — a skip says nothing about the article, so it stays eligible.

**Feed-image fallback, last resort only.** When no freely usable image matches, the source feed's own picture may be used — the one the feed itself attached, or the first picture in the entry. It is downloaded, shrunk, stored in the repo, never hotlinked, credited visibly ("Image: Publisher — Source image, via Publisher"), and logged as a feed image. The cleared-first order stands: a feed picture never replaces or outranks a freely usable match, and the fallback never fires when the cleared search or the word checker errored. In audit mode, feed pictures are recorded as unscored, never weak.

## Mobile versions: 800px and 400px

A phone on slow data should not download the full 1200px picture. Alongside each 1200px article image, the fetcher also writes an 800px mobile version and a 400px thumbnail version into the media repo — same base name, with `-800` / `-400` before the extension. The templates serve all three through `srcset`, so the browser picks the smallest file that fits the screen: the phone gets the small file automatically, the desktop gets the full one. The one-off backfill for the existing pictures is done: the media repo holds 715 base images, 715 `-800` versions and 715 `-400` versions — every picture in all three sizes, verified December 6, 2026.

The pattern is already on the site elsewhere: hero pictures ship 1920×1080 with an 800×450 mobile version, topic heroes ship `hero.jpg` with `hero-800.jpg`, and the CE Entity carousel ships 400px versions for phones.

## The licence gate

Public domain or CC0 only (Wikimedia Commons), NASA's own images as fallback; never AI images, never hotlinks. The December 6 amendment adds the feed-image fallback above, scoped to the syndication engines. The UFO feed stays cleared-only. Visible credit lines in the article text stay — that is best practice, and alt text or a mouse-over alone is not enough for CC-BY attribution.

## The log

Every decision lands in `tools/image-log.json` (528 entries as of December 8): successful attachments are reused, `no_match` and `download_failed` are never searched again, `skipped_by_cap` is tried again next run. Audit mode writes `tools/image-audit.json` — flags only, never strips.

## Numbers, verified December 8, 2026

1,073 articles on the live site, 932 with pictures (86.9%). 61 articles cannot be matched under the licence gate — 58 with no Commons match, 3 with truncated downloads — and are not re-run, by rule.

## Permanent fix — December 18–19, 2026 (read this first)

Root causes of imageless homepage cards returning: (1) `aggregate.py` blanks `image: ""` for uncleared publishers by design; (2) `fetch-feeds.py` takes 3 items/feed vs the aggregator's 25/feed, so high-volume entries never got a page and could never get an image; (3) the local pipeline tree held 2,057 syndicated pages while Actions had written 9,475, so it reported 5 imageless and declared success while top cards were blank; (4) urllib truncates large bodies through the proxy (8.3MB index at ~2.9MB; LinkedIn image downloads likewise).

The permanent path is `tools/image-pipeline-run.py`, run every 6 hours, batch 400 (1,600/day capacity vs ~300/day inflow): sync syndicated pages + image log from the live repo first; materialise a page for newest imageless index entries that have none; relevance gate (topic pool off unless explicitly enabled, feed logos rejected, UFO/UAP strict); push images to the media repo FIRST and verify every URL serves; merge into the union of live + repo-HEAD `articles.json` (never shrink entries or image count — abort if it would); push pages + index + log; fail loudly if nothing attached while imageless remain. Index fetches use curl with retries. A lockfile prevents overlapping runs. **Never hundreds imageless again; image must match topic; verify on the live homepage cards, not the run log.**
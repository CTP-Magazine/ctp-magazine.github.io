# L-Files & the UFO Feed

## The L-Files

The L-Files are the LinkedIn archive: Resofactor's posts from December 2021 to December 2026, integrated into the Magazine. 6,282 posts are live — December 2021 and 2022 — of 25,897 in the full archive, plus about 240 articles. The source is the official LinkedIn export. The remaining years follow at one year a week; the 2023 set (4,427 files on disk) is next.

The archive lives at `/l-files/`, under `content/l-files/posts/` by year and month. The default theme for the L-Files is `eos`. The sidebar Tags module is not to be touched. The L-Files are also the source of the Magazine's hero slide 2 (Chapter 10).

## The UFO feed

The UFO feed is the shared syndication engine that carries UFO and UAP stories with images, running on CTPIDM and Space Systems. Its script is `aggregate-ufo.py` (identical on both sites). The Magazine's UFOs & UAPs (CTPcraft) topic draws from the same syndication stream.

### How it works

1. **Aggregate.** The script gathers the UFO feeds, removes duplicates, and writes `data/ufo_feed.json`.
2. **Attach a picture.** Once the list is final, the script attaches one picture per feed item — the same principle as the Magazine hook (Chapter 3). Cap: 10 attempts per run. A `--no-images` switch turns picture attachment off entirely.
3. **Render.** The template renders a 120px thumbnail plus a visible credit line, only when an item carries a picture.

### Licence and relevance

Commons public-domain / CC0 first, NASA own-images fallback. **Never the source feed's own images** — the UFO feeds are commercial excerpt-and-link, so the UFO feed stays cleared-only; the feed-image fallback from Chapter 3 does not apply here unless Resofactor says otherwise.

The Magazine's deterministic word checker is ported into `aggregate-ufo.py`, with an added same-name guard: a pass resting entirely on one adjacent two-word phrase, where the picture's data marks a historical document or record, is rejected. It was added because the plain checker alone did not reject a portrait of a different Richard Beckwith on a Tranche 8 story — "richard beckwith" is a genuine shared phrase. Residual gap: a same-named portrait of a different person would still pass.

### Storage

Images are stored in each site's own repo — `static/assets/ufo-feed/<slug>/<file>.jpg`, maximum 600px wide — never hotlinked. The log is `data/ufo-image-log.json`.

### Workflow steps owed

In `.github/workflows/ufo-feed.yml` on both sites: a `pip install Pillow` step (required — without it every attempt records failed in Actions, soft-fail, no 404s), and the commit-step git-add extended to `data/ufo_feed.json`, `data/ufo-image-log.json`, and `static/assets/ufo-feed/`. Timing warning: until the workflow step lands, staged images are discarded at run end while `data/ufo_feed.json` still references them, so new thumbnails 404 and the image log does not persist. The workflow runs 00:00 and 12:00 UTC.

## The UFO UAP tranche section

The tranche section is live on CTPIDM and Space Systems: 8 tranches from May 8 to November 20, 2026, 521 files. A tranche audit (December 2026) found count and agency mismatches in several tranches; the fixes are decided and owed — see Chapter 14.

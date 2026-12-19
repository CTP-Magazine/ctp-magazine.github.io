# Running the Site

## The workflows

Three workflows run the Magazine, all in `.github/workflows/`:

| Workflow | Schedule | Job |
|---|---|---|
| `fetch-feeds.yml` | `0 3,15 * * *` (03:00 and 15:00 UTC), plus `workflow_dispatch` | Fetch the 359 feeds, write new pages, attach images, regenerate `articles.json` |
| `aggregate.yml` | 00:00 and 12:00 UTC | The aggregate run the fetch schedule is offset from |
| `hugo.yml` | On push to `main`, plus `workflow_dispatch` | Build the Hugo site and publish to GitHub Pages |

## The fetch workflow's missing steps (cafe checklist)

The fetch workflow works, but three steps are still owed — they can only be added through the GitHub web UI, because workflow files cannot be pushed through the API. The full checklist is in `tools/fetch-images-workflow-step.md`:

1. **Secret `CTP_MEDIA_PUSH_TOKEN`** — a classic personal access token, repo scope, with write access on `CTP-Magazine/ctp-magazine-images`.
2. **`pip install Pillow` step** — required. Without it every image attempt records failed in Actions.
3. **Media push step** — set to run even when earlier steps fail. It clones the media repo with the token and pushes `tools/image-store/images/`. Until this lands, new articles carry picture addresses that 404.
4. **Save step's file list extended** to `content/syndicated/ data/fetch-report.json articles.json tools/image-log.json` — this is also the fix for the stale `articles.json` (Chapter 4).

The same pattern applies to the UFO feed workflow on CTPIDM and Space Systems (Pillow step plus git-add for `data/ufo_feed.json`, `data/ufo-image-log.json`, `static/assets/ufo-feed/`).

## The book's workflow step (also cafe)

The CTP-EOS workflow builds its mdBook and merges the output into Hugo's `public/docs/` before the Pages upload, so one deployment serves the site and the book. The Magazine's `hugo.yml` does not have that step yet. Until it is added through the web UI, the book is built locally with mdBook and its output copied into `static/docs/` and pushed with the site source. The book source lives in `docs/` (`book.toml` + `src/SUMMARY.md`); rebuild it with `python3 docs/extract-themes.py` after any theme change, then `mdbook build docs`.

## Secrets

| Secret | Purpose |
|---|---|
| `CTP_MEDIA_PUSH_TOKEN` | Write access on the media repo, for the media push step |

No other secret is needed to run the site. Mailbox setup and API keys for LinkedIn live outside this repo.

## Counts & verification

The rule for every number on the site: **verify the served value, not the repo copy.** A logo is only done when the served URL's hash matches. A count is only done when the served file says it. Concretely:

- Article count: read the served `/articles.json`, not the repo's `articles.json` and not the file count on disk. The three can disagree (Chapter 4).
- Feed counts: read the served `data/fetch-report.json` (the Status module does this live).
- A pushed file is only live when the served URL returns it. GitHub Pages caches for up to 10 minutes (`max-age=600`); a re-check after a cache lag is normal, not a failure.
- Check renders at desktop width and at 390px mobile width. Long URLs and links must wrap; nothing may run off the page.

## The daily rhythm

- **03:00 / 15:00 UTC:** the fetch workflow runs (12-hour cycle).
- **00:00 / 12:00 UTC:** the UFO feed workflow runs on CTPIDM and Space Systems.
- **Daily:** the Boardy report and the reply watches (see the outreach loop; not part of this site).
- **Fridays:** Dev Record entries and Friday articles — major work only.
- **Cafe days:** laptop session work — workflow files, sign-ins, LinkedIn message content, and anything needing the GitHub web UI.

## December 19, 2026 operations

- Image pipeline: every 6 hours, batch 400, `tools/image-pipeline-run.py` (Chapter 3 permanent fix). No media-push token needed for this path.
- LinkedIn: hourly Magazine post 08:00–19:59 ET + hourly comment monitor (Chapter 16). Curl-first image download; failed image moves to next article, un-seen.
- One page: local build + `[skip ci]` deploy only. Full Hugo workflow ~2.5h; check the run's job steps and the live URL — a stuck/in-progress run is not a live deploy.
- RSS/XML parsers preserve paragraph structure and auto-clean spacing/punctuation/boilerplate/URLs — never flatten an article into one wall of text.
- Content never past the lowest homepage column; every article URL clickable in a new window; image + article files pushed in the same run.
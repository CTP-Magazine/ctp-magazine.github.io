# Magazine image step — workflow changes (OPTIONAL since Dec 18, 2026)

## Permanent path (Dec 18, 2026) — no token needed
Articles can no longer strand imageless or 404: (1) in GitHub
Actions without CTP_MEDIA_PUSH_TOKEN the hook QUEUES images
(status queued_media_push) instead of writing a media URL whose
file would die with the runner; (2) the Muse cron
magazine-daily-image-fetch runs tools/image-pipeline-run.py daily
(batch 400): fetch -> push media repo -> verify every URL 200 ->
merge live cumulative articles.json (never shrinks) -> push
Magazine. It fails loudly if attached=0 with imageless remaining.
Topic-image pool is DISABLED in code (generic/mislabelled, score-0
bypass) until rebuilt+verified (CTP_ENABLE_TOPIC_POOL=1).
The workflow secret/step below is now only an optimisation to
attach images inside the 12h fetch itself; it is NOT required
for articles to get images. If Resofactor wants it, one screen:
Magazine repo Settings > Secrets and variables > Actions > New
repository secret CTP_MEDIA_PUSH_TOKEN (classic PAT, repo scope),
then paste the step in section 2 into fetch-feeds.yml and change
the git-add line in section 3.

`tools/fetch-feeds.py` now calls the image hook in-process: every NEW
article written by the fetcher gets a public-domain/CC0 image attempt
(cap 60 per run, best-effort, outcomes in `data/fetch-report.json`).
The hook stages the image file under `tools/image-store/images/<slug>/`
and writes the image fields into the article `.md` — but it pushes
nothing. Two workflow-file changes are needed to close the loop. The
API token cannot push workflow files, so these go in through the
GitHub web UI on `.github/workflows/fetch-feeds.yml`.

## 0. Prerequisite — a token secret for the media repo

The workflow's built-in `GITHUB_TOKEN` can only write to the Magazine
repo itself, not to the media repo. Create a secret first:

- Magazine repo → Settings → Secrets and variables → Actions →
  New repository secret
- Name: `CTP_MEDIA_PUSH_TOKEN`
- Value: a classic personal access token with `repo` scope (write
  access to `CTP-Magazine/ctp-magazine-images` — the same access the
  local `push_files.py` runs use).

## 1. Install Pillow — DONE in code (Dec 18, 2026), workflow step optional

`fetch-images.py` downscales with PIL. The workflow is stdlib-only
Python and does not install it, and the push token lacks the
`workflow` scope to add an install step (GitHub API returns 404 on
the tree). So as of Dec 18, 2026 `fetch-images.py` bootstraps Pillow
itself: if the PIL import fails it runs `pip install Pillow` into the
running interpreter and imports again, falling back to storing source
bytes as-is only if that fails. Verified in a Pillow-less venv.
The cleaner workflow step below can still be added via the web UI
when convenient (it makes the bootstrap a no-op), after the
`Set up Python` step, before `Run feed fetcher`:

```yaml
      - name: Install image tool dependency
        run: pip install Pillow
```

## 2. Push staged images to the media repo

Add after `Run feed fetcher`, before `Commit syndicated pages if
changed`. Runs even if the fetch step fails (`if: always()`), so
staged images are never stranded in a dead runner:

```yaml
      - name: Push staged images to media repo
        if: always()
        env:
          MEDIA_TOKEN: ${{ secrets.CTP_MEDIA_PUSH_TOKEN }}
        run: |
          if [ ! -d tools/image-store/images ] || [ -z "$(ls -A tools/image-store/images)" ]; then
            echo "No staged images — nothing to push."
            exit 0
          fi
          git clone --depth 1 "https://x-access-token:${MEDIA_TOKEN}@github.com/CTP-Magazine/ctp-magazine-images.git" /tmp/media-repo
          cp -r tools/image-store/images/. /tmp/media-repo/images/
          cd /tmp/media-repo
          git config user.name "CTP Magazine feed fetcher"
          git config user.email "actions@github.com"
          git add -A images/
          if git diff --cached --quiet; then
            echo "No new images — nothing to push."
          else
            git commit -m "Add images for syndicated articles ($(date -u +%Y-%m-%d\ %H:%M\ UTC))"
            git push
          fi
```

Until this step lands, new articles will carry image URLs that 404
(the `.md` references the media-repo Pages URL, but the file is only
staged in the runner). The step must land together with, or before,
the first fetch that runs with the hook — otherwise the first batch of
image URLs points at files that were never pushed.

## 3. Commit step — stage articles.json and image-log.json too

The fetcher rebuilds `articles.json` (via `regen-articles.py`) and the
hook merges outcomes into `tools/image-log.json`, but the commit step
currently stages only `content/syndicated/` and
`data/fetch-report.json` — so both files change in the runner and are
then discarded. This is the articles.json git-add fix already owed
since Dec 5. Change the one line in `Commit syndicated pages if
changed` from:

```yaml
          git add -A content/syndicated/ data/fetch-report.json
```

to:

```yaml
          git add -A content/syndicated/ data/fetch-report.json articles.json tools/image-log.json
```

## 4. Relevance check — no new workflow step needed

`fetch-images.py` now scores every candidate against the article
title + topic before attaching (relevance gate, Dec 6, 2026). It ships
inside `fetch-images.py`, so it needs NO new workflow step and NO new
secret. The Pillow install in step 1 above still applies — the gate
runs in the same process as the hook. Rejected candidates are recorded
in the fetch report as `images_rejected_weak_match` and in
`tools/image-log.json` with `no_match_reason: "weak_match"`.

## 5. Retry-on-rewrite, cap 300, feed-image fallback — no new workflow step needed

Dec 6, 2026, all three ship inside `fetch-images.py` /
`fetch-feeds.py`, so they need NO new workflow step and NO new secret.
The Pillow install in step 1 above still applies.

- **Retry on rewrite:** a rewrite of an imageless page gets one fresh
  image attempt — unless the log already records `no_match` /
  `download_failed` for the slug (the Dec 5 unmatchable set is never
  re-run). **Cap 300/run** (was 60): the latest report wrote 621 pages
  in one run, so 60 covered under 10% of a run. Cap-skips are now
  recorded in `tools/image-log.json` with status `skipped_by_cap`,
  so they are retryable and auditable instead of invisible.
- **Feed-image fallback** (Resofactor's decision, Dec 6): only after
  Commons + NASA return no passing candidate, the feed entry's own
  image (enclosure / media:content / media:thumbnail, else the first
  `<img>` in the entry content) is downloaded, stored and credited
  like any other image — never hotlinked, never preferred over a
  cleared match. Logged with `source: "feed"`, `fallback:
  "feed_image"`; the article renders the same visible credit line
  naming the publisher.

Audit what is already attached (flag only, never strips): 
`python3 tools/fetch-images.py --audit` writes `tools/image-audit.json`.
Stripping a weak image is Resofactor's call, not the script's.

LinkedIn poster (paused — resume only on Resofactor's say-so AND
after API approval): the relevance gate is a REQUIRED part of the
poster build whenever it resumes. Every image the poster attaches —
Magazine-original or allowlisted external — goes through
`relevance_score()` first, same pass rule as the fetcher hook, so a
wrong image never reaches the company page at syndication scale.
The UFO feed's `aggregate-ufo.py` already carries the same gate
(Dec 6, 2026). FIN-DSP's syndication side is a separate question —
its 391 items are 100% imageless and need a policy call first; do
not assume this gate covers it.

## How to verify after these land

- Next scheduled fetch (03:00 / 15:00 UTC) run log should print
  `Images: N attached, …` and the run's `data/fetch-report.json`
  should carry `images_attached` / `images_no_match` /
  `images_failed` / `images_skipped_by_cap` plus per-article
  `image_results`.
- A new article's page should show its image once the media-repo
  push for that run has landed (check the media repo commit, then
  the image URL from the article's front matter).

## Out of scope for the hook (still manual)

- The 6 articles already live and imageless (not in `image-log.json`
  at all — they arrived after the Dec 5 backfill) are NOT covered by
  the hook: the fetcher never rewrites them, so the hook never fires
  for them. One-off local run covers them:
  `python3 tools/fetch-images.py --batch 6`, then push the staged
  images and the updated `.md` files as usual.
- The 50 known-unmatchable articles (47 no_match, 3 download_failed
  in `image-log.json`) stay untouched per the Dec 5 rule — do not
  re-run the backfill on them.

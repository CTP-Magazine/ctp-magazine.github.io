# Deployment & Repos

## The stack

- **Site generator:** Hugo 0.152.2 (extended), installed in the build from the official release.
- **Hosting:** GitHub Pages, built by GitHub Actions.
- **Book:** mdBook v0.4.40, source in `docs/`, output in `docs/book/`.
- **Media:** the media repo `CTP-Magazine/ctp-magazine-images`, holding the downloaded article pictures.

## The build

`.github/workflows/hugo.yml` runs on every push to `main` and on demand:

1. Install Hugo 0.152.2.
2. Check out the repo (with submodules, full history).
3. Set up Pages.
4. Build with `hugo --gc --minify --baseURL <pages-url>`.
5. Upload the result as the Pages artifact, which GitHub publishes.

There is no manual rebuild: never trigger a Pages deploy by hand. A push to `main` is the deploy.

## The repos

| Repo | Holds |
|---|---|
| `CTP-Magazine/ctp-magazine.github.io` | The site source and this book |
| `CTP-Magazine/ctp-magazine-images` | The article pictures |
| `CTP-Magazine/downloadable-assets` | The downloadable assets, 20 lanes (Chapter 7) |

Pushes go through `~/workspace/push_files.py <owner> <repo> <src_dir> "<message>" <rel_path>...` — one commit through the Git Trees API. Deletions go through `~/workspace/delete_files.py`. Workflow files cannot be pushed through the API (they return 404); workflow changes go through the GitHub web UI, at the cafe.

## The book's serving

This book is served at `/docs/`. Two ways to get it there:

- **Now:** build the book locally (`mdbook build docs`), copy the output into `static/docs/`, and push with the site source. Hugo copies `static/` verbatim, so `/docs/` serves.
- **Later, at the cafe:** add the mdBook build-and-merge step to `hugo.yml`, copying the CTP-EOS pattern — build the book in the workflow and merge its output into Hugo's `public/docs/` before the Pages upload. Then one deployment serves the site and the book, and the `static/docs/` copy goes away.

The book is deliberately not wired into the top nav or the sidebar. Resofactor places it himself after seeing it on desktop.

## Secrets

| Secret | Purpose |
|---|---|
| `CTP_MEDIA_PUSH_TOKEN` | Write access on the media repo, for the media push step (Chapter 8) |

## What the deploy does not do

- It does not run the fetch workflow (that is its own schedule, Chapter 8).
- It does not touch the media repo (the media push step does that).
- It does not rebuild the book unless the workflow step above lands.

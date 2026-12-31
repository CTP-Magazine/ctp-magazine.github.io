#!/usr/bin/env python3
"""CTP Magazine LOCAL incremental pipeline (Dec 19, 2026 permanent order).

Resofactor: site will reach hundreds of thousands of pages; never a
full Hugo rebuild for a daily article batch; new batches completely
automated; Magazine LOCAL BUILD ONLY.

This script NEVER pushes the Magazine repo and NEVER triggers a
Hugo rebuild. There is no Magazine-push code path in this file.
The only optional push is article images to the separate media
repo (CTP-Magazine/ctp-magazine-images), which does not trigger
the Magazine site build, and only with --media-push.

Stages (each idempotent, lockfile-guarded):
  fetch   aggregate.py (licence/excerpt rules, cumulative index)
          + fetch-feeds.py (syndicated .md pages, paragraphs kept)
  images  fetch-images.py (topic-matched, relevance gate, UFO
          strict, pool disabled), then original-topic-images.py
          (Dec 20, 2026: no pool match -> original branded topic
          artwork generated locally, batch-capped) staging into
          tools/image-store; optional media-repo push + serve
          verification, same batch before build/deploy
  build   ONLY new/changed syndicated pages rendered into
          public/syndicated/<slug>/index.html from the current
          built shell; public/articles.json refreshed (homepage
          cards read it at runtime, homepage itself untouched)
  stage   deploy bundle of changed built files only +
          manifest.json (path/sha256/bytes) under deploy-staging/

Guards: articles.json entries/images never shrink (union floor);
state hashes make reruns no-ops; counts + timing logged.

Usage:
  python3 tools/local-pipeline.py --dry-run
  python3 tools/local-pipeline.py --batch 400 --jobs 6 --media-push
  python3 tools/local-pipeline.py --stage build --limit-build 25
Deploy of the staged bundle is Resofactor's call (Pages format);
this script only stages it.
"""
import argparse, fcntl, hashlib, html, importlib.util, json, os, re
import shutil, subprocess, sys, time
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SYND = BASE / "content" / "syndicated"
PUBLIC = BASE / "public"
STATE = BASE / "tools" / ".local-pipeline-state.json"
STAGE_ROOT = BASE / "deploy-staging"
LOG_DIR = Path.home() / "workspace/goals/ctp-magazine/hidden_files"
MAGAZINE_REPO = "ctp-magazine.github.io"  # never pushed from here


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def index_counts(path):
    try:
        e = json.loads(Path(path).read_text(encoding="utf-8"))
        return len(e), sum(1 for x in e if x.get("image"))
    except Exception:
        return 0, 0


def imageless_count():
    n = 0
    for p in SYND.glob("*.md"):
        if '\nimage: "' not in p.read_text(
                encoding="utf-8", errors="ignore")[:3000]:
            n += 1
    return n


def imageless_md_set():
    return {p for p in SYND.glob("*.md")
            if '\nimage: "' not in p.read_text(
                encoding="utf-8", errors="ignore")[:3000]}


def _entry_ts(e):
    try:
        return datetime.fromisoformat(
            str(e.get("date", "")).replace("Z", "+00:00")).timestamp()
    except Exception:
        return 0


def homepage_imageless(top=60):
    """Imageless count among the newest `top` index entries — the
    cards Resofactor actually sees on the homepage."""
    try:
        entries = json.loads((BASE / "articles.json").read_text(
            encoding="utf-8"))
    except Exception:
        return top
    entries.sort(key=_entry_ts, reverse=True)
    return sum(1 for e in entries[:top] if not e.get("image"))


def materialise_newest_imageless(batch):
    """Give the newest imageless articles.json entries a .md page.

    Dec 20, 2026 root cause (permanent fix): homepage cards read
    articles.json (aggregate.py, 25/feed, uncleared publisher images
    blanked), but the images stage only processed existing syndicated
    .md pages (fetch-feeds.py, 3/feed). The newest homepage entries
    therefore had no page, could never receive an image, and every
    morning the top cards were imageless (top 400: 398 imageless)
    while imageless_md reported only 263. The old image pipeline
    materialised these pages; the local pipeline dropped that step.
    Materialise from the local index (canonical now; no repo fetch),
    excerpt+link exactly as the entry's clearance class carries.
    """
    spec = importlib.util.spec_from_file_location(
        "ipr", BASE / "tools" / "image-pipeline-run.py")
    ipr = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ipr)
    entries = json.loads((BASE / "articles.json").read_text(
        encoding="utf-8"))
    made = []
    for e in sorted(entries, key=_entry_ts, reverse=True):
        if e.get("image") or not e.get("link") or not e.get("title"):
            continue
        slug = ipr.slugify(e["title"], e["link"])
        path = SYND / f"{slug}.md"
        if path.exists():
            continue
        ipr.materialise_md(e, path)
        made.append(path)
        if len(made) >= batch:
            break
    print(f"materialise: {len(made)} newest imageless index entries "
          f"given .md pages (batch {batch})")
    return made


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        return {}, text
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"')
    return fm, m.group(2)


def load_state():
    try:
        return json.loads(STATE.read_text())
    except Exception:
        return {"pages": {}, "shell_sha": ""}


def save_state(st):
    STATE.write_text(json.dumps(st, indent=1) + "\n")


SHELL_FILE = BASE / "tools" / "shell-template.html"


def shell_template():
    """Canonical built shell, captured once and reused.

    Picking the newest built page each run made the shell hash
    change after every build, marking every page changed again.
    Refresh deliberately by deleting tools/shell-template.html
    after a template/menu change lands in public/."""
    if SHELL_FILE.exists():
        return SHELL_FILE.read_text(encoding="utf-8", errors="ignore")
    cands = sorted((PUBLIC / "syndicated").glob("*/index.html"),
                   key=lambda p: p.stat().st_mtime, reverse=True)
    if not cands:
        raise SystemExit("FAIL: no built syndicated shell in public/")
    shell = cands[0].read_text(encoding="utf-8", errors="ignore")
    SHELL_FILE.write_text(shell, encoding="utf-8")
    print(f"captured canonical shell from {cands[0].parent.name}")
    return shell


def render_page(shell, fm, body):
    title = fm.get("title", "CTP Magazine")
    page = shell
    page = re.sub(r"<title>.*?</title>",
                  f"<title>{html.escape(title)} — CTP Magazine</title>",
                  page, count=1, flags=re.S)
    figure = ""
    img = fm.get("image", "")
    if img:
        stem = re.sub(r"\.(jpg|jpeg|png)$", "", img, flags=re.I)
        ext = img.rsplit(".", 1)[-1]
        srcset = (f'{stem}-400.{ext} 400w, {stem}-800.{ext} 800w, '
                  f'{img} 1200w')
        credit = fm.get("image_credit", "")
        lic = fm.get("image_license", "")
        src_url = fm.get("image_source_url", "")
        label = fm.get("image_source_label", "")
        cap = ""
        if credit or lic:
            cap = f"Image: {html.escape(credit)}"
            if lic:
                cap += f" — {html.escape(lic)}"
            if src_url:
                cap += (f', via <a href="{html.escape(src_url, quote=True)}">'
                        f"{html.escape(label or 'source')}</a>")
            cap = f'<figcaption class="image-credit">{cap}</figcaption>'
        figure = (f'<figure class="article-image">'
                  f'<img src="{html.escape(stem, quote=True)}-400.{ext}" '
                  f'srcset="{html.escape(srcset, quote=True)}" '
                  f'sizes="(max-width: 720px) 100vw, 480px" '
                  f'alt="{html.escape(title, quote=True)}" loading="eager">'
                  f"{cap}</figure>")
    share = ('<div class="share-row"><span class="share-label">'
             'Share this:</span>'
             '<div class="sharethis-inline-share-buttons"></div></div>')
    main = (f'<main class="col col-center">'
            f'<section class="module" '
            f'aria-label="{html.escape(title, quote=True)}">'
            f'<div class="module-title">{html.escape(title)}</div>'
            f"{figure}"
            f'<div class="module-body article-body">{body.strip()}</div>'
            f"{share}</section></main>")
    page, n = re.subn(r'<main class="col col-center">.*?</main>',
                      lambda m: main, page, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("FAIL: shell has no centre <main> to replace")
    return page


def changed_pages(state, shell_sha):
    out = []
    for p in sorted(SYND.glob("*.md")):
        h = sha256_bytes(p.read_bytes())
        prev = state["pages"].get(p.stem, {})
        built = PUBLIC / "syndicated" / p.stem / "index.html"
        if prev.get("md_sha") != h or not built.exists() \
                or state.get("shell_sha") != shell_sha:
            out.append((p, h))
    return out


def run(cmd, timeout=7200, env_extra=None):
    print("+", " ".join(cmd), flush=True)
    env = {**os.environ, **(env_extra or {})}
    r = subprocess.run(cmd, cwd=BASE, timeout=timeout, env=env)
    if r.returncode != 0:
        raise SystemExit(f"FAIL: {' '.join(cmd)} exited {r.returncode}")


def media_push_and_verify(changed_md):
    """Push staged images to the MEDIA repo only; verify serving.
    Reuses image-pipeline-run.py helpers. Magazine repo untouched."""
    spec = importlib.util.spec_from_file_location(
        "ipr", BASE / "tools" / "image-pipeline-run.py")
    ipr = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ipr)
    store = BASE / "tools" / "image-store"
    media_files, urls = [], []
    for md in changed_md:
        head = md.read_text(encoding="utf-8", errors="ignore")[:3000]
        m = re.search(r'^image: "([^"]+)"', head, re.M)
        if not m or "/images/" not in m.group(1):
            continue
        urls.append(m.group(1))
        slug = m.group(1).split("/images/")[1].split("/")[0]
        fn = m.group(1).rsplit("/", 1)[-1]
        stem = re.sub(r"\.(jpg|jpeg|png)$", "", fn, flags=re.I)
        d = store / "images" / slug
        if d.is_dir():
            for f in sorted(d.iterdir()):
                if re.match(re.escape(stem) +
                            r"(-400|-800)?\.(jpg|jpeg|png)$", f.name, re.I):
                    rel = str(f.relative_to(store))
                    if rel not in media_files:
                        media_files.append(rel)
    if not media_files:
        print("media: nothing staged to push")
        return None
    assert MAGAZINE_REPO not in "ctp-magazine-images"
    sha = ipr.push("CTP-Magazine", "ctp-magazine-images", store,
                   f"Magazine article images ({len(urls)} articles, "
                   f"{time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())})",
                   media_files)
    print(f"MEDIA_PUSH {sha} files={len(media_files)}")
    pending = list(urls)
    for attempt in range(8):
        # Parallel verify (Dec 20, 2026): serial head_ok over ~800
        # URLs stalled the batch for many minutes after push landed.
        import concurrent.futures as _cf
        with _cf.ThreadPoolExecutor(max_workers=16) as ex:
            ok = list(ex.map(ipr.head_ok, pending))
        pending = [u for u, good in zip(pending, ok) if not good]
        print(f"media verify {attempt+1}: "
              f"{len(urls)-len(pending)}/{len(urls)} serving")
        if not pending:
            break
        time.sleep(20)
    if pending:
        raise SystemExit(f"FAIL: {len(pending)} media URLs not serving")
    return sha


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", default="all",
                    choices=["all", "fetch", "images", "build", "stage", "local"])
    ap.add_argument("--batch", type=int, default=400)
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--limit-build", type=int, default=0,
                    help="cap pages built this run (0 = all changed)")
    ap.add_argument("--media-push", action="store_true",
                    help="push staged images to media repo + verify")
    ap.add_argument("--dry-run", action="store_true",
                    help="plan only: no fetch, no writes except log")
    ap.add_argument("--seed-state", action="store_true",
                    help="baseline: record hashes for pages already "
                         "built in public/ so first run is incremental")
    args = ap.parse_args()
    t0 = time.time()

    lock = open("/tmp/magazine-local-pipeline.lock", "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print("SKIP: another local pipeline run is already running")
        return 0

    floor = index_counts(BASE / "articles.json")
    print(f"START stage={args.stage} dry={args.dry_run} "
          f"index={floor} imageless_md={imageless_count()} "
          f"syndicated_md={len(list(SYND.glob('*.md')))}")
    state = load_state()
    # Shell only needed to build pages. Images/fetch stages run in
    # GitHub Actions where public/ has no built shell (Dec 31 bundle
    # failure) — never require it there.
    if args.stage in ("all", "build", "stage", "local"):
        shell = shell_template()
        shell_sha = sha256_bytes(shell.encode())
    else:
        shell, shell_sha = "", state.get("shell_sha", "")
    if args.seed_state and not args.dry_run:
        seeded = 0
        for p in SYND.glob("*.md"):
            if (PUBLIC / "syndicated" / p.stem / "index.html").exists() \
                    and p.stem not in state["pages"]:
                state["pages"][p.stem] = {
                    "md_sha": sha256_bytes(p.read_bytes()),
                    "built": int(time.time())}
                seeded += 1
        state["shell_sha"] = shell_sha
        save_state(state)
        print(f"seeded state for {seeded} already-built pages")
    todo = changed_pages(state, shell_sha)
    print(f"changed/new pages vs state: {len(todo)}")

    if args.dry_run:
        for p, _ in todo[:10]:
            print(" would build", p.stem)
        print(f"DRY-RUN OK in {time.time()-t0:.1f}s — nothing fetched, "
              f"nothing written, nothing pushed")
        return 0

    built, staged = [], []
    if args.stage in ("all", "fetch"):
        # Licence/excerpt rules live in aggregate.py; paragraph
        # preservation in fetch-feeds.py. Both local-only.
        # CTP_FETCH_FEEDS_IMAGE_CAP=0 (Dec 20, 2026): fetch-feeds'
        # inline serial image hook stalled on Commons
        # cirrussearch-too-busy and the salvaged batch deployed
        # imageless. Fetch must never do image lookups; the images
        # stage below is the single bounded parallel path and runs
        # in the SAME batch, before build/deploy.
        run([sys.executable, "aggregate.py"])
        run([sys.executable, "tools/fetch-feeds.py"],
            env_extra={"CTP_FETCH_FEEDS_IMAGE_CAP": "0"})
        run([sys.executable, "tools/regen-articles.py"])
    if args.stage in ("all", "images"):
        # Homepage entries first: materialise newest imageless
        # index entries so they can receive images at all.
        materialise_newest_imageless(args.batch)
        before_set = imageless_md_set()
        before = len(before_set)
        top_before = homepage_imageless(60)
        run([sys.executable, "tools/fetch-images.py",
             "--batch", str(args.batch), "--jobs", str(args.jobs)])
        # Original layer (Dec 20, 2026): still imageless after the
        # cleared pool + feed fallback -> original CTP Magazine
        # topic artwork, same batch, cap CTP_ORIGINAL_IMAGE_CAP
        # (default 60; local generation, no image credits spent).
        run([sys.executable, "tools/original-topic-images.py"])
        after_set = imageless_md_set()
        attached = len(before_set - after_set)
        print(f"images: attached={attached} imageless_md "
              f"{before}->{len(after_set)} homepage_top60_imageless "
              f"{top_before} (pre-regen)")
        if args.media_push:
            # Only pages imaged THIS run — never a recent-mtime guess.
            media_push_and_verify(sorted(before_set - after_set))
        run([sys.executable, "tools/regen-articles.py"])
        # GUARD (Dec 20, 2026, permanent): never deploy a batch
        # whose homepage top cards are imageless, and never report
        # success when the image stage attached nothing while
        # imageless pages remain. Fail loudly BEFORE build/stage so
        # the cron surfaces a plain failure instead of Resofactor
        # finding imageless cards in the morning.
        top_after = homepage_imageless(60)
        max_top = int(os.environ.get("CTP_MAX_HOMEPAGE_IMAGELESS", "15"))
        print(f"image guard: homepage_top60_imageless={top_after} "
              f"(max {max_top}) imageless_md={len(after_set)} "
              f"attached={attached}")
        if attached == 0 and after_set:
            raise SystemExit(
                f"FAIL image guard: attached=0 while "
                f"{len(after_set)} imageless .md remain; "
                f"homepage_top60_imageless={top_after}. "
                f"Batch NOT built/staged/deployed.")
        if top_after > max_top:
            raise SystemExit(
                f"FAIL image guard: homepage_top60_imageless="
                f"{top_after} > {max_top} (attached={attached}, "
                f"imageless_md={len(after_set)}). Batch NOT "
                f"built/staged/deployed; rerun images stage.")

    if args.stage == "local":
        # Bundle mode (Dec 31, 2026): fetch+images already ran in GitHub
        # Actions (tools/fetch-bundle.py imported the changed files).
        # Local work touches api.github.com only — no per-domain cards.
        run([sys.executable, "tools/regen-articles.py"])
        top = homepage_imageless(60)
        max_top = int(os.environ.get("CTP_MAX_HOMEPAGE_IMAGELESS", "15"))
        print(f"bundle guard: homepage_top60_imageless={top} (max {max_top})")
        if top > max_top:
            raise SystemExit(f"FAIL bundle guard: homepage_top60_imageless={top} "
                             f"> {max_top}. Batch NOT built/staged/deployed.")
        if args.media_push:
            manifest = BASE / "bundle-manifest.txt"
            changed_md = []
            if manifest.exists():
                for line in manifest.read_text().splitlines():
                    p = BASE / line.strip().strip('"')
                    if p.suffix == ".md" and p.exists():
                        changed_md.append(p)
            media_push_and_verify(changed_md)
    now = index_counts(BASE / "articles.json")
    if now[0] < floor[0] or now[1] < floor[1]:
        raise SystemExit(f"FAIL: index would shrink {floor}->{now}")
    print(f"index guard OK {floor}->{now}")

    if args.stage in ("all", "build", "stage", "local"):
        todo = changed_pages(state, shell_sha)
        if args.limit_build:
            todo = todo[:args.limit_build]
        for p, h in todo:
            fm, body = frontmatter(p.read_text(encoding="utf-8",
                                               errors="ignore"))
            out = PUBLIC / "syndicated" / p.stem / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(render_page(shell, fm, body), encoding="utf-8")
            state["pages"][p.stem] = {"md_sha": h,
                                      "built": int(time.time())}
            built.append(out)
        state["shell_sha"] = shell_sha
        save_state(state)
        # Homepage cards read /articles.json at runtime.
        shutil.copyfile(BASE / "articles.json", PUBLIC / "articles.json")
        # Magazine Status live counts (Dec 20, 2026): shell variants
        # bake stale build-time numbers; articles.js updates every
        # instance from this file each batch. Feeds = verified rows
        # in rss-feeds.md (the fetcher's own list).
        feeds = len(re.findall(r"(?m)^\| [0-9]+ \|",
                               (BASE / "rss-feeds.md").read_text(
                                   encoding="utf-8", errors="ignore")))
        total, imaged = index_counts(BASE / "articles.json")
        status_path = PUBLIC / "data" / "site" / "status.json"
        status_path.parent.mkdir(parents=True, exist_ok=True)
        status_path.write_text(json.dumps(
            {"feeds": feeds, "articles": total, "with_images": imaged,
             "updated": time.strftime("%Y-%m-%dT%H:%M:%SZ",
                                      time.gmtime())}, indent=1) + "\n")
        print(f"status.json feeds={feeds} articles={total} "
              f"with_images={imaged}")
        staged = built + [PUBLIC / "articles.json", status_path]
        print(f"built {len(built)} pages incrementally "
              f"(no Hugo run)")

    if args.stage in ("all", "stage", "local") and staged:
        stamp = time.strftime("%Y%m%d-%H%M%S")
        bundle = STAGE_ROOT / stamp
        entries = []
        for f in staged:
            rel = str(f.relative_to(PUBLIC))
            dest = bundle / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(f, dest)
            data = dest.read_bytes()
            entries.append({"path": rel, "bytes": len(data),
                            "sha256": sha256_bytes(data)})
        manifest = {"created": stamp, "files": entries,
                    "index": now, "imageless_md": imageless_count(),
                    "note": "Changed built files only. Deploy format "
                            "is Resofactor's call; nothing pushed."}
        (bundle / "manifest.json").write_text(
            json.dumps(manifest, indent=1) + "\n")
        STAGE_ROOT.mkdir(exist_ok=True)
        (STAGE_ROOT / "latest-manifest.json").write_text(
            json.dumps({**manifest, "bundle": str(bundle)}, indent=1)
            + "\n")
        print(f"staged bundle {bundle} files={len(entries)}")

    LOG_DIR.mkdir(parents=True, exist_ok=True)
    log = LOG_DIR / f"local-pipeline-{time.strftime('%Y-%m-%d-%H%M')}.log"
    log.write_text(json.dumps(
        {"stage": args.stage, "index": now,
         "imageless_md": imageless_count(), "built": len(built),
         "seconds": round(time.time() - t0, 1),
         "magazine_push": False}, indent=1) + "\n")
    print(f"DONE built={len(built)} index={now} "
          f"imageless_md={imageless_count()} "
          f"in {time.time()-t0:.1f}s — Magazine not pushed, "
          f"no Hugo rebuild. Log {log}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

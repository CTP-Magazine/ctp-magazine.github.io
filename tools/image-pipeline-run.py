#!/usr/bin/env python3
"""Guaranteed Magazine image pipeline (Dec 18, 2026).

Resofactor's absolute order: never hundreds of imageless articles
again, images must go into articles. This is the self-healing path
that does NOT depend on a GitHub Actions media-push token:

  0. Sync content/syndicated/*.md + tools/image-log.json from the
     live repo (Dec 19, 2026 root cause: Actions had 9,475 pages,
     this local tree had 2,057 — the pipeline reported 5 imageless
     while the homepage top cards had no images), and materialise
     a .md page for the newest imageless articles.json entries
     that have none (aggregate.py takes 25/feed, fetch-feeds.py
     only 3/feed, so high-volume-feed entries otherwise never get
     a page and can never get an image).
  1. Snapshot counts (imageless .md, articles.json entries/images).
  2. Run fetch-images.py --batch N (relevance gate; topic pool
     disabled; feed logos rejected; UFO/UAP strict).
  3. Push staged image files to the media repo FIRST.
  4. Verify every new image URL serves 200. If any fails, abort
     before touching the Magazine repo — no broken image URLs.
  5. Merge image fields into the LIVE cumulative articles.json
     (never shrink entries or image count; abort if it would).
  6. Push changed .md + articles.json + tools/image-log.json.
  7. Verify live articles.json did not drop.

Exit non-zero loudly if: attached == 0 while imageless remain,
counts would drop, media push/verify fails, or Magazine push fails.
Run by the Muse cron `magazine-daily-image-fetch` (every 6 hours,
batch 400 = 1,600/day capacity vs ~300/day inflow, Dec 19, 2026)
and manually for backfill:
  python3 tools/image-pipeline-run.py --batch 400

Merge base is the union of the LIVE index and the repo-HEAD index:
with a 2-3h Hugo deploy lag, merging against live alone would
regress images already pushed to main but not yet deployed.
A lockfile makes overlapping runs skip instead of colliding.
"""
import argparse, hashlib, html, json, os, re, shutil, subprocess, sys
import tempfile, time, urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SYND = BASE / "content" / "syndicated"
STORE = BASE / "tools" / "image-store"
PUSH = Path.home() / "workspace" / "push_files.py"
LIVE_INDEX = "https://ctp-magazine.github.io/articles.json"
HEAD_INDEX = ("https://raw.githubusercontent.com/CTP-Magazine/"
              "ctp-magazine.github.io/main/articles.json")


def imageless():
    out = []
    for p in SYND.glob("*.md"):
        if '\nimage: "' not in p.read_text(encoding="utf-8", errors="ignore")[:3000]:
            out.append(p)
    return set(out)


def counts(entries):
    return len(entries), sum(1 for e in entries if e.get("image"))


def _fetch_index(url):
    # Retry: Dec 19, 2026 run died on IncompleteRead (3.0MB of
    # 8.3MB) AFTER media push+verify, stranding 377 attached
    # images unpushed to the Magazine repo.
    last = None
    for attempt in range(5):
        try:
            # curl, not urllib: urllib truncates this 8.3MB file at
            # ~2.9MB through the proxy (Dec 19, 2026, repeatedly);
            # curl downloads it whole.
            out = subprocess.run(
                ["curl", "-sf", "--max-time", "120", url],
                capture_output=True, timeout=150, check=True)
            return json.loads(out.stdout)
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(5 * (attempt + 1))
    raise last


def fetch_live_index():
    return _fetch_index(LIVE_INDEX)


def entry_ts(e):
    try:
        from datetime import datetime
        return datetime.fromisoformat(
            str(e.get("date", "")).replace("Z", "+00:00")).timestamp()
    except Exception:
        return 0


def fetch_base_index():
    """Union of live + repo-HEAD indexes, newest image wins.

    Dec 19, 2026: live read 8,372/2,610 while HEAD already held
    8,372/2,988 (deploy queued). A frequent pipeline merging
    against live alone could push an index that drops the 378
    not-yet-deployed images — the homepage regression returning.
    Union by link; an image from either side is kept.
    """
    live = fetch_live_index()
    try:
        head = _fetch_index(HEAD_INDEX)
    except Exception as e:  # noqa: BLE001
        print(f"HEAD index unavailable ({e}); using live only")
        return live, counts(live), counts(live)
    by_link = {}
    for e in live + head:  # head second: its fields win ties
        link = e.get("link")
        if not link:
            continue
        prev = by_link.get(link)
        if prev is None:
            by_link[link] = dict(e)
        else:
            merged = dict(prev)
            merged.update({k: v for k, v in e.items() if v})
            if prev.get("image") and not e.get("image"):
                for k in ("image", "image_credit", "image_license",
                          "image_source_url", "image_source_label",
                          "image_usable"):
                    if prev.get(k):
                        merged[k] = prev[k]
            by_link[link] = merged
    base = sorted(by_link.values(), key=entry_ts, reverse=True)
    print(f"base index union live={counts(live)} head={counts(head)} "
          f"union={counts(base)}")
    return base, counts(live), counts(head)


def slugify(title, link):
    base = re.sub(r"[^a-z0-9]+", "-", (title or "").lower()).strip("-")
    base = re.sub(r"-+", "-", base)[:60].strip("-") or "story"
    return f"{base}-{hashlib.md5(link.encode('utf-8')).hexdigest()[:8]}"


def _yaml_str(v):
    return '"' + str(v or "").replace("\\", "\\\\").replace('"', '\\"') \
        .replace("\n", " ") + '"'


def materialise_md(entry, path):
    """Write a syndicated .md page from an articles.json entry.

    Only used when the live repo has no page for the entry (the
    aggregate 25/feed vs fetch-feeds 3/feed gap). Excerpt + link
    back, exactly the clearance class the entry already carries.
    """
    title = entry.get("title", "")
    link = entry.get("link", "")
    publisher = entry.get("publisher") or entry.get("source") or ""
    feed = entry.get("feed") or publisher
    topic = re.sub(r"[^a-z0-9]+", "-",
                   (entry.get("topic") or "").lower()).strip("-") \
        or "science-the-future"
    excerpt = (entry.get("excerpt") or "").strip()
    teaser = re.sub(r"\s+", " ", excerpt)[:300]
    paras = [p.strip() for p in excerpt.split("\n\n") if p.strip()] \
        or [title]
    body = "\n\n".join(f"<p>{html.escape(p)}</p>" for p in paras)
    date = entry.get("date") or ""
    try:
        from datetime import datetime, timezone
        date = datetime.fromisoformat(
            str(date).replace("Z", "+00:00")).astimezone(
            timezone.utc).isoformat()
    except Exception:
        pass
    text = (
        "---\n"
        f"title: {_yaml_str(title)}\n"
        f"date: {date}\n"
        f"publisher: {_yaml_str(publisher)}\n"
        f"feed: {_yaml_str(feed)}\n"
        f"topic: {topic}\n"
        f"class: {_yaml_str('EXCERPT + LINK')}\n"
        f"original_url: {_yaml_str(link)}\n"
        f"teaser: {_yaml_str(teaser)}\n"
        "draft: false\n"
        "---\n"
        f'<p class="synd-byline">From {html.escape(publisher)}'
        f" &middot; via {html.escape(feed)}</p>\n\n"
        f"{body}\n\n"
        f'<p class="synd-source">Originally published by '
        f"{html.escape(publisher)}. Read the full story at "
        f'<a href="{html.escape(link, quote=True)}">'
        f"{html.escape(publisher)}</a>.</p>\n")
    path.write_text(text, encoding="utf-8")


def sync_batch_pages(live_entries, batch):
    """Ensure a local .md exists for the newest imageless entries.

    Dec 19, 2026 root cause: this local tree held 2,057 syndicated
    pages while Actions had written 9,475 to the live repo, so the
    pipeline saw 5 imageless pages and declared success while the
    homepage's newest cards (blanked by aggregate.py for uncleared
    publishers) had no image. For each of the newest `batch`
    imageless index entries with no local page: download the live
    page if the repo has one, else materialise it from the index
    entry. Returns (materialised_paths, synced_count).
    """
    import base64, concurrent.futures
    sys.path.insert(0, str(Path.home() / "workspace"))
    import push_files as pf

    def _ts(e):
        # Parse, don't string-sort: entries carry mixed UTC offsets
        # (Ibn Arabi 2026-12-18T19:42-08:00 is NEWER than the
        # 2026-12-19T02:58Z DEV.to entry above it on the homepage,
        # which sorts by parsed date in articles.js).
        try:
            from datetime import datetime
            return datetime.fromisoformat(
                str(e.get("date", "")).replace("Z", "+00:00")).timestamp()
        except Exception:
            return 0
    todo = []
    for e in sorted(live_entries, key=_ts, reverse=True):
        if e.get("image") or not e.get("link") or not e.get("title"):
            continue
        slug = slugify(e["title"], e["link"])
        if (SYND / f"{slug}.md").exists():
            continue
        todo.append((slug, e))
        if len(todo) >= batch:
            break
    if not todo:
        print("sync: newest imageless entries all have local pages")
        return [], 0

    def fetch(item):
        slug, e = item
        try:
            r = pf.api("/repos/CTP-Magazine/ctp-magazine.github.io"
                       f"/contents/content/syndicated/{slug}.md")
            return slug, e, base64.b64decode(r["content"])
        except Exception:
            return slug, e, None

    materialised, synced = [], 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for slug, e, data in ex.map(fetch, todo):
            path = SYND / f"{slug}.md"
            if data:
                path.write_bytes(data)
                synced += 1
            else:
                materialise_md(e, path)
                materialised.append(path)
    print(f"sync: {synced} live pages downloaded, "
          f"{len(materialised)} pages materialised from index "
          f"(newest {len(todo)} imageless entries)")
    return materialised, synced


def head_ok(url):
    try:
        # GET range, not HEAD: HEAD via proxy stalls ~80s/request.
        req = urllib.request.Request(url, headers={
            "User-Agent": "CTP-Magazine/1.0", "Range": "bytes=0-0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status in (200, 206)
    except Exception:
        return False


def push(owner, repo, src, msg, files):
    """Parallel-blob, chunked-tree push via the existing push_files
    API helper. Dec 18: one 1,107-file tree POST timed out (422);
    sequential blobs took ~24 min. Blobs upload 8-wide, trees are
    built incrementally in 250-file commits."""
    import base64, concurrent.futures
    sys.path.insert(0, str(Path.home() / "workspace"))
    import push_files as pf

    def blob(rel):
        data = (Path(src) / rel).read_bytes()
        r = pf.api(f"/repos/{owner}/{repo}/git/blobs", method="POST",
                   body={"content": base64.b64encode(data).decode(),
                         "encoding": "base64"})
        return {"path": rel, "mode": "100644", "type": "blob",
                "sha": r["sha"]}

    print(f"push {owner}/{repo}: {len(files)} files, parallel blobs")
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        entries = list(ex.map(blob, files))
    sha = None
    for i in range(0, len(entries), 250):
        chunk = entries[i:i + 250]
        ref = pf.api(f"/repos/{owner}/{repo}/git/ref/heads/main")
        base = ref["object"]["sha"]
        commit = pf.api(f"/repos/{owner}/{repo}/git/commits/{base}")
        tree = pf.api(f"/repos/{owner}/{repo}/git/trees", method="POST",
                      body={"base_tree": commit["tree"]["sha"],
                            "tree": chunk})
        c = pf.api(f"/repos/{owner}/{repo}/git/commits", method="POST",
                   body={"message": msg, "tree": tree["sha"],
                         "parents": [base]})
        pf.api(f"/repos/{owner}/{repo}/git/refs/heads/main",
               method="PATCH", body={"sha": c["sha"]})
        sha = c["sha"]
        print(f"  chunk {i // 250 + 1}: {len(chunk)} files -> {sha[:12]}")
    return sha


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", type=int, default=400)
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--push-code", action="store_true",
                    help="also push pipeline code files")
    args = ap.parse_args()

    # One run at a time: 6-hourly cron + manual runs must never
    # interleave sync/fetch/push on the same tree.
    import fcntl
    lock_fh = open("/tmp/magazine-image-pipeline.lock", "w")
    try:
        fcntl.flock(lock_fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print("SKIP: another image pipeline run is already running")
        return 0

    live_before, live_counts, head_counts = fetch_base_index()
    materialised, _synced = sync_batch_pages(live_before, args.batch)
    before_imageless = imageless()
    print(f"BEFORE imageless_md={len(before_imageless)} "
          f"index={counts(live_before)} live={live_counts} "
          f"head={head_counts}")

    r = subprocess.run(
        [sys.executable, "tools/fetch-images.py", "--batch", str(args.batch),
         "--jobs", str(args.jobs)],
        cwd=BASE, timeout=7200)
    if r.returncode != 0:
        print("FAIL: fetch-images exited non-zero", file=sys.stderr)
        return 1

    after_imageless = imageless()
    changed = sorted(before_imageless - after_imageless)
    # Self-heal: any article whose recorded image URL does not serve
    # (e.g. stranded by an Actions run) is re-queued for media push.
    import concurrent.futures as _cf
    _with_img = []
    _cutoff = time.time() - 3 * 86400
    for md in SYND.glob("*.md"):
        if os.environ.get("CTP_IMAGE_FULL_SCAN") != "1" and \
                md.stat().st_mtime < _cutoff:
            continue
        head = md.read_text(encoding="utf-8", errors="ignore")[:3000]
        m = re.search(r'^image: "([^"]+)"', head, re.M)
        if m and "ctp-magazine-images" in m.group(1):
            _with_img.append((md, m.group(1)))
    with _cf.ThreadPoolExecutor(max_workers=16) as ex:
        _ok = list(ex.map(lambda t: head_ok(t[1]), _with_img))
    _unserved = [md for (md, u), ok in zip(_with_img, _ok) if not ok]
    if _unserved:
        print(f"SELF-HEAL {len(_unserved)} articles with unserved image URLs")
        changed = sorted(set(changed) | set(_unserved))
    print(f"ATTACHED {len(changed)} imageless_md {len(before_imageless)}"
          f"->{len(after_imageless)}")
    if not changed:
        if after_imageless:
            print("FAIL: attached=0 while imageless articles remain",
                  file=sys.stderr)
            return 1
        print("OK: no imageless articles remain")
        return 0

    # Collect staged media + image URLs for changed articles.
    media_files, urls = [], []
    for md in changed:
        head = md.read_text(encoding="utf-8", errors="ignore")[:3000]
        m = re.search(r'^image: "([^"]+)"', head, re.M)
        if m:
            urls.append(m.group(1))
        slug_dir = STORE / "images" / md.stem
        # slug in store may differ from md stem; also scan by URL path
        dirs = [slug_dir]
        if m and "/images/" in m.group(1):
            dirs.append(STORE / "images" / m.group(1).split("/images/")[1].split("/")[0])
        # Only the CURRENT image + variants, never stale files left
        # in the slug dir by an earlier quarantined attempt.
        _fn = m.group(1).rsplit("/", 1)[-1] if m else ""
        _stem = re.sub(r"\.(jpg|jpeg|png)$", "", _fn, flags=re.I)
        for d in dirs:
            if d.is_dir():
                for f in sorted(d.iterdir()):
                    if _stem and not re.match(
                            re.escape(_stem) + r"(-400|-800)?\.(jpg|jpeg|png)$",
                            f.name, re.I):
                        continue
                    rel = str(f.relative_to(STORE))
                    if rel not in media_files:
                        media_files.append(rel)
    print(f"media files staged: {len(media_files)} urls: {len(urls)}")
    if not media_files:
        print("FAIL: articles changed but no staged media files", file=sys.stderr)
        return 1

    # Guard: no pool/logo junk slipped through.
    bad = [f for f in media_files if re.search(
        r"(facebooknews|googlenews|[-_/]logo[-_.]|[-_/]icon[-_.])",
        f.lower())]
    if bad:
        # Quarantine only the offending articles: clear their image
        # fields (retry next run), proceed with the rest. Never let
        # 4 generic icons block hundreds of good images.
        bad_slugs = {f.split("/")[1] for f in bad}
        print(f"QUARANTINE {len(bad_slugs)} generic/logo articles: {sorted(bad_slugs)}")
        keep = []
        for md in changed:
            head = md.read_text(encoding="utf-8", errors="ignore")
            m = re.search(r'^image: "[^"]*/images/([^/]+)/', head, re.M)
            if m and m.group(1) in bad_slugs:
                head = re.sub(r'^image(_credit|_license|_source_url|_source_label)?:.*\n',
                              '', head, flags=re.M)
                md.write_text(head, encoding="utf-8")
            else:
                keep.append(md)
        changed = keep
        media_files = [f for f in media_files
                       if f.split("/")[1] not in bad_slugs]
        urls = [u for u in urls
                if u.split("/images/")[1].split("/")[0] not in bad_slugs]
        print(f"after quarantine: {len(changed)} articles, "
              f"{len(media_files)} media, {len(urls)} urls")

    sha = push("CTP-Magazine", "ctp-magazine-images", STORE,
               f"Magazine article images ({len(changed)} articles, "
               f"{time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())})",
               media_files)
    print(f"MEDIA_PUSH {sha}")

    # Verify every URL serves before Magazine references it.
    pending = list(urls)
    for attempt in range(8):
        pending = [u for u in pending if not head_ok(u)]
        print(f"verify attempt {attempt+1}: {len(urls)-len(pending)}/{len(urls)} serving")
        if not pending:
            break
        time.sleep(20)
    if pending:
        print(f"FAIL: {len(pending)} image URLs not serving, Magazine "
              f"not pushed: {pending[:5]}", file=sys.stderr)
        return 1

    # Merge into cumulative index (live ∪ HEAD); never shrink
    # against either. Re-fetch: aggregate may have pushed new
    # entries while fetch-images ran.
    live, _lc, _hc = fetch_base_index()
    by_url = {}
    for md in changed:
        head = md.read_text(encoding="utf-8", errors="ignore")[:3000]
        def field(n, head=head):
            m = re.search(rf'^{n}: "([^"]*)"', head, re.M)
            return m.group(1) if m else ""
        if field("original_url") and field("image"):
            by_url[field("original_url")] = {
                "image": field("image"), "image_credit": field("image_credit"),
                "image_license": field("image_license"),
                "image_source_url": field("image_source_url"),
                "image_source_label": field("image_source_label")}
    merged = 0
    for e in live:
        hit = by_url.get(e.get("link"))
        if hit and not e.get("image"):
            e.update(hit); e["image_usable"] = True; merged += 1
    # Local regen (cumulative-guarded) may know entries live lacks.
    subprocess.run([sys.executable, "tools/regen-articles.py"], cwd=BASE)
    local = json.loads((BASE / "articles.json").read_text(encoding="utf-8"))
    by_link = {e.get("link"): e for e in live if e.get("link")}
    for e in local:
        link = e.get("link")
        if not link:
            continue
        if link not in by_link:
            live.append(e); by_link[link] = e
        elif e.get("image") and not by_link[link].get("image"):
            by_link[link]["image"] = e["image"]
            by_link[link]["image_usable"] = True
    # Parsed-date sort, not string: mixed UTC offsets otherwise
    # bury newer entries (Ibn Arabi -08:00, Dec 19, 2026).
    live.sort(key=entry_ts, reverse=True)
    floor = (max(live_counts[0], head_counts[0], counts(live_before)[0]),
             max(live_counts[1], head_counts[1], counts(live_before)[1]))
    if counts(live)[0] < floor[0] or counts(live)[1] < floor[1]:
        print(f"FAIL: index would shrink floor={floor}->{counts(live)}",
              file=sys.stderr)
        return 1
    (BASE / "articles.json").write_text(
        json.dumps(live, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"index merged={merged} counts {counts(live_before)}->{counts(live)}")

    files = sorted({str(md.relative_to(BASE))
                    for md in changed + materialised}) + \
            ["articles.json", "tools/image-log.json"]
    if args.push_code:
        files += ["tools/fetch-images.py", "tools/fetch-feeds.py",
                  "tools/regen-articles.py", "tools/image-pipeline-run.py",
                  "tools/fetch-images-workflow-step.md"]
    sha = push("CTP-Magazine", "ctp-magazine.github.io", BASE,
               f"Article images attached ({len(changed)} articles, "
               f"media verified serving)", files)
    print(f"MAGAZINE_PUSH {sha}")

    for attempt in range(6):
        try:
            now = fetch_live_index()
            print(f"live index {counts(now)}")
            if counts(now)[1] >= counts(live_before)[1]:
                break
        except Exception as e:
            print(f"live check: {e}")
        time.sleep(20)
    print(f"DONE attached={len(changed)} imageless_md={len(after_imageless)} "
          f"index={counts(live)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

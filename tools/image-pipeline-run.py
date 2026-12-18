#!/usr/bin/env python3
"""Guaranteed Magazine image pipeline (Dec 18, 2026).

Resofactor's absolute order: never hundreds of imageless articles
again, images must go into articles. This is the self-healing path
that does NOT depend on a GitHub Actions media-push token:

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
Run by the Muse cron `magazine-daily-image-fetch` (06:00 ET) and
manually for backfill:  python3 tools/image-pipeline-run.py --batch 400
"""
import argparse, json, os, re, subprocess, sys, time, urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SYND = BASE / "content" / "syndicated"
STORE = BASE / "tools" / "image-store"
PUSH = Path.home() / "workspace" / "push_files.py"
LIVE_INDEX = "https://ctp-magazine.github.io/articles.json"


def imageless():
    out = []
    for p in SYND.glob("*.md"):
        if '\nimage: "' not in p.read_text(encoding="utf-8", errors="ignore")[:3000]:
            out.append(p)
    return set(out)


def counts(entries):
    return len(entries), sum(1 for e in entries if e.get("image"))


def fetch_live_index():
    req = urllib.request.Request(LIVE_INDEX, headers={"User-Agent": "CTP-Magazine/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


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

    before_imageless = imageless()
    live_before = fetch_live_index()
    print(f"BEFORE imageless_md={len(before_imageless)} "
          f"index={counts(live_before)}")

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

    # Merge into LIVE cumulative index; never shrink.
    live = fetch_live_index()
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
    seen = {e.get("link") for e in live}
    for e in local:
        if e.get("link") and e["link"] not in seen:
            live.append(e); seen.add(e["link"])
        elif e.get("image"):
            for le in live:
                if le.get("link") == e["link"] and not le.get("image"):
                    le["image"] = e["image"]; le["image_usable"] = True
    live.sort(key=lambda e: e.get("date", ""), reverse=True)
    if counts(live)[0] < counts(live_before)[0] or \
            counts(live)[1] < counts(live_before)[1]:
        print(f"FAIL: index would shrink {counts(live_before)}->{counts(live)}",
              file=sys.stderr)
        return 1
    (BASE / "articles.json").write_text(
        json.dumps(live, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"index merged={merged} counts {counts(live_before)}->{counts(live)}")

    files = [str(md.relative_to(BASE)) for md in changed] + \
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

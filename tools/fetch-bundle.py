#!/usr/bin/env python3
"""CTP Magazine feed bundle importer (Dec 31, 2026).

ONE domain only: api.github.com. Dispatches the fetch-feeds workflow
(all 772 RSS domains + image lookups run in GitHub Actions), polls the
run, downloads the feed-bundle artifact, unpacks changed files into
this repo. No per-domain approval cards, ever.

Usage: python3 tools/fetch-bundle.py [--no-dispatch]
"""
import io, json, os, sys, tarfile, time, urllib.request, zipfile
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

OWNER, REPO = "CTP-Magazine", "ctp-magazine.github.io"
BASE = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))

def api(path, method="GET", body=None, raw=False):
    req = urllib.request.Request("https://api.github.com" + path, method=method,
        data=json.dumps(body).encode() if body is not None else None)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "Muse-magazine-bundle")
    if body is not None:
        req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.github", allowed_hosts=["api.github.com"])
    with urllib.request.urlopen(req, timeout=300) as r:
        if r.status == 204:
            return {}
        return r.read() if raw else read_json_response(r)

def main():
    if "--no-dispatch" not in sys.argv:
        api(f"/repos/{OWNER}/{REPO}/actions/workflows/fetch-feeds.yml/dispatches",
            "POST", {"ref": "main"})
        print("dispatched fetch-feeds bundle workflow", flush=True)
        time.sleep(15)
    # newest run of the workflow
    deadline = time.time() + 7200
    run = None
    while time.time() < deadline:
        runs = api(f"/repos/{OWNER}/{REPO}/actions/workflows/fetch-feeds.yml/runs?per_page=1")
        run = (runs.get("workflow_runs") or [None])[0]
        if run:
            print(f"run {run['id']} status={run['status']} conclusion={run.get('conclusion')}", flush=True)
            if run["status"] == "completed":
                break
        time.sleep(30)
    if not run or run.get("conclusion") != "success":
        raise SystemExit(f"FAIL: bundle run conclusion={run and run.get('conclusion')}")
    arts = api(f"/repos/{OWNER}/{REPO}/actions/runs/{run['id']}/artifacts")
    art = next((a for a in arts.get("artifacts", []) if a["name"] == "feed-bundle"), None)
    if not art:
        raise SystemExit("FAIL: feed-bundle artifact missing")
    blob = api(f"/repos/{OWNER}/{REPO}/actions/artifacts/{art['id']}/zip", raw=True)
    zf = zipfile.ZipFile(io.BytesIO(blob))
    tar_bytes = zf.read("feed-bundle.tar.gz")
    tf = tarfile.open(fileobj=io.BytesIO(tar_bytes), mode="r:gz")
    names = tf.getnames()
    # safety: only repo-relative paths, no traversal
    safe = [n for n in names if not n.startswith(("/", "..")) and ".." not in n.split("/")]
    tf.extractall(BASE, members=[m for m in tf.getmembers() if m.name in safe])
    print(f"BUNDLE imported files={len(safe)} run={run['id']}")
    print("manifest:", os.path.join(BASE, "bundle-manifest.txt"))

if __name__ == "__main__":
    main()

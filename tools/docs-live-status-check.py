#!/usr/bin/env python3
"""Verify CTP Magazine docs live-status data is fresh.

Fetches the live articles.json (curl, retries — urllib truncates through
the proxy) and HEAD-checks key pages, then prints JSON. The docs
Known Gaps chapter renders the same data in-browser via
docs/live-status.js; this script is the command-line/cron equivalent
so freshness can be checked without opening the page.

Usage: python3 tools/docs-live-status-check.py [--base https://ctp-magazine.github.io]
Exit 0 = all checks live; 1 = something unreachable/non-200.
"""
import argparse, json, subprocess, sys, datetime

PAGES = ["/staff/", "/ctp-is-disclosure/", "/ctp-era-new-paradigm/",
         "/docs/14-known-gaps.html", "/docs/16-staff-disclosure-linkedin.html"]

def curl(url, head=False):
    cmd = ["curl", "-s", "--retry", "3", "--retry-all-errors",
           "--max-time", "60"]
    if head:
        cmd += ["-o", "/dev/null", "-w", "%{http_code}"]
    cmd.append(url)
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.stdout

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="https://ctp-magazine.github.io")
    args = ap.parse_args()
    base = args.base.rstrip("/")
    out = {"checked_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
           "base": base}
    ok = True
    try:
        data = json.loads(curl(base + "/articles.json"))
        a = data if isinstance(data, list) else data.get("articles", [])
        imaged = sum(1 for x in a if x.get("image"))
        out["articles"] = len(a)
        out["imaged"] = imaged
        out["imageless"] = len(a) - imaged
        out["top100_imaged"] = sum(1 for x in a[:100] if x.get("image"))
        out["newest_date"] = a[0].get("date") if a else None
    except Exception as e:
        out["articles_error"] = str(e); ok = False
    out["pages"] = {}
    for p in PAGES:
        code = curl(base + p, head=True).strip()
        out["pages"][p] = code
        if code != "200":
            ok = False
    print(json.dumps(out, indent=2))
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()

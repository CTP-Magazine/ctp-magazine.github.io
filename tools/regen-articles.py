#!/usr/bin/env python3
"""Regenerate articles.json from the live .md pages.

Why this exists (Dec 5, 2026): articles.json is what the site's counter
and /latest/ list read (Hugo mounts repo-root articles.json as
site.Data.articles and serves it at /articles.json). NOTHING was
rebuilding it: aggregate.py re-fetches all feeds from the network
(feed items roll off, so it can never count the 650 published pages),
and fetch-feeds.py writes .md pages but never touches articles.json.
Result: the count sat at 278 while the site had 650 pages.

This script rebuilds articles.json from content/syndicated/*.md — the
published pages are the truth. It merges with the existing file by
link, so entries already there keep their topic/terms/attribution and
only gain/refresh their image fields; new pages get fresh entries.

Run:  python3 tools/regen-articles.py
Auto: fetch-feeds.py calls this at the end of every run, so the count
stays current with each 12-hour fetch. NOTE: the fetch workflow
(.github/workflows/fetch-feeds.yml) must also commit articles.json —
its `git add` line currently stages only content/syndicated/ and
data/fetch-report.json. That one-line workflow edit needs the GitHub
web UI (the API token cannot push workflow files).

Stdlib only.
"""

import json
import os
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SYNDICATED = BASE / "content" / "syndicated"
OUT_JSON = BASE / "articles.json"

# .md topic slug -> articles.json display topic (matches the sidebar list).
TOPIC_DISPLAY = {
    "aggregator": "Science & the Future",
    "general": "Science & the Future",
    "consciousness": "Consciousness",
    "space": "Space & Astronomy",
    "technology-ai": "Technology & AI",
    "ufo": "UFOs & UAPs (CTPcraft)",
    "environment-climate": "Environment & Climate",
    "nbic": "NBIC",
    "mindfulness": "Mindfulness",
    "oceans-marine": "Oceans & Marine",
    "arts-culture": "Arts & Culture",
    "philosophy-ethics": "Philosophy & Ethics",
    "energy-sustainability": "Energy & Sustainability",
    "archaeology-ancient-history": "Archaeology & Ancient History",
    "physics": "Physics & Preprints",
    "futurism-transhumanism": "Futurism & Transhumanism",
    "health-wellness": "Health & Wellness",
    "contemporary-spirituality": "Contemporary Spirituality",
    "nature-wildlife": "Nature & Wildlife",
}


def display_topic(slug):
    if slug in TOPIC_DISPLAY:
        return TOPIC_DISPLAY[slug]
    return slug.replace("-", " ").title() if slug else "Science & the Future"


def parse_front_matter(path):
    """Minimal front-matter parser: `key: value` lines, quoted or bare."""
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    fm = {}
    for line in text[3:end].strip().splitlines():
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        fm[key] = value
    return fm


def terms_for(cls):
    cls = (cls or "").upper()
    if "FULL TEXT" in cls:
        return "full"
    if "ABSTRACT" in cls:
        return "abstract"
    return "excerpt"


def main():
    old = []
    if OUT_JSON.exists():
        old = json.loads(OUT_JSON.read_text(encoding="utf-8"))
    by_link = {e.get("link"): e for e in old if e.get("link")}

    pages = sorted(SYNDICATED.glob("*.md"))
    entries = []
    new_count = 0
    kept_count = 0
    with_image = 0
    for path in pages:
        fm = parse_front_matter(path)
        link = fm.get("original_url", "")
        if not link:
            continue
        image = fm.get("image", "")
        if image:
            with_image += 1
        prev = by_link.get(link)
        if prev:
            kept_count += 1
            entry = dict(prev)
            entry["magazine_url"] = f"https://ctp-magazine.github.io/syndicated/{path.stem}/"
            # Dec 18, 2026 guard: an image once attached is never
            # blanked by a regen (md may lag the index).
            if image:
                entry["image"] = image
            entry["image_usable"] = bool(entry.get("image"))
            if fm.get("image_credit"):
                entry["image_credit"] = fm["image_credit"]
            entries.append(entry)
            continue
        new_count += 1
        publisher = fm.get("publisher", "")
        entries.append({
            "title": fm.get("title", ""),
            "link": link,
            "magazine_url": f"https://ctp-magazine.github.io/syndicated/{path.stem}/",
            "source": publisher,
            "publisher": publisher,
            "feed": fm.get("feed", ""),
            "topic": display_topic(fm.get("topic", "")),
            "date": fm.get("date", ""),
            "excerpt": fm.get("teaser", ""),
            "terms": terms_for(fm.get("class", "")),
            "attribution": f"Credit {publisher} / {fm.get('feed', '')} + link",
            "image": image,
            "image_usable": bool(image),
            "image_credit": fm.get("image_credit", "") or publisher,
            "image_hero_eligible": False,
        })

    # Dec 18, 2026 guard: index is CUMULATIVE and never shrinks.
    # Old entries with no current .md page are kept (they are the
    # 6,291-entry live index; dropping them was the Dec 17 clobber).
    seen_links = {e.get("link") for e in entries}
    for e in old:
        if e.get("link") and e["link"] not in seen_links:
            entries.append(e)
            seen_links.add(e["link"])
    old_images = sum(1 for e in old if e.get("image"))
    new_images = sum(1 for e in entries if e.get("image"))
    if len(entries) < len(old) or new_images < old_images:
        print(f"ABORT: index would shrink {len(old)}->{len(entries)} "
              f"entries, {old_images}->{new_images} images; not writing")
        return 1
    # Newest first, matching the old file's order.
    entries.sort(key=lambda e: e.get("date", ""), reverse=True)
    OUT_JSON.write_text(
        json.dumps(entries, indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Pages: {len(pages)}  entries written: {len(entries)}"
          f"  kept: {kept_count}  new: {new_count}  with image: {with_image}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

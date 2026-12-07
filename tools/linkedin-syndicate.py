#!/usr/bin/env python3
"""linkedin-syndicate.py — CTP Magazine -> LinkedIn poster (BUILD ONLY).

Syndicates Magazine content into the CTP Magazine LinkedIn company page
(https://www.linkedin.com/company/ctp-magazine/, ID 147073573) through the
Magazine's own LinkedIn app ("CTP Magazine", App ID 266843158).

Plan (approved Dec 5, 2026; see docs/src/07-sharing-syndication.md):
- Magazine-original pieces lead. External feeds go out as curated LINKS only
  (headline + 1-2 sentences + link, never full commercial text).
- Allowlist: exactly 10 external feeds (data/linkedin-allowlist.yaml) plus
  Magazine-original, which does not count in the 10.
- Maximum 2 posts a day, checked every 6 hours (workflow runs every 6h).
- Clearance classes: full-text feeds (public domain / CC-BY) free with
  attribution; abstract feeds = abstract + link; excerpt feeds = headline +
  a line + link, never full commercial text.
- The relevance gate (manual Chapter 3) is applied to every candidate: an item
  posts only if its title/excerpt shares a distinctive word or phrase with
  the Magazine's topic vocabulary. Off-topic items are skipped, never posted.

POSTING IS DISABLED BY DEFAULT. Nothing posts until ALL THREE are true:
  1. The Community Management API approval has landed for the CTP Magazine app.
  2. A valid OAuth access token is supplied via LINKEDIN_ACCESS_TOKEN.
  3. Resofactor has approved a test post (LINKEDIN_APPROVED=1) and the run is
     explicitly live (LINKEDIN_DRY_RUN=0).
Without all three, the script runs in DRY-RUN mode: it selects candidates,
formats them, prints exactly what it would post, and writes nothing to
LinkedIn and nothing to the state file.

Usage:
    python3 tools/linkedin-syndicate.py            # dry-run (default, safe)
    python3 tools/linkedin-syndicate.py --dry-run  # same, explicit
    python3 tools/linkedin-syndicate.py --live     # LIVE — triple-gated, see above

State: tools/linkedin-state.json records posted items and dates so the
2/day cap is enforced and nothing is posted twice. Dry-run never writes it.

The build stays generic — never tied to the CTPIDM app ("CTP Disclosure
Meter"). FIN-DSP follows the same pattern later as a separate step.
"""

import json
import os
import re
import sys
import urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent

ALLOWLIST_PATH = REPO / "data" / "linkedin-allowlist.yaml"
ARTICLES_PATH = REPO / "articles.json"
TOPIC_BRANDS_PATH = REPO / "data" / "topic-brands.yaml"
DEV_RECORD_DIR = REPO / "content" / "dev-record"
STATE_PATH = HERE / "linkedin-state.json"

COMPANY_PAGE_ID = "147073573"
COMPANY_PAGE_URL = "https://www.linkedin.com/company/ctp-magazine/"
APP_ID = "266843158"
SITE_URL = "https://ctp-magazine.github.io"

MAX_POSTS_PER_DAY = 2
MAX_POSTS_PER_RUN = 1
LINKEDIN_MAX_CHARS = 3000
POST_CHAR_BUDGET = 2800  # leave headroom under LinkedIn's 3000 limit

# --- Relevance gate (manual Chapter 3 word checker) -------------------------
# Common words are ignored; short words count only when distinctive.
STOP_WORDS = {
    "star", "photo", "display", "bright", "space", "science", "nasa", "sky",
    "night", "light", "day", "show", "future", "the", "and", "of", "to",
    "in", "a", "an", "for", "with", "on", "by", "from", "at", "is", "are",
    "was", "were", "be", "been", "it", "its", "this", "that", "as", "or",
    "but", "not", "new", "first", "top", "more", "than", "into", "over",
    "after", "before", "between", "about", "how", "what", "when", "why",
    "your", "their", "our", "has", "have", "had", "will", "would", "could",
    "should", "may", "might", "can", "all", "also", "one", "two", "three",
    "image", "images", "video", "watch", "read", "says", "said", "just",
    "get", "gets", "make", "makes", "take", "takes", "come", "comes",
}
# Distinctive short words (Chapter 3): allowed even though < 4 letters.
DISTINCTIVE_SHORT = {"ufo", "uap", "sun", "esa", "ctp", "ai", "nasa"}
# Known subject phrases (Chapter 3): a shared two-word phrase passes.
KNOWN_PHRASES = {
    "night sky", "dark sky", "full moon", "black hole", "near death",
    "c-domain", "deep space", "solar wind", "milky way",
    "artificial intelligence",
}

# Extra distinctive vocabulary for the Magazine's lanes (beyond topic names).
CORE_TERMS = {
    "ufo", "uap", "disclosure", "consciousness", "telescope", "observatory",
    "planet", "galaxy", "nebula", "quasar", "pulsar", "exoplanet",
    "astronaut", "cosmonaut", "spacecraft", "rocket", "satellite", "orbit",
    "lunar", "martian", "interstellar", "extraterrestrial", "alien",
    "quantum", "relativity", "particle", "plasma", "fusion", "antimatter",
    "robot", "robotics", "cyborg", "android", "drone", "autonomous",
    "linux", "kernel", "opensource", "software", "developer", "github",
    "blockchain", "cryptocurrency", "bitcoin", "cybersecurity", "hacker",
    "neuroscience", "neuron", "brain", "mindfulness", "meditation",
    "spirituality", "paranormal", "psychic", "telepathy", "afterlife",
    "archaeology", "ancient", "pyramid", "artifact", "fossil", "dinosaur",
    "ocean", "marine", "climate", "sustainability", "renewable", "solar",
    "genome", "dna", "biotech", "vaccine", "medicine", "therapy",
    "virtual", "augmented", "headset", "metaverse", "hologram",
    "gaming", "esports", "cinema", "documentary", "festival",
    "philosophy", "ethics", "futurism", "transhumanism", "singularity",
}


def _tokens(text):
    return re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)?", (text or "").lower())


def build_vocabulary():
    """Topic vocabulary: topic slugs + branded names + core lane terms."""
    vocab = set(CORE_TERMS)
    try:
        import yaml
        brands = yaml.safe_load(TOPIC_BRANDS_PATH.read_text()) or {}
        for slug, name in brands.items():
            vocab.update(_tokens(str(slug).replace("-", " ")))
            vocab.update(_tokens(str(name)))
    except Exception:
        pass
    # Topic page titles, if readable.
    topics_dir = REPO / "content" / "topics"
    if topics_dir.is_dir():
        for f in topics_dir.glob("*.md"):
            try:
                head = f.read_text()[:800]
                m = re.search(r"^title:\s*[\"']?(.*?)[\"']?\s*$", head, re.M)
                if m:
                    vocab.update(_tokens(m.group(1)))
            except Exception:
                continue
    return {w for w in vocab if w not in STOP_WORDS or w in DISTINCTIVE_SHORT}


def relevance_pass(title, excerpt, vocab):
    """Chapter 3 word checker: pass on a shared distinctive word/phrase."""
    text = f"{title or ''} {excerpt or ''}".lower()
    words = set(_tokens(text))
    distinctive = {
        w for w in words
        if (len(w) >= 4 and w not in STOP_WORDS) or w in DISTINCTIVE_SHORT
    }
    if distinctive & vocab:
        return True, sorted(distinctive & vocab)[:5]
    bigrams = {
        f"{a} {b}" for a, b in zip(_tokens(text), _tokens(text)[1:])
    }
    if bigrams & KNOWN_PHRASES:
        return True, sorted(bigrams & KNOWN_PHRASES)
    return False, []


# --- Inputs ------------------------------------------------------------------

def load_allowlist():
    import yaml
    data = yaml.safe_load(ALLOWLIST_PATH.read_text()) or {}
    feeds = data.get("feeds", [])
    if len(feeds) != 10:
        raise SystemExit(
            f"Allowlist must hold exactly 10 external feeds, found {len(feeds)} "
            f"in {ALLOWLIST_PATH}"
        )
    return feeds


def load_articles():
    return json.loads(ARTICLES_PATH.read_text())


def parse_front_matter(path):
    text = path.read_text()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    fm = {}
    if m:
        import yaml
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except Exception:
            fm = {}
    return fm


def load_originals():
    """Magazine-original pieces: Dev Record entries (the Magazine's own writing)."""
    originals = []
    if not DEV_RECORD_DIR.is_dir():
        return originals
    for f in sorted(DEV_RECORD_DIR.glob("*.md")):
        if f.name.startswith("_"):
            continue
        fm = parse_front_matter(f)
        slug = f.stem
        originals.append({
            "kind": "original",
            "id": f"dev-record:{slug}",
            "title": fm.get("title", slug),
            "date": str(fm.get("date", "")),
            "summary": fm.get("summary", ""),
            "url": f"{SITE_URL}/dev-record/{slug}/",
        })
    originals.sort(key=lambda o: o["date"], reverse=True)
    return originals


def load_state():
    if STATE_PATH.exists():
        try:
            return json.loads(STATE_PATH.read_text())
        except Exception:
            return {"posted": []}
    return {"posted": []}


def save_state(state):
    STATE_PATH.write_text(json.dumps(state, indent=1, sort_keys=True) + "\n")


# --- Formatting ---------------------------------------------------------------

def _sentences(text, n=2):
    """First n sentences of a text, cleaned to plain single-spaced text."""
    text = re.sub(r"\s+", " ", (text or "").strip())
    parts = re.split(r"(?<=[.!?])\s+", text)
    parts = [p.strip() for p in parts if p.strip()]
    return " ".join(parts[:n])


# Feed excerpts sometimes arrive as nav-menu word salad or site boilerplate
# (e.g. "Earth Observatory ... All Topics ... Global Maps ...") rather than a
# real summary. A lead sentence is junk when it carries a nav/boilerplate
# marker, or when most of its words repeat. Junk leads are dropped entirely —
# the post then goes out as headline + link + attribution, which reads clean.
BOILERPLATE_MARKERS = (
    "all topics", "more content", "global maps", "discover the cosmos",
    "each day a different", "astronomy picture of the day", "read more",
    "click here", "sign up", "subscribe", "follow us", "topics all",
    "collections", "explorer topics",
)


def _clean_lead(text, n=2):
    """First n sentences that read like a real summary, not nav/boilerplate.
    Returns '' when no sentence passes — the caller then omits the lead."""
    text = re.sub(r"\s+", " ", (text or "").strip())
    parts = re.split(r"(?<=[.!?])\s+", text)
    good = []
    for p in parts:
        p = p.strip()
        if len(p) < 20:
            continue
        if p.rstrip().endswith("…"):
            continue  # truncated fragment, not a complete sentence
        if re.match(r"^\d{4}\s", p):
            continue  # date header (e.g. "2026 December 6 ..."), not a summary
        low = p.lower()
        if any(m in low for m in BOILERPLATE_MARKERS):
            continue
        words = _tokens(p)
        if not words:
            continue
        if len(set(words)) / len(words) < 0.6:
            continue  # mostly repeated words: nav salad
        good.append(p)
        if len(good) >= n:
            break
    return " ".join(good)


def _trim(text, budget):
    if len(text) <= budget:
        return text
    cut = text[:budget].rsplit(" ", 1)[0]
    return cut.rstrip(" .,;:") + "…"


def format_post(candidate):
    """Format one candidate per its clearance class. Never full commercial text."""
    title = (candidate.get("title") or "").strip()
    url = candidate.get("url") or candidate.get("link") or ""
    terms = candidate.get("terms", "excerpt")
    source = candidate.get("source") or candidate.get("publisher") or ""
    attribution = candidate.get("attribution") or ""

    if candidate["kind"] == "original":
        summary = _sentences(candidate.get("summary") or "", 2)
        body = f"{title}\n\n{summary}\n\nRead the full Dev Record: {url}"
        body += "\n\n— Reso\nFounder, CTP Magazine\nctp-magazine.github.io"
        return _trim(body, POST_CHAR_BUDGET)

    excerpt = candidate.get("excerpt") or ""
    if terms == "full":
        # Full-text feeds (public domain / CC-BY): free with attribution.
        # Still post a curated summary + link, not the full article text.
        lead = _clean_lead(excerpt, 2)
    elif terms == "abstract":
        lead = _clean_lead(excerpt, 2)
    else:
        # Excerpt feeds: headline + ONE line + link, never full text.
        lead = _clean_lead(excerpt, 1)
    if lead:
        body = f"{title}\n\n{lead}\n\nRead more: {url}" if terms != "abstract" \
            else f"{title}\n\n{lead}\n\nRead the abstract: {url}"
    else:
        # No clean summary available: headline + link only. Never post junk.
        body = f"{title}\n\nRead more: {url}"
    if source:
        body += f"\n\nvia {source}"
        if attribution and attribution.lower() not in source.lower():
            body += f" — {attribution}"
    return _trim(body, POST_CHAR_BUDGET)


# --- Selection ---------------------------------------------------------------

def select_candidates(allowlist, articles, originals, state, vocab, limit=2):
    """Pick the next candidates: originals lead, then newest allowlist items
    that pass the relevance gate. Skips anything already posted."""
    posted_ids = {p["id"] for p in state.get("posted", [])}
    today = date.today().isoformat()
    posted_today = sum(1 for p in state.get("posted", []) if p.get("date") == today)
    remaining = MAX_POSTS_PER_DAY - posted_today
    if remaining <= 0:
        return [], posted_today, []
    limit = min(limit, remaining)

    allowed_feeds = {f["feed"]: f for f in allowlist}
    picked, skipped = [], []

    # 1. Magazine-original leads.
    for orig in originals:
        if len(picked) >= limit:
            break
        if orig["id"] in posted_ids:
            continue
        ok, why = relevance_pass(orig["title"], orig["summary"], vocab)
        if ok:
            picked.append(orig)
        else:
            skipped.append((orig["id"], orig["title"], "relevance gate: no match"))

    # 2. Newest allowlist items, newest first, gate-checked.
    if len(picked) < limit:
        by_feed = {}
        for a in articles:
            feed = a.get("feed")
            if feed in allowed_feeds:
                by_feed.setdefault(feed, []).append(a)
        pool = []
        for feed, items in by_feed.items():
            items.sort(key=lambda a: a.get("date", ""), reverse=True)
            for a in items[:5]:  # newest 5 per feed; gate picks the first pass
                pool.append((feed, a))
        pool.sort(key=lambda t: t[1].get("date", ""), reverse=True)
        seen_feeds = set()
        for feed, a in pool:
            if len(picked) >= limit:
                break
            ident = a.get("link") or a.get("url") or a.get("title")
            if ident in posted_ids:
                continue
            if feed in seen_feeds:
                continue  # one item per feed per run keeps the mix broad
            ok, why = relevance_pass(a.get("title"), a.get("excerpt"), vocab)
            if not ok:
                skipped.append((ident, a.get("title", ""), "relevance gate: no match"))
                continue
            meta = allowed_feeds[feed]
            picked.append({
                "kind": "external",
                "id": ident,
                "title": a.get("title", ""),
                "excerpt": a.get("excerpt", ""),
                "url": a.get("link") or "",
                "source": a.get("source") or a.get("publisher") or meta["name"],
                "publisher": meta["name"],
                "terms": meta["terms"],
                "attribution": meta.get("attribution", ""),
                "date": a.get("date", ""),
                "feed": feed,
            })
            seen_feeds.add(feed)
    return picked, posted_today, skipped


# --- LinkedIn posting (TRIPLE-GATED — never runs in dry-run) -----------------

def post_to_linkedin(text, article_url):
    """POST one article share to the CTP Magazine company page.

    Requires: LINKEDIN_ACCESS_TOKEN (OAuth 2.0 token for the CTP Magazine app,
    obtained AFTER the Community Management API approval) and the explicit
    approvals below. Raises if any gate is missing.
    """
    token = os.environ.get("LINKEDIN_ACCESS_TOKEN", "")
    if os.environ.get("LINKEDIN_DRY_RUN", "1") != "0":
        raise RuntimeError("Refusing to post: LINKEDIN_DRY_RUN is not 0.")
    if os.environ.get("LINKEDIN_APPROVED", "") != "1":
        raise RuntimeError(
            "Refusing to post: Resofactor has not approved a test post "
            "(LINKEDIN_APPROVED=1 required)."
        )
    if not token:
        raise RuntimeError(
            "Refusing to post: no LINKEDIN_ACCESS_TOKEN. The token comes from "
            "the OAuth 2.0 flow for the CTP Magazine app after the Community "
            "Management API approval lands."
        )
    payload = {
        "author": f"urn:li:organization:{COMPANY_PAGE_ID}",
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {"text": text},
                "shareMediaCategory": "ARTICLE",
                "media": [{"status": "READY", "originalUrl": article_url}],
            }
        },
        "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"},
    }
    req = urllib.request.Request(
        "https://api.linkedin.com/rest/posts",
        data=json.dumps(payload).encode(),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "X-Restli-Protocol-Version": "2.0.0",
            "LinkedIn-Version": "202401",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.status, resp.read().decode()[:500]


# --- Main --------------------------------------------------------------------

def main(argv):
    live = "--live" in argv
    dry_run = not live
    if live:
        os.environ["LINKEDIN_DRY_RUN"] = "0"

    allowlist = load_allowlist()
    articles = load_articles()
    originals = load_originals()
    state = load_state()
    vocab = build_vocabulary()

    picked, posted_today, skipped = select_candidates(
        allowlist, articles, originals, state, vocab, limit=2
    )
    print(f"Allowlist: {len(allowlist)} external feeds + Magazine-original")
    print(f"Posted today: {posted_today}/{MAX_POSTS_PER_DAY} "
          f"(cap {MAX_POSTS_PER_DAY}/day, max {MAX_POSTS_PER_RUN}/run)")
    print(f"Magazine-original candidates: {len(originals)} Dev Record pieces")
    print(f"Skipped by relevance gate: {len(skipped)}")
    for ident, title, why in skipped[:10]:
        print(f"  - SKIP {title[:80]} ({why})")
    print()

    if not picked:
        print("Nothing to post this run.")
        return 0

    for i, cand in enumerate(picked, 1):
        text = format_post(cand)
        print(f"=== Post {i} ({cand['kind']}, {cand.get('feed') or cand['id']}) ===")
        print(f"Title: {cand['title']}")
        print(f"URL: {cand.get('url') or cand.get('link')}")
        print(f"Chars: {len(text)} / {LINKEDIN_MAX_CHARS}")
        print("--- text ---")
        print(text)
        print("--- end ---\n")
        if dry_run:
            print("[DRY-RUN] Would post the above. Nothing sent, state untouched.\n")
            continue
        # LIVE: one post per run, triple-gated inside post_to_linkedin().
        if i > MAX_POSTS_PER_RUN:
            print("[LIVE] Per-run cap reached; leaving the rest for the next run.\n")
            break
        try:
            status, body = post_to_linkedin(text, cand.get("url") or cand.get("link"))
        except Exception as exc:
            print(f"[LIVE] POST FAILED: {exc}")
            return 1
        print(f"[LIVE] Posted (HTTP {status}).")
        state.setdefault("posted", []).append({
            "id": cand["id"],
            "date": date.today().isoformat(),
            "title": cand["title"],
            "url": cand.get("url") or cand.get("link"),
            "kind": cand["kind"],
        })
        save_state(state)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

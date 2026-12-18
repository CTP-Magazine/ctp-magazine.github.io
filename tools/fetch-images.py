#!/usr/bin/env python3
"""Fetch public-domain images for CTP Magazine articles.

Sources (in order):
  1. Wikimedia Commons — file page licence must be Public domain or CC0
     ONLY. Anything else (CC BY, CC BY-SA, GFDL, ...) is rejected.
  3. Feed-image fallback (Dec 6, 2026 — Resofactor's decision): ONLY when
     Commons + NASA return no passing candidate, the feed entry's own
     image (enclosure / media:content / media:thumbnail, else the first
     <img> in the entry content). It is downloaded, downscaled and stored
     exactly like a cleared image, credited visibly to its publisher —
     never hotlinked, and never preferred over a cleared match.

NEVER: AI-generated images, hotlinks to other publishers. Images are downloaded, downscaled to max 1200 px wide,
stored in the dedicated media repo (CTP-Magazine/ctp-magazine-images —
NOT the Magazine repo, which has a 1 GB GitHub Pages cap), and served from
its project Pages:
    https://ctp-magazine.github.io/ctp-magazine-images/images/<slug>/<file>.jpg

Mobile variants (Dec 6, 2026): every stored image also gets
<file>-800.jpg (mobile) and <file>-400.jpg (list thumbnail) in the same
folder, same JPEG quality, never upscaled. The templates serve them via
srcset (see layouts/partials/responsive-img.html), so phones download the
small file instead of the 1200 px one. Push them with the full image —
same command, same folder — or they 404 on the live site.

Local staging mirrors the media-repo layout under tools/image-store/.
Push staged images with:
    python3 ~/workspace/push_files.py CTP-Magazine ctp-magazine-images \\
        tools/image-store "Add images for <slugs>" images/<slug>/<file>.jpg ...

The tool updates, LOCALLY ONLY, the article's .md front matter
(image: + image_credit: + image_license: + image_source_url: +
image_source_label:) and its articles.json entry (same fields).
layouts/_default/single.html renders the image with the credit line
visibly directly under it:
    Image: <credit> — <license>, via <a href="<source_url>"><source_label></a>
Nothing here pushes to the Magazine repo.

Per-image log: tools/image-log.json (slug -> file-page URL, licence,
credit line, date checked). No match -> text-only card (correct fallback).

HOOKUP (live since Dec 6, 2026): fetch-feeds.py calls
find_image_for_article per new article at publish time (cap 300/run),
and once per rewrite of an imageless page that is not already logged
no_match / download_failed. The workflow step that closes the loop (Pillow install, media-repo
push, git-add) lives in tools/fetch-images-workflow-step.md — the API
token cannot push workflow files, so that file is a cafe web-UI job.

RELEVANCE GATE (Dec 6, 2026; topic gate Dec 17, 2026): every
candidate is scored against the ARTICLE title + topic
(relevance_score) before download and must match the article TOPIC
(TOPIC_VISUAL_TERMS); UFO/UAP articles get UFO/UAP/radar imagery
only. A single shared token is never enough — the Geminid case (an Army
"BRIGHT STAR 25" photo for a meteor-shower article, matched on
"star displays") is rejected. A failed candidate tries the next one
(max 3); if none passes the article stays a text-only card, exactly
like a no-match. Audit what is already attached, flag only: --audit.

Usage:
  python3 fetch-images.py --article <md-stem>        single article
  python3 fetch-images.py --batch 5                   first 5 imageless .md pages
  python3 fetch-images.py --batch 5 --offset 10      next 5 after offset
  python3 fetch-images.py --all                       all imageless .md pages
  python3 fetch-images.py --article <stem> --dry-run  search only, no download
  python3 fetch-images.py --article <stem> --force    redo an imaged article
  python3 fetch-images.py --audit                    score attached images, flag only
  python3 fetch-images.py --audit --audit-limit 20  audit the first 20 attached

Batch drives off the .md pages (357), not articles.json (278 entries,
only 97 of which have a .md). The articles.json entry is updated when
one exists for the slug.
"""
import argparse
import hashlib
import html
import json
import os
import re
import shutil
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

try:
    from PIL import Image
except ImportError:
    # The GitHub Actions workflow (.github/workflows/fetch-feeds.yml)
    # has no Pillow install step, and the API token used for pushes
    # lacks the `workflow` scope needed to add one. Bootstrap it here
    # instead: pip-install Pillow into the running interpreter (the
    # Actions runner has network + pip), then import again. If that
    # fails for any reason, fall back to Image = None and
    # download_and_store stores the already-sized source bytes as-is.
    Image = None
    try:
        import subprocess
        print("Pillow not found — installing it now (pip install Pillow)…",
              file=sys.stderr)
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "--quiet",
             "--disable-pip-version-check", "Pillow"],
            timeout=300, check=False)
        import importlib
        importlib.invalidate_caches()
        from PIL import Image
        print("Pillow installed.", file=sys.stderr)
    except Exception as _pillow_exc:  # never let the bootstrap break a run
        print(f"Pillow bootstrap failed ({_pillow_exc}); "
              "continuing without downscaling.", file=sys.stderr)
        Image = None

BASE = os.path.dirname(os.path.abspath(__file__))
HUGO_ROOT = os.path.dirname(BASE)
ARTICLES_JSON = os.path.join(HUGO_ROOT, "articles.json")
CONTENT_DIR = os.path.join(HUGO_ROOT, "content", "syndicated")
STORE_DIR = os.environ.get("CTP_IMAGE_STORE_DIR") or os.path.join(BASE, "image-store")
LOG_PATH = os.path.join(BASE, "image-log.json")

UA = {"User-Agent": "CTP-Magazine/1.0 (public-domain image fetcher; contact info@ctp-energy.com)"}
COMMONS_API = "https://commons.wikimedia.org/w/api.php"
NASA_API = "https://images-api.nasa.gov/search"
NASA_ITEM_API = "https://images-api.nasa.gov/item"
PAGES_BASE = os.environ.get(
    "CTP_IMAGE_PAGES_BASE",
    "https://ctp-magazine.github.io/ctp-magazine-images")
MAX_WIDTH = 1200
# Mobile variants (Dec 6, 2026 — phones were downloading the full 1200 px
# file even for a 120 px list thumbnail). download_and_store writes, next
# to each full image, an 800 px mobile version and a 400 px thumbnail
# version: <base>-800.jpg and <base>-400.jpg, same JPEG quality. The
# templates serve them via srcset, so the browser picks the right file;
# the full 1200 px file is untouched and stays the default src.
MOBILE_WIDTH = 800
THUMB_WIDTH = 400
VARIANT_WIDTHS = (MOBILE_WIDTH, THUMB_WIDTH)

ACCEPTED_LICENSES = {"public domain", "cc0"}

STOPWORDS = {
    "a", "an", "the", "and", "or", "of", "to", "in", "on", "for", "with",
    "by", "at", "from", "is", "are", "was", "were", "be", "been", "it",
    "its", "this", "that", "these", "those", "as", "but", "not", "no",
    "new", "more", "how", "why", "what", "when", "could", "would", "can",
    "may", "might", "than", "then", "after", "before", "over", "under",
    "into", "about", "between", "says", "say", "said", "report", "study",
    "finds", "found", "shows", "show", "reveals", "first", "next", "just",
    "also", "here", "there", "their", "his", "her", "our", "your", "one",
    "two", "three", "per", "via", "using", "used", "use", "among",
    "el", "la", "los", "las", "de", "del", "en", "un", "una", "et", "le",
    "der", "die", "das",
    # Generic headline words — never the subject of a picture. They must not
    # drive queries or count as title overlap, or a "scientists discover"
    # query picks a supernova photo for a Mars article and a "making"
    # query picks a decision-model diagram for an El Niño article.
    "scientists", "scientist", "discover", "discovers", "discovered",
    "discovery", "studies", "research", "researchers", "researcher",
    "reveal", "find", "reports", "making", "makes", "made", "comes",
    "coming", "goes", "going", "takes", "taking", "gets", "getting",
    "gives", "giving", "puts", "putting", "situation", "worse", "bad",
    "unprecedented", "danger", "awaiting", "soon", "tonight", "today",
    "tomorrow", "ahead", "around", "between", "within", "without",
    "across", "through", "during", "update", "news", "watch", "peak",
    "eyes", "great", "calendar", "see", "sees", "seen", "look", "looks",
    "looking", "way", "ways", "thing", "things", "part", "parts",
    "year", "years", "month", "months", "week", "weeks", "day", "days",
    "time", "times", "world",
    # Contraction fragments and auxiliaries that leak through tokenising
    # ("Here's" -> "heres", "will" is not a subject word).
    "will", "shall", "heres", "theres", "whats", "thats", "dont", "cant",
    "wont", "isnt", "arent", "doesnt", "didnt", "couldnt", "shouldnt",
    "wouldnt", "aint", "lets", "hows", "whens", "wheres", "whys",
    # Adjectives and filler that are never a picture's subject.
    "fast", "powerful", "strong", "massive", "huge", "giant", "tiny",
    "little", "big", "small", "best", "top", "worst", "key", "main",
    "prime", "super", "ultra", "mega", "major", "extreme",
    "meet", "meets", "met", "miss", "mr", "mrs", "ms", "dr", "st",
    "ive", "youre", "theyre", "weve",
    # Non-subject descriptors (Dec 17, 2026): "young" alone matched a
    # Victorian "Young Woman Drawing" to a Huey-pilot article in the
    # UFO section. Age/person/format words are never a picture's
    # subject on their own and must not drive queries or relevance.
    "young", "old", "personal", "note", "notes", "hour", "hours",
    "woman", "women", "man", "men", "girl", "girls", "boy", "boys",
    "people", "person", "drawing", "drawings", "painting", "paintings",
    "portrait", "portraits", "vintage", "antique", "throwback",
    "episode", "ep", "part", "chapter", "volume", "edition",
}

# Relevance gate (Dec 6, 2026): words that turn up in almost any image
# title, description or category and say nothing about the subject. A
# match on one of these alone is NEVER relevance — the Geminid case was
# an Army "BRIGHT STAR 25" photo whose only shared token with the
# meteor-shower article was "display". These are compared stemmed (see
# _GENERIC_STEMS below), so both "display" and "displays" are covered.
RELEVANCE_GENERIC_WORDS = STOPWORDS | {
    "star", "stars", "photo", "photos", "photograph", "photographs",
    "photography", "picture", "pictures", "image", "images",
    "display", "displays", "displayed", "bright", "brightness",
    "view", "views", "viewed", "day", "days", "show", "shows", "shown",
    "shot", "shots", "scene", "scenes", "sky", "night", "light",
    "lights", "lighting", "dark", "black", "white", "blue", "red",
    "green", "yellow", "orange", "purple", "pink", "brown", "gray",
    "grey", "color", "colour", "colors", "colours", "full", "close",
    "closeup", "detail", "details", "taken", "general",
    "illustration", "illustrations", "diagram", "diagrams",
    "map", "maps", "chart", "charts", "graph", "graphs",
    "file", "files", "uploaded", "upload", "created", "creator",
    "original", "version", "versions", "derivative", "featured",
    "public", "domain", "copyright", "license", "licensed",
    "space", "science", "nasa",
    "work", "works", "campaign", "competition", "self", "published",
    "category", "categories", "aerial", "future",
}
# Short words that are distinctive anyway: "ufo" is the magazine's core
# topic word and is only 3 letters, so the length>=4 rule below would
# wrongly drop it. These count as distinctive despite their length.
RELEVANCE_SHORT_DISTINCTIVE = {"ufo", "uap", "sun", "esa"}
# Subject phrases made of generic words ("night sky" is two generic
# words, but it is a real subject). A shared phrase from this list
# counts even though its words are generic.
RELEVANCE_SUBJECT_PHRASES = {"night sky", "dark sky", "full moon"}
# How many relevance-failed candidates to try before giving up and
# leaving the article a text-only card.
MAX_RELEVANCE_TRIES = 3

# Topic-matching gate (Dec 17, 2026, Resofactor's order): an image must
# match the article's TOPIC, not just share one word with its title.
# Every topic has a visual vocabulary; a candidate whose title /
# description / categories contain none of it is rejected unless it
# shares >=2 distinctive title words or a title phrase (a specific
# subject image whose metadata simply lacks the vocabulary word).
# UFO/UAP is STRICT, no title exception: every image in that section
# must be a UFO / UAP / radar image (his words Dec 17: "all of those
# UFO or UAP articles should have photos of UFOs or uap's"), so a
# portrait, a flag, a fishing photo or a Victorian drawing can never
# attach there again. Keys match as substrings of the normalised
# topic ("ufo", "UFOs & UAPs (CTPcraft)", "space", ...), most
# specific first. Topics not listed (general / aggregator) get the
# strengthened title rule only.
TOPIC_VISUAL_TERMS = [
    ("ufo", {"ufo", "uap", "unidentified", "extraterrestrial", "alien",
             "spacecraft", "saucer", "radar", "orb", "abduction",
             "anomalous", "phenomena", "nhi", "sighting", "sightings"}),
    ("uap", {"ufo", "uap", "unidentified", "extraterrestrial", "alien",
             "spacecraft", "saucer", "radar", "orb", "abduction",
             "anomalous", "phenomena", "nhi", "sighting", "sightings"}),
    ("astrobiology", {"alien", "extraterrestrial", "mars", "exoplanet",
                      "seti", "biosignature", "life", "planet"}),
    ("seti", {"alien", "extraterrestrial", "seti", "radio", "telescope",
              "signal", "exoplanet"}),
    ("space", {"space", "nasa", "rocket", "satellite", "orbit", "moon",
               "mars", "planet", "star", "galaxy", "nebula", "telescope",
               "astronaut", "spacecraft", "solar", "lunar", "asteroid",
               "comet", "universe", "cosmos", "launch"}),
    ("astronomy", {"star", "galaxy", "nebula", "telescope", "planet",
                   "moon", "solar", "comet", "asteroid", "universe",
                   "cosmos", "astronomy", "observatory"}),
    ("aviation", {"aircraft", "airplane", "jet", "fighter", "airport",
                  "aviation", "pilot", "flight", "helicopter", "drone",
                  "aerospace", "missile", "runway"}),
    ("aerospace", {"aircraft", "jet", "rocket", "spacecraft", "aviation",
                   "aerospace", "satellite", "missile", "drone"}),
    ("consciousness", {"brain", "consciousness", "mind", "meditation",
                       "neuron", "neural", "psychedelic", "dream",
                       "awareness", "cognition", "eeg"}),
    ("psychology", {"brain", "psychology", "mind", "neuron", "neural",
                    "behaviour", "behavior", "cognition", "mental",
                    "therapy", "emotion"}),
    ("neuroscience", {"brain", "neuron", "neural", "neuroscience",
                      "synapse", "cortex", "eeg", "mri"}),
    ("mindfulness", {"meditation", "mindfulness", "yoga", "zen",
                     "breathing", "calm", "buddha", "mind"}),
    ("spirituality", {"meditation", "spiritual", "temple", "sacred",
                      "prayer", "buddha", "yoga", "soul", "ritual"}),
    ("paranormal", {"ghost", "haunted", "paranormal", "psychic",
                    "spirit", "seance", "occult", "vampire", "cemetery"}),
    ("physics", {"physics", "quantum", "particle", "atom", "atomic",
                 "laser", "photon", "electron", "relativity",
                 "laboratory", "experiment", "accelerator", "plasma"}),
    ("nbic", {"nano", "nanotechnology", "biotech", "brain", "robot",
              "computer", "dna", "cell", "laboratory", "microscope"}),
    ("environment", {"climate", "forest", "ocean", "river", "wildlife",
                     "pollution", "carbon", "glacier", "desert",
                     "nature", "earth", "storm", "flood", "wildfire"}),
    ("climate", {"climate", "carbon", "glacier", "storm", "flood",
                 "wildfire", "drought", "emission", "earth", "ocean"}),
    ("energy", {"energy", "solar", "wind", "battery", "nuclear",
                "power", "electric", "turbine", "fusion", "hydrogen",
                "grid", "reactor"}),
    ("cybersecurity", {"computer", "hacker", "security", "cyber",
                       "encryption", "password", "network", "code",
                       "server", "malware", "privacy"}),
    ("cryptocurrency", {"bitcoin", "crypto", "cryptocurrency",
                        "blockchain", "coin", "ethereum", "mining",
                        "wallet", "token"}),
    ("blockchain", {"blockchain", "bitcoin", "crypto", "coin",
                    "ethereum", "ledger", "token"}),
    ("robotics", {"robot", "robotics", "android", "drone", "machine",
                  "automation", "mechanical"}),
    ("linux", {"linux", "computer", "code", "terminal", "software",
               "kernel", "open", "source", "desktop", "server"}),
    ("software", {"software", "code", "computer", "programming",
                  "developer", "app", "screen", "keyboard"}),
    ("computing", {"computer", "computing", "chip", "processor",
                   "circuit", "keyboard", "server", "code", "screen"}),
    ("technology", {"computer", "technology", "robot", "chip",
                    "circuit", "device", "screen", "ai", "artificial",
                    "intelligence", "machine", "digital"}),
    ("gaming", {"game", "gaming", "video", "console", "controller",
                "arcade", "esports", "player"}),
    ("amiga", {"amiga", "computer", "retro", "commodore", "disk",
               "keyboard", "demo", "tracker"}),
    ("medicine", {"medical", "medicine", "doctor", "hospital", "cell",
                  "dna", "virus", "vaccine", "laboratory", "microscope",
                  "patient", "surgery", "brain"}),
    ("biotechnology", {"dna", "cell", "laboratory", "microscope",
                       "gene", "genetic", "virus", "biotech", "protein"}),
    ("health", {"health", "medical", "doctor", "exercise", "food",
                "nutrition", "sleep", "yoga", "body", "wellness"}),
    ("oceans", {"ocean", "sea", "marine", "whale", "shark", "coral",
                "fish", "underwater", "wave", "coast", "ship"}),
    ("marine", {"ocean", "sea", "marine", "whale", "shark", "coral",
                "fish", "underwater", "wave", "coast"}),
    ("nature", {"nature", "wildlife", "forest", "animal", "bird",
                "tree", "river", "mountain", "flower", "wolf", "bear"}),
    ("wildlife", {"wildlife", "animal", "bird", "forest", "nature",
                  "wolf", "bear", "elephant", "tiger"}),
    ("film", {"film", "movie", "cinema", "camera", "actor", "actress",
              "television", "tv", "media", "studio"}),
    ("media", {"film", "movie", "television", "tv", "media", "camera",
               "studio", "broadcast", "news"}),
    ("arts", {"art", "painting", "sculpture", "museum", "artist",
              "culture", "music", "theatre", "theater", "gallery"}),
    ("culture", {"culture", "art", "museum", "music", "festival",
                 "theatre", "theater", "heritage", "tradition"}),
    ("archaeology", {"archaeology", "ancient", "ruin", "ruins", "temple",
                     "pyramid", "artifact", "artefact", "excavation",
                     "tomb", "fossil", "stone"}),
    ("ancient", {"ancient", "ruin", "ruins", "temple", "pyramid",
                 "artifact", "artefact", "tomb", "stone", "egypt",
                 "roman", "greek"}),
    ("philosophy", {"philosophy", "philosopher", "ethics", "logic",
                    "thinker", "book", "library", "statue", "greek"}),
    ("virtual", {"virtual", "reality", "vr", "headset", "augmented",
                 "metaverse", "avatar", "digital"}),
    ("futurism", {"future", "futuristic", "robot", "city", "space",
                  "technology", "transhuman", "cyborg", "ai"}),
    ("transhumanism", {"future", "robot", "cyborg", "human",
                       "technology", "brain", "implant", "ai"}),
    ("science", {"science", "laboratory", "experiment", "research",
                 "scientist", "microscope", "telescope", "space",
                 "earth", "technology", "future"}),
]
TOPIC_STRICT_KEYS = {"ufo", "uap"}
# Last-resort topic imagery (Dec 17, 2026): when the title search and
# the publisher's own image both fail, a cleared image OF THE TOPIC
# beats a blank card (Resofactor: articles must not sit imageless, and
# images must match the topic). Candidate must carry a topic term in
# its file title; UFO/UAP keeps its strict list above.
TOPIC_FALLBACK_QUERIES = {
    "space": ["nebula telescope", "rocket launch", "planet mars"],
    "astronomy": ["nebula telescope", "galaxy stars", "observatory telescope"],
    "aviation": ["aircraft flight", "jet aircraft", "airport runway"],
    "aerospace": ["rocket launch", "spacecraft orbit", "satellite orbit"],
    "consciousness": ["brain neuron", "meditation mind", "neural network brain"],
    "psychology": ["brain neuron", "psychology mind", "neural synapse"],
    "neuroscience": ["brain neuron", "neural synapse", "brain cortex"],
    "mindfulness": ["meditation yoga", "zen meditation", "buddha meditation"],
    "spirituality": ["temple meditation", "sacred temple", "buddha statue"],
    "paranormal": ["haunted cemetery", "ghost cemetery", "occult seance"],
    "physics": ["particle accelerator", "quantum physics laboratory", "laser laboratory"],
    "nbic": ["nanotechnology laboratory", "microscope laboratory", "dna cell"],
    "environment": ["forest climate", "glacier ocean", "wildfire forest"],
    "climate": ["glacier climate", "storm flood", "carbon emission"],
    "energy": ["solar panel", "wind turbine", "nuclear reactor"],
    "cybersecurity": ["computer security", "encryption code", "server network"],
    "cryptocurrency": ["bitcoin coin", "cryptocurrency mining", "blockchain coin"],
    "blockchain": ["bitcoin coin", "blockchain ledger", "cryptocurrency coin"],
    "robotics": ["robot machine", "android robot", "drone machine"],
    "linux": ["linux terminal", "computer code", "software desktop"],
    "software": ["computer code", "programming keyboard", "software screen"],
    "computing": ["computer chip", "circuit processor", "computer keyboard"],
    "technology": ["computer technology", "robot technology", "circuit chip"],
    "gaming": ["video game console", "arcade game", "game controller"],
    "amiga": ["amiga computer", "commodore computer", "retro computer"],
    "medicine": ["hospital doctor", "microscope laboratory", "virus cell"],
    "biotechnology": ["dna laboratory", "microscope cell", "gene laboratory"],
    "health": ["exercise health", "nutrition food", "yoga wellness"],
    "oceans": ["ocean whale", "coral reef fish", "ocean wave coast"],
    "marine": ["ocean whale", "coral fish", "underwater ocean"],
    "nature": ["forest wildlife", "mountain river", "bird tree nature"],
    "wildlife": ["wildlife animal", "forest bird", "elephant wildlife"],
    "film": ["film cinema camera", "movie studio", "television studio"],
    "media": ["television studio", "film camera", "broadcast studio"],
    "arts": ["museum painting", "sculpture art", "music theatre"],
    "culture": ["museum culture", "festival music", "heritage temple"],
    "archaeology": ["ancient ruins temple", "pyramid excavation", "ancient tomb"],
    "ancient": ["ancient temple ruins", "pyramid egypt", "roman ruins"],
    "philosophy": ["philosopher statue", "library book", "greek statue"],
    "virtual": ["virtual reality headset", "vr headset", "digital avatar"],
    "futurism": ["futuristic city", "robot future", "space technology"],
    "transhumanism": ["cyborg robot", "human robot", "brain implant"],
    "science": ["laboratory experiment", "microscope science", "telescope observatory"],
    "astrobiology": ["mars planet", "exoplanet telescope", "alien planet"],
    "seti": ["radio telescope", "seti telescope", "exoplanet signal"],
}


def topic_visual_terms(topic):
    """(key, term set) for a topic string, or (None, set())."""
    t = re.sub(r"[^a-z]+", " ", (topic or "").lower())
    words = {stem(w) for w in t.split()}
    for key, terms in TOPIC_VISUAL_TERMS:
        if stem(key) in words:
            return key, {stem(w) for w in terms}
    return None, set()

NASA_CENTERS = {"JPL", "GSFC", "JSC", "KSC", "MSFC", "ARC", "GRC", "LaRC",
                "HQ", "AFRC", "SSC", "NACA"}
THIRD_PARTY_MARKERS = ("getty", "reuters", "associated press", "ap photo",
                       "shutterstock", "alamy", "spacex", "esa", "european space agency",
                       "roscosmos", "cnes", "jaxa", "blue origin", "boeing", "lockheed")
# A picture of a machine NAMED after the subject is not a picture of the
# subject (a Gloster Meteor jet for a meteor-shower article). Exclude
# vehicle-titled results unless the query itself is about a vehicle.
VEHICLE_WORDS = {"aircraft", "airplane", "plane", "jet", "fighter", "bomber",
                 "gloster", "helicopter", "car", "truck", "ship", "boat",
                 "tank", "train", "airliner", "warplane", "express",
                 "station", "railway", "railroad", "locomotive", "depot",
                 "transit", "subway", "metro", "bus", "tram", "ferry",
                 "yacht", "sailboat", "motorboat", "automobile"}
MAX_ORIGINAL_BYTES = 12_000_000
MAX_PIXELS = 60_000_000


def stem(w):
    """Light stem so 'geminids' matches 'geminid', 'showers' -> 'shower'."""
    if len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
        return w[:-1]
    return w


def slugify(title, link):
    """Mirror fetch-feeds.py: title words + short hash of the article URL."""
    base = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    base = re.sub(r"-+", "-", base)[:60].strip("-")
    if not base:
        base = "story"
    h = hashlib.md5(link.encode("utf-8")).hexdigest()[:8]
    return f"{base}-{h}"


def content_words(text):
    # Strip accents so "El Niño" -> "nino", "café" -> "cafe".
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    words = re.findall(r"[a-z0-9][a-z0-9']*", text.lower())
    out = []
    for w in words:
        w = w.strip("'")
        if len(w) < 3 or w in STOPWORDS or w.isdigit():
            continue
        out.append(w)
    return out


def derive_queries(title):
    """Ordered search phrases from a title: core phrase first, then shorter.

    Longest first, then adjacent pairs, then single distinctive words.
    No image is better than a wrong one, so the picker (pick_commons)
    only accepts a result whose file title actually shares words with
    the query — junk first-results get rejected and the next query is tried.
    """
    words = content_words(title)
    # Dedupe, preserving order ("Full Moon ... Full Moon" -> one pair).
    words = list(dict.fromkeys(words))
    candidates = []
    if not words:
        return candidates

    def add(phrase):
        phrase = " ".join(phrase)
        if phrase and phrase not in candidates:
            candidates.append(phrase)

    add(words[:4])
    add(words[:3])
    add(words[:2])
    add(words[-2:])
    if len(words) > 2:
        add([words[0], words[-1]])
    # Per-segment phrases (headlines often put the subject before a colon).
    for seg in re.split(r"[:\u2014\u2013]", title):
        seg_words = content_words(seg)
        if len(seg_words) >= 2:
            add(seg_words[:3])
            add(seg_words[:2])
    # Adjacent pairs, then single distinctive words (last resort):
    # the first content word (the subject usually leads) plus any
    # long word. Tail words like "shower" never query alone — a lone
    # "shower" would match a rain-shower photo for a meteor-shower story.
    for i in range(len(words) - 1):
        add(words[i:i + 2])
    if words and len(words[0]) >= 5:
        add([words[0]])
    for w in words:
        if len(w) >= 7:
            add([w])
    return candidates[:12]


_GENERIC_STEMS = set(stem(w) for w in RELEVANCE_GENERIC_WORDS)


def _distinctive_stems(text):
    """Stemmed content words minus the relevance-generic list."""
    return [stem(w) for w in content_words(text)
            if stem(w) not in _GENERIC_STEMS]


def _phrase_set(text):
    """Stemmed adjacent word pairs from content words.

    Generic words are KEPT here: a subject phrase like "night sky" is
    two generic words, and the phrase check below decides whether it
    counts. Stopwords are already removed by content_words.
    """
    words = [stem(w) for w in content_words(text)]
    return {" ".join(words[i:i + 2]) for i in range(len(words) - 1)}


def relevance_score(article_title, topic, image_meta):
    """Score a candidate image against the ARTICLE (not the query).

    This is the second gate after pick_commons' title gate: the picker
    scores a candidate against the search query, and a 2-word query
    like "star displays" can still land a wholly unrelated file (the
    Army "BRIGHT STAR 25" photo for a Geminid meteor-shower article).
    Scoring against the article title + topic catches that class: the
    article never says "star", so the only shared token is "display",
    which is generic and does not count.

    image_meta: dict with "title", "description", "categories" (any may
    be missing or empty). Deterministic text scoring only — no AI, no
    extra credits, no network calls.

    Returns (score, detail) where detail is
    {"score", "shared_words", "shared_phrases", "passed", "reason"}.
    Pass rule (Dec 17, 2026 topic gate): the image must match the
    article TOPIC (TOPIC_VISUAL_TERMS) and share a distinctive title
    word/phrase, or share >=2 title words / a phrase on its own.
    UFO/UAP is strict: UFO/UAP/radar imagery only. One shared word
    alone never passes any more ("young" -> Victorian drawing).
    Score = shared words + 2 per shared phrase (for logging only;
    the pass/fail is the rule above, not a threshold).
    """
    meta = image_meta or {}
    article_text = " ".join([article_title or "", topic or ""])
    a_words = set(_distinctive_stems(article_text))
    a_phrases = _phrase_set(article_text)
    image_text = " ".join([(meta.get(k) or "") for k in
                           ("title", "description", "categories")])
    i_words = set(_distinctive_stems(image_text))
    i_phrases = _phrase_set(image_text)
    shared_words = sorted(
        w for w in a_words & i_words
        if len(w) >= 4 or w in RELEVANCE_SHORT_DISTINCTIVE)
    shared_phrases = sorted(
        p for p in a_phrases & i_phrases
        if p in RELEVANCE_SUBJECT_PHRASES
        or all(w not in _GENERIC_STEMS for w in p.split(" ")))
    score = len(shared_words) + 2 * len(shared_phrases)
    # Topic-matching gate (Dec 17, 2026): see TOPIC_VISUAL_TERMS.
    topic_key, topic_terms = topic_visual_terms(topic)
    image_words = {stem(w) for w in content_words(image_text)}
    found_topic = sorted(topic_terms & image_words)
    title_words = {stem(w) for w in content_words(
        (meta.get("title") or "").replace("File:", ""))}
    # Dec 17 fix: one long shared word ("achievement", "draft",
    # "indictment") attached an F-16 pilot, Buster Keaton's draft card
    # and a Berlin demonstration. Two shared words or a phrase only.
    strong_title = len(shared_words) >= 2 or bool(shared_phrases)
    shared_in_title = [w for w in shared_words if w in title_words]
    if topic_key in TOPIC_STRICT_KEYS:
        # UFO/UAP section: UFO/UAP/radar imagery only, no exceptions.
        passed = bool(found_topic)
        reason = ("topic terms: " + ", ".join(found_topic)) if passed \
            else "not a UFO/UAP/radar image (strict topic gate)"
    elif topic_terms:
        passed = (bool(found_topic)
                  and (bool(shared_in_title) or bool(shared_phrases))) \
            or len(shared_words) >= 2 or bool(shared_phrases)
        if passed:
            bits = shared_words + shared_phrases + found_topic
            reason = "shared/topic: " + ", ".join(sorted(set(bits)))
        else:
            reason = "image does not match article topic"
    else:
        passed = strong_title
        reason = ("shared: " + ", ".join(shared_words + shared_phrases)) \
            if passed else "no strong shared title word or phrase"
    return score, {"score": score, "shared_words": shared_words,
                   "shared_phrases": shared_phrases,
                   "topic_key": topic_key, "topic_terms": found_topic,
                   "passed": passed, "reason": reason}


def get_json(url):
    """GET JSON with retry on transient API busyness.

    Dec 17, 2026 root cause: Commons answers overload with HTTP 200
    + {"error": {"code": "cirrussearch-too-busy-error"}}. The old
    code read that as "zero results", logged the article no_match,
    and the batch then skipped it forever — the fetcher "broke" a
    little more every run. Retry with backoff; only a real empty
    result set is a no-match.
    """
    last = None
    for attempt in range(2):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.load(resp)
            err = (data.get("error") or {}).get("code", "")
            if "too-busy" in err or err in ("ratelimited", "maxlag"):
                last = RuntimeError(f"API busy: {err}")
                time.sleep(1.5 * (attempt + 1))
                continue
            return data
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503):
                raise
            last = e
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"API busy after retries: {last}")


def commons_search(query):
    params = {
        "action": "query", "format": "json",
        "generator": "search", "gsrsearch": query,
        "gsrnamespace": 6, "gsrlimit": 12,
        "prop": "imageinfo",
        "iiprop": "url|extmetadata|size|mime",
        "iiurlwidth": MAX_WIDTH,
    }
    url = COMMONS_API + "?" + urllib.parse.urlencode(params)
    data = get_json(url)
    pages = (data.get("query") or {}).get("pages") or {}
    results = []
    for p in pages.values():
        ii = (p.get("imageinfo") or [{}])[0]
        em = ii.get("extmetadata") or {}
        lic = (em.get("LicenseShortName") or {}).get("value", "").strip()
        mime = ii.get("mime", "")
        results.append({
            "source": "commons",
            "title": p.get("title", ""),
            "page_url": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(
                p.get("title", "").replace(" ", "_")),
            "url": ii.get("url", ""),
            "thumburl": ii.get("thumburl", ""),
            "width": ii.get("width", 0),
            "height": ii.get("height", 0),
            "size": ii.get("size", 0),
            "mime": mime,
            "license": lic,
            "artist": re.sub(r"<[^>]+>", "", (em.get("Artist") or {}).get("value", "")).strip(),
            # Relevance gate evidence (Dec 6, 2026): the file's own
            # description + categories, fetched in the same call — no
            # extra request. HTML stripped; categories are |-separated.
            "description": html.unescape(re.sub(
                r"<[^>]+>", " ",
                (em.get("ImageDescription") or {}).get("value", ""))).strip(),
            "categories": (em.get("Categories") or {}).get("value", ""),
        })
    return results


def is_public_domain(lic):
    return lic.lower().strip() in ACCEPTED_LICENSES or \
        lic.lower().strip().startswith("public domain")


def pick_commons(query, exclude=None):
    """Best Public-domain/CC0 jpeg/png for this query, or None.

    `exclude`: titles (as returned in "title") to skip — the relevance
    gate uses it to try the next candidate after rejecting one.

    Relevance gate: the file's TITLE must share (stemmed) words with the
    query — at least 2 for a 3+ word query, at least 1 for a shorter one
    (generic headline words are stopwords, so any overlap word is a
    subject word). Commons full-text search ranks loosely, and the first
    public-domain hit is often unrelated (a tiger for a meteor-shower
    query, a supercomputer for a Mars query, a jet aircraft named
    "Meteor" for a meteor query). No image beats a wrong image, so a
    query with no title-matching result returns None and the caller
    tries the next, shorter query.
    """
    qwords = set(stem(w) for w in content_words(query))
    if not qwords:
        return None
    # Short queries must match every word (a 2-word query matching only
    # one word is how a "meteor shower" search returns a jet or a
    # "personality meets" search returns a politician). Longer queries
    # need any 2 subject words.
    need = len(qwords) if len(qwords) <= 2 else 2
    query_is_vehicle = bool(qwords & VEHICLE_WORDS)
    best = None
    best_score = None
    for r in commons_search(query):
        if exclude and r["title"] in exclude:
            continue
        if not is_public_domain(r["license"]):
            continue
        if r["mime"] not in ("image/jpeg", "image/png"):
            continue
        if r["width"] < 400:
            continue
        if not r["url"]:
            continue
        if r["width"] * max(r["height"], 1) > MAX_PIXELS:
            continue
        title_words = set(stem(w) for w in content_words(
            r["title"].replace("File:", "")))
        if not query_is_vehicle and title_words & VEHICLE_WORDS:
            continue
        overlap = len(qwords & title_words)
        if overlap < need:
            continue
        # Highest overlap wins; widest breaks ties; largest file (least
        # compressed) breaks the rest — deterministic, no coin flips.
        score = (overlap, r["width"], r.get("size", 0))
        if best is None or score > best_score:
            best, best_score = r, score
    return best


_TOPIC_POOL = None


def topic_pool_image(topic_key, slug):
    """Pre-verified PD/CC0 topic image from tools/topic-image-pool.json.

    Dec 17, 2026: Commons search overload (cirrussearch-too-busy)
    made per-article topic searches fail/slow. The pool is fetched
    and licence-checked once, rotated by slug hash like the UFO
    pool, so the last resort never depends on live search.
    """
    # Dec 18, 2026: pool DISABLED by default. Audit found pools
    # generic/mislabelled (same list across software/gaming/linux,
    # composting/Uncle Sam posters) and score-0 picks bypassed the
    # relevance gate, attaching mismatches. Re-enable only after a
    # rebuilt, hand-verified pool: CTP_ENABLE_TOPIC_POOL=1.
    if os.environ.get("CTP_ENABLE_TOPIC_POOL") != "1":
        return None
    global _TOPIC_POOL
    if _TOPIC_POOL is None:
        try:
            with open(os.path.join(BASE, "topic-image-pool.json"),
                      encoding="utf-8") as fh:
                _TOPIC_POOL = json.load(fh)
        except Exception:
            _TOPIC_POOL = {}
    entries = _TOPIC_POOL.get(topic_key) or []
    if not entries:
        return None
    idx = int(hashlib.md5(slug.encode("utf-8")).hexdigest(), 16) % len(entries)
    return dict(entries[idx])


def pick_topic_image(query, terms, exclude=None):
    """Cleared Commons image whose TITLE carries a topic term.

    Topic-fallback picker (Dec 17, 2026): pick_commons' both-words
    title rule starves topic queries ("computer technology" is in
    almost no file title), so the fallback never fired. Here one
    topic term in the title + PD/CC0 is the gate; widest wins.
    """
    best = None
    for r in commons_search(query):
        if exclude and r["title"] in exclude:
            continue
        if not is_public_domain(r["license"]):
            continue
        if r["mime"] not in ("image/jpeg", "image/png"):
            continue
        if r["width"] < 600 or not r["url"]:
            continue
        if r["width"] * max(r["height"], 1) > MAX_PIXELS:
            continue
        title_words = {stem(w) for w in content_words(
            r["title"].replace("File:", ""))}
        if title_words & {"icon", "logo", "pictogram", "symbol"}:
            continue
        if not (terms & title_words):
            continue
        if title_words & VEHICLE_WORDS and not (terms & VEHICLE_WORDS):
            continue
        if best is None or r["width"] > best["width"]:
            best = r
    return best


def nasa_search(query):
    params = {"q": query, "media_type": "image", "page_size": 5}
    url = NASA_API + "?" + urllib.parse.urlencode(params)
    data = get_json(url)
    items = ((data.get("collection") or {}).get("items") or [])
    results = []
    for it in items:
        d = (it.get("data") or [{}])[0]
        links = it.get("links") or []
        href = links[0].get("href", "") if links else ""
        if not href:
            continue
        text = " ".join(str(d.get(k, "")) for k in
                        ("title", "description", "photographer", "center"))
        low = text.lower()
        if any(m in low for m in THIRD_PARTY_MARKERS):
            continue
        center = d.get("center", "")
        if center and center not in NASA_CENTERS:
            continue
        results.append({
            "source": "nasa",
            "title": d.get("title", ""),
            "description": d.get("description", ""),
            "categories": "",
            "page_url": "https://images.nasa.gov/details/" + (d.get("nasa_id", "") or ""),
            "url": href,
            "width": 0, "height": 0,
            "license": "Public domain",
            "artist": (d.get("photographer") or d.get("center") or "NASA").strip(),
        })
    return results


def clean_filename(commons_title):
    name = commons_title.replace("File:", "")
    name = re.sub(r"[^A-Za-z0-9._-]+", "-", name).strip("-")
    name = re.sub(r"-+", "-", name)
    name = re.sub(r"\.(jpeg|png|jpg)$", "", name, flags=re.I)
    return (name[:80] or "image") + ".jpg"


def variant_filename(filename, width):
    """Variant name for a stored image: Foo.jpg -> Foo-800.jpg."""
    base, _ext = os.path.splitext(filename)
    return f"{base}-{width}.jpg"


def download_and_store(url, slug, filename, thumburl=""):
    """Download, downscale to max 1200 px wide, save as JPEG in the store,
    plus the -800 (mobile) and -400 (thumbnail) variants.

    Big originals (over ~12 MB, e.g. multi-thousand-pixel TIFFs/PNGs)
    are fetched as Wikimedia's 1200 px thumbnail instead — same image,
    far smaller. Retries once on a truncated download. Raises only on
    a repeated failure; the caller treats that as no image, never a crash.

    Variants are always written, even when the full image is already at
    or below the variant width (then the variant is the image as-is, no
    upscale) — so every <base>-800.jpg / <base>-400.jpg URL the templates
    build by convention exists. Returns (dest, width, height, nbytes,
    variants), where variants maps "800"/"400" to the stored file info.
    """
    raw = None
    last_err = None
    for attempt in range(2):
        try:
            req = urllib.request.Request(url, headers=UA, method="GET")
            with urllib.request.urlopen(req, timeout=60) as resp:
                size = resp.headers.get("Content-Length")
                if size and int(size) > MAX_ORIGINAL_BYTES and thumburl:
                    raise ValueError("original too large; use thumbnail")
                raw = resp.read()
            break
        except Exception as e:
            last_err = e
            if thumburl and "too large" in str(e):
                url, thumburl = thumburl, ""
                continue
            time.sleep(1)
    if raw is None:
        raise RuntimeError(f"download failed after retries: {last_err}")
    if Image is None:
        # Stdlib-only path (Actions): Commons candidates arrive via the
        # 1200px thumburl and feed images are capped below, so the bytes
        # are already display-sized. Validate magic bytes, store as-is,
        # and write the -800/-400 variants as copies so the templates'
        # srcset URLs exist. Never store an HTML error page as an image.
        if len(raw) > 2_500_000:
            raise RuntimeError(f"image too large for stdlib store: {len(raw)} B")
        if not (raw[:3] == b"\xff\xd8\xff" or raw[:8] == b"\x89PNG\r\n\x1a\n"
                or raw[:4] == b"RIFF" and raw[8:12] == b"WEBP"
                or raw[:6] in (b"GIF87a", b"GIF89a")):
            raise RuntimeError("download is not a jpeg/png/webp/gif image")
        dest_dir = os.path.join(STORE_DIR, "images", slug)
        os.makedirs(dest_dir, exist_ok=True)
        dest = os.path.join(dest_dir, filename)
        with open(dest, "wb") as f:
            f.write(raw)
        variants = {}
        for vw in VARIANT_WIDTHS:
            vname = variant_filename(filename, vw)
            vdest = os.path.join(dest_dir, vname)
            with open(vdest, "wb") as f:
                f.write(raw)
            variants[str(vw)] = {
                "file": f"images/{slug}/{vname}",
                "pages_url": f"{PAGES_BASE}/images/{slug}/{vname}",
                "width": vw, "height": 0, "bytes": len(raw)}
        return dest, MAX_WIDTH, 0, len(raw), variants
    tmp = os.path.join("/tmp", f"fetch-images-{slug}.bin")
    with open(tmp, "wb") as f:
        f.write(raw)
    with Image.open(tmp) as im:
        if im.mode in ("RGBA", "LA", "P"):
            bg = Image.new("RGB", im.size, (255, 255, 255))
            if im.mode == "P":
                im = im.convert("RGBA")
            bg.paste(im, mask=im.split()[-1] if im.mode in ("RGBA", "LA") else None)
            im = bg
        elif im.mode != "RGB":
            im = im.convert("RGB")
        if im.width > MAX_WIDTH:
            im = im.resize((MAX_WIDTH, int(im.height * MAX_WIDTH / im.width)),
                           Image.LANCZOS)
        dest_dir = os.path.join(STORE_DIR, "images", slug)
        os.makedirs(dest_dir, exist_ok=True)
        dest = os.path.join(dest_dir, filename)
        im.save(dest, "JPEG", quality=85, optimize=True)
        width, height = im.size
        variants = {}
        for vw in VARIANT_WIDTHS:
            vname = variant_filename(filename, vw)
            vdest = os.path.join(dest_dir, vname)
            if im.width > vw:
                v = im.resize((vw, int(im.height * vw / im.width)),
                              Image.LANCZOS)
            else:
                v = im
            v.save(vdest, "JPEG", quality=85, optimize=True)
            variants[str(vw)] = {
                "file": f"images/{slug}/{vname}",
                "pages_url": f"{PAGES_BASE}/images/{slug}/{vname}",
                "width": v.width, "height": v.height,
                "bytes": os.path.getsize(vdest),
            }
    os.remove(tmp)
    return dest, width, height, os.path.getsize(dest), variants


def commons_file_info(title):
    """Description + categories for one Commons file, by exact title.

    Audit use only. Returns {"title", "description", "categories"}.
    Raises on API trouble; the caller treats that as unscored.
    """
    params = {"action": "query", "format": "json", "titles": title,
              "prop": "imageinfo", "iiprop": "extmetadata"}
    url = COMMONS_API + "?" + urllib.parse.urlencode(params)
    data = get_json(url)
    pages = (data.get("query") or {}).get("pages") or {}
    for p in pages.values():
        if "missing" in p:
            continue
        em = ((p.get("imageinfo") or [{}])[0].get("extmetadata") or {})
        return {
            "title": p.get("title", "").replace("File:", ""),
            "description": html.unescape(re.sub(
                r"<[^>]+>", " ",
                (em.get("ImageDescription") or {}).get("value", ""))).strip(),
            "categories": (em.get("Categories") or {}).get("value", ""),
        }
    return {"title": title.replace("File:", ""), "description": "",
            "categories": ""}


def nasa_item(nasa_id):
    """Title + description for one NASA library item, by nasa_id.

    Audit use only. Raises on API trouble.
    """
    url = NASA_ITEM_API + "/" + urllib.parse.quote(nasa_id)
    data = get_json(url)
    items = ((data.get("collection") or {}).get("items") or [])
    if not items:
        return {"title": "", "description": "", "categories": ""}
    d = (items[0].get("data") or [{}])[0]
    return {"title": d.get("title", ""), "description": d.get("description", ""),
            "categories": ""}


def audit_images(log, articles, limit=None, out_path=None):
    """Score every currently attached image. FLAG ONLY.

    Reads image-log.json 'ok' entries, re-fetches each image's Commons
    description + categories (or NASA title + description), and scores
    it against the article title + topic with relevance_score. Writes
    only the audit file — it never strips an image or edits front
    matter, articles.json, or the log. Stripping is Resofactor's call.
    Returns (audited, weak, out_path).
    """
    if out_path is None:
        out_path = os.path.join(BASE, "image-audit.json")
    topics = {}
    for a in articles:
        try:
            topics[slugify(a["title"], a["link"])] = a.get("topic", "")
        except Exception:
            continue
    entries = [v for v in log.values() if v.get("status") == "ok"]
    entries.sort(key=lambda v: v.get("slug", ""))
    if limit:
        entries = entries[:limit]
    results = []
    for entry in entries:
        slug = entry.get("slug", "")
        title = entry.get("title", "")
        topic = topics.get(slug, "")
        if entry.get("source") == "feed":
            # Feed-fallback image: the publisher's own image for their
            # own article. There is no Commons/NASA metadata to score
            # it against — record it as unscored, never as weak.
            results.append({
                "slug": slug, "title": title,
                "image": entry.get("pages_url", ""),
                "source": "feed", "score": None,
                "shared_words": [], "shared_phrases": [],
                "weak": False,
                "reason": "feed fallback image (publisher's own image) — not scored",
            })
            continue
        meta = {"title": "", "description": "", "categories": ""}
        note = ""
        try:
            if entry.get("source") == "nasa":
                nasa_id = (entry.get("commons_url", "")
                           .rstrip("/").rsplit("/", 1)[-1])
                meta = nasa_item(nasa_id)
                if not meta.get("title"):
                    # Fall back to the stored filename, derived from
                    # the NASA title at attach time.
                    base = os.path.basename(entry.get("file", ""))
                    meta["title"] = (base[:-4].replace("-", " ")
                                     if base.endswith(".jpg") else base)
            else:
                page = urllib.parse.unquote(entry.get("commons_url", ""))
                file_title = page.rsplit("/wiki/", 1)[-1].replace("_", " ")
                if not file_title.startswith("File:"):
                    file_title = "File:" + file_title
                meta = commons_file_info(file_title)
        except Exception as e:  # noqa: BLE001 - audit is best-effort per item
            note = f"metadata fetch failed: {e}"
        try:
            score, detail = relevance_score(title, topic, meta)
        except Exception as e:  # noqa: BLE001
            score, detail = None, {"shared_words": [],
                                   "shared_phrases": [], "passed": False,
                                   "reason": f"scorer_error: {e}"}
        results.append({
            "slug": slug, "title": title,
            "image": entry.get("pages_url", ""),
            "source": entry.get("source", ""),
            "score": score,
            "shared_words": detail["shared_words"],
            "shared_phrases": detail["shared_phrases"],
            "weak": not detail["passed"],
            "reason": (note + "; " if note else "") + detail["reason"],
        })
        time.sleep(float(os.environ.get("CTP_IMAGE_SLEEP", "0.2")))
    results.sort(key=lambda r: (not r["weak"],
                                r["score"] if r["score"] is not None else -1))
    weak = sum(1 for r in results if r["weak"])
    out = {"generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "audited": len(results), "weak": weak, "results": results}
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(f"Audit: {len(results)} attached images scored, {weak} weak.")
    for r in results:
        if r["weak"]:
            print(f"  WEAK ({r['score']}): [{r['slug']}] {r['title'][:60]}")
    print(f"Audit file: {out_path}")
    return len(results), weak, out_path


def credit_parts(result):
    """Structured credit: source name, licence, link to the file page.

    The article template renders these visibly under the image as:
        Image: <credit> — <license>, via <a href="<source_url>"><source_label></a>
    """
    if result["source"] == "nasa":
        who = result.get("artist", "").strip() or "NASA"
        return {"credit": who, "license": "Public domain",
                "source_url": result["page_url"],
                "source_label": "NASA Image Library"}
    if result["source"] == "feed":
        who = result.get("artist", "").strip()
        label = result.get("source_label", "").strip() or who
        return {"credit": who or "Original publisher",
                "license": "Source image",
                "source_url": result["page_url"],
                "source_label": label or "Original publisher"}
    artist = " ".join(result.get("artist", "").split())
    return {"credit": artist or "Wikimedia Commons contributor",
            "license": result["license"],
            "source_url": result["page_url"],
            "source_label": "Wikimedia Commons"}


def rendered_credit(parts):
    """The exact line the article template shows under the image."""
    return (f"Image: {parts['credit']} — {parts['license']}, "
            f"via {parts['source_label']}")


def load_log():
    if os.path.exists(LOG_PATH):
        with open(LOG_PATH) as f:
            return json.load(f)
    return {}


def save_log(log):
    with open(LOG_PATH, "w") as f:
        json.dump(log, f, indent=1, ensure_ascii=False)
        f.write("\n")


def load_articles():
    with open(ARTICLES_JSON) as f:
        return json.load(f)


def save_articles(articles):
    with open(ARTICLES_JSON, "w") as f:
        json.dump(articles, f, indent=1)
        f.write("\n")


def clear_front_matter_image(md_path):
    """Remove image + credit lines from a .md front matter."""
    with open(md_path) as f:
        text = f.read()
    if not text.startswith("---\n"):
        return
    end = text.find("\n---", 4)
    if end < 0:
        return
    head, rest = text[:end], text[end:]
    for key in ("image", "image_credit", "image_license",
                "image_source_url", "image_source_label"):
        head = re.sub(rf'\n{key}: ".*?"', "", head)
    with open(md_path, "w") as f:
        f.write(head.rstrip("\n") + "\n" + rest)


def update_front_matter(md_path, image_url, parts):
    """Write image + structured credit fields at the end of the YAML front
    matter. Every article visibly cites its source image: source name,
    licence, and a link to the file page (rendered by single.html)."""
    with open(md_path) as f:
        text = f.read()
    if not text.startswith("---\n"):
        raise ValueError(f"{md_path}: no YAML front matter")
    end = text.find("\n---", 4)
    if end < 0:
        raise ValueError(f"{md_path}: front matter not closed")
    head, rest = text[:end], text[end:]
    head = head.rstrip("\n")
    # Replace existing image/credit lines if a previous run wrote them.
    # Multi-line quoted values (a Commons artist credit containing a
    # newline) must go too — leaving one behind duplicates the key and
    # Hugo refuses to build (Dec 17, 2026 deploy failure). Remove each
    # image key's whole block: key line plus continuation lines up to
    # the next top-level key.
    lines = head.split("\n")
    kept = []
    i = 0
    while i < len(lines):
        m = re.match(r"^([a-z_]+):", lines[i])
        if m and m.group(1) in ("image", "image_credit", "image_license",
                                "image_source_url", "image_source_label"):
            i += 1
            while i < len(lines) and not re.match(r"^[a-z_]+:", lines[i]):
                i += 1
            continue
        kept.append(lines[i])
        i += 1
    head = "\n".join(kept).rstrip("\n")
    def q(v):
        return '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'
    head += (f'\nimage: {q(image_url)}'
             f'\nimage_credit: {q(parts["credit"])}'
             f'\nimage_license: {q(parts["license"])}'
             f'\nimage_source_url: {q(parts["source_url"])}'
             f'\nimage_source_label: {q(parts["source_label"])}\n')
    with open(md_path, "w") as f:
        f.write(head + rest)
    return True


def feed_image_filename(url, slug):
    """A safe .jpg filename for a feed-fallback image, from its URL."""
    base = urllib.parse.urlparse(url).path.rsplit("/", 1)[-1]
    base = re.sub(r"[^A-Za-z0-9._-]+", "-", base).strip("-")
    base = re.sub(r"\.(jpeg|png|jpg|gif|webp|avif)$", "", base, flags=re.I)
    base = re.sub(r"-+", "-", base).strip("-")
    if not base:
        base = slug + "-feed"
    return (base[:80] or slug + "-feed") + ".jpg"


def try_feed_fallback(feed_image, title, topic, slug, tried, dry_run=False):
    """Last-resort image: the feed entry's own image (Dec 6, 2026).

    Only called after Commons + NASA return no passing candidate.
    The image is downloaded, downscaled and stored exactly like a
    cleared image — never hotlinked — and credited visibly to its
    publisher (single.html renders the same credit fields). Returns
    the log entry dict, or a download_failed entry.
    """
    url = (feed_image or {}).get("url", "")
    # Dec 18, 2026: publisher logos/generics are never article images
    # (RT facebooknews.jpg, Google News logo attached Dec 18 audit).
    _low = url.lower()
    if any(b in _low for b in ("logo", "icon", "sprite", "favicon",
            "placeholder", "avatar", "facebooknews", "googlenews",
            "google-news", "default-image", "no-image", "1x1",
            "blank.", "generic", "banner")):
        return {"slug": slug, "title": title, "status": "no_match",
                "no_match_reason": "feed_logo_rejected",
                "fallback": "feed_image", "queries_tried": tried,
                "candidate_url": url,
                "date_checked": time.strftime("%Y-%m-%d")}
    label = (feed_image or {}).get("source_label", "") or "Original publisher"
    article_url = (feed_image or {}).get("source_url", "") or ""
    filename = feed_image_filename(url, slug)
    rel = f"images/{slug}/{filename}"
    result = {"source": "feed", "title": title, "url": url,
              "page_url": article_url, "artist": label,
              "source_label": label, "license": "Source image"}
    parts = credit_parts(result)
    entry = {
        "slug": slug, "title": title, "status": "ok",
        "source": "feed", "fallback": "feed_image",
        "feed_image_url": url, "queries_tried": tried,
        "file": rel, "pages_url": f"{PAGES_BASE}/{rel}",
        "commons_url": article_url,
        "license": "Source image",
        "credit": rendered_credit(parts),
        "credit_parts": parts,
        "date_checked": time.strftime("%Y-%m-%d"),
    }
    if dry_run:
        entry["dry_run"] = True
        entry["candidate_url"] = url
        return entry
    try:
        dest, w, h, nbytes, variants = download_and_store(url, slug, filename)
    except Exception as e:
        print(f"  feed fallback download failed ({e}); leaving article imageless")
        return {"slug": slug, "title": title, "status": "download_failed",
                "fallback": "feed_image", "queries_tried": tried,
                "candidate_url": url,
                "date_checked": time.strftime("%Y-%m-%d")}
    entry.update({"width": w, "height": h, "bytes": nbytes, "local_path": dest,
                  "variants": variants})
    return entry


def find_image_for_article(title, link, topic, slug, dry_run=False,
                           feed_image=None):
    """Search -> relevance gate -> download -> store. Returns log entry dict.

    Every candidate is scored by relevance_score against the ARTICLE
    title + topic before download (Dec 6, 2026). A failed candidate
    tries the next one (max MAX_RELEVANCE_TRIES total); if none passes
    the article stays a text-only card (status no_match, reason
    weak_match). A scorer error never fails the fetch: it is treated
    as no_match and logged.

    Feed-image fallback (Dec 6, 2026): if `feed_image` (the feed
    entry's own image URL + publisher) is given and the cleared search
    returns no passing candidate, the feed image is downloaded, stored
    and credited like any other image (status ok, source "feed"). It
    never outranks a cleared match, and it is never used when the
    cleared search itself errored or the scorer errored (a failed
    Commons or a broken scorer is not a "no cleared image" verdict).
    """
    _maxq = int(os.environ.get("CTP_IMAGE_MAX_QUERIES", "3"))
    if feed_image and feed_image.get("url"):
        _maxq = min(_maxq, 2)  # publisher image in hand; cleared gets 2 shots
    queries = derive_queries(title)[:_maxq]
    tried = []
    result = None
    used_query = None
    relevance = None
    rejected = []
    excluded = set()
    tries = 0
    cleared_error = False
    scorer_error = False

    def check(candidate, query):
        """Score one candidate. Returns (passed, detail)."""
        nonlocal tries, scorer_error
        try:
            score, detail = relevance_score(title, topic, candidate)
        except Exception as e:  # noqa: BLE001 - scorer is best-effort
            print(f"  relevance check failed ({e}); treating as no match")
            scorer_error = True
            detail = {"score": None, "shared_words": [],
                      "shared_phrases": [], "passed": False,
                      "reason": "scorer_error"}
            rejected.append({"title": candidate.get("title", ""),
                             "score": None, "reason": "scorer_error",
                             "query": query})
            excluded.add(candidate.get("title", ""))
            tries += 1
            return False, detail
        if detail["passed"]:
            return True, detail
        rejected.append({"title": candidate.get("title", ""),
                         "score": score, "reason": detail["reason"],
                         "query": query})
        excluded.add(candidate.get("title", ""))
        tries += 1
        print(f"  rejected weak match (score {score}): "
              f"{candidate.get('title', '')[:70]}")
        return False, detail

    for q in queries:
        tried.append(q)
        while tries < MAX_RELEVANCE_TRIES:
            try:
                result = pick_commons(q, exclude=excluded)
            except Exception as e:
                print(f"  Commons query {q!r} failed: {e}")
                result = None
                cleared_error = True
                break
            if not result:
                break
            ok, detail = check(result, q)
            if ok:
                used_query = q
                relevance = detail
                break
            result = None
            if tries >= MAX_RELEVANCE_TRIES:
                break
        if result:
            break
        if tries >= MAX_RELEVANCE_TRIES:
            break
        time.sleep(float(os.environ.get("CTP_IMAGE_SLEEP", "0.2")))
    # NASA fallback: space topics only, Commons empty. Same title gate:
    # the NASA item's title must share a word with the query, then the
    # same relevance gate as Commons candidates.
    if not result and topic and "space" in topic.lower() \
            and tries < MAX_RELEVANCE_TRIES:
        for q in queries[:2]:
            tried.append("nasa:" + q)
            try:
                nasa = nasa_search(q)
            except Exception as e:
                print(f"  NASA query {q!r} failed: {e}")
                nasa = []
                cleared_error = True
            qwords = set(content_words(q))
            nasa = [n for n in nasa
                    if qwords & set(content_words(n["title"]))]
            for n in nasa:
                if tries >= MAX_RELEVANCE_TRIES:
                    break
                ok, detail = check(n, "nasa:" + q)
                if ok:
                    result = n
                    used_query = "nasa:" + q
                    relevance = detail
                    break
            if result or tries >= MAX_RELEVANCE_TRIES:
                break
            time.sleep(float(os.environ.get("CTP_IMAGE_SLEEP", "0.2")))
    # UFO/UAP topic fallback (Dec 17, 2026): if the title search found
    # no UFO/UAP/radar image, search the topic itself — every article
    # in that section carries a UFO/UAP/radar photo, never a random
    # title-word match and never the publisher's non-UFO image.
    topic_key, _terms = topic_visual_terms(topic)
    if not result and topic_key in TOPIC_STRICT_KEYS:
        for q in ("unidentified flying object", "UFO sighting",
                  "flying saucer", "radar screen"):
            tried.append("topic:" + q)
            try:
                cand = pick_commons(q, exclude=excluded)
            except Exception as e:
                print(f"  Commons topic query {q!r} failed: {e}")
                cand = None
                cleared_error = True
            if not cand:
                continue
            ok, detail = check(cand, "topic:" + q)
            if ok:
                result = cand
                used_query = "topic:" + q
                relevance = detail
                break
            time.sleep(float(os.environ.get("CTP_IMAGE_SLEEP", "0.2")))
    # Feed-image fallback (Dec 6, 2026 — Resofactor's decision): only
    # after the cleared search ran and returned no passing candidate.
    # Unreachable when a cleared candidate passed (result is set), and
    # skipped when the cleared search or the scorer errored.
    if not result and feed_image and feed_image.get("url") \
            and topic_key not in TOPIC_STRICT_KEYS and not scorer_error:
        # A Commons API error is not a "no cleared image" verdict, but
        # it must not strand the article imageless either (Dec 17):
        # the publisher's own image still attaches, credited.
        fb = try_feed_fallback(feed_image, title, topic, slug, tried,
                               dry_run=dry_run)
        if fb["status"] == "ok":
            return fb
        tried.append("feed_fallback_failed")
    # Topic imagery last resort (Dec 17, 2026): cleared Commons image
    # of the article's topic when title + publisher image both failed.
    if not result and topic_key and topic_key not in TOPIC_STRICT_KEYS:
        pool = topic_pool_image(topic_key, slug)
        if pool:
            tried.append("topic-pool:" + topic_key)
            result = pool
            used_query = "topic-pool:" + topic_key
            relevance = {"score": 0, "shared_words": [],
                         "shared_phrases": [], "topic_key": topic_key,
                         "topic_terms": [topic_key], "passed": True,
                         "reason": "topic pool image"}
        for q in ([] if result else TOPIC_FALLBACK_QUERIES.get(topic_key, [])):
            tried.append("topic:" + q)
            try:
                cand = pick_topic_image(q, _terms, exclude=excluded)
            except Exception as e:
                print(f"  Commons topic query {q!r} failed: {e}")
                continue
            if not cand:
                continue
            cand_title = {stem(w) for w in content_words(
                cand.get("title", "").replace("File:", ""))}
            result = cand
            used_query = "topic:" + q
            relevance = {"score": 0, "shared_words": [],
                         "shared_phrases": [], "topic_key": topic_key,
                         "topic_terms": sorted(_terms & cand_title),
                         "passed": True,
                         "reason": "topic fallback image"}
            break
            time.sleep(float(os.environ.get("CTP_IMAGE_SLEEP", "0.2")))
    if not result:
        entry = {"slug": slug, "title": title, "status": "no_match",
                 "queries_tried": tried,
                 "date_checked": time.strftime("%Y-%m-%d")}
        if rejected:
            entry["no_match_reason"] = "weak_match"
            entry["rejected"] = rejected
        return entry
    filename = clean_filename(result["title"]) if result["source"] == "commons" \
        else re.sub(r"[^A-Za-z0-9._-]+", "-", result["title"].lower())[:60].strip("-") + ".jpg"
    rel = f"images/{slug}/{filename}"
    parts = credit_parts(result)
    entry = {
        "slug": slug, "title": title, "status": "ok",
        "source": result["source"], "query": used_query,
        "relevance": relevance,
        "file": rel, "pages_url": f"{PAGES_BASE}/{rel}",
        "commons_url": result["page_url"],
        "license": result["license"],
        "credit": rendered_credit(parts),
        "credit_parts": parts,
        "date_checked": time.strftime("%Y-%m-%d"),
    }
    if dry_run:
        entry["dry_run"] = True
        entry["candidate_url"] = result["url"]
        return entry
    try:
        src_url = result["url"]
        if Image is None and result.get("thumburl"):
            src_url = result["thumburl"]
        dest, w, h, nbytes, variants = download_and_store(
            src_url, slug, filename,
            thumburl=result.get("thumburl", ""))
    except Exception as e:
        print(f"  download failed ({e}); leaving article imageless")
        return {"slug": slug, "title": title, "status": "download_failed",
                "queries_tried": tried, "query": used_query,
                "candidate_url": result["url"],
                "date_checked": time.strftime("%Y-%m-%d")}
    entry.update({"width": w, "height": h, "bytes": nbytes, "local_path": dest,
                  "variants": variants})
    return entry


def fetch_og_image(article_url):
    """Publisher's own lead image from the article page (og:image /
    twitter:image), or None. Backfill fallback only — the cleared
    Commons/NASA search always runs first (Dec 6, 2026 rule)."""
    try:
        req = urllib.request.Request(article_url, headers={
            "User-Agent": "Mozilla/5.0 (compatible; CTP-Magazine/1.0)"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            head = resp.read(1048576).decode("utf-8", "ignore")
            final = resp.geturl()
    except Exception:
        return None
    pats = (r'<meta[^>]+property=["\']og:image(?::url)?["\'][^>]+content=["\']([^"\']+)',
            r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image(?::url)?["\']',
            r'<meta[^>]+name=["\']twitter:image(?::src)?["\'][^>]+content=["\']([^"\']+)',
            r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+name=["\']twitter:image(?::src)?["\']',
            r'<link[^>]+rel=["\']image_src["\'][^>]+href=["\']([^"\']+)',
            r'"image"\s*:\s*\[?\s*"(https?://[^"]+)"',
            r'"image"\s*:\s*\{[^}]*"url"\s*:\s*"(https?://[^"]+)"')
    for pat in pats:
        for m in re.finditer(pat, head, re.I):
            url = html.unescape(m.group(1)).strip()
            if url.startswith("//"):
                url = "https:" + url
            elif url.startswith("/"):
                url = urllib.parse.urljoin(final, url)
            low = url.lower()
            # A publisher logo/icon/placeholder is not the article image.
            if any(bad in low for bad in ("logo", "icon", "sprite",
                    "placeholder", "avatar", "favicon", "1x1",
                    "default-image", "no-image", "blank.", "main-visual",
                    "main_visual", "generic", "banner", "websitewebp")):
                continue
            if url.startswith("http"):
                return url
    return None


def parse_md_front_matter(md_path):
    """Title / original_url / topic from a syndicated .md front matter."""
    with open(md_path, encoding="utf-8") as f:
        head = f.read(2000)
    if not head.startswith("---\n"):
        return None
    def field(name):
        m = re.search(rf'^{name}: "(.*)"$', head, re.M)
        return m.group(1) if m else ""
    title = field("title")
    link = field("original_url")
    # topic is written UNQUOTED by fetch-feeds (topic: space); the
    # quoted-only field() returned "" for every backfill article, so
    # the topic gate and topic fallback never ran in backfill at all
    # (Dec 17, 2026 root cause).
    topic = field("topic")
    if not topic:
        mt = re.search(r"^topic:\s*(\S+)", head, re.M)
        topic = mt.group(1).strip('"') if mt else ""
    if not title or not link:
        return None
    return {"title": title, "link": link, "topic": topic,
            "publisher": field("publisher")}


def md_has_image(md_path):
    with open(md_path, encoding="utf-8") as f:
        return '\nimage: "' in f.read(2000)


def process_md(md_path, articles, dry_run=False, force=False):
    """Batch path: drive off the .md page (the published article).

    articles.json only covers 97 of the 357 .md pages, so the backfill
    iterates .md files; the articles.json entry is updated when one
    exists (matched by slug). Returns (entry, in_json).
    """
    fm = parse_md_front_matter(md_path)
    if fm is None:
        print(f"[{os.path.basename(md_path)}] no usable front matter; skipping")
        return None, False
    title, link, topic = fm["title"], fm["link"], fm["topic"]
    slug = slugify(title, link)
    print(f"[{slug}] {title[:70]}")
    if md_has_image(md_path) and not force:
        print("  already has image; skipping (use --force to redo)")
        return None, False
    art_json = next((a for a in articles
                     if slugify(a["title"], a["link"]) == slug), None)
    if force and md_has_image(md_path):
        clear_front_matter_image(md_path)
        shutil.rmtree(os.path.join(STORE_DIR, "images", slug),
                      ignore_errors=True)
        if art_json:
            for key in ("image", "image_credit", "image_license",
                        "image_source_url", "image_source_label"):
                art_json[key] = ""
            art_json["image_usable"] = False
        print("  cleared old image fields; re-searching")
    # Feed-image fallback for backfill: the publisher's own og:image,
    # used only if the cleared search finds nothing (inside
    # find_image_for_article). Without this the backfill could only
    # ever attach ~16% and the same failures blocked every batch.
    og = fetch_og_image(link)
    feed_image = ({"url": og, "source_label": fm.get("publisher") or "Original publisher",
                   "source_url": link} if og else None)
    entry = find_image_for_article(title, link, topic, slug, dry_run=dry_run,
                                   feed_image=feed_image)
    if entry["status"] != "ok":
        if entry["status"] == "no_match" \
                and entry.get("no_match_reason") == "weak_match":
            print(f"  weak match rejected "
                  f"({len(entry.get('rejected', []))} candidates, "
                  f"scores {[r.get('score') for r in entry.get('rejected', [])]})")
        elif entry["status"] == "no_match":
            print(f"  no public-domain match (tried: {entry['queries_tried']})")
        else:
            print(f"  {entry['status']}")
        return entry, False
    print(f"  {entry['source']} | {entry['license']} | {entry['file']} "
          f"({entry.get('width')}x{entry.get('height')}, {entry.get('bytes')} B)")
    if not dry_run:
        update_front_matter(md_path, entry["pages_url"], entry["credit_parts"])
        if art_json:
            art_json["image"] = entry["pages_url"]
            art_json["image_usable"] = True
            art_json["image_credit"] = entry["credit_parts"]["credit"]
            art_json["image_license"] = entry["credit_parts"]["license"]
            art_json["image_source_url"] = entry["credit_parts"]["source_url"]
            art_json["image_source_label"] = entry["credit_parts"]["source_label"]
            art_json["image_hero_eligible"] = False
    return entry, art_json is not None


def process_article(article, dry_run=False, force=False):
    title = article["title"]
    link = article["link"]
    topic = article.get("topic", "")
    slug = slugify(title, link)
    md_path = os.path.join(CONTENT_DIR, slug + ".md")
    print(f"[{slug}] {title[:70]}")
    if article.get("image") and not force:
        print("  already has image; skipping (use --force to redo)")
        return None
    if force and article.get("image"):
        # Clear the old image first: a no-match must leave the article
        # imageless, never pointing at a replaced/deleted file.
        clear_front_matter_image(md_path)
        shutil.rmtree(os.path.join(STORE_DIR, "images", slug),
                      ignore_errors=True)
        for key in ("image", "image_credit", "image_license",
                    "image_source_url", "image_source_label"):
            article[key] = ""
        article["image_usable"] = False
        print("  cleared old image fields; re-searching")
    if not os.path.exists(md_path):
        print(f"  WARNING: no .md file at {md_path}; skipping")
        return None
    og = fetch_og_image(link)
    feed_image = ({"url": og, "source_label": article.get("publisher") or "Original publisher",
                   "source_url": link} if og else None)
    entry = find_image_for_article(title, link, topic, slug, dry_run=dry_run,
                                   feed_image=feed_image)
    if entry["status"] != "ok":
        if entry["status"] == "no_match" \
                and entry.get("no_match_reason") == "weak_match":
            print(f"  weak match rejected "
                  f"({len(entry.get('rejected', []))} candidates, "
                  f"scores {[r.get('score') for r in entry.get('rejected', [])]})")
        else:
            print(f"  no public-domain match (tried: {entry['queries_tried']})")
        return entry
    print(f"  {entry['source']} | {entry['license']} | {entry['file']} "
          f"({entry.get('width')}x{entry.get('height')}, {entry.get('bytes')} B)")
    if not dry_run:
        update_front_matter(md_path, entry["pages_url"], entry["credit_parts"])
        article["image"] = entry["pages_url"]
        article["image_usable"] = True
        article["image_credit"] = entry["credit_parts"]["credit"]
        article["image_license"] = entry["credit_parts"]["license"]
        article["image_source_url"] = entry["credit_parts"]["source_url"]
        article["image_source_label"] = entry["credit_parts"]["source_label"]
        article["image_hero_eligible"] = False
    return entry


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--article", help=".md stem of one article")
    ap.add_argument("--batch", type=int, help="process first N imageless articles")
    ap.add_argument("--all", action="store_true", help="process all imageless articles")
    ap.add_argument("--offset", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true",
                    help="re-process an article that already has an image")
    ap.add_argument("--audit", action="store_true",
                    help="score attached images and write tools/image-audit.json; "
                         "flag only, never strips or edits anything")
    ap.add_argument("--audit-limit", type=int, default=None,
                    help="audit only the first N attached images")
    ap.add_argument("--jobs", type=int, default=6,
                    help="parallel workers for batch (default 6)")
    ap.add_argument("--audit-out", default=None,
                    help="where to write the audit JSON "
                         "(default: tools/image-audit.json)")
    args = ap.parse_args()

    articles = load_articles()
    log = load_log()

    if args.audit:
        audit_images(log, articles, limit=args.audit_limit,
                     out_path=args.audit_out)
        return

    if args.article:
        slug = args.article
        md_path = os.path.join(CONTENT_DIR, slug + ".md")
        if not os.path.exists(md_path):
            print(f"No such article file: {md_path}")
            sys.exit(1)
        art = next((a for a in articles
                    if slugify(a["title"], a["link"]) == slug), None)
        if art is None:
            print(f"No articles.json entry for slug {slug}")
            sys.exit(1)
        changed = False
        entry = process_article(art, dry_run=args.dry_run, force=args.force)
        if entry and not args.dry_run:
            log[entry["slug"]] = entry
            if entry["status"] == "ok" and not args.dry_run:
                changed = True
        save_log(log)
        if changed:
            save_articles(articles)
            print("Updated articles.json.")
        print(f"Log: {LOG_PATH}")
        return

    # Batch: drive off the .md pages. articles.json covers only 97 of the
    # 357 .md pages, so iterating it would miss most published articles.
    import glob as _glob
    md_files = sorted(_glob.glob(os.path.join(CONTENT_DIR, "*.md")))
    imageless = [p for p in md_files if not md_has_image(p)]
    # Newest first (Dec 17, 2026): the homepage/featured articles are
    # the ones readers see imageless; alphabetical order starved them
    # behind months of back-catalogue failures.
    def _md_date(path):
        try:
            with open(path, encoding="utf-8") as fh:
                m = re.search(r"^date:\s*(\S+)", fh.read(2000), re.M)
            return m.group(1) if m else ""
        except OSError:
            return ""
    imageless.sort(key=_md_date, reverse=True)
    if not args.force:
        # A logged failure is retried, not skipped forever (Dec 17:
        # 102 pages were permanently excluded, most logged before the
        # og:image fallback existed). Only after 3 failed attempts
        # does a page leave the batch rotation.
        def _known_failure(path):
            fm = parse_md_front_matter(path)
            if not fm:
                return False
            slug = slugify(fm["title"], fm["link"])
            prev = log.get(slug, {})
            return prev.get("status") in ("no_match", "download_failed") \
                and int(prev.get("attempts", 0)) >= 3
        before = len(imageless)
        imageless = [p for p in imageless if not _known_failure(p)]
        if before != len(imageless):
            print(f"Skipping {before - len(imageless)} pages that failed "
                  f"3+ attempts (--force re-tries).")
    if args.all:
        todo = imageless[args.offset:]
    elif args.batch:
        todo = imageless[args.offset:args.offset + args.batch]
    else:
        ap.error("give --article, --batch N, or --all")
    print(f"{len(imageless)} imageless .md pages; processing {len(todo)}.")

    changed = False
    # Parallel batch (Dec 17, 2026): each article is mostly network
    # wait (Commons + publisher page); serial ran ~20s/article and
    # 50/day never drained the backlog. Workers touch distinct
    # files/slugs; log/articles bookkeeping stays on this thread.
    from concurrent.futures import ThreadPoolExecutor
    def _work(md_path):
        try:
            return process_md(md_path, articles,
                              dry_run=args.dry_run, force=args.force)
        except Exception as e:  # one bad article never kills the batch
            print(f"[{os.path.basename(md_path)}] ERROR {e}")
            return None, False
    with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as ex:
        results = list(ex.map(_work, todo))
    for entry, in_json in results:
        if entry and not args.dry_run:
            if entry["status"] != "ok":
                entry["attempts"] = int(
                    log.get(entry["slug"], {}).get("attempts", 0)) + 1
            log[entry["slug"]] = entry
            if entry["status"] == "ok" and in_json:
                changed = True
    save_log(log)
    if changed:
        save_articles(articles)
        print(f"Updated articles.json ({len(todo)} processed).")
    print(f"Log: {LOG_PATH}")


if __name__ == "__main__":
    main()

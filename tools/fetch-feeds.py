#!/usr/bin/env python3
"""CTP Magazine syndicated-news fetcher.

Reads the cleared feed list from rss-feeds.md (sections 1-38), fetches
each RSS/Atom feed, and generates one Hugo content page per syndicated
item under content/syndicated/<slug>.md. Each page is rendered by the
magazine's own single template, so the reader reads the story ON the
magazine site — never a list of links out to external pages.

Clearance classes (from rss-feeds.md — the clearance is the law) control
how much text a page carries:
- FULL TEXT: the whole article may be carried (content:encoded where
  present, else description), HTML sanitised, images kept only where
  the licence covers them (NASA public domain, ESO CC-BY, Frontiers /
  PLOS CC-BY; The Conversation's licence excludes images, so its
  images are stripped).
- ABSTRACT + LINK: title + abstract only, with a prominent link to the
  original. Never full text, even if the fetch returns it.
- EXCERPT + LINK: a short excerpt only (description, capped at 200
  words), with a prominent link back to the original.

Every page carries publisher attribution and a link to the original
article. No RSS/XML feed URL is ever rendered on the site — the RSS
URLs live only in rss-feeds.md, as fetch source.

Fetching is robust: a descriptive User-Agent first, then browser-like
headers on 403/406/415, https fallback for http URLs, gzip, backoff.
Feeds that still error (403, 404, timeout, bad XML, HTML instead of a
feed) are failed-but-not-fatal: skipped, logged, and their existing
pages are left in place. One bad feed never stops the run.

arXiv note: export.arxiv.org returns 403 Forbidden even with a full
browser User-Agent, and arxiv.org/rss/* redirects to export.arxiv.org
(which then 403s). The arXiv feeds are genuinely unreachable from this
environment; they are flagged as failed, not silently dropped.

Usage:  python3 tools/fetch-feeds.py
Writes: content/syndicated/*.md, data/fetch-report.json
        (plus, for NEW articles — and once per rewrite of an imageless
        page not already logged no_match/download_failed — a staged
        image under tools/image-store/ and image fields in the article
        front matter — see _attach_image. Cleared Commons/NASA first;
        the feed entry's own image only as a last resort. Staged
        images reach the media repo via a workflow step described in
        tools/fetch-images-workflow-step.md.)
Run manually or from the scheduled workflow (.github/workflows/fetch-feeds.yml).
"""
import gzip
import hashlib
import json
import os
import re
import sys
import time
import html as _html
import urllib.request
import urllib.error
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from urllib.parse import urlparse, urlunparse, parse_qs, urlencode, urljoin

# Repo root is the parent of tools/
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO_ROOT, 'rss-feeds.md')
OUT_DIR = os.path.join(REPO_ROOT, 'content', 'syndicated')
REPORT = os.path.join(REPO_ROOT, 'data', 'fetch-report.json')

MAX_ITEMS = 3
FETCH_TIMEOUT = 20
POLITE_SLEEP = 0.2

# Image hook cap (Dec 5, 2026; raised to 300 on Dec 6): at most this
# many articles get an image attempt per fetch. The latest report
# (Dec 5 19:12 UTC) wrote 621 pages in one run, so 60 covered under
# 10% of a run's volume and the backlog grew every run; recent days
# publish ~100-240 articles/day (~50-120 per fetch), so 300 covers a
# full normal run and about half of the worst observed catch-up run,
# with the 12-hour cycle catching the rest. Each attempt is several
# Commons API calls, so the cap still bounds Actions runtime (~15-30
# min at 300). NOTE: the image tool needs Pillow — the workflow must
# `pip install Pillow` before running the fetcher (see
# tools/fetch-images-workflow-step.md).
IMAGE_CAP = int(os.environ.get("CTP_FETCH_FEEDS_IMAGE_CAP", "120"))
# Dec 17: 300 attempts = 36min run, push clash lost the commit.
# Dec 20, 2026: local-pipeline sets CTP_FETCH_FEEDS_IMAGE_CAP=0 —
# inline serial Commons lookups here stalled the fetch stage on
# cirrussearch-too-busy, the run was killed/salvaged, and the batch
# deployed imageless. Images attach in the pipeline's single bounded
# parallel images stage, same batch, before build/deploy.

DESCRIPTIVE_UA = ('CTPMagazineAggregator/1.0 '
                  '(+https://ctp-magazine.github.io/)')
BROWSER_UA = ('Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 '
              '(KHTML, like Gecko) Chrome/120.0 Safari/537.36')
FEED_HEADERS = {
    'User-Agent': DESCRIPTIVE_UA,
    'Accept': ('application/rss+xml, application/atom+xml, '
               'application/xml, text/xml, */*;q=0.8'),
    'Accept-Encoding': 'gzip',
}
BROWSER_HEADERS = {
    'User-Agent': BROWSER_UA,
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Encoding': 'gzip',
}

SECTION_GROUP = {
    1: ('space', 'Space / Astronomy'),
    6: ('space', 'Space / Astronomy'),
    2: ('ufo', 'UFO / UAP'),
    7: ('ufo', 'UFO / UAP'),
    3: ('consciousness', 'Consciousness / NDE / Mind / Spirituality'),
    8: ('consciousness', 'Consciousness / NDE / Mind / Spirituality'),
    4: ('physics', 'Physics / Preprints'),
    9: ('physics', 'Physics / Preprints'),
    5: ('general', 'General Science / Futurism / Deep Tech'),
    10: ('aggregator', 'Aggregator & Topic-Search Feeds'),
    11: ('health-wellness', 'Health & Wellness'),
    12: ('mindfulness', 'Mindfulness'),
    13: ('contemporary-spirituality', 'Contemporary Spirituality'),
    14: ('nature-wildlife', 'Nature & Wildlife'),
    15: ('environment-climate', 'Environment & Climate'),
    16: ('technology-ai', 'Technology & AI'),
    17: ('archaeology-ancient-history', 'Archaeology & Ancient History'),
    18: ('paranormal-psychic', 'Paranormal & Psychic'),
    19: ('energy-sustainability', 'Energy & Sustainability'),
    20: ('oceans-marine', 'Oceans & Marine'),
    21: ('futurism-transhumanism', 'Futurism & Transhumanism'),
    22: ('philosophy-ethics', 'Philosophy & Ethics'),
    23: ('arts-culture', 'Arts & Culture'),
    24: ('nbic', 'NBIC'),
    25: ('linux-open-source', 'Linux and Open Source'),
    26: ('psychology-neuroscience', 'Psychology & Neuroscience'),
    27: ('medicine-biotechnology', 'Medicine & Biotechnology'),
    28: ('amiga', 'Amiga'),
    29: ('computing', 'Computing'),
    30: ('software-developers', 'Software Developers'),
    31: ('cybersecurity-privacy', 'Cybersecurity & Privacy'),
    32: ('cryptocurrency-blockchain', 'Cryptocurrency & Blockchain'),
    33: ('gaming', 'Gaming'),
    34: ('robotics', 'Robotics'),
    35: ('film-tv-media', 'Film, TV & Media'),
    36: ('virtual-reality-augmented-reality', 'Virtual Reality & Augmented Reality'),
    37: ('astrobiology-seti', 'Astrobiology & SETI'),
    38: ('aviation-aerospace', 'Aviation & Aerospace'),
}
GROUP_ORDER = ['space', 'ufo', 'consciousness', 'physics', 'general', 'aggregator',
               'health-wellness', 'mindfulness', 'contemporary-spirituality',
               'nature-wildlife', 'environment-climate', 'technology-ai',
               'archaeology-ancient-history', 'paranormal-psychic',
               'energy-sustainability', 'oceans-marine', 'futurism-transhumanism',
               'philosophy-ethics', 'arts-culture', 'nbic', 'linux-open-source',
               'psychology-neuroscience', 'medicine-biotechnology',
               'amiga', 'computing', 'software-developers', 'cybersecurity-privacy',
               'cryptocurrency-blockchain', 'gaming', 'robotics', 'film-tv-media',
               'virtual-reality-augmented-reality', 'astrobiology-seti',
               'aviation-aerospace']
GROUP_TITLES = {
    'space': 'Space / Astronomy',
    'ufo': 'UFO / UAP',
    'consciousness': 'Consciousness / NDE / Mind / Spirituality',
    'physics': 'Physics / Preprints',
    'general': 'General Science / Futurism / Deep Tech',
    'aggregator': 'Aggregator & Topic-Search Feeds',
    'health-wellness': 'Health & Wellness',
    'mindfulness': 'Mindfulness',
    'contemporary-spirituality': 'Contemporary Spirituality',
    'nature-wildlife': 'Nature & Wildlife',
    'environment-climate': 'Environment & Climate',
    'technology-ai': 'Technology & AI',
    'archaeology-ancient-history': 'Archaeology & Ancient History',
    'paranormal-psychic': 'Paranormal & Psychic',
    'energy-sustainability': 'Energy & Sustainability',
    'oceans-marine': 'Oceans & Marine',
    'futurism-transhumanism': 'Futurism & Transhumanism',
    'philosophy-ethics': 'Philosophy & Ethics',
    'arts-culture': 'Arts & Culture',
    'nbic': 'NBIC',
    'linux-open-source': 'Linux and Open Source',
    'psychology-neuroscience': 'Psychology & Neuroscience',
    'medicine-biotechnology': 'Medicine & Biotechnology',
    'amiga': 'Amiga',
    'computing': 'Computing',
    'software-developers': 'Software Developers',
    'cybersecurity-privacy': 'Cybersecurity & Privacy',
    'cryptocurrency-blockchain': 'Cryptocurrency & Blockchain',
    'gaming': 'Gaming',
    'robotics': 'Robotics',
    'film-tv-media': 'Film, TV & Media',
    'virtual-reality-augmented-reality': 'Virtual Reality & Augmented Reality',
    'astrobiology-seti': 'Astrobiology & SETI',
    'aviation-aerospace': 'Aviation & Aerospace',
}
SUB10 = {
    'Google News topic feeds': 'Google News',
    'Bing News topic feeds': 'Bing News',
    'Google News — C-Domain topic feeds': 'Google News — C-Domain Topics',
    'Bing News — C-Domain topic feeds': 'Bing News — C-Domain Topics',
}
# Publishers whose licence covers images in FULL TEXT content.
IMAGE_OK_PUBLISHERS = ('NASA', 'European Southern Observatory', 'ESO',
                       'Frontiers', 'PLOS', 'NOAA', 'CDC',
                       'Department of Energy',
                       'National Nanotechnology Initiative', 'NNI')
CLASS_RANK = {'FULL TEXT': 0, 'ABSTRACT + LINK': 1, 'EXCERPT + LINK': 2}


def classify(terms):
    t = terms.strip().lstrip('*').upper()
    if t.startswith('FULL TEXT'):
        return 'FULL TEXT'
    if t.startswith('ABSTRACT + LINK'):
        return 'ABSTRACT + LINK'
    return 'EXCERPT + LINK'


def split_row(line):
    line = line.strip()
    if line.startswith('|'):
        line = line[1:]
    if line.endswith('|'):
        line = line[:-1]
    return [c.strip() for c in line.split('|')]


def parse_feed_list():
    """Parse rss-feeds.md sections 1-38 into a list of feed dicts."""
    text = open(SRC, encoding='utf-8').read()
    lines = text.split('\n')
    feeds = []
    current_section = None
    current_sub = None
    in_table = False
    header_seen = False
    for line in lines:
        m = re.match(r'^## (\d+)\.\s', line)
        if m:
            current_section = int(m.group(1))
            current_sub = None
            in_table = False
            header_seen = False
            continue
        if line.startswith('## Feeds checked but NOT included'):
            break
        if current_section is None or current_section not in SECTION_GROUP:
            continue
        m3 = re.match(r'^###\s+(.*)', line)
        if m3 and current_section == 10:
            title = re.sub(r'\s*\(added[^)]*\)\s*$', '', m3.group(1).strip())
            current_sub = SUB10.get(title, title)
            in_table = False
            header_seen = False
            continue
        if line.strip().startswith('|'):
            cells = split_row(line)
            if all(re.match(r'^:?-{2,}:?$', c) for c in cells if c):
                in_table = True
                header_seen = True
                continue
            if not header_seen:
                if not any(c.lower().startswith('terms') for c in cells):
                    in_table = False
                    continue
                in_table = True
                header_seen = True
                continue
            if not in_table or len(cells) < 5:
                continue
            if not re.match(r'^\d+$', cells[0]):
                continue
            name, publisher, rss, terms = (cells[1].strip(), cells[2].strip(),
                                           cells[3].strip(), cells[4].strip())
            if not name or not rss:
                continue
            gkey, _ = SECTION_GROUP[current_section]
            feeds.append({
                'name': name, 'publisher': publisher, 'rss': rss,
                'class': classify(terms), 'group': gkey, 'sub': current_sub,
            })
        else:
            if line.strip() == '':
                continue
            in_table = False
            header_seen = False
    return feeds


def site_link(rss_url):
    """Derive a human-readable site/section link from an RSS URL."""
    p = urlparse(rss_url)
    scheme = 'https'
    host = p.netloc
    path = p.path or '/'
    query = p.query
    if host == 'news.google.com' and path.rstrip('/') == '/rss/search':
        return urlunparse((scheme, host, '/search', '', query, ''))
    if host == 'www.bing.com' and path.rstrip('/') == '/news/search':
        qs = parse_qs(query)
        qs.pop('format', None)
        return urlunparse((scheme, host, path, '', urlencode(qs, doseq=True), ''))
    feed_tails = {'feed', 'rss', 'atom', 'rss.xml', 'atom.xml', 'feed.xml'}
    generic = {'home', 'index', 'index.html', 'index.php'}

    def is_feed_tail(seg):
        low = seg.lower()
        return low in feed_tails or low.endswith(('.rss', '.xml', '.atom'))

    segs = [s for s in path.split('/') if s != '']
    while segs and is_feed_tail(segs[-1]):
        segs.pop()
    if segs and segs[0].lower() == 'rss-feed':
        segs = segs[1:]
    if not segs:
        return f'{scheme}://{host}/'
    if segs[0].lower() in ('rss', 'feeds', 'feed'):
        return f'{scheme}://{host}/'
    if len(segs) == 1 and segs[0].lower() in generic:
        return f'{scheme}://{host}/'
    return f'{scheme}://{host}/' + '/'.join(segs) + '/'


def local(tag):
    """Tag name without its namespace, lowercased."""
    return tag.rsplit('}', 1)[-1].lower() if '}' in tag else tag.lower()


def find_child(elem, name):
    name = name.lower()
    for child in elem:
        if local(child.tag) == name:
            return child
    return None


def find_children(elem, name):
    name = name.lower()
    return [c for c in elem if local(c.tag) == name]


def strip_html(text):
    """Remove HTML tags and unescape entities; collapse whitespace."""
    if not text:
        return ''
    text = re.sub(r'<[^>]+>', ' ', text)
    text = _html.unescape(text)
    return re.sub(r'\s+', ' ', text).strip()


def truncate_words(text, max_words):
    words = text.split()
    if len(words) <= max_words:
        return text
    return ' '.join(words[:max_words]) + ' …'


def truncate_chars(text, max_chars):
    if len(text) <= max_chars:
        return text
    return text[:max_chars].rsplit(' ', 1)[0] + ' …'


# --- Readable-article helpers (Dec 11, 2026) ---
# RSS descriptions used to be flattened by strip_html() into one
# collapsed string, so every syndicated page rendered as a single wall
# of text. These helpers rebuild readable paragraphs from feed HTML
# and clean the spewed RSS garbage (bad spacing, WordPress boilerplate,
# broken URLs, mixed quotes) so no article goes out unreadable.
# The same cleanup is mirrored in tools/resplit-articles.py, which
# re-processes the existing pages.

PROMO_MARKERS = (
    'SHOW NOTES',
    'Join us on Patreon',
    'Sign Up for Our Weekly Newsletter',
    'Sign Up for our Weekly Newsletter',
    'Follow us on Social Media',
    'CONTACT AND SUPPORT',
    'Support the show',
    'Support this show',
    'Support the podcast',
    'Support us',
    'Connect with the show',
    'Connect with us',
    'Follow the show',
)

# Words that end with a period but do not end a sentence.
_ABBREV = frozenset([
    'u.s.', 'u.k.', 'dr.', 'mr.', 'mrs.', 'ms.', 'st.', 'jr.', 'sr.',
    'vs.', 'etc.', 'e.g.', 'i.e.', 'inc.', 'ltd.', 'co.', 'no.', 'fig.',
    'approx.', 'dept.', 'est.', 'jan.', 'feb.', 'mar.', 'apr.', 'jun.',
    'jul.', 'aug.', 'sep.', 'sept.', 'oct.', 'nov.', 'dec.', 'col.',
    'sgt.', 'capt.', 'lt.', 'rev.', 'prof.', 'sen.', 'gov.', 'mt.',
    'ft.', 'ave.', 'blvd.', 'rd.', 'gen.',
])

_URL_RE = re.compile(r'https?://\S+|www\.\S+')

# A URL token whose domain segment was lost in the feed, e.g.
# "https://www.: .com/MartinWillisPodcastUFO" (the raw Spreaker feed
# itself carries the mangled anchor text). Drop the token rather than
# publish it mangled; never invent a replacement URL.
_BROKEN_URL_RE = re.compile(
    r'(?:[:\u2014\u2013]\s+)?'
    r'(?:https?://[^\s]*[:.]\s+\.[a-z]{2,}(?:/[^\s]*)?'
    r'|https?://\s+\.[a-z]{2,}(?:/[^\s]*)?)',
    re.I)


def clean_text(text):
    """Clean spewed RSS text: entities, spacing, quotes, ellipsis,
    broken URL tokens. Does not change wording or meaning."""
    if not text:
        return ''
    s = text
    for _ in range(3):
        new = _html.unescape(s)
        if new == s:
            break
        s = new
    s = s.replace('\xa0', ' ').replace('\ufffd', '')
    s = (s.replace('\u2018', "'").replace('\u2019', "'")
          .replace('\u201c', '"').replace('\u201d', '"'))
    s = re.sub(r'(?:\.{3,}|\u2026)(?:\s*(?:\.{3,}|\u2026))*', '\u2026', s)
    s = _BROKEN_URL_RE.sub('', s)
    s = re.sub(r'\s+([,;:?!])', r'\1', s)
    # A period, but not when it starts a decimal: "or .2 light years"
    # keeps its space, while "word ." loses it.
    s = re.sub(r'\s+\.(?!\d)', r'.', s)
    s = re.sub(r'([(\\[{])\s+', r'\1', s)
    s = re.sub(r'\s+([)\\]}])', r'\1', s)
    # Spaces *inside* double quotes only: after an opening quote and
    # before a closing quote. (The naive '"\s+' / '\s+"' strips the
    # space *outside* the quotes and glues words to them.)
    if s.count('"') >= 2 and s.count('"') % 2 == 0:
        s = re.sub(r'(^|\s)"\s+([A-Za-z0-9])', r'\1"\2', s)
        s = re.sub(r'([A-Za-z0-9])\s+"(?=\s|$|[.,:;?!])', r'\1"', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def split_sentences(text):
    """Split plain text into sentences. Protects URLs and common
    abbreviations so 'U.S.', 'Dr.', 'e.g.' and '3.5' do not split."""
    if not text:
        return []
    urls = []

    def _stash(m):
        urls.append(m.group(0))
        return '\x00%d\x00' % (len(urls) - 1)

    guarded = _URL_RE.sub(_stash, text)
    parts = []
    start = 0
    # A sentence may end with a closing quote right after the terminal
    # punctuation ("...planet.' The post..."), so the quote is part of
    # the sentence-ending group; without it the split is missed and a
    # boilerplate trailer stays glued to the real sentence.
    for m in re.finditer(r'([.!?\u2026]+[\'\"\u201d\u2019]?)\s+'
                         r'(?=[A-Z0-9"\u201c\u2018(\[])', guarded):
        before = guarded[:m.start(1)]
        word = re.search(r'([A-Za-z][A-Za-z.]*)$', before)
        if word and (word.group(1) + m.group(1)[0]).lower() in _ABBREV:
            continue
        parts.append(guarded[start:m.end(1)])
        start = m.end()
    parts.append(guarded[start:])
    out = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        p = re.sub(r'\x00(\d+)\x00',
                   lambda m: urls[int(m.group(1))], p)
        out.append(p)
    return out


def _is_boilerplate(sentence):
    """WordPress/feed trailer lines: 'The post X appeared first on Y.'
    and 'Read more at...' / 'Continue reading...' trailers. The
    Magazine adds its own source link, so these carry no content.
    A 'Continued' / 'Continue reading ...' fragment glued to the
    front of the 'The post...' trailer is boilerplate too."""
    s = sentence.strip()
    if re.match(r'appeared first on\b', s, re.I):
        # Orphaned tail of a boilerplate trailer whose title contained
        # periods ("The post Mini Brains. They Came Back. appeared
        # first on SingularityHub."): the title's periods split the
        # trailer across sentences, leaving this fragment behind.
        return True
    if 'appeared first on' in s.lower():
        m = re.search(r'\b(?:the|this)\s+(?:post|article|story)\b', s, re.I)
        if m:
            before = s[:m.start()].strip()
            if (not before
                    or re.match(r'^(?:continued|continue reading\b.*)$',
                                before, re.I | re.S)):
                return True
    if re.match(r'(?:read more(?:\s+at)?|continue reading|'
                r'read the full\s+(?:story|article|paper)|'
                r'click here to\s+(?:read|continue))\b', s, re.I):
        return True
    return False


# A sentence fragment ends on a word that cannot end a thought:
# a preposition, conjunction, article, or a comma/colon/dash.
# (A trailing "[...]" is NOT dangling: it is the feed's honest
# truncation marker, so a fragment ending in it is kept.)
_DANGLING_END_RE = re.compile(
    r'(?:[,;:\u2014\u2013-]|\b(?:to|and|or|but|the|a|an|of|in|on|for|'
    r'with|at|by|from|as|is|was|are|were|be|been|has|have|had|it|its|'
    r'this|that|these|those|he|she|they|we|you|i|continued?))\s*$', re.I)


def _strip_trailer_fragment(sentence):
    """Cut a boilerplate trailer fragment off a sentence that mixes
    real content with a trailer ('...reflected back to Continue
    reading "Title" The post Title appeared first on Site.').
    Returns (text, drop_whole): text is the sentence with the trailer
    removed; drop_whole is True when the remaining fragment dangles
    (the feed cut the sentence mid-thought), so the whole sentence
    should go rather than leave a dangling fragment."""
    s = sentence
    m = re.search(
        r'\bcontinue reading\b|'
        r'\b(?:the|this)\s+(?:post|article|story)\b[^.]*?'
        r'appeared first on', s, re.I)
    if not m:
        return s, False
    before = s[:m.start()].strip()
    if not before:
        return '', True
    if 'appeared first on' not in s[m.start():].lower():
        return s, False
    # The part before the trailer is only a link fragment ("More →",
    # "Read More", "Continued", "[continued]", "Continue reading
    # ..."): there is no real content in this sentence, so drop it.
    if re.match(r'^(?:\s*(?:read\s+)?more\s*(?:\u2192|&rarr;|>|»|›)?\s*'
                r'|continued?|\[continued\]|\(continued\)|'
                r'continue reading\b.*)$', before, re.I | re.S):
        return '', True
    if _DANGLING_END_RE.search(before):
        return '', True
    return before, False


def _drop_boilerplate_sentences(sentences):
    """Drop boilerplate sentences and strip trailer fragments from
    sentences that mix real content with a trailer. Returns the
    cleaned sentence list."""
    out = []
    for s in sentences:
        if _is_boilerplate(s):
            continue
        s2, drop = _strip_trailer_fragment(s)
        if drop or not s2:
            continue
        out.append(s2)
    return out


# Markers where a boilerplate trailer can start inside a paragraph.
_BOILERPLATE_MARKER_RE = re.compile(
    r'More\s*(?:\u2192|&rarr;|>)|Continue reading|Continued|'
    r'(?:The|This)\s+(?:post|article|story)\b', re.I)


def _boilerplate_start(text):
    """Position where a boilerplate trailer starts in plain text (or
    inner HTML), or None. The trailer starts at the earliest marker
    ('More →', 'Continue reading', 'Continued', 'The post', ...) that
    is followed by 'appeared first on' later in the text."""
    low = text.lower()
    if 'appeared first on' not in low:
        return None
    for m in _BOILERPLATE_MARKER_RE.finditer(text):
        if 'appeared first on' in low[m.start():]:
            return m.start()
    return None


def _strip_boilerplate_tail(text):
    """Remove a trailing boilerplate trailer from plain text. Used
    where a title's internal periods split the trailer across
    sentences, so sentence-level filtering leaves the 'The post
    [Title].' part behind: cut everything from the trailer's start
    marker to the end. Returns the truncated text."""
    start = _boilerplate_start(text)
    if start is None:
        return text
    return text[:start].rstrip()


def group_paragraphs(sentences, min_words=40, max_words=80, max_sents=4):
    """Group sentences into paragraphs of 2-4 sentences, ~40-80 words.
    A trailing single sentence is merged into the previous paragraph
    unless it is a short standalone line (heading/link)."""
    paras = []
    cur = []
    cur_words = 0
    for s in sentences:
        w = len(s.split())
        cur.append(s)
        cur_words += w
        if len(cur) >= 2 and cur_words >= min_words:
            paras.append(' '.join(cur))
            cur, cur_words = [], 0
        elif len(cur) >= max_sents or cur_words >= max_words:
            paras.append(' '.join(cur))
            cur, cur_words = [], 0
    if cur:
        if len(cur) == 1 and paras and len(cur[0].split()) > 6:
            paras[-1] = paras[-1] + ' ' + cur[0]
        else:
            paras.append(' '.join(cur))
    return paras


def _chunk_to_paras(chunk):
    """One cleaned HTML chunk -> readable paragraphs (boilerplate out).
    A title with internal periods splits the boilerplate trailer
    across sentences, so cut it at the text level first."""
    chunk = _strip_boilerplate_tail(chunk)
    sents = _drop_boilerplate_sentences(split_sentences(chunk))
    if not sents:
        return []
    return group_paragraphs(sents)


def _find_promo_split(chunks):
    """Return (desc_chunks, promo_chunks). The promo/show-notes block
    starts at the first chunk containing a promo marker, provided at
    least ~20 words of description precede it. A marker mid-chunk
    splits that chunk at the marker."""
    words_before = 0
    for i, c in enumerate(chunks):
        low = c.lower()
        hit = None
        for m in PROMO_MARKERS:
            j = low.find(m.lower())
            if j != -1 and (hit is None or j < hit[0]):
                hit = (j, m)
        if hit is not None and words_before >= 20:
            j = hit[0]
            before, after = c[:j].strip(), c[j:].strip()
            # A 1-word lead-in (usually a stray emoji) is dropped;
            # real description text is kept.
            desc = chunks[:i] + ([before] if len(before.split()) >= 2 else [])
            promo = ([after] if after else []) + chunks[i + 1:]
            return desc, promo
        words_before += len(c.split())
    return chunks, []


def _promo_paras(promo_chunks):
    """Promo/show-notes chunks -> paragraphs. Each chunk is its own
    paragraph (they are already separated by feed breaks); a very long
    chunk is split by sentences."""
    paras = []
    for c in promo_chunks:
        if len(c.split()) > 80:
            paras.extend(_chunk_to_paras(c))
        else:
            paras.append(c)
    return paras


def html_to_paragraphs(html):
    """Convert an RSS description/content HTML string into
    (desc_paragraphs, promo_paragraphs). Block boundaries (<p>, <br>,
    <li>, headings, ...) become paragraph separators before tags are
    stripped, so the XML paragraph/break structure survives; source
    <a href> anchors are kept as placeholder tokens and restored as
    clickable links by paragraphs_to_html. Each block is then split
    into readable paragraphs."""
    if not html:
        return [], []
    s = html
    # Keep source anchors: stash <a href="HREF">TEXT</a> as a token
    # before any tag stripping, so the link survives the cleanup.
    # When the link text is the URL itself the token is just the URL
    # (auto_link re-links it); otherwise the token keeps the text.
    def _stash_anchor(m):
        href = _html.unescape(m.group(1) or m.group(2) or '').strip()
        text = re.sub(r'<[^>]+>', '', m.group(3) or '').strip()
        text = _html.unescape(text)
        if not href:
            return text
        if text == href or text.rstrip('/') == href.rstrip('/'):
            return href
        return _store_anchor(href, text)
    s = re.sub(r'<a\s[^>]*href=(?:"([^"]+)"|\'([^\']+)\')[^>]*>'
               r'(.*?)</a>', _stash_anchor, s, flags=re.I | re.S)
    s = re.sub(r'</?(?:p|div|li|h[1-6]|blockquote|tr|ul|ol|section|'
               r'article|table|br)\b[^>]*>', '\x00', s, flags=re.I)
    s = re.sub(r'<[^>]+>', ' ', s)
    chunks = []
    for c in s.split('\x00'):
        c_clean = clean_text(c)
        if not c_clean:
            # Chunk vanished in cleaning. If it was only a broken URL,
            # the ':' / '—' on the previous chunk that introduced it is
            # a dangling separator now, so strip it too.
            if _BROKEN_URL_RE.search(c) and chunks:
                chunks[-1] = re.sub(r'\s*[:\u2014\u2013]\s*$', '', chunks[-1])
            continue
        chunks.append(c_clean)
    if not chunks:
        return [], []
    desc_chunks, promo_chunks = _find_promo_split(chunks)
    desc_paras = []
    for c in desc_chunks:
        desc_paras.extend(_chunk_to_paras(c))
    return desc_paras, _promo_paras(promo_chunks)


def truncate_paragraphs(paras, max_words=None, max_chars=None):
    """Truncate a paragraph list by words or chars. Whole paragraphs
    only: a paragraph that would cross the limit is dropped (unless it
    is the first, which is cut at a word boundary + ' …')."""
    if max_words is not None:
        out, total = [], 0
        for p in paras:
            w = len(p.split())
            if total + w <= max_words:
                out.append(p)
                total += w
                continue
            if not out:
                out.append(' '.join(p.split()[:max_words]) + ' \u2026')
            break
        return out
    if max_chars is not None:
        out, total = [], 0
        for p in paras:
            if total + len(p) <= max_chars:
                out.append(p)
                total += len(p)
                continue
            if not out:
                out.append(p[:max_chars].rsplit(' ', 1)[0] + ' \u2026')
            break
        return out
    return list(paras)


# Characters that can trail a URL in prose but are not part of it.
_URL_TAIL = '.,;:!?)\'"’”]}>'

# An anchor restored from the source feed. Stored as a placeholder
# token while the paragraph text is cleaned/split, then rendered back
# as a real link. _ANCHOR_TOKENS maps token -> (href, text).
_ANCHOR_TOKENS = {}
_ANCHOR_RE = re.compile(r'\x02(\d+)\x02')


def _store_anchor(href, text):
    """Store a source-feed anchor, return its placeholder token."""
    idx = len(_ANCHOR_TOKENS)
    _ANCHOR_TOKENS[idx] = (href, text)
    return '\x02%d\x02' % idx


def _restore_anchors(escaped):
    """Replace anchor placeholder tokens in escaped HTML with real
    <a> tags (target _blank, rel noopener for web links; plain for
    mailto:/tel:). The link text is escaped on restore."""
    def _rep(m):
        href, text = _ANCHOR_TOKENS.get(int(m.group(1)), ('', ''))
        if not href:
            return ''
        if href.lower().startswith(('mailto:', 'tel:')):
            return ('<a href="%s">%s</a>'
                    % (_html.escape(href, quote=True),
                       _html.escape(text)))
        return ('<a href="%s" target="_blank" rel="noopener">%s</a>'
                % (_html.escape(href, quote=True),
                   _html.escape(text)))
    return _ANCHOR_RE.sub(_rep, escaped)


def auto_link(text):
    """Turn plain-text URLs, @handles and emails in already-escaped
    HTML into clickable links that open in a new window. Bare URLs
    and www. links get target=_blank rel=noopener; @handles link to
    their X/Twitter profile; emails become mailto: links. Trailing
    punctuation is kept outside the link. Text already inside an
    <a> tag is left alone."""
    # Split on existing <a>...</a> so we never link inside one.
    parts = re.split(r'(<a\b[^>]*>.*?</a>)', text, flags=re.I | re.S)
    out = []
    # One pass: emails, full URLs, www. links, bare domains and
    # @handles are all matched by a single regex and replaced by one
    # function, so a link created for one match is never re-scanned
    # by a later step (no nested anchors).
    _BARE_TLDS = ('com|org|net|io|co|ai|fm|tv|me|us|uk|de|fr|gg|to|'
                  'cc|ly|app|dev|xyz|info|biz|online|site|blog|news|'
                  'media|audio|video|edu|gov|mil|int|eu|au|ca|nz|za|'
                  'in|jp|kr|br|mx|nl|se|no|dk|fi|ch|at|be|es|it|pt|'
                  'pl|ru|ua|tr|il|eg|ng|ke|gh|ph|id|vn|th|my|sg|hk|'
                  'tw|cn')
    _LINK_RE = re.compile(
        r'(?<![\w.])[\w.+-]+@[\w-]+\.[\w.]{2,}'  # email
        r'|https?://[^\s<>"\']+'                  # full URL
        r'|www\.[^\s<>"\']+'                       # www. link
        # Bare domain: 2+ char label, dot, known TLD, optional path.
        # Single-letter segments (U.S., e.g., i.e.) never match.
        r'|(?<![\w/@.\-])[A-Za-z0-9][A-Za-z0-9\-]{1,}\.'
        r'(?:' + _BARE_TLDS + r')(?:/[^\s<>"\']*)?'
        r'|(?<![\w/@])@[A-Za-z0-9_]{1,15}\b')     # @handle

    def _link(m):
        token = m.group(0)
        if '@' in token and not token.startswith('@'):
            # Email (has @ but does not start with it).
            return '<a href="mailto:%s">%s</a>' % (token, token)
        if token.startswith('@'):
            handle = token[1:]
            return ('<a href="https://twitter.com/%s" target="_blank" '
                    'rel="noopener">@%s</a>' % (handle, handle))
        # A URL of some shape: strip trailing punctuation.
        url = token
        tail = ''
        while url and url[-1] in _URL_TAIL:
            tail = url[-1] + tail
            url = url[:-1]
        if not url:
            return token
        href = url if url.startswith(('http://', 'https://')) \
            else 'https://' + url
        return ('<a href="%s" target="_blank" rel="noopener">%s</a>%s'
                % (_html.escape(href, quote=True),
                   _html.escape(url), tail))

    for part in parts:
        if part.lower().startswith('<a'):
            out.append(part)
            continue
        part = _LINK_RE.sub(_link, part)
        # Restore any source-feed anchor tokens stashed in this text.
        part = _restore_anchors(part)
        out.append(part)
    return ''.join(out)


def linkify_html(html_text):
    """Auto-link bare URLs, @handles and emails inside an HTML
    fragment, touching only text nodes: tags, attributes and existing
    <a> links are left alone. Web links open in a new window."""
    parts = re.split(r'(<[^>]+>)', html_text)
    out = []
    in_anchor = False
    for part in parts:
        if part.startswith('<'):
            if re.match(r'<a\b', part, re.I):
                in_anchor = True
                # mailto:/tel: links never open in a new window:
                # strip target/rel from them if a previous pass added it.
                if re.search(r'href\s*=\s*["\'](?:mailto|tel):',
                             part, re.I):
                    part = re.sub(r'\s+target\s*=\s*["\'][^"\']*["\']',
                                  '', part, flags=re.I)
                    part = re.sub(r'\s+rel\s*=\s*["\'][^"\']*["\']',
                                  '', part, flags=re.I)
            elif re.match(r'</a\s*>', part, re.I):
                in_anchor = False
            out.append(part)
            continue
        if in_anchor:
            out.append(part)
            continue
        # Text nodes may already carry entities (&#x27;, &amp;):
        # unescape to raw text, then re-escape so nothing double-encodes.
        out.append(auto_link(_html.escape(_html.unescape(part))))
    return ''.join(out)


def paragraphs_to_html(paras):
    """One <p>...</p> per paragraph, HTML-escaped, with bare URLs,
    @handles and emails turned into clickable links that open in a
    new window, and source-feed anchors restored."""
    html_paras = []
    for p in paras:
        esc = _html.escape(p)
        esc = _restore_anchors(esc)
        esc = auto_link(esc)
        html_paras.append('<p>' + esc + '</p>')
    return '\n\n'.join(html_paras)


def plain_teaser(text, max_chars=300):
    """Plain-text teaser: cleaned, boilerplate sentences dropped,
    truncated to max_chars at a word boundary."""
    t = clean_text(text)
    sents = _drop_boilerplate_sentences(split_sentences(t))
    t = ' '.join(sents)
    # A title with internal periods splits the trailer across
    # sentences; cut anything still trailing from its start marker.
    t = _strip_boilerplate_tail(t)
    return truncate_chars(t, max_chars)


def parse_date(raw):
    """Parse an RSS (RFC 2822) or Atom (ISO 8601) date to ISO string."""
    if not raw:
        return None
    raw = raw.strip()
    dt = None
    try:
        dt = parsedate_to_datetime(raw)
    except (ValueError, TypeError):
        dt = None
    if dt is None:
        try:
            dt = datetime.fromisoformat(raw.replace('Z', '+00:00'))
        except ValueError:
            return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    dt = dt.astimezone(timezone.utc)
    # Future-date clamp (Jan 1, 2027): event-dated feed items (e.g. a
    # Feb 9 virtual event) must never top Latest Articles. Any parsed
    # date in the future clamps to now.
    now = datetime.now(timezone.utc)
    if dt > now:
        dt = now
    return dt.isoformat()


def _is_image_url(url):
    path = urlparse(url).path.lower()
    return path.endswith((".jpg", ".jpeg", ".png", ".gif", ".webp", ".avif"))


def extract_feed_image(elem, content_html, link):
    """The feed entry's own image URL, or None.

    Priority: Atom <link rel="enclosure" type="image/*"> / RSS
    <enclosure type="image/*">, media:content (medium="image" or
    type="image/*"), media:thumbnail, then the first <img> in the
    entry's content HTML. Relative URLs are resolved against the
    article link. Used ONLY as a last-resort fallback in the image
    hook (Dec 6, 2026) — a cleared Commons/NASA match always wins.
    """
    for child in elem:
        if local(child.tag) == "link" \
                and child.get("rel") == "enclosure" \
                and (child.get("type") or "").lower().startswith("image/"):
            return child.get("href", "").strip()
    for child in elem:
        if local(child.tag) == "enclosure":
            url = (child.get("url") or "").strip()
            typ = (child.get("type") or "").lower()
            if url and (typ.startswith("image/") or _is_image_url(url)):
                return url
    for child in elem:
        if local(child.tag) == "content":
            url = (child.get("url") or "").strip()
            medium = (child.get("medium") or "").lower()
            typ = (child.get("type") or "").lower()
            if url and (medium == "image" or typ.startswith("image/")
                        or _is_image_url(url)):
                return url
    for child in elem:
        if local(child.tag) == "thumbnail":
            url = (child.get("url") or "").strip()
            if url:
                return url
    if content_html:
        m = re.search(r'<img\b[^>]*\bsrc\s*=\s*["\']([^"\']+)["\']',
                      content_html, re.I)
        if m:
            src = m.group(1).strip()
            low = src.lower()
            if src and not low.startswith("data:") and not any(
                    b in low for b in ("1x1", "tracking-pixel", "beacon",
                                      "spacer.gif")):
                return urljoin(link, src) if link else src
    return None


def apod_public_domain(item):
    """APOD filter (Dec 7, 2026), now the general image-rights filter.

    Keep only items whose image rights/credits name a cleared holder
    (NASA/ESA/ESO/NRAO/NOIRLab agency imagery, US government work,
    public domain, or a Creative Commons licence). Any credit naming
    a private holder — or an unclear credit — drops the item. When in
    doubt, drop it. See image_rights_clear.
    """
    return image_rights_clear(item)


# Image-rights allowlist (Dec 7, 2026): a credit naming one of these
# is cleared for our use — agency imagery (NASA/ESA/ESO/NRAO/NOIRLab),
# US government work (public domain by law), public domain, or a
# Creative Commons licence. Anything else names a private holder and
# is questionable. The list is deliberately narrow: when in doubt, the
# item is dropped, never published.
CLEARED_RIGHTS_TOKENS = (
    'nasa', 'esa', 'eso', 'nrao', 'noirlab', 'noaa', 'usgs',
    'national park service', 'cdc', 'department of energy',
    'national nanotechnology initiative', 'public domain',
    'u.s. government', 'us government', 'cc-by', 'cc by', 'cc0',
    'creative commons',
)

# Feeds whose items can carry agency imagery that may be privately
# held (photo-heavy / APOD-like feeds). The filter applies to all of
# these, not just APOD.
AGENCY_IMAGE_PUBLISHERS = {
    'nasa', 'european space agency', 'esa',
    'european southern observatory', 'eso',
    'national radio astronomy observatory', 'nrao',
    'nsf noirlab', 'noirlab',
}
AGENCY_IMAGE_HOSTS = {
    'nasa.gov', 'science.nasa.gov',
    'blogs.esa.int', 'eso.org',
    'public.nrao.edu', 'noirlab.edu',
}


def is_agency_image_feed(feed):
    """True for feeds whose items can carry agency imagery that may be
    privately held: NASA, ESA, ESO, NRAO, NOIRLab, and APOD."""
    pub = (feed.get('publisher') or '').strip().lower()
    if pub in AGENCY_IMAGE_PUBLISHERS:
        return True
    rss = (feed.get('rss') or '').lower()
    if 'apod' in rss:
        return True
    try:
        host = urlparse(rss).netloc.lower()
    except ValueError:
        return False
    if host.startswith('www.'):
        host = host[4:]
    return host in AGENCY_IMAGE_HOSTS


def _rights_cleared(text):
    """True if a rights/credit string names a cleared holder (or names
    nothing at all — no rights stated means nothing to object to)."""
    t = (text or '').lower()
    if not t.strip():
        return True
    return any(tok in t for tok in CLEARED_RIGHTS_TOKENS)


def extract_image_credits(item):
    """Image credit strings for one feed item, from two sources.

    1. The RSS rights field (apod:copyright / apod:credit, and any
       <copyright>/<credit> element) — the APOD feed carries these.
    2. Credit labels inside the item's content/description HTML. The
       general NASA feeds carry NO per-item rights element (verified
       Dec 7, 2026: every item's rights field is empty), so the rights
       check alone catches nothing there — the credit lives in the
       content: the APOD meta table ("Credit & Copyright" <th> with
       the name in the following <td>) and "Credit: <name>" hero and
       caption labels on NASA news items. Prose that merely uses the
       word "credit" (e.g. "credit the Homestead Act ...") has no
       label and is never matched.
    """
    credits = []
    rights = (item.get('rights') or '').strip()
    if rights:
        credits.append(rights)
    blob = (item.get('content') or '') + '\n' + (item.get('desc') or '')
    if not blob.strip():
        return [c for c in credits if c.strip()]
    # NASA WordPress image credits: <div class="hds-credits">...</div>
    # inside <figcaption>. This is the precise source — the div holds
    # exactly the credit, e.g. "Credit: NASA" or "CSA/Joshua Kutryk".
    # (Experiment images in a NASA article are credited to the
    # institution/company that provided them — Lockheed Martin,
    # Encapsulate Inc., a university — and those ARE image credits,
    # not experiment descriptions. They are caught here, as intended.)
    # The class token must be exactly hds-credits: the page also has
    # a "credits-and-details" block whose nested share button would
    # otherwise be misread as a credit ("Share").
    for m in re.finditer(
            r'<div[^>]*class="[^"]*\bhds-credits\b[^"]*"[^>]*>(.*?)</div>',
            blob, re.I | re.S):
        credits.append(strip_html(m.group(1)))
    # APOD meta table: "Credit & Copyright" <th>, name in the <td>.
    # The ampersand arrives HTML-encoded (&#038;), so allow any short
    # run of non-tag text between "Credit" and "Copyright".
    m = re.search(
        r'credit[^<]{0,20}copyright[^<]*</th>\s*<td[^>]*>(.*?)</td>',
        blob, re.I | re.S)
    if m:
        credits.append(strip_html(m.group(1)))
    # "Credit: <name>" / "Image Credit: <name>" labels, plain text.
    # (Fallback for feeds that don't use the divs above.) Capture stops
    # at a sentence end, comma, or newline, and at 40 characters, so a
    # following paragraph cannot smuggle an allowlist token into a
    # private credit.
    plain = strip_html(blob)
    for m in re.finditer(
            r'(?:image|photo|video)?\s*credits?\s*:\s*([A-Za-z][^\n.;,]{0,40})',
            plain, re.I):
        credits.append(m.group(1).strip())
    # Exact-duplicate credits (same credit read twice) add nothing.
    seen = set()
    out = []
    for c in credits:
        c = c.strip()
        if c and c.lower() not in seen:
            seen.add(c.lower())
            out.append(c)
    return out


def image_rights_clear(item):
    """Image-rights filter (Dec 7, 2026): keep only items whose image
    rights/credits name a cleared holder. Any credit naming a private
    holder — or an unclear credit — drops the item. When in doubt,
    drop it. An item with no credit signal at all is kept (nothing to
    object to); the filter only acts on credits it can read.
    """
    for credit in extract_image_credits(item):
        if not _rights_cleared(credit):
            return False
    return True


def parse_feed_xml(data):
    """Parse RSS / Atom / RDF XML bytes into a list of item dicts."""
    try:
        root = ET.fromstring(data)
    except ET.ParseError:
        return []
    items = []
    tag = local(root.tag)
    entries = []
    if tag == 'rss':
        channel = find_child(root, 'channel')
        entries = find_children(channel, 'item') if channel is not None else []
    elif tag == 'rdf':
        # RSS 1.0 / RDF: items are direct children of the root, NOT
        # inside <channel> (which only holds the feed's own metadata).
        entries = find_children(root, 'item')
    elif tag == 'feed':
        entries = find_children(root, 'entry')
    for e in entries:
        if tag == 'feed':
            title = strip_html((find_child(e, 'title').text or '')
                               if find_child(e, 'title') is not None else '')
            link = ''
            for l in find_children(e, 'link'):
                if l.get('rel', 'alternate') == 'alternate':
                    link = l.get('href', '')
                    break
            if not link:
                l0 = find_child(e, 'link')
                link = l0.get('href', '') if l0 is not None else ''
            date_el = find_child(e, 'published')
            if date_el is None:
                date_el = find_child(e, 'updated')
            date = parse_date(date_el.text if date_el is not None else None)
            content_el = find_child(e, 'content')
            content = content_el.text or '' if content_el is not None else ''
            sum_el = find_child(e, 'summary')
            desc = sum_el.text or '' if sum_el is not None else ''
            rights = ''
        else:
            title = strip_html((find_child(e, 'title').text or '')
                               if find_child(e, 'title') is not None else '')
            link_el = find_child(e, 'link')
            link = (link_el.text or '').strip() if link_el is not None else ''
            if not link:
                # guid fallback (Dec 8, 2026): some feeds (e.g. ACube
                # Systems) carry no <link> but a URL <guid>. Use it as
                # the link only when it is a URL and not marked
                # isPermaLink="false". A bare-UUID guid (e.g. WEAPONIZED)
                # is not a link and stays unusable.
                guid_el = find_child(e, 'guid')
                if guid_el is not None:
                    _g = (guid_el.text or '').strip()
                    if _g.startswith(('http://', 'https://')) and \
                            guid_el.get('isPermaLink', 'true').lower() != 'false':
                        link = _g
            date_el = find_child(e, 'pubDate')
            if date_el is None:
                date_el = find_child(e, 'date')
            date = parse_date(date_el.text if date_el is not None else None)
            content = ''
            for c in e:
                if local(c.tag) == 'encoded':
                    content = c.text or ''
                    break
            desc_el = find_child(e, 'description')
            desc = desc_el.text or '' if desc_el is not None else ''
            # Rights holder (Dec 7, 2026): the APOD feed carries
            # apod:copyright / apod:credit; the fetcher filters on it.
            rights = ''
            for _rname in ('copyright', 'credit'):
                _rel = find_child(e, _rname)
                if _rel is not None and _rel.text:
                    rights = (rights + ' ' + strip_html(_rel.text)).strip()
        items.append({'title': title, 'link': link, 'date': date,
                      'content': content, 'desc': desc,
                      'rights': rights,
                      'feed_image': extract_feed_image(e, content, link)})
    return items


def is_feed_url(link):
    """True if an item link is itself a feed URL (not an article page).

    Google News article redirects live under /rss/articles/ — those ARE
    article links, not feed URLs, so they are allowed.
    """
    try:
        p = urlparse(link)
    except ValueError:
        return True
    path = (p.path or '').rstrip('/').lower()
    if '/rss/articles/' in path:
        return False
    if path.endswith(('.rss', '.xml', '.atom')):
        return True
    if path == '/feed' or path.endswith('/feed'):
        return True
    if path == '/rss' or path == '/feeds':
        return True
    return False


def sanitize_html(raw, keep_images):
    """Strip dangerous markup from FULL TEXT feed HTML.

    Removes script/style/iframe/object/embed/form/noscript blocks,
    event-handler attributes, javascript: links, and (unless the
    feed's licence covers images) <img> tags. Keeps ordinary
    article markup (p, a, strong, em, lists, headings, blockquote).
    """
    if not raw:
        return ''
    s = raw
    for tag in ('script', 'style', 'iframe', 'object', 'embed', 'form',
                'noscript', 'svg', 'canvas', 'video', 'audio'):
        s = re.sub(r'<%s\b[^>]*>.*?</%s\s*>' % (tag, tag), ' ', s,
                   flags=re.I | re.S)
        s = re.sub(r'<%s\b[^>]*/?>' % tag, ' ', s, flags=re.I)
    # event handlers and javascript: links
    s = re.sub(r'\son\w+\s*=\s*("[^"]*"|\'[^\']*\'|[^\s>]+)', ' ', s, flags=re.I)
    s = re.sub(r'href\s*=\s*["\']\s*javascript:[^"\']*["\']', 'href="#"', s,
               flags=re.I)
    if not keep_images:
        s = re.sub(r'<img\b[^>]*>', ' ', s, flags=re.I)
    # Dedent tag lines: feed HTML (notably NOAA Drupal field markup)
    # arrives indented, and a tag line indented 4+ spaces in a .md file
    # is read by Goldmark as a code block, so the literal tags render as
    # visible text on the page. Strip leading whitespace from lines
    # that open a tag; text lines are left alone.
    s = '\n'.join(line.lstrip() if line.lstrip().startswith('<') else line
                   for line in s.split('\n'))
    return s.strip()


def item_body_and_teaser(item, feed):
    """Content for one syndicated page, per its clearance class.

    Returns (body_html, teaser_text). The body is the full page content
    (byline + article text + source link). The teaser is plain text
    for the /topics/ listing.
    """
    cls = feed['class']
    publisher = feed['publisher']
    site = site_link(feed['rss'])
    original = item['link']
    date_iso = item['date']
    date_str = ''
    if date_iso:
        try:
            dt = datetime.fromisoformat(date_iso)
            date_str = dt.strftime('%B %-d, %Y')
        except ValueError:
            date_str = ''
    keep_images = any(p.lower() in publisher.lower()
                      for p in IMAGE_OK_PUBLISHERS)
    full_html = item.get('content') or ''
    desc_html = item.get('desc') or ''
    if cls == 'FULL TEXT':
        body_text = sanitize_html(full_html or desc_html, keep_images)
        if not strip_html(body_text):
            desc_paras, promo_paras = html_to_paragraphs(desc_html or full_html)
            body_text = paragraphs_to_html(desc_paras + promo_paras)
        teaser = plain_teaser(strip_html(body_text))
        read_line = (f'Read the original at '
                     f'<a href="{_html.escape(original)}">{_html.escape(publisher)}</a>.')
    elif cls == 'ABSTRACT + LINK':
        desc_paras, promo_paras = html_to_paragraphs(desc_html or full_html)
        desc_trunc = truncate_paragraphs(desc_paras, max_chars=2000)
        body_text = paragraphs_to_html(desc_trunc + promo_paras)
        teaser = plain_teaser(' '.join(desc_trunc))
        read_line = (f'This is the abstract only. Read the full paper at '
                     f'<a href="{_html.escape(original)}">{_html.escape(publisher)}</a>.')
    else:  # EXCERPT + LINK — short excerpt only, never full text.
        desc_paras, promo_paras = html_to_paragraphs(desc_html or full_html)
        desc_trunc = truncate_paragraphs(desc_paras, max_words=200)
        body_text = paragraphs_to_html(desc_trunc + promo_paras)
        teaser = plain_teaser(' '.join(desc_trunc))
        read_line = (f'Read the full story at '
                     f'<a href="{_html.escape(original)}">{_html.escape(publisher)}</a>.')
    byline = (f'<p class="synd-byline">From '
              f'<a href="{_html.escape(site)}">{_html.escape(publisher)}</a>'
              + (f' &middot; {date_str}' if date_str else '')
              + f' &middot; via {_html.escape(feed["name"])}</p>')
    source = (f'<p class="synd-source">Originally published by '
              f'<a href="{_html.escape(site)}">{_html.escape(publisher)}</a>. '
              f'{read_line}</p>')
    return byline + '\n\n' + body_text + '\n\n' + source, teaser


TRACKING_PARAMS = {'tid', 'ref', 'c', 'mkt', 'aid', 'fbclid', 'gclid',
                   'mc_cid', 'mc_eid', 'vero_id', '_ga'}


def canonical_link(link):
    """Canonical URL for dedup: unwrap Bing apiclick to its destination,
    strip tracking parameters, normalise case/host/trailing slash.

    Bing News apiclick links carry a rotating tid= token, so the same
    story arrives under a different URL on every fetch. The destination
    sits in the url= parameter — that is the real article link. Other
    aggregators rotate utm_*/ref/tid-style tokens the same way. Two
    links that differ only in tracking tokens canonicalise to one, so
    the same story keeps one slug and one file.
    """
    if not link:
        return ''
    try:
        p = urlparse(link.strip())
    except ValueError:
        return link.strip()
    if 'bing.com' in (p.netloc or '').lower() and p.path.endswith('/apiclick.aspx'):
        dest = parse_qs(p.query).get('url', [None])[0]
        if dest:
            return canonical_link(dest)
    qs = parse_qs(p.query, keep_blank_values=True)
    qs = {k: v for k, v in qs.items()
          if k not in TRACKING_PARAMS and not k.lower().startswith('utm_')}
    netloc = (p.netloc or '').lower()
    if netloc.startswith('www.'):
        netloc = netloc[4:]
    path = p.path.rstrip('/') or '/'
    query = urlencode(sorted(qs.items()), doseq=True)
    return urlunparse((p.scheme.lower(), netloc, path, '', query, ''))


def slugify(title, link):
    """Stable, readable slug: title words + short hash of the article URL.
    The hash uses the raw link, matching the slugs of the 760 article
    pages already on disk (and the JS derivation in static/js/articles.js)."""
    base = re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')
    base = re.sub(r'-+', '-', base)[:60].strip('-')
    if not base:
        base = 'story'
    h = hashlib.md5(link.encode('utf-8')).hexdigest()[:8]
    return f'{base}-{h}'


def norm_title(title):
    """Normalised title for dedup: lowercase, curly quotes straightened,
    and a trailing ' - <publisher>' / ' | <publisher>' / ' — <publisher>'
    suffix stripped. Aggregators append the original publisher's name to
    the headline ('... - Science News', '... | The Hill', '... — Grist'),
    so the same story arrives with and without it; the suffix is only
    stripped when it has no digits and at most 3 words, so 'Story - Part 2'
    style endings are left alone. The strip must run before punctuation is
    dropped — the separators it looks for are punctuation."""
    t = (title or '').lower()
    t = (t.replace('\u2018', "'").replace('\u2019', "'")
          .replace('\u201c', '"').replace('\u201d', '"'))
    m = re.search(r'\s+[-|–—]\s+([a-z][a-z &]{0,29})$', t)
    if m and m.group(1).count(' ') <= 2:
        t = t[:m.start()]
    return re.sub(r'[^a-z0-9]+', ' ', t).strip()


def fetch_url(url):
    """Fetch with retries: descriptive UA, then browser headers on
    403/406/415, https fallback for http URLs, gzip, backoff."""
    last_exc = None
    candidates = [url]
    if url.startswith('http://'):
        candidates.append('https://' + url[len('http://'):])
    for candidate in candidates:
        for attempt, headers in enumerate((FEED_HEADERS, BROWSER_HEADERS,
                                           BROWSER_HEADERS)):
            try:
                req = urllib.request.Request(candidate, headers=headers)
                with urllib.request.urlopen(req,
                                           timeout=FETCH_TIMEOUT) as resp:
                    ctype = resp.headers.get('Content-Type', '')
                    # Total deadline, not just per-socket timeout: a
                    # trickling feed otherwise hangs the whole batch
                    # (Dec 22, 2026: one feed dripped for ~50 minutes).
                    deadline = time.time() + FETCH_TIMEOUT + 10
                    chunks, total = [], 0
                    while total < 2_000_000:
                        if time.time() > deadline:
                            raise TimeoutError(
                                'feed read exceeded total deadline')
                        chunk = resp.read(min(65536, 2_000_000 - total))
                        if not chunk:
                            break
                        chunks.append(chunk)
                        total += len(chunk)
                    raw = b''.join(chunks)
                if raw[:2] == b'\x1f\x8b':  # gzip magic bytes
                    raw = gzip.decompress(raw)
                # A feed URL that returns an HTML page is not a feed.
                if 'text/html' in ctype and b'<html' in raw[:2000].lower():
                    raise ValueError('returned an HTML page, not a feed')
                return raw
            except urllib.error.HTTPError as exc:
                last_exc = exc
                if exc.code not in (403, 406, 415) or attempt == 2:
                    break
            except Exception as exc:  # timeouts, disconnects, bad XML
                # No retry: retrying a timed-out/trickling feed three
                # times stacked ~100s per dead feed and stretched the
                # batch tail for hours (Dec 22, 2026). Header retries
                # above still handle 403/406/415.
                last_exc = exc
                break
            time.sleep(2 * (attempt + 1))
    raise last_exc


def existing_pages():
    """Map of slug -> {feed, title, link} for pages already in
    content/syndicated/. Titles and links seed the dedup sets in main()
    so a story already on disk is never written twice — within a run,
    across runs, or across feeds carrying the same story."""
    pages = {}
    if not os.path.isdir(OUT_DIR):
        return pages
    for fn in os.listdir(OUT_DIR):
        if not fn.endswith('.md'):
            continue
        slug = fn[:-3]
        entry = {'feed': '', 'title': '', 'link': ''}
        try:
            text = open(os.path.join(OUT_DIR, fn), encoding='utf-8').read()
        except OSError:
            pages[slug] = entry
            continue
        m = re.search(r'^---\n(.*?)\n---', text, re.S)
        if m:
            for line in m.group(1).splitlines():
                if ':' not in line:
                    continue
                k, _, v = line.partition(':')
                k = k.strip()
                # Front matter stores the article link as original_url.
                if k == 'original_url':
                    k = 'link'
                if k in entry:
                    entry[k] = v.strip().strip('"')
        pages[slug] = entry
    return pages


def fm_escape(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


# Keys the fetcher owns and rewrites on every fetch. Every other
# front-matter field on an existing page is preserved verbatim (see
# merge_front_matter). The backfill adds image fields to these pages,
# and a fetch rewrite must never wipe them.
FETCHER_FM_KEYS = {'title', 'date', 'publisher', 'feed', 'topic', 'class',
                   'original_url', 'site', 'teaser', 'draft'}


def read_front_matter(path):
    """Ordered [(key, raw_value)] pairs from a page's front matter.

    Values are returned verbatim — never unquoted or re-escaped — so
    they round-trip byte-for-byte (some credit values carry invisible
    characters). Blank lines inside the block are skipped.
    """
    try:
        text = open(path, encoding='utf-8').read()
    except OSError:
        return []
    m = re.search(r'^---\n(.*?)\n---', text, re.S)
    if not m:
        return []
    fields = []
    for line in m.group(1).splitlines():
        if not line.strip() or ':' not in line:
            continue
        k, _, v = line.partition(':')
        fields.append((k.strip(), v.strip()))
    return fields


def merge_front_matter(path, fm):
    """Merge an existing page's front matter into the fetcher's fresh fm.

    Dec 5, 2026 (El Niño): the fetcher rewrote pages wholesale, and a
    rewrite dropped the image: / image_credit: fields the backfill had
    added — they had to be restored by hand. Now, when the fetcher
    writes a file that already exists, every front-matter field it
    does not own is kept verbatim, in its original order, appended
    after the fetcher's own fields. New pages (no existing file) and
    pages with no extra fields come back unchanged.
    """
    if not os.path.exists(path):
        return fm
    extras = [(k, v) for k, v in read_front_matter(path)
              if k not in FETCHER_FM_KEYS]
    if not extras:
        return fm
    # fm is ['---', <fetcher fields...>, 'draft: false', '---', ''].
    extra_lines = [f'{k}: {v}' for k, v in extras]
    return fm[:-2] + extra_lines + fm[-2:]


_FETCH_IMAGES_MOD = None
_FETCH_IMAGES_TRIED = False


def _load_fetch_images():
    """Load tools/fetch-images.py once, or None if unavailable.

    The file is named fetch-images.py (hyphen), so it cannot be
    imported by name — it is loaded by path with importlib instead.
    No restructure of fetch-images.py is needed: its argparse lives
    under `if __name__ == '__main__'`, so loading it runs no CLI code.
    Dec 17, 2026 fix: the workflow has no Pillow install step and no
    media-repo push step/secret, so the hook failed on every article
    in Actions and new pages published imageless. fetch-images.py is
    now Pillow-optional (stdlib store) and the aggregator stages
    images under content/syndicated/images/ — the one path the
    existing workflow already commits — served by Hugo at
    /syndicated/images/<slug>/<file>. No workflow edit needed.
    """
    global _FETCH_IMAGES_MOD, _FETCH_IMAGES_TRIED
    if _FETCH_IMAGES_TRIED:
        return _FETCH_IMAGES_MOD
    _FETCH_IMAGES_TRIED = True
    try:
        import importlib.util
        os.environ.setdefault('CTP_IMAGE_STORE_DIR',
                              os.path.join(REPO_ROOT, 'content', 'syndicated'))
        os.environ.setdefault('CTP_IMAGE_MAX_QUERIES', '3')
        os.environ.setdefault('CTP_IMAGE_SLEEP', '0.15')
        os.environ.setdefault('CTP_IMAGE_PAGES_BASE',
                              'https://ctp-magazine.github.io/syndicated')
        tools_dir = os.path.dirname(os.path.abspath(__file__))
        path = os.path.join(tools_dir, 'fetch-images.py')
        spec = importlib.util.spec_from_file_location('fetch_images', path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _FETCH_IMAGES_MOD = mod
    except Exception as exc:  # noqa: BLE001 - ImportError (no Pillow) or load error
        print(f'image hook unavailable (fetch-images load failed: {exc})')
    return _FETCH_IMAGES_MOD


def _attach_image(slug, title, link, topic, path, stats, results, log_entries,
                  feed_image=None):
    """Best-effort image attach for one newly written article.

    Calls fetch-images.py's find_image_for_article (Public domain / CC0
    only; NASA own-images as fallback for space topics; the feed
    entry's own image only as a last resort when the cleared search
    finds nothing — Dec 6, 2026), writes the image fields into the
    article's front matter, and records the outcome in stats / results /
    log_entries. Never raises — every failure path records and returns,
    so an image failure can never fail the fetch itself.
    """
    if stats['attempts'] >= IMAGE_CAP:
        stats['skipped_by_cap'] += 1
        results.append({'slug': slug, 'status': 'skipped_by_cap'})
        # Dec 6, 2026: cap-skips are logged like any other outcome, so
        # they are retryable and auditable instead of invisible.
        return  # cap-skip stays in fetch-report only; logging 1895
                # skips bloated image-log and caused rebase conflicts
    stats['attempts'] += 1
    mod = _load_fetch_images()
    if mod is None:
        stats['failed'] += 1
        results.append({'slug': slug, 'status': 'failed',
                        'error': 'fetch_images unavailable'})
        return
    try:
        entry = mod.find_image_for_article(title, link, topic, slug,
                                           feed_image=feed_image)
    except Exception as exc:  # noqa: BLE001 - image hook is best-effort
        stats['failed'] += 1
        results.append({'slug': slug, 'status': 'failed',
                        'error': str(exc)[:160]})
        return
    status = entry.get('status')
    # Dec 18, 2026 permanent guard: in GitHub Actions without a
    # media-repo push token, staged image files die with the runner,
    # so writing the media URL into front matter creates a 404.
    # Queue instead: article stays imageless-but-queued in the log,
    # and the Muse image-pipeline cron (local, pushes media first,
    # verifies 200) attaches it. Never a broken image URL.
    if status == 'ok' and os.environ.get('GITHUB_ACTIONS') == 'true' \
            and not os.environ.get('CTP_MEDIA_PUSH_TOKEN'):
        entry = dict(entry)
        entry['status'] = 'queued_media_push'
        stats.setdefault('queued', 0)
        stats['queued'] += 1
        log_entries.append(entry)
        results.append({'slug': slug, 'status': 'queued_media_push',
                        'source': entry.get('source')})
        return
    if status == 'ok':
        try:
            mod.update_front_matter(path, entry['pages_url'],
                                    entry['credit_parts'])
        except Exception as exc:  # noqa: BLE001
            stats['failed'] += 1
            results.append({'slug': slug, 'status': 'failed',
                            'error': f'front matter: {exc}'[:160]})
            return
        stats['attached'] += 1
    elif status == 'no_match':
        stats['no_match'] += 1
        # Relevance gate (Dec 6, 2026): the picker found a candidate but
        # it did not share a distinctive word or phrase with the
        # article — counted separately so the report shows it.
        if entry.get('no_match_reason') == 'weak_match':
            stats['rejected_weak_match'] += 1
    else:  # download_failed or anything else
        stats['failed'] += 1
    log_entries.append(entry)
    res = {'slug': slug, 'status': status}
    if entry.get('source'):
        res['source'] = entry['source']
    if entry.get('fallback'):
        res['fallback'] = entry['fallback']
    if entry.get('no_match_reason'):
        res['reason'] = entry['no_match_reason']
    if entry.get('relevance'):
        res['relevance'] = entry['relevance']
    results.append(res)


def _retry_eligible(slug, had_image, image_log):
    """True if an imageless page deserves one fresh image attempt.

    Dec 6, 2026: a rewrite of a page with no image field gets one
    attempt — unless the log already records no_match / download_failed
    for the slug (the Dec 5 unmatchable set is never re-run). A page
    logged skipped_by_cap IS eligible: the skip said nothing about the
    article, only that the run was out of attempts.
    """
    if had_image:
        return False
    # Dec 17, 2026: a logged failure retries (the og/topic fallbacks
    # did not exist when most failures were logged); only 3+ failed
    # attempts leave the rotation, so a broken fetcher self-heals on
    # the next run instead of stranding articles imageless forever.
    prev = image_log.get(slug, {})
    if prev.get('status') in ('no_match', 'download_failed'):
        return int(prev.get('attempts', 0)) < 3
    return True


def main():
    feeds = parse_feed_list()
    print(f'{len(feeds)} feeds in the cleared list')
    # Process most-permissive class first so dedup keeps the fullest
    # version of a story that appears in more than one feed.
    feeds_sorted = sorted(feeds, key=lambda f: CLASS_RANK[f['class']])
    ok = 0
    failed = []
    succeeded_feeds = set()
    # Dedup seeds from disk (Dec 5, 2026): the old code only deduped
    # titles within a single run, so a story whose aggregator link
    # rotates its tracking token came back as a new file every run.
    # Seed both sets from every page already published, so a story on
    # disk is never written twice — same title, same canonical link,
    # across runs and across feeds.
    # NOTE: the link seed is a map canonical-link -> set of titles, and
    # a link only blocks when the title matches too. Some feeds reuse
    # one landing-page URL for different daily stories (EarthSky sun
    # news: a new update every day, same URL) — a bare link match would
    # silently stop those updates. The title seed is the primary guard;
    # the link map exists so a retitled re-arrival of the same story
    # still resolves to the same slug.
    seen_titles = set()
    seen_links = {}
    for _slug, _info in existing_pages().items():
        if _info.get('title'):
            seen_titles.add(norm_title(_info['title']))
        if _info.get('link'):
            _canon = canonical_link(_info['link'])
            if _canon:
                seen_links.setdefault(_canon, set()).add(
                    norm_title(_info['title']))
    print(f'{len(seen_titles)} titles, {len(seen_links)} links already on disk')
    current_slugs = set()
    written = 0
    # Image hook state (Dec 5, 2026): new articles get a public-domain
    # image attached at publish time. Best-effort; see _attach_image.
    image_stats = {'attempts': 0, 'attached': 0, 'no_match': 0,
                   'failed': 0, 'skipped_by_cap': 0,
                   'rejected_weak_match': 0}
    image_results = []
    image_log_entries = []
    # Image-retry log (Dec 6, 2026): pages rewritten without an image
    # get one fresh attempt — unless the log already says no_match /
    # download_failed. Loaded once; a failure to load just means every
    # imageless rewrite is attempted (best-effort, never fatal).
    image_log = {}
    try:
        _log_path = os.path.join(REPO_ROOT, 'tools', 'image-log.json')
        if os.path.exists(_log_path):
            with open(_log_path, encoding='utf-8') as _fh:
                image_log = json.load(_fh)
    except Exception as exc:  # noqa: BLE001
        print(f'image-log load skipped: {exc}')
    os.makedirs(OUT_DIR, exist_ok=True)
    for i, f in enumerate(feeds_sorted, 1):
        try:
            data = fetch_url(f['rss'])
            items = parse_feed_xml(data)
            if is_agency_image_feed(f):
                # Image-rights filter (Dec 7, 2026): agency feeds can
                # carry privately-held imagery (APOD items arrive via
                # the general NASA feeds too, with the credit inside
                # the content, not in a rights element). Keep only
                # items whose image credits name a cleared holder;
                # privately-held or unclear images are dropped, never
                # ingested blindly.
                _before = len(items)
                items = [it for it in items if image_rights_clear(it)]
                print(f"Image-rights filter ({f['name']}): kept "
                      f"{len(items)} of {_before} items "
                      f"(cleared credits only)")
            if not items:
                raise ValueError('no items parsed')
            kept = 0
            for it in items:
                if kept >= MAX_ITEMS:
                    break
                if not it['title'] or not it['link']:
                    continue
                if is_feed_url(it['link']):
                    continue
                key = norm_title(it['title'])
                if not key or key in seen_titles:
                    continue
                canon = canonical_link(it['link'])
                # Same canonical link AND same normalized title: the same
                # story arriving again (rotated tracking token, another
                # feed). Link alone never blocks — see the seed note above
                # (EarthSky daily updates share one landing-page URL).
                if canon and canon in seen_links and key in seen_links[canon]:
                    continue
                seen_titles.add(key)
                if canon:
                    seen_links.setdefault(canon, set()).add(key)
                slug = slugify(it['title'], it['link'])
                body, teaser = item_body_and_teaser(it, f)
                date_iso = it['date'] or datetime.now(timezone.utc).isoformat()
                fm = [
                    '---',
                    f'title: {fm_escape(it["title"])}',
                    f'date: {date_iso}',
                    f'publisher: {fm_escape(f["publisher"])}',
                    f'feed: {fm_escape(f["name"])}',
                    f'topic: {f["group"]}',
                    f'class: {fm_escape(f["class"])}',
                    f'original_url: {fm_escape(it["link"])}',
                    f'site: {fm_escape(site_link(f["rss"]))}',
                    f'teaser: {fm_escape(teaser)}',
                    'draft: false',
                    '---',
                    '',
                ]
                path = os.path.join(OUT_DIR, slug + '.md')
                is_new = not os.path.exists(path)
                had_image = False
                if not is_new:
                    had_image = any(k == 'image'
                                    for k, v in read_front_matter(path))
                # Preserve front matter the fetcher does not own (image
                # fields from the backfill, etc.) when rewriting an
                # existing page — see merge_front_matter.
                fm = merge_front_matter(path, fm)
                with open(path, 'w', encoding='utf-8') as fh:
                    fh.write('\n'.join(fm) + body + '\n')
                current_slugs.add(slug)
                kept += 1
                # New pages get an image attempt at publish time.
                # Rewrites of imageless pages get ONE fresh attempt too
                # (Dec 6, 2026) — unless the log already records
                # no_match / download_failed for the slug. The feed
                # entry's own image rides along as a last-resort
                # fallback inside find_image_for_article; a cleared
                # match always wins.
                if _retry_eligible(slug, had_image, image_log):
                    feed_image = None
                    if it.get('feed_image'):
                        feed_image = {'url': it['feed_image'],
                                      'source_url': it['link'],
                                      'source_label': f['publisher']}
                    _attach_image(slug, it['title'], it['link'],
                                  f['group'], path, image_stats,
                                  image_results, image_log_entries,
                                  feed_image=feed_image)
            if kept == 0:
                raise ValueError('no usable items')
            succeeded_feeds.add(f['name'])
            ok += 1
        except Exception as e:
            failed.append({'name': f['name'], 'url': f['rss'],
                           'error': str(e)[:160]})
        if (i % 20) == 0:
            print(f'  ... {i}/{len(feeds_sorted)} ({ok} ok, '
                  f'{len(failed)} failed)')
        time.sleep(POLITE_SLEEP)

    # Archive policy (Dec 5, 2026): once a page is published it STAYS.
    # Feeds only list their latest items, so deleting every page whose
    # item rolled off the feed wiped 208 live articles on Dec 5. The
    # fetcher adds and updates pages; it never deletes them. (The one
    # orphan cleanup for the Dec 4 renumbering already happened.)
    removed = 0
    written = len(current_slugs)

    report = {
        'generated_at': datetime.now(timezone.utc).isoformat(),
        'feeds_total': len(feeds),
        'feeds_succeeded': ok,
        'feeds_failed': len(failed),
        'pages_written': written,
        'pages_removed_stale': removed,
        'images_attached': image_stats['attached'],
        'images_no_match': image_stats['no_match'],
        'images_rejected_weak_match': image_stats['rejected_weak_match'],
        'images_failed': image_stats['failed'],
        'images_skipped_by_cap': image_stats['skipped_by_cap'],
        'image_results': image_results,
        'failed': failed,
    }
    os.makedirs(os.path.dirname(REPORT), exist_ok=True)
    with open(REPORT, 'w', encoding='utf-8') as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1)
    # Merge this run's image outcomes into tools/image-log.json, the
    # backfill tool's per-image record. Best-effort: the file is only
    # committed if the workflow stages it (see
    # tools/fetch-images-workflow-step.md); a failure here never fails
    # the fetch.
    if image_log_entries:
        try:
            log_path = os.path.join(REPO_ROOT, 'tools', 'image-log.json')
            log = {}
            if os.path.exists(log_path):
                with open(log_path, encoding='utf-8') as fh:
                    log = json.load(fh)
            for entry in image_log_entries:
                # A cap-skip must never overwrite a previous 'ok':
                # the skip said nothing about the article, and the
                # attached image is still the record of truth.
                if entry.get('status') == 'skipped_by_cap' and \
                        log.get(entry['slug'], {}).get('status') == 'ok':
                    continue
                if entry.get('status') != 'ok':
                    entry['attempts'] = int(
                        log.get(entry['slug'], {}).get('attempts', 0)) + 1
                log[entry['slug']] = entry
            with open(log_path, 'w', encoding='utf-8') as fh:
                json.dump(log, fh, indent=1, ensure_ascii=False)
                fh.write('\n')
            print(f'image-log: {len(image_log_entries)} entries merged')
        except Exception as exc:  # noqa: BLE001
            print(f'image-log update skipped: {exc}')
    print(f'Wrote {len(current_slugs)} syndicated pages to {OUT_DIR}')
    print(f'Removed {removed} stale pages')
    print(f'OK: {ok} feeds, FAILED: {len(failed)} feeds')
    print(f'Images: {image_stats["attached"]} attached, '
          f'{image_stats["no_match"]} no match, '
          f'{image_stats["rejected_weak_match"]} rejected weak match, '
          f'{image_stats["failed"]} failed, '
          f'{image_stats["skipped_by_cap"]} skipped by cap')
    for fb in failed:
        print(f'  FAILED: {fb["name"]} ({fb["url"]}) — {fb["error"]}')
    # Dec 17, 2026: regen-articles auto-run REMOVED. It rewrote
    # articles.json (4061 cumulative) which the workflow does not
    # stage, leaving a dirty tree; git pull --rebase then conflicted
    # and the whole syndicated-pages commit (incl. 38 attached
    # images) was aborted. aggregate.py owns articles.json and now
    # preserves attached images.
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
"""Re-split CTP Magazine syndicated pages into readable paragraphs.

Why this exists (Dec 11, 2026): the old fetcher flattened every RSS
description into one collapsed string, so ~1,956 syndicated pages
render as a single wall of text with no paragraph breaks. This script
re-processes every content/syndicated/*.md file: it unescapes the body,
cleans the spewed RSS garbage (bad spacing, WordPress boilerplate,
broken URLs, mixed quotes), splits it into sentences, groups them into
readable paragraphs, and splits the show-notes promo block off into its
own final paragraph(s). It also cleans the teaser front-matter field.

Rules:
- Only the body <p> block (between the byline and the source line)
  changes. Front matter (except the teaser), byline, source line,
  image fields and everything else are preserved exactly.
- A body that is already multi-paragraph is left alone. A body so
  short (one or two sentences) that splitting adds nothing is left
  alone unless cleaning changes it (boilerplate/spacing).
- The promo/show-notes block is separated, never deleted. A visibly
  broken URL token is dropped, never replaced with an invented URL.
- No wording or meaning is changed; only spacing, punctuation,
  boilerplate and broken characters are fixed. No sentences rewritten.
- The matching articles.json excerpt is updated to the cleaned teaser
  (regen-articles.py does not refresh kept entries, so this script
  syncs it directly).
- Idempotent: running it twice changes nothing the second time.

Usage: python3 tools/resplit-articles.py [--dry-run]
Stdlib only.
"""

import html as _html
import importlib.util
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SYNDICATED = BASE / "content" / "syndicated"
ARTICLES_JSON = BASE / "articles.json"

# Shared cleanup helpers live in fetch-feeds.py (single source of truth).
_spec = importlib.util.spec_from_file_location(
    "_ff", str(BASE / "tools" / "fetch-feeds.py"))
_ff = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ff)
clean_text = _ff.clean_text
split_sentences = _ff.split_sentences
_is_boilerplate = _ff._is_boilerplate
_drop_boilerplate_sentences = _ff._drop_boilerplate_sentences
_boilerplate_start = _ff._boilerplate_start
_strip_boilerplate_tail = _ff._strip_boilerplate_tail
group_paragraphs = _ff.group_paragraphs
PROMO_MARKERS = _ff.PROMO_MARKERS
plain_teaser = _ff.plain_teaser
auto_link = _ff.auto_link
linkify_html = _ff.linkify_html

# Extra markers used only to split items *inside* an already-identified
# promo block (never to find where the promo starts).
_PROMO_ITEM_MARKERS = PROMO_MARKERS + (
    'Our Website',
    'Merch',
    'TESLA Channel',
    'Twitter:',
    'Facebook',
    'Instagram',
    'YouTube:',
    'Email:',
    'All links:',
    'Official Website:',
    'Website:',
    'Subscribe',
)

# Emojis that lead show-notes items. Splitting before one puts the
# emoji (and its label, e.g. "FREE Sign Up...") at the start of the
# item it belongs to instead of leaving it dangling at the end of the
# previous paragraph.
_EMOJI_AT_ITEM_START = re.compile(
    r'\s+([\U0001F300-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F])')


def _split_promo_flat(text):
    """Split collapsed body text into (desc_text, promo_text) at the
    earliest promo marker that has at least ~20 words before it."""
    low = text.lower()
    best = None
    for m in PROMO_MARKERS:
        j = low.find(m.lower())
        if j != -1 and (best is None or j < best[0]):
            best = (j, m)
    if best is None:
        return text, ''
    j = best[0]
    if len(text[:j].split()) < 20:
        return text, ''
    return text[:j].strip(), text[j:].strip()


def _split_promo_paras(promo_text):
    """Split a promo/show-notes block into paragraphs at item markers
    and item-leading emojis. Each item becomes its own paragraph."""
    if not promo_text:
        return []
    points = set()
    low = promo_text.lower()
    for m in _PROMO_ITEM_MARKERS:
        start = 0
        while True:
            j = low.find(m.lower(), start)
            if j < 0:
                break
            if j > 0:
                points.add(j)
            start = j + len(m)
    for m in _EMOJI_AT_ITEM_START.finditer(promo_text):
        if m.start(1) > 0:
            points.add(m.start(1))
    points = sorted(p for p in points if 0 < p < len(promo_text))
    # Drop a split point that sits within ~25 chars after an earlier
    # one ONLY when the text between them is not a complete item: an
    # item-leading emoji is usually followed almost immediately by its
    # label/marker (e.g. "👉 Join us on Patreon", "🧢 Podcast UFO
    # Merch"). Keeping both points would leave a fragment chunk (a
    # lone emoji, or "📬 FREE") between them; the earlier point already
    # starts the item, so it alone is the split. But a short complete
    # item ("Email: <link>") between the points is a real item and
    # keeps its split.
    merged = []
    for p in points:
        if merged and p - merged[-1] < 25:
            between = promo_text[merged[-1]:p]
            has_link = bool(re.search(
                r'https?://\S|www\.\S|[\w.+-]+@[\w-]+\.[\w.]{2,}|'
                r'@[\w]{1,15}\b|\x02\d+\x02', between))
            if not has_link:
                continue
        merged.append(p)
    points = merged
    chunks = []
    prev = 0
    for p in points:
        chunks.append(promo_text[prev:p])
        prev = p
    chunks.append(promo_text[prev:])
    # A leading chunk that is only an emoji / punctuation (e.g. '📲'
    # split off from '📲 Connect with the show') is not a paragraph:
    # glue it onto the next chunk.
    if (len(chunks) > 1 and clean_text(chunks[0])
            and not re.search(r'[A-Za-z0-9]', clean_text(chunks[0]))):
        chunks = [chunks[0] + chunks[1]] + chunks[2:]
    paras = []
    for c in chunks:
        c = clean_text(c)
        if c:
            if len(c.split()) > 80:
                paras.extend(group_paragraphs(
                    _drop_boilerplate_sentences(split_sentences(c))))
            else:
                paras.append(c)
    return paras


def _yaml_escape(s):
    """Escape a string for a YAML double-quoted scalar."""
    return s.replace('\\', '\\\\').replace('"', '\\"')


def _clean_teaser_field(teaser):
    """Clean the front-matter teaser the same way the body is cleaned:
    spacing/punctuation/ellipsis/quotes, boilerplate sentences out,
    truncated to 300 chars. Returns the cleaned teaser string."""
    if not teaser:
        return teaser
    t = _html.unescape(teaser)
    sents = _drop_boilerplate_sentences(split_sentences(clean_text(t)))
    t = ' '.join(sents)
    # A title with internal periods splits the trailer across
    # sentences; cut anything still trailing from its start marker.
    t = _strip_boilerplate_tail(t)
    if len(t) > 300:
        t = t[:300].rsplit(' ', 1)[0] + ' \u2026'
    return t


def _strip_boilerplate_blocks(inner):
    """Remove boilerplate trailer sentences from <p ...>...</p> blocks.
    - A block that is entirely boilerplate is removed outright.
    - A block with real content plus trailing boilerplate sentences has
      those sentences cut off. The block is rebuilt as plain text only
      when its inner HTML carries no tags at all (so nothing is lost);
      a block whose real content carries inline tags is left alone.
    Returns (new_inner, removed_count, trimmed_count)."""
    removed = [0]
    trimmed = [0]

    def _check(m):
        block = m.group(0)
        open_m = re.match(r'<p\b[^>]*>', block)
        open_tag = open_m.group(0)
        inner_html = block[len(open_tag):-4]  # strip <p...> and </p>
        txt = clean_text(_html.unescape(re.sub(r'<[^>]+>', '', inner_html)))
        orig_joined = ' '.join(split_sentences(txt))
        # A title with internal periods / exclamation marks splits the
        # boilerplate trailer across sentences; cut it at the text
        # level first so the sentence filter sees clean content.
        txt = _strip_boilerplate_tail(txt)
        if not txt and orig_joined:
            # The whole block was boilerplate; remove it outright.
            removed[0] += 1
            return ''
        sents = split_sentences(txt)
        if not sents:
            return block
        keep = _drop_boilerplate_sentences(sents)
        # Compare the joined text to the ORIGINAL sentences, not to
        # the already-truncated ones (they would always match).
        if ' '.join(keep) == orig_joined:
            return block
        if not keep:
            removed[0] += 1
            return ''
        # Mixed paragraph: rebuild only when the real content (the HTML
        # before the boilerplate marker) carries no tags, so no links
        # or formatting are lost. Tags inside the boilerplate itself
        # do not count: they are removed with it.
        bp_start = _boilerplate_start(inner_html)
        if bp_start is None:
            return block
        before = inner_html[:bp_start]
        if '<' in before:
            return block
        trimmed[0] += 1
        return open_tag + _html.escape(' '.join(keep)) + '</p>'

    new_inner = re.sub(r'<p\b[^>]*>.*?</p>', _check, inner, flags=re.S)
    return new_inner, removed[0], trimmed[0]


def _clean_teaser_in_fm(fm):
    """Clean the teaser front-matter field the same way the body is
    cleaned. Returns (new_fm, changed, new_teaser_or_None)."""
    teaser_m = re.search(r'^teaser: "(.*)"$', fm, re.M)
    if not teaser_m:
        return fm, False, None
    old_teaser = teaser_m.group(1)
    old_teaser_unesc = old_teaser.replace('\\"', '"').replace('\\\\', '\\')
    new_teaser = _clean_teaser_field(old_teaser_unesc)
    if new_teaser == old_teaser_unesc:
        return fm, False, None
    new_fm = (fm[:teaser_m.start(1)] + _yaml_escape(new_teaser)
              + fm[teaser_m.end(1):])
    return new_fm, True, new_teaser


# Double-encoded entity: '&amp;amp;ndash;' (renders as literal
# '&amp;ndash;' garbage). The group is the inner entity.
_DOUBLE_ENCODED_RE = re.compile(
    r'&amp;amp;([a-zA-Z][a-zA-Z0-9]*;|#\d+;|#x[0-9a-fA-F]+;)')


def _fix_double_encoded_entities(html_text):
    """Decode double-encoded entities ('&amp;amp;ndash;' -> '&ndash;')
    in already-structured HTML. Only touches entities encoded twice,
    so a legitimate single '&amp;' in a URL is untouched. Loops to
    catch triple encoding."""
    s = html_text
    for _ in range(3):
        new = _DOUBLE_ENCODED_RE.sub(r'&\1', s)
        if new == s:
            break
        s = new
    return s


def _split_promo_in_paras(inner):
    """Split any <p> block that carries a show-notes/promo marker
    mid-paragraph (e.g. a discussion sentence glued to a 'Support the
    show' link dump). The description part stays one paragraph; the
    promo part is split into one paragraph per item. Returns
    (new_inner, split_count). Paragraphs without a mid-paragraph
    marker are left untouched."""
    out = []
    splits = 0
    for m in re.finditer(r'<p>(.*?)</p>', inner, re.S):
        block = m.group(1)
        # Keep any existing links: stash <a href> as anchor tokens so
        # the URL survives the split (descriptive link text keeps its
        # href); auto_link restores the tokens to real links later.
        def _keep_anchor(am):
            href = _html.unescape(am.group(1) or am.group(2) or '').strip()
            text = re.sub(r'<[^>]+>', '', am.group(3) or '').strip()
            text = _html.unescape(text)
            if not href:
                return text
            if text == href or text.rstrip('/') == href.rstrip('/'):
                return href
            return _ff._store_anchor(href, text)
        block_kept = re.sub(
            r'<a\s[^>]*href=(?:"([^"]+)"|\'([^\']+)\')[^>]*>'
            r'(.*?)</a>', _keep_anchor, block, flags=re.I | re.S)
        raw = _html.unescape(re.sub(r'<[^>]+>', ' ', block_kept))
        desc_text, promo_text = _split_promo_flat(raw)
        if promo_text:
            promo_paras = _split_promo_paras(promo_text)
            if not promo_paras:
                out.append(m.group(0))
                continue
            splits += 1
            new_block = '<p>' + _html.escape(desc_text) + '</p>'
            for pp in promo_paras:
                new_block += '\n\n<p>' + _html.escape(pp) + '</p>'
            out.append(new_block)
            continue
        # No mid-paragraph promo marker. The whole paragraph may still
        # BE promo: either it starts with a promo marker ('📲 Connect
        # with the show: ...') or it is an item dump ('YouTube: ...
        # Email: ... All links: ...'). Split it into one paragraph per
        # item, but only when it really is a link dump: 2+ item
        # markers AND 2+ link-like tokens (URL/email/@handle). A normal
        # discussion paragraph rarely has both.
        low = raw.lower()
        starts_promo = any(
            0 <= low.find(m.lower()) <= 30 for m in PROMO_MARKERS)
        n_items = sum(1 for m in _PROMO_ITEM_MARKERS
                      if m.lower() in low)
        # Count links: stashed anchor tokens count as links (their
        # URLs were replaced by tokens above), plus any bare URLs,
        # emails, @handles and bare domains still in the text.
        n_links = len(re.findall(r'\x02\d+\x02', raw)) + len(re.findall(
            r'https?://\S+|www\.\S+|[\w.+-]+@[\w-]+\.[\w.]{2,}|'
            r'(?<![\w/@])@[A-Za-z0-9_]{1,15}\b|'
            r'[A-Za-z0-9][A-Za-z0-9\-]{1,}\.(?:com|org|net|io|co|fm|tv|me)'
            r'(?:/[^\s]*)?', raw))
        if not (starts_promo or (n_items >= 2 and n_links >= 2)):
            out.append(m.group(0))
            continue
        promo_paras = _split_promo_paras(raw)
        if len(promo_paras) <= 1:
            out.append(m.group(0))
            continue
        splits += 1
        out.append('\n\n'.join(
            '<p>' + _html.escape(pp) + '</p>' for pp in promo_paras))
    if not splits:
        return inner, 0
    # Rebuild: replace each original <p>...</p> with its new form.
    # (Non-<p> content between blocks is preserved by position.)
    parts = re.split(r'(<p>.*?</p>)', inner, flags=re.S)
    it = iter(out)
    rebuilt = []
    for part in parts:
        if re.match(r'<p>.*?</p>$', part, re.S):
            rebuilt.append(next(it))
        else:
            rebuilt.append(part)
    return ''.join(rebuilt), splits


def _process_structured(path, text, fm, body, byline_m, source_m, inner):
    """Handle a page whose body already has paragraph structure
    (multiple plain <p> tags, or attributed <p> tags from Google Docs /
    WordPress HTML). Do not re-split whole paragraphs; only strip
    boilerplate trailer paragraphs (and trailer fragments from mixed
    paragraphs), split a promo/show-notes block out of a paragraph
    that glued it to discussion text, link bare URLs/@handles/emails,
    and clean the teaser. Returns (status, detail)."""
    new_inner, removed, trimmed = _strip_boilerplate_blocks(inner)
    # Decode double-encoded entities in the structured body (academic
    # abstracts carry '&amp;amp;ndash;' etc., which render as literal
    # '&amp;ndash;' garbage). Single '&amp;' in URLs is untouched.
    fixed_inner = _fix_double_encoded_entities(new_inner)
    entities_fixed = fixed_inner != new_inner
    new_inner = fixed_inner
    # Split a promo block out of any paragraph that glued it to the
    # discussion (podcast show-notes dumps are the classic case).
    new_inner, promo_splits = _split_promo_in_paras(new_inner)
    # A paragraph that is only an emoji / punctuation (a stray '📲'
    # split off from its line) is not a paragraph: glue it onto the
    # next paragraph.
    def _merge_lone_emoji(m):
        emoji = m.group(1)
        nxt = m.group(2)
        return '<p>' + emoji + ' ' + nxt + '</p>'
    new_inner, n_emoji = re.subn(
        r'<p>([^<]*?)</p>\s*<p>(.*?)</p>',
        lambda m: (_merge_lone_emoji(m)
                   if m.group(1).strip()
                   and not re.search(r'[A-Za-z0-9]',
                                     _html.unescape(m.group(1)))
                   else m.group(0)),
        new_inner, flags=re.S)
    # Make bare URLs, @handles and emails in the body clickable
    # (open in a new window). Existing <a> tags are left alone.
    linked_inner = linkify_html(new_inner)
    links_added = linked_inner != new_inner
    new_inner = linked_inner
    new_fm, teaser_changed, _ = _clean_teaser_in_fm(fm)
    if (removed == 0 and trimmed == 0 and not teaser_changed
            and not entities_fixed and promo_splits == 0
            and not links_added):
        return 'unchanged', 'already clean'
    new_body = (body[:byline_m.start()] + byline_m.group(0)
                + new_inner + source_m.group(0) + body[source_m.end():])
    new_text = '---\n' + new_fm + '\n---\n' + new_body
    path.write_text(new_text, encoding='utf-8')
    detail = '%d boilerplate paras removed, %d trimmed' % (removed, trimmed)
    if entities_fixed:
        detail += ' + entities fixed'
    if promo_splits:
        detail += ' + %d promo paras split' % promo_splits
    if links_added:
        detail += ' + links added'
    if teaser_changed:
        detail += ' + teaser cleaned'
    return 'changed', detail


def _paras_from_text(raw):
    """Clean raw body text and split it into readable paragraphs:
    description paragraphs first, then the separated promo block."""
    cleaned = clean_text(raw)
    desc_text, promo_text = _split_promo_flat(cleaned)
    # A title with internal periods splits the boilerplate trailer
    # across sentences; cut it at the text level first so the
    # sentence filter sees clean content.
    desc_text = _strip_boilerplate_tail(desc_text)
    desc_paras = group_paragraphs(
        _drop_boilerplate_sentences(split_sentences(desc_text)))
    promo_paras = _split_promo_paras(promo_text) if promo_text else []
    return desc_paras + promo_paras


def process_file(path):
    """Re-split one syndicated page. Returns (status, detail) where
    status is 'changed', 'unchanged' or 'skip'."""
    text = path.read_text(encoding='utf-8')
    m = re.match(r'^---\n(.*?)\n---\n(.*)$', text, re.S)
    if not m:
        return 'skip', 'bad front matter'
    fm, body = m.group(1), m.group(2)
    byline_m = re.search(r'<p class="synd-byline">.*?</p>', body, re.S)
    source_m = re.search(r'<p class="synd-source">.*?</p>', body, re.S)
    if not byline_m or not source_m:
        return 'skip', 'no byline/source'
    inner = body[byline_m.end():source_m.start()]
    body_ms = list(re.finditer(r'<p>.*?</p>', inner, re.S))
    if len(body_ms) > 1:
        # Already multi-paragraph: do not re-split, but strip
        # boilerplate trailer paragraphs and clean the teaser.
        return _process_structured(path, text, fm, body,
                                   byline_m, source_m, inner)
    if len(body_ms) == 1:
        bm = body_ms[0]
        # Mixed body: one <p> plus a plain-text block outside it
        # (academic abstracts carry the abstract as bare text). The
        # single-<p> path would only re-split the <p> and leave the
        # plain-text block untouched, so its URLs would never become
        # links. Route the whole inner through the structured pass,
        # which links every URL in it.
        outside = inner[:bm.start()] + inner[bm.end():]
        outside_text = re.sub(r'<[^>]+>', '', outside).strip()
        if len(outside_text) > 50:
            return _process_structured(path, text, fm, body,
                                       byline_m, source_m, inner)
        raw = _html.unescape(bm.group(0)[3:-4])  # strip <p>...</p>
        replace_span = (bm.start(), bm.end())
        old_html = bm.group(0)
    else:
        # No plain <p> tags. Attributed <p> tags (Google Docs /
        # WordPress HTML) mean the page already has paragraph
        # structure: strip boilerplate trailer paragraphs and clean
        # the teaser, but do not re-split.
        if re.search(r'<p\b', inner):
            return _process_structured(path, text, fm, body,
                                       byline_m, source_m, inner)
        s = inner.strip()
        if not s:
            return 'skip', 'empty body'
        if '\n\n' in s:
            return 'skip', 'already multi-paragraph'
        # Single plain-text block (academic abstracts, NASA captions,
        # etc.), possibly carrying inline <i>/<a>/<br/> tags. Strip
        # the tags and treat the whole block as the body text.
        raw = re.sub(r'<br\s*/?>', ' ', s)
        raw = re.sub(r'<[^>]+>', '', raw)
        raw = _html.unescape(raw)
        lead = len(inner) - len(inner.lstrip())
        trail = len(inner) - len(inner.rstrip())
        replace_span = (lead, len(inner) - trail)
        old_html = inner[lead:len(inner) - trail]
    new_paras = _paras_from_text(raw)
    if not new_paras:
        # The whole body was boilerplate / a dangling fragment: clear
        # the body paragraph rather than leave the garbage in place.
        # The byline and source link still carry the article.
        if not raw.strip():
            return 'skip', 'empty body'
        new_fm2, teaser_changed2, _ = _clean_teaser_in_fm(fm)
        new_inner2 = (inner[:replace_span[0]]
                      + inner[replace_span[1]:])
        new_body2 = (body[:byline_m.start()] + byline_m.group(0)
                     + new_inner2 + source_m.group(0)
                     + body[source_m.end():])
        path.write_text('---\n' + new_fm2 + '\n---\n' + new_body2,
                        encoding='utf-8')
        detail2 = 'body cleared (all boilerplate)'
        if teaser_changed2:
            detail2 += ' + teaser cleaned'
        return 'changed', detail2
    new_body_html = '\n\n'.join(
        '<p>' + auto_link(_html.escape(p)) + '</p>' for p in new_paras)
    changed = new_body_html != old_html

    # Clean the teaser front-matter field the same way.
    new_fm, teaser_changed, new_teaser = _clean_teaser_in_fm(fm)
    if not changed and not teaser_changed:
        return 'unchanged', 'already clean'
    new_inner = (inner[:replace_span[0]] + new_body_html
                 + inner[replace_span[1]:])
    new_body = (body[:byline_m.start()] + byline_m.group(0)
                + new_inner + source_m.group(0) + body[source_m.end():])
    new_text = '---\n' + new_fm + '\n---\n' + new_body
    path.write_text(new_text, encoding='utf-8')
    detail = '%d paras' % len(new_paras)
    if teaser_changed:
        detail += ' + teaser cleaned'
    return 'changed', detail


def sync_articles_json(changed_slugs):
    """Update the articles.json excerpt for re-split pages to the
    cleaned teaser. Matched by original_url -> link. Returns the
    number of entries updated."""
    if not ARTICLES_JSON.exists() or not changed_slugs:
        return 0
    entries = json.loads(ARTICLES_JSON.read_text(encoding='utf-8'))
    by_link = {}
    for e in entries:
        if e.get('link'):
            by_link[e['link']] = e
    updated = 0
    for slug, original_url, teaser in changed_slugs:
        e = by_link.get(original_url)
        if e is not None and e.get('excerpt') != teaser:
            e['excerpt'] = teaser
            updated += 1
    if updated:
        ARTICLES_JSON.write_text(
            json.dumps(entries, indent=1, ensure_ascii=False) + '\n',
            encoding='utf-8')
    return updated


def main():
    dry = '--dry-run' in sys.argv
    files = sorted(SYNDICATED.glob('*.md'))
    counts = {'changed': 0, 'unchanged': 0, 'skip': 0}
    changed_slugs = []
    skip_reasons = {}
    for path in files:
        if dry:
            # Dry run: compute without writing. process_file writes, so
            # only report what it would do by re-running on a copy.
            import tempfile
            with tempfile.TemporaryDirectory() as td:
                tmp = Path(td) / path.name
                tmp.write_text(path.read_text(encoding='utf-8'),
                               encoding='utf-8')
                status, detail = process_file(tmp)
        else:
            status, detail = process_file(path)
        counts[status] = counts.get(status, 0) + 1
        if status == 'skip':
            skip_reasons[detail] = skip_reasons.get(detail, 0) + 1
        if status == 'changed' and not dry:
            # Collect teaser sync info from the rewritten file.
            text = path.read_text(encoding='utf-8')
            fm_m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
            if fm_m:
                fm = fm_m.group(1)
                ou = re.search(r'^original_url: "(.*)"$', fm, re.M)
                te = re.search(r'^teaser: "(.*)"$', fm, re.M)
                if ou and te:
                    teaser = te.group(1).replace('\\"', '"').replace('\\\\', '\\')
                    changed_slugs.append((path.stem, ou.group(1), teaser))
    if not dry:
        synced = sync_articles_json(changed_slugs)
    else:
        synced = 0
    print('Files: %d  changed: %d  unchanged: %d  skipped: %d'
          % (len(files), counts['changed'], counts['unchanged'],
             counts['skip']))
    for reason, n in sorted(skip_reasons.items()):
        print('  skipped (%s): %d' % (reason, n))
    print('articles.json excerpts synced: %d' % synced)
    if dry:
        print('DRY RUN: nothing written.')
    return 0


if __name__ == '__main__':
    sys.exit(main())

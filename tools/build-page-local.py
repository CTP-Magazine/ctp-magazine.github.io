#!/usr/bin/env python3
"""Build ONE Magazine page locally from its content .md + an existing built shell.
No full-site Hugo rebuild. Usage: build-page-local.py <content.md> [...]
Writes public/<url>/index.html. Deploy = push built file only (see AGENTS rule)."""
import re, sys, json, html
from pathlib import Path
import markdown
ROOT = Path(__file__).resolve().parent.parent
shell = (ROOT/"public/about/index.html").read_text()
# menu: CTP is Disclosure second under Home
shell = shell.replace('<li><a href="#top">Home</a></li>',
 '<li><a href="#top">Home</a></li>\n            <li><a href="/ctp-is-disclosure/">CTP is Disclosure</a></li>', 1)
# menu: Staff under About the Magazine
# menu: Site Traffic under Site Manual
if '/site-traffic/' not in shell:
    shell = shell.replace('<li><a href="/docs/">Site Manual</a></li>',
     '<li><a href="/docs/">Site Manual</a></li>\n            <li><a href="/site-traffic/">Site Traffic</a></li>', 1)
if '/staff/' not in shell:
    shell = shell.replace('<li><a href="/about/">About the Magazine</a></li>',
     '<li><a href="/about/">About the Magazine</a></li>\n            <li><a href="/staff/">Staff</a></li>', 1)
def frontmatter(text):
    m = re.match(r'---\n(.*?)\n---\n(.*)', text, re.S)
    fm = {}
    for line in m.group(1).splitlines():
        if ':' in line:
            k, v = line.split(':', 1); fm[k.strip()] = v.strip().strip('"')
    return fm, m.group(2)
def disclosure_partial(partial="linkedin-reporting.html", datafile="disclosure_meter.json"):
    p = (ROOT/"layouts/partials"/partial).read_text()
    data = json.loads((ROOT/"data"/datafile).read_text())
    def sub(m):
        cur = data
        for k in m.group(1).split('.'):
            cur = cur.get(k, '') if isinstance(cur, dict) else ''
        return str(cur)
    p = re.sub(r'\{\{\s*\$m\.([\w.]+)\s*\}\}', sub, p)
    p = re.sub(r'\{\{.*?\}\}', '', p, flags=re.S)
    return p
for arg in sys.argv[1:]:
    fm, body = frontmatter((ROOT/arg).read_text())
    title, url = fm['title'], fm['url'].strip('/')
    content = markdown.markdown(body, extensions=['extra'])
    if url == 'site-traffic':
        content += disclosure_partial("magazine-linkedin-reporting.html", "magazine_linkedin.json")
        content += (ROOT/"layouts/partials/magazine-ga-reporting.html").read_text()
    if url == 'ctp-is-disclosure':
        content += disclosure_partial()
        content += disclosure_partial("magazine-linkedin-reporting.html", "magazine_linkedin.json")
        content += (ROOT/"layouts/partials/magazine-ga-reporting.html").read_text()
    page = shell
    page = re.sub(r'<title>[^<]*</title>', f'<title>{html.escape(title)} — CTP Magazine</title>', page, 1)
    page = page.replace('<section class="module" aria-label="About the Magazine">',
                        f'<section class="module" aria-label="{html.escape(title)}">', 1)
    page = page.replace('<div class="module-title">About the Magazine</div>',
                        f'<div class="module-title">{html.escape(title)}</div>', 1)
    page = re.sub(r'<div class="module-body article-body">.*?</div>\n\n</section>',
                  '<div class="module-body article-body">' + content.replace('\\','\\\\') + '</div>\n\n</section>',
                  page, count=1, flags=re.S)
    out = ROOT/"public"/url/"index.html"; out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page); print(out, len(page))

#!/usr/bin/env python3
"""Full-shell externalization (Dec 19, 2026, Resofactor decision).

Reads public/ (7.4GB repeated shell), writes public-slim/ where each
page keeps head + server-rendered <main> content, and masthead/nav/
left/right columns/footer come from shared /shell/<kind>-<hash>.js
variant files injected synchronously (no layout shift, defer scripts
at page end still see full DOM). Non-shell HTML and all non-HTML
files copied/hardlinked unchanged.
"""
import hashlib, json, os, re, shutil, sys, time

SRC = os.path.join(os.path.dirname(__file__), '..', 'public')
DST = os.path.join(os.path.dirname(__file__), '..', 'public-slim')
SRC = os.path.normpath(SRC); DST = os.path.normpath(DST)

INJECT_JS = """window.__shellParts=window.__shellParts||{};
window.__shellInject=function(id){
  var ph=document.querySelector('[data-shell="'+id+'"]');
  if(!ph||!window.__shellParts[id])return;
  var tmp=document.createElement('div');
  tmp.innerHTML=window.__shellParts[id];
  var nodes=[];
  while(tmp.firstChild){nodes.push(tmp.firstChild);ph.parentNode.insertBefore(tmp.firstChild,ph);}
  ph.parentNode.removeChild(ph);
  nodes.forEach(function(n){
    if(n.nodeType!==1)return;
    var scripts=n.tagName==='SCRIPT'?[n]:Array.prototype.slice.call(n.querySelectorAll('script'));
    scripts.forEach(function(old){
      var s=document.createElement('script');
      for(var i=0;i<old.attributes.length;i++)s.setAttribute(old.attributes[i].name,old.attributes[i].value);
      s.textContent=old.textContent;
      old.parentNode.replaceChild(s,old);
    });
  });
};
"""

variants = {}  # (kind,hash) -> size
def shell_ref(kind, html):
    h = hashlib.sha256(html.encode()).hexdigest()[:16]
    key = (kind, h)
    if key not in variants:
        variants[key] = len(html)
        path = os.path.join(DST, 'shell', f'{kind}-{h}.js')
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w') as f:
            f.write('window.__shellParts=window.__shellParts||{};'
                    f'window.__shellParts["{kind}-{h}"]='
                    + json.dumps(html) + ';\n')
    return (f'<div data-shell="{kind}-{h}"></div>'
            f'<script src="/shell/{kind}-{h}.js"></script>'
            f'<script>__shellInject("{kind}-{h}")</script>')

# Canonical crafted Main Menu — 17 items (Music added Jan 1, 2027 on Resofactor order) (Dec 19, 2026 fix; Press Room added Dec 20, 2026 after Staff): old built pages carry
# older menu variants; normalize every left shell so no item goes missing.
CANONICAL_MAIN_MENU = """<ul class="menu">
            <li><a href="#top">Home</a></li>
            <li><a href="/ctp-is-disclosure/">CTP is Disclosure</a></li>
            <li><a href="/releases/">Magazine Releases</a></li>
            <li><a href="/topics/">Topics</a></li>
            <li><a href="/music/">Music</a></li>
            <li><a href="/visions-from-c-domain/">Visions from C-Domain</a></li>
            <li><a href="/expanded-visions-c-domain/">Expanding Visions from C-Domain</a></li>
            <li><a href="/about/">About the Magazine</a></li>
            <li><a href="/staff/">Staff</a></li>
            <li><a href="/press-room/">Press Room</a></li>
            <li><a href="/syndicate/">Syndicate With Us</a></li>
            <li><a href="https://club-ctp.github.io/" target="_blank" rel="noopener">Club CTP</a></li>
            <li><a href="/tags/">Tags</a></li>
            <li><a href="/docs/">Site Manual</a></li>
            <li><a href="/site-traffic/">Site Traffic</a></li>
            <li><a href="https://ctpverse.github.io/" target="_blank" rel="noopener">Ecosystem</a></li>
            <li><a href="/dev-record/">Dev Record</a></li>
          </ul>"""

def normalize_main_menu(left):
    return re.sub(r'(Main Menu</div>\s*)<ul[^>]*>.*?</ul>',
                  lambda m: m.group(1) + CANONICAL_MAIN_MENU,
                  left, count=1, flags=re.S)

def transform(s):
    lm_m = re.search(r'<div class="?layout"?>', s)
    lm = lm_m.start() if lm_m else -1
    main_m = re.search(r'<main class="col col-center">', s)
    if lm < 0 or not main_m:
        return None
    head_end = s.find('</head>')
    body_m = re.search(r'<body[^>]*>', s)
    if head_end < 0 or not body_m:
        return None
    left_s = s.find('<aside class="col col-left">')
    left_e = s.find('</aside>', left_s)
    main_e = s.find('</main>', main_m.start())
    right_s = s.find('<aside class="col col-right">', main_m.start())
    right_e = s.find('</aside>', right_s)
    foot_m = re.search(r'<footer class="?site-foot"?>', s)
    foot_s = foot_m.start() if foot_m else -1
    foot_e = s.find('</footer>', foot_s)
    if main_e < 0 and right_s > main_m.start():
        main_e = right_s - len('</main>')  # unclosed main in source; output closes it
    if min(left_s, left_e, main_e, right_s, right_e, foot_s, foot_e) < 0:
        return None
    head = s[:head_end] + '<script src="/js/shell-inject.js"></script>\n</head>'
    top = s[body_m.end():lm]  # site-shell open + masthead + nav
    # top starts with <div class="site-shell"> ; keep that in page, shell the rest
    shell_open = '<div class="site-shell">'
    top = re.sub(r'<div class="?site-shell"?>', '', top, count=1)
    left = normalize_main_menu(s[left_s:left_e + len('</aside>')])
    main = s[main_m.start():main_e + len('</main>')]
    right = s[right_s:right_e + len('</aside>')]
    foot = s[foot_s:foot_e + len('</footer>')]
    tail = s[foot_e + len('</footer>'):]  # closing divs + defer scripts
    return (head + '\n' + body_m.group(0) + '\n' + shell_open + '\n'
            + shell_ref('top', top) + '\n<div class="layout">\n'
            + shell_ref('left', left) + '\n' + main + '\n'
            + shell_ref('right', right) + '\n</div>\n'
            + shell_ref('foot', foot) + tail)

def main():
    t0 = time.time()
    if os.path.exists(DST):
        shutil.rmtree(DST)
    os.makedirs(os.path.join(DST, 'js'), exist_ok=True)
    with open(os.path.join(DST, 'js', 'shell-inject.js'), 'w') as f:
        f.write(INJECT_JS)
    stats = {'files': 0, 'html': 0, 'slimmed': 0, 'copied': 0, 'bytes_in': 0, 'bytes_out': 0}
    for dp, dn, fn in os.walk(SRC):
        rel = os.path.relpath(dp, SRC)
        outdir = os.path.join(DST, rel) if rel != '.' else DST
        os.makedirs(outdir, exist_ok=True)
        for name in fn:
            sp = os.path.join(dp, name)
            op = os.path.join(outdir, name)
            stats['files'] += 1
            try:
                stats['bytes_in'] += os.path.getsize(sp)
            except OSError:
                pass
            if name.endswith('.html'):
                stats['html'] += 1
                with open(sp, errors='ignore') as f:
                    s = f.read()
                out = transform(s)
                if out is not None:
                    with open(op, 'w') as f:
                        f.write(out)
                    stats['slimmed'] += 1
                    stats['bytes_out'] += len(out.encode())
                    continue
            # copy/hardlink unchanged (js/shell-inject.js already written wins)
            if os.path.exists(op):
                continue
            try:
                os.link(sp, op)
            except OSError:
                shutil.copy2(sp, op)
            stats['copied'] += 1
            try:
                stats['bytes_out'] += os.path.getsize(op)
            except OSError:
                pass
            if stats['files'] % 2000 == 0:
                print(stats, 'variants', len(variants), 'elapsed', round(time.time()-t0), flush=True)
    shell_bytes = 0
    for dp, dn, fn in os.walk(os.path.join(DST, 'shell')):
        for name in fn:
            shell_bytes += os.path.getsize(os.path.join(dp, name))
    stats['variants'] = len(variants)
    stats['shell_bytes'] = shell_bytes
    stats['bytes_out'] += shell_bytes
    stats['elapsed'] = round(time.time() - t0, 1)
    print(json.dumps(stats, indent=1))
    by_kind = {}
    for (k, h), n in variants.items():
        by_kind.setdefault(k, []).append(n)
    for k, v in by_kind.items():
        print(k, len(v), 'variants, sizes', sorted(v, reverse=True)[:5])

if __name__ == '__main__':
    main()

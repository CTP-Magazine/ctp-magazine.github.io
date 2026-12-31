#!/usr/bin/env python3
"""CTP Magazine ORIGINAL topic images (Dec 20, 2026, Resofactor order).

Last layer of the image stage, after cleared pool (Commons PD/CC0,
NASA, relevance gate) and feed-image fallback: when no topic match
exists, generate an original topic artwork locally instead of
leaving the card imageless. Procedural PIL art seeded per article
(no external image credits spent, batch-capped), family motif +
palette chosen from the article topic/title, branded
"CTP MAGAZINE" + superscript TM in real Orbitron, bottom-left,
plain white, no bar/border/box.

Stored exactly like cleared images: tools/image-store/images/<slug>/
ctp-original-<family>.jpg + -800/-400 variants, front matter +
image-log.json updated. Media-repo push + serve verification is the
pipeline's job (same batch, before build/deploy); this script never
pushes anything.

Usage: python3 tools/original-topic-images.py --cap 60 [--dry-run]
Cap: --cap or CTP_ORIGINAL_IMAGE_CAP (default 60/batch).
"""
import argparse, hashlib, importlib.util, json, math, os, random, re, sys, time
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE = Path(__file__).resolve().parent.parent
SYND = BASE / "content" / "syndicated"
STORE = BASE / "tools" / "image-store"
PAGES_BASE = "https://ctp-magazine.github.io/ctp-magazine-images"
FONT_CANDIDATES = [Path.home() / "workspace/fonts/Orbitron.ttf",
                   Path.home() / "workspace/fonts/Orbitron-Variable.ttf",
                   BASE / "tools/assets/Orbitron.ttf"]
W, H = 1200, 800

# family -> (keywords, palette top, palette bottom, accent, accent2)
FAMILIES = [
 ("ufo", ("ufo", "uap", "saucer", "alien", "extraterrestrial", "disclosure"),
  (8, 10, 38), (28, 16, 66), (120, 240, 255), (255, 190, 90)),
 ("space", ("space", "astronomy", "nasa", "planet", "star", "galaxy", "moon",
            "mars", "orbit", "telescope", "cosmos", "rocket", "aviation",
            "aerospace", "satellite"),
  (4, 8, 34), (16, 30, 78), (150, 200, 255), (255, 214, 140)),
 ("ocean", ("ocean", "marine", "sea", "whale", "coral", "fish", "underwater",
            "coast", "tide"),
  (3, 34, 58), (6, 84, 110), (110, 235, 220), (255, 220, 150)),
 ("nature", ("nature", "wildlife", "forest", "animal", "bird", "species",
             "tree", "garden"),
  (10, 42, 26), (24, 84, 44), (170, 240, 150), (255, 226, 140)),
 ("climate", ("climate", "environment", "carbon", "weather", "storm",
              "renewable", "sustainability"),
  (10, 44, 62), (70, 110, 70), (140, 230, 255), (255, 210, 110)),
 ("health", ("health", "medicine", "biotech", "disease", "cancer", "vaccine",
             "clinical", "longevity", "wellness", "body"),
  (38, 12, 44), (84, 26, 72), (255, 150, 190), (140, 240, 255)),
 ("mind", ("consciousness", "mindfulness", "psychology", "neuroscience",
           "brain", "mind", "meditation", "near-death", "dream"),
  (26, 12, 58), (58, 26, 96), (210, 170, 255), (140, 240, 255)),
 ("spirituality", ("spirituality", "spiritual", "sacred", "temple", "yoga",
                   "paranormal", "psychic", "ghost", "philosophy", "ethics"),
  (44, 26, 10), (96, 58, 20), (255, 214, 140), (255, 170, 120)),
 ("tech", ("technology", "ai", "linux", "open-source", "computing",
           "cybersecurity", "privacy", "crypto", "blockchain", "software",
           "robot", "quantum comput"),
  (6, 18, 34), (10, 44, 66), (90, 240, 200), (140, 190, 255)),
 ("physics", ("physics", "energy", "particle", "quantum", "preprint",
              "fusion", "plasma", "nbic", "nano"),
  (10, 10, 44), (44, 18, 84), (255, 190, 90), (120, 220, 255)),
 ("history", ("archaeology", "ancient", "history", "pyramid", "ruin",
              "civilization", "fossil"),
  (48, 34, 16), (104, 74, 34), (255, 220, 160), (240, 180, 110)),
 ("arts", ("arts", "culture", "film", "tv", "gaming", "game", "music",
           "book", "novel", "media", "anime"),
  (40, 10, 52), (92, 22, 84), (255, 170, 220), (150, 220, 255)),
 ("science", (), (8, 22, 48), (20, 54, 96), (140, 220, 255), (255, 214, 140)),
]


def family_for(topic, title):
    hay = f"{topic} {title}".lower()
    for name, keys, *_ in FAMILIES:
        if any(k in hay for k in keys):
            return name
    return "science"


def palette(name):
    for n, _k, top, bot, a1, a2 in FAMILIES:
        if n == name:
            return top, bot, a1, a2
    raise KeyError(name)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def font(size):
    for p in FONT_CANDIDATES:
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def glow(draw_img, xy, r, color):
    layer = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([xy[0]-r, xy[1]-r, xy[0]+r, xy[1]+r], fill=color)
    layer = layer.filter(ImageFilter.GaussianBlur(r // 2 + 8))
    return Image.blend(draw_img, Image.blend(draw_img, layer, 0.55), 0.7)


def render(family, seed):
    rng = random.Random(seed)
    top, bot, a1, a2 = palette(family)
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(H):
        c = lerp(top, bot, y / H)
        for x in range(0, W, 4):
            for dx in range(4):
                px[x+dx, y] = c
    d = ImageDraw.Draw(img, "RGBA")
    # stars / particles
    for _ in range(220):
        x, y = rng.uniform(0, W), rng.uniform(0, H * 0.85)
        r = rng.uniform(0.8, 2.6)
        d.ellipse([x-r, y-r, x+r, y+r], fill=(255, 255, 255, rng.randint(60, 200)))
    cx, cy = W * rng.uniform(0.42, 0.58), H * rng.uniform(0.36, 0.46)
    img = glow(img, (cx, cy), 190, tuple(c // 2 for c in a1))
    d = ImageDraw.Draw(img, "RGBA")

    if family == "ufo":
        d.ellipse([cx-70, cy-95, cx+70, cy-25], fill=a1+(200,))
        d.ellipse([cx-240, cy-45, cx+240, cy+45], fill=(30, 34, 52, 255),
                   outline=a1+(255,), width=5)
        for i in range(-3, 4):
            x = cx + i * 62
            d.ellipse([x-13, cy+12, x+13, cy+38], fill=a2+(255,))
        d.polygon([(cx-90, cy+50), (cx+90, cy+50), (cx+190, H), (cx-190, H)],
                  fill=a1+(46,))
    elif family == "space":
        d.ellipse([cx-150, cy-150, cx+150, cy+150], fill=a1+(235,))
        d.ellipse([cx-150, cy-150, cx+40, cy+150], fill=(10, 16, 44, 150))
        d.ellipse([cx-300, cy-60, cx+300, cy+60], outline=a2+(255,), width=10)
        d.ellipse([cx+250, cy-190, cx+300, cy-140], fill=(235, 235, 240, 255))
    elif family == "ocean":
        for i in range(7):
            y0 = cy - 60 + i * 62
            pts = [(x, y0 + 26 * math.sin(x / 130 + i)) for x in range(0, W+1, 16)]
            d.line(pts, fill=(a1 if i % 2 else a2)+(200,), width=7)
        d.ellipse([cx-45, cy-210, cx+45, cy-120], fill=a2+(255,))
    elif family in ("nature", "climate"):
        d.ellipse([cx-85, cy-235, cx+85, cy-65], fill=a2+(255,))
        for i in range(6):
            x0 = 80 + i * 190 + rng.uniform(-30, 30)
            d.polygon([(x0, H), (x0+95, cy+40+rng.uniform(-40, 40)), (x0+190, H)],
                      fill=(8, 30, 20, 210))
        d.arc([cx-260, cy-260, cx+260, cy+260], 200, 340, fill=a1+(220,), width=8)
    elif family == "health":
        for i in range(46):
            t = i / 45 * math.pi * 4
            x1, y1 = cx + 130*math.sin(t), cy - 230 + i * 10.4
            x2, y2 = cx - 130*math.sin(t), y1
            if i % 3 == 0:
                d.line([x1, y1, x2, y2], fill=a1+(160,), width=5)
            d.ellipse([x1-15, y1-15, x1+15, y1+15], fill=a1+(255,))
            d.ellipse([x2-15, y2-15, x2+15, y2+15], fill=a2+(255,))
    elif family in ("mind", "spirituality"):
        for r in (240, 185, 130, 78):
            d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=a1+(210,), width=5)
        for i in range(12):
            t = i * math.pi / 6
            x, y = cx + 240*math.cos(t), cy + 240*math.sin(t)
            d.ellipse([x-17, y-17, x+17, y+17], fill=a2+(255,))
        d.ellipse([cx-42, cy-42, cx+42, cy+42], fill=(255, 255, 255, 255))
    elif family == "tech":
        for _ in range(46):
            x, y = rng.uniform(60, W-60), rng.uniform(60, H-160)
            x2 = x + rng.choice([-1, 1]) * rng.uniform(60, 220)
            d.line([x, y, x2, y], fill=a1+(170,), width=4)
            d.line([x2, y, x2, y+rng.choice([-1, 1])*rng.uniform(40, 130)],
                   fill=a1+(170,), width=4)
            d.ellipse([x-9, y-9, x+9, y+9], fill=a2+(255,))
        d.rounded_rectangle([cx-105, cy-105, cx+105, cy+105], 26,
                            outline=a2+(255,), width=9)
        d.ellipse([cx-38, cy-38, cx+38, cy+38], fill=a1+(255,))
    elif family == "physics":
        for ang in (0, 60, 120):
            pts = []
            for i in range(121):
                t = i / 120 * 2 * math.pi
                x, y = 285*math.cos(t), 105*math.sin(t)
                a = math.radians(ang)
                pts.append((cx + x*math.cos(a) - y*math.sin(a),
                            cy + x*math.sin(a) + y*math.cos(a)))
            d.line(pts, fill=a1+(230,), width=6)
        d.ellipse([cx-52, cy-52, cx+52, cy+52], fill=a2+(255,))
    elif family == "history":
        d.ellipse([cx+170, cy-255, cx+290, cy-135], fill=a2+(255,))
        d.polygon([(cx-330, cy+230), (cx, cy-190), (cx+330, cy+230)],
                  fill=(70, 48, 24, 255), outline=a1+(255,))
        d.polygon([(cx, cy-190), (cx+330, cy+230), (cx, cy+230)],
                  fill=(46, 30, 14, 255))
        for i in range(7):
            y = cy - 110 + i * 48
            wdt = 330 * (y - (cy-190)) / 420
            d.line([cx-wdt, y, cx+wdt, y], fill=a1+(120,), width=3)
    elif family == "arts":
        for i in range(9):
            x = 110 + i * 122
            hgt = rng.uniform(180, 430)
            d.rounded_rectangle([x, cy+230-hgt, x+58, cy+230], 14,
                                fill=(a1 if i % 2 else a2)+(215,))
        d.ellipse([cx-60, cy-275, cx+60, cy-155], fill=(255, 255, 255, 240))
    else:  # science orbital
        for r in (95, 165, 240):
            d.ellipse([cx-r, cy-r*0.62, cx+r, cy+r*0.62],
                      outline=a1+(220,), width=5)
            t = rng.uniform(0, 6.28)
            x, y = cx + r*math.cos(t), cy + r*0.62*math.sin(t)
            d.ellipse([x-16, y-16, x+16, y+16], fill=a2+(255,))
        d.ellipse([cx-58, cy-58, cx+58, cy+58], fill=a2+(255,))

    # Branding: plain white Orbitron bottom-left, superscript TM.
    f = font(44)
    label = "CTP MAGAZINE"
    d.text((36, H-72), label, font=f, fill=(255, 255, 255, 255))
    tw = d.textlength(label, font=f)
    d.text((36+tw+6, H-72), "TM", font=font(20), fill=(255, 255, 255, 255))
    return img.convert("RGB")


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fm = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                fm[k.strip()] = v.strip().strip('"')
    return fm


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cap", type=int,
                    default=int(os.environ.get("CTP_ORIGINAL_IMAGE_CAP", "60")))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    spec = importlib.util.spec_from_file_location(
        "fetch_images", BASE / "tools" / "fetch-images.py")
    fi = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fi)

    cands = []
    for p in SYND.glob("*.md"):
        text = p.read_text(encoding="utf-8", errors="ignore")
        if '\nimage: "' in text[:3000]:
            continue
        fm = frontmatter(text)
        cands.append((fm.get("date", ""), p, fm))
    cands.sort(key=lambda c: c[0], reverse=True)  # newest first
    todo = cands[:max(0, args.cap)]
    print(f"original-topic-images: imageless_md={len(cands)} cap={args.cap} "
          f"generating={len(todo)} dry={args.dry_run}")
    log = fi.load_log()
    made = 0
    for _date, p, fm in todo:
        slug = p.stem
        family = family_for(fm.get("topic", ""), fm.get("title", ""))
        fname = f"ctp-original-{family}.jpg"
        rel = f"images/{slug}/{fname}"
        url = f"{PAGES_BASE}/{rel}"
        print(f"  {family:12s} {slug[:72]}")
        if args.dry_run:
            continue
        seed = int(hashlib.sha256(slug.encode()).hexdigest()[:12], 16)
        img = render(family, seed)
        dest = STORE / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        img.save(dest, "JPEG", quality=86)
        variants = {}
        for vw in (800, 400):
            vname = f"ctp-original-{family}-{vw}.jpg"
            img.resize((vw, int(H * vw / W)), Image.LANCZOS).save(
                dest.parent / vname, "JPEG", quality=86)
            variants[str(vw)] = {"file": f"images/{slug}/{vname}",
                                 "pages_url": f"{PAGES_BASE}/images/{slug}/{vname}"}
        parts = {"credit": "CTP Magazine original artwork",
                 "license": "Original",
                 "source_url": "https://ctp-magazine.github.io/",
                 "source_label": "CTP Magazine"}
        fi.update_front_matter(str(p), url, parts)
        log[slug] = {"slug": slug, "title": fm.get("title", ""),
                     "status": "ok", "source": "ctp-original",
                     "fallback": "original_topic", "topic_family": family,
                     "file": rel, "pages_url": url, "license": "Original",
                     "credit": "CTP Magazine original artwork — Original",
                     "credit_parts": parts, "variants": variants,
                     "date_checked": time.strftime("%Y-%m-%d")}
        made += 1
    if made:
        fi.save_log(log)
    print(f"original-topic-images: attached={made} "
          f"imageless_md_remaining={len(cands)-made}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

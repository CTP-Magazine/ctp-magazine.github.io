# Themes & Masthead

The Magazine carries 65 themes: 59 shared across the CTPVerse plus 6 L-Files themes. A theme is a named set of colors and shades — page, text, headings, links, surfaces, borders, and the CTP box colors — written as a block in `assets/css/main.css` and switched by setting a `data-theme` attribute on the page.

## The masthead

- **CTP box:** 64 pixels square, in Orbitron bold at 19 pixels with a little space between the letters — identical on every CTPVerse site that carries the text box.
- **Site title:** Orbitron bold, 30 pixels, letters spaced 3 pixels apart, all capitals. Its color comes from the theme, with per-theme overrides in the stylesheet where the theme color alone gives the wrong result.
- **Tagline:** "Space, consciousness, and the beyond — curated daily from around the internet. Your Gateway into the C-domain."
- **Sign-in / Join:** buttons in the masthead top-right that do nothing yet (they link to `#`) — they will point at Club CTP sign-in when the back end lands. Beside them, a note line: "One login across the CTPVerse · Club CTP", linking to `https://club-ctp.github.io/`.

## The contrast rule

In every theme the CTP box is the negative of the site title — dark title, light box or the reverse — except `ctpeteams` and `ctpenn`, where the box is the same color as the title with black letters: blue `#5ED0F0` in ctpeteams, orange `#F0A75E` in ctpenn. The titles in those two themes are the same colors. FIN-DSP is exempt from the box rule (its box holds its own logo image).

All 65 themes were rendered and checked December 5: 63 pass at 4.5:1 contrast or better; two are weak but legible (Club CTP Medium Dark 3.71:1, CTP Space Cadet Medium 4.31:1).

An open question from December 5: making the Magazine title black-or-white by contrast. OMNI's masthead changed color issue to issue, matched to its cover art — never one fixed color. The recommendation recorded is to keep the colored title with the negative box; the decision is still open.

## Where the theme lists live

On the Magazine, the theme list lives in **two** places, and both must be updated together when a theme is added, renamed, or recolored:

1. The dropdown options in `layouts/partials/header.html` — every `<option>` must sit inside the `<select>`.
2. The valid-theme list in `layouts/partials/head.html` — a short script that runs before the page first paints, reading the reader's saved theme from the browser and applying it so the page never flashes the wrong colors.

The Magazine's `static/js/main.js` applies the picked theme (saved under the key `ctp-magazine-theme`) without a second validation list, so there is no third list to keep in sync here. On sites that do carry the validating JavaScript, the lists live in three places (dropdown, script, pre-paint) — the same rule, one more location.

The default theme is `eos` (CTP-EOS Cynamic).

## The docs theme bridge

This book follows the site's 65 themes through a bridge, not a rebuild:

- `docs/themes.css` — generated from the site stylesheet by `docs/extract-themes.py` (run it again whenever a theme is added, renamed, or recolored).
- `docs/ctpverse.css` — the book's own styling, with its colors mapped onto the site's colors.
- `docs/ctpverse-theme.js` — reads the site's saved theme from the browser (same origin) and applies it to the book; adding `?theme=<key>` to the address previews a theme without saving it.

The book still looks like a book — only the colors follow. Nothing on the book page is fixed or sticky: the masthead, nav and sidebar scroll away with the page. The nav bar is black in every site theme, light ones included, and the book's menu bar does the same, with near-white text set directly for that reason — never put a theme color on the menu-bar title or icons.

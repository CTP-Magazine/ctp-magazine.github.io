# Homepage & Modules

## The hero rotator

The homepage hero is a rotator built into `layouts/index.html` and driven by `static/js/hero.js`. Eight slides, in order:

| # | Image | Links to | Credit |
|---|---|---|---|
| 1 | Cosmo St. George disc | `/topics/ufos-uaps/` | Glowing disc near St. George · UFOs Around the World, Cosmo Special 1974 · Scans via @badtaste_books |
| 2 | L-Files banner | `/l-files/` | The L-Files · The LinkedIn archive |
| 3 | Gum 10 and Gum 11 nebulae | ESO (new tab) | ESO · CC BY 4.0 |
| 4 | The Helix Nebula | NASA/JPL (new tab) | NASA/JPL-Caltech · Public domain |
| 5 | Andromeda Galaxy | NASA/JPL (new tab) | NASA/JPL-Caltech · Public domain |
| 6 | Artemis I — Orion and the Moon | NASA (new tab) | NASA · Public domain |
| 7 | Artemis I — Earth and Moon | NASA (new tab) | NASA · Public domain |
| 8 | Aurora over Earth's limb, from the ISS | NASA (new tab) | NASA · Public domain |

The Cosmo St. George red disc is the first slide (December 6). The L-Files banner moved to second; nothing was removed.

The slides dissolve into each other, moving to a random next slide every 11 seconds, pausing when the tab is hidden, and standing still for readers who prefer reduced motion. The homepage hero has no prev/next arrows — arrows belong to the topic rotator only.

Every hero picture is a true 16:9 cover crop: 1920×1080, with an 800×450 version for phones. Slides that are not showing load nothing until their turn comes, so a phone on slow data does not download seven pictures it never sees. Hero pictures are never letterboxed — no black bars, no blurred fill. One wart: the width and height labels in `layouts/index.html` for slides 3–8 still carry the original source dimensions (for example 1920×1920 for the Helix), not the actual 1920×1080 file dimensions.

## The per-topic hero rotator

Each topic has its own hero, driven by `layouts/partials/topic-hero-rotator.html`. On a topic page only that topic's picture shows — a single slide, no arrows, no auto-advance. On the topics index (`/topics/`) all 20 show, starting on a random one, with prev/next arrows and the same 11-second auto-advance. Each slide links to its topic page; only the slide showing is clickable.

Topic heroes live in `static/assets/topics/<slug>/` — one folder per topic, a `hero.jpg` and a smaller `hero-800.jpg` in each. All 20 folders have both files, every `hero.jpg` 1920×1080 and every `hero-800.jpg` 800×450. No text on the slides: no credit or caption overlaid, and the pictures carry no baked-in words, letters or symbols (Resofactor's rule, December 4).

## Banner modules

One line in the header only, the banner in the body, no body text. The banner spans the full module — no padding inside the module around the banner. The modules keep their normal gap between each other; banner modules are not attached to the module below. Headers use the Club CTP lettering (Tahoma 12px, letters spaced .07em).

## CTP Ads and CTPVerse Sites

- **CTP Ads** (left sidebar): one tall-banner rotator module, always directly above the CTPVerse Sites module. Six CTP-EOS banners (308×1276, Orbitron Bold), sponsor and non-sponsor versions of three taglines (the extraterrestrial / non-human / higher-consciousness operating system from C-domain), random starting slide, dissolving to a random other banner every 6 seconds.
- **CTPVerse Sites:** a rotating picture link to the CTPVerse Dashboard, driven by `static/js/sites-rotator.js`. Sister sites only — never Grind Ridder products, never anything else.

## Sidebar anatomy

**Left sidebar** (`layouts/partials/sidebar-left.html`), in order:

1. **CTP Magazine Organization** — the org logo, linked to `github.com/CTP-Magazine`.
2. **Main Menu** — Home, Magazine Releases, Topics, About the Magazine, Syndicate With Us, Club CTP, Tags, Ecosystem, Dev Record.
3. **The L-Files / Memoirs of Drazen** — shown only on `/l-files/` pages.
4. **Topics** — "All Topics" plus all 20 topics in alphabetical order.
5. **The Science · CTP Sci** — the science module (Chapter 4).
6. **CTP Ads** — the tall-banner rotator above.
7. **CTPVerse Sites** — the sites rotator above.

**Right sidebar** (`layouts/partials/sidebar-right.html`), in order:

1. **CTP Music** — the laut.fm player with a station toggle.
2. **Photo of the Edition** — the aurora-over-Earth's-limb NASA photo.
3. **Magazine Status** — the live status table (Chapter 4).
4. **Visions from C-domain** — a carousel of 35 blue-chrome CE Entity artworks, with arrows, dots and an "Artwork N of 35" counter.
5. **Tags** — a hardcoded tag cloud: 6 topic links plus 7 keyword search tags that put the word into the title search box.
6. **CTPVerse LinkedIn Pages** — grouped links to about 25 LinkedIn company and showcase pages.
7. **Club CTP** — the membership explainer with the five tiers.
8. **Hashtags** — only on `/l-files/` pages or topic pages: the top 30 most-used hashtags.
9. **Support CTP — PayPal** — a donate button to `paypal.com/donate?business=ctpenergy@gmail.com`.

Standing rule: **the sidebar Tags module is not to be touched.** No comment in the repo says so; the rule is Resofactor's, recorded here so it survives.

## Footer

The footer is a single line: "CTP Magazine™ — Your Gateway into the C-domain." · Home · Legal (`/legal.html`) · Privacy Policy (`/privacy/`) · Contact `info@ctp-energy.com` · Media `media@ctp-energy.com` · right-aligned "Conscious Translational Physics · CTP Energy".

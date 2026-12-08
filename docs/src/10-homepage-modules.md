# Homepage & Modules

![The homepage on desktop: masthead, hero rotator, navigation, the left sidebar (Organization, Main Menu, CTPSci & C-domain, Existing Paradigm, The Science · CTP Sci), the centre column (hero, Browse the Topics, CTP-EOS and CTPETEAMS banners, From the Magazine, Latest Articles with search and List/Grid toggle) and the right sidebar (CTP Music, Photo of the Edition, Magazine Status, Visions from C-domain). Screenshot taken December 8, 2026.](assets/screenshots/homepage-desktop.jpg)

*The homepage, desktop. Left to right: the sidebar with the menu, the CTPSci & C-domain links and Existing Paradigm; the centre column with the hero, the topic browser, the banner modules and the Latest Articles cards; the right sidebar with the music player, the photo of the edition and the Magazine Status module. The hero rotator starts on a random slide, so the slide shown here is whatever came up — the Aurora over Earth's limb, in this render. Screenshot taken December 8, 2026.*

![The homepage on a phone: masthead, hero, navigation and the same modules stacked in one column. Screenshot taken December 8, 2026.](assets/screenshots/homepage-mobile.jpg)

*The homepage on a phone (390 pixels wide). The same page — masthead, hero, navigation and modules — stacked in one column, sidebars below the centre column. Nothing runs off the page. Screenshot taken December 8, 2026.*

## The hero rotator

The homepage hero is a rotator built into `layouts/index.html` and driven by `static/js/hero.js`. Twelve slides, in order:

| # | Image | Links to | Credit |
|---|---|---|---|
| 1 | Disc craft over palm trees (green-tinted) | `/topics/ufos-uaps/` | Disc craft over palm trees · Green-tinted capture |
| 2 | Paperboy, 1976 | `/topics/ufos-uaps/` | Paperboy, 1976 · Cigar-shaped UFO overhead · Artist's reconstruction · UFO Chronicles Podcast, Ep. 168 |
| 3 | Craft interior cabin | CTP Space Systems (new tab) | Craft interior cabin · CTP Space Systems |
| 4 | Glowing disc near St. George | `/topics/ufos-uaps/` | Glowing disc near St. George · UFOs Around the World, Cosmo Special 1974 · Scans via @badtaste_books |
| 5 | The L-Files | `/l-files/` | The L-Files · The LinkedIn archive |
| 6 | Gum 10 and Gum 11 nebulae | ESO (new tab) | ESO · CC BY 4.0 |
| 7 | The Helix Nebula | NASA/JPL (new tab) | NASA/JPL-Caltech · Public domain |
| 8 | Andromeda Galaxy | NASA/JPL (new tab) | NASA/JPL-Caltech · Public domain |
| 9 | Artemis I — Orion and the Moon | NASA (new tab) | NASA · Public domain |
| 10 | Artemis I — Earth and Moon | NASA (new tab) | NASA · Public domain |
| 11 | Aurora over Earth's limb, from the ISS | NASA (new tab) | NASA · Public domain |
| 12 | Triangles above Belgium | `/topics/ufos-uaps/` | Triangles above Belgium · The Belgian Wave, 1989–1990 · Artist's reconstruction |

The order changed December 7–8: the green disc and Paperboy went first, the cabin third, Cosmo fourth, the L-Files fifth, and the Belgian Wave twelfth. Nothing was removed.

The slides dissolve into each other, moving to a random next slide every 11 seconds, pausing when the tab is hidden, and standing still for readers who prefer reduced motion. The homepage hero has no prev/next arrows — arrows belong to the topic rotator only.

Every hero picture is a true 16:9 cover crop: 1920×1080, with an 800×450 version for phones. Slides that are not showing load nothing until their turn comes, so a phone on slow data does not download seven pictures it never sees. Hero pictures are never letterboxed — no black bars, no blurred fill. One wart: the width and height labels in `layouts/index.html` for slides 3–8 still carry the original source dimensions (for example 1920×1920 for the Helix), not the actual 1920×1080 file dimensions.

## The per-topic hero rotator

Each topic has its own hero, driven by `layouts/partials/topic-hero-rotator.html`. On a topic page only that topic's picture shows — a single slide, no arrows, no auto-advance. On the topics index (`/topics/`) all 34 show, starting on a random one, with prev/next arrows and the same 11-second auto-advance. Each slide links to its topic page; only the slide showing is clickable.

Topic heroes live in `static/assets/topics/<slug>/` — one folder per topic, a `hero.jpg` and a smaller `hero-800.jpg` in each. All 34 folders have both files, every `hero.jpg` 1920×1080 and every `hero-800.jpg` 800×450. No text on the slides: no credit or caption overlaid, and the pictures carry no baked-in words, letters or symbols (Resofactor's rule, December 4).

## The topic browser

A "Browse the Topics" module sits below the hero rotator on the homepage (all 34 topics) and above the List/Grid toolbar on every topic page, under the static hero (33 cards, the current topic excluded). Cards are a topic hero thumbnail plus the topic name, linking to the topic page. Six visible on desktop, three on mobile, left and right arrows scroll one page, reader-driven, no auto-advance, arrows dim and disable at the ends. Built in `layouts/partials/topic-browser.html`, styled in `assets/css/main.css`. Added December 8, 2026.

## Banner modules

One line in the header only, the banner in the body, no body text. The banner spans the full module — no padding inside the module around the banner. The modules keep their normal gap between each other; banner modules are not attached to the module below. Headers use the Club CTP lettering (Tahoma 12px, letters spaced .07em).

## CTP Ads and CTPVerse Sites

- **CTP Ads** (left sidebar): one tall-banner rotator module, always directly above the CTPVerse Sites module. Six CTP-EOS banners (308×1276, Orbitron Bold), sponsor and non-sponsor versions of three taglines (the extraterrestrial / non-human / higher-consciousness operating system from C-domain), random starting slide, dissolving to a random other banner every 6 seconds.
- **CTPVerse Sites:** a rotating picture link to the CTPVerse Dashboard, driven by `static/js/sites-rotator.js`. Sister sites only — never Grind Ridder products, never anything else.

## Sidebar anatomy

**Left sidebar** (`layouts/partials/sidebar-left.html`), in order:

1. **CTP Magazine Organization** — the org logo, linked to `github.com/CTP-Magazine`.
2. **Main Menu** — Home, Magazine Releases, Topics, About the Magazine, Syndicate With Us, Club CTP, Tags, Site Manual, Ecosystem, Dev Record.
3. **CTPSci & C-domain** — 34 links in the form "CTP: Topic" to the /ctpsci/ anchors (Chapter 4). Added December 8.
4. **The L-Files / Memoirs of Drazen** — shown only on `/l-files/` pages.
5. **Existing Paradigm** — "All Topics" plus all 34 topics in alphabetical order. Renamed December 8: this is the world-paradigm syndication — content from around the world that doesn't know about CTP.
6. **The Science · CTP Sci** — the descriptive science module, still there below Existing Paradigm.
7. **CTP Ads** — the tall-banner rotator above.
8. **CTPVerse Sites** — the sites rotator above.

**Right sidebar** (`layouts/partials/sidebar-right.html`), in order:

1. **CTP Music** — the laut.fm player with a station toggle.
2. **Photo of the Edition** — the aurora-over-Earth's-limb NASA photo.
3. **Magazine Status** — the live status table (Chapter 4).
4. **Visions from C-domain** — a carousel of 35 blue-chrome CE Entity artworks, with arrows, dots and an "Artwork N of 35" counter. The module title links to the new `/visions-from-c-domain/` section, which lists the entity articles as a gallery; the first article is CE Entity 25. Only the CE-25 slide links to its article until the other 34 are written.
5. **Tags** — a hardcoded tag cloud: 6 topic links plus 7 keyword search tags that put the word into the title search box.
6. **CTPVerse LinkedIn Pages** — grouped links to about 25 LinkedIn company and showcase pages.
7. **Club CTP** — the membership explainer with the five tiers.
8. **Hashtags** — only on `/l-files/` pages or topic pages: the top 30 most-used hashtags.
9. **Support CTP — PayPal** — a donate button to `paypal.com/donate?business=ctpenergy@gmail.com`.

Standing rule: **the sidebar Tags module is not to be touched.** No comment in the repo says so; the rule is Resofactor's, recorded here so it survives.

## Footer

The footer is a single line: "CTP Magazine™ — Your Gateway into the C-domain." · Home · Legal (`/legal.html`) · Privacy Policy (`/privacy/`) · Contact `info@ctp-energy.com` · Media `media@ctp-energy.com` · right-aligned "Conscious Translational Physics · CTP Energy".

![The footer on desktop: the single line — "CTP Magazine™ — Your Gateway into the C-domain. Home: ctp-magazine.github.io Legal Privacy Policy Contact: info@ctp-energy.com Media: media@ctp-energy.com" — with "Conscious Translational Physics · CTP Energy" at the right. Screenshot taken December 6, 2026.](assets/screenshots/footer-desktop.jpg)

*The footer, desktop. One line: the tagline, the home link, Legal and Privacy Policy, the two public contact addresses, and "Conscious Translational Physics · CTP Energy" at the right. Screenshot taken December 6, 2026.*

![The footer on a phone: the same line stacked, with the PayPal support button above it. Screenshot taken December 6, 2026.](assets/screenshots/footer-mobile.jpg)

*The footer on a phone (390 pixels wide). The same line, stacked — tagline, home, Legal, Privacy Policy, contact, media — with the PayPal support button just above it. Screenshot taken December 6, 2026.*

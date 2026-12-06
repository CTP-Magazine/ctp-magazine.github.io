# The 20 Topics

The Magazine has twenty topics. Each one is a single file in `content/topics/` — a title, a description, and the rules for what belongs on its page — served at `/topics/<slug>/`.

## How a topic gets its articles

The feed list lives in `rss-feeds.md`: 24 sections, 220 feeds. When the engine writes an article, it stamps the article with a topic value taken from the feed's section. A topic page then shows:

- **Its own articles** — every article carrying its topic value, and
- **Cross-pool articles** — stories pulled in from the shared pools (the aggregator pool and the consciousness pool), but only from the feeds the page names, and
- **minus any excluded feeds.**

Five pages use a topic value that differs from their address: Near-Death Experiences reads `consciousness`, Physics & Preprints reads `physics`, Science & the Future reads `general`, Space & Astronomy reads `space`, UFOs & UAPs (CTPcraft) reads `ufo`.

The counts below are what a reader actually sees on each page, verified December 6, 2026 by replaying the page rules against the 760 articles on disk. The 20 pages together show 686 articles; the other 74 sit in the aggregator and general pools and are claimed by no page (Chapter 14).

![The topics index page on desktop: the topic hero rotator, then one module per topic — "ARCHAEOLOGY & ANCIENT HISTORY — 29 STORIES", "ARTS & CULTURE — 18 STORIES", "CONSCIOUSNESS — 69 STORIES" — each with a one-line description and a "Browse" link. Screenshot taken December 6, 2026.](assets/screenshots/topics-desktop.jpg)

*The topics index, desktop. Each module carries the topic's story count, a one-line description, and a link to the topic's own page. The counts here match the counts in this chapter — Archaeology 29, Arts & Culture 18, Consciousness 69 — because both were verified against the same articles. Counts move every twelve hours. Screenshot taken December 6, 2026.*

![The topics index page on a phone: the same modules stacked in one column. Screenshot taken December 6, 2026.](assets/screenshots/topics-mobile.jpg)

*The topics index on a phone (390 pixels wide). Same modules, stacked in one column. Screenshot taken December 6, 2026.*

## The twenty

### Archaeology & Ancient History — 29 articles

Archaeology and ancient history — digs, discoveries and the deep human past. Its own feeds (5): Archaeology Magazine, ScienceDaily — Fossils & Ruins, World History Encyclopedia, The Past, Biblical Archaeology Society. Plus aggregator stories from Google News — ancient civilizations and Google News — pyramids.

### Arts & Culture — 18 articles

Arts and culture — art, music, books, film and the life of the imagination. Its own feeds (6): Open Culture, The Marginalian, Colossal, Atlas Obscura, Public Domain Review, Boing Boing. No cross-pool.

### Consciousness — 69 articles

Consciousness science, mind and brain research, meditation, spirituality and the science beyond materialism. Near-death experiences have their own page. Its own feeds (21 across two sections): IANDS, Institute of Noetic Sciences, The Conversation — US, Aeon, PsyPost, ScienceDaily — Mind & Brain, Frontiers in Science, PLOS ONE, Lion's Roar, Tricycle, Waking Times, In5D, Ram Dass, Essentia Foundation, Galileo Commission, Windbridge Research Center, Frontiers in Psychology — Consciousness Research, Frontiers in Human Neuroscience, Frontiers in Neuroscience, Neuroscience News, On Being. The two NDE organisation feeds (IANDS, Institute of Noetic Sciences) are excluded here — their stories go to the Near-Death Experiences page. The shared consciousness pool holds 75 articles; this page shows 69 of them.

### Contemporary Spirituality — 57 articles

Spirituality and consciousness in the present day — practice, belief and the science beyond materialism. Its own feeds (3): Spirituality and Practice, Eckhart Tolle, Uplift Connect. Plus stories from the consciousness and aggregator pools, from Institute of Noetic Sciences, Lion's Roar, Tricycle, Waking Times, In5D, Ram Dass, Essentia Foundation, Galileo Commission, Windbridge Research Center, Frontiers in Psychology — Consciousness Research, Google News — spirituality, Google News — spiritual healing, and Bing News — spirituality. Only 9 articles carry this topic's own value; the other 48 come through the cross-pool.

### Energy & Sustainability — 19 articles

Energy and sustainability — power, renewables and building a world that lasts. Its own feeds (6): US Department of Energy — main news, ScienceDaily — Matter & Energy, CleanTechnica, Electrek, Renewable Energy World, PV Magazine. No cross-pool.

### Environment & Climate — 34 articles

The planet's climate and environment — Earth science, weather and the changing climate. Its own feeds (9): NASA Earth, NOAA — main news, Frontiers in Environmental Science, ScienceDaily — Earth & Climate, The Guardian — Environment, Mongabay, Carbon Brief, Grist, Phys.org — Earth News. Plus aggregator stories from Google News — extreme weather.

### Futurism & Transhumanism — 27 articles

Futurism and transhumanism — the shape of what's coming and the future of the human. Its own feeds (4): IEET, Future of Life Institute, Wait But Why, Next Big Future. Plus stories from the general and aggregator pools, from Futurism, Singularity Hub, and Google News — interstellar travel.

### Health & Wellness — 11 articles

Physical health, fitness, nutrition, sleep and exercise — the body, as reported. Its own feeds (3): CDC Online Newsroom, Bing News — yoga, STAT News. No cross-pool.

### Mindfulness — 38 articles

Meditation, awareness, stress, resilience and the psychology of well-being — the mind, as reported. Its own feeds (6): Bing News — meditation, Mindful.org, Calm Blog, Insight Timer Blog, Yoga Journal, Greater Good Science Center. Plus stories from the consciousness pool, from Frontiers in Psychology — Consciousness Research, Frontiers in Human Neuroscience, ScienceDaily — Mind & Brain, and PsyPost.

### Nature & Wildlife — 6 articles

The living world — wildlife, ecosystems, animals and plants, as reported. Its own feeds (2): Frontiers in Ecology and Evolution, ScienceDaily — Plants & Animals. No cross-pool.

### NBIC — 24 articles

NBIC — Nano, Bio, Information and Cognitive: the converging technologies. Its own feeds (7): National Nanotechnology Initiative (NNI), Nanowerk, PLOS Computational Biology, PLOS Biology, Frontiers in Computational Neuroscience, Frontiers in Bioengineering and Biotechnology, Frontiers in Nanotechnology. No cross-pool — its feeds are dedicated to NBIC only.

### Near-Death Experiences — 6 articles

Near-death experiences, as reported by the two NDE organisations with live feeds — IANDS and the Institute of Noetic Sciences. This page has no topic value of its own: it is fed by feed filter only, pulling the IANDS and Institute of Noetic Sciences stories out of the shared consciousness pool (3 each). The 75 in the pool is not the NDE count; 6 is.

### Oceans & Marine — 21 articles

Oceans and marine life — the seas, their creatures and the science of the deep. Its own feeds (6): Frontiers in Marine Science, Scripps Institution of Oceanography, MBARI, Hakai Magazine, Schmidt Ocean Institute, Deep Sea News. Plus stories from the environment-climate pool, from NOAA — main news.

### Paranormal & Psychic — 37 articles

The paranormal and the psychic — clairvoyance, telepathy, out-of-body experience and the unexplained, as reported. This page has **no dedicated feeds of its own** — the two candidate feeds both fail (Paracast still returns 403; the Scientific and Medical Network feed returns a web page, not a feed). It lives entirely on the cross-pool: Institute of Noetic Sciences plus Google News searches for clairvoyance, premonition, telepathy, extrasensory perception, out of body experience, telekinesis, crop circles, and healing crystals.

### Philosophy & Ethics — 21 articles

Philosophy and ethics — the big questions, argued in the open. Its own feeds (6): Philosophy Now, Daily Nous, 3 Quarks Daily, Stanford Encyclopedia of Philosophy, Internet Encyclopedia of Philosophy, Practical Ethics (Oxford). Plus stories from the consciousness pool, from Aeon.

### Physics & Preprints — 13 articles

Physics preprints and research news — arXiv papers, Physics World, Fermilab, Nature Physics and the journals. Its own feeds (11 across two sections): arXiv — Astrophysics (all), arXiv — Cosmology & Extragalactic, arXiv — Earth & Planetary, arXiv — Physics (all), arXiv — Quantum Physics, Frontiers — Astronomy and Space Sciences, Physics World, Fermilab News, Nature Physics, arXiv — High Energy Physics, Theory, arXiv — General Physics. Several arXiv feeds were failing with 403 Forbidden in the latest run (Chapter 2).

### Science & the Future — 95 articles

General science, futurism, deep tech and the shape of what's coming — the wider science story. Its own feeds (25): Phys.org — all science, ScienceDaily — all, Science Magazine — News, Nature, Live Science, ScienceAlert, MIT Technology Review, Ars Technica — Science, Futurism, Singularity Hub, IEEE Spectrum, Wired — Science, SciTechDaily, Nautilus, Big Think, New Scientist, Quanta Magazine, BBC Science & Environment, The Guardian — Science, Nature Communications, Scientific Reports, PNAS, Popular Science, Science News, Undark Magazine. No cross-pool. This is the largest topic on the site.

### Space & Astronomy — 77 articles

Spaceflight, astronomy, exoplanets, telescopes and the search for life beyond Earth — from NASA, ESA, ESO and the space press. Its own feeds (23 across two sections): NASA Breaking News, NASA Image of the Day, NASA — main news feed, NASA — International Space Station, NASA — Artemis, NASA — Technology, NASA Science — Photojournal, ESO News, Space.com, Universe Today, Phys.org — Space News, ScienceDaily — Space & Time, Astronomy Magazine, SpaceNews, EarthSky, AmericaSpace, Space Daily, Spaceflight Now, NASA Watch, Teslarati, Everyday Astronaut, Space Policy Online, Astronomy Now. No cross-pool.

### Technology & AI — 51 articles

Technology and artificial intelligence — computing, AI research and the machines we build. Its own feeds (12): arXiv — Computer Science, Artificial Intelligence (cs.AI), ScienceDaily — Computers & Math, The Verge, TechCrunch, The Register, ZDNet, OpenAI Blog, Google DeepMind Blog, The Decoder, The Gradient, Frontiers in Robotics and AI, Frontiers in Computer Science. Plus stories from the general pool, from MIT Technology Review, Ars Technica — Science, IEEE Spectrum, and Wired — Science.

### UFOs & UAPs (CTPcraft) — 33 articles

UFO and UAP sightings, disclosure, government records and the phenomena themselves — the evidence, as reported. Its own feeds (9 across two sections): The Black Vault — Document Archive, Liberation Times, MUFON, UFO Sightings Daily, The War Zone, Open Minds, UFO Joe, The Sol Foundation, Exopolitics. No cross-pool.

## Two mismatches to know about

- `rss-feeds.md` section 5 is headed "(17)" but its table holds 25 feed rows; the file's own summary confirms 25. The heading is stale.
- The feed list's prose names some aggregator feeds the topic pages do not actually use — Google News — archaeology and ancient history, further Futurism aggregators (transhumanism, longevity, cryonics, Mars/space colonization), and Google News — paranormal and psychic. The topic pages' feed filters do not include them, so those stories do not appear on those pages. The counts above follow the filters, which is what the site renders.

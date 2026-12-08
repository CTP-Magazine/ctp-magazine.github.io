# Sharing & Syndication

## ShareThis

Article pages carry ShareThis inline share buttons (`sharethis-inline-share-buttons`), loaded from `platform-api.sharethis.com` with property ID `6b144960738641c19e124292`, signed in as ctpenergy@gmail.com. The script loads only on syndicated article pages (`layouts/partials/scripts.html`).

The email button was dropped by Resofactor's call (December 5): email is in the expanded ShareThis menu, and the inline row stays at four buttons. His empty row was Brave Shields, confirmed. "1m Shares" is on with a minimum count of 10.

A privacy disclosure line for ShareThis is still owed: the exact wording is shown to Resofactor for approval before it is pushed.

## LinkedIn syndication (paused)

The plan, approved December 5, is to syndicate Magazine content into LinkedIn through the API:

- **Magazine-original pieces lead.** External feeds go out as curated links only (headline, one or two sentences, and the link — never full commercial text).
- **Allowlist: exactly 10 external feeds plus Magazine-original** (original does not count in the 10).
- **Maximum 2 posts a day**, checked every 6 hours.
- **Clearance classes:** full-text feeds (30) free with attribution; abstract-and-link feeds (8); excerpt-and-link feeds (182) headline plus a line, never full commercial text.
- **The relevance gate is a required part of the build** (Chapter 3).

The poster build is DONE as code only (Dec 7, 2026): `tools/linkedin-syndicate.py`
plus `data/linkedin-allowlist.yaml` are in the repo. It runs in DRY-RUN by
default and its live post is triple-gated — it refuses to post until the
Community Management API approval lands AND Resofactor approves a test post
AND an access token is configured. Nothing posts until then. The allowlist's
10 feeds are PROVISIONAL picks (Resofactor's Dec 5 picks were never written
down) and must be confirmed by him before anything posts. The workflow file
(`.github/workflows/linkedin-syndicate.yml`) is written locally only — the
GitHub token lacks workflow scope, so it goes in through the web UI (cafe step).
The build stays generic — never tied to the CTPIDM app.

### The LinkedIn app

The Magazine has its own LinkedIn app, "CTP Magazine" (App ID 266843158, Client ID `784aicvuhbbtar`), separate from the CTPIDM "CTP Disclosure Meter" app (ID 266822190). The Community Management API access request was submitted December 5 at 13:15: legal name CTP Energy, LLC; website `https://ctp-magazine.github.io/`; address 13013 Seminole Blvd, Largo, FL 33778, USA; primary use case Direct Advertiser; other use cases Page management and Page analytics. No confirmation number, no timeframe. The watch cron (`linkedin-api-decision-watch`, every 2 hours) covers both apps; as of December 5, no decision email had arrived for either.

### The company page

The CTP Magazine LinkedIn company page is live at `linkedin.com/company/ctp-magazine/` (ID 147073573, industry Periodical Publishing), with logo, banner and a 1,973-character description live. It is a company page, not a Showcase page — so Magazine content can be syndicated via the API into the page and drive traffic and followers back to the Magazine.

## Downloadable assets

The downloadable-assets repo is live at `github.com/CTP-Magazine/downloadable-assets` (public). It holds 20 lane subfolders mirroring the Magazine's original 20 topics, UFOs & UAPs (CTPcraft) first, each with a README. The first asset is `ufos-uaps/ufos-around-the-world-cosmo-special-1974/` — an asset README, the cover, and three sample interior pages.

Rights: "UFOs Around the World, Cosmo Special, 1974" is a commercial publication (Cosmo Publishing Co., Japan) under copyright — not public domain, not CC-BY. No public full scan of the 92 pages exists anywhere. The asset is excerpt and links only, stated plainly in the asset README. A full public posting of the 92 pages cannot be done on these rights findings.

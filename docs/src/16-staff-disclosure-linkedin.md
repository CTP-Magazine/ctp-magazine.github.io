# Staff, Disclosure, CTP Era & LinkedIn (December 19, 2026)

## Staff page

`/staff/` is in the Main Menu under **About the Magazine**, above Syndicate With Us. It carries a bold white Orbitron hero — **CTP MAGAZINE™ / STAFF** — with Aumurel (CE Entity 37) left and Lumirel right, then CTPIDM-style photo blocks: Resofactor, Founder; Richard Crucknol, Proofreader and Magazine Contact (media@ctp-energy.com); Aumurel, Chief Art Critic; Lumirel, News Anchor / Traffic Reporter. Every staff face asset is branded **CTP Magazine™** (plain Orbitron Bold, superscript TM, no bars/borders/shadow) — never CTPIDM™. Faces live in the Magazine's own `static/assets/staff/`, never hotlinked.

## CTP is Disclosure

Second in the Main Menu, under Home: `/ctp-is-disclosure/`. Lumirel is News Anchor / Traffic Reporter for CTP Magazine and the CTP is Disclosure Movement (Disclosure Reporter, NHIA). The page carries the Disclosure Reporting records and the full LinkedIn API traffic report (Overview / Posts / Followers / Demographics / Disclosure Meter / Site), read live as JSON from CTPIDM.

## CTP Era article

`/ctp-era-new-paradigm/` is the Magazine's own article (hero banner points to it), with the LinkedIn native video “Demonstration of CTP Energy” linked in *Gravity, Propulsion, and the Future of Space Travel* and the Miami UFO YouTube video embedded in *CTP Technologies Demonstrated*. Posted December 19, 2026 to Resofactor's personal LinkedIn (with sign-off), the CTP Magazine page, the CTP Energy page, and the CTPIDM showcase — always with the article's serving hero image, verified live first.

## LinkedIn operation

- **Hourly post** (08:00–19:59 ET): one Magazine article to the CTP Magazine LinkedIn page, newest unposted, core topics preferred, never twice, never without its serving image. Image download is curl-first with retries and byte verification (urllib truncates GitHub Pages bodies through the proxy — December 19, 2026); if one article's image still fails, the run moves to the next article and leaves the failed one un-seen for a later retry, instead of losing the hour.
- **Comment monitor** (hourly): rude/mockery/bad-faith comments on Magazine posts are deleted and the commenter blocked at Page level; neutral comments are left; no replies. The Comment Policy post has comments off.
- Every LinkedIn post carries the article's serving image or does not go out; verify the article page live first.

## Local page deploy — never rebuild the whole site for one page

The Magazine is ~25,000 pages; a full Hugo workflow build takes ~2.5 hours. For one page: build it locally with `tools/build-page-local.py` into the existing built shell and deploy that page file only, `[skip ci]` so no full rebuild queues. Pages is still `build_type: workflow`, so built files on `main` do not serve until a workflow deploy lands — say pushed-versus-live plainly, and verify the exact live URL before calling it done.

# OMNI Lineage & Beyond

The Magazine is the OMNI of the CTPVerse. OMNI's regular departments were: First Word, Communications, Forum, Earth / Life / Space / Mind, The Arts, Explorations, Continuum, feature articles, Fiction, Interview, Pictorials, Antimatter, Stars, Phenomena, Games, Last Word, Breakthroughs, UFO Update. This chapter records what the Magazine already parallels, what is still missing, how the missing sections are architected, and what the Magazine offers that OMNI never had.

## What we already parallel

| OMNI department | Magazine parallel |
|---|---|
| Continuum | The syndicated feed — 359 feeds, updating every 12 hours |
| Earth / Life / Space / Mind | The 34 topics |
| UFO Update | The UFO feed, plus the 8 tranches of live documents |
| Phenomena | Paranormal & Psychic |
| Stars | Space & Astronomy |

The CTPSci section is something OMNI never had: a science section that defines the phenomena in CTP terms and states what CTP contributes toward each one (Chapter 4).

## The eight missing sections

- **Fiction.** A third of every OMNI issue was original science fiction. William Gibson's "Burning Chrome" debuted there. The Magazine has no fiction section yet.
- **The Interview.** Long interviews; OMNI's were a signature department.
- **First Word / Last Word.** The opening and closing editorial columns, in the editor's voice.
- **Forum / Communications.** Readers' letters and debate.
- **Games.** OMNI's Games column was by Scot Morris.
- **The Arts.** Reviews of film, books, TV, music.
- **Pictorials.** Curated photo essays.
- **Antimatter.** Opinion and contrarian essays.

## The architecture: the split that governs everything

- **Static stays static.** Anything that is an article — fiction, an interview, an editorial, a review, a photo essay, an opinion piece — is a Hugo page on the Magazine. No back end needed. Buildable now.
- **Social lives in Club CTP.** Anything interactive — letters, debate, games discussion, comments — lives in the Club CTP app, never bolted onto the static site. The Magazine links to it; Club CTP links back.
- **One login — Club CTP is the auth.** Club CTP is the authentication layer for the whole CTPVerse, not the back end. The Magazine's sign-in buttons (currently pseudo, `href="#"`) point at Club CTP auth when it lands. One login across every site. The sites will have their own back ends — the Magazine may grow its own, and that is the likely direction — with Club CTP carrying the auth, not the whole back end.

## Where the eight sections live

| Section | Type | Home | Sourcing |
|---|---|---|---|
| Fiction | Static | `/fiction/` — Magazine-original short stories and novelettes, its own section page | Original submissions, permission-first and credited; public-domain classics can seed it |
| The Interview | Static | `/interviews/` — long interviews, Magazine-original articles | He conducts them (voice or written Q&A), one per cycle |
| First Word / Last Word | Static | `/editorial/` — editorial column, his voice | He writes it; First Word opens a cycle, Last Word closes it |
| The Arts | Static | Arts & Culture topic — reviews of film, books, TV, music | Magazine-original criticism, his call or a contributor's |
| Pictorials | Static | `/pictorials/` — curated photo essays | Public-domain / CC0 images only, same licence gate, relevance scorer applies |
| Antimatter | Static | `/opinion/` — opinion essays, clearly labelled opinion | Magazine-original; CTP positions in CTP language |
| Forum / Communications | Social | Club CTP Groups + Wall — a Magazine Readers group; selected letters published on the Magazine by editorial choice | Readers write in; the Magazine publishes the best |
| Games | Static + social | Puzzle posts on the Magazine (one per cycle, answers the next); discussion and leaderboard in Club CTP | Puzzles he picks or a contributor supplies |

## The social spine

- **Magazine (public face)** — reading. Every interactive prompt on the Magazine points into Club CTP: "Discuss this in Club CTP", "Write a letter", "Play and discuss".
- **Club CTP (membership + social)** — the hub. Wall, Groups, Messages, Network. The Magazine Readers group is where letters, debate and games live. Tiers: Explorer Free, Member $5, Premium $15, Patron $50, Founder's Circle custom.
- **CTPETEAMS (work)** — reached from Club CTP. The Magazine's editorial work runs here when it lands: fiction submissions, interview scheduling, review assignments, the editorial calendar. Teams of 2–3 or more.
- **CTPENN (people)** — reached from Club CTP. The contributor network: finding interviewees, experts and writers through AI-enabled introductions, visual nodal networking.

The loop: a reader finds the Magazine, joins Club CTP, discusses in the Readers group, and the people and the work flow into CTPENN and CTPETEAMS. The Magazine stays a fast static site and lets Club CTP carry the social side — but it may grow its own back end, and that is the likely direction. Club CTP is the auth; each site gets its own back end.

## Phases

- **Phase 1 — now, no back end needed:** Fiction, The Interview, First Word / Last Word, The Arts, Pictorials, Antimatter. Six Hugo sections, all Magazine-original content.
- **Phase 2 — when Club CTP auth lands:** Forum / Communications (Readers group live, selected letters published on the Magazine), Games interactivity (discussion + leaderboard in Club CTP).
- **Phase 3 — when CTPETEAMS and CTPENN are live:** editorial workflow on CTPETEAMS, contributor network on CTPENN.

## Beyond OMNI — what we offer that they never had

- **The science itself.** OMNI covered fringe science as curiosity. The Magazine is the public face of a specific science — CTP — with a lineage, a terminology, and a program (capital first, research second, craft third). The CTPSci section doesn't just define the phenomena, it states what CTP contributes toward each one.
- **The archive.** L-Files: 25,897 posts, Dec 2021–Dec 2026, a living archive of a real disclosure movement. OMNI had back issues; we have the whole record, searchable.
- **The live documents.** 521 declassified files across 8 UFO tranches, plus the UFO feed updating every 12 hours. OMNI's "UFO Update" was a column; ours is the documents themselves.
- **The living portal.** 359 feeds, 1,073 articles, updating every 12 hours. OMNI was monthly print; the Magazine is daily and alive.
- **The ecosystem.** OMNI was one magazine. The Magazine is one node in 12 sites — including an operating system (CTP-EOS), a team platform (CTPETEAMS), a nodal network (CTPENN), and a membership hub (Club CTP).
- **The social spine.** Membership tiers, a Readers group, teams, and AI-enabled introductions. OMNI's web version had forums; we have a social network with work and networking layers.
- **The manual and the Dev Record.** A full technical user manual for the site, and a public record of how it is built. OMNI never showed its own workings.

## Open decisions

These are Resofactor's call, recorded as open — not decided here:

1. Fiction sourcing: his own writing, outside submissions, public-domain classics, or all three?
2. Interview cadence: one per cycle, or one a month?
3. Games format: puzzles only, or competitions with a prize/credit?
4. Which of the six Phase 1 sections gets built first?

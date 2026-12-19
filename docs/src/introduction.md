# Introduction

CTP Magazine is the news portal of the CTPVerse — an active news portal with no staff. It is run by automation: the feed engine fetches, the image pipeline illustrates, the relevance gate checks, and the workflows publish, on a twelve-hour cycle, every day.

This book is the technical user manual for the whole site. It documents how each part works, where it lives in the repo, what it is allowed to do, and what is still missing — so that anyone operating the site, or picking it up later, can run it without guessing.

## How to use this book

Each chapter covers one system. Chapters 1–4 cover the core loop: what the Magazine is, how articles arrive, how images attach, and how articles, topics and the front page fit together. Chapter 5 accounts for all thirty-four topics. Chapters 6–8 cover the archive, sharing, and day-to-day operation. Chapters 9–10 cover the look of the site: themes, masthead, homepage and modules. Chapters 11–13 cover the rules that govern it: editorial policy, branding and legal, deployment. Chapter 14 lists the known gaps honestly.

## A note on numbers

Counts in this book were verified against the live site and the repo on December 8, 2026: 359 feeds, 1,073 articles on the live site, 932 with images. Counts move every twelve hours as the fetcher runs; the figures here are a dated snapshot, and each chapter says where to check the live number.

## Screenshots

Every walkthrough step in this book carries a screenshot of the screen it describes, taken December 8, 2026, desktop at 1280 pixels wide and phone at 390 pixels where the layout differs. The pictures live in the book's own folder (`docs/src/assets/screenshots/`), never hotlinked. Counts inside them — the article total in the status module, the story counts on the topics page — move every twelve hours, so each caption carries the date it was taken. A screenshot is a dated snapshot of the layout, not a live number: the live site is the authority for every count, so this book does not need a new commit when a count moves — only when the layout or the structure changes.

## The science in one paragraph

CTP is Conscious Translational Physics — the science of the C-domain, the non-physical layer of reality behind the physical one, and of the two additional fundamental forces physics has not yet accounted for. The Magazine covers the C-domain topics from across the CTPVerse — space, consciousness, near-death experiences, UFOs and UAPs — read through that lens. The science itself lives at CTP-EOS and the CTPVerse Dashboard.

## December 19, 2026 update

This manual was updated December 19, 2026. The Magazine now has a staff (Chapter 16) — it is no longer accurate to say “no staff”: Resofactor, Richard Crucknol, Aumurel and Lumirel are on `/staff/`, in the Main Menu under About the Magazine. **CTP is Disclosure** is second in the menu under Home, the **CTP Era** article is live with videos, and LinkedIn runs hourly posts plus an hourly comment monitor. Counts at update: 772 feeds; live `articles.json` 8,372 entries / 2,610 with images at last check, with 378 more images pushed and deploy queued (2,988 in repo HEAD). Verify live numbers on the served files, never from this book.
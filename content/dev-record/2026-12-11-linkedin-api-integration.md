---
title: "LinkedIn API integration — Magazine posts go out through the API"
date: 2026-12-11
summary: "The Magazine now posts to LinkedIn through its own API integration: a LinkedIn connector (custom.linkedin) built on the stored OAuth token, with post, delete and read operations, and the first Magazine post published through it. Also this week: five Singularity themes rolled out, feeds expanded to 544, articles.json reached 1,779, and the image backfill is in progress."
---

- LinkedIn API integration built for the Magazine: a connector (custom.linkedin) that calls api.linkedin.com with the stored OAuth access token, with post, delete and read operations (post, delete, me, org).
- The token is stored in secure storage and reaches the API through the connector's authenticated route. Direct requests to api.linkedin.com do not respond from this machine, but the connector's route reaches it, and the first posts went through.
- First post through the API: the Magazine intro post, published to the company page (147073573) on December 11, 2026, 2,967 characters, updated to current numbers — 34 topics, 544 feeds, 1,779 articles, 72 themes. Live at https://www.linkedin.com/feed/update/urn:li:share:7537276789681950720.
- A FIN-DSP test post went out through the API first and was deleted the same day via the API (204), because it was FIN-DSP content, not Magazine content. The Magazine page carries Magazine content only.
- A launch post is drafted (2,877 characters, saved as ctp-magazine-linkedin-launch-post-dec11.txt) explaining what happened: the Magazine is now on LinkedIn, how it will syndicate and post its content there, and how others can get covered — feeds, publications and Substack columnists, with full credit, via info@ctp-energy.com or the Syndicate page.
- The Magazine's own content now goes to LinkedIn through the API. The portal updates every twelve hours, and the best of it is posted to the company page.
- Also this week (December 10): five Singularity themes rolled out to the Magazine and its docs — cdomain-singularity, -light, -medium, -medium-dark, -dark.
- Feeds expanded to 544, with New Worlds Institute added. Articles.json reached 1,779.
- Image backfill in progress: 705 pages without images are being filled.
- Daily photo-grid fix pushed; the deploy did not go live and is still being chased.

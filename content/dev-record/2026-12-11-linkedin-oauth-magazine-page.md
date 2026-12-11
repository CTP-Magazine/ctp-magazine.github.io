---
title: "LinkedIn OAuth for the Magazine company page"
date: 2026-12-11
summary: "LinkedIn posting is set up for the CTP Magazine company page (147073573), so Magazine content now goes to LinkedIn: OAuth completed for the Magazine app (266843158), access token active with a two-month life, refresh token good for about a year, posting scopes confirmed, token stored in secure storage, and a LinkedIn API connector built for future posts. A first test post went out and was taken down the same day — it was FIN-DSP content, not Magazine content."
---

- LinkedIn OAuth completed for the CTP Magazine app (266843158, Client ID 784aicvuhbbtar). The app's Auth tab had no redirect URL registered, so LinkedIn's own OAuth token generator was used; it registered LinkedIn's redirect URL and ran the full three-legged flow. No client secret was involved.
- Magazine content now goes to LinkedIn. The point of the setup is to post the Magazine's own stories and coverage to the company page — Magazine content, not other CTPVerse projects.
- Access token obtained and active, created December 11, 2026, with a two-month life (5,184,000 seconds). A refresh token was issued, expiring in about one year.
- Scopes confirmed: r_basicprofile, r_organization_social, rw_organization_admin, w_member_social, w_organization_social. The Magazine app is approved for the Development Tier Community Management API.
- Company page 147073573 confirmed, with resofactor@gmail.com verified as an admin of the page.
- Token stored in secure storage, and a LinkedIn API connector (custom.linkedin) built, so Magazine posts can go out through the API. The API host api.linkedin.com does not respond to direct requests from this machine, but the connector's authenticated route reaches it.
- First API post published and removed the same day: a FIN-DSP test post went to the Magazine page and was taken down, because it was FIN-DSP content, not Magazine content. The post was deleted via the API (204).

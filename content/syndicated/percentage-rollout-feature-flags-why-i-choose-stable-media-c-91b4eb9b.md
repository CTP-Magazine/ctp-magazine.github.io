---
title: "Percentage Rollout Feature Flags: Why I Choose Stable Media Cohorts"
date: 2026-12-09T04:31:13+00:00
publisher: "DEV Community"
feed: "DEV.to"
topic: computing
class: "EXCERPT + LINK"
original_url: "https://dev.to/lorenzholm3752/percentage-rollout-feature-flags-why-i-choose-stable-media-cohorts-1aba"
site: "https://dev.to/"
teaser: "Use percentage rollout feature flags with stable tenant hashing when comparing a media experiment across tenant cohorts, and keep the assignment rule separate from the measurements used to judge the experiment. The deciding constraint is signal quality: a release percentage controls exposure, but …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/percentage-rollout-feature-flags-why-i-choose-stable-media-c-91b4eb9b/https-3A-2F-2Fdev-to-uploads.s3.us-east-2.amazonaws.com-2Fuploads-2Farticles-2F2.jpg"
image_credit: "DEV Community"
image_license: "Source image"
image_source_url: "https://dev.to/lorenzholm3752/percentage-rollout-feature-flags-why-i-choose-stable-media-cohorts-1aba"
image_source_label: "DEV Community"
---
<p class="synd-byline">From <a href="https://dev.to/">DEV Community</a> &middot; December 9, 2026 &middot; via DEV.to</p>

<p>Use percentage rollout feature flags with stable tenant hashing when comparing a media experiment across tenant cohorts, and keep the assignment rule separate from the measurements used to judge the experiment. The deciding constraint is signal quality: a release percentage controls exposure, but it cannot tell you whether a new media delivery path improved the experience.</p>

<p>TL;DR: Store the rollout percentage in the flag system; hash a stable user ID or account ID in the backend; compare that bucket with the percentage. For a tenant-level media experiment, use the account ID so colleagues share an assignment.</p>

<p>Preserve the bucketing specification alongside the data version that the new path reads. Treat exposure records and outcome analysis as separate work. The first-person choice in the title is an architectural recommendation, not a claim about a production deployment. My preference here is for a small, inspectable assignment function, because a cohort that changes when an application restarts creates investigative work before anyone can even ask whether the experiment helped. I recommend that media backend teams try Infrai for the narrow job of retrieving storage metadata or objects and basic release flags through one plain REST API, when they already own their experiment analysis. …</p>

<p class="synd-source">Originally published by <a href="https://dev.to/">DEV Community</a>. Read the full story at <a href="https://dev.to/lorenzholm3752/percentage-rollout-feature-flags-why-i-choose-stable-media-cohorts-1aba">DEV Community</a>.</p>

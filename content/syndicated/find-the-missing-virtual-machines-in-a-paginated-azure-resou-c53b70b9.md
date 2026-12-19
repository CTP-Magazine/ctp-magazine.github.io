---
title: "Find the missing virtual machines in a paginated Azure Resource Graph export"
date: 2026-12-19T02:57:15+00:00
publisher: "DEV Community"
feed: "DEV.to"
topic: science-the-future
class: "EXCERPT + LINK"
original_url: "https://dev.to/rana_usman_e7fc15b77fdd9d/find-the-missing-virtual-machines-in-a-paginated-azure-resource-graph-export-2j0a"
teaser: "Your Azure Resource Graph query returns exactly 1,000 virtual machines, and the inventory job reports success. If the response says 1,240 records matched, the export stopped early. I would check the response metadata and the query shape before changing the report or its access scope. Compare the pag"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/find-the-missing-virtual-machines-in-a-paginated-azure-resou-c53b70b9/https-3A-2F-2Fdev-to-uploads.s3.us-east-2.amazonaws.com-2Fuploads-2Farticles-2Fg.jpg"
image_credit: "DEV Community"
image_license: "Source image"
image_source_url: "https://dev.to/rana_usman_e7fc15b77fdd9d/find-the-missing-virtual-machines-in-a-paginated-azure-resource-graph-export-2j0a"
image_source_label: "DEV Community"

---
<p class="synd-byline">From DEV Community &middot; via DEV.to</p>

<p>Your Azure Resource Graph query returns exactly 1,000 virtual machines, and the inventory job reports success. If the response says 1,240 records matched, the export stopped early. I would check the response metadata and the query shape before changing the report or its access scope.</p>

<p>Compare the page count with the reported total</p>

<p>Take an illustrative inventory across two subscriptions. Keep the subscription scope, caller and filters the same while you diagnose it. In the first REST response, inspect count , totalRecords and $skipToken . The first value is the number of rows in this page. The second is the number that matched the query. If the first page has 1,000 rows, 1,240 matched, and a continuation token was returned, the client still has a page to retrieve…</p>

<p class="synd-source">Originally published by DEV Community. Read the full story at <a href="https://dev.to/rana_usman_e7fc15b77fdd9d/find-the-missing-virtual-machines-in-a-paginated-azure-resource-graph-export-2j0a">DEV Community</a>.</p>

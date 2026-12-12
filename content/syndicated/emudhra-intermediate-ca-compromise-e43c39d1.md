---
title: "eMudhra Intermediate CA Compromise"
date: 2026-10-24T05:00:00+00:00
publisher: "Gentoo"
feed: "Gentoo"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://www.gentoo.org/news/2026/10/24/emudhra-intermediate-ca-compromise.html"
site: "https://www.gentoo.org/"
teaser: "On 2026-10-20, it has been disclosed that the private keys of eight eMudhra intermediate CA certificates have been compromised. These keys can be used to issue forged CA certificates that would be considered fully trusted by the affected software, and therefore could be used to perform …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/emudhra-intermediate-ca-compromise-e43c39d1/Aerial-view-of-Belmont-Intermediate-School.jpg"
image_credit: "Duncnbiscuit"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AAerial_view_of_Belmont_Intermediate_School.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.gentoo.org/">Gentoo</a> &middot; October 24, 2026 &middot; via Gentoo</p>

<p>On 2026-10-20, it has been disclosed that the private keys of eight eMudhra intermediate CA certificates have been compromised. These keys can be used to issue forged CA certificates that would be considered fully trusted by the affected software, and therefore could be used to perform man-in-the-middle attacks.</p>

<p>Importantly, the vulnerability can also affect software self-update processes that use TLS verification as the only security measure, with an attempt to upgrade the system leading to it being compromised. The standard Gentoo configuration mitigates this risk, as both the ebuild repository updates and binary package downloads are secured using OpenPGP keys.</p>

<p>A malicious third party may be able to intercept update requests, but Portage will reject any tampered packages or metadata. The baseline remediation is to upgrade to &gt;=app-misc/ca-certificates-20260816.3.125. However, some packages are using bundled certificate stores and require separate remediation.</p>

<p>In some cases the bundled certificates are updated automatically, in others, the relevant packages will need to be upgraded. We are actively tracking the affected packages in bug 984601, and releasing fixed versions to Gentoo stable ASAP. We are also looking into forcing the use of the system certificate store in more packages, per our unbundling policy.</p>

<p>Please note that …</p>

<p class="synd-source">Originally published by <a href="https://www.gentoo.org/">Gentoo</a>. Read the full story at <a href="https://www.gentoo.org/news/2026/10/24/emudhra-intermediate-ca-compromise.html">Gentoo</a>.</p>

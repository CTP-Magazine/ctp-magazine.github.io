---
title: "Juan Pablo Ugarte: Cambalache Sponsor"
date: 2026-11-24T17:00:36+00:00
publisher: "Planet GNOME"
feed: "Planet GNOME"
topic: linux-open-source
class: "EXCERPT + LINK"
original_url: "https://blogs.gnome.org/xjuan/2026/11/24/cambalache-sponsor/"
site: "https://planet.gnome.org/"
teaser: "I am really excited to announce the 829 is sponsoring me to work on 830. Cambalache is a WYSIWYG (What You See Is What You Get) tool that allows you to create and edit user interfaces for Gtk 4 and 3 applications, one of these applications is 831, the next evolution of the world's leading …"
draft: false
---
<p class="synd-byline">From <a href="https://planet.gnome.org/">Planet GNOME</a> &middot; November 24, 2026 &middot; via Planet GNOME</p>

<p>I am really excited to announce the <a href="https://www.documentfoundation.org/" target="_blank" rel="noopener">Document Foundation</a> is sponsoring me to work on <a href="https://gitlab.gnome.org/jpu/cambalache" target="_blank" rel="noopener">Cambalache</a>.</p>

<p>Cambalache is a WYSIWYG (What You See Is What You Get) tool that allows you to create and edit user interfaces for Gtk 4 and 3 applications, one of these applications is <a href="https://www.libreoffice.org/" target="_blank" rel="noopener">LibreOffice</a>, the next evolution of the world&#x27;s leading free office suite and I will be working on porting Cambalache to MacOS with the goal of making a release by the end of the year.</p>

<p>Why MacOS?</p>

<p>Cambalache is a regular Python Gtk application that uses a custom Wayland compositor (Casilda) to embed windows in the workspace, unfortunately Wayland is not supported in MacOS out of the box but it should be possible to build it with some tweaking, Windows on the other hand not being Unix based would be much more difficult and probably require a different approach.</p>

<p>The plan</p>

<p>The plan is simple, get wayland and Casilda (Issue <a href="https://gitlab.gnome.org/jpu/casilda/-/work_items/22" target="_blank" rel="noopener">#22</a>) working first and then Cambalache (Issue <a href="https://gitlab.gnome.org/jpu/cambalache/-/work_items/161" target="_blank" rel="noopener">#161</a>), once everything is working we should be able to create a nice installer for users to download.</p>

<p>Follow me in Mastodon <a href="https://mastodon.social/@xjuan" target="_blank" rel="noopener">@xjuan</a> to get news about the progress of the port in the following weeks.</p>

<p>cheers!!</p>

<p class="synd-source">Originally published by <a href="https://planet.gnome.org/">Planet GNOME</a>. Read the full story at <a href="https://blogs.gnome.org/xjuan/2026/11/24/cambalache-sponsor/">Planet GNOME</a>.</p>

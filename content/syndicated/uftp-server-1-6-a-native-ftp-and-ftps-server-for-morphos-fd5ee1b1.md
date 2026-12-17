---
title: "uFTP Server 1.6: a native FTP and FTPS server for MorphOS"
date: 2026-12-11T12:57:52+00:00
publisher: "AmigaBlogs"
feed: "AmigaBlogs"
topic: amiga
class: "EXCERPT + LINK"
original_url: "https://amigablogs.net/feed/2026/12/uftp-server-16-native-ftp-and-ftps-server-morphos"
site: "https://amigablogs.net/"
teaser: "Ever wanted to copy files between your MorphOS machine and your PC or Mac without fiddling with USB sticks? Meet uFTP Server (uFTP-GUI), my new native MUI FTP server for MorphOS, with encryption (FTPS) built in. Share drawers from your Amiga with the other computers on your network, and see at a …"
draft: false
---
<p class="synd-byline">From <a href="https://amigablogs.net/">AmigaBlogs</a> &middot; December 11, 2026 &middot; via AmigaBlogs</p>

<p>Ever wanted to copy files between your MorphOS machine and your PC or Mac without fiddling with USB sticks? Meet uFTP Server (uFTP-GUI), my new native MUI FTP server for MorphOS, with encryption (FTPS) built in. Share drawers from your Amiga with the other computers on your network, and see at a glance who is connected and what they are doing.</p>

<p>It is a port of <a href="https://github.com/kingk85/uFTP" target="_blank" rel="noopener">uFTP 4.4.0 by Ugo Cirmignani</a>, wrapped in a friendly MUI window so you never have to touch a config file unless you want to.</p>

<p><a href="https://www.morphos-storage.net/?id=2468377" target="_blank" rel="noopener">Download uFTP-GUI 1.6 from MorphOS-Storage</a> (346 KB)</p>

<p><a href="https://www.morphos-storage.net/Network/Server/uFTP-GUI_1.6.png" target="_blank" rel="noopener"></a></p>

<p>Features</p>

<p>MUI window to add users, start and stop the server, and watch what is happening</p>

<p>Explicit FTPS (TLS 1.2 and 1.3), with a certificate created automatically on first start</p>

<p>Passwords are stored only as hashes (PBKDF2-SHA256)</p>

<p>Read-only users, and every user stays inside their own drawer</p>

<p>Automatic bans after too many failed logins, plus limits against flooding</p>

<p>MagicBeacon notifications when a user connects or gets banned</p>

<p>&quot;Public address&quot; setting with a handy &quot;Get&quot; button for servers behind a router</p>

<p>Can also run without the window, straight from the Shell</p>

<p>Getting started</p>

<p class="synd-source">Originally published by <a href="https://amigablogs.net/">AmigaBlogs</a>. Read the full story at <a href="https://amigablogs.net/feed/2026/12/uftp-server-16-native-ftp-and-ftps-server-morphos">AmigaBlogs</a>.</p>

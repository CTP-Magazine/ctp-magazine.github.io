---
title: "AmiBerry 8.6.0 released"
date: 2026-12-19T14:21:42+00:00
publisher: "Amiga Future"
feed: "Amiga Future (English)"
topic: amiga
class: "EXCERPT + LINK"
original_url: "https://www.amigafuture.de/app.php/newsportal/?ulg=en&news_id=43662"
site: "https://www.amigafuture.de/app.php/rss_en/"
teaser: "Author: AndreasM AmiBerry released in Version 8.6.0. Windows release binaries are signed with a Certum open source code signing certificate. See the Code signing policy: https://amiberry.com/code-signing-policy Highlights *On hosts with at least two CPU cores, 68020 to 68060 configurations at the …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/amiberry-8-6-0-released-d1b84280/Amiga-3000T-motherboard-with-annotations.jpg"
image_credit: "Podstawko"
image_license: "CC0"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AAmiga_3000T_motherboard_with_annotations.png"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.amigafuture.de/app.php/rss_en/">Amiga Future</a> &middot; December 19, 2026 &middot; via Amiga Future (English)</p>

<p>Author: AndreasM</p>

<p>AmiBerry released in Version 8.6.0.</p>

<p>Windows release binaries are signed with a Certum open source code signing certificate. See the Code signing policy: <a href="https://amiberry.com/code-signing-policy" target="_blank" rel="noopener">https://amiberry.com/code-signing-policy</a></p>

<p>Highlights</p>

<p>*On hosts with at least two CPU cores, 68020 to 68060 configurations at the &quot;fastest possible&quot; CPU speed run the CPU on its own thread, with the interpreter or the JIT. The chipset stays on the main thread. Other setups run on one thread as before: 68000/010, real or approximate * CPU speeds, cycle-exact modes, beam racing, PPC, freezer cartridges and the GDB server.</p>

<p>The &quot;Multi-threaded CPU&quot; checkbox in the CPU panel (cpu_threaded) is on by default; untick it to turn the CPU thread off. See Multi-threaded CPU (#2641, #2768, #2769, #2772, #2816)</p>

<p>* New FPU core setting: Automatic, Host (64-bit host doubles) or Exact (80-bit extended precision, like a real 68881/68882/68040/68060). Automatic picks Exact unless the JIT FPU is on. Exact also works with the JIT, and on ARM64 the JIT compiles the common FPU instructions for it (see Performance) (#2643, #2708, #2718)</p>

<p class="synd-source">Originally published by <a href="https://www.amigafuture.de/app.php/rss_en/">Amiga Future</a>. Read the full story at <a href="https://www.amigafuture.de/app.php/newsportal/?ulg=en&amp;news_id=43662">Amiga Future</a>.</p>

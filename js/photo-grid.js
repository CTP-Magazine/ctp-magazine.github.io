/* From the Magazine — live rotating photo grid.
   Each of the 9 grid cells flips on its OWN independent random timer
   (no shared clock, no fixed order, no lockstep): a cell fades out
   while rotating slightly — KDE-desktop style — swaps to a new random
   image, then fades/rotates back in. Every flip draws from the whole
   site's image pool: the ~700 article images in articles.json plus
   the hero rotation. The next image is preloaded before the fade
   starts, so there is never a blank flash, and no image already
   showing in another visible cell is ever picked. Links follow the
   image: article images link to their local /syndicated/ page,
   hero images keep their own link (topic page or source). */
(function () {
  var grid = document.querySelector('.strip-grid');
  if (!grid) return;
  var cells = Array.prototype.slice.call(grid.querySelectorAll('a'));
  if (cells.length < 2) return;

  var reduceMotion = window.matchMedia &&
    window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Flip timing: each cell re-rolls its own delay after every flip,
     so flips land at unpredictable, independent times across the grid. */
  function randomDelay() { return 9000 + Math.random() * 13000; }

  /* ---------- image pool ---------- */
  var pool = [];            /* { src, href, alt, external, key } */
  var visible = {};         /* canonical key -> true while shown in a cell */
  var reserved = {};        /* canonical key -> true while picked but not yet committed */

  /* Canonical identity for an image. The same photo can reach the pool
     under two different URLs — its full-size URL and its -800 variant
     (or an absolute vs a relative path) — and the initial grid cells
     carry the full-size URL in their img src while the pool carries the
     -800 variant. Without canonicalisation those are treated as two
     different images, so the same photo lands in two cells at once
     (the Cosmo-disc duplicate, Dec 7 2026). Stripping the -800 suffix
     and the scheme/host makes one photo one key. */
  function canonical(src) {
    if (!src) return '';
    var s = String(src).split('?')[0].split('#')[0];
    s = s.replace(/-800(\.[a-z0-9]+)$/i, '$1');
    s = s.replace(/-400(\.[a-z0-9]+)$/i, '$1');
    s = s.replace(/^https?:\/\/[^\/]+/i, '');
    s = s.replace(/^\.\//, '').replace(/^\//, '');
    return s.toLowerCase();
  }

  function addEntry(src, href, alt, external) {
    if (!src) return;
    var key = canonical(src);
    if (!key) return;
    for (var i = 0; i < pool.length; i++) {
      if (pool[i].key === key) return;
    }
    pool.push({ src: src, href: href || '#', alt: alt || '', external: !!external, key: key });
  }

  /* Hero pool, scraped from the live page (never hardcoded): every hero
     slide plus the grid's own initial cells. Uses the 800w variant where
     the slide offers one — a grid cell is only ~300px wide. */
  function pick800(srcset, fallback) {
    if (!srcset) return fallback;
    var parts = srcset.split(',');
    for (var i = 0; i < parts.length; i++) {
      var p = parts[i].trim().split(/\s+/);
      if (p.length > 1 && p[1] === '800w') return p[0];
    }
    return fallback;
  }
  function seedHeroPool() {
    var slides = document.querySelectorAll('.hero-slide');
    Array.prototype.forEach.call(slides, function (s) {
      var a = s.querySelector('a.hero-link');
      var img = s.querySelector('img');
      if (!a || !img) return;
      var full = img.getAttribute('data-src') || img.getAttribute('src');
      var set = img.getAttribute('data-srcset') || img.getAttribute('srcset');
      var href = a.getAttribute('href') || '#';
      addEntry(pick800(set, full), href, img.getAttribute('alt') || '',
        href.indexOf('http') === 0);
    });
    cells.forEach(function (cell) {
      var img = cell.querySelector('img');
      if (!img) return;
      var src = img.getAttribute('src');
      var srcEl = cell.querySelector('source');
      var href = cell.getAttribute('href') || '#';
      addEntry(pick800(srcEl && srcEl.getAttribute('srcset'), src), href,
        img.getAttribute('alt') || '', href.indexOf('http') === 0);
    });
  }

  /* MD5 (RFC 1321) — mirrors articles.js, so the local article slug
     matches the file on disk exactly. */
  function md5hex(input) {
    var K = [3614090360, 3905402710, 606105819, 3250441966, 4118548399, 1200080426, 2821735955, 4249261313, 1770035416, 2336552879, 4294925233, 2304563134, 1804603682, 4254626195, 2792965006, 1236535329, 4129170786, 3225465664, 643717713, 3921069994, 3593408605, 38016083, 3634488961, 3889429448, 568446438, 3275163606, 4107603335, 1163531501, 2850285829, 4243563512, 1735328473, 2368359562, 4294588738, 2272392833, 1839030562, 4259657740, 2763975236, 1272893353, 4139469664, 3200236656, 681279174, 3936430074, 3572445317, 76029189, 3654602809, 3873151461, 530742520, 3299628645, 4096336452, 1126891415, 2878612391, 4237533241, 1700485571, 2399980690, 4293915773, 2240044497, 1873313359, 4264355552, 2734768916, 1309151649, 4149444226, 3174756917, 718787259, 3951481745];
    var S = [7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22, 5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20, 4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23, 6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21];
    var utf8 = unescape(encodeURIComponent(input));
    var bytes = [];
    for (var i = 0; i < utf8.length; i++) bytes.push(utf8.charCodeAt(i));
    var bitLen = bytes.length * 8;
    bytes.push(0x80);
    while (bytes.length % 64 !== 56) bytes.push(0);
    for (var j = 0; j < 8; j++) bytes.push((bitLen / Math.pow(2, j * 8)) & 0xFF);
    function rol(v, n) { return (v << n) | (v >>> (32 - n)); }
    var a0 = 0x67452301, b0 = 0xefcdab89, c0 = 0x98badcfe, d0 = 0x10325476;
    for (var off = 0; off < bytes.length; off += 64) {
      var M = [];
      for (var k = 0; k < 16; k++) M[k] = bytes[off + k * 4] | (bytes[off + k * 4 + 1] << 8) | (bytes[off + k * 4 + 2] << 16) | (bytes[off + k * 4 + 3] << 24);
      var A = a0, B = b0, C = c0, D = d0;
      for (var k = 0; k < 64; k++) {
        var F, g;
        if (k < 16) { F = (B & C) | (~B & D); g = k; }
        else if (k < 32) { F = (D & B) | (~D & C); g = (5 * k + 1) % 16; }
        else if (k < 48) { F = B ^ C ^ D; g = (3 * k + 5) % 16; }
        else { F = C ^ (B | ~D); g = (7 * k) % 16; }
        F = (F + A + K[k] + M[g]) | 0;
        A = D; D = C; C = B;
        B = (B + rol(F, S[k])) | 0;
      }
      a0 = (a0 + A) | 0; b0 = (b0 + B) | 0; c0 = (c0 + C) | 0; d0 = (d0 + D) | 0;
    }
    function hex(n) {
      var s = '';
      for (var i = 0; i < 4; i++) s += ('0' + ((n >>> (i * 8)) & 0xFF).toString(16)).slice(-2);
      return s;
    }
    return hex(a0) + hex(b0) + hex(c0) + hex(d0);
  }
  function articleSlug(title, link) {
    var base = String(title).toLowerCase().replace(/[^a-z0-9]+/gu, '-').replace(/^-+/, '').replace(/-+$/, '');
    base = base.slice(0, 60).replace(/-+$/, '');
    if (!base) base = 'story';
    return base + '-' + md5hex(String(link)).slice(0, 8);
  }

  /* Grid-variant pick for the article pool (Dec 7 2026): articles.json
     carries the full 1200px URL, but a grid cell is only ~300px wide
     (~170px on phones). Serve the -800 variant on desktop, the -400
     variant on narrow screens — never the full file. Falls back to the
     original URL when it has no image extension or is already a
     variant. Mirrors the hero pool's pick800 on desktop. */
  function gridVariant(url) {
    var m = String(url).match(/^(.*)\.(jpg|jpeg|png|webp)$/i);
    if (!m) return url;
    if (/-400$|-800$/.test(m[1])) return url;
    return m[1] + (window.innerWidth <= 800 ? '-400.' : '-800.') + m[2];
  }

  /* Article pool: every imaged article, linking to its local page. */
  function loadArticlePool() {
    fetch('/articles.json').then(function (r) {
      if (!r.ok) throw new Error('articles');
      return r.json();
    }).then(function (data) {
      var arr = Array.isArray(data) ? data : (data.articles || data.items || []);
      arr.forEach(function (a) {
        var img = a && a.image;
        if (!a || !a.image_usable || !img) return;
        var t = a.title || '';
        var u = a.url || a.link || '';
        if (!t || !u) return;
        addEntry(gridVariant(img), '/syndicated/' + articleSlug(t, u) + '/', t, false);
      });
      applyDailySet();
    }).catch(function () { /* hero-only pool keeps rotating */ });
  }

  /* ---------- daily set ---------- */
  /* The grid opens with the same 9 hardcoded heroes on every load, so it
     never looks fresh. Once the pool is in, swap all 9 cells to a
     date-seeded daily set: the same 9 images for everyone all day, a
     different 9 tomorrow. Seeded PRNG (mulberry32) so the set is
     deterministic for the date. */
  function dailySeed() {
    var d = new Date();
    return d.getFullYear() * 10000 + (d.getMonth() + 1) * 100 + d.getDate();
  }
  function mulberry32(a) {
    return function () {
      a |= 0; a = (a + 0x6D2B79F5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  var dailyApplied = false;
  function applyDailySet() {
    if (dailyApplied) return;
    if (pool.length < cells.length) return;
    dailyApplied = true;
    var rand = mulberry32(dailySeed());
    var shuffled = pool.slice();
    for (var i = shuffled.length - 1; i > 0; i--) {
      var j = Math.floor(rand() * (i + 1));
      var tmp = shuffled[i]; shuffled[i] = shuffled[j]; shuffled[j] = tmp;
    }
    var picks = [];
    var used = {};
    for (var k = 0; k < shuffled.length && picks.length < cells.length; k++) {
      var e = shuffled[k];
      if (used[e.key]) continue;
      used[e.key] = true;
      picks.push(e);
    }
    if (picks.length < cells.length) return;
    /* Preload all 9, then swap each cell once its image is in hand. */
    picks.forEach(function (next, idx) {
      var cell = cells[idx];
      if (!cell) return;
      reserved[next.key] = true;
      var pre = new Image();
      var done = false;
      function go() {
        if (done) return; done = true;
        doSwap(cell, next);
      }
      pre.onload = go;
      pre.onerror = function () { if (done) return; done = true; delete reserved[next.key]; };
      setTimeout(go, 8000); /* don't wait forever on a slow image */
      pre.src = next.src;
    });
  }

  /* ---------- flip engine ---------- */
  function currentSrc(cell) {
    var img = cell.querySelector('img');
    return img ? img.getAttribute('src') : null;
  }
  function pickNext() {
    if (!pool.length) return null;
    for (var tries = 0; tries < 25; tries++) {
      var e = pool[Math.floor(Math.random() * pool.length)];
      if (!visible[e.key] && !reserved[e.key]) {
        /* Claim it NOW. The pick used to stay unmarked until the swap
           committed (after the preload plus the 580ms fade), so two
           cells flipping near-simultaneously could pick the same image.
           Reserving at pick time closes that window. */
        reserved[e.key] = true;
        return e;
      }
    }
    return null; /* every candidate is on screen or claimed — skip this round */
  }

  function doSwap(cell, next) {
    var oldSrc = currentSrc(cell);
    function commit() {
      cell.setAttribute('href', next.href);
      if (next.external) {
        cell.setAttribute('target', '_blank');
        cell.setAttribute('rel', 'noopener');
      } else {
        cell.removeAttribute('target');
        cell.removeAttribute('rel');
      }
      var img = cell.querySelector('img');
      if (img) {
        img.setAttribute('src', next.src);
        img.removeAttribute('srcset');
        img.setAttribute('alt', next.alt);
      }
      var srcEl = cell.querySelector('source');
      if (srcEl) srcEl.parentNode.removeChild(srcEl);
      if (oldSrc) delete visible[canonical(oldSrc)];
      visible[next.key] = true;
      delete reserved[next.key];
    }
    if (reduceMotion) { commit(); return; }
    cell.classList.add('is-flipping');
    setTimeout(function () {
      commit();
      void cell.offsetWidth; /* apply the swap while invisible, then fade back in */
      cell.classList.remove('is-flipping');
    }, 580);
  }

  function flipCell(cell) {
    if (document.hidden) { schedule(cell); return; }
    var next = pickNext();
    if (!next) { schedule(cell); return; }
    /* Preload first — the fade only starts once the new image is in hand. */
    var pre = new Image();
    var settled = false;
    function release() {
      if (settled) return;
      settled = true;
      delete reserved[next.key];
      schedule(cell);
    }
    pre.onload = function () { if (settled) return; settled = true; doSwap(cell, next); schedule(cell); };
    pre.onerror = function () { release(); };
    /* Safety: a preload that never settles must not hold the image
       hostage forever — release the claim after 15s and move on. */
    setTimeout(release, 15000);
    pre.src = next.src;
  }

  /* Each cell runs its OWN timer chain: flip, re-roll a fresh random
     delay, flip again. No shared interval, no fixed order. */
  function schedule(cell) {
    setTimeout(function () { flipCell(cell); }, randomDelay());
  }

  /* ---------- start ---------- */
  cells.forEach(function (cell) {
    var src = currentSrc(cell);
    if (src) visible[canonical(src)] = true;
  });
  seedHeroPool();
  loadArticlePool();
  /* Fallback: if articles.json is slow or fails, apply the daily set from
     the hero pool instead of leaving the 9 hardcoded cells in place. */
  setTimeout(applyDailySet, 10000);
  cells.forEach(function (cell) { schedule(cell); });
})();

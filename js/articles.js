
/* Magazine Status — LIVE counts (Dec 20, 2026 permanent fix).
   Shell variants bake stale build-time numbers (220 feeds / 758
   articles seen live); every page loads this script, so update the
   module from /data/site/status.json (written each pipeline batch
   from rss-feeds.md + articles.json), falling back to counting
   articles.json directly. Runs whether or not the page has an
   article list, so every instance everywhere stays current. */
(function () {
  function fmt(n) { return Number(n).toLocaleString('en-US'); }
  function apply(feeds, total, imaged) {
    var f = document.getElementById('statusFeedsCount');
    var a = document.getElementById('statusArticleCount');
    if (f && feeds) f.textContent = fmt(feeds) + ' verified RSS feeds';
    if (a && total) a.textContent = fmt(total) + ' \u2014 ' + fmt(imaged) + ' with images';
  }
  function fromArticles() {
    fetch('/articles.json').then(function (r) { return r.json(); })
      .then(function (data) {
        var arr = Array.isArray(data) ? data : (data.articles || []);
        var imaged = arr.filter(function (e) { return e && e.image; }).length;
        apply(null, arr.length, imaged);
      }).catch(function () {});
  }
  fetch('/data/site/status.json', { cache: 'no-store' })
    .then(function (r) { if (!r.ok) throw new Error('status'); return r.json(); })
    .then(function (s) { apply(s.feeds, s.articles, s.with_images); })
    .catch(fromArticles);
})();


/* Magazine Status counts (Feeds, Articles) are baked in at build time by
   Hugo from the repo itself (rss-feeds.md, content/syndicated/,
   content/topics/) — no runtime fetch overwrites them. The old
   fetch-report.json fetch was removed: that report is per-run, not the
   verified total, and it kept clobbering the correct build-time number. */

/* Latest Articles — reads articles.json at runtime, renders cards newest
         first, with pagination and a title search over the loaded cards.
         The page size is not fixed: it fills the vertical space below the
         list, so the articles fill the site and the count scales
         dynamically with the viewport. */
      (function () {
        /* Start at the minimum and let the fit grow the page up to the
           stop point — starting big could render past the side columns
           before the first fit runs. */
        var PAGE = 2;
        var PAGE_DEFAULT = 10; /* stacked/mobile layout, where no fit applies */
        var PAGE_MIN = 2, PAGE_MAX = 60;
        var listEl = document.getElementById('articleList');
        /* Pages without the Latest Articles section (e.g. /legal.html) have
           no article list — the Magazine Status article count is baked in
           at build time, so nothing to fetch here. */
        if (!listEl) {
          return;
        }
        var prevBtn = document.getElementById('artPrev');
        var nextBtn = document.getElementById('artNext');
        var pageEl = document.getElementById('artPage');
        var listViewBtn = document.getElementById('artListView');
        var gridViewBtn = document.getElementById('artGridView');
        var searchEl = document.getElementById('artSearch');
        var topicMenu = document.getElementById('topicMenu');
        var tagCloud = document.getElementById('tagCloud');
        var topicLine = document.getElementById('artTopicLine');
        var all = [];
        var page = 1;

        /* List / Grid view — grid shows the articles two across as cards. */
        function setView(grid) {
          if (listEl) listEl.classList.toggle('grid-view', grid);
          if (listViewBtn) listViewBtn.classList.toggle('is-active', !grid);
          if (gridViewBtn) gridViewBtn.classList.toggle('is-active', grid);
          scheduleFit();
        }
        /* Auto page size — column balance (Dec 18, 2026): content
           items NEVER go past the left/right column, whichever is
           longer. The stop point is the longer sidebar's bottom (the
           left column alone in the two-column layout, where the right
           column drops below). The page size is fitted BOTH ways:
           grow by whole rows that fit in the gap (rounded DOWN), and
           shrink by whole rows when the centre column overshoots —
           the old grow-only fit left the list trailing past the rails
           whenever it started too big, the window shrank, the view
           changed, or card images loaded after the fit. Recomputed on
           resize, view/page/filter change, image load, and whenever
           a sidebar's height moves (column-balance.js caps the centre
           column at the same stop point as a hard backstop). */
        function colEl(cls) {
          return document.querySelector('.col-' + cls);
        }
        function colH(cls) {
          var el = colEl(cls);
          return el ? el.offsetHeight : 0;
        }
        function stopHeight() {
          var w = window.innerWidth || document.documentElement.clientWidth || 0;
          if (w <= 720) return 0; /* stacked — columns run in sequence */
          if (w <= 1080) return colH('left');
          return Math.max(colH('left'), colH('right'));
        }
        function centerHeight() {
          var el = colEl('center');
          if (!el) return 0;
          /* When column-balance.js has capped the centre column, its
             offsetHeight is the cap; scrollHeight is the full content
             height the fit has to bring back under the stop point. */
          return Math.max(el.offsetHeight, el.scrollHeight || 0);
        }
        function itemsPerRow() {
          var kids = listEl.children;
          if (!kids || kids.length < 2) return 1;
          return kids[0].offsetTop === kids[1].offsetTop ? 2 : 1;
        }
        function maxItemH() {
          var kids = listEl.children;
          var m = 0;
          for (var i = 0; i < kids.length; i++) {
            if (kids[i].offsetHeight > m) m = kids[i].offsetHeight;
          }
          return m;
        }
        /* Row pitch: the vertical space one row actually occupies,
           margins and grid gaps included — measured from the tops of
           two items in successive rows, so the fill math never
           under-counts and pushes the list past the stop point. */
        function rowPitch() {
          var kids = listEl.children;
          if (!kids || !kids.length) return 0;
          var top0 = kids[0].offsetTop;
          for (var i = 1; i < kids.length; i++) {
            if (kids[i].offsetTop > top0) return kids[i].offsetTop - top0;
          }
          return maxItemH();
        }
        function computePageSize() {
          var stopH = stopHeight();
          if (!stopH) return PAGE_DEFAULT;
          var kids = listEl.children;
          if (!kids || !kids.length) return PAGE;
          var h = rowPitch();
          if (!h) return PAGE;
          var perRow = itemsPerRow();
          var deficit = stopH - centerHeight();
          var size;
          if (deficit >= 0) {
            size = PAGE + Math.floor(deficit / h) * perRow;
          } else {
            size = PAGE - Math.ceil(-deficit / h) * perRow;
          }
          if (size > PAGE_MAX) size = PAGE_MAX;
          /* Whole rows only, never below the minimum. */
          size = Math.floor(size / perRow) * perRow;
          if (size < PAGE_MIN) size = PAGE_MIN;
          return size;
        }
        var fitTimer = null;
        function fitAndRender() {
          var seen = {};
          for (var i = 0; i < 8; i++) {
            var size = computePageSize();
            if (size === PAGE || seen[size]) break;
            seen[PAGE] = true;
            PAGE = size;
            render();
          }
          /* Hard guarantee: if the centre column still overshoots the
             longer sidebar, drop whole rows until it does not (or the
             minimum page is reached — column-balance.js then caps and
             scrolls the centre column at the stop point). */
          var stopH = stopHeight();
          var guard = 0;
          while (stopH && centerHeight() > stopH && PAGE > PAGE_MIN && guard++ < 40) {
            PAGE = Math.max(PAGE_MIN, PAGE - itemsPerRow());
            render();
          }
        }
        function scheduleFit() {
          if (fitTimer) clearTimeout(fitTimer);
          fitTimer = setTimeout(fitAndRender, 200);
        }
        window.addEventListener('resize', scheduleFit);
        window.addEventListener('load', scheduleFit);
        document.addEventListener('ctp:column-stop', scheduleFit);
        /* Card thumbnails load lazily and change card heights after the
           first fit — re-fit as they arrive (capture: load/error do
           not bubble). */
        listEl.addEventListener('load', scheduleFit, true);
        listEl.addEventListener('error', scheduleFit, true);
        if (document.fonts && document.fonts.ready) document.fonts.ready.then(scheduleFit);
        if (listViewBtn) listViewBtn.addEventListener('click', function () { setView(false); });
        if (gridViewBtn) gridViewBtn.addEventListener('click', function () { setView(true); });
        setView(true);
        /* Active topic filter ('' = all topics). Each article carries a
           `topic` from aggregate.py, so a topic returns exactly the
           stories from its own feeds — like MSN, each topic shows
           different stories. */
        var activeTopic = '';

        function field(a, names) {
          for (var i = 0; i < names.length; i++) {
            if (a[names[i]]) return a[names[i]];
          }
          return '';
        }
        /* MD5 (RFC 1321) — compact implementation, returns lowercase hex.
           Input is UTF-8 encoded first, so it matches Python
           hashlib.md5(s.encode('utf-8')).hexdigest(). */
        function md5hex(input) {
          var K = [3614090360,3905402710,606105819,3250441966,4118548399,1200080426,2821735955,4249261313,1770035416,2336552879,4294925233,2304563134,1804603682,4254626195,2792965006,1236535329,4129170786,3225465664,643717713,3921069994,3593408605,38016083,3634488961,3889429448,568446438,3275163606,4107603335,1163531501,2850285829,4243563512,1735328473,2368359562,4294588738,2272392833,1839030562,4259657740,2763975236,1272893353,4139469664,3200236656,681279174,3936430074,3572445317,76029189,3654602809,3873151461,530742520,3299628645,4096336452,1126891415,2878612391,4237533241,1700485571,2399980690,4293915773,2240044497,1873313359,4264355552,2734768916,1309151649,4149444226,3174756917,718787259,3951481745];
          var S = [7,12,17,22,7,12,17,22,7,12,17,22,7,12,17,22,5,9,14,20,5,9,14,20,5,9,14,20,5,9,14,20,4,11,16,23,4,11,16,23,4,11,16,23,4,11,16,23,6,10,15,21,6,10,15,21,6,10,15,21,6,10,15,21];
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
        /* Local article slug — mirrors tools/fetch-feeds.py slugify as the
           files on disk were written: title words (lowercased, runs of
           non-alphanumerics to '-', first 60 chars) plus the first 8 hex
           of the md5 of the RAW article link. Verified 760/760 against
           content/syndicated/. The local page is /syndicated/<slug>/. */
        function articleSlug(title, link) {
          var base = String(title).toLowerCase().replace(/[^a-z0-9]+/gu, '-').replace(/^-+/, '').replace(/-+$/, '');
          base = base.slice(0, 60).replace(/-+$/, '');
          if (!base) base = 'story';
          return base + '-' + md5hex(String(link)).slice(0, 8);
        }
        function localArticleUrl(a) {
          var t = field(a, ['title']);
          var u = field(a, ['url', 'link']);
          if (!t || !u) return '';
          return '/syndicated/' + articleSlug(t, u) + '/';
        }
        /* Front-door cap: arXiv preprints are 103 of 271 articles, so the
           default All Topics view would read like a pre-print dump. Cap
           arXiv at 4 cards in All Topics only; topic views are uncapped
           (a reader who chooses Physics wants preprints). */
        var ARXIV_CAP = 4;
        function isArxiv(a) {
          var s = String(field(a, ['feed', 'publisher', 'source']) || '').toLowerCase();
          return s.indexOf('arxiv') === 0;
        }
        function filtered() {
          var items = all;
          if (activeTopic) {
            items = items.filter(function (a) {
              return field(a, ['topic']) === activeTopic;
            });
          }
          var q = (searchEl.value || '').toLowerCase().trim();
          if (q) {
            items = items.filter(function (a) {
              return String(field(a, ['title'])).toLowerCase().indexOf(q) > -1;
            });
          }
          if (!activeTopic) {
            var n = 0;
            items = items.filter(function (a) {
              if (!isArxiv(a)) return true;
              if (n < ARXIV_CAP) { n++; return true; }
              return false;
            });
          }
          return items;
        }
        function render() {
          var items = filtered();
          var pages = Math.max(1, Math.ceil(items.length / PAGE));
          if (page > pages) page = pages;
          if (page < 1) page = 1;
          var start = (page - 1) * PAGE;
          var slice = items.slice(start, start + PAGE);
          listEl.innerHTML = '';
          if (topicLine) {
            topicLine.textContent = activeTopic
              ? 'Showing ' + activeTopic + ' — ' + items.length + ' article' + (items.length === 1 ? '' : 's')
              : 'Showing all topics — ' + items.length + ' articles';
          }
          if (!items.length) {
            var p = document.createElement('p');
            p.className = 'art-note';
            p.textContent = all.length
              ? (activeTopic ? 'No articles in ' + activeTopic + ' yet — check back soon.' : 'No articles match that search.')
              : 'No articles yet — check back soon.';
            listEl.appendChild(p);
          }
          slice.forEach(function (a) {
            var url = field(a, ['url', 'link']);
            /* Our own article page when we can derive it; the title and
               thumbnail link there (same tab). Only the "Read more at"
               link below goes out to the original source. */
            var local = localArticleUrl(a);
            var dest = local || url;
            var external = !local;
            var card = document.createElement('article');
            card.className = 'article-card';
            var meta = document.createElement('div');
            meta.className = 'a-meta';
            var src = field(a, ['source', 'feed', 'site']);
            var date = field(a, ['date', 'published', 'pubDate', 'updated']);
            var dateTxt = '';
            if (date) {
              var d = new Date(date);
              dateTxt = isNaN(d.getTime()) ? String(date) : d.toLocaleDateString(undefined, { year: 'numeric', month: 'short', day: 'numeric' });
            }
            meta.textContent = [src, dateTxt].filter(Boolean).join(' · ');
            card.appendChild(meta);
            /* Title first, full width, linking to our article page. */
            var h = document.createElement('h3');
            if (dest) {
              var link = document.createElement('a');
              link.href = dest;
              if (external) { link.target = '_blank'; link.rel = 'noopener'; }
              link.textContent = field(a, ['title']) || dest;
              h.appendChild(link);
            } else {
              h.textContent = field(a, ['title']);
            }
            card.appendChild(h);
            /* Thumbnail — floated left, linking to our article page too.
               Only when the article carries a cleared image URL
               (aggregate.py blanks the image field for uncleared sources,
               so a present image is always NASA public domain, ESO CC BY
               4.0, or a CC-BY journal figure). Text-only otherwise. */
            var thumb = field(a, ['image']);
            if (thumb && dest) {
              var tlink = document.createElement('a');
              tlink.className = 'a-thumb';
              tlink.href = dest;
              if (external) { tlink.target = '_blank'; tlink.rel = 'noopener'; }
              var timg = document.createElement('img');
              timg.src = thumb; timg.alt = field(a, ['title']) || '';
              timg.loading = 'lazy';
              var cred = field(a, ['image_credit']);
              if (cred) timg.title = 'Image: ' + cred;
              timg.onerror = function(){ tlink.style.display = 'none'; };
              tlink.appendChild(timg);
              card.appendChild(tlink);
            }
            var ex = field(a, ['excerpt', 'summary', 'description']);
            if (ex) {
              /* Excerpts arrive paragraph-separated ("\n\n") from the
                 aggregator — render each paragraph as its own <p> so a
                 card is never one unformatted wall. */
              String(ex).split(/\n\n+/).forEach(function (para) {
                para = para.trim();
                if (!para) return;
                var p = document.createElement('p');
                p.textContent = para;
                card.appendChild(p);
              });
            }
            if (url) {
              var more = document.createElement('a');
              more.className = 'a-more';
              more.href = url; more.target = '_blank'; more.rel = 'noopener';
              more.textContent = 'Read more at ' + (src || 'the original');
              card.appendChild(more);
            }
            listEl.appendChild(card);
          });
          if (prevBtn && nextBtn && pageEl) {
            var showPager = items.length > PAGE;
            prevBtn.style.display = showPager ? '' : 'none';
            nextBtn.style.display = showPager ? '' : 'none';
            pageEl.style.display = showPager ? '' : 'none';
            prevBtn.disabled = page <= 1;
            nextBtn.disabled = page >= pages;
            pageEl.textContent = 'Page ' + page + ' of ' + pages;
          }
        }
        function goToPage(n) {
          page = n;
          render();
          scheduleFit(); /* this page's cards may be taller than the last */
          var mod = document.getElementById('articles');
          if (mod && mod.scrollIntoView) mod.scrollIntoView({ block: 'start' });
        }
        if (prevBtn) prevBtn.addEventListener('click', function () { if (page > 1) goToPage(page - 1); });
        if (nextBtn) nextBtn.addEventListener('click', function () { goToPage(page + 1); });
        searchEl.addEventListener('input', function () { clearSearchTagHighlight(); page = 1; render(); scheduleFit(); });
        /* Topic filter — clicking a topic shows only that topic's stories
           (from the already-loaded articles.json; no new fetch). The
           link's href="#articles" still scrolls to the list; the handler
           only sets the filter and highlights the active topic. */
        /* Keep the Topics menu and the Tags cloud in step: whichever one
           the reader clicks, both show the same active topic. */
        function syncTopicHighlight() {
          var menus = [topicMenu, tagCloud];
          for (var m = 0; m < menus.length; m++) {
            if (!menus[m]) continue;
            var links = menus[m].querySelectorAll('a[data-topic]');
            for (var i = 0; i < links.length; i++) {
              links[i].classList.toggle('is-active', (links[i].getAttribute('data-topic') || '') === activeTopic);
            }
          }
        }
        function clearSearchTagHighlight() {
          if (!tagCloud) return;
          var links = tagCloud.querySelectorAll('a[data-search]');
          for (var i = 0; i < links.length; i++) {
            links[i].classList.remove('is-active');
          }
        }
        if (topicMenu) {
          topicMenu.addEventListener('click', function (ev) {
            var a = ev.target.closest ? ev.target.closest('a[data-topic]') : null;
            if (!a) return;
            activeTopic = a.getAttribute('data-topic') || '';
            syncTopicHighlight();
            clearSearchTagHighlight();
            page = 1;
            render();
            scheduleFit();
          });
        }
        /* Tags cloud — a topic tag works exactly like the Topics menu; a
           keyword tag puts that word in the title search box and filters
           by it. Either way the link's href="#articles" scrolls to the list. */
        if (tagCloud) {
          tagCloud.addEventListener('click', function (ev) {
            var a = ev.target.closest ? ev.target.closest('a') : null;
            if (!a) return;
            if (a.hasAttribute('data-topic')) {
              activeTopic = a.getAttribute('data-topic') || '';
              syncTopicHighlight();
              clearSearchTagHighlight();
            } else if (a.hasAttribute('data-search')) {
              activeTopic = '';
              searchEl.value = a.getAttribute('data-search') || '';
              syncTopicHighlight();
              clearSearchTagHighlight();
              a.classList.add('is-active');
            } else {
              return;
            }
            page = 1;
            render();
            scheduleFit();
          });
        }

        fetch('/articles.json')
          .then(function (r) { if (!r.ok) throw new Error('articles'); return r.json(); })
          .then(function (data) {
            var arr = Array.isArray(data) ? data : (data.articles || data.items || []);
            all = arr.slice().sort(function (a, b) {
              var da = new Date(field(a, ['date', 'published', 'pubDate', 'updated']) || 0).getTime() || 0;
              var db = new Date(field(b, ['date', 'published', 'pubDate', 'updated']) || 0).getTime() || 0;
              return db - da;
            });
            page = 1;
            render();
            if (window.requestAnimationFrame) {
              window.requestAnimationFrame(function () { fitAndRender(); });
            } else {
              fitAndRender();
            }
          })
          .catch(function () {
            listEl.innerHTML = '';
            var p = document.createElement('p');
            p.className = 'art-note';
            p.textContent = 'The latest articles are loading — please refresh in a moment.';
            listEl.appendChild(p);
          });
      })();
    
/* CTP Magazine docs — live status (dynamic, never hardcoded).
   On any docs page containing #ctp-live-status, fetches the site's own
   live data at page load (same origin) and renders current numbers:
   article index totals, imaged/imageless counts, top-100 coverage,
   newest article date, and key page availability. Refreshes every
   5 minutes and on the Refresh button. If a fetch fails it says so
   plainly instead of showing stale numbers. */
(function () {
    var mount = document.getElementById('ctp-live-status');
    if (!mount) return;

    function esc(s) {
        return String(s).replace(/[&<>"']/g, function (c) {
            return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
        });
    }
    function row(label, value) {
        return '<tr><td>' + esc(label) + '</td><td><strong>' + esc(value) + '</strong></td></tr>';
    }
    function fmt(n) { return Number(n).toLocaleString('en-US'); }

    function checkPage(path) {
        return fetch(path, { method: 'HEAD', cache: 'no-store' })
            .then(function (r) { return r.ok ? 'live (' + r.status + ')' : 'HTTP ' + r.status; })
            .catch(function () { return 'unreachable'; });
    }

    function render() {
        mount.innerHTML = '<p><em>Loading live status…</em></p>';
        var pages = ['/staff/', '/ctp-is-disclosure/', '/ctp-era-new-paradigm/', '/docs/16-staff-disclosure-linkedin.html'];
        var pageChecks = Promise.all(pages.map(checkPage));
        fetch('/articles.json', { cache: 'no-store' })
            .then(function (r) {
                if (!r.ok) throw new Error('articles.json HTTP ' + r.status);
                return r.json();
            })
            .then(function (data) {
                var a = Array.isArray(data) ? data : (data.articles || []);
                var imaged = a.filter(function (x) { return x && x.image; }).length;
                var top = a.slice(0, 100);
                var topImaged = top.filter(function (x) { return x && x.image; }).length;
                var newest = a.length && a[0].date ? a[0].date : 'unknown';
                return pageChecks.then(function (states) {
                    var html = '<table><thead><tr><th>Live check</th><th>Current value</th></tr></thead><tbody>';
                    html += row('Articles in live index', fmt(a.length));
                    html += row('With images', fmt(imaged) + ' (' + (a.length ? Math.round(1000 * imaged / a.length) / 10 : 0) + '%)');
                    html += row('Imageless backlog', fmt(a.length - imaged));
                    html += row('Newest 100 with images', topImaged + ' / ' + top.length);
                    html += row('Newest article date', newest);
                    pages.forEach(function (p, i) { html += row(p, states[i]); });
                    html += '</tbody></table>';
                    html += '<p><small>Fetched live from this site at ' + esc(new Date().toLocaleString()) +
                        ' — no hardcoded counts. Auto-refreshes every 5 minutes. ' +
                        '<button type="button" id="ctp-live-refresh">Refresh now</button></small></p>';
                    mount.innerHTML = html;
                    var btn = document.getElementById('ctp-live-refresh');
                    if (btn) btn.addEventListener('click', render);
                });
            })
            .catch(function (e) {
                mount.innerHTML = '<p><strong>Live status unavailable:</strong> ' + esc(e.message) +
                    '. Numbers are not shown rather than shown stale. ' +
                    '<button type="button" id="ctp-live-refresh">Retry</button></p>';
                var btn = document.getElementById('ctp-live-refresh');
                if (btn) btn.addEventListener('click', render);
            });
    }

    render();
    setInterval(render, 5 * 60 * 1000);
})();

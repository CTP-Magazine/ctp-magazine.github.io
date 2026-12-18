/* Column balance — centre content NEVER runs past the side columns.
   Resofactor's rule (Dec 18, 2026): content items on CTP Magazine never
   go past the left/right column, whichever is longer.

   How: the centre column's height is capped at the longer sidebar's
   height (desktop three-column layout), or at the left column's height
   in the two-column layout where the right column drops below. If the
   centre content is naturally shorter, the cap changes nothing and no
   scrollbar appears. If it is longer, the centre column scrolls inside
   itself — its bottom edge stays level with the longer sidebar and the
   footer follows immediately below, instead of the centre column
   trailing on past both rails. Same centre-scroll pattern the Visions
   gallery already uses. Mobile (single stacked column) is exempt: the
   columns run one after another, so there is nothing to run past.

   The homepage article pager (articles.js) additionally sizes its page
   to fill up to this same stop point, so on the homepage the cap is a
   backstop that normally never engages. */
(function () {
  var layout = document.querySelector('.layout');
  if (!layout) return;
  /* Visions / Expanding Visions already align their centre module with
     the rails by construction (absolute-positioned gallery scroller). */
  if (layout.classList.contains('layout-visions')) return;
  var left = layout.querySelector('.col-left');
  var center = layout.querySelector('.col-center');
  var right = layout.querySelector('.col-right');
  if (!left || !center) return;

  var lastStop = -1;
  var rafPending = false;

  function stopHeight() {
    var w = window.innerWidth || document.documentElement.clientWidth || 0;
    if (w <= 720) return 0; /* stacked single column — no cap */
    if (w <= 1080) return left.offsetHeight; /* right column is below */
    return Math.max(left.offsetHeight, right ? right.offsetHeight : 0);
  }

  function apply() {
    rafPending = false;
    var stop = stopHeight();
    if (!stop) {
      if (lastStop !== 0) {
        center.style.maxHeight = '';
        center.classList.remove('is-column-capped');
        lastStop = 0;
        document.dispatchEvent(new CustomEvent('ctp:column-stop'));
      }
      return;
    }
    if (stop === lastStop) return;
    lastStop = stop;
    center.style.maxHeight = stop + 'px';
    center.classList.add('is-column-capped');
    /* Let the homepage article pager re-fit to the new stop point. */
    document.dispatchEvent(new CustomEvent('ctp:column-stop'));
  }

  function schedule() {
    if (rafPending) return;
    rafPending = true;
    if (window.requestAnimationFrame) window.requestAnimationFrame(apply);
    else apply();
  }

  apply();
  window.addEventListener('resize', schedule);
  window.addEventListener('orientationchange', schedule);
  window.addEventListener('load', schedule);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(schedule);
  /* Sidebar heights move as their images/rotators load — track them.
     The sidebars sit in fixed-width grid tracks, so capping the centre
     can never change a sidebar's height: no feedback loop. */
  if (window.ResizeObserver) {
    var ro = new ResizeObserver(schedule);
    ro.observe(left);
    if (right) ro.observe(right);
  }
})();

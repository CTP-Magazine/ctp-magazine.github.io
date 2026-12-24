/* Column balance — centre NEWS never runs past lower right column modules.
   Resofactor rule Dec 24, 2026. Waits for shell-injected sidebars. */
(function () {
  function init() {
    var layout = document.querySelector('.layout');
    if (!layout || layout.classList.contains('layout-visions')) return false;
    var left = layout.querySelector('.col-left');
    var center = layout.querySelector('.col-center');
    var right = layout.querySelector('.col-right');
    if (!left || !center || !right) return false;
    var lastStop = -1, rafPending = false;
    function stopHeight() {
      var w = window.innerWidth || document.documentElement.clientWidth || 0;
      if (w <= 720) return 0;
      if (w <= 1080) return left.offsetHeight;
      return Math.max(left.offsetHeight, right.offsetHeight);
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
    if (window.ResizeObserver) {
      var ro = new ResizeObserver(schedule);
      ro.observe(left); ro.observe(right);
    }
    return true;
  }
  if (init()) return;
  var mo = new MutationObserver(function () { if (init()) mo.disconnect(); });
  mo.observe(document.documentElement, { childList: true, subtree: true });
  document.addEventListener('DOMContentLoaded', function () { if (init()) mo.disconnect(); });
  window.addEventListener('load', function () { if (init()) mo.disconnect(); });
})();

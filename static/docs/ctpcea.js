/* CTPCEA — CTP Conscious Energy Activator. Docs-local copy of the strip
   script used on the main sites (CTP Magazine, CTP-EOS, CTP-PSY, CTPVerse).
   Same 26 eye-slit strips, same "< >" arrows, same 10s rotator, same
   five-mode cycle on the existing CTPCEA button (no dropdown, no new
   button): narrow slit (default, unchanged) -> half -> full -> close
   (tight eyes, right in your face) -> dynamic (auto-morphs between the
   presentation layers, never turns itself off) -> off -> narrow ...
   The current mode persists in localStorage (ctpcea-size), shared with
   the main site on the same origin; readers who had the old ctpcea-off=1
   migrate to off.
   Half and full serve REAL assets cropped from the same OIG source as the
   slit (ctpcea-N-half.jpg / ctpcea-N-full.jpg, plus -800 mobile), centered
   on the slit band — switching size reveals real content, never a zoom of
   the slit. Close serves REAL tight-eyes crops of the same source
   (ctpcea-N-close-full.jpg / ctpcea-N-close-half.jpg, plus -800 mobile),
   cropped on that face's own eye centre with the eyes at the frame centre
   in every one, so crossfades don't jump. Dynamic steps through the five
   presentation layers (narrow, half, full, close-half, close-full) on the
   rotator's own tick, so the consciousness is always shifting. The docs
   strip keeps its lazy loading: strips beyond the active one carry their
   image in data-src / data-srcset and load just before they are shown;
   the state asset is applied at load time. */
(function(){
  var section = document.getElementById('ctpcea');
  var toggle = document.getElementById('ctpceaToggle');
  if(!section) return;
  var slides = [].slice.call(section.querySelectorAll('.ctpcea-slide'));
  if(slides.length < 2) return;
  var idx = Math.floor(Math.random() * slides.length);
  var timer = null;
  var reduceMotion = false;
  try{ reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches; }catch(e){}
  var STATES = ['narrow', 'half', 'full', 'close', 'dynamic', 'off'];
  var LABELS = { narrow: 'narrow slit', half: 'half size', full: 'full banner', close: 'close up — right in your eyes', dynamic: 'dynamic — always shifting', off: 'off' };
  /* A view is the rendered presentation: the height class and the image
     suffix. The close mode shows the tight eyes at full height; dynamic
     steps through all five views. */
  var VIEWS = {
    'narrow':     { cls: '',        suffix: '' },
    'half':       { cls: 'is-half', suffix: '-half' },
    'full':       { cls: 'is-full', suffix: '-full' },
    'close-half': { cls: 'is-half', suffix: '-close-half' },
    'close-full': { cls: 'is-full', suffix: '-close-full' }
  };
  var MORPH = ['narrow', 'half', 'full', 'close-half', 'close-full'];
  var mode = 'narrow';
  var morphIdx = 0;
  function currentView(){
    if(mode === 'dynamic') return VIEWS[MORPH[morphIdx]];
    if(mode === 'close') return VIEWS['close-full'];
    if(mode === 'off') return null;
    return VIEWS[mode];
  }
  /* Rotation: the incoming slide's view-specific image is swapped in
     while the slide is still hidden, then we wait for it to decode
     BEFORE starting the 1.2s crossfade — otherwise the slide fades in
     black/empty and the image pops in mid-fade (the visible "jump").
     A short timeout caps the wait so a slow image never stalls rotation.
     A generation token makes rapid arrow clicks safe: only the latest
     requested transition applies. */
  var showToken = 0;
  var pendingTarget = -1;
  function show(n){
    var token = ++showToken;
    var prev = slides[idx];
    var target = (n + slides.length) % slides.length;
    var next = slides[target];
    if(prev === next) return;
    pendingTarget = target;
    loadSlide(next);
    var view = currentView();
    if(view) setSlideAssets(next, view);
    var img = next.querySelector('img');
    var wait = Promise.resolve();
    if(img){
      var decoded = null;
      try{ decoded = img.decode(); }catch(e){ decoded = null; }
      var timeout = new Promise(function(res){ setTimeout(res, 1500); });
      wait = Promise.race([Promise.resolve(decoded).catch(function(){}), timeout]);
    }
    wait.then(function(){
      if(token !== showToken) return; /* superseded by a newer show() */
      pendingTarget = -1;
      idx = target;
      prev.classList.remove('is-active');
      next.classList.add('is-active');
      preloadStateAssets(next);
    });
  }
  function randomNext(){
    var pool = [];
    for(var i=0;i<slides.length;i++){ if(i!==idx && i!==pendingTarget) pool.push(i); }
    return pool[Math.floor(Math.random()*pool.length)];
  }
  /* Mobile delivery: strips beyond the active one carry their image in
     data-src / data-srcset (and data-srcset on the <picture> <source>) so
     the browser fetches nothing for them on page load. Set the real
     attributes just before a strip is shown, then apply the current size
     state so a freshly loaded strip immediately shows the right asset. */
  function loadSlide(slide){
    if(!slide || slide.dataset.slideLoaded) return;
    var pic=slide.querySelector('picture');
    var img=slide.querySelector('img');
    if(!img) return;
    if(pic){
      var srcEl=pic.querySelector('source[data-srcset]');
      if(srcEl){ srcEl.setAttribute('srcset',srcEl.getAttribute('data-srcset')); srcEl.removeAttribute('data-srcset'); }
    }
    if(img.hasAttribute('data-src')){ img.setAttribute('src',img.getAttribute('data-src')); img.removeAttribute('data-src'); }
    slide.dataset.slideLoaded='1';
    var view = currentView();
    if(view) setSlideAssets(slide, view);
  }
  function stop(){ if(timer){ clearInterval(timer); timer = null; } }
  function start(){
    stop();
    if(reduceMotion || mode === 'off') return;
    timer = setInterval(function(){
      if(mode === 'dynamic') advanceMorph();
      show(randomNext());
    }, 10000);
  }
  /* Dynamic morph: step to the next presentation layer. The height class
     and the current slide's assets change now, so the incoming face (set
     by show() right after) arrives on the new view. Off is never a morph
     step — dynamic never turns itself off. */
  function advanceMorph(){
    morphIdx = (morphIdx + 1) % MORPH.length;
    var view = currentView();
    section.classList.remove('is-half', 'is-full');
    if(view && view.cls) section.classList.add(view.cls);
    if(view) setSlideAssets(slides[idx], view);
    if(window.__ctpMeasureChrome){ try{ window.__ctpMeasureChrome(); }catch(e){} }
  }
  function readState(){
    try{
      var s = localStorage.getItem('ctpcea-size');
      if(s && STATES.indexOf(s) !== -1) return s;
      if(localStorage.getItem('ctpcea-off') === '1') return 'off';
    }catch(e){}
    return 'narrow';
  }
  /* Real half/full/close assets, derived from the narrow URL by naming
     convention. The narrow slit is one band of its OIG source; half/full
     are wider bands of the SAME source, centered on the slit band; the
     close-ups are tight eyes crops of the same source. The narrow URL is
     cached on first use so swapping back never derives from a sized URL.
     A strip that has not lazy-loaded yet has no src to derive from, so
     setSlideAssets leaves it alone — loadSlide applies the state when it
     loads. */
  function urlFor(narrowUrl, suffix, isMobile){
    if(!narrowUrl || !suffix) return narrowUrl;
    if(isMobile) return narrowUrl.replace('-800.jpg', suffix + '-800.jpg');
    return narrowUrl.replace(/\.jpg$/i, suffix + '.jpg');
  }
  function setSlideAssets(slide, view){
    if(!view) return;
    var img = slide.querySelector('img');
    if(!img || !img.getAttribute('src')) return;
    var srcEl = slide.querySelector('source');
    var narrow = img.getAttribute('data-narrow') || img.getAttribute('src');
    if(!img.getAttribute('data-narrow')) img.setAttribute('data-narrow', narrow);
    var narrow800 = srcEl ? (srcEl.getAttribute('data-narrow-800') || srcEl.getAttribute('srcset')) : null;
    if(srcEl && narrow800 && !srcEl.getAttribute('data-narrow-800')) srcEl.setAttribute('data-narrow-800', narrow800);
    var newSrc = urlFor(narrow, view.suffix, false);
    if(newSrc && img.getAttribute('src') !== newSrc) img.setAttribute('src', newSrc);
    if(srcEl && narrow800){
      var newSrcset = urlFor(narrow800, view.suffix, true);
      if(newSrcset && srcEl.getAttribute('srcset') !== newSrcset) srcEl.setAttribute('srcset', newSrcset);
    }
  }
  function preloadStateAssets(slide){
    var img = slide.querySelector('img');
    if(!img || !img.getAttribute('src')) return;
    var srcEl = slide.querySelector('source');
    var narrow = img.getAttribute('data-narrow') || img.getAttribute('src');
    var narrow800 = srcEl ? (srcEl.getAttribute('data-narrow-800') || srcEl.getAttribute('srcset')) : null;
    var isMobile = false;
    try{ isMobile = window.matchMedia('(max-width: 700px)').matches; }catch(e){}
    var base = (isMobile && narrow800) ? narrow800 : narrow;
    var mob = isMobile && !!narrow800;
    ['-half', '-full', '-close-half', '-close-full'].forEach(function(suffix){
      var u = urlFor(base, suffix, mob);
      if(u){ var pre = new Image(); pre.src = u; }
    });
  }
  function applyState(state){
    mode = state;
    section.classList.remove('is-half', 'is-full', 'is-off');
    var view = currentView();
    if(state === 'off') section.classList.add('is-off');
    else if(view && view.cls) section.classList.add(view.cls);
    var off = (state === 'off');
    if(toggle){
      toggle.setAttribute('aria-pressed', off ? 'false' : 'true');
      toggle.classList.toggle('is-off', off);
      var next = STATES[(STATES.indexOf(state) + 1) % STATES.length];
      toggle.setAttribute('title', 'CTPCEA banner: ' + LABELS[state] + ' — click for ' + LABELS[next]);
    }
    try{ localStorage.setItem('ctpcea-size', state); }catch(e){}
    if(view) setSlideAssets(slides[idx], view);
    /* The strip height changes with the state — re-measure the site
       chrome height now, so the docs sidebar / right column tops
       (which follow --ctp-chrome-height) track the real chrome
       instead of the stale narrow value. Without this the sidebar
       and right column overlap the nav strip after a size change. */
    if(window.__ctpMeasureChrome){ try{ window.__ctpMeasureChrome(); }catch(e){} }
    if(off) stop(); else start();
  }
  /* Random start on every visit (never the same strip twice in a row). */
  slides.forEach(function(s,i){ s.classList.toggle('is-active', i===idx); });
  loadSlide(slides[idx]);
  applyState(readState());
  preloadStateAssets(slides[idx]);
  if(toggle){
    toggle.addEventListener('click', function(){
      applyState(STATES[(STATES.indexOf(mode) + 1) % STATES.length]);
    });
  }
  var prevBtn = document.getElementById('ctpceaPrev');
  var nextBtn = document.getElementById('ctpceaNext');
  function manual(delta){
    var base = pendingTarget !== -1 ? pendingTarget : idx;
    show(base + delta);
    start();
  }
  if(prevBtn){ prevBtn.addEventListener('click', function(){ manual(-1); }); }
  if(nextBtn){ nextBtn.addEventListener('click', function(){ manual(1); }); }
  document.addEventListener('visibilitychange', function(){
    if(document.hidden){ stop(); } else { start(); }
  });
})();

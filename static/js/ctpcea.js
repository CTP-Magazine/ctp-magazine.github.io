/* CTPCEA — CTP Conscious Energy Activator.
   Random 10-second rotator over the 26 eye-slit strips, with "< >" arrows
   and a size cycle on the existing CTPCEA button (no dropdown, no new
   button): narrow slit (default, unchanged) -> half -> full -> off ->
   narrow ... The current state persists in localStorage (ctpcea-size);
   readers who had the old ctpcea-off=1 migrate to off. */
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
  var STATES = ['narrow', 'half', 'full', 'off'];
  var LABELS = { narrow: 'narrow slit', half: 'half size', full: 'full banner', off: 'off' };
  function show(n){
    var prev = slides[idx];
    idx = (n + slides.length) % slides.length;
    var next = slides[idx];
    if(prev !== next){
      prev.classList.remove('is-active');
      next.classList.add('is-active');
    }
  }
  function randomNext(){
    var pool = [];
    for(var i=0;i<slides.length;i++){ if(i!==idx) pool.push(i); }
    return pool[Math.floor(Math.random()*pool.length)];
  }
  function stop(){ if(timer){ clearInterval(timer); timer = null; } }
  function start(){
    stop();
    if(reduceMotion || section.classList.contains('is-off')) return;
    timer = setInterval(function(){ show(randomNext()); }, 10000);
  }
  function readState(){
    try{
      var s = localStorage.getItem('ctpcea-size');
      if(s && STATES.indexOf(s) !== -1) return s;
      if(localStorage.getItem('ctpcea-off') === '1') return 'off';
    }catch(e){}
    return 'narrow';
  }
  function currentState(){
    if(section.classList.contains('is-off')) return 'off';
    if(section.classList.contains('is-full')) return 'full';
    if(section.classList.contains('is-half')) return 'half';
    return 'narrow';
  }
  function applyState(state){
    section.classList.remove('is-half', 'is-full', 'is-off');
    if(state === 'half') section.classList.add('is-half');
    else if(state === 'full') section.classList.add('is-full');
    else if(state === 'off') section.classList.add('is-off');
    var off = (state === 'off');
    if(toggle){
      toggle.setAttribute('aria-pressed', off ? 'false' : 'true');
      toggle.classList.toggle('is-off', off);
      var next = STATES[(STATES.indexOf(state) + 1) % STATES.length];
      toggle.setAttribute('title', 'CTPCEA banner: ' + LABELS[state] + ' — click for ' + LABELS[next]);
    }
    try{ localStorage.setItem('ctpcea-size', state); }catch(e){}
    if(off) stop(); else start();
  }
  /* Random start on every visit (never the same strip twice in a row). */
  slides.forEach(function(s,i){ s.classList.toggle('is-active', i===idx); });
  applyState(readState());
  if(toggle){
    toggle.addEventListener('click', function(){
      var cur = currentState();
      applyState(STATES[(STATES.indexOf(cur) + 1) % STATES.length]);
    });
  }
  var prevBtn = document.getElementById('ctpceaPrev');
  var nextBtn = document.getElementById('ctpceaNext');
  function manual(n){ show(n); start(); }
  if(prevBtn){ prevBtn.addEventListener('click', function(){ manual(idx-1); }); }
  if(nextBtn){ nextBtn.addEventListener('click', function(){ manual(idx+1); }); }
  document.addEventListener('visibilitychange', function(){
    if(document.hidden){ stop(); } else { start(); }
  });
})();

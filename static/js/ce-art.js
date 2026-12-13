(function(){
  var viewer=document.getElementById('artViewer');
  if(!viewer) return;
  var captions=[
    'CE Entity 1 \u2014 Faceted blue chrome bust, three-quarter view',
    'CE Entity 2 \u2014 Faceted blue chrome profile holding a diamond frame',
    'CE Entity 3 \u2014 Blue chrome face in a crystal diamond frame, dark background',
    'CE Entity 4 \u2014 Blue chrome face with a crystal pentagon frame',
    'CE Entity 5 \u2014 Blue chrome face, close-up, in a dark diamond frame',
    'CE Entity 6 \u2014 Blue chrome face, close-up, light background',
    'CE Entity 7 \u2014 Blue chrome face with a crystal shard frame',
    'CE Entity 8 \u2014 Blue chrome face behind a crystal diamond',
    'CE Entity 9 \u2014 Blue chrome profile inside a diamond frame, crystal shards',
    'CE Entity 10 \u2014 Blue chrome face in a crystal diamond frame',
    'CE Entity 12 \u2014 Two blue chrome entities, kissing, diamond frame',
    'CE Entity 13 \u2014 Blue chrome face, diamond frame, dark background',
    'CE Entity 14 \u2014 Blue chrome profile with a crystal shard',
    'CE Entity 15 \u2014 Blue chrome face, crystal diamond frame, dark background',
    'CE Entity 16 \u2014 Blue chrome face, double diamond frame',
    'CE Entity 17 \u2014 Blue chrome face in a glowing rectangular frame',
    'CE Entity 20 \u2014 Blue chrome face, V frame with cyan dots',
    'CE Entity 21 \u2014 Blue chrome face, faceted diamond frame',
    'CE Entity 22 \u2014 Blue chrome face, close-up, light blue frame',
    'CE Entity 23 \u2014 Two blue chrome profiles facing each other, crystal diamond frame',
    'CE Entity 25 \u2014 Blue chrome face in a black diamond frame',
    'CE Entity 26 \u2014 Blue chrome face in a faceted shield frame',
    'CE Entity 27 \u2014 Blue chrome face, close-up, crystal point frame',
    'CE Entity 28 \u2014 Blue chrome face in a crystal diamond frame, dark background',
    'CE Entity 30 \u2014 Blue chrome face, close-up, fine diamond outline',
    'CE Entity 31 \u2014 Blue chrome bust in a faceted crystal diamond frame',
    'CE Entity 32 \u2014 Blue chrome face in a glowing oval frame',
    'CE Entity 33 \u2014 Blue chrome face in a crystal diamond frame, three-quarter view',
    'CE Entity 34 \u2014 Two cracked blue chrome profiles facing each other',
    'CE Entity 35 \u2014 Blue chrome face in a dark blue diamond frame, light background',
    'CE Entity 36 \u2014 Blue chrome face in a chrome oval frame',
    'CE Entity 37 \u2014 Blue chrome face in a translucent shield frame, dark background',
    'CE Entity 38 \u2014 Blue chrome face, close-up, geometric frame',
    'CE Entity 40 \u2014 Two blue chrome entities, kissing, close-up',
    'CE Entity 41 \u2014 Blue chrome face in a double diamond frame, light blue background'
  ];
  var slides=[].slice.call(viewer.querySelectorAll('.art-slide'));
  var captionEl=document.getElementById('artCaption');
  var countEl=document.getElementById('artCount');
  var dotsWrap=document.getElementById('artDots');
  var prevBtn=document.getElementById('artPrev');
  var nextBtn=document.getElementById('artNext');
  if(!slides.length) return;
  var ART_DOT_WINDOW=5;
  var dots=[];
  slides.forEach(function(_,i){
    var d=document.createElement('button');
    d.type='button';
    d.className='art-dot'+(i===0?' is-active':'')+(i>=ART_DOT_WINDOW?' is-outside-window':'');
    d.setAttribute('aria-label','Go to artwork '+(i+1)+' of '+slides.length);
    if(i===0) d.setAttribute('aria-current','true');
    d.addEventListener('click',function(){ showArt(i,true); });
    dotsWrap.appendChild(d);
    dots.push(d);
  });
  function artDotWindowStart(idx){
    if(slides.length<=ART_DOT_WINDOW) return 0;
    var start=idx-Math.floor(ART_DOT_WINDOW/2);
    if(start<0) start=0;
    if(start>slides.length-ART_DOT_WINDOW) start=slides.length-ART_DOT_WINDOW;
    return start;
  }
  function randomArt(){
    if(slides.length<2) return artIdx;
    var n; do{ n=Math.floor(Math.random()*slides.length); }while(n===artIdx);
    return n;
  }
  var artIdx=0, timer=null;
  var reduceMotion=false;
  try{ reduceMotion=window.matchMedia('(prefers-reduced-motion: reduce)').matches; }catch(e){}
  /* Mobile delivery: non-active slides carry no src (data-src only) so the
     phone downloads just the visible artwork. Load a slide's file the moment
     it is about to be shown. The <source> carries the -400 file in
     data-srcset for the same reason; activate it BEFORE setting img.src so
     the browser picks the mobile file on phones (max-width: 800px) instead
     of starting the full-size download. */
  function loadArt(sl){
    var img=sl.querySelector('img');
    if(!img) return;
    var pic=sl.querySelector('picture');
    if(pic){
      var srcEl=pic.querySelector('source');
      if(srcEl && srcEl.dataset.srcset && !srcEl.getAttribute('srcset')){
        srcEl.setAttribute('srcset',srcEl.dataset.srcset);
      }
    }
    if(img.getAttribute('src')) return;
    if(img.dataset.src) img.src=img.dataset.src;
  }
  function showArt(idx,manual){
    artIdx=(idx+slides.length)%slides.length;
    loadArt(slides[artIdx]);
    slides.forEach(function(s,i){
      var on=i===artIdx;
      s.classList.toggle('is-active',on);
      if(on){ s.removeAttribute('aria-hidden'); } else { s.setAttribute('aria-hidden','true'); }
    });
    var winStart=artDotWindowStart(artIdx);
    var winEnd=winStart+ART_DOT_WINDOW;
    dots.forEach(function(d,i){
      var on=i===artIdx;
      d.classList.toggle('is-active',on);
      d.classList.toggle('is-outside-window', i<winStart || i>=winEnd);
      if(on){ d.setAttribute('aria-current','true'); } else { d.removeAttribute('aria-current'); }
    });
    if(captionEl) captionEl.textContent=captions[artIdx]||'';
    if(countEl) countEl.textContent='Artwork '+(artIdx+1)+' of '+slides.length;
    if(manual) restart();
  }
  function stop(){ if(timer){ clearInterval(timer); timer=null; } }
  function start(){
    stop();
    if(reduceMotion || slides.length<2) return;
    timer=setInterval(function(){ showArt(randomArt(),false); },6000);
  }
  function restart(){ start(); }
  if(prevBtn) prevBtn.addEventListener('click',function(){ showArt(artIdx-1,true); });
  if(nextBtn) nextBtn.addEventListener('click',function(){ showArt(artIdx+1,true); });
  viewer.addEventListener('mouseenter',stop);
  viewer.addEventListener('mouseleave',start);
  viewer.addEventListener('focusin',stop);
  viewer.addEventListener('focusout',start);
  document.addEventListener('visibilitychange',function(){ if(document.hidden){ stop(); } else { start(); } });
  showArt(Math.floor(Math.random()*slides.length),false);
  start();
})();

/* CTPSci Artwork — generic artwork rotator (glyphs today, any CTP artwork
   later). Same house pattern as the Visions carousel above, minus captions
   and dots: one square image at a time, prev/next arrows, "N / 68" counter,
   auto-advance every 6s, pause on hover/focus, no auto-advance under
   prefers-reduced-motion. */
(function(){
  var viewer=document.getElementById('glyphViewer');
  if(!viewer) return;
  var slides=[].slice.call(viewer.querySelectorAll('.art-slide'));
  var countEl=document.getElementById('glyphCount');
  var prevBtn=document.getElementById('glyphPrev');
  var nextBtn=document.getElementById('glyphNext');
  if(!slides.length) return;
  var idx=0, timer=null;
  var reduceMotion=false;
  try{ reduceMotion=window.matchMedia('(prefers-reduced-motion: reduce)').matches; }catch(e){}
  function loadSlide(sl){
    var img=sl.querySelector('img');
    if(!img) return;
    if(img.getAttribute('src')) return;
    if(img.dataset.src) img.src=img.dataset.src;
  }
  function show(n,manual){
    idx=(n+slides.length)%slides.length;
    loadSlide(slides[idx]);
    slides.forEach(function(s,i){
      var on=i===idx;
      s.classList.toggle('is-active',on);
      if(on){ s.removeAttribute('aria-hidden'); } else { s.setAttribute('aria-hidden','true'); }
    });
    if(countEl) countEl.textContent=(idx+1)+' / '+slides.length;
    if(manual) restart();
  }
  function stop(){ if(timer){ clearInterval(timer); timer=null; } }
  function start(){
    stop();
    if(reduceMotion || slides.length<2) return;
    timer=setInterval(function(){ show(idx+1,false); },6000);
  }
  function restart(){ start(); }
  if(prevBtn) prevBtn.addEventListener('click',function(){ show(idx-1,true); });
  if(nextBtn) nextBtn.addEventListener('click',function(){ show(idx+1,true); });
  viewer.addEventListener('mouseenter',stop);
  viewer.addEventListener('mouseleave',start);
  viewer.addEventListener('focusin',stop);
  viewer.addEventListener('focusout',start);
  document.addEventListener('visibilitychange',function(){ if(document.hidden){ stop(); } else { start(); } });
  show(0,false);
  start();
})();

/* Expanded Visions from C-Domain — StockCake artwork rotator. Same house
   pattern as the Visions carousel above: captions, dots, "N of 104" count,
   6s random auto-advance, pause on hover/focus, no auto-advance under
   prefers-reduced-motion. Slides link out to their StockCake source. */
(function(){
  var viewer=document.getElementById('evViewer');
  if(!viewer) return;
  var captions=["Cosmic Mind Spiral", "Cosmic Mind Awakening", "Cosmic Mind Awakening", "Cosmic Soul Awakening", "Cosmic Consciousness Spiral", "Cosmic Mind Awakening", "Cosmic Digital Dance", "Cosmic Minds Connect", "Cosmic Mind Awakening", "Digital Cosmic Awakening", "Cosmic Mind Awakening", "Cosmic Soul Awakening", "Cosmic Consciousness Awakening", "Cosmic Mind Awakening", "Celestial Dream Vision", "Quantum Reality Portal", "Cosmic Mind Awakening", "Minds In Harmony", "Cosmic Meditation Awakening", "Cosmic Souls Ascending", "Cosmic Mind Awakening", "Minds Beyond Reality", "Cosmic Spiral Dance", "Cosmic Mirror Souls", "Cosmic Sacred Geometry", "Cosmic Mind Awakening", "Cosmic Spirit Awakening", "Cosmic Soul Awakening", "Cosmic Portal Gateway", "Cosmic Fractal Visages", "Cosmic Spiral Dance", "Cosmic Digital Consciousness", "Spiral Spirit Circle", "Luminous Spiral Dance", "Ethereal Cosmic Mathematics", "Cosmic Spiritual Ascension", "Ascending Spiritual Unity", "Dimensional Vortex Ascension", "Cosmic Sacred Geometry", "Cosmic Energy Flow", "Cosmic Mind Awakening", "Cosmic Mind Illuminated", "Universal Energy Flows", "Cosmic Spiral Dance", "Cosmic Spiral Vortex", "Cosmic Ascension Spiral", "Cosmic Spirit Rising", "Spiritual Energy Ascending", "Minds In Harmony", "Cosmic Energy Spiral", "Cosmic Spirit Awakens", "Consciousness Meets Light", "Cosmic Eye Awakens", "Cosmic Soul Connection", "Cosmic Intelligence Spirals", "Cosmic Mind Energy", "Cosmic Mind Awakening", "Cosmic Spiritual Ascension", "Ethereal Spirit Awakens", "Cosmic Voice Awakening", "Cosmic Consciousness Portrait", "Cosmic Consciousness Connected", "Cosmic Consciousness Awakening", "Cosmic Energy Awakening", "Cosmic Face Dreams", "Cosmic Energy Spiral", "Divine Energy Pathway", "Cosmic Soul Awakening", "Cosmic Soul Awakening", "Cosmic Mind Illuminated", "Cosmic Souls Dancing", "Cosmic Consciousness Rising", "Cosmic Consciousness Awakening", "Celestial Spiral Ascension", "Cosmic Spirit Ascending", "Cosmic Energy Ascension", "Cosmic Mind Awakening", "Cosmic Sacred Spiral", "Cosmic Spirit Awakening", "Cosmic Consciousness Awakening", "Cosmic Energy Spiral", "Cosmic Sacred Silence", "Consciousness Meets Cosmos", "Cosmic Mind Spiral", "Celestial Thought Being", "Cosmic Divine Dreams", "Cosmic Energy Spiral", "Cosmic Energy Transformation", "Cosmic Sacred Stretch", "Cosmic Soul Reflections", "Cosmic Consciousness Convergence", "Cosmic Sacred Awakening", "Cosmic Eye Portal", "Cosmic Spiral Ascension", "Cosmic Knowledge Spiral", "Cosmic Dream Portrait", "Cosmic Consciousness Awakening", "Cosmic Consciousness Awakening", "Cosmic Brain Ascension", "Cosmic Horror Portal", "Cosmic Meditation Awakening", "Cosmic Energy Ascension", "Cosmic Eye Awakens", "Cosmic Energy Nexus"];
  var slides=[].slice.call(viewer.querySelectorAll('.art-slide'));
  var captionEl=document.getElementById('evCaption');
  var countEl=document.getElementById('evCount');
  var dotsWrap=document.getElementById('evDots');
  var prevBtn=document.getElementById('evPrev');
  var nextBtn=document.getElementById('evNext');
  if(!slides.length) return;
  var EV_DOT_WINDOW=5;
  var dots=[];
  slides.forEach(function(_,i){
    var d=document.createElement('button');
    d.type='button';
    d.className='art-dot'+(i===0?' is-active':'')+(i>=EV_DOT_WINDOW?' is-outside-window':'');
    d.setAttribute('aria-label','Go to artwork '+(i+1)+' of '+slides.length);
    if(i===0) d.setAttribute('aria-current','true');
    d.addEventListener('click',function(){ showEv(i,true); });
    dotsWrap.appendChild(d);
    dots.push(d);
  });
  function evDotWindowStart(idx){
    if(slides.length<=EV_DOT_WINDOW) return 0;
    var start=idx-Math.floor(EV_DOT_WINDOW/2);
    if(start<0) start=0;
    if(start>slides.length-EV_DOT_WINDOW) start=slides.length-EV_DOT_WINDOW;
    return start;
  }
  function randomEv(){
    if(slides.length<2) return evIdx;
    var n; do{ n=Math.floor(Math.random()*slides.length); }while(n===evIdx);
    return n;
  }
  var evIdx=0, timer=null;
  var reduceMotion=false;
  try{ reduceMotion=window.matchMedia('(prefers-reduced-motion: reduce)').matches; }catch(e){}
  function loadEv(sl){
    var img=sl.querySelector('img');
    if(!img) return;
    var pic=sl.querySelector('picture');
    if(pic){
      var srcEl=pic.querySelector('source');
      if(srcEl && srcEl.dataset.srcset && !srcEl.getAttribute('srcset')){
        srcEl.setAttribute('srcset',srcEl.dataset.srcset);
      }
    }
    if(img.getAttribute('src')) return;
    if(img.dataset.src) img.src=img.dataset.src;
  }
  function showEv(idx,manual){
    evIdx=(idx+slides.length)%slides.length;
    loadEv(slides[evIdx]);
    slides.forEach(function(s,i){
      var on=i===evIdx;
      s.classList.toggle('is-active',on);
      if(on){ s.removeAttribute('aria-hidden'); } else { s.setAttribute('aria-hidden','true'); }
    });
    var winStart=evDotWindowStart(evIdx);
    var winEnd=winStart+EV_DOT_WINDOW;
    dots.forEach(function(d,i){
      var on=i===evIdx;
      d.classList.toggle('is-active',on);
      d.classList.toggle('is-outside-window', i<winStart || i>=winEnd);
      if(on){ d.setAttribute('aria-current','true'); } else { d.removeAttribute('aria-current'); }
    });
    if(captionEl) captionEl.textContent=captions[evIdx]||'';
    if(countEl) countEl.textContent='Artwork '+(evIdx+1)+' of '+slides.length;
    if(manual) restart();
  }
  function stop(){ if(timer){ clearInterval(timer); timer=null; } }
  function start(){
    stop();
    if(reduceMotion || slides.length<2) return;
    timer=setInterval(function(){ showEv(randomEv(),false); },6000);
  }
  function restart(){ start(); }
  if(prevBtn) prevBtn.addEventListener('click',function(){ showEv(evIdx-1,true); });
  if(nextBtn) nextBtn.addEventListener('click',function(){ showEv(evIdx+1,true); });
  viewer.addEventListener('mouseenter',stop);
  viewer.addEventListener('mouseleave',start);
  viewer.addEventListener('focusin',stop);
  viewer.addEventListener('focusout',start);
  document.addEventListener('visibilitychange',function(){ if(document.hidden){ stop(); } else { start(); } });
  showEv(Math.floor(Math.random()*slides.length),false);
  start();
})();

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
   pattern as the Visions carousel above: captions, dots, "N of 208" count,
   6s random auto-advance, pause on hover/focus, no auto-advance under
   prefers-reduced-motion. Slides link in-house to their articles, and the caption under
   each artwork is its photo credit — title, artist where known — linking
   to the article. The StockCake source lives inside each article. */
(function(){
  var viewer=document.getElementById('evViewer');
  if(!viewer) return;
  var credits=['<a href="/expanded-visions-c-domain/ev-01/">Cosmic Mind Spiral</a> by Sania', '<a href="/expanded-visions-c-domain/ev-02/">Cosmic Mind Awakening</a> by Sania', '<a href="/expanded-visions-c-domain/ev-03/">Cosmic Mind Awakening</a> by Sania', '<a href="/expanded-visions-c-domain/ev-04/">Cosmic Soul Awakening</a>', '<a href="/expanded-visions-c-domain/ev-05/">Cosmic Consciousness Spiral</a>', '<a href="/expanded-visions-c-domain/ev-06/">Cosmic Mind Awakening</a>', '<a href="/expanded-visions-c-domain/ev-07/">Cosmic Digital Dance</a>', '<a href="/expanded-visions-c-domain/ev-08/">Cosmic Minds Connect</a>', '<a href="/expanded-visions-c-domain/ev-09/">Cosmic Mind Awakening</a>', '<a href="/expanded-visions-c-domain/ev-10/">Digital Cosmic Awakening</a>', '<a href="/expanded-visions-c-domain/ev-11/">Cosmic Mind Awakening</a>', '<a href="/expanded-visions-c-domain/ev-12/">Cosmic Soul Awakening</a>', '<a href="/expanded-visions-c-domain/ev-13/">Cosmic Consciousness Awakening</a>', '<a href="/expanded-visions-c-domain/ev-14/">Cosmic Mind Awakening</a>', '<a href="/expanded-visions-c-domain/ev-15/">Celestial Dream Vision</a>', '<a href="/expanded-visions-c-domain/ev-16/">Quantum Reality Portal</a>', '<a href="/expanded-visions-c-domain/ev-17/">Cosmic Mind Awakening</a>', '<a href="/expanded-visions-c-domain/ev-18/">Minds In Harmony</a>', '<a href="/expanded-visions-c-domain/ev-19/">Cosmic Meditation Awakening</a>', '<a href="/expanded-visions-c-domain/ev-20/">Cosmic Souls Ascending</a>', '<a href="/expanded-visions-c-domain/ev-21/">Cosmic Mind Awakening</a>', '<a href="/expanded-visions-c-domain/ev-22/">Minds Beyond Reality</a>', '<a href="/expanded-visions-c-domain/ev-23/">Cosmic Spiral Dance</a>', '<a href="/expanded-visions-c-domain/ev-24/">Cosmic Mirror Souls</a>', '<a href="/expanded-visions-c-domain/ev-25/">Cosmic Sacred Geometry</a>', '<a href="/expanded-visions-c-domain/ev-26/">Cosmic Mind Awakening</a>', '<a href="/expanded-visions-c-domain/ev-27/">Cosmic Spirit Awakening</a>', '<a href="/expanded-visions-c-domain/ev-28/">Cosmic Soul Awakening</a>', '<a href="/expanded-visions-c-domain/ev-29/">Cosmic Portal Gateway</a>', '<a href="/expanded-visions-c-domain/ev-30/">Cosmic Fractal Visages</a>', '<a href="/expanded-visions-c-domain/ev-31/">Cosmic Spiral Dance</a>', '<a href="/expanded-visions-c-domain/ev-32/">Cosmic Digital Consciousness</a>', '<a href="/expanded-visions-c-domain/ev-33/">Spiral Spirit Circle</a>', '<a href="/expanded-visions-c-domain/ev-34/">Luminous Spiral Dance</a>', '<a href="/expanded-visions-c-domain/ev-35/">Ethereal Cosmic Mathematics</a>', '<a href="/expanded-visions-c-domain/ev-36/">Cosmic Spiritual Ascension</a>', '<a href="/expanded-visions-c-domain/ev-37/">Ascending Spiritual Unity</a>', '<a href="/expanded-visions-c-domain/ev-38/">Dimensional Vortex Ascension</a>', '<a href="/expanded-visions-c-domain/ev-39/">Cosmic Sacred Geometry</a>', '<a href="/expanded-visions-c-domain/ev-40/">Cosmic Energy Flow</a>', '<a href="/expanded-visions-c-domain/ev-41/">Cosmic Mind Awakening</a>', '<a href="/expanded-visions-c-domain/ev-42/">Cosmic Mind Illuminated</a>', '<a href="/expanded-visions-c-domain/ev-43/">Universal Energy Flows</a>', '<a href="/expanded-visions-c-domain/ev-44/">Cosmic Spiral Dance</a>', '<a href="/expanded-visions-c-domain/ev-45/">Cosmic Spiral Vortex</a>', '<a href="/expanded-visions-c-domain/ev-46/">Cosmic Ascension Spiral</a>', '<a href="/expanded-visions-c-domain/ev-47/">Cosmic Spirit Rising</a>', '<a href="/expanded-visions-c-domain/ev-48/">Spiritual Energy Ascending</a>', '<a href="/expanded-visions-c-domain/ev-49/">Minds In Harmony</a>', '<a href="/expanded-visions-c-domain/ev-50/">Cosmic Energy Spiral</a>', '<a href="/expanded-visions-c-domain/ev-51/">Cosmic Spirit Awakens</a>', '<a href="/expanded-visions-c-domain/ev-52/">Consciousness Meets Light</a>', '<a href="/expanded-visions-c-domain/ev-53/">Cosmic Eye Awakens</a>', '<a href="/expanded-visions-c-domain/ev-54/">Cosmic Soul Connection</a>', '<a href="/expanded-visions-c-domain/ev-55/">Cosmic Intelligence Spirals</a>', '<a href="/expanded-visions-c-domain/ev-56/">Cosmic Mind Energy</a>', '<a href="/expanded-visions-c-domain/ev-57/">Cosmic Mind Awakening</a> by Sania', '<a href="/expanded-visions-c-domain/ev-58/">Cosmic Spiritual Ascension</a>', '<a href="/expanded-visions-c-domain/ev-59/">Ethereal Spirit Awakens</a>', '<a href="/expanded-visions-c-domain/ev-60/">Cosmic Voice Awakening</a>', '<a href="/expanded-visions-c-domain/ev-61/">Cosmic Consciousness Portrait</a>', '<a href="/expanded-visions-c-domain/ev-62/">Cosmic Consciousness Connected</a>', '<a href="/expanded-visions-c-domain/ev-63/">Cosmic Consciousness Awakening</a>', '<a href="/expanded-visions-c-domain/ev-64/">Cosmic Energy Awakening</a>', '<a href="/expanded-visions-c-domain/ev-65/">Cosmic Face Dreams</a>', '<a href="/expanded-visions-c-domain/ev-66/">Cosmic Energy Spiral</a>', '<a href="/expanded-visions-c-domain/ev-67/">Divine Energy Pathway</a>', '<a href="/expanded-visions-c-domain/ev-68/">Cosmic Soul Awakening</a>', '<a href="/expanded-visions-c-domain/ev-69/">Cosmic Soul Awakening</a>', '<a href="/expanded-visions-c-domain/ev-70/">Cosmic Mind Illuminated</a>', '<a href="/expanded-visions-c-domain/ev-71/">Cosmic Souls Dancing</a>', '<a href="/expanded-visions-c-domain/ev-72/">Cosmic Consciousness Rising</a>', '<a href="/expanded-visions-c-domain/ev-73/">Cosmic Consciousness Awakening</a>', '<a href="/expanded-visions-c-domain/ev-74/">Celestial Spiral Ascension</a>', '<a href="/expanded-visions-c-domain/ev-75/">Cosmic Spirit Ascending</a>', '<a href="/expanded-visions-c-domain/ev-76/">Cosmic Energy Ascension</a>', '<a href="/expanded-visions-c-domain/ev-77/">Cosmic Mind Awakening</a>', '<a href="/expanded-visions-c-domain/ev-78/">Cosmic Sacred Spiral</a>', '<a href="/expanded-visions-c-domain/ev-79/">Cosmic Spirit Awakening</a>', '<a href="/expanded-visions-c-domain/ev-80/">Cosmic Consciousness Awakening</a>', '<a href="/expanded-visions-c-domain/ev-81/">Cosmic Energy Spiral</a>', '<a href="/expanded-visions-c-domain/ev-82/">Cosmic Sacred Silence</a>', '<a href="/expanded-visions-c-domain/ev-83/">Consciousness Meets Cosmos</a>', '<a href="/expanded-visions-c-domain/ev-84/">Cosmic Mind Spiral</a>', '<a href="/expanded-visions-c-domain/ev-85/">Celestial Thought Being</a>', '<a href="/expanded-visions-c-domain/ev-86/">Cosmic Divine Dreams</a>', '<a href="/expanded-visions-c-domain/ev-87/">Cosmic Energy Spiral</a>', '<a href="/expanded-visions-c-domain/ev-88/">Cosmic Energy Transformation</a>', '<a href="/expanded-visions-c-domain/ev-89/">Cosmic Sacred Stretch</a>', '<a href="/expanded-visions-c-domain/ev-90/">Cosmic Soul Reflections</a>', '<a href="/expanded-visions-c-domain/ev-91/">Cosmic Consciousness Convergence</a>', '<a href="/expanded-visions-c-domain/ev-92/">Cosmic Sacred Awakening</a>', '<a href="/expanded-visions-c-domain/ev-93/">Cosmic Eye Portal</a>', '<a href="/expanded-visions-c-domain/ev-94/">Cosmic Spiral Ascension</a>', '<a href="/expanded-visions-c-domain/ev-95/">Cosmic Knowledge Spiral</a>', '<a href="/expanded-visions-c-domain/ev-96/">Cosmic Dream Portrait</a>', '<a href="/expanded-visions-c-domain/ev-97/">Cosmic Consciousness Awakening</a>', '<a href="/expanded-visions-c-domain/ev-98/">Cosmic Consciousness Awakening</a>', '<a href="/expanded-visions-c-domain/ev-99/">Cosmic Brain Ascension</a>', '<a href="/expanded-visions-c-domain/ev-100/">Cosmic Horror Portal</a>', '<a href="/expanded-visions-c-domain/ev-101/">Cosmic Meditation Awakening</a>', '<a href="/expanded-visions-c-domain/ev-102/">Cosmic Energy Ascension</a>', '<a href="/expanded-visions-c-domain/ev-103/">Cosmic Eye Awakens</a>', '<a href="/expanded-visions-c-domain/ev-104/">Cosmic Energy Nexus</a>', '<a href="/expanded-visions-c-domain/ev-105/">Spiritual Awakening Vision</a>', '<a href="/expanded-visions-c-domain/ev-106/">Cosmic Meditation Portal</a>', '<a href="/expanded-visions-c-domain/ev-107/">Cosmic Divine Connection</a>', '<a href="/expanded-visions-c-domain/ev-108/">Cosmic Meditation Vision</a>', '<a href="/expanded-visions-c-domain/ev-109/">Cosmic Wonder Portrait</a>', '<a href="/expanded-visions-c-domain/ev-110/">Cosmic Wisdom Exchange</a>', '<a href="/expanded-visions-c-domain/ev-111/">Sacred Light Ascending</a>', '<a href="/expanded-visions-c-domain/ev-112/">Spiritual Awakening Portal</a>', '<a href="/expanded-visions-c-domain/ev-113/">Cosmic Chakra Awakening</a>', '<a href="/expanded-visions-c-domain/ev-114/">Transcendent Cosmic Meditation</a>', '<a href="/expanded-visions-c-domain/ev-115/">Cosmic Lotus Meditation</a>', '<a href="/expanded-visions-c-domain/ev-116/">Cosmic Meditation Journey</a>', '<a href="/expanded-visions-c-domain/ev-117/">Sacred Chakra Blossom</a>', '<a href="/expanded-visions-c-domain/ev-118/">Sacred Geometric Vision</a>', '<a href="/expanded-visions-c-domain/ev-119/">Cosmic Ascension Path</a>', '<a href="/expanded-visions-c-domain/ev-120/">Divine Golden Light</a>', '<a href="/expanded-visions-c-domain/ev-121/">Divine Heart Mandala</a>', '<a href="/expanded-visions-c-domain/ev-122/">Cosmic Energy Motion</a>', '<a href="/expanded-visions-c-domain/ev-123/">Transcendent Spiritual Awakening</a>', '<a href="/expanded-visions-c-domain/ev-124/">Cosmic Awakening Portal</a>', '<a href="/expanded-visions-c-domain/ev-125/">Cosmic Connection Point</a>', '<a href="/expanded-visions-c-domain/ev-126/">Cosmic Portal Awakening</a>', '<a href="/expanded-visions-c-domain/ev-127/">Cosmic Human Transcendence</a>', '<a href="/expanded-visions-c-domain/ev-128/">Cosmic Chakra Awakening</a>', '<a href="/expanded-visions-c-domain/ev-129/">Cosmic Creation Tree</a>', '<a href="/expanded-visions-c-domain/ev-130/">Cosmic Victory Achieved</a>', '<a href="/expanded-visions-c-domain/ev-131/">Sacred Geometry Portal</a>', '<a href="/expanded-visions-c-domain/ev-132/">Cosmic Digital Awakening</a>', '<a href="/expanded-visions-c-domain/ev-133/">Consciousness Meets Universe</a>', '<a href="/expanded-visions-c-domain/ev-134/">Cosmic Spiritual Awakening</a>', '<a href="/expanded-visions-c-domain/ev-135/">Divine Wings Rising</a>', '<a href="/expanded-visions-c-domain/ev-136/">Divine Lotus Awakening</a>', '<a href="/expanded-visions-c-domain/ev-137/">Spiritual Light Path</a>', '<a href="/expanded-visions-c-domain/ev-138/">Sacred Celestial Geometry</a>', '<a href="/expanded-visions-c-domain/ev-139/">Spiritual Light Ascension</a>', '<a href="/expanded-visions-c-domain/ev-140/">Cosmic Soul Ascension</a>', '<a href="/expanded-visions-c-domain/ev-141/">Spiritual Awakening Art</a>', '<a href="/expanded-visions-c-domain/ev-142/">Vivid Cosmic Swirl</a>', '<a href="/expanded-visions-c-domain/ev-143/">Cosmic Mind Geometry</a>', '<a href="/expanded-visions-c-domain/ev-144/">Cosmic Golden Spiral</a>', '<a href="/expanded-visions-c-domain/ev-145/">Cosmic Fabric Spiral</a>', '<a href="/expanded-visions-c-domain/ev-146/">Swirling Cosmic Dance</a>', '<a href="/expanded-visions-c-domain/ev-147/">Magical Spiral Portal</a>', '<a href="/expanded-visions-c-domain/ev-148/">Mystical Energy Portal</a>', '<a href="/expanded-visions-c-domain/ev-149/">Celestial Light Path</a>', '<a href="/expanded-visions-c-domain/ev-150/">Cosmic Brain Intelligence</a>', '<a href="/expanded-visions-c-domain/ev-151/">Cosmic Neural Transcendence</a>', '<a href="/expanded-visions-c-domain/ev-152/">Crystalline Sacred Geometry</a>', '<a href="/expanded-visions-c-domain/ev-153/">Sacred Geometry Mandala</a>', '<a href="/expanded-visions-c-domain/ev-154/">Sacred Geometry Revealed</a>', '<a href="/expanded-visions-c-domain/ev-155/">Cosmic Geometry Unfolds</a>', '<a href="/expanded-visions-c-domain/ev-156/">Sacred Geometry Spheres</a>', '<a href="/expanded-visions-c-domain/ev-157/">Cosmic Meditation Portal</a>', '<a href="/expanded-visions-c-domain/ev-158/">Sacred Golden Mandala</a>', '<a href="/expanded-visions-c-domain/ev-159/">Cosmic Meditation Illumination</a>', '<a href="/expanded-visions-c-domain/ev-160/">Sacred Crystal Alignment</a>', '<a href="/expanded-visions-c-domain/ev-161/">Cosmic Geometry Art</a>', '<a href="/expanded-visions-c-domain/ev-162/">Sacred Sound Duality</a>', '<a href="/expanded-visions-c-domain/ev-163/">Celestial Mystical Symbol</a>', '<a href="/expanded-visions-c-domain/ev-164/">Celestial Guardians Divine Light</a>', '<a href="/expanded-visions-c-domain/ev-165/">Cosmic Love Mandala</a>', '<a href="/expanded-visions-c-domain/ev-166/">Cosmic Geometry Harmony</a>', '<a href="/expanded-visions-c-domain/ev-167/">Cosmic Mandala Gateway</a>', '<a href="/expanded-visions-c-domain/ev-168/">Cosmic Victory Ascension</a>', '<a href="/expanded-visions-c-domain/ev-169/">Cosmic Soul Ascension</a>', '<a href="/expanded-visions-c-domain/ev-170/">Cosmic Soul Energy</a>', '<a href="/expanded-visions-c-domain/ev-171/">Cosmic Victory Ascension</a>', '<a href="/expanded-visions-c-domain/ev-172/">Sacred Golden Ascension</a>', '<a href="/expanded-visions-c-domain/ev-173/">Transcendent Cosmic Ascension</a>', '<a href="/expanded-visions-c-domain/ev-174/">Divine Light Rising</a>', '<a href="/expanded-visions-c-domain/ev-175/">Celestial Guardian Rises</a>', '<a href="/expanded-visions-c-domain/ev-176/">Celestial Souls Dancing</a>', '<a href="/expanded-visions-c-domain/ev-177/">Divine Wings Soaring</a>', '<a href="/expanded-visions-c-domain/ev-178/">Celestial Golden Spiral</a>', '<a href="/expanded-visions-c-domain/ev-179/">Spiritual Awakening Journey</a>', '<a href="/expanded-visions-c-domain/ev-180/">Cosmic Wonder Connection</a>', '<a href="/expanded-visions-c-domain/ev-181/">Cosmic Brain Universe</a>', '<a href="/expanded-visions-c-domain/ev-182/">Divine Mystical Connection</a>', '<a href="/expanded-visions-c-domain/ev-183/">Sacred Neural Cosmos</a>', '<a href="/expanded-visions-c-domain/ev-184/">Cosmic Reality Fracture</a>', '<a href="/expanded-visions-c-domain/ev-185/">Mirror Consciousness Meditation</a>', '<a href="/expanded-visions-c-domain/ev-186/">Cosmic Soul Dispersion</a>', '<a href="/expanded-visions-c-domain/ev-187/">Cosmic Computing Core</a>', '<a href="/expanded-visions-c-domain/ev-188/">Celestial Star Dreams</a>', '<a href="/expanded-visions-c-domain/ev-189/">Cosmic Neural Symphony</a>', '<a href="/expanded-visions-c-domain/ev-190/">Cosmic Meditation Journey</a>', '<a href="/expanded-visions-c-domain/ev-191/">Cosmic Inner Universe</a>', '<a href="/expanded-visions-c-domain/ev-192/">Cosmic Lotus Meditation</a>', '<a href="/expanded-visions-c-domain/ev-193/">Divine Cyber Meditation</a>', '<a href="/expanded-visions-c-domain/ev-194/">Cosmic Meditation Portal</a>', '<a href="/expanded-visions-c-domain/ev-195/">Sacred Geometry Meditation</a>', '<a href="/expanded-visions-c-domain/ev-196/">Cosmic Meditation Transcendence</a>', '<a href="/expanded-visions-c-domain/ev-197/">Cosmic Prayer Moment</a>', '<a href="/expanded-visions-c-domain/ev-198/">Transcendent Crystal Balance</a>', '<a href="/expanded-visions-c-domain/ev-199/">Cosmic Meditation Journey</a>', '<a href="/expanded-visions-c-domain/ev-200/">Cosmic Meditation Harmony</a>', '<a href="/expanded-visions-c-domain/ev-201/">Sacred Chakra Geometry</a>', '<a href="/expanded-visions-c-domain/ev-202/">Meditation Energy Flow</a>', '<a href="/expanded-visions-c-domain/ev-203/">Neon Spiritual Sanctuary</a>', '<a href="/expanded-visions-c-domain/ev-204/">Radiant Mystic Mandala</a>', '<a href="/expanded-visions-c-domain/ev-205/">Celestial Butterfly Transformation</a>', '<a href="/expanded-visions-c-domain/ev-206/">Celestial Dance Ascending</a>', '<a href="/expanded-visions-c-domain/ev-207/">Transcendent Cosmic Gateway</a>', '<a href="/expanded-visions-c-domain/ev-208/">Ethereal Purple Vortex</a>'];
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
    if(captionEl) captionEl.innerHTML=credits[evIdx]||'';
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

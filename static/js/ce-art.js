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
   prefers-reduced-motion. Slides link out to their StockCake source, and the caption under
   each artwork is its photo credit — title, artist where known — with a
   link back to its StockCake page. */
(function(){
  var viewer=document.getElementById('evViewer');
  if(!viewer) return;
  var credits=['Cosmic Mind Spiral by Sania &mdash; <a href="https://stockcake.com/i/cosmic-mind-spiral_2001954_1336090" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mind Awakening by Sania &mdash; <a href="https://stockcake.com/i/cosmic-mind-awakening_2001957_1336090" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mind Awakening by Sania &mdash; <a href="https://stockcake.com/i/cosmic-mind-awakening_2001955_1336090" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Soul Awakening &mdash; <a href="https://stockcake.com/i/cosmic-soul-awakening_1543959_1180543" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Consciousness Spiral &mdash; <a href="https://stockcake.com/i/cosmic-consciousness-spiral_1712079_1240844" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mind Awakening &mdash; <a href="https://stockcake.com/i/cosmic-mind-awakening_1987724_1228631" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Digital Dance &mdash; <a href="https://stockcake.com/i/cosmic-digital-dance_1894966_1304898" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Minds Connect &mdash; <a href="https://stockcake.com/i/cosmic-minds-connect_1727611_1237932" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mind Awakening &mdash; <a href="https://stockcake.com/i/cosmic-mind-awakening_1713884_1236203" target="_blank" rel="noopener">StockCake</a>', 'Digital Cosmic Awakening &mdash; <a href="https://stockcake.com/i/digital-cosmic-awakening_1518284_1171442" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mind Awakening &mdash; <a href="https://stockcake.com/i/cosmic-mind-awakening_1738489_1228831" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Soul Awakening &mdash; <a href="https://stockcake.com/i/cosmic-soul-awakening_2064692_1351912" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Consciousness Awakening &mdash; <a href="https://stockcake.com/i/cosmic-consciousness-awakening_3459129_1719008" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mind Awakening &mdash; <a href="https://stockcake.com/i/cosmic-mind-awakening_1511649_1169924" target="_blank" rel="noopener">StockCake</a>', 'Celestial Dream Vision &mdash; <a href="https://stockcake.com/i/celestial-dream-vision_1843329_1281549" target="_blank" rel="noopener">StockCake</a>', 'Quantum Reality Portal &mdash; <a href="https://stockcake.com/i/quantum-reality-portal_1765687_1246546" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mind Awakening &mdash; <a href="https://stockcake.com/i/cosmic-mind-awakening_1857268_1267666" target="_blank" rel="noopener">StockCake</a>', 'Minds In Harmony &mdash; <a href="https://stockcake.com/i/minds-in-harmony_1649573_1180985" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Meditation Awakening &mdash; <a href="https://stockcake.com/i/cosmic-meditation-awakening_3591693_1705196" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Souls Ascending &mdash; <a href="https://stockcake.com/i/cosmic-souls-ascending_1878292_1258098" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mind Awakening &mdash; <a href="https://stockcake.com/i/cosmic-mind-awakening_2058018_1289639" target="_blank" rel="noopener">StockCake</a>', 'Minds Beyond Reality &mdash; <a href="https://stockcake.com/i/minds-beyond-reality_1892517_1280184" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Spiral Dance &mdash; <a href="https://stockcake.com/i/cosmic-spiral-dance_1551105_1183909" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mirror Souls &mdash; <a href="https://stockcake.com/i/cosmic-mirror-souls_1711287_1212447" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Sacred Geometry &mdash; <a href="https://stockcake.com/i/cosmic-sacred-geometry_1518255_1172093" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mind Awakening &mdash; <a href="https://stockcake.com/i/cosmic-mind-awakening_1670175_1215249" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Spirit Awakening &mdash; <a href="https://stockcake.com/i/cosmic-spirit-awakening_1843512_1217667" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Soul Awakening &mdash; <a href="https://stockcake.com/i/cosmic-soul-awakening_2036342_1311316" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Portal Gateway &mdash; <a href="https://stockcake.com/i/cosmic-portal-gateway_3405064_1590675" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Fractal Visages &mdash; <a href="https://stockcake.com/i/cosmic-fractal-visages_3030358_1529444" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Spiral Dance &mdash; <a href="https://stockcake.com/i/cosmic-spiral-dance_1901794_1260723" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Digital Consciousness &mdash; <a href="https://stockcake.com/i/cosmic-digital-consciousness_3828389_1734549" target="_blank" rel="noopener">StockCake</a>', 'Spiral Spirit Circle &mdash; <a href="https://stockcake.com/i/spiral-spirit-circle_1707753_1197673" target="_blank" rel="noopener">StockCake</a>', 'Luminous Spiral Dance &mdash; <a href="https://stockcake.com/i/luminous-spiral-dance_1524625_1176307" target="_blank" rel="noopener">StockCake</a>', 'Ethereal Cosmic Mathematics &mdash; <a href="https://stockcake.com/i/ethereal-cosmic-mathematics_2889185_1566784" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Spiritual Ascension &mdash; <a href="https://stockcake.com/i/cosmic-spiritual-ascension_3634802_1764813" target="_blank" rel="noopener">StockCake</a>', 'Ascending Spiritual Unity &mdash; <a href="https://stockcake.com/i/ascending-spiritual-unity_3767200_1720575" target="_blank" rel="noopener">StockCake</a>', 'Dimensional Vortex Ascension &mdash; <a href="https://stockcake.com/i/dimensional-vortex-ascension_2498346_1498120" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Sacred Geometry &mdash; <a href="https://stockcake.com/i/cosmic-sacred-geometry_4695885_2005129" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Energy Flow &mdash; <a href="https://stockcake.com/i/cosmic-energy-flow_1911960_1285413" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mind Awakening &mdash; <a href="https://stockcake.com/i/cosmic-mind-awakening_1843354_1274480" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mind Illuminated &mdash; <a href="https://stockcake.com/i/cosmic-mind-illuminated_2820218_1459981" target="_blank" rel="noopener">StockCake</a>', 'Universal Energy Flows &mdash; <a href="https://stockcake.com/i/universal-energy-flows_1524854_1174714" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Spiral Dance &mdash; <a href="https://stockcake.com/i/cosmic-spiral-dance_1782705_1230856" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Spiral Vortex &mdash; <a href="https://stockcake.com/i/cosmic-spiral-vortex_2179252_1326543" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Ascension Spiral &mdash; <a href="https://stockcake.com/i/cosmic-ascension-spiral_2090677_1312528" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Spirit Rising &mdash; <a href="https://stockcake.com/i/cosmic-spirit-rising_1892695_1285217" target="_blank" rel="noopener">StockCake</a>', 'Spiritual Energy Ascending &mdash; <a href="https://stockcake.com/i/spiritual-energy-ascending_3354791_1638402" target="_blank" rel="noopener">StockCake</a>', 'Minds In Harmony &mdash; <a href="https://stockcake.com/i/minds-in-harmony_1924245_1272345" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Energy Spiral &mdash; <a href="https://stockcake.com/i/cosmic-energy-spiral_1648477_1211838" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Spirit Awakens &mdash; <a href="https://stockcake.com/i/cosmic-spirit-awakens_1573981_1187218" target="_blank" rel="noopener">StockCake</a>', 'Consciousness Meets Light &mdash; <a href="https://stockcake.com/i/consciousness-meets-light_1581910_1184223" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Eye Awakens &mdash; <a href="https://stockcake.com/i/cosmic-eye-awakens_1654814_1206540" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Soul Connection &mdash; <a href="https://stockcake.com/i/cosmic-soul-connection_3294774_1701481" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Intelligence Spirals &mdash; <a href="https://stockcake.com/i/cosmic-intelligence-spirals_1491238_1166333" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mind Energy &mdash; <a href="https://stockcake.com/i/cosmic-mind-energy_3779357_1744016" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mind Awakening by Sania &mdash; <a href="https://stockcake.com/i/cosmic-mind-awakening_2001956_1336090" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Spiritual Ascension &mdash; <a href="https://stockcake.com/i/cosmic-spiritual-ascension_1588747_1184181" target="_blank" rel="noopener">StockCake</a>', 'Ethereal Spirit Awakens &mdash; <a href="https://stockcake.com/i/ethereal-spirit-awakens_1586214_1188997" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Voice Awakening &mdash; <a href="https://stockcake.com/i/cosmic-voice-awakening_1667450_1213938" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Consciousness Portrait &mdash; <a href="https://stockcake.com/i/cosmic-consciousness-portrait_4100808_1792874" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Consciousness Connected &mdash; <a href="https://stockcake.com/i/cosmic-consciousness-connected_1739790_1240222" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Consciousness Awakening &mdash; <a href="https://stockcake.com/i/cosmic-consciousness-awakening_2060728_1310658" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Energy Awakening &mdash; <a href="https://stockcake.com/i/cosmic-energy-awakening_1872679_1280616" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Face Dreams &mdash; <a href="https://stockcake.com/i/cosmic-face-dreams_1901125_1282395" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Energy Spiral &mdash; <a href="https://stockcake.com/i/cosmic-energy-spiral_1858446_1262285" target="_blank" rel="noopener">StockCake</a>', 'Divine Energy Pathway &mdash; <a href="https://stockcake.com/i/divine-energy-pathway_2157727_1370806" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Soul Awakening &mdash; <a href="https://stockcake.com/i/cosmic-soul-awakening_1829795_1260849" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Soul Awakening &mdash; <a href="https://stockcake.com/i/cosmic-soul-awakening_1923131_1246346" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mind Illuminated &mdash; <a href="https://stockcake.com/i/cosmic-mind-illuminated_3239566_1306228" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Souls Dancing &mdash; <a href="https://stockcake.com/i/cosmic-souls-dancing_1705417_1224730" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Consciousness Rising &mdash; <a href="https://stockcake.com/i/cosmic-consciousness-rising_2217363_1369475" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Consciousness Awakening &mdash; <a href="https://stockcake.com/i/cosmic-consciousness-awakening_3685046_1706198" target="_blank" rel="noopener">StockCake</a>', 'Celestial Spiral Ascension &mdash; <a href="https://stockcake.com/i/celestial-spiral-ascension_1579007_1190353" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Spirit Ascending &mdash; <a href="https://stockcake.com/i/cosmic-spirit-ascending_1570731_1188669" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Energy Ascension &mdash; <a href="https://stockcake.com/i/cosmic-energy-ascension_2460298_1348400" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mind Awakening &mdash; <a href="https://stockcake.com/i/cosmic-mind-awakening_1847243_1287601" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Sacred Spiral &mdash; <a href="https://stockcake.com/i/cosmic-sacred-spiral_1906957_1266925" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Spirit Awakening &mdash; <a href="https://stockcake.com/i/cosmic-spirit-awakening_1660324_1222232" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Consciousness Awakening &mdash; <a href="https://stockcake.com/i/cosmic-consciousness-awakening_3160377_1555385" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Energy Spiral &mdash; <a href="https://stockcake.com/i/cosmic-energy-spiral_1546718_1180656" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Sacred Silence &mdash; <a href="https://stockcake.com/i/cosmic-sacred-silence_2058010_1360208" target="_blank" rel="noopener">StockCake</a>', 'Consciousness Meets Cosmos &mdash; <a href="https://stockcake.com/i/consciousness-meets-cosmos_1934159_1277652" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Mind Spiral &mdash; <a href="https://stockcake.com/i/cosmic-mind-spiral_1629236_1197828" target="_blank" rel="noopener">StockCake</a>', 'Celestial Thought Being &mdash; <a href="https://stockcake.com/i/celestial-thought-being_2815453_1545054" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Divine Dreams &mdash; <a href="https://stockcake.com/i/cosmic-divine-dreams_1496798_1168480" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Energy Spiral &mdash; <a href="https://stockcake.com/i/cosmic-energy-spiral_1644403_1217256" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Energy Transformation &mdash; <a href="https://stockcake.com/i/cosmic-energy-transformation_3437287_1704108" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Sacred Stretch &mdash; <a href="https://stockcake.com/i/cosmic-sacred-stretch_2352040_1352502" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Soul Reflections &mdash; <a href="https://stockcake.com/i/cosmic-soul-reflections_2556693_1510005" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Consciousness Convergence &mdash; <a href="https://stockcake.com/i/cosmic-consciousness-convergence_2940661_1434388" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Sacred Awakening &mdash; <a href="https://stockcake.com/i/cosmic-sacred-awakening_1533370_1175014" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Eye Portal &mdash; <a href="https://stockcake.com/i/cosmic-eye-portal_2533665_1388723" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Spiral Ascension &mdash; <a href="https://stockcake.com/i/cosmic-spiral-ascension_1617935_1206063" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Knowledge Spiral &mdash; <a href="https://stockcake.com/i/cosmic-knowledge-spiral_2329118_1326215" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Dream Portrait &mdash; <a href="https://stockcake.com/i/cosmic-dream-portrait_1759626_1256926" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Consciousness Awakening &mdash; <a href="https://stockcake.com/i/cosmic-consciousness-awakening_3148486_1657813" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Consciousness Awakening &mdash; <a href="https://stockcake.com/i/cosmic-consciousness-awakening_3908945_1768864" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Brain Ascension &mdash; <a href="https://stockcake.com/i/cosmic-brain-ascension_1642348_1201847" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Horror Portal &mdash; <a href="https://stockcake.com/i/cosmic-horror-portal_1959885_1326219" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Meditation Awakening &mdash; <a href="https://stockcake.com/i/cosmic-meditation-awakening_1773384_1247258" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Energy Ascension &mdash; <a href="https://stockcake.com/i/cosmic-energy-ascension_2680537_1399297" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Eye Awakens &mdash; <a href="https://stockcake.com/i/cosmic-eye-awakens_5050974_2086933" target="_blank" rel="noopener">StockCake</a>', 'Cosmic Energy Nexus &mdash; <a href="https://stockcake.com/i/cosmic-energy-nexus_2470360_1493957" target="_blank" rel="noopener">StockCake</a>'];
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

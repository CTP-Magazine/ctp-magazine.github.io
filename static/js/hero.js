
    /* Hero dissolve — true dissolve, as on the CTP-EOS site: the incoming slide
       is placed fully opaque UNDERNEATH the outgoing one, and the outgoing slide
       melts away on top of it over 2.8s. Random order, 11-second interval.
       Topic pages anchor the rotator on their own hero (the slide marked
       is-active in the markup); the /topics/ directory starts on a random
       hero (data-random-start). "< >" arrows step one hero at a time. */
    (function(){
      var viewport = document.querySelector('.hero-viewport');
      if(!viewport) return;
      var slides = [].slice.call(viewport.querySelectorAll('.hero-slide'));
      if(slides.length < 2) return;
      var heroIdx = 0, timer = null;
      /* Mobile delivery (Dec 4 2026 policy): non-active slides carry no
         src/srcset in the markup — only data-src/data-srcset — so the
         browser downloads nothing for them on page load. loadSlide
         promotes the data attributes to real ones just before a slide
         is shown, so the phone fetches only the slide it is about to see. */
      function loadSlide(s){
        var pic = s.querySelector('picture');
        var source = pic ? pic.querySelector('source') : null;
        var img = s.querySelector('img');
        if(source && source.getAttribute('data-srcset')){
          source.setAttribute('srcset', source.getAttribute('data-srcset'));
          source.removeAttribute('data-srcset');
        }
        if(img && img.getAttribute('data-src')){
          if(img.getAttribute('data-srcset')){
            img.setAttribute('srcset', img.getAttribute('data-srcset'));
            img.removeAttribute('data-srcset');
          }
          img.setAttribute('src', img.getAttribute('data-src'));
          img.removeAttribute('data-src');
        }
      }
      /* Start on the slide marked is-active (a topic page anchors its own
         hero first), or on a random slide when data-random-start is set
         (the /topics/ directory page). */
      slides.forEach(function(s, i){ if(s.classList.contains('is-active')) heroIdx = i; });
      if(viewport.getAttribute('data-random-start') === 'true'){
        heroIdx = Math.floor(Math.random() * slides.length);
        slides.forEach(function(s, i){
          var link = s.querySelector('a');
          if(i === heroIdx){
            loadSlide(s);
            s.classList.add('is-active');
            s.removeAttribute('aria-hidden');
            if(link) link.removeAttribute('tabindex');
          } else {
            s.classList.remove('is-active');
            s.classList.remove('is-leaving');
            s.setAttribute('aria-hidden', 'true');
            if(link) link.setAttribute('tabindex', '-1');
          }
        });
      }
      var reduceMotion = false;
      try{ reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches; }catch(e){}
      function showHero(idx){
        var prevSlide = slides[heroIdx];
        heroIdx = (idx + slides.length) % slides.length;
        var nextSlide = slides[heroIdx];
        loadSlide(nextSlide);
        slides.forEach(function(s){
          var link = s.querySelector('a');
          if(s === nextSlide){
            s.classList.remove('is-leaving');
            s.classList.add('is-active');
            s.removeAttribute('aria-hidden');
            if(link) link.removeAttribute('tabindex');
          } else if(s === prevSlide){
            s.classList.remove('is-active');
            s.classList.add('is-leaving');
            s.setAttribute('aria-hidden','true');
            if(link) link.setAttribute('tabindex','-1');
          } else {
            s.classList.remove('is-active');
            s.classList.remove('is-leaving');
            s.setAttribute('aria-hidden','true');
            if(link) link.setAttribute('tabindex','-1');
          }
        });
      }
      function randomHero(){
        if(slides.length < 2) return heroIdx;
        var pool = [];
        for(var i=0;i<slides.length;i++){ if(i!==heroIdx) pool.push(i); }
        return pool[Math.floor(Math.random()*pool.length)];
      }
      function nextHero(){
        var target = randomHero();
        loadSlide(slides[target]);
        var img = slides[target].querySelector('img');
        var done = false;
        function go(){ if(!done){ done=true; showHero(target); } }
        if(img && img.decode){
          var p = null;
          try{ p = img.decode(); }catch(e){}
          if(p && p.then){ p.then(go,go); setTimeout(go,600); } else { go(); }
        } else { go(); }
      }
      function stop(){ if(timer){ clearInterval(timer); timer=null; } }
      function start(){
        stop();
        if(reduceMotion || slides.length < 2) return;
        timer = setInterval(nextHero, 11000);
      }
      document.addEventListener('visibilitychange', function(){ if(document.hidden){ stop(); } else { start(); } });
      /* "< >" arrows (topic rotator only — the homepage hero has none):
         step one hero at a time in order and restart the 11s timer. */
      var prevBtn = viewport.querySelector('.hero-prev');
      var nextBtn = viewport.querySelector('.hero-next');
      if(prevBtn){ prevBtn.addEventListener('click', function(){ showHero(heroIdx - 1); start(); }); }
      if(nextBtn){ nextBtn.addEventListener('click', function(){ showHero(heroIdx + 1); start(); }); }
      start();
    })();
    
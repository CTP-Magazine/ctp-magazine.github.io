
      /* CTPVerse Sites random rotator — picks a random sister site every 5s,
         never the one currently showing; plain static swap, no fade. */
      (function () {
        var sites = [
          { name: "CTPVerse Dashboard", href: "https://ctpverse.github.io/", img: "/assets/sites/ctpverse-org-avatar.jpg",mob:"/assets/sites/ctpverse-org-avatar-mobile.jpg" },
          { name: "CTP-EOS", href: "https://ctp-eos.github.io/", img: "/assets/sites/ctp-eos-triangle-logo.jpg",mob:"/assets/sites/ctp-eos-triangle-logo-mobile.jpg" },
          { name: "FIN-DSP", href: "https://fin-dsp.github.io/", img: "/assets/sites/findsp-logo-200x200.jpg",mob:"/assets/sites/findsp-logo-200x200-mobile.jpg" },
          { name: "CTP Music Portal", href: "https://ctp-music.github.io/", img: "/assets/sites/ctp-music-org-avatar.jpg",mob:"/assets/sites/ctp-music-org-avatar-mobile.jpg" },
          { name: "CTP Space Systems", href: "https://ctp-space-systems.github.io/", img: "/assets/sites/ctp-space-systems-banner-plain.jpg",mob:"/assets/sites/ctp-space-systems-banner-plain-360.jpg" },
          { name: "CTP Space Systems", href: "https://ctp-space-systems.github.io/", img: "/assets/sites/ctp-space-systems-banner-logo-above.jpg",mob:"/assets/sites/ctp-space-systems-banner-logo-above-360.jpg" },
          { name: "CTP Space Systems", href: "https://ctp-space-systems.github.io/", img: "/assets/sites/ctp-space-systems-banner-logo-below.jpg",mob:"/assets/sites/ctp-space-systems-banner-logo-below-360.jpg" },
          { name: "CTP-PSY", href: "https://ctp-psy.github.io/", img: "/assets/sites/ctp-psy-org-avatar.jpg",mob:"/assets/sites/ctp-psy-org-avatar-mobile.jpg" },
          { name: "CTPETEAMS", href: "https://ctpeteams.github.io/", img: "/assets/sites/ctpeteams-logo-400.jpg",mob:"/assets/sites/ctpeteams-logo-400-mobile.jpg" },
          { name: "CTPIDM", href: "https://ctpidm.github.io/", img: "/assets/sites/ctpidm-org-avatar.jpg",mob:"/assets/sites/ctpidm-org-avatar-mobile.jpg" },
          { name: "CTP The Great Pyramid Project", href: "https://ctp-tgp.github.io/", img: "/assets/sites/ctptgp-footer.jpg",mob:"/assets/sites/ctptgp-footer-mobile.jpg" },
          { name: "CTPENN", href: "https://ctpenn.github.io/", img: "/assets/sites/ctpenn-org-avatar.jpg",mob:"/assets/sites/ctpenn-org-avatar-mobile.jpg" },
          { name: "Club CTP", href: "https://club-ctp.github.io/", img: "/assets/sites/club-ctp-logo.png",mob:"/assets/sites/club-ctp-logo-mobile.jpg" },
          { name: "CTP Energy", href: "https://ctp-energy.github.io/", img: "/assets/sites/ctp-energy-logo.jpg",mob:"/assets/sites/ctp-energy-logo-mobile.jpg" },
          { name: "Follow FIN-DSP on SoundCloud", href: "https://soundcloud.com/fin-dsp", img: "/assets/sites/follow-fin-dsp-soundcloud.jpg",mob:"/assets/sites/follow-fin-dsp-soundcloud-mobile.jpg" },
    {name:'Follow FIN-DSP on YouTube',href:'https://www.youtube.com/@FIN-DSP',img:'/assets/sites/follow-fin-dsp-youtube.jpg',mob:'/assets/sites/follow-fin-dsp-youtube-mobile.jpg'}
        ];
        var link = document.getElementById("ctpsitesLink");
        var img = document.getElementById("ctpsitesImg");
        if (!link || !img) return;
        var idx = 0;
  var mq=window.matchMedia?window.matchMedia('(max-width: 767px)'):null;
  function isMobile(){ return !!(mq&&mq.matches); }
        function show(i) {
          idx = i;
          var s = sites[i];
          img.src = isMobile()&&s.mob?s.mob:s.img;
          img.alt = s.name;
          link.href = s.href;
          link.title = s.name + " — visit the site";
          link.setAttribute("aria-label", s.name);
        }
        function randomNext() {
          if (document.hidden) return;
          var n = idx;
          while (n === idx) { n = Math.floor(Math.random() * sites.length); }
          show(n);
        }
        show(0);
        if(mq&&mq.addEventListener){ mq.addEventListener('change',function(){ show(idx); }); }
        else if(mq&&mq.addListener){ mq.addListener(function(){ show(idx); }); }
        setInterval(randomNext, 5000);
      })();
    

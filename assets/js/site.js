/* =========================================================
   The Vijayran Palace — Luxury Heritage Motion Engine
   Bespoke Luxury Motion & Interaction System
   Lenis + GSAP ScrollTrigger + Magnetic Cursor + 3D Tilt
   ========================================================= */

(() => {
  'use strict';

  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const isTouch = matchMedia('(hover: none), (pointer: coarse)').matches;

  /* ---------- Lenis Smooth Scroll Engine ---------- */
  let lenis = null;
  if (window.Lenis && !reduce) {
    lenis = new Lenis({
      duration: 1.25,
      easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
      smoothWheel: true,
      wheelMultiplier: 0.95
    });

    if (window.gsap && window.ScrollTrigger) {
      gsap.registerPlugin(ScrollTrigger);
      lenis.on('scroll', ScrollTrigger.update);
      gsap.ticker.add((time) => lenis.raf(time * 1000));
      gsap.ticker.lagSmoothing(0);
    } else {
      const raf = (time) => {
        lenis.raf(time);
        requestAnimationFrame(raf);
      };
      requestAnimationFrame(raf);
    }
  }

  /* Internal anchor smooth scroll */
  $$('a[href^="#"]').forEach((a) => {
    a.addEventListener('click', (e) => {
      const href = a.getAttribute('href');
      if (!href || href === '#' || href.length < 2) return;
      const target = $(href);
      if (!target) return;
      e.preventDefault();
      if (lenis) {
        lenis.scrollTo(target, { offset: -90 });
      } else {
        target.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
      }
    });
  });

  /* ---------- Bespoke Magnetic Luxury Cursor ---------- */
  if (!isTouch && !reduce) {
    const cursor = document.createElement('div');
    cursor.className = 'lux_cursor';
    const ring = document.createElement('div');
    ring.className = 'lux_cursor_ring';
    const label = document.createElement('span');
    label.className = 'lux_cursor_label';
    label.textContent = '';
    ring.appendChild(label);
    document.body.appendChild(cursor);
    document.body.appendChild(ring);

    let mouse = { x: -100, y: -100 };
    let ringPos = { x: -100, y: -100 };

    window.addEventListener('pointermove', (e) => {
      mouse.x = e.clientX;
      mouse.y = e.clientY;
      cursor.style.transform = `translate3d(${mouse.x}px, ${mouse.y}px, 0) translate(-50%, -50%)`;
    }, { passive: true });

    const tick = () => {
      ringPos.x += (mouse.x - ringPos.x) * 0.16;
      ringPos.y += (mouse.y - ringPos.y) * 0.16;
      ring.style.transform = `translate3d(${ringPos.x}px, ${ringPos.y}px, 0) translate(-50%, -50%)`;
      requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);

    const setupCursorTriggers = () => {
      // Suite cards
      $$('.camp_card').forEach((card) => {
        card.addEventListener('mouseenter', () => {
          ring.classList.add('is-hover');
          label.textContent = 'EXPLORE ↗';
        });
        card.addEventListener('mouseleave', () => {
          ring.classList.remove('is-hover');
          label.textContent = '';
        });
      });

      // Experience Pillars
      $$('.pillar_item').forEach((pillar) => {
        pillar.addEventListener('mouseenter', () => {
          ring.classList.add('is-hover');
          label.textContent = 'DISCOVER';
        });
        pillar.addEventListener('mouseleave', () => {
          ring.classList.remove('is-hover');
          label.textContent = '';
        });
      });

      // Ribbon reel
      const ribbon = $('.bottom_image_ribbon');
      if (ribbon) {
        ribbon.addEventListener('mouseenter', () => {
          ring.classList.add('is-hover');
          label.textContent = 'DRAG';
        });
        ribbon.addEventListener('mouseleave', () => {
          ring.classList.remove('is-hover');
          label.textContent = '';
        });
      }

      // Buttons and links
      $$('button, .main_b, .d_b_w, .l_b_w, .y_b_w, .nav_logo, .menu_trigger').forEach((btn) => {
        btn.addEventListener('mouseenter', () => {
          ring.style.borderColor = 'var(--sujan-gold)';
          ring.style.transform += ' scale(1.15)';
        });
        btn.addEventListener('mouseleave', () => {
          ring.style.borderColor = '';
        });
      });
    };

    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', setupCursorTriggers);
    } else {
      setupCursorTriggers();
    }
  }

  /* ---------- Header Glass & Scroll Behavior ---------- */
  const header = $('.g_nav_w');
  const hero = $('.hero_s');

  const onScroll = () => {
    const y = window.scrollY || window.pageYOffset;
    if (header) {
      header.classList.toggle('has-bg', !hero || y > 280);
    }
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ---------- Fullscreen Menu Overlay ---------- */
  const menuTrigger = $('.menu_trigger');
  const menuOverlay = $('.g_nav_open');

  const toggleMenu = (open) => {
    if (!menuOverlay) return;
    const isOpen = open !== undefined ? open : !menuOverlay.classList.contains('open');
    menuOverlay.classList.toggle('open', isOpen);
    header?.classList.toggle('menu-open', isOpen);
    document.body.classList.toggle('no-scroll', isOpen);
    if (lenis) isOpen ? lenis.stop() : lenis.start();
  };

  menuTrigger?.addEventListener('click', () => toggleMenu());
  $$('a', menuOverlay || document.body).forEach((a) => {
    a.addEventListener('click', () => toggleMenu(false));
  });

  /* ---------- Book Now Dropdown ---------- */
  const bookWrapper = $('.book_wrapper');
  const bookBtn = $('.book_btn');

  bookBtn?.addEventListener('click', (e) => {
    e.stopPropagation();
    bookWrapper?.classList.toggle('open');
  });

  document.addEventListener('click', (e) => {
    if (bookWrapper && !bookWrapper.contains(e.target)) {
      bookWrapper.classList.remove('open');
    }
  });

  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      toggleMenu(false);
      bookWrapper?.classList.remove('open');
    }
  });

  /* ---------- Hero Ambient Video & Sound Toggle ---------- */
  const heroVideo = $('.hero_video');
  const soundBtn = $('.sound_trigger');

  if (heroVideo && soundBtn) {
    soundBtn.addEventListener('click', () => {
      heroVideo.muted = !heroVideo.muted;
      soundBtn.classList.toggle('is-on', !heroVideo.muted);
      if (!heroVideo.muted) {
        heroVideo.play().catch(() => {});
      }
    });
  }

  /* ---------- Bespoke Motion: GSAP ScrollTrigger + Perspective Reveals ---------- */
  if (window.gsap && !reduce) {
    // 1. Hero Aperture & Video Scaling
    const mainVideo = $('.main_video');
    if (mainVideo && hero) {
      gsap.to(mainVideo, {
        scale: 1.2,
        ease: 'none',
        scrollTrigger: {
          trigger: hero,
          start: 'top top',
          end: 'bottom top',
          scrub: true
        }
      });

      // Hero text lift and fade
      gsap.to('.h_p, .hero_telemetry, .scroll_cue, .sound_trigger', {
        opacity: 0,
        y: -40,
        ease: 'none',
        scrollTrigger: {
          trigger: hero,
          start: 'top top',
          end: '65% top',
          scrub: true
        }
      });
    }

    // 2. Line & Heading Perspective Reveals (.d_y > *)
    $$('.d_y > *').forEach((el) => {
      gsap.fromTo(
        el,
        { yPercent: 105, opacity: 0.15 },
        {
          yPercent: 0,
          opacity: 1,
          duration: 1.15,
          ease: 'power3.out',
          scrollTrigger: {
            trigger: el.parentElement,
            start: 'top 88%',
            once: true,
            onEnter: () => {
              const flourish = el.closest('.flourish_draw') || el.querySelector('.flourish_draw');
              flourish?.classList.add('active');
            }
          }
        }
      );
    });

    // 3. Parallax Quote Banner
    const certImg = $('.c_img');
    const certSection = $('.certification_s');
    if (certImg && certSection) {
      gsap.fromTo(
        certImg,
        { yPercent: -10, scale: 1.0 },
        {
          yPercent: 10,
          scale: 1.14,
          ease: 'none',
          scrollTrigger: {
            trigger: certSection,
            start: 'top bottom',
            end: 'bottom top',
            scrub: true
          }
        }
      );
    }

    // 4. Sticky Story Section with Multi-Plane Parallax
    const mm = gsap.matchMedia();
    mm.add('(min-width: 961px)', () => {
      $$('.story_items').forEach((item) => {
        const speed = parseFloat(item.dataset.speed || 1.0);
        gsap.fromTo(
          item,
          { y: 90 * speed },
          {
            y: -110 * speed,
            ease: 'none',
            scrollTrigger: {
              trigger: item,
              start: 'top bottom',
              end: 'bottom top',
              scrub: 0.6
            }
          }
        );

        const img = item.querySelector('img');
        if (img) {
          gsap.fromTo(
            img,
            { scale: 1.02 },
            {
              scale: 1.12,
              ease: 'none',
              scrollTrigger: {
                trigger: item,
                start: 'top bottom',
                end: 'bottom top',
                scrub: true
              }
            }
          );
        }
      });
    });
  }

  /* ---------- 3D Tilt Perspective Cards with Specular Highlight ---------- */
  if (!isTouch && !reduce) {
    $$('.camp_card').forEach((card) => {
      card.addEventListener('mousemove', (e) => {
        const rect = card.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;
        const centerX = rect.width / 2;
        const centerY = rect.height / 2;
        const rotateX = ((y - centerY) / centerY) * -6;
        const rotateY = ((x - centerX) / centerX) * 6;
        card.style.transform = `perspective(1000px) rotateX(${rotateX.toFixed(2)}deg) rotateY(${rotateY.toFixed(2)}deg) translateY(-8px)`;
      });

      card.addEventListener('mouseleave', () => {
        card.style.transform = 'perspective(1000px) rotateX(0deg) rotateY(0deg) translateY(0)';
      });
    });
  }

  /* ---------- Interactive Experience Pillars (Accordion Showcase) ---------- */
  const pillars = $$('.pillar_item');
  pillars.forEach((pillar) => {
    pillar.addEventListener('mouseenter', () => {
      pillars.forEach((p) => p.classList.remove('is-active'));
      pillar.classList.add('is-active');
    });
    pillar.addEventListener('click', () => {
      pillars.forEach((p) => p.classList.remove('is-active'));
      pillar.classList.add('is-active');
    });
  });

  /* ---------- Signature Stays Drag Track & Interactive Progress ---------- */
  const track = $('.camp_track');
  const progressBar = $('.slider_progress_bar');

  if (track) {
    let isDown = false;
    let startX = 0;
    let scrollLeft = 0;
    let moved = 0;

    const updateProgress = () => {
      if (!progressBar) return;
      const maxScroll = track.scrollWidth - track.clientWidth;
      if (maxScroll <= 0) return;
      const progress = (track.scrollLeft / maxScroll) * 100;
      progressBar.style.transform = `translateX(${progress * 2.8}%)`;
    };

    track.addEventListener('scroll', updateProgress, { passive: true });

    track.addEventListener('pointerdown', (e) => {
      if (e.pointerType !== 'mouse') return;
      isDown = true;
      moved = 0;
      startX = e.clientX;
      scrollLeft = track.scrollLeft;
      track.style.cursor = 'grabbing';
      track.style.scrollSnapType = 'none';
    });

    window.addEventListener('pointermove', (e) => {
      if (!isDown) return;
      const dx = e.clientX - startX;
      moved = Math.max(moved, Math.abs(dx));
      track.scrollLeft = scrollLeft - dx;
      updateProgress();
    });

    window.addEventListener('pointerup', () => {
      if (!isDown) return;
      isDown = false;
      track.style.cursor = 'grab';
      track.style.scrollSnapType = 'x proximity';
    });

    track.addEventListener('click', (e) => {
      if (moved > 6) {
        e.preventDefault();
        e.stopPropagation();
      }
    }, true);
  }

  /* ---------- Live Weather Observatory (Kukas, Jaipur) ---------- */
  const LAT = 27.0167;
  const LON = 75.8833;

  const getWeatherIcon = (code, isDay = 1) => {
    if (code === 0 || code === 1) {
      return isDay
        ? '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="12" fill="#D1A555"/><g stroke="#D1A555" stroke-width="2.5" stroke-linecap="round"><path d="M32 8v6M32 50v6M8 32h6M50 32h6M15 15l4 4M45 45l4 4M49 15l-4 4M19 45l-4 4"/></g></svg>'
        : '<svg viewBox="0 0 64 64"><path fill="#D1A555" d="M42 42A18 18 0 0 1 24 12a18 18 0 1 0 28 30 18 18 0 0 1-10 0z"/></svg>';
    }
    if (code === 2 || code === 3) {
      return '<svg viewBox="0 0 64 64"><circle cx="22" cy="24" r="9" fill="#D1A555"/><path fill="#E9E1D6" d="M22 50h26a9.5 9.5 0 0 0 1-18.9A13.5 13.5 0 0 0 23.6 32 8.4 8.4 0 0 0 22 50z"/></svg>';
    }
    if (code >= 51 && code <= 67) {
      return '<svg viewBox="0 0 64 64"><path fill="#E9E1D6" d="M19 38h28a9.5 9.5 0 0 0 1-18.9A14 14 0 0 0 20 21 8.5 8.5 0 0 0 19 38z"/><g stroke="#7FB2E6" stroke-width="2.2" stroke-linecap="round"><path d="M23 44l-3 8M33 44l-3 8M43 44l-3 8"/></g></svg>';
    }
    return '<svg viewBox="0 0 64 64"><path fill="#E9E1D6" d="M19 46h28a10.5 10.5 0 0 0 1.2-20.9A15 15 0 0 0 19.6 28 9.2 9.2 0 0 0 19 46z"/></svg>';
  };

  const getWeatherDesc = (code) => {
    if (code === 0) return 'Clear Sky';
    if (code === 1) return 'Mainly Clear';
    if (code === 2) return 'Partly Cloudy';
    if (code === 3) return 'Overcast';
    if (code >= 45 && code <= 48) return 'Morning Mist';
    if (code >= 51 && code <= 67) return 'Light Rain';
    if (code >= 80 && code <= 82) return 'Showers';
    if (code >= 95) return 'Thunderstorm';
    return 'Clear Sky';
  };

  const loadWeather = async () => {
    try {
      const res = await fetch(
        `https://api.open-meteo.com/v1/forecast?latitude=${LAT}&longitude=${LON}&current=temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m,is_day&daily=weather_code,temperature_2m_max,temperature_2m_min,sunset&timezone=Asia%2FKolkata&forecast_days=5`
      );
      const data = await res.json();
      if (!data || !data.current) return;

      const c = data.current;
      const d = data.daily;
      const temp = Math.round(c.temperature_2m);
      const desc = getWeatherDesc(c.weather_code);
      const icon = getWeatherIcon(c.weather_code, c.is_day);

      const card = $('.wx_card');
      if (card) {
        const iconEl = card.querySelector('.wx_icon');
        const tempEl = card.querySelector('.wx_temp_num');
        const descEl = card.querySelector('.wx_condition');
        const feelsEl = card.querySelector('[data-wx-feels]');
        const humEl = card.querySelector('[data-wx-hum]');
        const windEl = card.querySelector('[data-wx-wind]');
        const sunEl = card.querySelector('[data-wx-sun]');
        const daysEl = card.querySelector('.wx_forecast');

        if (iconEl) iconEl.innerHTML = icon;
        if (tempEl) tempEl.textContent = temp;
        if (descEl) descEl.textContent = desc;
        if (feelsEl) feelsEl.textContent = `${Math.round(c.apparent_temperature)}°C`;
        if (humEl) humEl.textContent = `${Math.round(c.relative_humidity_2m)}%`;
        if (windEl) windEl.textContent = `${Math.round(c.wind_speed_10m)} km/h`;
        if (sunEl && d.sunset && d.sunset[0]) {
          const sunsetTime = new Date(d.sunset[0]).toLocaleTimeString('en-IN', { hour: 'numeric', minute: '2-digit', hour12: true });
          sunEl.textContent = sunsetTime;
        }

        if (daysEl && d.time) {
          daysEl.innerHTML = d.time.slice(0, 5).map((t, idx) => {
            const dayName = idx === 0 ? 'Today' : new Date(t + 'T00:00').toLocaleDateString('en-IN', { weekday: 'short' });
            const dayIcon = getWeatherIcon(d.weather_code[idx], 1);
            const max = Math.round(d.temperature_2m_max[idx]);
            const min = Math.round(d.temperature_2m_min[idx]);
            return `
              <div class="wx_forecast_day">
                <small>${dayName}</small>
                ${dayIcon}
                <b>${max}°</b>
                <span style="font-size:11px;color:#CFC6B9">${min}°</span>
              </div>
            `;
          }).join('');
        }
      }
    } catch (_) {}
  };

  loadWeather();

  /* ---------- Instagram Feed Expansion ---------- */
  const igMoreBtn = $('[data-ig-more]');
  igMoreBtn?.addEventListener('click', () => {
    $$('.ig_tile.hide').forEach((tile) => tile.classList.remove('hide'));
    igMoreBtn.style.display = 'none';
  });

  /* ---------- Year stamp ---------- */
  $$('[data-year]').forEach((el) => {
    el.textContent = new Date().getFullYear();
  });
})();



/* ---------- Authentic Landing Page Motion & Interaction Architecture ---------- */
document.addEventListener('DOMContentLoaded', () => {
  // 1. Split-word text reveals
  function splitWords(el) {
    let i = 0;
    (function w(n) {
      [...n.childNodes].forEach(c => {
        if (c.nodeType === 3) {
          const f = document.createDocumentFragment();
          c.textContent.split(/(\s+)/).forEach(t => {
            if (!t) return;
            if (/^\s+$/.test(t)) {
              f.appendChild(document.createTextNode(' '));
              return;
            }
            const a = document.createElement('span');
            a.className = 'w';
            const b = document.createElement('span');
            b.textContent = t;
            b.style.setProperty('--i', i++);
            a.appendChild(b);
            f.appendChild(a);
          });
          c.replaceWith(f);
        } else if (c.nodeType === 1) w(c);
      });
    })(el);
  }
  document.querySelectorAll('.sp').forEach(splitWords);

  // 2. SVG mask path generation for pen sketch
  const g = document.getElementById('skg');
  const NS = 'http://www.w3.org/2000/svg';
  if (g) {
    let k = 0;
    for (let y = 20; y < 800; y += 58, k++) {
      const p = document.createElementNS(NS, 'path');
      p.setAttribute('d', k % 2 ? `M 1536 ${y + 26} L -160 ${y - 26}` : `M -160 ${y + 26} L 1536 ${y - 26}`);
      p.setAttribute('pathLength', '1');
      p.style.setProperty('--k', k);
      g.appendChild(p);
    }
  }

  // 3. Counter animations
  function cnt(el) {
    const to = parseFloat(el.dataset.c);
    const dec = (el.dataset.c.split('.')[1] || '').length;
    const suf = el.textContent.replace(/[\d.]+/, '');
    const t0 = performance.now();
    (function f(t) {
      const p = Math.min(1, (t - t0) / 1800);
      const e = 1 - Math.pow(1 - p, 3);
      el.textContent = (to * e).toFixed(dec) + suf;
      if (p < 1) requestAnimationFrame(f);
    })(t0);
  }

  // 4. Reveal triggers on IntersectionObserver
  const io = new IntersectionObserver(es => es.forEach(x => {
    if (!x.isIntersecting) return;
    const t = x.target;
    t.classList.add('in');
    if (t.id === 'skw') t.classList.add('draw');
    if (t.dataset.c) cnt(t);
    io.unobserve(t);
  }), { threshold: .05 });

  document.querySelectorAll('.sp, .rv, .fr, #skw, [data-c]').forEach(e => io.observe(e));
  document.querySelectorAll('.cd, .cp, .vl > div').forEach((e, i) => {
    if (!e.classList.contains('rv')) {
      e.classList.add('rv');
      e.style.setProperty('--rd', (i % 4) * .1 + 's');
      io.observe(e);
    }
  });

  // Fallback reveal
  setTimeout(() => document.querySelectorAll('.fr, .rv, .sp').forEach(e => e.classList.add('in')), 6000);

  // 5. Chapters accordion & sticky image stage
  const cb = document.querySelectorAll('#cl button');
  const sg = document.querySelectorAll('#stg div');
  cb.forEach((b, i) => {
    const go = () => {
      cb.forEach((x, j) => x.classList.toggle('on', j === i));
      sg.forEach((x, j) => x.classList.toggle('on', j === j ? (j === i) : false));
    };
    b.onmouseenter = go;
    b.onclick = go;
  });

  // 6. Day strip horizontal accordion
  const its = document.querySelectorAll('#strip .it');
  its.forEach(it => {
    const go = () => its.forEach(x => x.classList.toggle('on', x === it));
    it.onmouseenter = go;
    it.onclick = go;
  });

  // 7. Pinned horizontal scroll rail for Stays
  const sc = document.getElementById('sc');
  const pb = document.getElementById('pb');
  const stg0 = document.getElementById('stays');
  if (sc && pb && stg0) {
    const sp = () => {
      const m = sc.scrollWidth - sc.clientWidth;
      pb.style.width = (20 + 80 * (m ? sc.scrollLeft / m : 0)) + '%';
    };
    sc.addEventListener('scroll', sp, { passive: true });
    sp();

    let trv = 0;
    const pin = () => {
      if (window.innerWidth <= 900) {
        stg0.style.height = '';
        return;
      }
      trv = Math.max(0, sc.scrollWidth - sc.clientWidth);
      stg0.style.height = (window.innerHeight + trv) + 'px';
      mv();
    };
    const mv = () => {
      if (window.innerWidth <= 900 || !trv) return;
      const r = stg0.getBoundingClientRect();
      const q = Math.min(1, Math.max(0, -r.top / trv));
      sc.scrollLeft = q * trv;
    };
    window.addEventListener('scroll', mv, { passive: true });
    window.addEventListener('resize', pin);
    window.addEventListener('load', pin);
    pin();

    // Mouse drag
    let dn = 0, sx = 0, sl = 0;
    sc.addEventListener('mousedown', e => {
      dn = 1;
      sx = e.pageX;
      sl = sc.scrollLeft;
      sc.classList.add('dn');
    });
    window.addEventListener('mouseup', () => {
      dn = 0;
      sc.classList.remove('dn');
    });
    window.addEventListener('mousemove', e => {
      if (dn) {
        e.preventDefault();
        sc.scrollLeft = sl - (e.pageX - sx);
      }
    });
    sc.addEventListener('dragstart', e => e.preventDefault());
  }

  // 8. Header shadow & Parallax shift
  let tk = 0;
  const hd = document.getElementById('hd');
  function onScroll() {
    if (tk) return;
    tk = requestAnimationFrame(() => {
      tk = 0;
      if (hd) hd.classList.toggle('sh', window.scrollY > 10);
      const vh = window.innerHeight;
      document.querySelectorAll('.ph:not(.cd .ph) .pi').forEach(p => {
        if (p.style.backgroundSize === 'contain') return;
        const r = p.parentElement.getBoundingClientRect();
        if (r.bottom < 0 || r.top > vh) return;
        p.style.transform = `translateY(${(r.top + r.height / 2 - vh / 2) * -.06}px)`;
      });
    });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // 9. Overlay menu navigation
  const ov = document.getElementById('ov');
  if (ov) {
    document.querySelectorAll('.ov a').forEach(a => a.onclick = () => ov.classList.remove('open'));
    window.addEventListener('keydown', e => e.key === 'Escape' && ov.classList.remove('open'));
  }
});

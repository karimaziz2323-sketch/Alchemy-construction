/* Alchemy Construction — interactions & motion (vanilla JS, no dependencies) */
(() => {
  'use strict';
  const doc = document.documentElement;
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => Array.from(el.querySelectorAll(s));

  /* ---------- Header: transparent over hero, solid on scroll, hides on scroll down ---------- */
  const header = $('.site-header');
  const callBar = $('.call-bar');
  const hasHero = !!$('.hero, .page-hero');
  let lastY = window.scrollY;
  let ticking = false;

  const onScroll = () => {
    const y = window.scrollY;
    if (header) {
      const scrolled = y > 40;
      header.classList.toggle('is-scrolled', scrolled || !hasHero);
      header.classList.toggle('is-transparent', hasHero && !scrolled);
      const hide = y > 320 && y > lastY && !document.body.classList.contains('menu-open');
      header.classList.toggle('is-hidden', hide);
      document.body.classList.toggle('header-hidden', hide);
    }
    if (callBar) callBar.classList.toggle('is-visible', y > window.innerHeight * 0.6);
    lastY = y;
    ticking = false;
  };
  window.addEventListener('scroll', () => {
    if (!ticking) { requestAnimationFrame(() => { onScroll(); parallax(); progressLines(); }); ticking = true; }
  }, { passive: true });

  /* ---------- Mobile menu ---------- */
  const toggle = $('.menu-toggle');
  const menu = $('.mobile-menu');
  if (toggle && menu) {
    const setOpen = (open) => {
      document.body.classList.toggle('menu-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      menu.toggleAttribute('inert', !open);
      menu.setAttribute('aria-hidden', String(!open));
      if (open) { header && header.classList.remove('is-hidden'); setTimeout(() => { const f = $('a', menu); f && f.focus({ preventScroll: true }); }, 350); }
    };
    setOpen(false);
    toggle.addEventListener('click', () => setOpen(!document.body.classList.contains('menu-open')));
    $$('a', menu).forEach(a => a.addEventListener('click', () => setOpen(false)));
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && document.body.classList.contains('menu-open')) { setOpen(false); toggle.focus(); }
    });
    window.matchMedia('(min-width: 1100px)').addEventListener('change', (e) => { if (e.matches) setOpen(false); });
  }

  /* ---------- Split headings into masked lines (by <br> or data-lines) ---------- */
  $$('.split-lines').forEach((el) => {
    const parts = el.innerHTML.split(/<br\s*\/?>/i);
    el.innerHTML = parts.map((p, i) => `<span class="line" style="--li:${i}"><span>${p.trim()}</span></span>`).join('');
  });

  /* ---------- Word scrub (statement text lights up as you scroll) ---------- */
  const scrubEls = $$('.scrub-words');
  scrubEls.forEach((el) => {
    const walk = (node) => {
      Array.from(node.childNodes).forEach((child) => {
        if (child.nodeType === 3) {
          const frag = document.createDocumentFragment();
          child.textContent.split(/(\s+)/).forEach((tok) => {
            if (!tok) return;
            if (/^\s+$/.test(tok)) { frag.appendChild(document.createTextNode(tok)); return; }
            const s = document.createElement('span'); s.className = 'w'; s.textContent = tok; frag.appendChild(s);
          });
          child.replaceWith(frag);
        } else if (child.nodeType === 1) walk(child);
      });
    };
    walk(el);
    el._words = $$('.w', el);
  });

  /* ---------- Reveal on scroll ---------- */
  const revealEls = $$('[data-reveal], .split-lines');
  if ('IntersectionObserver' in window && !reduceMotion.matches) {
    // Clip-path reveals are observed through their parent: browsers treat a fully clipped element as not intersecting.
    const proxies = new Map();
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          (proxies.get(entry.target) || [entry.target]).forEach((el) => el.classList.add('is-in'));
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -10% 0px', threshold: 0 });
    revealEls.forEach((el) => {
      if (el.dataset.reveal === 'clip' && el.parentElement) {
        const host = el.parentElement;
        if (!proxies.has(host)) { proxies.set(host, host.matches('[data-reveal], .split-lines') ? [host] : []); io.observe(host); }
        proxies.get(host).push(el);
      } else io.observe(el);
    });
  } else {
    revealEls.forEach((el) => el.classList.add('is-in'));
  }
  // Auto-stagger children marked with data-stagger
  $$('[data-stagger]').forEach((group) => {
    const step = parseInt(group.dataset.stagger, 10) || 90;
    $$('[data-reveal]', group).forEach((el, i) => el.style.setProperty('--d', String(i * step)));
  });

  /* ---------- Counters ---------- */
  const counters = $$('[data-count]');
  const runCounter = (el) => {
    const target = parseFloat(el.dataset.count);
    if (reduceMotion.matches) { el.textContent = target; return; }
    const dur = 1600; const start = performance.now();
    const tick = (now) => {
      const p = Math.min((now - start) / dur, 1);
      const eased = 1 - Math.pow(1 - p, 4);
      el.textContent = Math.round(target * eased);
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };
  if ('IntersectionObserver' in window) {
    const cio = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) { runCounter(e.target); cio.unobserve(e.target); } });
    }, { threshold: 0.6 });
    counters.forEach((c) => cio.observe(c));
  } else counters.forEach(runCounter);

  /* ---------- Parallax (transform only, small deltas) ---------- */
  const parallaxEls = $$('[data-parallax]');
  const visible = new Set();
  if ('IntersectionObserver' in window) {
    const pio = new IntersectionObserver((entries) => entries.forEach((e) => e.isIntersecting ? visible.add(e.target) : visible.delete(e.target)));
    parallaxEls.forEach((el) => pio.observe(el));
  }
  function parallax() {
    if (reduceMotion.matches) return;
    const vh = window.innerHeight;
    visible.forEach((el) => {
      const r = el.getBoundingClientRect();
      const speed = parseFloat(el.dataset.parallax) || 0.1;
      const center = r.top + r.height / 2 - vh / 2;
      el.style.transform = `translate3d(0, ${(-center * speed).toFixed(1)}px, 0)`;
    });
    // Statement word scrub
    scrubEls.forEach((el) => {
      const r = el.getBoundingClientRect();
      const p = Math.min(Math.max((vh * 0.85 - r.top) / (r.height + vh * 0.35), 0), 1);
      const n = Math.round(p * el._words.length);
      el._words.forEach((w, i) => w.classList.toggle('on', i < n));
    });
  }

  /* ---------- Process line progress ---------- */
  const processes = $$('.process');
  function progressLines() {
    processes.forEach((proc) => {
      const r = proc.getBoundingClientRect();
      const vh = window.innerHeight;
      const p = Math.min(Math.max((vh * 0.6 - r.top) / r.height, 0), 1);
      proc.style.setProperty('--progress', p.toFixed(3));
      $$('.step', proc).forEach((s) => {
        const sr = s.getBoundingClientRect();
        s.classList.toggle('is-active', sr.top < vh * 0.6);
      });
    });
  }

  /* ---------- Hero slideshow ---------- */
  const hero = $('.hero');
  if (hero) {
    const slides = $$('.hero-slide', hero);
    const dots = $$('.hero-dot', hero);
    const caption = $('.hero-caption', hero);
    let idx = 0; let timer = null;
    const DURATION = 7000;
    const show = (n) => {
      idx = (n + slides.length) % slides.length;
      slides.forEach((s, i) => {
        const on = i === idx;
        s.classList.toggle('is-active', on);
        if (on) { const img = $('img', s); if (img && img.loading === 'lazy') img.loading = 'eager'; }
      });
      dots.forEach((d, i) => {
        d.classList.remove('is-active'); void d.offsetWidth; // restart fill animation
        d.classList.toggle('is-active', i === idx);
        d.setAttribute('aria-current', i === idx ? 'true' : 'false');
      });
      if (caption) caption.textContent = slides[idx].dataset.caption || '';
    };
    const play = () => { stop(); if (!reduceMotion.matches && slides.length > 1) timer = setInterval(() => show(idx + 1), DURATION); };
    const stop = () => { if (timer) clearInterval(timer); timer = null; };
    dots.forEach((d, i) => d.addEventListener('click', () => { show(i); play(); }));
    document.addEventListener('visibilitychange', () => document.hidden ? stop() : play());
    // Pause when hero off-screen to save battery
    if ('IntersectionObserver' in window) new IntersectionObserver((e) => e[0].isIntersecting ? play() : stop()).observe(hero);
    show(0); play();
  }

  /* ---------- Testimonials ---------- */
  $$('.quotes').forEach((wrap) => {
    const items = $$('.quote', wrap);
    const count = $('.quote-count', wrap);
    let i = 0; let t = null;
    const go = (n) => {
      i = (n + items.length) % items.length;
      items.forEach((q, k) => { q.classList.toggle('is-active', k === i); q.setAttribute('aria-hidden', String(k !== i)); });
      if (count) count.textContent = `${String(i + 1).padStart(2, '0')} / ${String(items.length).padStart(2, '0')}`;
    };
    const auto = () => { clearInterval(t); if (!reduceMotion.matches) t = setInterval(() => go(i + 1), 8000); };
    $('.q-prev', wrap)?.addEventListener('click', () => { go(i - 1); auto(); });
    $('.q-next', wrap)?.addEventListener('click', () => { go(i + 1); auto(); });
    wrap.addEventListener('focusin', () => clearInterval(t));
    go(0); auto();
  });

  /* ---------- Portfolio filters ---------- */
  const filterBtns = $$('.filter-btn');
  const gallery = $('.gallery');
  if (filterBtns.length && gallery) {
    const items = $$('.project', gallery);
    filterBtns.forEach((btn) => btn.addEventListener('click', () => {
      const f = btn.dataset.filter;
      filterBtns.forEach((b) => b.setAttribute('aria-pressed', String(b === btn)));
      items.forEach((it) => {
        const match = f === 'all' || it.dataset.cat.split(' ').includes(f);
        if (match) {
          it.classList.remove('is-hidden');
          requestAnimationFrame(() => it.classList.remove('is-hiding'));
        } else {
          it.classList.add('is-hiding');
          setTimeout(() => { if (it.classList.contains('is-hiding')) it.classList.add('is-hidden'); }, reduceMotion.matches ? 0 : 360);
        }
      });
      const live = $('#filter-status');
      if (live) live.textContent = `Showing ${items.filter((it) => f === 'all' || it.dataset.cat.split(' ').includes(f)).length} projects`;
    }));
  }

  /* ---------- Lightbox ---------- */
  const lb = $('.lightbox');
  if (lb && gallery && typeof lb.showModal === 'function') {
    const img = $('img', lb); const title = $('.lb-title', lb); const meta = $('.lb-meta', lb);
    let current = 0;
    const visibleItems = () => $$('.project:not(.is-hidden)', gallery);
    const open = (n) => {
      const list = visibleItems();
      current = (n + list.length) % list.length;
      const it = list[current];
      img.src = it.dataset.full; img.alt = $('img', it).alt;
      title.textContent = $('h3', it).textContent;
      meta.textContent = `${current + 1} / ${list.length}`;
      if (!lb.open) lb.showModal();
    };
    gallery.addEventListener('click', (e) => {
      const it = e.target.closest('.project'); if (!it) return;
      open(visibleItems().indexOf(it));
    });
    $('.lb-close', lb).addEventListener('click', () => lb.close());
    $('.lb-prev', lb).addEventListener('click', () => open(current - 1));
    $('.lb-next', lb).addEventListener('click', () => open(current + 1));
    lb.addEventListener('click', (e) => { if (e.target === lb) lb.close(); });
    lb.addEventListener('keydown', (e) => { if (e.key === 'ArrowLeft') open(current - 1); if (e.key === 'ArrowRight') open(current + 1); });
    // Swipe on touch
    let sx = null;
    lb.addEventListener('touchstart', (e) => { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', (e) => { if (sx === null) return; const dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) open(current + (dx < 0 ? 1 : -1)); sx = null; });
  }

  /* ---------- Services sub-nav: highlight current section ---------- */
  const svcLinks = $$('.svc-nav a');
  if (svcLinks.length && 'IntersectionObserver' in window) {
    const map = new Map(svcLinks.map((a) => [a.getAttribute('href').slice(1), a]));
    const sio = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) {
          svcLinks.forEach((a) => a.classList.remove('is-current'));
          const a = map.get(e.target.id);
          if (a) { a.classList.add('is-current'); const ul = a.closest('ul'); ul.scrollTo({ left: a.offsetLeft - ul.clientWidth / 2 + a.offsetWidth / 2, behavior: reduceMotion.matches ? 'auto' : 'smooth' }); }
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    map.forEach((_, id) => { const s = document.getElementById(id); if (s) sio.observe(s); });
  }

  /* ---------- Contact form ----------
     Static hosting has no server. Set data-endpoint on the form (e.g. a Formspree URL) to receive
     submissions by email. Until then, the form hands the request off as a text message / call. */
  const form = $('#quote-form');
  if (form) {
    const status = $('.form-status', form.parentElement);
    const validate = () => {
      let ok = true; let first = null;
      $$('[required]', form).forEach((input) => {
        const field = input.closest('.field');
        let valid = input.value.trim() !== '';
        if (valid && input.type === 'email') valid = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(input.value.trim());
        if (valid && input.type === 'tel') valid = input.value.replace(/\D/g, '').length >= 10;
        field.classList.toggle('has-error', !valid);
        input.setAttribute('aria-invalid', String(!valid));
        if (!valid) { ok = false; first = first || input; }
      });
      if (first) first.focus();
      return ok;
    };
    $$('input, textarea, select', form).forEach((el) => el.addEventListener('blur', () => {
      if (el.required && el.closest('.field').classList.contains('has-error')) validate();
    }));
    // Phone mask (US)
    const phone = $('input[type="tel"]', form);
    phone && phone.addEventListener('input', () => {
      const d = phone.value.replace(/\D/g, '').slice(0, 10);
      phone.value = d.length > 6 ? `(${d.slice(0, 3)}) ${d.slice(3, 6)}-${d.slice(6)}` : d.length > 3 ? `(${d.slice(0, 3)}) ${d.slice(3)}` : d;
    });
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      if (!validate()) return;
      const data = new FormData(form);
      if (data.get('website')) return; // honeypot
      const btn = $('button[type="submit"]', form);
      const endpoint = form.dataset.endpoint;
      const services = data.getAll('service').join(', ') || 'Not specified';
      const summary = `Hi Alchemy Construction, I'm ${data.get('name')}. Project: ${services}. City: ${data.get('city') || '-'}. Budget: ${data.get('budget') || '-'}. Timeline: ${data.get('timeline') || '-'}. ${data.get('message') || ''} Call me at ${data.get('phone')}${data.get('email') ? ' / ' + data.get('email') : ''}.`;
      if (endpoint) {
        btn.classList.add('is-loading'); btn.querySelector('span').textContent = 'Sending…';
        try {
          const res = await fetch(endpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } });
          if (!res.ok) throw new Error('Request failed');
          form.hidden = true;
          status.innerHTML = '<h3>Thank you — we’ve got it.</h3><p>A member of our team will call you within one business day to set up your consultation.</p>';
          status.classList.add('is-visible'); status.focus();
        } catch (err) {
          btn.classList.remove('is-loading'); btn.querySelector('span').textContent = 'Request my consultation';
          status.innerHTML = '<p>Something went wrong sending your request. Please call us at <a href="tel:+14077317903">(407) 731-7903</a>.</p>';
          status.classList.add('is-visible');
        }
      } else {
        const sms = `sms:+14077317903${/iPhone|iPad|Mac/.test(navigator.userAgent) ? '&' : '?'}body=${encodeURIComponent(summary)}`;
        status.innerHTML = `<h3>Almost done — send it our way.</h3><p>Choose how to send your project details to our team. We usually respond the same day.</p><div class="btn-row"><a class="btn" href="${sms}"><span>Text my details</span></a><a class="btn btn--ghost" href="mailto:info@alchemy-home.com?subject=${encodeURIComponent('Consultation request – ' + data.get('name'))}&body=${encodeURIComponent(summary)}"><span>Email my details</span></a><a class="btn btn--ghost" href="tel:+14077317903"><span>Call (407) 731-7903</span></a></div>`;
        status.classList.add('is-visible'); status.setAttribute('tabindex', '-1'); status.focus();
      }
    });
  }

  /* ---------- Fit the hero wordmark to the container width ---------- */
  const wordWrap = $('.hero-word-wrap');
  if (wordWrap) {
    const word = $('.hero-word', wordWrap);
    const fit = () => {
      wordWrap.style.fontSize = '100px';
      const w = word.scrollWidth;
      const avail = wordWrap.parentElement.clientWidth;
      if (w) wordWrap.style.fontSize = `${Math.min(100 * avail / w, 420).toFixed(2)}px`;
    };
    fit();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
    window.addEventListener('resize', fit, { passive: true });
  }

  /* ---------- Micro-interactions ---------- */
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  // Rolling labels on buttons and arrow links
  $$('.btn > span:first-child, .link-arrow > span:first-child, .header-cta > span').forEach((span) => {
    if (span.querySelector('.roll')) return;
    const text = span.textContent;
    span.innerHTML = `<span class="roll"><span>${text}</span><span aria-hidden="true">${text}</span></span>`;
  });

  if (finePointer && !reduceMotion.matches) {
    // Magnetic buttons: drift a few pixels toward the cursor
    $$('.btn, .round-btn, .service-row .arrow, .menu-toggle').forEach((el) => {
      el.classList.add('magnetic');
      const host = el.classList.contains('arrow') ? el.closest('.service-row') : el;
      host.addEventListener('pointermove', (e) => {
        const r = el.getBoundingClientRect();
        const clamp = (v) => Math.max(-1, Math.min(1, v));
        const dx = clamp((e.clientX - (r.left + r.width / 2)) / r.width);
        const dy = clamp((e.clientY - (r.top + r.height / 2)) / r.height);
        el.style.transform = `translate(${(dx * 8).toFixed(1)}px, ${(dy * 6).toFixed(1)}px)`;
      });
      host.addEventListener('pointerleave', () => { el.style.transform = ''; });
    });

    // Sliding highlight behind the nav links
    const navUl = $('.nav ul');
    if (navUl) {
      const pill = document.createElement('span'); pill.className = 'nav-pill'; navUl.prepend(pill);
      $('.nav').classList.add('has-pill');
      const moveTo = (a) => {
        if (!a) { pill.style.opacity = '0'; return; }
        pill.style.width = `${a.offsetWidth}px`;
        pill.style.transform = `translateX(${a.parentElement.offsetLeft}px)`;
        pill.style.opacity = '1';
      };
      const current = $('a[aria-current="page"]', navUl);
      requestAnimationFrame(() => moveTo(current));
      $$('a', navUl).forEach((a) => a.addEventListener('pointerenter', () => moveTo(a)));
      navUl.addEventListener('pointerleave', () => moveTo(current));
      window.addEventListener('resize', () => moveTo(current), { passive: true });
    }

    // "View" chip that follows the cursor over project images
    const projects = $$('.project');
    if (projects.length) {
      const chip = document.createElement('div');
      chip.className = 'cursor-chip'; chip.setAttribute('aria-hidden', 'true'); chip.textContent = 'View';
      document.body.appendChild(chip); document.body.classList.add('has-chip');
      window.addEventListener('pointermove', (e) => { chip.style.setProperty('--x', `${e.clientX}px`); chip.style.setProperty('--y', `${e.clientY}px`); }, { passive: true });
      projects.forEach((p) => {
        p.addEventListener('pointerenter', () => chip.classList.add('is-on'));
        p.addEventListener('pointerleave', () => chip.classList.remove('is-on'));
      });
    }

    // Services thumbnail trails the cursor inside its row
    $$('.service-row').forEach((row) => {
      const thumb = $('.thumb', row); if (!thumb) return;
      row.addEventListener('pointermove', (e) => {
        const r = row.getBoundingClientRect();
        thumb.style.setProperty('--ty', `${e.clientY - r.top}px`);
        thumb.style.setProperty('--tx', `${Math.min(Math.max(e.clientX - r.left - 130, r.width * 0.45), r.width * 0.78 - 260)}px`);
      });
    });
  }

  // Marquee speeds up with scroll, then eases back
  const mTrack = $('.marquee-track');
  if (mTrack && mTrack.getAnimations && !reduceMotion.matches) {
    let anim = null; let lastScroll = window.scrollY; let boost = 0; let running = false;
    const tickM = () => {
      if (!running) return;
      anim = anim || mTrack.getAnimations()[0];
      const y = window.scrollY; const v = Math.abs(y - lastScroll); lastScroll = y;
      boost = Math.min(boost * 0.92 + v * 0.06, 6);
      if (anim) anim.playbackRate = 1 + boost;
      requestAnimationFrame(tickM);
    };
    new IntersectionObserver((e) => {
      running = e[0].isIntersecting;
      if (running) { lastScroll = window.scrollY; requestAnimationFrame(tickM); }
    }).observe(mTrack.parentElement);
  }

  /* ---------- Year ---------- */
  $$('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });

  onScroll(); parallax(); progressLines();
  window.addEventListener('resize', () => { parallax(); progressLines(); }, { passive: true });
})();

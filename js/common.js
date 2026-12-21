/* Shared behaviour: viewport unit, scroll reveal, hero parallax. */
(function () {
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // --vw that ignores the scrollbar
  const setVw = () => root.style.setProperty('--vw', (document.documentElement.clientWidth / 100) + 'px');
  setVw(); addEventListener('resize', setVw);

  // reveal on scroll
  const io = new IntersectionObserver((es) => {
    es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  document.querySelectorAll('.rv').forEach((el) => io.observe(el));

  // page transitions (soft veil)
  const veil = document.createElement('div'); veil.className = 'veil'; document.body.appendChild(veil);
  addEventListener('pageshow', () => veil.classList.remove('on'));
  const goTo = (href) => { if (reduce) { location.href = href; return; } veil.classList.add('on'); setTimeout(() => { location.href = href; }, 320); };
  window.__go = goTo;
  document.addEventListener('click', (e) => {
    const a = e.target.closest('a[href]');
    if (!a || a.target === '_blank' || e.metaKey || e.ctrlKey || e.shiftKey || e.defaultPrevented) return;
    const href = a.getAttribute('href');
    if (!href || href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('tel:') || /^https?:/.test(href)) return;
    const u = new URL(href, location.href);
    if (u.pathname === location.pathname && u.hash) return;
    e.preventDefault(); goTo(href);
  });

  // hero parallax / settle
  const hero = document.querySelector('.cs-hero img');
  if (hero && !reduce) {
    const onS = () => {
      const r = hero.parentElement.getBoundingClientRect();
      const p = Math.min(1, Math.max(0, 1 - r.bottom / (innerHeight + r.height)));
      hero.style.transform = `scale(${1.08 - p * 0.08}) translateY(${p * 3}%)`;
    };
    onS(); addEventListener('scroll', onS, { passive: true });
  }

})();

/* Motion media: play videos in view, auto-scrolling page shots, mosaic hover */
(() => {
  const vids = document.querySelectorAll('video.mv');
  if (vids.length) {
    const vio = new IntersectionObserver((es) => es.forEach((e) => {
      const v = e.target;
      if (e.isIntersecting) { if (v.preload === 'none') { v.preload = 'auto'; } const p = v.play(); if (p) p.catch(() => {}); }
      else v.pause();
    }), { rootMargin: '120px 0px' });
    vids.forEach((v) => vio.observe(v));
  }
  document.querySelectorAll('.scrollshot').forEach((box) => {
    const im = box.querySelector('img');
    const set = () => { const d = im.offsetHeight - box.clientHeight; box.style.setProperty('--dist', Math.max(0, d) + 'px'); box.style.setProperty('--dur', Math.max(8, d / 90) + 's'); };
    if (im.complete) set(); else im.addEventListener('load', set);
    addEventListener('resize', set);
  });
  document.querySelectorAll('.mosaic').forEach((m) => {
    const tiles = [...m.querySelectorAll('.tile')];
    const cols = parseInt(getComputedStyle(m).getPropertyValue('--cols')) || 6;
    tiles.forEach((t, i) => t.addEventListener('pointerenter', () => {
      const r = Math.floor(i / cols), c = i % cols;
      tiles.forEach((u, j) => {
        const d = Math.abs(Math.floor(j / cols) - r) + Math.abs(j % cols - c);
        if (d <= 1) { clearTimeout(u._t); u._t = setTimeout(() => u.classList.add('on'), d * 90); clearTimeout(u._o); u._o = setTimeout(() => u.classList.remove('on'), 1400 + d * 90); }
      });
    }));
    let k = 0; const auto = setInterval(() => {
      if (!m.isConnected) return clearInterval(auto);
      if (m.matches(':hover')) return;
      const t = tiles[(k = (k + 7) % tiles.length)]; t.classList.add('on'); setTimeout(() => t.classList.remove('on'), 1200);
    }, 650);
  });
})();

/* V2 interactions: sticky nav, clock, copy email, filters, cursor pill,
   command menu, case bar, draggable strip */
(() => {
  const $ = (q, r = document) => r.querySelector(q), $$ = (q, r = document) => [...r.querySelectorAll(q)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const S = window.SITE || { projects: [], rel: '' };

  // sticky nav hairline
  const nav = $('.nav');
  if (nav) { const f = () => nav.classList.toggle('stuck', scrollY > 8); f(); addEventListener('scroll', f, { passive: true }); }

  // local clock (Milan)
  const clocks = $$('.clock');
  if (clocks.length) {
    const fmt = new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Rome' });
    const tick = () => clocks.forEach((c) => { c.textContent = fmt.format(new Date()); });
    tick(); setInterval(tick, 15000);
  }

  // toast + copy email
  let toastEl, tt;
  const toast = (msg) => {
    if (!toastEl) { toastEl = document.createElement('div'); toastEl.className = 'toast'; toastEl.setAttribute('role', 'status'); document.body.appendChild(toastEl); }
    toastEl.textContent = msg; toastEl.classList.add('on'); clearTimeout(tt); tt = setTimeout(() => toastEl.classList.remove('on'), 1800);
  };
  const copyMail = async () => {
    try { await navigator.clipboard.writeText(S.email); toast('Email copied to clipboard'); }
    catch (e) { location.href = 'mailto:' + S.email; }
  };
  $$('.copy-mail').forEach((b) => b.addEventListener('click', copyMail));

  // platform filters
  const chips = $$('.chip'), cards = $$('.w-card');
  chips.forEach((c) => c.addEventListener('click', () => {
    const f = c.dataset.f;
    chips.forEach((x) => { const on = x === c; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
    let n = 0;
    cards.forEach((card) => {
      const show = f === 'all' || card.dataset.cats.split(' ').includes(f);
      card.classList.toggle('hide', !show);
      card.classList.remove('enter');
      if (show && !reduce) { void card.offsetWidth; card.style.setProperty('--n', n++); card.classList.add('enter'); }
    });
  }));

  // cursor-following pill on project covers
  $$('.w-media').forEach((m) => {
    const pill = $('.w-pill', m); if (!pill) return;
    m.addEventListener('pointermove', (e) => {
      const r = m.getBoundingClientRect();
      m.style.setProperty('--px', (e.clientX - r.left - pill.offsetWidth / 2) + 'px');
      m.style.setProperty('--py', (e.clientY - r.top - pill.offsetHeight / 2) + 'px');
    });
  });

  // command menu (Cmd/Ctrl + K)
  const rel = S.rel || '';
  const items = [
    ...S.projects.map((p) => ({ g: 'Projects', t: p.name, d: p.kind, icon: rel + 'assets/' + p.key + '/icon.png', go: rel + p.href })),
    { g: 'Pages', t: 'Work', d: 'All projects', ic: '◫', go: rel + 'index.html#work' },
    { g: 'Pages', t: 'About', d: 'Experience and education', ic: '☺', go: rel + 'about.html' },
    { g: 'Pages', t: 'Resume', d: 'Printable CV', ic: '≡', go: rel + 'resume.html' },
    { g: 'Actions', t: 'Copy email', d: S.email, ic: '@', run: copyMail },
    { g: 'Actions', t: 'Open LinkedIn', d: 'New tab', ic: 'in', run: () => window.open(S.linkedin, '_blank', 'noopener') },
  ];
  let kb, sel = 0, shown = [];
  const render = (q) => {
    const ul = $('ul', kb); q = (q || '').toLowerCase();
    shown = items.filter((i) => !q || (i.t + ' ' + (i.d || '')).toLowerCase().includes(q));
    sel = Math.min(sel, Math.max(0, shown.length - 1));
    let g = '', h = '';
    shown.forEach((i, k) => {
      if (i.g !== g) { g = i.g; h += `<li class="g">${g}</li>`; }
      h += `<li class="it${k === sel ? ' sel' : ''}" data-k="${k}">${i.icon ? `<img src="${i.icon}" alt="">` : `<span class="ic">${i.ic}</span>`}${i.t}<small>${i.d || ''}</small></li>`;
    });
    ul.innerHTML = h || '<li class="g">No results</li>';
  };
  const closeK = () => { if (!kb || kb.hidden) return; kb.classList.remove('on'); setTimeout(() => { kb.hidden = true; }, 180); };
  const run = (i) => { if (!i) return; closeK(); if (i.run) i.run(); else if (window.__go) window.__go(i.go); else location.href = i.go; };
  const openK = () => {
    if (!kb) {
      kb = document.createElement('div'); kb.className = 'kbar'; kb.hidden = true;
      kb.innerHTML = '<div class="kbar-box" role="dialog" aria-label="Quick menu"><input type="text" placeholder="Jump to a project, page or action…" aria-label="Search"><ul role="listbox"></ul><div class="kfoot"><span>↑↓ move</span><span>↵ open</span><span>esc close</span></div></div>';
      document.body.appendChild(kb);
      const inp = $('input', kb);
      inp.addEventListener('input', () => { sel = 0; render(inp.value); });
      inp.addEventListener('keydown', (e) => {
        if (!shown.length) return;
        if (e.key === 'ArrowDown') { e.preventDefault(); sel = (sel + 1) % shown.length; render(inp.value); }
        else if (e.key === 'ArrowUp') { e.preventDefault(); sel = (sel - 1 + shown.length) % shown.length; render(inp.value); }
        else if (e.key === 'Enter') { e.preventDefault(); run(shown[sel]); }
      });
      kb.addEventListener('click', (e) => { const li = e.target.closest('li.it'); if (li) run(shown[+li.dataset.k]); else if (e.target === kb) closeK(); });
      kb.addEventListener('pointermove', (e) => { const li = e.target.closest('li.it'); if (li && +li.dataset.k !== sel) { sel = +li.dataset.k; $$('li.it', kb).forEach((x) => x.classList.toggle('sel', x === li)); } });
    }
    sel = 0; const inp = $('input', kb); inp.value = ''; render('');
    kb.hidden = false; requestAnimationFrame(() => kb.classList.add('on')); inp.focus();
  };
  $$('.kbar-btn').forEach((b) => b.addEventListener('click', openK));
  addEventListener('keydown', (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); if (kb && !kb.hidden) closeK(); else openK(); }
    else if (e.key === 'Escape') closeK();
  });

  // case bar: current section, jump menu, reading progress
  const bar = $('.cbar');
  if (bar) {
    const secs = $$('.sec'), head = $('.cs-hero') || $('.cs-head');
    const cur = $('.cb-cur', bar), menu = $('.cb-menu', bar), btn = $('.cb-sec', bar), prog = $('.cb-prog', bar);
    secs.forEach((s, i) => {
      const lab = $('.sec-k i', s), num = $('.sec-k span', s);
      s.id = s.id || 'sec-' + (i + 1); s.style.scrollMarginTop = '5rem';
      const li = document.createElement('li');
      li.innerHTML = `<a href="#${s.id}"><span>${num ? num.textContent : ''}</span>${lab ? lab.textContent : ''}</a>`;
      menu.appendChild(li);
    });
    const links = $$('a', menu);
    const setMenu = (o) => { menu.hidden = !o; btn.setAttribute('aria-expanded', String(o)); };
    btn.addEventListener('click', (e) => { e.stopPropagation(); setMenu(menu.hidden); });
    document.addEventListener('click', (e) => { if (!bar.contains(e.target)) setMenu(false); });
    links.forEach((a) => a.addEventListener('click', () => setMenu(false)));
    let last = -2;
    const upd = () => {
      const y = scrollY, H = document.documentElement.scrollHeight - innerHeight;
      bar.classList.toggle('on', head ? head.getBoundingClientRect().bottom < 60 : y > 400);
      prog.style.setProperty('--p', Math.min(1, y / Math.max(1, H)));
      let idx = -1; secs.forEach((s, i) => { if (s.getBoundingClientRect().top < innerHeight * 0.35) idx = i; });
      if (idx !== last) {
        last = idx;
        const lab = idx < 0 ? null : $('.sec-k i', secs[idx]);
        cur.textContent = lab ? lab.textContent : 'Overview';
        cur.classList.remove('swap'); void cur.offsetWidth; cur.classList.add('swap');
        links.forEach((a, i) => a.classList.toggle('cur', i === idx));
      }
    };
    upd(); addEventListener('scroll', upd, { passive: true }); addEventListener('resize', upd);
  }

  // draggable photo strip (mouse); touch scrolls natively
  $$('.strip').forEach((st) => {
    let down = false, x0 = 0, s0 = 0;
    st.addEventListener('pointerdown', (e) => { if (e.pointerType !== 'mouse') return; down = true; x0 = e.clientX; s0 = st.scrollLeft; st.setPointerCapture(e.pointerId); st.classList.add('drag'); });
    st.addEventListener('pointermove', (e) => { if (down) st.scrollLeft = s0 - (e.clientX - x0); });
    const up = () => { down = false; st.classList.remove('drag'); };
    st.addEventListener('pointerup', up); st.addEventListener('pointercancel', up);
  });
})();

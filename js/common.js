/* Shared behaviour: viewport unit, scroll reveal, page transitions,
   hero parallax, dot-matrix name footer. */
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
  document.addEventListener('click', (e) => {
    const a = e.target.closest('a[href]');
    if (!a || a.target === '_blank' || e.metaKey || e.ctrlKey || e.shiftKey) return;
    const href = a.getAttribute('href');
    if (!href || href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('tel:') || /^https?:/.test(href)) return;
    e.preventDefault();
    if (reduce) { location.href = href; return; }
    veil.classList.add('on');
    setTimeout(() => { location.href = href; }, 320);
  });
  window.__go = (href) => { if (reduce) { location.href = href; return; } veil.classList.add('on'); setTimeout(() => { location.href = href; }, 320); };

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

  // dot-matrix name
  const cv = document.querySelector('.dotfoot canvas');
  if (cv) {
    const ctx = cv.getContext('2d');
    let pts = [], W = 0, H = 0, dpr = 1, mx = -9999, my = -9999, raf = 0;
    const text = cv.dataset.text || 'Lucia Guan';
    const build = () => {
      dpr = Math.min(2, devicePixelRatio || 1);
      W = cv.clientWidth; H = Math.round(W * 0.16);
      cv.style.height = H + 'px'; cv.width = W * dpr; cv.height = H * dpr;
      const off = document.createElement('canvas'); off.width = W; off.height = H;
      const o = off.getContext('2d');
      let fs = H * 1.05; o.font = `600 ${fs}px Inter, sans-serif`;
      const tw = o.measureText(text).width; fs = fs * Math.min(1, W / tw * 0.995); o.font = `600 ${fs}px Inter, sans-serif`;
      o.textBaseline = 'alphabetic'; o.fillStyle = '#fff';
      o.letterSpacing = '-0.04em';
      const w2 = o.measureText(text).width;
      o.fillText(text, (W - w2) / 2, H * 0.86);
      const data = o.getImageData(0, 0, W, H).data;
      const step = Math.max(4, Math.round(W / 260));
      pts = [];
      for (let y = step / 2; y < H; y += step) for (let x = step / 2; x < W; x += step) {
        const a = data[((y | 0) * W + (x | 0)) * 4 + 3];
        if (a > 40) pts.push({ x, y, a: a / 255, ox: x, oy: y });
      }
      cv._step = step;
      draw();
    };
    const draw = () => {
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
      const s = cv._step, R = s * 9;
      let moving = false;
      for (const p of pts) {
        const dx = p.ox - mx, dy = p.oy - my, d = Math.hypot(dx, dy);
        let tx = p.ox, ty = p.oy, r = s * 0.32, c = 0.42;
        if (d < R) { const f = 1 - d / R; tx += dx / (d || 1) * f * s * 1.6; ty += dy / (d || 1) * f * s * 1.6; r = s * (0.32 + f * 0.18); c = 0.42 + f * 0.58; }
        p.x += (tx - p.x) * 0.18; p.y += (ty - p.y) * 0.18;
        if (Math.abs(tx - p.x) > 0.05 || Math.abs(ty - p.y) > 0.05) moving = true;
        ctx.fillStyle = `rgba(255,255,255,${c * p.a})`;
        ctx.beginPath(); ctx.arc(p.x, p.y, r, 0, 6.283); ctx.fill();
      }
      if (moving || mx > -999) raf = requestAnimationFrame(draw); else raf = 0;
    };
    cv.addEventListener('pointermove', (e) => { const r = cv.getBoundingClientRect(); mx = e.clientX - r.left; my = e.clientY - r.top; if (!raf) raf = requestAnimationFrame(draw); });
    cv.addEventListener('pointerleave', () => { mx = my = -9999; if (!raf) raf = requestAnimationFrame(draw); });
    (document.fonts ? document.fonts.ready : Promise.resolve()).then(build);
    let t; addEventListener('resize', () => { clearTimeout(t); t = setTimeout(build, 150); });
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

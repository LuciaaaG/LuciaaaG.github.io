/* Home: caption, then a ring of project covers that spins in, zooms and lands
   as a vertical arc. After that one wheel step, key or swipe turns the arc by
   one project. Past the last project the page scrolls on normally. */
(function () {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const wrap = $('.deckwrap'), deck = $('.ring-deck');
  if (!deck) return;
  const items = $$('.ix li'), counts = $$('.ix-count b');
  const opening = $('.opening');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const mod = (a, n) => ((a % n) + n) % n;
  const ease = (t) => (t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
  const out = (t) => 1 - Math.pow(1 - t, 3);

  // each cover appears twice so the ring closes
  const N = items.length;
  $$('.rg', deck).forEach((c) => deck.appendChild(c.cloneNode(true)));
  const cells = $$('.rg', deck), M = cells.length, STEP = 2 * Math.PI / M;

  // a full opening on a fresh visit or reload; straight to the deck when coming
  // back from another page of the site
  const navType = (performance.getEntriesByType('navigation')[0] || {}).type;
  let internal = false;
  try { internal = !!document.referrer && new URL(document.referrer).origin === location.origin; } catch (e) {}
  const returning = navType === 'back_forward' || (navType !== 'reload' && internal);
  const skip = reduce || returning || !!location.hash;
  let active = 0;                 // project shown, 0..N-1
  if (returning) try { active = clamp(+sessionStorage.getItem('deck-card') || 0, 0, N - 1); } catch (e) {}
  let pos = active, target = active;   // position along the ring, in cards

  // ---- geometry ----------------------------------------------------------
  let W, H, cx, cy, w1, wn, w0, R0, R1, reach, h1;
  let AR = 1.7764;
  function measure() {
    W = wrap.clientWidth; H = wrap.clientHeight;
    const small = innerWidth <= 900, rem = parseFloat(getComputedStyle(document.documentElement).fontSize);
    const area = small ? H - 3.5 * rem : H;
    AR = innerWidth <= 560 ? 1.12 : 1.7764;   // taller cards on phones so the text fits
    cx = W / 2; cy = area / 2; reach = small ? 1.9 : 2.6;   // cards further along the arc fade out
    w1 = small ? Math.min(W * .82, area * .46 * AR) : Math.min(H * .48 * AR, W - 34 * rem);
    w1 = 2 * Math.round(w1 / 2); h1 = 2 * Math.round(w1 / AR / 2);
    wn = w1 * (small ? .58 : .5);
    R0 = Math.min(area * .38, W * .36); w0 = R0 * (AR < 1.5 ? .44 : .6);
    R1 = ((w1 + wn) / 2 / AR + (small ? 14 : 26)) / Math.sin(STEP);
    cells.forEach((c) => { c.style.width = w1 + 'px'; c.style.height = h1 + 'px'; });
  }
  // z: 0 = small ring in the middle, 1 = big arc with its right edge in the middle
  function draw(z, grow) {
    const R = R0 * Math.pow(R1 / R0, z), ox = cx - R * z, base = w0 * Math.pow(wn / w0, z), y0 = H / 2 + (cy - H / 2) * z;
    cells.forEach((c, i) => {
      const r = mod(i - pos + M / 2, M) - M / 2, th = r * STEP;   // the next project waits below
      const f = 1 - clamp(Math.abs(r)), front = f * f * (3 - 2 * f);
      const s = (base + (w1 - base) * front * z * z) / w1 * (grow ? grow[i] : 1);
      const x = ox + R * Math.cos(th) - w1 / 2, y = y0 + R * Math.sin(th) - h1 / 2, still = z === 1 && pos === target ? 0 : 2;
      c.style.transform = `translate3d(${x.toFixed(still)}px,${y.toFixed(still)}px,0) rotate(${(-2.5 * (1 - z)).toFixed(2)}deg) scale(${s.toFixed(4)})`;
      c.style.opacity = grow && !grow[i] ? 0 : Math.max(1 - z, clamp((reach - Math.abs(r)) / .4));
      c.style.zIndex = front > .5 ? 3 : 1;
      c.style.visibility = c.style.opacity < .01 ? 'hidden' : 'visible';
    });
  }

  // ---- state -------------------------------------------------------------
  function render() {
    items.forEach((li, i) => {
      const d = Math.abs(i - active), b = $('button', li);
      li.classList.toggle('on', d === 0); li.classList.toggle('near', d === 1);
      if (d === 0) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current');
    });
    counts.forEach((c) => { c.textContent = String(active + 1).padStart(2, '0'); });
    const k = mod(target, M);
    cells.forEach((c, i) => {
      c.classList.toggle('front', i === k);
      c.setAttribute('aria-hidden', i !== k); c.tabIndex = i === k ? 0 : -1;
    });
    try { sessionStorage.setItem('deck-card', active); } catch (e) {}
  }

  const DAMP = 5.6, HOLD = 850;   // lower DAMP = heavier; HOLD = ms before the next wheel step
  let vel = 0, phase = 'wait', raf = 0, last = 0, lock = 0;   // wait | intro | ready
  function tick(t) {
    const dt = Math.min(.05, (t - last) / 1000); last = t;
    // critically damped spring: gathers speed slowly, brakes long, never overshoots
    const x = pos - target, k = vel + DAMP * x, e = Math.exp(-DAMP * dt);
    pos = target + (x + k * dt) * e; vel = (vel - DAMP * k * dt) * e;
    if (Math.abs(target - pos) < .0008 && Math.abs(vel) < .01) { pos = target; vel = 0; }
    draw(1);
    raf = pos === target ? 0 : requestAnimationFrame(tick);
  }
  function turn(d) {
    if (phase !== 'ready' || !d) return;
    target += d; active = mod(target, N); lock = performance.now(); render();
    if (reduce) { pos = target; draw(1); return; }
    if (!raf) { last = performance.now(); raf = requestAnimationFrame(tick); }
  }
  const goTo = (i) => { let d = mod(i - active, N); if (d > N / 2) d -= N; turn(d); };
  function land() {
    phase = 'ready'; pos = target; draw(1); render(); lock = performance.now();
    wrap.classList.add('ready');
  }

  // ---- ring animation ----------------------------------------------------
  const T = { cards: 1000, zoom: 1550, end: 3000 };
  function intro() {
    if (phase !== 'wait') return;
    phase = 'intro';
    const start = target + 7, from = performance.now();
    // order of appearance: clockwise from the left
    const order = cells.map((_, i) => { const th = (i - start) * STEP; return mod(th - 200 * Math.PI / 180, 2 * Math.PI) / STEP; });
    const step = (now) => {
      const t = now - from;
      if (t >= T.end) { land(); return; }
      const z = ease(clamp((t - T.zoom) / (T.end - T.zoom)));
      pos = start - 3 * out(clamp(t / 2100)) - 4 * z;
      const grow = t < T.cards + 320 ? order.map((o) => out(clamp((t - o / M * T.cards) / 300))) : null;
      draw(z, grow);
      requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }

  measure(); render();
  if (skip) land();
  addEventListener('resize', () => { measure(); if (phase === 'ready') draw(1); });

  cells.forEach((c, i) => c.addEventListener('click', (e) => {
    const r = mod(i - target + M / 2, M) - M / 2;
    if (r !== 0) { e.preventDefault(); turn(r); }
  }));
  items.forEach((li, i) => $('button', li).addEventListener('click', () => goTo(i)));

  // ---- opening caption + scroll control ----------------------------------
  const navH = () => { const nv = $('.nav'); return nv ? nv.offsetHeight : 0; };
  const deckY = () => (opening ? wrap.offsetTop - navH() : 0);
  const atDeck = () => Math.abs(scrollY - deckY()) < 8;
  let gliding = 0, glideRaf = 0;
  function glide(to, dur = 1000) {
    cancelAnimationFrame(glideRaf);
    const from = scrollY, d = to - from;
    if (Math.abs(d) < 2) { gliding = 0; return; }
    if (reduce) { scrollTo({ top: to, behavior: 'instant' }); return; }
    const t0 = performance.now(); gliding = 1;
    const step = (t) => {
      const k = clamp((t - t0) / dur);
      scrollTo({ top: from + d * ease(k), behavior: 'instant' });
      if (k < 1) glideRaf = requestAnimationFrame(step);
      else { gliding = 0; lock = performance.now(); }
    };
    glideRaf = requestAnimationFrame(step);
  }

  if (opening) {
    let k = 0;   // split caption into words for a staggered reveal
    $$('.op-in p', opening).forEach((pEl) => {
      pEl.innerHTML = pEl.textContent.split(' ').map((w) => `<span class="w" style="--k:${k++}">${w}</span>`).join(' ');
    });
    requestAnimationFrame(() => opening.classList.add('show'));
    $('.op-hint', opening).addEventListener('click', () => glide(deckY()));
    if (!location.hash) {
      if (returning) { if (scrollY < 4) scrollTo({ top: deckY(), behavior: 'instant' }); }
      else {
        history.scrollRestoration = 'manual';
        scrollTo({ top: 0, behavior: 'instant' });
        addEventListener('pagehide', () => { history.scrollRestoration = 'auto'; });
        // the caption is fully in after about 2.2s; leave time to read it, then move on.
        // A stray touch or key only holds this back for a moment, it never cancels it.
        let seen = 0, input = -1e9;
        ['wheel', 'touchstart', 'touchmove', 'keydown'].forEach((n) => addEventListener(n, () => { input = performance.now(); }, { passive: true }));
        const auto = setInterval(() => {
          if (phase !== 'wait') { clearInterval(auto); return; }
          if (document.hidden) return;
          seen += 100;
          if (seen < 4600 || gliding || performance.now() - input < 1000) return;
          clearInterval(auto); glide(deckY(), 1400);
        }, 100);
      }
    }
  }
  // the ring starts as soon as most of the deck is on screen
  if (phase === 'wait') {
    const io = new IntersectionObserver((es) => {
      if (!es[0].isIntersecting) return;
      io.disconnect(); intro();
      if (!gliding && !atDeck()) glide(deckY(), 500);
    }, { threshold: .6 });
    io.observe(wrap);
  }

  let acc = 0, lastWheel = 0;
  addEventListener('wheel', (e) => {
    if (e.ctrlKey) return;
    if (gliding || phase === 'intro') { e.preventDefault(); return; }
    const now = performance.now();
    const dy = Math.abs(e.deltaY) >= Math.abs(e.deltaX) ? e.deltaY : e.deltaX;
    const y = scrollY, dY = deckY();
    // caption: any downward wheel glides to the deck
    if (opening && y < dY - 8) { if (dy > 0) { e.preventDefault(); glide(dY, 900); } return; }
    // coming back up from the content below: stop at the deck
    if (y > dY + 8) { if (dy < 0 && y + dy <= dY) { e.preventDefault(); glide(dY, 400); } return; }
    const gap = now - lastWheel; lastWheel = now;
    if (dy > 0 && active === N - 1 && now - lock > HOLD) return;   // last project: scroll on
    e.preventDefault();
    if (now - lock < HOLD) { acc = 0; return; }
    if (dy < 0 && active === 0) { if (opening && Math.abs(dy) > 4) glide(0, 900); return; }   // first: back to the caption
    if (gap > 200) acc = 0;
    acc += dy;
    if (Math.abs(acc) > 60) { turn(acc > 0 ? 1 : -1); acc = 0; }
  }, { passive: false });

  addEventListener('keydown', (e) => {
    if (e.target.closest('input, textarea') || e.metaKey || e.ctrlKey || e.altKey) return;
    const down = e.key === 'ArrowDown', up = e.key === 'ArrowUp';
    if (gliding || phase === 'intro') { if (down || up || e.key === ' ') e.preventDefault(); return; }
    if (opening && scrollY < deckY() - 8) { if (down || (e.key === ' ' && e.target === document.body)) { e.preventDefault(); glide(deckY(), 900); } return; }
    if (!atDeck()) return;
    if (e.key === 'ArrowRight' || (down && active < N - 1)) { e.preventDefault(); turn(1); }
    else if (e.key === 'ArrowLeft' || (up && active > 0)) { e.preventDefault(); turn(-1); }
    else if (up && opening) { e.preventDefault(); glide(0, 900); }
    else if (e.key === 'Enter' && e.target === document.body) window.__go(cells[active].getAttribute('href'));
  });

  // touch: swipe up or left for the next project; at both ends the page scrolls
  let tx = 0, ty = 0, mode = '';
  wrap.addEventListener('touchstart', (e) => { tx = e.touches[0].clientX; ty = e.touches[0].clientY; mode = ''; }, { passive: true });
  wrap.addEventListener('touchmove', (e) => {
    if (e.touches.length > 1) return;
    if (phase === 'intro' || gliding) { if (e.cancelable) e.preventDefault(); return; }
    const dx = e.touches[0].clientX - tx, dy = e.touches[0].clientY - ty;
    if (!mode) {
      if (Math.max(Math.abs(dx), Math.abs(dy)) < 6) return;
      const across = Math.abs(dx) > Math.abs(dy);
      const ends = dy < 0 ? active === N - 1 : active === 0;
      mode = across ? 'x' : !ends && Math.abs(scrollY - deckY()) < 60 ? 'y' : 'page';
    }
    if (mode !== 'page' && e.cancelable) e.preventDefault();
  }, { passive: false });
  wrap.addEventListener('touchend', (e) => {
    const dx = e.changedTouches[0].clientX - tx, dy = e.changedTouches[0].clientY - ty;
    const d = mode === 'x' ? dx : mode === 'y' ? dy : 0;
    if (Math.abs(d) > 36) { turn(d < 0 ? 1 : -1); if (!atDeck()) glide(deckY(), 350); }
  }, { passive: true });
})();

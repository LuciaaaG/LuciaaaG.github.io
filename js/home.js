/* Home: stacked card deck driven by wheel, keys and swipe, with a straight
   project index on the left and platform filters above it. Filters narrow
   both the index and the deck. Once the last card is reached, the page
   scrolls on normally to the rest of the home page. */
(function () {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const wraps = $$('.card-wrap');
  if (!wraps.length) return;
  const items = $$('.ix li');
  const dots = $$('.dots button');
  const chips = $$('.ix-f .chip');
  const count = $('.ix-count b'), total = $('.ix-count i');
  const deckwrap = $('.deckwrap');

  let vis = wraps.map((_, i) => i);   // card indices in the current filter
  let active = 0;                      // position inside vis
  try {
    const s = +sessionStorage.getItem('deck-card');
    if (s >= 0 && s < wraps.length) active = s;
  } catch (e) {}

  const STATES = {
    exit: { t: 'translateY(-6%) scale(1.035)', o: 0, z: 50, dim: 0 },
    0: { t: 'translateY(0) scale(1)', o: 1, z: 40, dim: 0 },
    1: { t: 'translateY(4.6%) scale(.88)', o: 1, z: 30, dim: .18 },
    2: { t: 'translateY(9.3%) scale(.78)', o: 1, z: 20, dim: .32 },
    back: { t: 'translateY(12%) scale(.7)', o: 0, z: 10, dim: .5 },
  };
  const m = () => vis.length;
  const relOf = (i) => { const p = vis.indexOf(i); return p < 0 ? -1 : (p - active + m()) % m(); };
  const stateFor = (r) => (r === 0 ? STATES[0] : r === 1 && m() > 1 ? STATES[1] : r === 2 && m() > 2 ? STATES[2] : STATES.back);
  function apply(el, st, instant) {
    if (instant) el.style.transition = 'none';
    el.style.transform = st.t; el.style.opacity = st.o; el.style.zIndex = st.z;
    $('.dim', el).style.opacity = st.dim;
    if (instant) { el.offsetHeight; el.style.transition = ''; }
  }

  function render() {
    const cur = vis[active];
    items.forEach((li, i) => {
      const p = vis.indexOf(i);
      li.hidden = p < 0;
      if (p >= 0) $('.ix-n', li).textContent = String(p + 1).padStart(2, '0');
      const d = p < 0 ? 99 : Math.abs(p - active);
      li.classList.toggle('on', d === 0);
      li.classList.toggle('near', d === 1);
      const b = $('button', li); if (d === 0) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current');
    });
    dots.forEach((d, i) => { d.hidden = !vis.includes(i); d.classList.toggle('on', i === cur); });
    if (count) count.textContent = String(active + 1).padStart(2, '0');
    if (total) total.textContent = String(m()).padStart(2, '0');
    wraps.forEach((el, i) => {
      const front = i === cur;
      el.classList.toggle('is-front', front);
      el.setAttribute('aria-hidden', front ? 'false' : 'true');
      el.style.pointerEvents = vis.includes(i) ? '' : 'none';
    });
    try { sessionStorage.setItem('deck-card', cur); } catch (e) {}
  }

  let animLock = 0;
  function go(to, dir) {
    const n = m(); if (n < 2) return;
    to = (to + n) % n; if (to === active) return;
    const prev = active;
    if (dir == null) dir = to > prev ? 1 : -1;
    if (dir > 0) {
      const steps = (to - prev + n) % n;
      vis.forEach((k, p) => {
        const r = (p - prev + n) % n;
        if (r < steps) {
          const el = wraps[k]; apply(el, STATES.exit);
          setTimeout(() => { const rr = relOf(k); if (rr < 0 || rr >= 3) apply(el, STATES.back, true); }, 720);
        }
      });
      active = to;
      vis.forEach((k) => { const r = relOf(k); if (r <= 2) apply(wraps[k], stateFor(r)); });
    } else {
      active = to;
      vis.forEach((k, p) => {
        const r = relOf(k), oldR = (p - prev + n) % n;
        if (oldR >= 3 && r === 0) apply(wraps[k], STATES.exit, true);
        else if (oldR >= 3 && r <= 2) apply(wraps[k], STATES.back, true);
        apply(wraps[k], stateFor(r));
      });
    }
    render();
    animLock = performance.now();
  }

  function layout(instant) {
    wraps.forEach((el, i) => { const r = relOf(i); apply(el, r < 0 ? STATES.back : stateFor(r), instant); });
    render();
  }

  // initial: active holds a card index from storage; convert to position
  active = Math.max(0, vis.indexOf(active));
  layout(true);

  // filters
  chips.forEach((c) => c.addEventListener('click', () => {
    const f = c.dataset.f;
    chips.forEach((x) => { const on = x === c; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
    const cur = vis[active];
    vis = wraps.map((_, i) => i).filter((i) => f === 'all' || wraps[i].dataset.cats.split(' ').includes(f));
    active = Math.max(0, vis.indexOf(cur));
    layout(false);
    animLock = performance.now();
  }));

  wraps.forEach((el, i) => $('.card', el).addEventListener('click', () => {
    const p = vis.indexOf(i); if (p < 0) return;
    if (p === active) window.__go(el.dataset.href); else go(p);
  }));
  items.forEach((li, i) => $('button', li).addEventListener('click', () => { const p = vis.indexOf(i); if (p >= 0) go(p); }));
  dots.forEach((d, i) => d.addEventListener('click', () => { const p = vis.indexOf(i); if (p >= 0) go(p); }));

  // the deck owns the wheel while the page sits at the top
  let acc = 0, lastWheel = 0;
  addEventListener('wheel', (e) => {
    if (scrollY > 2 || deckwrap.getBoundingClientRect().top < -2) return;
    if (document.querySelector('.kbar.on')) return;
    const now = performance.now();
    const dy = Math.abs(e.deltaY) >= Math.abs(e.deltaX) ? e.deltaY : e.deltaX;
    const gap = now - lastWheel; lastWheel = now;
    if (dy > 0 && active === m() - 1) return;   // last card: let the page scroll on
    if (dy < 0 && active === 0) return;
    e.preventDefault();
    if (now - animLock < 750) { acc = 0; return; }
    if (gap > 200) acc = 0;
    acc += dy;
    if (Math.abs(acc) > 38) { if (acc > 0) go(active + 1, 1); else go(active - 1, -1); acc = 0; }
  }, { passive: false });

  addEventListener('keydown', (e) => {
    if (e.target.closest('input, textarea') || document.querySelector('.kbar.on') || scrollY > 2) return;
    if (e.key === 'ArrowRight' || (e.key === 'ArrowDown' && active < m() - 1)) { e.preventDefault(); go(active + 1, 1); }
    else if (e.key === 'ArrowLeft' || (e.key === 'ArrowUp' && active > 0)) { e.preventDefault(); go(active - 1, -1); }
    else if (e.key === 'Enter' && e.target === document.body) window.__go(wraps[vis[active]].dataset.href);
  });

  let tx = 0, ty = 0;
  const deckEl = $('.deck');
  deckEl.addEventListener('touchstart', (e) => { tx = e.touches[0].clientX; ty = e.touches[0].clientY; }, { passive: true });
  deckEl.addEventListener('touchend', (e) => {
    const dx = e.changedTouches[0].clientX - tx, dy = e.changedTouches[0].clientY - ty;
    if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) go(active + (dx < 0 ? 1 : -1), dx < 0 ? 1 : -1);
  }, { passive: true });
})();

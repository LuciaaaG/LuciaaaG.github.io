/* Home: stacked card deck driven by wheel, keys and swipe, with a straight
   project index on the left. Once the last card is reached, the page
   scrolls on normally to the rest of the home page. */
(function () {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const wraps = $$('.card-wrap');
  const n = wraps.length;
  if (!n) return;
  const items = $$('.ix li');
  const dots = $$('.dots button');
  const count = $('.ix-count b');
  const deckwrap = $('.deckwrap');
  let active = 0;
  try { const s = +sessionStorage.getItem('deck-active'); if (s >= 0 && s < n) active = s; } catch (e) {}

  const STATES = {
    exit: { t: 'translateY(-6%) scale(1.035)', o: 0, z: 50, dim: 0 },
    0: { t: 'translateY(0) scale(1)', o: 1, z: 40, dim: 0 },
    1: { t: 'translateY(4.6%) scale(.88)', o: 1, z: 30, dim: .18 },
    2: { t: 'translateY(9.3%) scale(.78)', o: 1, z: 20, dim: .32 },
    back: { t: 'translateY(12%) scale(.7)', o: 0, z: 10, dim: .5 },
  };
  const relOf = (i) => (i - active + n) % n;
  const stateFor = (r) => (r === 0 ? STATES[0] : r === 1 ? STATES[1] : r === 2 ? STATES[2] : STATES.back);
  function apply(el, st, instant) {
    if (instant) el.style.transition = 'none';
    el.style.transform = st.t; el.style.opacity = st.o; el.style.zIndex = st.z;
    $('.dim', el).style.opacity = st.dim;
    if (instant) { el.offsetHeight; el.style.transition = ''; }
  }

  function renderIndex() {
    items.forEach((li, i) => {
      const d = Math.abs(i - active);
      li.classList.toggle('on', d === 0);
      li.classList.toggle('near', d === 1);
      const b = $('button', li); if (d === 0) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current');
    });
    dots.forEach((d, i) => d.classList.toggle('on', i === active));
    if (count) count.textContent = String(active + 1).padStart(2, '0');
  }

  let animLock = 0;
  function go(to, dir) {
    to = (to + n) % n; if (to === active) return;
    const prev = active;
    if (dir == null) dir = to > prev ? 1 : -1;
    if (dir > 0) {
      for (let k = 0; k < n; k++) {
        const r = (k - prev + n) % n, steps = (to - prev + n) % n;
        if (r < steps) {
          const el = wraps[k]; apply(el, STATES.exit);
          setTimeout(() => { if (relOf(k) >= 3) apply(el, STATES.back, true); }, 720);
        }
      }
      active = to;
      wraps.forEach((el, i) => { const r = relOf(i); if (r <= 2) apply(el, stateFor(r)); });
    } else {
      active = to;
      wraps.forEach((el, i) => {
        const r = relOf(i), oldR = (i - prev + n) % n;
        if (oldR >= 3 && r === 0) apply(el, STATES.exit, true);
        else if (oldR >= 3 && r <= 2) apply(el, STATES.back, true);
        apply(el, stateFor(r));
      });
    }
    wraps.forEach((el, i) => { el.classList.toggle('is-front', i === active); el.setAttribute('aria-hidden', i === active ? 'false' : 'true'); });
    renderIndex();
    try { sessionStorage.setItem('deck-active', active); } catch (e) {}
    animLock = performance.now();
  }

  wraps.forEach((el, i) => { apply(el, stateFor(relOf(i)), true); el.classList.toggle('is-front', i === active); });
  renderIndex();
  wraps.forEach((el, i) => $('.card', el).addEventListener('click', () => { if (i === active) window.__go(el.dataset.href); else go(i); }));
  items.forEach((li, i) => $('button', li).addEventListener('click', () => go(i)));
  dots.forEach((d, i) => d.addEventListener('click', () => go(i)));

  // the deck owns the wheel while the page sits at the top
  const atTop = () => deckwrap.getBoundingClientRect().top >= -2;
  let acc = 0, lastWheel = 0;
  addEventListener('wheel', (e) => {
    if (!atTop() || scrollY > 2) return;
    if (document.querySelector('.kbar.on')) return;
    const now = performance.now();
    const dy = Math.abs(e.deltaY) >= Math.abs(e.deltaX) ? e.deltaY : e.deltaX;
    const gap = now - lastWheel; lastWheel = now;
    if (dy > 0 && active === n - 1) return;   // last card: let the page scroll on
    if (dy < 0 && active === 0) return;
    e.preventDefault();
    if (now - animLock < 750) { acc = 0; return; }
    if (gap > 200) acc = 0;
    acc += dy;
    if (Math.abs(acc) > 38) { if (acc > 0) go(active + 1, 1); else go(active - 1, -1); acc = 0; }
  }, { passive: false });

  addEventListener('keydown', (e) => {
    if (e.target.closest('input, textarea') || document.querySelector('.kbar.on') || scrollY > 2) return;
    if (e.key === 'ArrowRight' || (e.key === 'ArrowDown' && active < n - 1)) { e.preventDefault(); go(active + 1, 1); }
    else if (e.key === 'ArrowLeft' || (e.key === 'ArrowUp' && active > 0)) { e.preventDefault(); go(active - 1, -1); }
    else if (e.key === 'Enter' && e.target === document.body) window.__go(wraps[active].dataset.href);
  });

  let tx = 0, ty = 0;
  const deckEl = $('.deck');
  deckEl.addEventListener('touchstart', (e) => { tx = e.touches[0].clientX; ty = e.touches[0].clientY; }, { passive: true });
  deckEl.addEventListener('touchend', (e) => {
    const dx = e.changedTouches[0].clientX - tx, dy = e.changedTouches[0].clientY - ty;
    if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) go(active + (dx < 0 ? 1 : -1), dx < 0 ? 1 : -1);
  }, { passive: true });
})();

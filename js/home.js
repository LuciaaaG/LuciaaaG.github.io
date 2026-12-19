/* Home: intro typewriter, card deck, curved index, sheet-lift scroll,
   terminal footer with a Breakout easter egg. */
(function () {
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

  /* ---------------------------------------------------------------- intro */
  const intro = $('.intro');
  function runIntro() {
    if (root.dataset.intro !== 'playing') return;
    const out = $('.intro-type'), caret = $('.intro .caret');
    const script = [
      ['type', 'Good design looks right.'], ['wait', 520],
      ['del', 'looks right.'.length], ['wait', 160],
      ['type', 'works for people.'], ['wait', 900],
    ];
    let txt = '';
    const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
    let skipped = false;
    const finish = () => {
      if (root.dataset.intro !== 'playing') return;
      intro.classList.add('is-leaving');
      root.dataset.intro = 'leaving';
      try { sessionStorage.setItem('intro-seen', '1'); } catch (e) {}
      setTimeout(() => { root.dataset.intro = 'seen'; }, 650);
    };
    const skip = () => { if (!skipped) { skipped = true; finish(); } };
    addEventListener('keydown', skip, { once: true });
    intro.addEventListener('click', skip, { once: true });
    (async () => {
      await sleep(450);
      for (const [op, v] of script) {
        if (skipped) return;
        if (op === 'type') { caret.classList.add('typing'); for (const ch of v) { if (skipped) return; txt += ch; out.textContent = txt; await sleep(38 + Math.random() * 48); } caret.classList.remove('typing'); }
        if (op === 'del') { caret.classList.add('typing'); for (let i = 0; i < v; i++) { if (skipped) return; txt = txt.slice(0, -1); out.textContent = txt; await sleep(28); } caret.classList.remove('typing'); }
        if (op === 'wait') await sleep(v);
      }
      finish();
    })();
  }

  /* ---------------------------------------------------------------- deck */
  const wraps = $$('.card-wrap');
  const n = wraps.length;
  const labs = $$('.dial .lab');
  const majors = $$('.dial .tick.major');
  const minors = $$('.dial .tick.minor');
  const dots = $$('.dots button');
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
  const signed = (i, ref) => { let d = i - ref; if (d > n / 2) d -= n; if (d < -n / 2) d += n; return d; };

  function renderDial(prev) {
    const at = (el, ang, base) => {
      el.style.transform = `translateX(-9rem) rotate(${ang}deg) translateX(${base})`;
    };
    labs.forEach((lab, i) => {
      const d = signed(i, active);
      const pd = prev == null ? d : signed(i, prev);
      const ang = d * 20;
      const jump = Math.abs(d - pd) > 1;
      if (jump) lab.style.transition = 'none';
      at(lab, ang, '9.75rem');
      lab.style.opacity = Math.abs(d) <= 1 ? 1 : 0;
      lab.style.pointerEvents = Math.abs(d) <= 1 ? 'auto' : 'none';
      const sc = d === 0 ? 1 : Math.abs(d) === 1 ? .86 : .79;
      $('span', lab).style.transform = `scale(${sc})`;
      lab.classList.toggle('is-active', d === 0);
      const btn = $('button', lab); if (d === 0) btn.setAttribute('aria-current', 'true'); else btn.removeAttribute('aria-current');
      const tk = majors[i];
      if (jump) tk.style.transition = 'none';
      at(tk, ang, '8.84375rem'); tk.style.opacity = Math.abs(d) <= 1 ? 1 : 0;
      const mk = minors[i]; // between i and i+1
      const md = d + 0.5; const mpd = pd + .5;
      if (jump || Math.abs(md - mpd) > 1) mk.style.transition = 'none';
      at(mk, md * 20, '8.84375rem'); mk.style.opacity = Math.abs(md) <= 1 ? 1 : 0;
      if (jump) { lab.offsetHeight; lab.style.transition = ''; tk.style.transition = ''; }
      mk.offsetHeight; mk.style.transition = '';
    });
    dots.forEach((d, i) => d.classList.toggle('on', i === active));
  }

  let animLock = 0;
  function go(to, dir) {
    to = (to + n) % n; if (to === active) return;
    const prev = active;
    if (dir == null) { const s = signed(to, prev); dir = s > 0 ? 1 : -1; }
    // forward: cards in front of target leave upwards; backward: target enters from above
    if (dir > 0) {
      for (let k = 0; k < n; k++) {
        const r = (k - prev + n) % n, steps = (to - prev + n) % n;
        if (r < steps) { // leaving
          const el = wraps[k]; apply(el, STATES.exit);
          setTimeout(() => { if (relOf(k) >= 3) apply(el, STATES.back, true); }, 720);
        }
      }
      active = to;
      wraps.forEach((el, i) => { const r = relOf(i); if (r <= 2) apply(el, stateFor(r)); });
    } else {
      active = to;
      wraps.forEach((el, i) => {
        const r = relOf(i);
        const oldR = (i - prev + n) % n;
        if (r === 0 || (r <= 2 && oldR >= 3)) {
          if (oldR >= 3 && r === 0) apply(el, STATES.exit, true);
          else if (oldR >= 3) apply(el, STATES.back, true);
        }
        apply(el, stateFor(r));
      });
    }
    wraps.forEach((el, i) => { el.classList.toggle('is-front', i === active); el.setAttribute('aria-hidden', i === active ? 'false' : 'true'); });
    renderDial(prev);
    try { sessionStorage.setItem('deck-active', active); } catch (e) {}
    animLock = performance.now();
  }
  function initDeck() {
    wraps.forEach((el, i) => { apply(el, stateFor(relOf(i)), true); el.classList.toggle('is-front', i === active); });
    renderDial(null);
    wraps.forEach((el, i) => {
      $('.card', el).addEventListener('click', () => {
        if (i === active) window.__go(el.dataset.href);
        else go(i);
      });
    });
    labs.forEach((lab, i) => $('button', lab).addEventListener('click', () => go(i)));
    dots.forEach((d, i) => d.addEventListener('click', () => go(i)));
  }

  /* --------------------------------------------- wheel / keys / swipe */
  const term = $('.term');
  let acc = 0, lastWheel = 0;
  addEventListener('wheel', (e) => {
    if (root.dataset.intro === 'playing') { e.preventDefault(); return; }
    if (term.classList.contains('playing')) return;
    if (scrollY > 2) return; // footer revealed: native scroll
    const now = performance.now();
    const dy = Math.abs(e.deltaY) >= Math.abs(e.deltaX) ? e.deltaY : e.deltaX;
    const gap = now - lastWheel; lastWheel = now;
    if (dy > 0 && active === n - 1) { return; } // let the page scroll to the footer
    e.preventDefault();
    if (now - animLock < 750) { acc = 0; return; }
    if (gap > 200) acc = 0;
    acc += dy;
    if (Math.abs(acc) > 38) {
      if (acc > 0) go(active + 1, 1);
      else if (active > 0) go(active - 1, -1);
      acc = 0;
    }
  }, { passive: false });

  addEventListener('keydown', (e) => {
    if (root.dataset.intro === 'playing') return;
    if (e.target.closest('input, textarea') || term.classList.contains('playing')) return;
    if (e.key === 'ArrowRight' || (e.key === 'ArrowDown' && scrollY < 2 && active < n - 1)) { e.preventDefault(); go(active + 1, 1); }
    else if (e.key === 'ArrowLeft' || (e.key === 'ArrowUp' && scrollY < 2 && active > 0)) { e.preventDefault(); go(active - 1, -1); }
    else if (e.key === 'Enter' && scrollY < 2) window.__go(wraps[active].dataset.href);
  });

  let tx = 0, ty = 0, tt = 0;
  const deckEl = $('.deck');
  deckEl.addEventListener('touchstart', (e) => { tx = e.touches[0].clientX; ty = e.touches[0].clientY; tt = Date.now(); }, { passive: true });
  deckEl.addEventListener('touchend', (e) => {
    const dx = e.changedTouches[0].clientX - tx, dy = e.changedTouches[0].clientY - ty;
    if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) go(active + (dx < 0 ? 1 : -1), dx < 0 ? 1 : -1);
  }, { passive: true });

  /* ------------------------------------------------- sheet lift on scroll */
  const sheet = $('.sheet');
  function lift() {
    const fh = term.offsetHeight, vh = innerHeight;
    const p = Math.min(1, Math.max(0, scrollY / fh));
    const s = 1 - 0.0554 * p;
    const T = p * (fh + 18) - vh * (1 - s);
    sheet.style.transform = p ? `translateY(${-T}px) scale(${s})` : '';
    const r = (p * 57.14).toFixed(2) + 'px';
    sheet.style.borderRadius = p ? `0 0 ${r} ${r}` : '';
  }
  addEventListener('scroll', lift, { passive: true }); addEventListener('resize', lift);

  /* ------------------------------------------------------------ terminal */
  const input = $('.term-box input'), outEl = $('.term-out'), status = $('.term-status b');
  const P = window.SITE || {};
  const hist = []; let hi = 0;
  const print = (html, cls) => { const d = document.createElement('div'); if (cls) d.className = cls; d.innerHTML = html; outEl.appendChild(d); while (outEl.children.length > 14) outEl.firstChild.remove(); };
  const esc = (s) => s.replace(/[&<>]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
  const projects = P.projects || [];
  const cmds = {
    help: () => print('commands  <span class="u">work</span> · <span class="u">open &lt;project&gt;</span> · <span class="u">about</span> · <span class="u">contact</span> · <span class="u">resume</span> · <span class="u">breakout</span> · <span class="u">clear</span>'),
    work: () => projects.forEach((p, i) => print(`${String(i + 1).padStart(2, '0')}  <a href="${p.href}">${p.name}</a>${' '.repeat(Math.max(1, 10 - p.name.length))}${esc(p.kind)}`)),
    ls: () => cmds.work(),
    about: () => print(esc(P.bio || '')),
    whoami: () => cmds.about(),
    contact: () => print(`mail      <a href="mailto:${P.email}">${P.email}</a>\nlinkedin  <a href="${P.linkedin}" target="_blank" rel="noopener">${P.linkedin.replace(/^https?:\/\/(www\.)?/, '')}</a>`),
    mail: () => { location.href = 'mailto:' + P.email; },
    resume: () => { window.__go('resume.html'); },
    cv: () => cmds.resume(),
    clear: () => { outEl.innerHTML = ''; },
    date: () => print(new Date().toString()),
    sudo: () => print('permission denied — but very open to a summer 2027 internship.'),
    revolut: () => print('hello, Revolut 👋  type <span class="u">work</span> to see what I would bring.'),
    breakout: () => startGame(),
  };
  input.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowUp') { if (hi > 0) { hi--; input.value = hist[hi] || ''; } e.preventDefault(); return; }
    if (e.key === 'ArrowDown') { if (hi < hist.length) { hi++; input.value = hist[hi] || ''; } e.preventDefault(); return; }
    if (e.key !== 'Enter') return;
    let v = input.value.trim(); if (!v) v = 'breakout';
    hist.push(v); hi = hist.length; input.value = '';
    print(`<span class="u">→ ${esc(v)}</span>`);
    const [c, ...rest] = v.toLowerCase().replace(/^run\s+/, '').split(/\s+/);
    const proj = projects.find((p) => p.key === c || p.key === (rest[0] || '') && c === 'open');
    if (cmds[c]) cmds[c](rest.join(' '));
    else if (proj) { print('opening ' + proj.name + '…'); setTimeout(() => window.__go(proj.href), 300); }
    else if (c === 'echo') print(esc(rest.join(' ')));
    else print(`command not found: ${esc(c)} — try <span class="u">help</span>`);
  });
  $('.term').addEventListener('click', (e) => { if (!e.target.closest('a') && !term.classList.contains('playing')) input.focus({ preventScroll: true }); });

  /* ------------------------------------------------------------ breakout */
  const cv = $('.term canvas'); const g = cv.getContext('2d');
  let game = null;
  function startGame() {
    if (game) return;
    term.classList.add('playing'); input.blur();
    scrollTo({ top: document.documentElement.scrollHeight, behavior: reduce ? 'auto' : 'smooth' });
    const dpr = Math.min(2, devicePixelRatio || 1);
    const W = cv.clientWidth || term.clientWidth - 80; const H = Math.max(140, document.querySelector('.term-in').clientHeight - 175);
    cv.style.height = H + 'px'; cv.width = W * dpr; cv.height = H * dpr; g.setTransform(dpr, 0, 0, dpr, 0, 0);
    const cols = Math.max(8, Math.min(16, Math.floor(W / 70))), rows = 5, gap = 6, top = 26;
    const bw = (W - 40 - gap * (cols - 1)) / cols, bh = 12;
    const bricks = [];
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) bricks.push({ x: 20 + c * (bw + gap), y: top + r * (bh + gap), alive: true, r });
    game = { W, H, bricks, px: W / 2, pw: Math.max(70, W / 10), ball: { x: W / 2, y: H - 40, vx: 0, vy: 0, stuck: true }, score: 0, lives: 3, keys: {} };
    status.textContent = 'Breakout — move with ← → or mouse · space to launch · esc to quit';
    loop();
  }
  function endGame(msg) {
    if (!game) return;
    cancelAnimationFrame(game.raf); game = null;
    term.classList.remove('playing'); status.textContent = 'Ready';
    if (msg) print(msg);
  }
  function loop() {
    const G = game; if (!G) return;
    const { W, H } = G, b = G.ball, sp = Math.max(4.2, W / 230);
    if (G.keys.ArrowLeft) G.px -= 9; if (G.keys.ArrowRight) G.px += 9;
    G.px = Math.max(G.pw / 2, Math.min(W - G.pw / 2, G.px));
    if (b.stuck) { b.x = G.px; b.y = H - 26; }
    else {
      b.x += b.vx; b.y += b.vy;
      if (b.x < 5 || b.x > W - 5) { b.vx *= -1; b.x = Math.max(5, Math.min(W - 5, b.x)); }
      if (b.y < 5) { b.vy = Math.abs(b.vy); }
      if (b.y > H - 22 && b.y < H - 12 && Math.abs(b.x - G.px) < G.pw / 2 + 4 && b.vy > 0) {
        const k = (b.x - G.px) / (G.pw / 2); const ang = k * 1.05;
        b.vx = sp * Math.sin(ang); b.vy = -sp * Math.cos(ang);
      }
      for (const br of G.bricks) {
        if (!br.alive) continue;
        if (b.x > br.x - 4 && b.x < br.x + bw4(G) + 4 && b.y > br.y - 4 && b.y < br.y + 16) { br.alive = false; b.vy *= -1; G.score += 10; break; }
      }
      if (b.y > H + 10) { G.lives--; b.stuck = true; if (G.lives <= 0) return endGame(`game over · score ${G.score}`); }
      if (G.bricks.every((x) => !x.alive)) return endGame(`cleared · score ${G.score} — nice. now let's build something together.`);
    }
    // draw
    g.clearRect(0, 0, W, H);
    g.font = '11px JBM, monospace'; g.fillStyle = '#6b6b6b';
    g.fillText(`score ${String(G.score).padStart(4, '0')}`, 20, 16); g.fillText('♥'.repeat(G.lives), W - 50, 16);
    for (const br of G.bricks) if (br.alive) { g.fillStyle = ['#ffffff', '#d9d9d9', '#b3b3b3', '#8c8c8c', '#666'][br.r]; rr(br.x, br.y, bw4(G), 12, 3); }
    g.fillStyle = '#fff'; rr(G.px - G.pw / 2, H - 14, G.pw, 5, 3);
    g.beginPath(); g.arc(b.x, b.y, 4.5, 0, 6.283); g.fill();
    G.raf = requestAnimationFrame(loop);
  }
  function bw4(G) { const cols = Math.max(8, Math.min(16, Math.floor(G.W / 70))); return (G.W - 40 - 6 * (cols - 1)) / cols; }
  function rr(x, y, w, h, r) { g.beginPath(); g.roundRect ? g.roundRect(x, y, w, h, r) : g.rect(x, y, w, h); g.fill(); }
  addEventListener('keydown', (e) => {
    if (!game) return;
    if (e.key === 'Escape') { endGame('quit'); return; }
    if (e.key === ' ' && game.ball.stuck) { e.preventDefault(); const sp = Math.max(4.2, game.W / 230); game.ball.stuck = false; game.ball.vx = sp * .45; game.ball.vy = -sp; }
    if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { game.keys[e.key] = true; e.preventDefault(); }
  });
  addEventListener('keyup', (e) => { if (game) game.keys[e.key] = false; });
  cv.addEventListener('pointermove', (e) => { if (game) { const r = cv.getBoundingClientRect(); game.px = e.clientX - r.left; } });
  cv.addEventListener('click', () => { if (game && game.ball.stuck) { const sp = Math.max(4.2, game.W / 230); game.ball.stuck = false; game.ball.vx = sp * .45; game.ball.vy = -sp; } });

  /* ---------------------------------------------------------------- boot */
  initDeck(); lift();
  print('type <span class="u">help</span> for commands, or press enter to play.');
  if (root.dataset.intro === 'playing') runIntro();
})();

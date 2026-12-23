/* Flowy prototype player: real screens, the Figma prototype's own hotspots, UI-style transitions.
   .demo  = scripted walkthrough that plays in view; .play = free clicking. */
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const SIZE = { s: [402, 874], w: [114, 140] };
  // overlays are separate transparent layers, so the page they open over stays there and blurs
  // [kind, page underneath by default, blur of that page (cqw), needs the add-task sheet, centre x, centre y]
  const OV = {
    s6: ['sheet', 's2', .8], s7: ['sheet', 's2', .8], s29: ['sheet', 's28', .8], s30: ['sheet', 's28', .8],
    s16: ['dlg', 's2', 1.2, 1, 201, 395], s17: ['dlg', 's2', 1.2, 1, 199, 400], s18: ['dlg', 's2', 1.2, 1, 199, 470],
    s9: ['dlg', 's1', .8, 0, 201, 392], s11: ['dlg', 's10', 1.3, 0, 201, 430], s19: ['dlg', 's10', 1.3, 0, 201, 430], s25: ['dlg', 's10', 1.3, 0, 201, 430],
    s12: ['dlg', 's10', 1.3, 0, 201, 437], s13: ['dlg', 's10', 1.3, 0, 211, 413], s20: ['dlg', 's10', 2.4, 0, 201, 420]
  };
  const SHEET_PAGES = ['s2', 's5', 's27', 's28'];
  // small idle loops: Flowy breathing, voice bars
  const LIVE = {
    s27: [['breathe', 78, 208, 250, 206]], s28: [['breathe', 78, 208, 250, 206], ['wave', 162, 462, 78, 30]], s30: [['wave', 162, 707, 78, 30]],
    s32b: [['breathe', 90, 280, 228, 184]], s33: [['breathe', 90, 280, 228, 184]], s23: [['breathe', 104, 122, 184, 148]],
    w3: [['breathe', 22, 26, 70, 55], ['wave', 40, 85, 34, 12]], w12: [['breathe', 28, 22, 58, 41]], w14: [['breathe', 21, 26, 70, 50]], w15: [['breathe', 30, 16, 53, 49]]
  };
  const TABS = { '1': 1, '2': 1, '3': 1 };
  const nav = (c, h, p) => [['Calendar', 60, 774, 58, 58, c], ['Today', 170, 774, 58, 58, h], ['Profile', 278, 774, 58, 58, p]];
  const cloud = ['Flowy', 310, 682, 69, 69, 's27'], me = ['Account', 279, 61, 93, 41, 's4'], back = (t) => ['Back', 14, 60, 52, 52, t];
  const HOT = {
    s1: [me, ['Start Prepare the essay', 29, 195, 166, 260, 's9'], ['Start suggested task', 209, 376, 167, 121, 's9'], ...nav('s2', 's1', 's3'), cloud],
    s2: [['Add task', 262, 61, 110, 44, 's6'], ...nav('s2', 's1', 's3'), cloud],
    s3: [me, ['Task jar', 62, 184, 269, 286, 's14'], ['Stress history', 25, 509, 353, 64, 's23'], ...nav('s2', 's1', 's3'), cloud],
    s4: [back('s2'), ['Flowy', 299, 682, 69, 69, 's27']],
    s5: [['Add task', 235, 61, 144, 61, 's6'], ['Voice', 273, 700, 90, 44, 's28'], ...nav('s2', 's1', 's3')],
    s27: [['Add task', 235, 61, 144, 61, 's6'], ['Voice', 273, 700, 90, 44, 's28'], ['Chat', 35, 693, 236, 59, 's5'], ['How should I start?', 136, 587, 164, 35, 's5'], ...nav('s2', 's1', 's3')],
    s28: [['Keep talking', 78, 205, 250, 290, 's29'], ['Voice', 273, 700, 90, 44, 's29'], ...nav('s2', 's1', 's3')],
    s29: [['Speak', 26, 791, 114, 41, 's30'], ['Close', 346, 242, 38, 38, 'base'], ['Done', 264, 791, 114, 41, 's2']],
    s30: [['Speak', 26, 791, 114, 41, 's29'], ['Close', 346, 242, 38, 38, 'base'], ['Done', 264, 791, 114, 41, 's2']],
    s6: [['Task breakdown', 118, 547, 166, 41, 's16'], ['Close', 346, 242, 38, 38, 'base'], ['Speak', 26, 791, 114, 41, 's30'], ['Done', 264, 791, 114, 41, 's2']],
    s16: [['Basic break', 79, 312, 244, 58, 's17'], ['Normal break', 79, 380, 244, 58, 's18']],
    s17: [['Change level', 22, 238, 354, 58, 's18'], ['Go back', 29, 525, 126, 41, 's16'], ['Save', 243, 525, 126, 41, 's7']],
    s18: [['Change level', 22, 238, 354, 58, 's17'], ['Go back', 29, 664, 126, 41, 's16'], ['Save', 243, 664, 126, 41, 's7']],
    s7: [['Done', 264, 791, 114, 41, 's1'], ['Close', 346, 242, 38, 38, 'base']],
    s9: [['Start', 128, 644, 146, 54, 's25']],
    s25: [['No', 95, 438, 87, 41, 's10'], ['Yes', 221, 438, 87, 41, 's10']],
    s10: [['Choose step', 130, 130, 160, 34, 's19'], ['Done', 139, 716, 106, 50, 's13'], back('s11')],
    s11: [['No', 95, 438, 87, 41, 's1'], ['Yes', 221, 438, 87, 41, 's20']],
    s19: [['No', 95, 438, 87, 41, 's10'], ['Yes', 221, 438, 87, 41, 's12']],
    s12: [['Next step', 69, 202, 264, 471, 's10']],
    s13: [['Home', 105, 527, 87, 41, 's2'], ['See it', 231, 527, 87, 41, 's14']],
    s20: [['Resume', 38, 764, 114, 41, 's25'], ['Home', 252, 764, 114, 41, 's21']],
    s21: [['Resume', 38, 764, 114, 41, 's10'], ['Home', 252, 764, 114, 41, 's1']],
    s14: [back('s3'), me, ['My favourites', 40, 110, 160, 38, 's15'], ...nav('s2', 's1', 's3')],
    s15: [back('s14'), me, ...nav('s2', 's1', 's3')],
    s23: [back('s3'), me, cloud, ...nav('s2', 's1', 's3'), ['Weekly report', 35, 375, 333, 82, 's24']],
    s24: [back('s23'), me, cloud, ...nav('s2', 's1', 's3')],
    s32b: [['Continue', 60, 260, 282, 300, 's33']], s33: [['Continue', 60, 260, 282, 300, 's2']],
    w1: [['Add', 11, 72, 91, 22, 'w2'], ['Focus', 11, 97, 91, 20, 'w7']],
    w2: [['Speak', 30, 48, 54, 54, 'w3'], ['Back', 6, 8, 25, 24, 'w1']], w3: [['Listening', 0, 30, 114, 110, 'w4'], ['Back', 6, 8, 25, 24, 'w2']],
    w4: [['Continue', 0, 16, 114, 121, 'w5']], w5: [['Confirm', 6, 76, 102, 19, 'w6']], w6: [['Continue', 0, 0, 114, 140, 'w7']],
    w7: [['Prepare Essay', 12, 60, 92, 30, 'w8']], w8: [['Start focus', 19, 87, 75, 23, 'w9'], ['Back', 6, 8, 25, 24, 'w7']],
    w9: [['Check in', 14, 24, 88, 98, 'w10'], ['Back', 6, 8, 25, 24, 'w8']], w10: [['Stressed', 11, 96, 92, 22, 'w11']],
    w11: [['Continue', 13, 96, 41, 21, 'w12'], ['Yes', 60, 96, 41, 21, 'w12'], ['Back', 6, 8, 25, 24, 'w10']],
    w12: [['Next step', 26, 96, 64, 22, 'w13'], ['Back', 6, 8, 25, 24, 'w7']], w13: [['Continue', 17, 94, 54, 21, 'w14'], ['Back', 6, 8, 25, 24, 'w7']],
    w14: [['Continue', 0, 0, 114, 140, 'w15']], w15: [['Continue', 0, 0, 114, 140, 'w7']]
  };
  const DEEP = { s23: 1, s24: 1, s14: 1, s15: 1, s4: 1, s10: 1, s27: 1 };
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));

  const EASE = 'cubic-bezier(.22,.8,.24,1)', BACK = 'cubic-bezier(.2,1.2,.35,1)';

  class Device {
    constructor(el, base) {
      this.el = el; this.base = base; this.k = el.classList.contains('watch') ? 'w' : 's'; this.size = SIZE[this.k];
      this.view = el.querySelector('.scr'); this.q = Promise.resolve();
      const add = (cls) => { const n = document.createElement('div'); n.className = cls; this.view.appendChild(n); return n; };
      this.veil = add('dim'); this.sheetBox = add('ov sheet'); this.veil2 = add('dim v2'); this.dlgBox = add('ov dlg');
      if (this.k === 's') { const st = add('sbar'); st.appendChild(this.image('o-status')); }
      this.dot = document.createElement('i'); this.dot.className = 'tap'; this.view.appendChild(this.dot);
      this.lay = this.view.querySelector('.lay'); this.id = el.dataset.start; this.st = this.resolve(this.id);
      const first = this.lay.querySelector('img'); first.alt = first.alt || '';
      if (OV[this.id]) { first.src = this.src(this.st.base); if (this.st.dlg) this.dlgBox.appendChild(this.image(this.file(this.id, this.st))); this.depth(this.st); } else this.live(this.lay, this.id);
      this.view.dataset.id = this.id;
    }
    src(id) { return this.base + id + '.webp'; }
    // what is on screen for a given step: page + optional sheet + optional dialog
    resolve(id) {
      const o = OV[id], now = this.st || {}; if (!o) return { base: id };
      const onSheet = o[0] === 'sheet' || o[3], base = onSheet && SHEET_PAGES.includes(now.base) ? now.base : o[1];
      return { base, sheet: o[0] === 'sheet' ? id : o[3] ? (now.sheet || 's6') : '', dlg: o[0] === 'dlg' ? id : '', blur: o[2] };
    }
    file(id, st) { // the glass sheets carry a hint of the page behind them, so there is one per background
      const cloud = st.base !== 's2', v = id === 's6' || id === 's7' ? (cloud ? 'c' : '') : id === 's29' || id === 's30' ? (cloud ? '' : 's') : '';
      return 'o-' + id + v;
    }
    files(id) { const st = this.resolve(id); return [st.base, st.sheet && this.file(st.sheet, st), st.dlg && this.file(st.dlg, st)].filter(Boolean); }
    preload(ids) { ids.forEach((i) => (i === 'base' ? [] : this.files(i)).forEach((f) => { const m = new Image(); m.src = this.src(f); })); }
    pct(x, y, w, h) { const [W, H] = this.size; return [x / W * 100, y / H * 100, w / W * 100, h / H * 100]; }
    clip(n, r) { const [x, y, w, h] = this.pct(...r); n.style.clipPath = `inset(${y}% ${100 - x - w}% ${100 - y - h}% ${x}%)`; n.style.transformOrigin = `${x + w / 2}% ${y + h / 2}%`; }
    image(id, cls) { const m = new Image(); m.src = this.src(id); m.alt = ''; m.draggable = false; if (cls) m.className = cls; return m; }
    live(box, id, file) { if (reduce) return; (LIVE[id] || []).forEach(([a, ...r]) => { const m = this.image(file || id, 'live ' + a); this.clip(m, r); box.appendChild(m); }); }
    depth(st) { // blur follows the overlay in and out (CSS transitions)
      const b = st.blur || 0; this.lay.style.filter = b ? `blur(${b}cqw)` : 'blur(0)';
      this.veil.style.opacity = b ? 1 : 0; this.sheetBox.style.filter = st.sheet && st.dlg ? 'blur(.7cqw)' : 'blur(0)'; this.veil2.style.opacity = st.sheet && st.dlg ? 1 : 0;
    }
    go(id, kind) { this.q = this.q.then(() => this.move(id, kind)).catch(() => {}); return this.q; }
    async move(id, kind) {
      if (id === this.id) return;
      const was = this.st, st = this.resolve(id), prev = this.id, ms = (n) => (reduce ? 1 : n), jobs = [], ends = [];
      const mk = (f) => { const m = this.image(f); return m; };
      const page = st.base !== was.base && mk(st.base), sheet = st.sheet && (st.sheet !== was.sheet || page) && mk(this.file(st.sheet, st)), dlg = st.dlg && st.dlg !== was.dlg && mk(this.file(st.dlg, st));
      await Promise.all([page, sheet, dlg].filter(Boolean).map((m) => m.decode().catch(() => {})));
      this.id = id; this.st = st; this.view.dataset.id = id;
      const play = (n, f, o) => { const a = n.animate(f, { fill: 'both', easing: EASE, ...o, duration: ms(o.duration) }); ends.push(a); jobs.push(a.finished.catch(() => {})); return a; };
      if (page) {
        const old = this.lay, lay = document.createElement('div'); lay.className = 'lay'; lay.appendChild(page); this.live(lay, st.base);
        const back = kind === 'back', plain = !st.blur && !was.blur, push = plain && !back && DEEP[id] && !(TABS[prev.slice(1)] && TABS[id.slice(1)]);
        if (st.blur) lay.style.filter = `blur(${st.blur}cqw)`;
        this.view.insertBefore(lay, back && plain ? old : this.veil); this.lay = lay;
        if (back && plain) {
          play(lay, [{ transform: 'translateX(-24%)', filter: 'brightness(.5)' }, { transform: 'none', filter: 'brightness(1)' }], { duration: 460 });
          play(old, [{ transform: 'none' }, { transform: 'translateX(100%)' }], { duration: 460 });
        } else if (push) {
          play(old, [{ transform: 'none', filter: 'brightness(1)' }, { transform: 'translateX(-24%)', filter: 'brightness(.5)' }], { duration: 460 });
          play(lay, [{ transform: 'translateX(100%)' }, { transform: 'none' }], { duration: 460 });
        } else play(lay, [{ opacity: 0 }, { opacity: 1 }], { duration: 340, easing: 'ease-out' });
        Promise.all(jobs).then(() => { old.remove(); });
      }
      const swap = (box, img, name, isSheet) => {
        const olds = [...box.children], had = olds.length > 0;
        if (img) {
          const w = document.createElement('div'); w.className = 'piece'; w.appendChild(img); this.live(w, name, this.file(name, st)); box.appendChild(w);
          if (isSheet) play(w, had ? [{ opacity: 0 }, { opacity: 1 }] : [{ transform: 'translateY(74%)' }, { transform: 'none' }], { duration: had ? 260 : 560 });
          else { w.style.transformOrigin = this.pct(OV[name][4], OV[name][5], 0, 0).slice(0, 2).join('% ') + '%'; play(w, [{ opacity: 0, transform: `scale(${had ? .97 : .88})` }, { opacity: 1, transform: 'none' }], { duration: had ? 300 : 440, easing: had ? EASE : BACK }); }
        }
        if (img || !name) olds.forEach((o) => play(o, isSheet && !img ? [{ transform: 'none' }, { transform: 'translateY(74%)' }] : [{ opacity: 1, transform: 'none' }, { opacity: 0, transform: isSheet ? 'none' : 'scale(.96)' }],
          { duration: isSheet ? (img ? 300 : 420) : 220, delay: isSheet && img ? 120 : 0 }).finished.then(() => o.remove()).catch(() => {}));
      };
      swap(this.sheetBox, sheet, st.sheet, true); swap(this.dlgBox, dlg, st.dlg, false);
      this.depth(st);
      await Promise.all(jobs);
      ends.forEach((x) => { if (x.effect.target.isConnected) x.cancel(); });
    }
    async tap(x, y) {
      const [px, py] = this.pct(x, y, 0, 0); this.dot.style.left = px + '%'; this.dot.style.top = py + '%';
      await this.dot.animate([{ opacity: 0, transform: 'translate(-50%,-50%) scale(1.7)' }, { opacity: 1, transform: 'translate(-50%,-50%) scale(1)', offset: .5 }, { opacity: 1, transform: 'translate(-50%,-50%) scale(.72)', offset: .75 }, { opacity: 0, transform: 'translate(-50%,-50%) scale(1.25)' }], { duration: 680, easing: 'ease-out' }).finished.catch(() => {});
    }
  }

  // ---- scripted walkthroughs
  document.querySelectorAll('.demo[data-seq]').forEach((box) => {
    const base = box.dataset.base, seq = JSON.parse(box.dataset.seq), steps = [...box.querySelectorAll('.steps li')];
    const dev = {}; box.querySelectorAll('.dev').forEach((d) => { const v = new Device(d, base); dev[v.k] = v; });
    let on = false, run = 0, loaded = false;
    const mark = (k) => steps.forEach((s, i) => s.classList.toggle('on', i === k));
    const play = async (from) => {
      const me2 = ++run, dead = () => me2 !== run || !on;
      for (let i = from; ; i = (i + 1) % seq.length) {
        const [id, st, hold, tap] = seq[i], d = dev[id[0]];
        mark(st);
        if (d.id !== id) await d.go(id, seq[i][4]);
        if (dead()) return;
        await wait(hold); if (dead()) return;
        if (tap) { await d.tap(...tap); if (dead()) return; }
      }
    };
    mark(0);
    steps.forEach((s, k) => s.querySelector('button').addEventListener('click', async () => {
      const i = seq.findIndex((q) => q[1] === k); if (i < 0) return;
      if (reduce) { run++; mark(k); dev[seq[i][0][0]].go(seq[i][0]); return; }
      on = true; play(i);
    }));
    new IntersectionObserver(([e]) => {
      if (e.isIntersecting && !loaded) { loaded = true; Object.values(dev).forEach((d) => d.preload([...new Set(seq.map((q) => q[0]).filter((x) => x[0] === d.k))])); }
      const now = e.intersectionRatio > .35;
      if (now === on) return; on = now; if (on && !reduce) play(0); else run++;
    }, { threshold: [0, .35, .5] }).observe(box);
  });

  // ---- free play
  document.querySelectorAll('.play').forEach((box) => {
    const base = box.dataset.base;
    box.querySelectorAll('.dev').forEach((el) => {
      const d = new Device(el, base), layer = document.createElement('div'); layer.className = 'hots'; d.view.appendChild(layer);
      const draw = () => {
        layer.textContent = '';
        const hs = HOT[d.id] || []; d.preload([...new Set(hs.map((h) => h[5]))]);
        hs.forEach(([label, x, y, w, h, to]) => {
          const b = document.createElement('button'), r = d.pct(x, y, w, h); b.type = 'button'; b.setAttribute('aria-label', label);
          b.style.cssText = `left:${r[0]}%;top:${r[1]}%;width:${r[2]}%;height:${r[3]}%`;
          b.addEventListener('click', async (e) => { e.stopPropagation(); await open(to, label === 'Back' ? 'back' : ''); });
          layer.appendChild(b);
        });
      };
      let busy = false;
      const open = async (to, kind) => { if (to === 'base') to = d.st.base; if (busy || to === d.id) return; busy = true; const kb = layer.contains(document.activeElement) && document.activeElement.matches(':focus-visible'); layer.textContent = ''; try { await d.go(to, kind); } finally { busy = false; draw(); if (kb && layer.firstChild) layer.firstChild.focus(); } };
      const hint = () => { layer.classList.remove('hint'); void layer.offsetWidth; layer.classList.add('hint'); };
      d.view.addEventListener('click', hint);
      new IntersectionObserver(([e], o) => { if (e.isIntersecting) { draw(); setTimeout(hint, 500); o.disconnect(); } }, { threshold: .3 }).observe(el);
      box.querySelectorAll(`[data-go^="${d.k}"]`).forEach((b) => b.addEventListener('click', async () => { box.querySelectorAll('[data-go]').forEach((q) => q.classList.toggle('on', q === b)); await open(b.dataset.go); setTimeout(hint, 250); }));
    });
  });
})();

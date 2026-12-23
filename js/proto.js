/* Flowy prototype player: real screens, the Figma prototype's own hotspots, UI-style transitions.
   .demo  = scripted walkthrough that plays in view; .play = free clicking. */
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const SIZE = { s: [402, 874], w: [114, 140] };
  // regions that move on their own when a screen opens: pop = dialog, sheet = bottom sheet
  const PART = {
    s6: ['sheet', 0, 228, 402, 646], s7: ['sheet', 0, 228, 402, 646], s29: ['sheet', 0, 228, 402, 646], s30: ['sheet', 0, 228, 402, 646],
    s16: ['pop', 69, 266, 264, 259], s17: ['pop', 22, 238, 354, 330], s18: ['pop', 22, 238, 354, 470], s9: ['pop', 26, 173, 350, 440],
    s11: ['pop', 79, 362, 245, 137], s19: ['pop', 79, 362, 245, 137], s25: ['pop', 79, 362, 245, 137], s12: ['pop', 69, 202, 264, 471],
    s13: ['pop', 85, 239, 253, 349], s20: ['pop', 36, 212, 332, 394]
  };
  // small idle loops: Cloudie breathing, voice bars
  const LIVE = {
    s27: [['breathe', 78, 208, 250, 206]], s28: [['breathe', 78, 208, 250, 206], ['wave', 162, 462, 78, 30]], s30: [['wave', 162, 707, 78, 30]],
    s32: [['breathe', 90, 280, 228, 184]], s33: [['breathe', 90, 280, 228, 184]], s23: [['breathe', 104, 122, 184, 148]],
    w3: [['breathe', 22, 26, 70, 55], ['wave', 40, 85, 34, 12]], w12: [['breathe', 28, 22, 58, 41]], w14: [['breathe', 21, 26, 70, 50]], w15: [['breathe', 30, 16, 53, 49]]
  };
  const TABS = { '1': 1, '2': 1, '3': 1 };
  const nav = (c, h, p) => [['Calendar', 60, 774, 58, 58, c], ['Today', 170, 774, 58, 58, h], ['Profile', 278, 774, 58, 58, p]];
  const cloud = ['Cloudie', 310, 682, 69, 69, 's27'], me = ['Account', 279, 61, 93, 41, 's4'], back = (t) => ['Back', 14, 60, 52, 52, t];
  const HOT = {
    s1: [me, ['Start Prepare the essay', 29, 195, 166, 260, 's9'], ['Start suggested task', 209, 376, 167, 121, 's9'], ...nav('s2', 's1', 's3'), cloud],
    s2: [['Add task', 262, 61, 110, 44, 's6'], ...nav('s2', 's1', 's3'), cloud],
    s3: [me, ['Task jar', 62, 184, 269, 286, 's14'], ['Stress history', 25, 509, 353, 64, 's23'], ...nav('s2', 's1', 's3'), cloud],
    s4: [back('s2'), ['Cloudie', 299, 682, 69, 69, 's27']],
    s5: [['Add task', 235, 61, 144, 61, 's6'], ['Voice', 273, 700, 90, 44, 's28'], ...nav('s2', 's1', 's3')],
    s27: [['Add task', 235, 61, 144, 61, 's6'], ['Voice', 273, 700, 90, 44, 's28'], ['Chat', 35, 693, 236, 59, 's5'], ['How should I start?', 136, 587, 164, 35, 's5'], ...nav('s2', 's1', 's3')],
    s28: [['Keep talking', 78, 205, 250, 290, 's29'], ['Voice', 273, 700, 90, 44, 's29'], ...nav('s2', 's1', 's3')],
    s29: [['Speak', 26, 791, 114, 41, 's30'], ['Close', 346, 242, 38, 38, 's27'], ['Done', 264, 791, 114, 41, 's2']],
    s30: [['Speak', 26, 791, 114, 41, 's29'], ['Close', 346, 242, 38, 38, 's27'], ['Done', 264, 791, 114, 41, 's2']],
    s6: [['Task breakdown', 118, 547, 166, 41, 's16'], ['Close', 346, 242, 38, 38, 's2'], ['Speak', 26, 791, 114, 41, 's30'], ['Done', 264, 791, 114, 41, 's2']],
    s16: [['Basic break', 79, 312, 244, 58, 's17'], ['Normal break', 79, 380, 244, 58, 's18']],
    s17: [['Change level', 22, 238, 354, 58, 's18'], ['Go back', 29, 525, 126, 41, 's16'], ['Save', 243, 525, 126, 41, 's7']],
    s18: [['Change level', 22, 238, 354, 58, 's17'], ['Go back', 29, 664, 126, 41, 's16'], ['Save', 243, 664, 126, 41, 's7']],
    s7: [['Done', 264, 791, 114, 41, 's1'], ['Close', 346, 242, 38, 38, 's2']],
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
    s32: [['Continue', 60, 260, 282, 300, 's33']], s33: [['Continue', 60, 260, 282, 300, 's2']],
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

  class Device {
    constructor(el, base) {
      this.el = el; this.base = base; this.k = el.classList.contains('watch') ? 'w' : 's'; this.size = SIZE[this.k];
      this.view = el.querySelector('.scr'); this.id = el.dataset.start;
      const first = this.view.querySelector('.lay'); this.cur = first;
      this.dot = document.createElement('i'); this.dot.className = 'tap'; this.view.appendChild(this.dot);
      this.live(first, this.id);
    }
    src(id) { return this.base + id + '.webp'; }
    preload(ids) { ids.forEach((i) => { const m = new Image(); m.src = this.src(i); }); }
    pct(x, y, w, h) { const [W, H] = this.size; return [x / W * 100, y / H * 100, w / W * 100, h / H * 100]; }
    clip(n, r) { const [x, y, w, h] = this.pct(...r); n.style.clipPath = `inset(${y}% ${100 - x - w}% ${100 - y - h}% ${x}% round ${this.k === 's' ? 5 : 8}cqw)`; n.style.transformOrigin = `${x + w / 2}% ${y + h / 2}%`; }
    image(id, cls) { const m = new Image(); m.src = this.src(id); m.alt = ''; m.draggable = false; if (cls) m.className = cls; return m; }
    live(lay, id) { if (reduce) return; (LIVE[id] || []).forEach(([a, ...r]) => { const m = this.image(id, 'live ' + a); this.clip(m, r); lay.appendChild(m); }); }
    async go(id, kind) {
      if (id === this.id) return;
      const old = this.cur, prev = this.id, lay = document.createElement('div'); lay.className = 'lay';
      const im = this.image(id); lay.appendChild(im);
      try { await im.decode(); } catch (e) { /* show it anyway */ }
      this.id = id; this.cur = lay; this.live(lay, id);
      this.view.insertBefore(lay, this.dot);
      const opt = { duration: reduce ? 1 : 460, easing: 'cubic-bezier(.22,.8,.24,1)', fill: 'both' };
      const part = PART[id], n = (s) => s.slice(1);
      let end;
      if (kind === 'back') { // reveal the page underneath
        this.view.insertBefore(lay, old);
        lay.animate([{ transform: 'translateX(-24%)', filter: 'brightness(.5)' }, { transform: 'none', filter: 'none' }], opt);
        end = old.animate([{ transform: 'none' }, { transform: 'translateX(100%)' }], opt);
      } else if (part && !(PART[prev] && PART[prev][0] === 'sheet' && part[0] === 'sheet')) {
        const [a, ...r] = part, pop = this.image(id, 'part'); this.clip(pop, r); lay.appendChild(pop);
        lay.style.background = 'none'; // the page behind stays visible, softly blurred, until the part lands
        if (!PART[prev]) old.animate([{ filter: 'none' }, { filter: 'blur(4px) brightness(.75)' }], { ...opt, duration: reduce ? 1 : 260 });
        im.animate([{ opacity: 0 }, { opacity: 1 }], { ...opt, duration: reduce ? 1 : 380 });
        end = pop.animate(a === 'pop' ? [{ opacity: 0, transform: 'scale(.86)' }, { opacity: 1, transform: 'none' }] : [{ transform: 'translateY(60%)' }, { transform: 'none' }],
          { ...opt, duration: reduce ? 1 : 520, easing: a === 'pop' ? 'cubic-bezier(.2,1.25,.35,1)' : opt.easing });
        // hold the real picture back inside the moving area until the part lands
        const [x, y, w, h] = this.pct(...r), hole = `polygon(evenodd, 0 0, 100% 0, 100% 100%, 0 100%, 0 0, ${x}% ${y}%, ${x + w}% ${y}%, ${x + w}% ${y + h}%, ${x}% ${y + h}%, ${x}% ${y}%)`;
        im.style.clipPath = hole; end.finished.then(() => { im.style.clipPath = ''; pop.remove(); lay.style.background = ''; }).catch(() => {});
      } else if (DEEP[id] && !PART[prev] && !(TABS[n(prev)] && TABS[n(id)])) {
        old.animate([{ transform: 'none', filter: 'none' }, { transform: 'translateX(-24%)', filter: 'brightness(.5)' }], opt);
        end = lay.animate([{ transform: 'translateX(100%)' }, { transform: 'none' }], opt);
      } else end = lay.animate([{ opacity: 0 }, { opacity: 1 }], { ...opt, duration: reduce ? 1 : 340, easing: 'ease-out' });
      try { await end.finished; } catch (e) { /* interrupted */ }
      lay.getAnimations().forEach((x) => x.cancel());
      if (this.cur === lay) [...this.view.querySelectorAll('.lay')].forEach((l) => { if (l !== lay) l.remove(); });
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
      const open = async (to, kind) => { if (busy || to === d.id) return; busy = true; const kb = layer.contains(document.activeElement) && document.activeElement.matches(':focus-visible'); layer.textContent = ''; try { await d.go(to, kind); } finally { busy = false; draw(); if (kb && layer.firstChild) layer.firstChild.focus(); } };
      const hint = () => { layer.classList.remove('hint'); void layer.offsetWidth; layer.classList.add('hint'); };
      d.view.addEventListener('click', hint);
      new IntersectionObserver(([e], o) => { if (e.isIntersecting) { draw(); setTimeout(hint, 500); o.disconnect(); } }, { threshold: .3 }).observe(el);
      box.querySelectorAll(`[data-go^="${d.k}"]`).forEach((b) => b.addEventListener('click', async () => { box.querySelectorAll('[data-go]').forEach((q) => q.classList.toggle('on', q === b)); await open(b.dataset.go); setTimeout(hint, 250); }));
    });
  });
})();

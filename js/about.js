/* About: a tilted 3D ribbon of numbered photographs that turns on its own
   and speeds up with scroll. Each figure is positioned on a ring in JS. */
(function () {
  const ring = document.querySelector('.ring');
  if (!ring) return;
  const figs = [...ring.querySelectorAll('figure')];
  const n = figs.length;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let R = 800, fw = 272;
  const measure = () => { fw = figs[0].offsetWidth; R = Math.max(520, (fw * 0.985 * n) / (2 * Math.PI)); };
  measure(); addEventListener('resize', measure);
  let rot = 0, vel = 0, last = performance.now(), lastY = scrollY;
  const tick = (t) => {
    const dt = Math.min(50, t - last); last = t;
    const dy = scrollY - lastY; lastY = scrollY;
    vel += Math.max(-60, Math.min(60, dy)) * 0.0009; vel *= 0.92;
    rot += (reduce ? 0 : dt * 0.00007) + vel;
    const lift = fw * 0.42;
    figs.forEach((f, i) => {
      const th = (i / n) * Math.PI * 2 + rot;
      const s = Math.sin(th), c = Math.cos(th);
      const x = R * s, z = R * c - R * 0.9, y = -s * lift;
      const vis = Math.min(1, Math.max(0, (c - 0.02) / 0.4));
      f.style.transform = `translate3d(${x.toFixed(1)}px, ${y.toFixed(1)}px, ${z.toFixed(1)}px) rotateY(${(th * 180 / Math.PI).toFixed(2)}deg)`;
      f.style.opacity = vis.toFixed(3);
      f.style.visibility = vis < 0.01 ? 'hidden' : 'visible';
      f.style.zIndex = Math.round(c * 100) + 100;
    });
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
})();

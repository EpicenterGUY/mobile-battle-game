// B312c Trigon Q concept sketches (test-only overlay, NOT runtime). Owner: "the rainbow is tacky and the Q itself is not
// cool"; crystal and light must lead (not a triangle face / triangle lines, to stay apart from Parallax), teal / white
// crystal with at most two thin refraction colours on outer edges, no off-screen spires and no floating pieces.
// Inputs come only from the real cast: the Q links (b262Ult beams: real nodes, real half-width r) and their real tick, the
// floor height and the live enemies. Hit, damage, range and timing are untouched: both options use the real tell window
// (cast -> link, ~0.33 s) so their climax lands on the real hit tick.
// S = {variant, now, th, links:[{x,y,x2,y2,r}], floor, low, team}; s = seconds from the real hit tick (negative = tell).
window.B312C = (() => {
  const TW = '#e4fff6', TG = '#91d6c4', TC = '#bff3ea', TD = '#1f3a40', REF = ['#b9a8ff', '#ffe2a0'];
  const E = t => b309Ease(clamp(t, 0, 1));
  const OUT = t => { t = clamp(t, 0, 1); return 1 - (1 - t) ** 3; };
  const IN = t => { t = clamp(t, 0, 1); return t * t; };
  const hash = (i, j = 0) => { const v = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return v - Math.floor(v); };
  const alpha = (k, fn) => { if (k <= 0) return; ctx.save(); ctx.globalAlpha *= clamp(k, 0, 1); try { fn(); } finally { ctx.restore(); } };
  const st = (pts, c, w) => b309Stroke(pts, c, w);
  // An elongated crystal (diamond) at x,y pointing along `an`, length L, half-width h; optional refraction edge side.
  const crystal = (x, y, an, L, h, w, ref = 0, hot = false) => {
    ctx.save(); ctx.translate(x, y); ctx.rotate(an);
    try {
      const P = [[L * .62, 0], [0, -h], [-L * .38, 0], [0, h]];
      const g = ctx.createLinearGradient(-L * .38, 0, L * .62, 0); g.addColorStop(0, 'rgba(31,58,64,.9)'); g.addColorStop(.55, hot ? TW : TC); g.addColorStop(1, TW);
      ctx.beginPath(); P.forEach(([px, py], i) => i ? ctx.lineTo(px, py) : ctx.moveTo(px, py)); ctx.closePath(); ctx.fillStyle = g; ctx.fill();
      ctx.strokeStyle = TD; ctx.lineWidth = w; ctx.stroke();
      line(-L * .3, 0, L * .55, 0, TW + 'aa', .8 * w);
      if (ref) st([[0, ref * (h + 1.6)], [L * .62, ref * 1.6]], REF[ref > 0 ? 1 : 0] + 'cc', .9 * w);
    } finally { ctx.restore(); }
  };
  const nodesOf = S => S.links.map(l => ({ x: l.x, y: l.y }));
  const centre = N => ({ x: N.reduce((s, p) => s + p.x, 0) / N.length, y: N.reduce((s, p) => s + p.y, 0) / N.length });
  const caught = S => actors.filter(b => b.team !== S.team && b47Live(b) && S.links.some(l => {
    const dx = l.x2 - l.x, dy = l.y2 - l.y, u = clamp(((b.x - l.x) * dx + (b.y - 28 - l.y) * dy) / Math.max(1, dx * dx + dy * dy), 0, 1);
    return Math.hypot(b.x - (l.x + u * dx), b.y - 28 - (l.y + u * dy)) <= l.r + 11; }));
  // Hit on caught enemies (both options): three small crystals snap in toward the chest on the real hit tick and fade.
  const hitMarks = (S, s, w) => { if (s < 0 || s > .22) return; const k = 1 - s / .22;
    for (const b of caught(S)) alpha(k, () => { for (let i = 0; i < 3; i++) { const a = -Math.PI / 2 + (i - 1) * 1.1, d = 22 - OUT(s / .08) * 10;
      crystal(b.x + Math.cos(a) * d, b.y - 28 + Math.sin(a) * d, a + Math.PI, 12, 3, w, 0, s < .05); } }); };
  // Pieces never float: after their beat they fall with gravity to the real floor and fade there.
  const drop = (y, t, floor) => Math.min(floor - 3, y + 900 * t * t);

  // Option 1 "crystal convergence": spears rise on the three real nodes (tell), fly into the centre and meet exactly on the
  // real hit tick in one burst; the burst throws shards straight out that stick into the real link bands (true area), hold a
  // beat, then drop to the floor.
  function option1(S) {
    const s = (S.now - S.th) / 120, w = S.low ? 1.35 : 1, N = nodesOf(S), C = centre(N);
    if (s < -.32 || s > .75) return;
    if (s < 0) {
      const rise = E((s + .32) / .12), u = IN((s + .18) / .18);
      N.forEach((p, i) => {
        const toC = Math.atan2(C.y - p.y, C.x - p.x), up = -Math.PI / 2, an = s < -.18 ? lerp(up, toC, .25 * rise) : toC;
        const x = lerp(p.x, C.x, s < -.18 ? 0 : u), y = lerp(p.y, C.y, s < -.18 ? 0 : u) - (s < -.18 ? 22 * rise : 0);
        if (s >= -.18 && !S.low) alpha(.55, () => st([[p.x, p.y], [x, y]], TW + '99', 1.4 * w));
        alpha(Math.min(1, rise * 1.4), () => crystal(x, y, an, 54 * Math.max(.2, rise), 8, w, i === 0 ? -1 : i === 1 ? 1 : 0, u > .8));
        if (s < -.2) alpha(1 - rise, () => b309Twinkle(p.x, p.y, 10, TW, TG));
      });
      return;
    }
    hitMarks(S, s, w);
    if (s < .18) alpha(1 - s / .18, () => { poly(b310Jag(C.x, C.y, 14 + OUT(s / .08) * 34, 8, .45, .2), TW + 'ee', TG, 1.6 * w); poly(b310Jag(C.x, C.y, 6 + OUT(s / .06) * 16, 6, .35, .9), '#ffffff', null);
      for (let i = 0; i < (S.low ? 3 : 6); i++) { const a = i * Math.PI / 3 + .5, r0 = 10 + OUT(s / .1) * 30; st([[C.x + Math.cos(a) * r0, C.y + Math.sin(a) * r0], [C.x + Math.cos(a) * (r0 + 16), C.y + Math.sin(a) * (r0 + 16)]], TW, 2 * w); } });
    const n = S.low ? 6 : 12;
    for (let i = 0; i < n; i++) {
      const L = S.links[i % S.links.length], f = .18 + .64 * ((Math.floor(i / S.links.length) + hash(i, 3) * .6) / Math.ceil(n / S.links.length));
      const side = hash(i, 5) < .5 ? -1 : 1, an0 = Math.atan2(L.y2 - L.y, L.x2 - L.x), off = side * L.r * .55 * hash(i, 7);
      const tx = lerp(L.x, L.x2, f) - Math.sin(an0) * off, ty = lerp(L.y, L.y2, f) + Math.cos(an0) * off;
      const fly = OUT(s / .12), x = lerp(C.x, tx, fly), y0 = lerp(C.y, ty, fly), an = Math.atan2(ty - C.y, tx - C.x);
      const fall = Math.max(0, s - .28), y = drop(y0, fall, S.floor), landed = y >= S.floor - 3.5;
      alpha(landed ? 1 - clamp((s - .28) / .45, 0, 1) * 1.4 : 1, () => crystal(x, y, an, 18, 4, w, i % 5 === 0 ? (i % 2 ? 1 : -1) : 0, s < .06));
    }
  }

  // Option 2 "refraction chain": a thick light beam leaves Trigon's node, bounces node -> node and gets brighter on every
  // bounce (refraction glint at each node), the third leg closes on the real hit tick and all three beams flash at their
  // real half-width once, then each beam solidifies into a crystal bar that cracks and falls to the floor.
  function option2(S) {
    const s = (S.now - S.th) / 120, w = S.low ? 1.35 : 1, N = nodesOf(S);
    if (s < -.32 || s > .75) return;
    const p0 = N[0];
    if (s < -.18) { const g = E((s + .32) / .14);
      alpha(g, () => { for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2 + .4, d = 26 * (1 - g) + 6; st([[p0.x + Math.cos(a) * (d + 10), p0.y + Math.sin(a) * (d + 10)], [p0.x + Math.cos(a) * d, p0.y + Math.sin(a) * d]], TW, 1.4 * w); }
        crystal(p0.x, p0.y, -Math.PI / 2, 12 + 10 * g, 4 + 2 * g, w, 1, true); });
      return; }
    S.links.forEach((L, j) => {
      const a0 = -.18 + j * .06, u = OUT((s - a0) / .06); if (u <= 0) return;
      const hx = lerp(L.x, L.x2, u), hy = lerp(L.y, L.y2, u), bright = s >= 0 ? 1 : .55 + .2 * j, core = s >= 0 ? 7 : 2.5 + 1.5 * j;
      const k = s < .06 ? 1 : 1 - clamp((s - .06) / .1, 0, 1);
      if (k > 0) alpha(k, () => {
        if (s >= 0 && s < .06) alpha(.22 * (1 - s / .06), () => st([[L.x, L.y], [L.x2, L.y2]], TG, L.r * 2 * w));
        alpha(.5 * bright, () => st([[L.x, L.y], [hx, hy]], TG, (core + 6) * w));
        alpha(bright, () => st([[L.x, L.y], [hx, hy]], TW, core * w));
        if (!S.low && s < 0) { const an = Math.atan2(L.y2 - L.y, L.x2 - L.x); st([[L.x - Math.sin(an) * (core / 2 + 2), L.y + Math.cos(an) * (core / 2 + 2)], [hx - Math.sin(an) * (core / 2 + 2), hy + Math.cos(an) * (core / 2 + 2)]], REF[j % 2] + 'aa', .9 * w); }
        if (u < 1) crystal(hx, hy, Math.atan2(L.y2 - L.y, L.x2 - L.x), 14 + 4 * j, 4, w, 0, true);
      });
      if (u >= 1 && s < a0 + .16) alpha(1 - (s - a0 - .06) / .1, () => b309Twinkle(L.x2, L.y2, 12 + 4 * j, TW, TG));
      // Solidify, crack, fall.
      if (s >= .06) { const m = S.low ? 3 : 5, an = Math.atan2(L.y2 - L.y, L.x2 - L.x), len = Math.hypot(L.x2 - L.x, L.y2 - L.y) / m;
        for (let i = 0; i < m; i++) { const f = (i + .5) / m, x = lerp(L.x, L.x2, f), y0 = lerp(L.y, L.y2, f), solid = OUT((s - .06) / .06), brk = s > .18;
          for (const h of brk ? [-1, 1] : [0]) { const fall = Math.max(0, s - .18 - hash(i, j) * .05), y = drop(y0, fall, S.floor), dx = h * len * .18 * OUT((s - .18) / .1);
            alpha(clamp(1 - (s - .3) / .4, 0, 1) * solid, () => crystal(x + Math.cos(an) * dx, y + Math.sin(an) * dx, an + h * .25 * OUT((s - .18) / .2), (brk ? len * .48 : len * .92), 4, w, i === 0 && !S.low ? 1 : 0, s < .1)); }
          if (s > .12 && s < .18 && !S.low) alpha(1, () => line(x - 3, y0 - 4, x + 3, y0 + 4, TD, 1.2 * w)); } }
    });
    hitMarks(S, s, w);
  }
  return S => (S.variant === 1 ? option1 : option2)(S);
})();

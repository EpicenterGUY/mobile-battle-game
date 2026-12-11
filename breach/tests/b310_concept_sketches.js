// B310 concept sketches (test-only overlay, NOT runtime). Drawn in world space through the engine's own helpers over a real
// cast scene by browser_b310_concept_sheet.py. Inputs come from the real cast: every damage area (team edge cue) with its
// tick, the caster position at cast time and the live actors. Nothing here changes hit, damage, timing or range.
// S = {hero, variant, now(ticks), areas:[{t,x,y,r}], ax, ay, face, low, team, kind:'S'|'E'|'Q', zone:{x,y,r,until}|null}
window.B310 = (() => {
  const G = y => y + 28;                          // floor under an area centre in the sketch scene (platform y 750)
  const chord = r => Math.sqrt(Math.max(0, r * r - 28 * 28));
  const E = t => b309Ease(t);
  const sec = (S, A) => (S.now - A.t) / 120;
  const W = (S, w) => S.low ? w * 1.35 : w;
  const st = (pts, c, w) => b309Stroke(pts, c, w);
  const alpha = (k, fn) => { ctx.save(); ctx.globalAlpha *= clamp(k, 0, 1); try { fn(); } finally { ctx.restore(); } };
  const rot = (x, y, a, fn) => { ctx.save(); ctx.translate(x, y); ctx.rotate(a); try { fn(); } finally { ctx.restore(); } };
  const jag = (cx, cy, R, n, k, seed) => { const p = []; for (let i = 0; i < n * 2; i++) { const t = i * Math.PI / n + seed, rr = i % 2 ? R * k * (0.75 + 0.25 * ((i * 7 + seed * 10) % 3) / 2) : R * (0.8 + 0.2 * ((i * 5) % 3) / 2); p.push([cx + Math.cos(t) * rr, cy + Math.sin(t) * rr]); } return p; };
  const enemies = S => actors.filter(b => b.team !== S.team && b47Live(b));
  const allies = S => actors.filter(b => b.team === S.team && b47Live(b));

  // ---------------- 22 BARRAGE ----------------
  // 1: impact stakes + falling shells. Pending impact = X stake planted on the floor with a 3-tick countdown and a floor
  // strip to the true chord; the shell silhouette drops with a smoke tail; impact = dirt column, flash, shrapnel along the
  // floor that stops at the true chord, scorch; after = smoke and crater lips.
  function barrage1(S) {
    for (const A of S.areas) {
      const d = sec(S, A), g = G(A.y), hw = chord(A.r), total = Math.max(.2, A.t / 120);
      if (d < 0) {
        const left = -d, k = clamp(1 - left / total, 0, 1);
        alpha(.9, () => { ctx.setLineDash([10, 7]); st([[A.x - hw, g - 1], [A.x + hw, g - 1]], '#3b1d10', W(S, 5)); st([[A.x - hw, g - 1], [A.x + hw, g - 1]], '#ffb070', W(S, 2)); ctx.setLineDash([]); });
        for (const s of [-1, 1]) { line(A.x + s * hw, g + 2, A.x + s * hw, g - 13, '#3b1d10', W(S, 5)); line(A.x + s * hw, g + 2, A.x + s * hw, g - 13, '#ffb070', W(S, 2.2)); }
        for (const s of [-1, 1]) { line(A.x - 10 * s, g - 24, A.x + 10 * s, g + 1, '#3b1d10', W(S, 6)); line(A.x - 10 * s, g - 24, A.x + 10 * s, g + 1, '#ffd2a1', W(S, 2.6)); }
        const n = Math.ceil(3 * (1 - k) - 1e-6); for (let i = 0; i < 3; i++) poly([[A.x + 17 + i * 6, g - 4], [A.x + 20 + i * 6, g - 4], [A.x + 20 + i * 6, g - 18], [A.x + 17 + i * 6, g - 18]], i < n ? '#ffb070' : '#3b1d10', '#3b1d10', 1);
        if (left < .42) {
          const u = 1 - left / .42, y = lerp(g - 330, g - 16, u * u), x = A.x - 30 * (1 - u);
          for (let i = 4; i >= 1; i--) alpha(.45 * (1 - i / 5), () => poly(jag(x + 6 * i, y - 22 * i, 7 + 3 * i, 5, .7, i), '#8f8a86'));
          rot(x, y, Math.atan2(316 * 2 * u, 30) - Math.PI / 2 + Math.PI, () => { poly([[0, -13], [5, -6], [5, 9], [0, 12], [-5, 9], [-5, -6]], '#2c2723', '#ffcf9a', W(S, 1.5)); line(-5, 6, -9, 12, '#ffcf9a', W(S, 1.4)); line(5, 6, 9, 12, '#ffcf9a', W(S, 1.4)); line(-4, -2, 4, -2, '#e4793e', W(S, 2)); });
        }
      } else if (d < .65) {
        const u = d / .65, rise = E(d / .12), fall = clamp((d - .18) / .47, 0, 1);
        if (d < .1) alpha(1 - d / .1, () => { poly(jag(A.x, g - 14, A.r * .42, 8, .42, .3), '#fff4d6', '#ffb070', W(S, 2)); });
        alpha(1 - fall, () => { const h = A.r * 1.15 * rise * (1 - .3 * fall), w = A.r * .32;
          poly([[A.x - w, g], [A.x - w * .7, g - h * .55], [A.x - w * .95, g - h * .8], [A.x - w * .35, g - h], [A.x, g - h * .86], [A.x + w * .45, g - h * .98], [A.x + w * .9, g - h * .7], [A.x + w * .65, g - h * .4], [A.x + w, g]], '#5a3a24', '#ffb070', W(S, 1.6));
          poly([[A.x - w * .45, g], [A.x - w * .2, g - h * .7], [A.x + w * .3, g - h * .62], [A.x + w * .5, g]], '#8c5a33');
          for (const s of [-1, 1]) poly([[A.x + s * w * .6, g], [A.x + s * w * 1.9, g - h * .55], [A.x + s * w * 1.5, g - h * .62], [A.x + s * w * .4, g - h * .2]], '#6d4a30', '#ffb070', W(S, 1.2)); });
        const n = S.low ? 4 : 8; for (let i = 0; i < n; i++) { const s = i % 2 ? 1 : -1, f = .35 + .65 * ((i >> 1) + 1) / (n / 2), x = A.x + s * hw * f * E(u * 1.6), y = g - 8 - Math.sin(Math.min(1, u * 1.6) * Math.PI) * (16 + 10 * (i % 3));
          rot(x, y, u * 9 * s + i, () => poly([[-5, -2], [3, -4], [6, 1], [-1, 4]], '#2c2723', '#ffcf9a', W(S, 1.1))); }
        alpha(1 - u * .6, () => { st([[A.x - hw * E(u * 2), g + 1], [A.x + hw * E(u * 2), g + 1]], '#1a0f08', W(S, 6)); for (let i = 0; i < (S.low ? 3 : 6); i++) { const x = A.x + (i / (S.low ? 2 : 5) - .5) * 2 * hw * .9 * E(u * 2); circle(x, g, W(S, 2), '#ffb070'); } });
      } else if (d < 1.8) {
        const u = (d - .65) / 1.15;
        alpha(1 - u, () => { for (let i = 0; i < (S.low ? 2 : 4); i++) poly(jag(A.x + (i - 1.5) * hw * .4, g - 20 - u * 50 - i * 8, 14 + u * 14, 5, .72, i), '#7c7672'); });
        alpha(1 - u * .7, () => { for (const s of [-1, 1]) b309Slab(A.x + s * hw * .45, g + 2, -Math.PI / 2 + s * .5, 14, 16, s * .2, S.low); st([[A.x - hw * .4, g + 1], [A.x + hw * .4, g + 1]], '#1a0f08', W(S, 5)); });
      }
    }
  }
  // 2: smoke barrage. The pending zone fills with smoke pillars that rise to the impact; the shell tears the smoke with
  // orange rips and blows smoke chunks out to the chord; the residue thins.
  function barrage2(S) {
    for (const A of S.areas) {
      const d = sec(S, A), g = G(A.y), hw = chord(A.r), total = Math.max(.2, A.t / 120), n = S.low ? 3 : 5;
      if (d < 0) {
        const k = E(clamp(1 + d / total, 0, 1));
        for (let i = 0; i < n; i++) { const x = A.x + (i / (n - 1) - .5) * 2 * hw * .88, h = (30 + A.r * .55 * (1 - Math.abs(i / (n - 1) - .5))) * k, w = hw / n * 1.15;
          alpha(.62, () => poly([[x - w, g], [x - w * .8, g - h * .6], [x - w * .55, g - h], [x, g - h * 1.08], [x + w * .5, g - h * .96], [x + w * .85, g - h * .55], [x + w, g]], '#56606b', '#a9b4bf', W(S, 1)));
          if (!S.low) alpha(.5 * k, () => circle(x, g - 6, 4, '#ffb070')); }
      } else if (d < .7) {
        const u = d / .7;
        if (d < .12) alpha(1 - d / .12, () => poly(jag(A.x, g - 30, A.r * .5, 7, .38, .1), '#fff4d6', '#ffb070', W(S, 2)));
        alpha(1 - u, () => { for (let i = 0; i < (S.low ? 5 : 9); i++) { const t = -Math.PI * (i + .5) / (S.low ? 5 : 9), L = A.r * (.4 + .6 * E(u * 3)); st([[A.x + Math.cos(t) * 12, g - 30 + Math.sin(t) * 12], [A.x + Math.cos(t) * L, Math.min(g, g - 30 + Math.sin(t) * L)]], '#ffb070', W(S, 2.6)); } });
        for (let i = 0; i < n; i++) { const s = i < n / 2 ? -1 : 1, x = A.x + (i / (n - 1) - .5) * 2 * hw * (.7 + .5 * u), y = g - 40 - 20 * Math.sin(i) - u * 30;
          alpha(.6 * (1 - u), () => poly(jag(x, y, 16 + 10 * u, 5, .7, i + s), '#56606b', '#a9b4bf', W(S, 1))); }
      } else if (d < 1.8) {
        const u = (d - .7) / 1.1;
        alpha(.4 * (1 - u), () => { for (let i = 0; i < n; i++) poly(jag(A.x + (i / (n - 1) - .5) * 2 * hw, g - 30 - u * 40, 18, 5, .7, i), '#56606b'); });
      }
    }
  }

  // ---------------- 3 SERAPH ----------------
  const feather = (x, y, len, a, fill, edge, w) => rot(x, y, a, () => { poly([[0, 0], [len * .22, -len * .1], [len, -len * .03], [len * .9, len * .05], [len * .22, len * .1]], fill, edge, w); line(len * .1, 0, len * .92, 0, '#ffffff', w * .7); for (let i = 1; i <= 3; i++) line(len * (.3 + .18 * i), 0, len * (.22 + .18 * i), -len * .08, edge, w * .6); });
  // 1: a straight light pillar drops on the point; angular feather blades shoot out along the floor and stick at the chord;
  // enemies inside get a blade through the feet, allies get straight rising light shards and small wing chevrons.
  function seraph1(S) {
    const mint = '#b2e7c8', edge = S.team === me?.team ? '#e9fff2' : '#ffb0a8';
    for (const A of S.areas) {
      const d = sec(S, A), g = G(A.y), hw = chord(A.r);
      if (d < 0 && d > -.6) alpha(.5 * (1 + d / .6), () => { for (const s of [-1, 0, 1]) line(A.x + s * 6, g - 380, A.x + s * 6, g, edge, W(S, s ? .8 : 1.4)); });
      if (d < 0 || d > 1.5) continue;
      const drop = E(d / .08), fade = clamp((d - .12) / .4, 0, 1), w = A.r * .3 * (1 - .55 * fade);
      alpha(1 - fade, () => { poly([[A.x - w, g - 400 * drop], [A.x + w, g - 400 * drop], [A.x + w * 1.1, g], [A.x - w * 1.1, g]], 'rgba(178,231,200,.32)', mint, W(S, 1.4)); poly([[A.x - w * .28, g - 420 * drop], [A.x + w * .28, g - 420 * drop], [A.x + w * .32, g], [A.x - w * .32, g]], '#f2fff6'); });
      if (d < .14) alpha(1 - d / .14, () => poly([[A.x - A.r * .6, g], [A.x, g - 22], [A.x + A.r * .6, g], [A.x, g + 6]], '#f2fff6', mint, W(S, 2)));
      const n = S.low ? 2 : 3, fly = E(d / .18);
      for (const s of [-1, 1]) for (let i = 0; i < n; i++) { const f = (i + 1) / n * .97, x = A.x + s * hw * f * fly, stuck = fly >= 1, a = stuck ? (s > 0 ? -2.3 : -.84) + s * .1 * i : (s > 0 ? 0 : Math.PI);
        alpha(1 - clamp((d - .8) / .7, 0, 1), () => feather(x, g - (stuck ? 2 : 10), stuck ? 22 : 28, a, mint, edge, W(S, 1.3))); }
      for (const b of enemies(S)) if (bodyContact(A.x, A.y, b, A.r) && d < 1.1) alpha(1 - clamp((d - .5) / .6, 0, 1), () => { feather(b.x - 4, b.y - 30 * E(d / .1), 34, Math.PI / 2 + .15, '#e7fff0', '#ffd27a', W(S, 1.5)); if (d < .12) b309Twinkle(b.x, b.y - 8, 12, '#fff1b8', '#ffd27a'); });
      for (const b of allies(S)) if (bodyContact(A.x, A.y, b, A.r * 1.26) && d < 1.2) { const u = d / 1.2; alpha(1 - u, () => { for (let i = 0; i < (S.low ? 2 : 4); i++) { const x = b.x + (i - 1.5) * 9, y = b.y - 30 - u * 46 - (i % 2) * 10; poly([[x, y - 8], [x + 3, y], [x, y + 8], [x - 3, y]], '#f2fff6', mint, W(S, 1.1)); }
        for (const s of [-1, 1]) { line(b.x + s * 6, b.y - 62 - u * 10, b.x + s * 20, b.y - 70 - u * 10, mint, W(S, 2.2)); line(b.x + s * 20, b.y - 70 - u * 10, b.x + s * 14, b.y - 60 - u * 10, mint, W(S, 2.2)); } }); }
    }
  }
  // 2: wing spread. Two layered angular wings unfold from the caster's back over the area; the wingtip sweeps the true chord
  // leaving feather sparks; the wings fold back and loose feathers drift down inside the area. Q beats once per wave.
  function seraph2(S) {
    const mint = '#b2e7c8', edge = S.team === me?.team ? '#e9fff2' : '#ffb0a8', last = S.areas.filter(A => sec(S, A) >= 0).at(-1) || null;
    const A = last || S.areas[0]; if (!A) return;
    const d = sec(S, A), first = sec(S, S.areas[0]); if (first < -.3) return;
    const span = Math.min(250, Math.hypot(A.x - S.ax, A.y - S.ay) + A.r * .55), beat = S.kind === 'Q' && d >= 0 && d < .2 ? Math.sin(d / .2 * Math.PI) * .3 : 0;
    const open = d < 0 ? E((first + .3) / .3) * .45 : d < .08 ? .45 + .55 * E(d / .08) : 1 - E(clamp((d - .5) / .5, 0, 1));
    const dir = Math.sign(A.x - S.ax) || S.face, pivot = [S.ax - dir * 6, S.ay - 10], n = S.low ? 4 : 6;
    // Fan from up-back (folded) to a spread covering forward-up over the area; dir mirrors it.
    if (open > .02) for (const layer of [0, 1]) for (let i = 0; i < n; i++) {
      const t = i / (n - 1), fan = lerp(-2.5, -1.45 + t * 1.32, open) + beat, a = dir > 0 ? fan : Math.PI - fan, len = span * (.62 + .38 * Math.sin(t * Math.PI * .9 + .2)) * (layer ? .7 : 1) * (.35 + .65 * open);
      alpha(layer ? .95 : .78, () => feather(pivot[0], pivot[1], Math.max(10, len), a, layer ? '#e7fff0' : mint, edge, W(S, layer ? 1.3 : 1.8)));
    }
    if (d >= 0 && d < .45) { const hw = chord(A.r), g = G(A.y), u = E(d / .3); alpha(1 - d / .45, () => { st([[A.x - dir * hw, g - 34], [A.x - dir * hw + dir * 2 * hw * u, g - 14]], '#f2fff6', W(S, 3)); for (let i = 0; i < (S.low ? 3 : 6); i++) b309Twinkle(A.x - dir * hw + dir * 2 * hw * u * (i + 1) / (S.low ? 3 : 6), g - 20 - (i % 2) * 14, 7, '#f2fff6', mint); }); }
    if (d > .4 && d < 1.8) { const u = (d - .4) / 1.4, hw = chord(A.r), g = G(A.y); alpha(1 - u, () => { for (let i = 0; i < (S.low ? 3 : 5); i++) feather(A.x + (i / ((S.low ? 3 : 5) - 1) - .5) * 1.6 * hw + Math.sin(u * 6 + i) * 10, g - 90 + u * 80 - (i % 2) * 14, 16, Math.sin(u * 5 + i) * .8 + .4, mint, edge, W(S, 1.1)); }); }
  }

  // ---------------- 32 UPDRAFT ----------------
  const debris = (x, y, a, leaf, S) => rot(x, y, a, () => leaf ? poly([[0, -5], [3, 0], [0, 5], [-3, 0]], '#9fcf8a', '#e8f6ff', W(S, 1)) : poly([[-3, -2], [2, -3], [4, 1], [-1, 3]], '#8a7a64', '#e8f6ff', W(S, 1)));
  // 1: rising air column. Dust vortex walls stand at the true chord ends, inner vertical wind streaks flow up, debris and
  // leaves lift; impact = a dust skirt expanding along the floor to the chord. Lingering zones keep the walls, thinner.
  function updraft1(S) {
    const air = '#e8f6ff', dust = '#c9b79a';
    const zone = S.zone && S.now / 120 < S.zone.until ? S.zone : null;
    const list = S.areas.map(A => ({ ...A, d: sec(S, A) })).filter(A => A.d >= 0 && A.d < 1.2);
    if (zone && !list.length) list.push({ ...zone, d: 1.2, linger: true });
    for (const A of list) {
      const d = A.d, g = G(A.y), hw = chord(A.r), h = A.r * 1.35, ph = S.now / 120 * (reduceMotion ? 0 : 7), thin = A.linger ? .55 : 1, rise = A.linger ? 1 : E(d / .2);
      if (!A.linger && d < .3) alpha(1 - d / .3, () => { for (const s of [-1, 1]) poly([[A.x, g], [A.x + s * hw * E(d / .12), g - 6], [A.x + s * hw * E(d / .12) * .8, g - 16], [A.x + s * 20, g - 10]], dust, '#fff4e0', W(S, 1.2)); });
      const fadeK = thin * (A.linger ? 1 : 1 - clamp((d - .8) / .4, 0, 1));
      for (const s of [-1, 1]) { const ex = A.x + s * hw, L = [], R = [], core = [];
        for (let i = 0; i <= 14; i++) { const y = g - h * rise * i / 14, sw = Math.sin(i * .85 + ph) * 8 * s, wd = 7 + 7 * i / 14; L.push([ex + sw - wd, y]); R.push([ex + sw + wd, y]); core.push([ex + Math.sin(i * .85 + ph + Math.PI) * 6 * s, y]); }
        alpha(.42 * fadeK, () => poly([...L, ...R.reverse()], dust));
        alpha(fadeK, () => { st(L, '#8a7a64', W(S, 1.6)); st(core, air, W(S, 2.2)); });
        // Crown: the wall curls inward at the top, carrying debris over the zone.
        alpha(fadeK, () => { const top = g - h * rise, cx = ex - s * 14; st([[ex, top], [ex - s * 6, top - 14], [cx - s * 10, top - 16], [cx - s * 18, top - 6]], air, W(S, 2.6)); debris(cx - s * 22, top - 4, ph * 2, s > 0, S); });
        alpha(fadeK, () => b309Dust(ex, g - 2, 16, .3)); }
      const n = S.low ? 3 : 5; for (let i = 0; i < n; i++) { const x0 = A.x + (i / (n - 1) - .5) * 2 * hw * .62, y0 = g - ((ph * 20 + i * 41) % (h * .9)), pts = [];
        for (let j = 0; j <= 6; j++) pts.push([x0 + Math.sin(j * .9 + i + ph) * 5, y0 - j * 7]);
        alpha(.85 * fadeK * (1 - (g - y0) / h * .5), () => { st(pts, air, W(S, 2)); }); }
      for (let i = 0; i < (S.low ? 3 : 7); i++) { const x = A.x + Math.sin(i * 2.1 + ph * .3) * hw * .6, y = g - ((ph * 22 + i * 29) % h); alpha(thin, () => debris(x, y, ph + i, i % 2 === 0, S)); }
    }
  }
  // 2: gust bands. Long horizontal wind bands run from the caster through the area, chevrons ride them; at the far chord the
  // band hooks upward (the lift); debris is carried along the band.
  function updraft2(S) {
    const air = '#e8f6ff', dust = '#c9b79a';
    for (const A of S.areas) {
      const d = sec(S, A); if (d < 0 || d > 1.1) continue;
      const g = G(A.y), hw = chord(A.r), dir = Math.sign(A.x - S.ax) || S.face, x0 = Math.abs(A.x - S.ax) < 20 ? A.x - dir * hw * .2 : S.ax + dir * 20, x1 = A.x + dir * hw, u = E(d / .25), fade = clamp((d - .6) / .5, 0, 1);
      alpha(1 - fade, () => { for (let b = 0; b < (S.low ? 2 : 3); b++) { const y = g - 18 - b * 22, pts = []; for (let i = 0; i <= 16; i++) { const t = i / 16, x = lerp(x0, lerp(x0, x1, u), t); pts.push([x, y + Math.sin(t * 6 + b) * 4]); }
        const [hx, hy] = pts.at(-1); if (u > .9) pts.push([hx + dir * 10, hy - 14], [hx + dir * 4, hy - 30]); st(pts, b === 1 ? dust : air, W(S, b === 1 ? 4 : 2.4));
        for (let c = 0; c < 3; c++) { const t = ((d * 2.2 + c / 3 + b * .17) % 1), x = lerp(x0, lerp(x0, x1, u), t), yy = y + Math.sin(t * 6 + b) * 4; line(x - dir * 8, yy - 6, x, yy, air, W(S, 2)); line(x - dir * 8, yy + 6, x, yy, air, W(S, 2)); } }
        for (let i = 0; i < (S.low ? 3 : 6); i++) { const t = ((d * 1.8 + i / 6) % 1), x = lerp(x0, lerp(x0, x1, u), t); debris(x, g - 12 - (i % 3) * 20 - t * 10, d * 12 + i, i % 2 === 1, S); } });
    }
  }
  const TABLE = { 21: [barrage1, barrage2], 2: [seraph1, seraph2], 31: [updraft1, updraft2] };
  return S => { ctx.save(); try { TABLE[S.hero][S.variant - 1](S); } finally { ctx.restore(); } };
})();

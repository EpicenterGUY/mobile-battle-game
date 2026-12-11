// B311 concept sketches (test-only overlay, NOT runtime) for Lattice (32), Relaya (29) and Nexus (20). Drawn in world space
// through the engine's own helpers over a real cast by browser_b311_concept_sheet.py. Inputs come from the real cast only:
// every damage/heal area (team edge cue: tick, centre, radius), the caster/ally/enemy positions, the lattice point, the
// relay link, the drone (position, radius, destination, route, mode) and the corridor cue. Nothing here changes hit,
// damage, timing or range. Rhythm target = Rubel S "coagulation crystal": tell -> a solid, filled shape rises on the true
// range -> it breaks and leaves fragments. The true range is always read from the floor marks at the real chord ends.
// S = {hero, variant, now, areas:[{t,x,y,r}], cues:[{t,style,x,y,r,angle}], ax, ay, face, low, team, kind, state}
// state = {ally:{x,y}, enemy:{x,y}, caster:{x,y}, lattice, link, drone:{x,y,r,medical,dest,route,charge}}
window.B311 = (() => {
  const G = y => y + 28;
  const chord = r => Math.sqrt(Math.max(0, r * r - 28 * 28));
  // Real floor under an area and its true chord half-width there (same rule as the B309/B310 floor marks).
  const FL = A => { const gy = b309Ground({ x: A.x, y: A.y, r: A.r }); return gy > 0 ? [A.y + gy, b309Chord(A.r, gy)] : [G(A.y), chord(A.r)]; };
  const E = t => b309Ease(t);
  const sec = (S, A) => (S.now - A.t) / 120;
  const W = (S, w) => S.low ? w * 1.35 : w;
  const st = (pts, c, w) => b309Stroke(pts, c, w);
  const alpha = (k, fn) => { if (k <= 0) return; ctx.save(); ctx.globalAlpha *= clamp(k, 0, 1); try { fn(); } finally { ctx.restore(); } };
  const rot = (x, y, a, fn) => { ctx.save(); ctx.translate(x, y); ctx.rotate(a); try { fn(); } finally { ctx.restore(); } };
  const enemies = S => actors.filter(b => b.team !== S.team && b47Live(b));
  const allies = S => actors.filter(b => b.team === S.team && b47Live(b));
  const live = S => S.areas.map((A, i) => ({ ...A, i, d: sec(S, A) }));
  const hash = (i, j = 0) => { const v = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return v - Math.floor(v); };
  // Vertical gradient fill (c0 at y0 -> c1 at y1) for a polygon.
  const gpoly = (pts, y0, y1, c0, c1, edge, w) => {
    const g = ctx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, c0); g.addColorStop(1, c1);
    ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.closePath(); ctx.fillStyle = g; ctx.fill();
    if (edge) { ctx.strokeStyle = edge; ctx.lineWidth = b66FxWidth(w || 1.2); ctx.lineJoin = 'round'; ctx.stroke(); }
  };
  const glow = (S, pts, ink, w, hot) => { st(pts, ink + '55', W(S, w * 3.2)); st(pts, ink, W(S, w)); if (hot) st(pts, hot, W(S, w * .4)); };
  const tw = (x, y, s, col, edge) => b309Twinkle(x, y, s, col, edge);
  // True range on the floor: a short bright tick standing at each real chord end, joined by a faint floor line.
  const ends = (S, x, g, hw, ink, k, h = 12) => alpha(k, () => { st([[x - hw, g + 1], [x + hw, g + 1]], ink + '77', W(S, 1.4)); for (const s of [-1, 1]) { line(x + s * hw, g + 3, x + s * hw, g - h, '#0d1420', W(S, 5)); line(x + s * hw, g + 3, x + s * hw, g - h, ink, W(S, 2.4)); } });

  // ---------------- 33 LATTICE (apricot light projector) ----------------
  const LA = '#e3a98e', LW = '#fff1e6', LD = '#4a2f27', LG = 'rgba(227,169,142,', LH = '#ffd3b8';
  // A standing light wall at x (on the chord end): gradient sheet + lattice of rungs/braces + bright cap.
  const wall = (S, x, g, h, w, k, hot) => {
    if (h < 4) return;
    alpha(k, () => {
      gpoly([[x - w / 2, g], [x - w / 2, g - h], [x + w / 2, g - h - 4], [x + w / 2, g]], g - h, g, LG + '.08)', LG + (hot ? '.55)' : '.38)'));
      for (const s of [-1, 1]) glow(S, [[x + s * w / 2, g], [x + s * w / 2, g - h - (s > 0 ? 4 : 0)]], LA, 2, hot ? LW : null);
      const n = Math.max(2, Math.round(h / 20));
      for (let i = 1; i <= n; i++) { const y = g - h * i / n; line(x - w / 2, y, x + w / 2, y - 2, LA, W(S, 1.4)); if (!S.low) line(x - w / 2, y + h / n, x + w / 2, y - 2, LA + '99', W(S, 1)); if (i % 2 === 0) poly([[x, y - 3], [x + 3, y], [x, y + 3], [x - 3, y]], LW); }
      poly([[x - w / 2 - 3, g - h], [x, g - h - 9], [x + w / 2 + 3, g - h - 4], [x, g - h + 3]], hot ? LW : LH, LD, W(S, 1));
    });
  };
  // Faceted dome: filled translucent triangles between the chord ends (a beam canopy, never an arc).
  const dome = (S, x, g, hw, h, k, segs, hot) => {
    const pts = []; for (let i = 0; i <= segs; i++) { const t = Math.PI * i / segs; pts.push([x - Math.cos(t) * hw, g - Math.sin(t) * h]); }
    alpha(k, () => {
      for (let i = 0; i < segs; i++) { const [x0, y0] = pts[i], [x1, y1] = pts[i + 1], my = g - h * .25; alpha(i % 2 ? .55 : .8, () => gpoly([[x0, y0], [x1, y1], [(x0 + x1) / 2, my]], Math.min(y0, y1), my, LG + (hot ? '.5)' : '.32)'), LG + '.04)')); }
      glow(S, pts, LA, 2, hot ? LW : null);
      for (let i = 1; i < segs; i++) { const [px, py] = pts[i]; line(px, py, (px + x) / 2, g - h * .25, LA + '88', W(S, 1.1)); tw(px, py, 6, LW, LA); }
    });
  };
  // Grid tile fragment (after-beat): small filled square drifting up and turning.
  const tile = (S, x, y, s, a, k) => alpha(k, () => rot(x, y, a, () => { poly([[-s, -s], [s, -s], [s, s], [-s, s]], LG + '.45)', LA, W(S, 1.1)); line(-s, 0, s, 0, LW, W(S, .9)); line(0, -s, 0, s, LW, W(S, .9)); }));
  const floorGrid = (S, x, g, hw, k, hot) => alpha(k, () => {
    gpoly([[x - hw, g + 2], [x - hw + 10, g - 7], [x + hw - 10, g - 7], [x + hw, g + 2]], g - 7, g + 2, LG + '.05)', LG + (hot ? '.45)' : '.28)'));
    const n = S.low ? 6 : 12; for (let i = 0; i <= n; i++) { const xx = x - hw + 2 * hw * i / n; line(xx, g + 2, lerp(xx, x, .08), g - 7, LA + (i % 3 ? '88' : ''), W(S, i % 3 ? 1 : 1.6)); }
    glow(S, [[x - hw, g + 2], [x + hw, g + 2]], LA, 1.8, hot ? LW : null);
  });
  const cage = (S, b, k, u) => alpha(k, () => { const x = b.x, top = b.y - 58, s = 17 + 8 * (1 - u); gpoly([[x - s, b.y], [x - s, top], [x + s, top], [x + s, b.y]], top, b.y, LG + '.05)', LG + '.3)'); for (const q of [-1, 0, 1]) line(x + q * s, b.y, x + q * s, top, q ? LA : LW, W(S, q ? 2 : 1.4)); for (const y of [top, b.y - 30]) line(x - s, y, x + s, y, LA, W(S, 2)); tw(x + s, top, 7, LW, LA); });
  // 1: lattice beam walls. Tell = floor projector grid with nodes at the true chord ends; hit = two light walls stand on the
  // chord ends with a lit floor grid (S and the last Q beat add the faceted beam canopy), enemies inside get a light cage;
  // after = walls break into grid tiles that float up and fade. E corridor = two light rails with filled rung panels.
  function lattice1(S) {
    const st0 = S.state;
    if (S.kind === 'E') {
      const C = S.cues.find(c => c.style === 'b77bGrid'); if (!C) return;
      const d = (S.now - C.t) / 120; if (d < 0 || d > 1.3) return;
      const L = C.r, a = C.angle, k = 1 - clamp((d - .7) / .6, 0, 1), u = E(d / .18), hw = 46, x1 = -L + 2 * L * u;
      rot(C.x, C.y, a, () => alpha(k, () => {
        const n = S.low ? 6 : 12;
        for (let i = 0; i < n; i++) { const xa = -L + 2 * L * i / n, xb = xa + 2 * L / n; if (xa > x1) break; const br = d < .4 ? 1 - Math.abs(i / n - u) * 2 : .4; alpha(.25 + .45 * clamp(br, 0, 1), () => poly([[xa + 2, -hw + 3], [xb - 2, -hw + 3], [xb - 2, hw - 3], [xa + 2, hw - 3]], LG + '.35)')); line(xa, -hw, xa, hw, i % 2 ? LA + '88' : LW, W(S, i % 2 ? 1.1 : 1.6)); }
        for (const s of [-1, 1]) glow(S, [[-L, s * hw], [x1, s * hw]], LA, 2.2, LW);
        if (d < .25) alpha(1 - d / .25, () => poly([[x1 - 12, -hw - 10], [x1 + 18, 0], [x1 - 12, hw + 10]], LW, LA, W(S, 1.6)));
        if (d > .6) for (let i = 0; i < (S.low ? 4 : 9); i++) tile(S, -L + 2 * L * hash(i, 3), hash(i, 4) * 60 - 30 - (d - .6) * 70, 5, (d - .6) * 4 * (hash(i) - .5), 1 - (d - .6) / .7);
      }));
      for (const b of enemies(S)) if (d < 1 && bodyContact(C.x, C.y, b, Math.max(L, 46), a, .5)) cage(S, b, k, E(d / .2));
      return;
    }
    for (const A of live(S)) {
      const d = A.d; if (d < -.4 || d > 1.3) continue;
      const [g, hw] = FL(A), big = S.kind === 'S' || S.kind === 'Q' && A.i === S.areas.length - 1;
      if (d < 0) { const k = 1 + d / .4; floorGrid(S, A.x, g, hw, .55 * k, false); for (const s of [-1, 1]) { tw(A.x + s * hw, g - 6, 8 * k, LW, LA); wall(S, A.x + s * hw, g, 26 * k, 12, .45, false); } continue; }
      const rise = E(d / .12), brk = clamp((d - .55) / .6, 0, 1), k = 1 - brk, h = A.r * (big ? 1.0 : .72) * rise, hot = d < .14;
      floorGrid(S, A.x, g, hw, k, hot);
      for (const s of [-1, 1]) wall(S, A.x + s * hw, g, h * (1 - brk * .5), 16, k, hot);
      if (big) dome(S, A.x, g, hw, h * .95, k * E(d / .2), S.low ? 4 : 6, hot);
      if (hot) alpha(1 - d / .14, () => { for (const s of [-1, 1]) glow(S, [[A.x + s * hw, g - h], [A.x, g - h * 1.15]], LW, 2.4); tw(A.x, g - h * 1.15, 16, LW, LA); });
      if (brk > 0) for (let i = 0; i < (S.low ? 6 : 14); i++) { const s = i % 2 ? 1 : -1, x0 = A.x + s * hw + (hash(i) - .5) * 20; tile(S, x0 + s * brk * 18 * hash(i, 1), g - h * hash(i, 2) - brk * 40 * (.5 + hash(i, 5)), 3 + 3 * hash(i, 6), brk * 3 * (hash(i, 7) - .5), 1 - brk); }
      for (const b of enemies(S)) if (bodyContact(A.x, A.y, b, A.r) && d < .9) cage(S, b, 1 - d / .9, E(d / .15));
    }
    if (st0.lattice) { const P = st0.lattice, y = G(P.y); alpha(.9, () => { line(P.x, y, P.x, y - 20, LA, W(S, 2)); tw(P.x, y - 24, 8, LW, LA); }); }
  }
  // 2: lattice net. Tell = the net's diamond shadow on the floor across the true chord; hit = a filled diamond-mesh net drops
  // from above and its weight pins slam into the chord ends; after = the net pulls in onto caught enemies as a glowing knot
  // and the rest of the mesh unravels into threads.
  const mesh = (S, x, g, hw, top, k, tight, hot) => alpha(k, () => {
    const n = S.low ? 5 : 8, rows = 3, P = [];
    for (let r = 0; r <= rows; r++) { P[r] = []; for (let i = 0; i <= n; i++) { const t = i / n, sag = Math.sin(t * Math.PI) * 10 * (r / rows), xx = x - hw + 2 * hw * t; P[r].push([lerp(xx, x, tight * (1 - r / rows * .4)), lerp(top, g, r / rows) + sag]); } }
    for (let r = 0; r < rows; r++) for (let i = 0; i < n; i++) if ((i + r) % 2 === 0) { const a = P[r][i], b = P[r][i + 1], c = P[r + 1][i + 1], dd = P[r + 1][i]; alpha(hot ? .34 : .2, () => poly([[(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], [(b[0] + c[0]) / 2, (b[1] + c[1]) / 2], [(c[0] + dd[0]) / 2, (c[1] + dd[1]) / 2], [(dd[0] + a[0]) / 2, (dd[1] + a[1]) / 2]], LA)); }
    for (let i = 0; i <= n; i++) glow(S, P.map(row => row[i]), LA, 1.3, i % 2 ? null : LW);
    for (let r = 0; r <= rows; r++) glow(S, P[r], LA, r === 0 ? 2 : 1.2, r === 0 ? LW : null);
    for (const r of [0, rows]) for (const i of [0, n]) poly([[P[r][i][0] - 5, P[r][i][1]], [P[r][i][0], P[r][i][1] - 6], [P[r][i][0] + 5, P[r][i][1]], [P[r][i][0], P[r][i][1] + 6]], LW, LD, W(S, 1));
  });
  const knot = (S, b, k, u) => alpha(k, () => { const x = b.x, y = b.y - 30; for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3 + u; glow(S, [[x + Math.cos(a) * 30 * (1 - u * .4), y + Math.sin(a) * 34 * (1 - u * .4)], [x, y]], LA, 1.4); } poly([[x - 10, y], [x, y - 12], [x + 10, y], [x, y + 12]], LG + '.6)', LW, W(S, 1.4)); tw(x, y, 12 * (1 - u * .5), LW, LA); });
  function lattice2(S) {
    if (S.kind === 'E') {
      const C = S.cues.find(c => c.style === 'b77bGrid'); if (!C) return; const d = (S.now - C.t) / 120; if (d < 0 || d > 1.3) return;
      const u = E(d / .2), k = 1 - clamp((d - .7) / .6, 0, 1);
      rot(C.x, C.y, C.angle, () => alpha(k, () => { const x1 = -C.r + 2 * C.r * u; for (const s of [-1, 1]) glow(S, [[-C.r, s * 46], [x1, s * 46 * (1 - .3 * u)]], LA, 1.6, LW); for (let i = 0; i < (S.low ? 5 : 9); i++) { const x = -C.r + (x1 + C.r) * i / (S.low ? 4 : 8); line(x - 10, -40, x + 10, 40, LA, W(S, 1.3)); line(x - 10, 40, x + 10, -40, LA, W(S, 1.3)); } poly([[x1 - 8, -12], [x1 + 10, 0], [x1 - 8, 12]], LW, LA, W(S, 1.4)); }));
      for (const b of enemies(S)) if (d < 1.1 && bodyContact(C.x, C.y, b, Math.max(C.r, 46), C.angle, .5)) knot(S, b, k, E(d / .5));
      return;
    }
    for (const A of live(S)) {
      const d = A.d; if (d < -.4 || d > 1.3) continue; const [g, hw] = FL(A);
      if (d < 0) { const k = 1 + d / .4; alpha(.5 * k, () => mesh(S, A.x, g + 2, hw, g - 6, 1, 0, false)); ends(S, A.x, g, hw, LA, .7 * k); continue; }
      const drop = E(d / .13), brk = clamp((d - .5) / .6, 0, 1), top = lerp(g - A.r * 1.5, g - A.r * .7, drop), hot = d < .15;
      mesh(S, A.x, g, hw, top, 1 - brk, brk * .5, hot);
      for (const s of [-1, 1]) alpha(1 - brk, () => { const x = A.x + s * hw; poly([[x - 7, g - 10], [x + 7, g - 10], [x, g + 3]], LW, LD, W(S, 1.2)); if (d < .3) b309Dust(x, g, 10, d / .3); });
      if (brk > 0 && !S.low) for (let i = 0; i < 8; i++) { const x = A.x - hw + 2 * hw * hash(i, 8), y = lerp(top, g, hash(i, 9)) + brk * 20; alpha(1 - brk, () => st([[x, y], [x + 6 * (hash(i) - .5), y + 14], [x + 3, y + 26]], LA, W(S, 1.1))); }
      for (const b of enemies(S)) if (bodyContact(A.x, A.y, b, A.r) && d < 1.1) knot(S, b, 1 - clamp((d - .7) / .4, 0, 1), E(d / .5));
    }
  }

  // ---------------- 30 RELAYA (pink relay transmitter, aid mint) ----------------
  const RP = '#e1a6e6', RW = '#fff0ff', RD = '#4b2d52', AID = '#98e4cb', RG = 'rgba(225,166,230,';
  // A wide flowing ribbon from a to b: filled band with a travelling twist, bright edge and relay chips riding it.
  const ribbon = (S, x0, y0, x1, y1, ph, k, chips, ink = RP, wide = 1) => {
    const L = Math.hypot(x1 - x0, y1 - y0); if (L < 6) return;
    const n = Math.max(10, Math.round(L / 10)), nx = -(y1 - y0) / L, ny = (x1 - x0) / L, A = [], B = [];
    for (let i = 0; i <= n; i++) { const t = i / n, arch = Math.sin(t * Math.PI) * 16 * wide, tw0 = Math.cos(t * 10 - ph * 7) * 6 * wide * Math.sin(t * Math.PI) + 1.5, mid = arch * .6 + Math.sin(t * 6 - ph * 5) * 5; A.push([lerp(x0, x1, t) + nx * (mid + tw0), lerp(y0, y1, t) + ny * (mid + tw0) - arch * .5]); B.push([lerp(x0, x1, t) + nx * (mid - tw0), lerp(y0, y1, t) + ny * (mid - tw0) - arch * .5]); }
    alpha(.45 * k, () => poly([...A, ...B.slice().reverse()], ink + 'aa'));
    alpha(k, () => { st(A, ink, W(S, 1.6)); st(A, RW, W(S, .6)); st(B, ink + 'cc', W(S, 1.1)); for (let c = 0; c < chips; c++) { const t = (ph * .9 + c / chips) % 1, i = Math.min(n, Math.round(t * n)), [x, y] = A[i]; poly([[x - 5, y], [x, y - 5], [x + 5, y], [x, y + 5]], RW, ink, W(S, 1.2)); } });
  };
  const coil = (S, x, y, k, ink, u) => alpha(k, () => { for (let i = 0; i < 2; i++) { const yy = y - 14 - i * 20, w = 20 + 6 * (1 - u); const P = [[x - w, yy + 6], [x - w * .3, yy - 2], [x + w * .4, yy + 3], [x + w, yy - 6]]; st(P, ink + '55', W(S, 7)); st(P, ink, W(S, 2.4)); st(P, '#f3fff9', W(S, .8)); } tw(x + 16, y - 52, 9, '#f3fff9', ink); });
  const petal = (S, x, y, a, s, ink, k) => alpha(k, () => rot(x, y, a, () => poly([[-s, 0], [-s * .2, -s * .45], [s, 0], [-s * .2, s * .45]], ink, RD, W(S, .9))));
  // 1: relay ribbon. Tell = a thin ribbon thread from caster to the pulse point with floor dashes to the chord ends; hit = the
  // wide ribbon snaps taut, hits the floor and runs as two filled ribbon tails exactly to the chord ends (bow tips); allies
  // inside get a mint coil, enemies a pink whip crack; after = the ribbon frays into petals that drift and fade.
  function relaya1(S) {
    const st0 = S.state, ph = S.now / 120, caster = actors[0], t0 = st0.link || st0.ally;
    if ((S.kind === 'S' || S.kind === 'E') && t0) ribbon(S, caster.x, caster.y - 34, t0.x, t0.y - 6, ph, .8, S.low ? 2 : 4, RP, .8);
    for (const A of live(S)) {
      const d = A.d; if (d < -.5 || d > 1.3) continue; const [g, hw] = FL(A);
      if (d < 0) { const k = 1 + d / .5; alpha(.6 * k, () => glow(S, [[caster.x, caster.y - 34], [A.x, A.y]], RP, 1)); ends(S, A.x, g, hw * k, RP, .7 * k, 8); continue; }
      const brk = clamp((d - .45) / .7, 0, 1), k = 1 - brk, u = E(d / .2), hot = d < .14;
      if (Math.hypot(A.x - caster.x, A.y - caster.y) > 30) ribbon(S, caster.x, caster.y - 34, A.x, A.y, ph, k, S.low ? 2 : 4, RP, 1.1);
      alpha(k, () => { for (const s of [-1, 1]) { const T = [], B = []; for (let i = 0; i <= 12; i++) { const t = i / 12, wv = Math.sin(t * 8 - ph * 9) * 4 * (1 - t), wd = 7 * (1 - t * .7); T.push([A.x + s * hw * u * t, g - 3 - wv - wd]); B.push([A.x + s * hw * u * t, g - 3 - wv + 2]); }
        poly([...T, ...B.reverse()], RG + (hot ? '.85)' : '.6)')); st(T, RP, W(S, 2)); st(T, RW, W(S, .8));
        const ex = A.x + s * hw * u; poly([[ex, g - 12], [ex + s * 11, g - 4], [ex, g + 3], [ex + s * 4, g - 4]], RW, RP, W(S, 1.3)); } });
      if (hot) alpha(1 - d / .14, () => { tw(A.x, A.y - 6, 22, RW, RP); b309Dust(A.x, g, 14, d / .14); });
      for (const b of allies(S)) if (bodyContact(A.x, A.y, b, A.r)) coil(S, b.x, b.y, k * E(d / .15), AID, u);
      for (const b of enemies(S)) if (bodyContact(A.x, A.y, b, A.r) && d < .5) alpha(1 - d / .5, () => { const P = [[b.x - 26, b.y - 56], [b.x - 6, b.y - 32], [b.x + 6, b.y - 40], [b.x + 26, b.y - 12]]; st(P, RP + '66', W(S, 8)); st(P, RW, W(S, 3)); for (let i = 0; i < 4; i++) petal(S, b.x + 26 + i * 6, b.y - 12 - i * 7, i, 6, RW, 1); });
      if (brk > 0) for (let i = 0; i < (S.low ? 6 : 14); i++) { const t = hash(i, 11), x = A.x + (t * 2 - 1) * hw, y = g - 8 - brk * (20 + 40 * hash(i, 12)); petal(S, x + Math.sin(brk * 6 + i) * 8, y, brk * 5 + i, 5 + 3 * hash(i, 13), i % 3 ? RP : RW, 1 - brk); }
    }
  }
  // 2: relay towers. Tell = a small crystal pylon grows at the pulse point; hit = the pylon fires a filled tapered beam
  // column and signal bars ripple along the floor out to the true chord ends; chevron signals run caster -> pylon;
  // after = the pylon cracks into shards and the floor bars collapse inward.
  function relaya2(S) {
    const caster = actors[0], st0 = S.state, ph = S.now / 120;
    const pylon = (x, g, hgt, k, hot, crack) => alpha(k, () => {
      const h = 56 * hgt; if (h < 3) return;
      const P = [[x - 11, g], [x - 6, g - h * .7], [x, g - h], [x + 6, g - h * .7], [x + 11, g]];
      if (crack > 0) { for (let i = 0; i < 5; i++) { const a = -Math.PI / 2 + (i - 2) * .5, r = crack * 34; rot(x + Math.cos(a) * r, g - h * .55 + Math.sin(a) * r + crack * crack * 30, crack * 4 * (i - 2), () => poly([[-4, 6], [0, -8], [4, 6]], i % 2 ? RP : RW, RD, W(S, 1))); } return; }
      gpoly(P, g - h, g, hot ? RW : '#f6c9f8', RD, RP, 1.6); line(x, g - h, x, g - 6, RW + 'cc', W(S, 1.2)); line(x - 6, g - h * .7, x + 6, g - h * .7, RW, W(S, 1)); tw(x, g - h - 4, hot ? 12 : 7, RW, RP);
    });
    const sig = (x0, y0, x1, y1, k) => alpha(k, () => { const L = Math.hypot(x1 - x0, y1 - y0), n = Math.max(2, Math.round(L / 28)), a = Math.atan2(y1 - y0, x1 - x0); for (let i = 1; i < n; i++) { const t = (i / n + ph * .7) % 1, x = lerp(x0, x1, t), y = lerp(y0, y1, t); rot(x, y, a, () => { poly([[-6, -7], [2, 0], [-6, 7], [-2, 0]], RP, RD, W(S, 1)); }); } });
    const t0 = st0.link || st0.ally; if ((S.kind === 'S' || S.kind === 'E') && t0) { pylon(t0.x, G(t0.y), 1, .9, false, 0); sig(caster.x, caster.y - 60, t0.x, G(t0.y) - 56, .8); }
    for (const A of live(S)) {
      const d = A.d; if (d < -.5 || d > 1.3) continue; const [g, hw] = FL(A);
      if (d < 0) { const k = 1 + d / .5; pylon(A.x, g, k, .7, false, 0); ends(S, A.x, g, hw, RP, .6 * k, 8); continue; }
      const brk = clamp((d - .5) / .6, 0, 1), k = 1 - brk, u = E(d / .2), hot = d < .15;
      pylon(A.x, g, 1, brk > 0 ? 1 - brk : 1, hot, brk);
      if (d < .45) alpha(1 - d / .45, () => { const top = g - 60 - 150 * u; line(A.x, g - 58, A.x, top, RW + '99', W(S, 1.2)); const n = S.low ? 4 : 7; for (let i = 0; i < n; i++) { const t = (i / n + d * 2.2) % 1, y = lerp(g - 62, top, t), w = 14 * (1 - t * .55); alpha(1 - t * .8, () => poly([[A.x - w, y + 6], [A.x, y - 4], [A.x + w, y + 6], [A.x + w * .6, y + 8], [A.x, y + 2], [A.x - w * .6, y + 8]], i % 2 ? RP : RW, RD, W(S, .9))); } });
      alpha(k, () => { const n = S.low ? 4 : 7; for (const s of [-1, 1]) for (let i = 1; i <= n; i++) { const t = i / n, x = A.x + s * hw * t * (1 - brk * .4), on = u * n >= i, hh = (on ? 14 : 4) * (1 - t * .45) * (1 + Math.sin(ph * 14 - i) * .2); if (!on) continue; poly([[x - 2.5, g], [x - 2.5, g - hh], [x + 2.5, g - hh], [x + 2.5, g]], i === n ? RW : RP, RD, W(S, .8)); }
        glow(S, [[A.x - hw * u, g + 1], [A.x + hw * u, g + 1]], RP, 1.4); });
      if (Math.abs(A.x - caster.x) > 40) sig(caster.x, caster.y - 60, A.x, g - 60, k * .8);
      for (const b of allies(S)) if (bodyContact(A.x, A.y, b, A.r) && d < .8) alpha(1 - d / .8, () => { for (let i = 0; i < 3; i++) { const y = b.y - 20 - i * 14 - d * 30; line(b.x - 8, y, b.x + 8, y, AID, W(S, 2.4)); } tw(b.x, b.y - 66, 9, '#f3fff9', AID); });
    }
  }

  // ---------------- 21 NEXUS (command drone) ----------------
  const NG = '#9ed4b1', NW = '#effff4', ND = '#203a30', HOT = '#ff8f7d', MED = '#8ff0b8';
  const rgba = (hex, a) => { const v = parseInt(hex.slice(1), 16); return `rgba(${v >> 16},${v >> 8 & 255},${v & 255},${a})`; };
  const drone = (S, x, y, a, ink) => rot(x, y, a, () => { poly([[-13, -4], [-5, -8], [9, -6], [14, 0], [9, 6], [-5, 8], [-13, 4]], ND, ink, W(S, 1.5)); poly([[-3, -4], [6, -3], [9, 0], [6, 3], [-3, 4]], ink + '88'); line(-17, -10, -7, -10, ink, W(S, 1.8)); line(-17, 10, -7, 10, ink, W(S, 1.8)); circle(7, 0, W(S, 2.4), NW); });
  const bracket = (S, x, y, s, ink) => { for (const [dx, dy] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) poly([[x + dx * s, y + dy * s], [x + dx * (s - 9), y + dy * s], [x + dx * (s - 9), y + dy * (s - 3)], [x + dx * (s - 3), y + dy * (s - 3)], [x + dx * (s - 3), y + dy * (s - 9)], [x + dx * s, y + dy * (s - 9)]], ink, ND, W(S, 1)); };
  const cross = (S, x, y, s, ink) => poly([[x - s * .3, y - s], [x + s * .3, y - s], [x + s * .3, y - s * .3], [x + s, y - s * .3], [x + s, y + s * .3], [x + s * .3, y + s * .3], [x + s * .3, y + s], [x - s * .3, y + s], [x - s * .3, y + s * .3], [x - s, y + s * .3], [x - s, y - s * .3], [x - s * .3, y - s * .3]], ink, ND, W(S, 1.2));
  // Scan cone: a filled trapezoid from the drone to the floor spanning exactly the true chord, with a sweeping scan line.
  const cone = (S, D, x, g, hw, ink, k, sweep, hot) => alpha(k, () => {
    gpoly([[D.x - 8, D.y + 6], [D.x + 8, D.y + 6], [x + hw, g], [x - hw, g]], D.y, g, rgba(ink, .03), rgba(ink, hot ? .32 : .18));
    for (const s of [-1, 1]) glow(S, [[D.x + s * 8, D.y + 6], [x + s * hw, g]], ink, 1.2);
    const t = sweep % 1, y = lerp(D.y + 6, g, t), w = lerp(8, hw, t); glow(S, [[lerp(D.x, x, t) - w, y], [lerp(D.x, x, t) + w, y]], ink, 1.6, NW);
    gpoly([[x - hw, g + 2], [x - hw, g - 6], [x + hw, g - 6], [x + hw, g + 2]], g - 6, g + 2, rgba(ink, 0), rgba(ink, .5));
    for (const s of [-1, 1]) { line(x + s * hw, g + 3, x + s * hw, g - 16, ND, W(S, 5)); line(x + s * hw, g + 3, x + s * hw, g - 16, ink, W(S, 2.4)); poly([[x + s * hw, g - 18], [x + s * (hw - 6), g - 24], [x + s * (hw + 6), g - 24]], NW, ink, W(S, 1)); }
  });
  const route = (S, D, from) => { const path = [from, ...(D.route || []).map(p => [p.x, p.y]), ...(D.dest ? [[D.dest.x, D.dest.y]] : [[D.x, D.y]])]; alpha(.9, () => { ctx.setLineDash([7, 6]); ctx.lineDashOffset = -S.now * .5; st(path, ND, W(S, 4)); st(path, NG, W(S, 1.8)); ctx.setLineDash([]); path.slice(1).forEach(([x, y], i) => { poly([[x - 6, y], [x, y - 6], [x + 6, y], [x, y + 6]], i === path.length - 2 ? NW : ND, NG, W(S, 1.3)); if (i === path.length - 2) tw(x, y - 12, 7, NW, NG); }); }); };
  // 1: command route. The dashed waypoint route runs caster -> drone destination; the drone projects a scan cone that lands
  // exactly on the true chord (persistent field = faint cone, pulse = bright cone with a sweeping scan line); attack = red
  // corner brackets lock onto every enemy inside, medical = mint crosses drop onto allies; after = the cone folds back up into
  // the drone and the lock brackets fly apart.
  function nexus1(S) {
    const st0 = S.state, D = st0.drone, caster = actors[0], med = D?.medical, ink = med ? MED : HOT;
    if (!D) return;
    route(S, D, [caster.x, caster.y - 40]);
    const hov = 52, dep = S.kind === 'S' ? E(clamp(S.now / 30, 0, 1)) : 1;
    if (S.kind === 'S' && S.now < 18) alpha(1 - S.now / 18, () => { tw(D.x, D.y - hov, 20, NW, NG); line(D.x, D.y - hov, D.x, D.y + 20, NW, W(S, 2)); });
    const P = live(S).filter(A => A.d >= -.3 && A.d < 1.1).at(-1);
    if (!P) { const [fg, fh] = FL({ x: D.x, y: D.y, r: D.r || 135 }); cone(S, { x: D.x, y: D.y - hov }, D.x, fg, fh * dep, med ? MED : NG, .55, S.now / 90, false); }
    const dy = -hov + (P ? -14 * clamp(1 - Math.abs(P.d) / .2, 0, 1) : 0);
    drone(S, D.x, D.y + dy, 0, ink);
    if (!P) return;
    const A = P, d = A.d, [g, hw] = FL(A), fold = clamp((d - .45) / .5, 0, 1), k = d < 0 ? .5 * (1 + d / .3) : 1;
    const DD = { x: D.x, y: D.y + dy };
    if (d < 0) { cone(S, DD, A.x, g, hw * (1 + d), ink, k, S.now / 40, false); return; }
    cone(S, DD, lerp(A.x, D.x, fold), lerp(g, D.y + 10, fold), hw * (1 - fold * .9), ink, 1 - fold * .7, d * 2.5, d < .15);
    if (d < .15) alpha(1 - d / .15, () => tw(D.x, D.y + dy + 10, 18, NW, ink));
    if (!med) for (const b of enemies(S)) if (bodyContact(A.x, A.y, b, A.r)) alpha(1 - clamp((d - .6) / .4, 0, 1), () => bracket(S, b.x, b.y - 28, 24 + 10 * (1 - E(d / .18)) + fold * 16, HOT));
    if (med || S.kind === 'Q') for (const b of allies(S)) if (bodyContact(A.x, A.y, b, A.r)) alpha(1 - fold, () => { const y = lerp(D.y + dy + 10, b.y - 66, E(d / .3)); cross(S, b.x, y, 9, MED); glow(S, [[b.x, y + 10], [b.x, b.y - 58]], MED, 1); });
  }
  // 2: drone flight. The single drone splits into a three-drone formation: field = line astern holding over the zone,
  // attack pulse = wedge dives and fires three strafe beams that hit the floor at the two true chord ends and the centre
  // (impact chevrons + dust), medical = level line dropping three supply pods on the same marks; after = re-merge.
  function nexus2(S) {
    const st0 = S.state, D = st0.drone, med = D?.medical, ink = med ? MED : HOT; if (!D) return;
    const P = live(S).filter(A => A.d >= -.25 && A.d < 1).at(-1), d = P ? P.d : 9;
    const spread = P ? E(clamp((d + .25) / .25, 0, 1)) * (1 - clamp((d - .55) / .4, 0, 1)) : .35;
    const off = med ? [[-30, 0], [0, -6], [30, 0]] : [[-26, -16], [0, 8], [26, -16]];
    if (!P) { const [g, hw] = FL({ x: D.x, y: D.y, r: D.r || 135 }); alpha(.6, () => { for (const s of [-1, 0, 1]) { const x = D.x + s * hw; ctx.setLineDash([4, 6]); st([[D.x + s * 30 * spread, D.y - 44], [x, g]], med ? MED : NG, W(S, 1.2)); ctx.setLineDash([]); poly([[x - 6, g], [x, g - 7], [x + 6, g]], med ? MED : NG, ND, W(S, 1)); } }); }
    off.forEach(([ox, oy], i) => {
      const x = D.x + ox * spread, y = D.y - 52 + oy * spread - 16 * spread; drone(S, x, y, med ? 0 : (i - 1) * .25 * spread, ink);
      if (!P || d < 0 || d >= .6) return;
      const [g, hw] = FL(P), tx = P.x + (i - 1) * hw, k = 1 - d / .6;
      alpha(k, () => {
        if (med) { const py = lerp(y + 10, g - 8, E(d / .35)); line(tx, py - 10, x, y + 8, MED + '88', W(S, 1)); poly([[tx - 7, py - 7], [tx + 7, py - 7], [tx + 7, py + 7], [tx - 7, py + 7]], MED, ND, W(S, 1.2)); line(tx - 4, py, tx + 4, py, NW, W(S, 1.8)); line(tx, py - 4, tx, py + 4, NW, W(S, 1.8)); if (d > .3) tw(tx, g - 10, 10 * k, NW, MED); }
        else { if (d < .2) glow(S, [[x, y + 6], [tx, g]], HOT, 2.4, NW); poly([[tx - 10, g], [tx, g - 12], [tx + 10, g]], HOT, ND, W(S, 1.2)); b309Dust(tx, g, 11, clamp(d / .6, 0, 1)); if (d < .12) tw(tx, g - 8, 16, NW, HOT); }
      });
    });
  }
  const TABLE = { 32: [lattice1, lattice2], 29: [relaya1, relaya2], 20: [nexus1, nexus2] };
  return S => { ctx.save(); try { TABLE[S.hero][S.variant - 1](S); } finally { ctx.restore(); } };
})();

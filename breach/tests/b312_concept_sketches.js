// B312 concept sketches (test-only overlay, NOT runtime) for Cantor (23), Anchor (27) and Trigon (41). Drawn in world space
// through the engine's own helpers over a real cast by browser_b312_concept_sheet.py. Inputs come from the real cast only:
// every damage/heal area (team edge cue: tick, centre, radius), the FX cues the cast emitted (tick, style, position), the
// caster/ally/enemy positions, Cantor's note order before the cast, the Anchor stake and the Trigon prisms. Nothing here
// changes hit, damage, timing or range. Rhythm target = Rubel S "coagulation crystal": tell -> a solid shape rises on the
// true range -> it breaks and leaves fragments. The true range is always read from marks at the real floor chord ends
// (radial areas) or at the real path edges (Trigon links, half-width 30).
// S = {hero, variant, now, areas:[{t,x,y,r}], cues:[{t,kind,style,x,y,x2,y2,r}], ax, ay, face, low, team, kind, state}
// state = {ally, enemy, caster, pre:{notes, beats}, stake:{x,y,r}|null, prisms:[{x,y}]}
window.B312 = (() => {
  const G = y => y + 28;
  const chord = r => Math.sqrt(Math.max(0, r * r - 28 * 28));
  const FL = A => { const gy = b309Ground({ x: A.x, y: A.y, r: A.r }); return gy > 0 ? [A.y + gy, b309Chord(A.r, gy)] : [G(A.y), chord(A.r)]; };
  const E = t => b309Ease(clamp(t, 0, 1));
  const sec = (S, A) => (S.now - A.t) / 120;
  const W = (S, w) => S.low ? w * 1.35 : w;
  const st = (pts, c, w) => b309Stroke(pts, c, w);
  const alpha = (k, fn) => { if (k <= 0) return; ctx.save(); ctx.globalAlpha *= clamp(k, 0, 1); try { fn(); } finally { ctx.restore(); } };
  const rot = (x, y, a, fn) => { ctx.save(); ctx.translate(x, y); ctx.rotate(a); try { fn(); } finally { ctx.restore(); } };
  const enemies = S => actors.filter(b => b.team !== S.team && b47Live(b));
  const allies = S => actors.filter(b => b.team === S.team && b47Live(b));
  // Real areas: team edge cues when the cast emits them; otherwise (Anchor E pull, Q beats) the cast's own range cues, which
  // carry the real centre, radius and tick.
  const RANGE_CUE = /^(b249Plant|b249Pull|b249Quake|b66CantorAid|b66CantorAttack)$/;
  const areasOf = S => S.areas.length ? S.areas : S.cues.filter(c => RANGE_CUE.test(c.style) && c.r > 40);
  const live = S => areasOf(S).map((A, i) => ({ ...A, i, d: sec(S, A) }));
  const hash = (i, j = 0) => { const v = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return v - Math.floor(v); };
  const gpoly = (pts, y0, y1, c0, c1, edge, w) => {
    const g = ctx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, c0); g.addColorStop(1, c1);
    ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.closePath(); ctx.fillStyle = g; ctx.fill();
    if (edge) { ctx.strokeStyle = edge; ctx.lineWidth = b66FxWidth(w || 1.2); ctx.lineJoin = 'round'; ctx.stroke(); }
  };
  const glow = (S, pts, ink, w, hot) => { st(pts, ink + '55', W(S, w * 3.2)); st(pts, ink, W(S, w)); if (hot) st(pts, hot, W(S, w * .4)); };
  const tw = (x, y, s, col, edge) => b309Twinkle(x, y, s, col, edge);
  const team = S => S.team === me?.team ? '#a6ecff' : '#ff998b';
  const post = (S, x, g, h, ink) => { line(x, g + 3, x, g - h, '#0d1420', W(S, 5)); line(x, g + 3, x, g - h, ink, W(S, 2.4)); };
  // The area a sketch is drawing right now: the newest real area that has started (or starts within `lead` s).
  const cur = (S, lead = .3, tail = 1.1) => live(S).filter(A => A.d >= -lead && A.d < tail);
  const ell = (x, y, rx, ry, a, fill, edge, w) => { ctx.beginPath(); ctx.ellipse(x, y, rx, ry, a, 0, TAU); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (edge) { ctx.strokeStyle = edge; ctx.lineWidth = b66FxWidth(w || 1.2); ctx.stroke(); } };

  // ---------------- 24 CANTOR (resonance tuning fork) ----------------
  const CG = '#8cdbc0', CA = '#f3b28b', CS = '#a7efcb', CW = '#f4fffb', CD = '#1d3a33';
  const voiceInk = v => v === 'A' ? CA : v === 'S' ? CS : CG;
  // Attack voice = sharp eighth note (filled head, stem, flag); support voice = round whole note (open head).
  const eighth = (S, x, y, s, ink) => { ell(x, y, s * .62, s * .42, -.45, ink, CD, W(S, 1)); line(x + s * .55, y - 1, x + s * .55, y - s * 2.6, CD, W(S, 3.2)); line(x + s * .55, y - 1, x + s * .55, y - s * 2.6, ink, W(S, 1.6)); st([[x + s * .55, y - s * 2.6], [x + s * 1.4, y - s * 1.7], [x + s * 1.2, y - s * 1.1]], ink, W(S, 1.6)); };
  const whole = (S, x, y, s, ink) => { ell(x, y, s * .75, s * .5, 0, CD + 'cc', ink, W(S, 2)); ell(x, y, s * .26, s * .42, .6, CD, null); };
  const note = (S, v, x, y, s) => v === 'S' ? whole(S, x, y, s, CS) : v === 'A' ? eighth(S, x, y, s, CA) : (eighth(S, x - s * .7, y, s * .8, CA), whole(S, x + s * .8, y + 2, s * .8, CS));
  // Voice of a real area: S = attack note (A), E = support note (S), Q stage i = the note the player stored in that order.
  const voiceOf = (S, A) => S.kind === 'S' ? 'A' : S.kind === 'E' ? 'S' : (S.state.pre.notes[A.i] || 'M');
  // 1: staff wave. Five staff lines unroll across the true floor chord and ripple; the chord ends are double bar lines in the
  // team colour. Enemies inside get a sharp eighth note popping over the head, allies a round whole note; Q writes the stored
  // note order above the staff and lights the note of the current beat. After: lines go slack and notes drift up and fade.
  function staff(S, x, g, hw, u, ink, amp, ph, k, dash) {
    alpha(k, () => {
      const n = S.low ? 3 : 5, gap = S.low ? 13 : 9;
      if (dash) ctx.setLineDash([5, 5]);
      for (let j = 0; j < n; j++) {
        const pts = []; for (let i = 0; i <= 16; i++) { const t = -1 + i / 8, xx = x + hw * u * t; pts.push([xx, g - 10 - j * gap + amp * Math.sin(ph + t * 7 + j * .5) * (1 - t * t)]); }
        st(pts, CD, W(S, 3.2)); st(pts, j === 2 ? CW : ink, W(S, j === 2 ? 1.5 : 1.2));
      }
      ctx.setLineDash([]);
      if (u > .85) { const h = 14 + (n - 1) * gap; for (const s of [-1, 1]) { post(S, x + s * hw, g, h, team(S)); line(x + s * (hw - 5), g - 6, x + s * (hw - 5), g - h, ink, W(S, 1.2)); } }
    });
  }
  function cantor1(S) {
    const P = cur(S); if (!P.length) return;
    for (const A of P) {
      const [g, hw] = FL(A), d = A.d, v = voiceOf(S, A), ink = voiceInk(v);
      if (d < 0) { staff(S, A.x, g, hw, E(1 + d / .3), ink, 0, 0, .55, true); continue; }
      const u = E(d / .18), slack = clamp((d - .45) / .5, 0, 1), amp = (S.low ? 3 : 6) * (1 - E(d / .5)) + slack * 4;
      staff(S, A.x, g + slack * 6, hw, u, ink, amp, d * 26, 1 - slack, false);
      if (d < .12) alpha(1 - d / .12, () => tw(A.x, g - 30, 22, CW, ink));
      const pop = E(d / .25), fade = 1 - clamp((d - .55) / .45, 0, 1);
      if (v !== 'S') for (const b of enemies(S)) if (bodyContact(A.x, A.y, b, A.r)) alpha(fade, () => { const y = lerp(g - 30, b.y - 74, pop); eighth(S, b.x + 4, y, 9, CA); if (d < .2) tw(b.x, b.y - 30, 12, CW, CA); });
      if (v !== 'A') for (const b of allies(S)) if (bodyContact(A.x, A.y, b, A.r)) alpha(fade, () => { const y = lerp(g - 30, b.y - 74, pop); whole(S, b.x, y, 10, CS); });
      if (slack > 0) alpha((1 - slack) * .9, () => { for (let i = 0; i < (S.low ? 3 : 6); i++) { const x = A.x + (hash(i, 3) * 2 - 1) * hw * .9, y = g - 16 - hash(i, 4) * 30 - slack * 34; (i % 2 ? whole : eighth)(S, x, y, 6, ink); } });
      if (S.kind === 'Q') { const seq = [...S.state.pre.notes, ...[0, 1, 2].map(() => 'M')].slice(0, 3); seq.forEach((vv, i) => alpha(i === A.i ? 1 : .45, () => note(S, vv, A.x - 30 + i * 30, g - 78 - (i === A.i ? 6 : 0), i === A.i ? 9 : 7))); }
    }
  }
  // 2: resonant strings. Vertical strings stand across the true chord (the two end strings are thick, team coloured, with
  // pegs); on the hit they vibrate, a struck string whips out to every enemy inside, allies get harmonic nodes lighting up the
  // nearest string; Q beats re-pluck the same strings. After: the strings settle and the pegs drop.
  function cantor2(S) {
    const P = cur(S); if (!P.length) return;
    for (const A of P) {
      const [g, hw] = FL(A), d = A.d, v = voiceOf(S, A), ink = voiceInk(v), n = S.low ? 5 : 7, H = 66;
      const grow = d < 0 ? E(1 + d / .3) : 1, amp = d < 0 ? 0 : (S.low ? 5 : 9) * Math.max(0, 1 - d / .7), k = d < 0 ? .55 : 1 - clamp((d - .6) / .45, 0, 1);
      alpha(k, () => {
        for (let i = 0; i < n; i++) {
          const x = A.x + hw * (-1 + 2 * i / (n - 1)), end = i === 0 || i === n - 1, pts = [];
          for (let j = 0; j <= 10; j++) { const t = j / 10; pts.push([x + amp * Math.sin(Math.PI * t) * Math.sin(d * 60 + i * 1.7) * (end ? .4 : 1), g - H * grow * t]); }
          st(pts, CD, W(S, end ? 5 : 3)); st(pts, end ? team(S) : ink, W(S, end ? 2.6 : 1.3));
          if (end) { for (const y of [g + 2, g - H * grow]) poly([[x - 5, y - 3], [x + 5, y - 3], [x + 5, y + 3], [x - 5, y + 3]], CW, CD, W(S, 1)); }
        }
        if (d >= 0 && d < .14) alpha(1 - d / .14, () => { st([[A.x - hw, g - H * .5], [A.x + hw, g - H * .5]], CW, W(S, 1.4)); tw(A.x, g - H * .5, 20, CW, ink); });
        if (d >= 0 && v !== 'S') for (const b of enemies(S)) if (bodyContact(A.x, A.y, b, A.r) && d < .45) alpha(1 - d / .45, () => { const x0 = A.x + hw * (-1 + 2 * Math.round(((b.x - A.x) / hw + 1) * (n - 1) / 2) / (n - 1)); st([[x0, g - H * .5], [lerp(x0, b.x, .5) + 6, lerp(g - H * .5, b.y - 30, .5) - 8], [b.x, b.y - 30]], CA, W(S, 2.4)); tw(b.x, b.y - 30, 12, CW, CA); });
        if (d >= 0 && v !== 'A') for (const b of allies(S)) if (bodyContact(A.x, A.y, b, A.r)) { for (let j = 1; j <= 3; j++) { const y = g - H * j / 4; poly([[b.x, y - 5], [b.x + 4, y], [b.x, y + 5], [b.x - 4, y]], CS, CD, W(S, 1)); } if (d < .3) tw(b.x, b.y - 70, 10, CW, CS); }
      });
      if (d > .6) alpha(1 - clamp((d - .6) / .45, 0, 1), () => { for (const s of [-1, 1]) poly([[A.x + s * hw - 5, g - H + (d - .6) * 90], [A.x + s * hw + 5, g - H + (d - .6) * 90], [A.x + s * hw + 5, g - H + 6 + (d - .6) * 90], [A.x + s * hw - 5, g - H + 6 + (d - .6) * 90]], CW, CD, W(S, 1)); });
    }
  }

  // ---------------- 28 ANCHOR (stake-firing hammer) ----------------
  const AB = '#e4b978', AI = '#9aa1ab', AW = '#fff0b9', AD = '#3b2c1c';
  // Side-view chain: alternating flat oval links and edge-on bars along a (sagging) line.
  const chain = (S, x0, y0, x1, y1, sag, ink, k = 1) => alpha(k, () => {
    const L = Math.hypot(x1 - x0, y1 - y0), n = Math.max(2, Math.floor(L / 9)), an = Math.atan2(y1 - y0, x1 - x0);
    for (let i = 0; i < n; i++) { const t = (i + .5) / n, x = lerp(x0, x1, t), y = lerp(y0, y1, t) + sag * 4 * t * (1 - t);
      if (i % 2 === 0) { ell(x, y, 5.2, 2.6, an, null, AD, W(S, 3.4)); ell(x, y, 5.2, 2.6, an, null, ink, W(S, 1.5)); } else { const c = Math.cos(an) * 4.5, s = Math.sin(an) * 4.5; line(x - c, y - s, x + c, y + s, AD, W(S, 3.6)); line(x - c, y - s, x + c, y + s, ink, W(S, 1.8)); } }
  });
  const hook = (S, x, y, dir, ink) => { st([[x, y - 12], [x, y], [x + dir * 6, y + 4], [x + dir * 10, y - 2]], AD, W(S, 4)); st([[x, y - 12], [x, y], [x + dir * 6, y + 4], [x + dir * 10, y - 2]], ink, W(S, 2)); poly([[x + dir * 10, y - 2], [x + dir * 7, y - 6], [x + dir * 13, y - 5]], AW, AD, W(S, 1)); };
  const stake = (S, x, g, drop, k) => alpha(k, () => { const y = g - drop; poly([[x - 4, y - 34], [x + 4, y - 34], [x + 4, y], [x, y + 8], [x - 4, y]], AI, AD, W(S, 1.2)); line(x - 6, y - 28, x + 6, y - 28, AB, W(S, 2.4)); ell(x, y - 39, 5, 5, 0, null, AB, W(S, 2)); });
  const stakeAt = S => { const s = S.state.stake; if (!s) return null; const [g] = FL({ x: s.x, y: s.y, r: s.r || 95 }); return { x: s.x, g }; };
  // 1: chain tether. S: the stake slams in and two chains shoot along the floor to the true chord ends, ending in hooks; each
  // enemy inside gets a taut chain from the stake (slow). E: a taut chain runs caster -> stake for the dash, then hooks yank the
  // enemies in. Q: each beat whips the end hooks from the beat's true radius back into the stake and coils one more turn round
  // the shaft; the last beat clanks. After: chains slacken and wind back into the stake.
  function anchor1(S) {
    const P = cur(S, .35, 1.2), sk = stakeAt(S), caster = actors[0];
    if (sk && !P.some(A => A.d >= 0 && A.d < .1 && S.kind === 'S')) stake(S, sk.x, sk.g, 0, 1);
    if (S.kind === 'E' && sk) { const tight = P.length ? 1 - clamp(P[0].d / .3, 0, 1) : 1; chain(S, caster.x, caster.y - 34, sk.x, sk.g - 38, 10 * (1 - tight), AB, P.length && P[0].d > .3 ? 1 - (P[0].d - .3) / .5 : 1); }
    P.forEach((A, n) => {
      const [g, hw] = FL(A), d = A.d, x = A.x;
      if (d < 0) { alpha(.5 * (1 + d / .35), () => { ctx.setLineDash([4, 5]); for (const s of [-1, 1]) st([[x, g - 6], [x + s * hw, g - 6]], AB, W(S, 1.4)); ctx.setLineDash([]); for (const s of [-1, 1]) hook(S, x + s * hw, g - 4, -s, AB); }); return; }
      if (S.kind === 'S' && d < .12) { stake(S, x, g, 60 * (1 - E(d / .08)), 1); if (d > .06) alpha(1 - d / .12, () => { tw(x, g - 6, 20, AW, AB); b309Dust(x, g, 14, d / .12); }); }
      const out = S.kind === 'Q' ? 1 - E(clamp((d - .05) / .25, 0, 1)) : E(d / .12) * (1 - clamp((d - .5) / .5, 0, 1)), k = 1 - clamp((d - .7) / .5, 0, 1);
      for (const s of [-1, 1]) { const ex = x + s * hw * (S.kind === 'Q' ? Math.max(out, .08) : out); chain(S, x, g - 8, ex, g - 8, S.kind === 'Q' ? -10 * out : 0, AB, k); alpha(k, () => hook(S, ex, g - 6, -s, AW)); }
      if (S.kind !== 'Q' || d < .2) alpha(k, () => { for (const s of [-1, 1]) post(S, x + s * hw, g, 16, team(S)); });
      const pull = S.kind === 'S' ? 0 : E(clamp((d - .05) / .25, 0, 1));
      for (const b of enemies(S)) if (bodyContact(A.x, A.y, b, A.r) && d < .9) chain(S, x, g - 30, lerp(b.x, x, pull * .25), b.y - 30, 0, AW, 1 - clamp((d - .5) / .4, 0, 1));
      if (S.kind === 'Q') alpha(k, () => { const turns = n + 1; for (let i = 0; i < turns; i++) { const y = g - 10 - i * 6; line(x - 7, y + 2, x + 7, y - 2, AD, W(S, 3.6)); line(x - 7, y + 2, x + 7, y - 2, AB, W(S, 1.8)); } if (d < .14) tw(x, g - 22, 14 + n * 4, AW, AB); });
    });
  }
  // 2: anchor drop. A large anchor silhouette (ring, stock, shank, curved arms, flukes) drops on the stake (or the caster) and
  // bites the floor; a straight shock band runs to the true chord ends where fluke-shaped markers plant; Q lifts and slams the
  // anchor on every beat with that beat's true radius. After: the anchor heaves back up and fades.
  const bigAnchor = (S, x, y, s, ink) => { const arm = []; for (let i = 0; i <= 8; i++) { const t = -1 + i / 4; arm.push([x + t * 22 * s, y - 6 * s + (1 - t * t) * 8 * s]); }
    st(arm, AD, W(S, 7)); st(arm, ink, W(S, 3.4)); line(x, y - 58 * s, x, y + 2 * s, AD, W(S, 8)); line(x, y - 58 * s, x, y + 2 * s, ink, W(S, 4)); line(x - 14 * s, y - 48 * s, x + 14 * s, y - 48 * s, AD, W(S, 6)); line(x - 14 * s, y - 48 * s, x + 14 * s, y - 48 * s, AI, W(S, 3));
    ell(x, y - 64 * s, 6 * s, 6 * s, 0, null, ink, W(S, 2.6)); for (const k of [-1, 1]) poly([[x + k * 22 * s, y - 6 * s], [x + k * 28 * s, y - 18 * s], [x + k * 16 * s, y - 12 * s]], AW, AD, W(S, 1)); };
  function anchor2(S) {
    const P = cur(S, .35, 1.2), sk = stakeAt(S);
    if (!P.length) { if (sk) alpha(.8, () => bigAnchor(S, sk.x, sk.g - 4, .9, AB)); return; }
    const A = P.at(-1), [g, hw] = FL(A), d = A.d, x = A.x;
    const lift = d < 0 ? 50 * (1 + d / .35) : d < .1 ? 50 * (1 - E(d / .1)) : d > .55 ? (d - .55) * 120 : 0, k = d > .55 ? 1 - clamp((d - .55) / .55, 0, 1) : 1;
    alpha(k, () => bigAnchor(S, x, g - 2 - lift, S.kind === 'Q' ? 1.2 : 1, AB));
    if (d < 0) { alpha(.55, () => { ctx.setLineDash([6, 6]); st([[x - hw, g - 2], [x + hw, g - 2]], AB, W(S, 1.6)); ctx.setLineDash([]); }); return; }
    const u = E(d / .16), kb = 1 - clamp((d - .35) / .5, 0, 1);
    alpha(kb, () => { gpoly([[x - hw * u, g + 2], [x - hw * u, g - 8], [x + hw * u, g - 8], [x + hw * u, g + 2]], g - 8, g + 2, 'rgba(228,185,120,0)', 'rgba(228,185,120,.55)'); glow(S, [[x - hw * u, g], [x + hw * u, g]], AB, 1.8, AW);
      if (u > .9) for (const s of [-1, 1]) { post(S, x + s * hw, g, 18, team(S)); poly([[x + s * hw - 7, g - 18], [x + s * hw, g - 28], [x + s * hw + 7, g - 18]], AW, AD, W(S, 1)); } });
    if (d < .14) alpha(1 - d / .14, () => { tw(x, g - 10, 24, AW, AB); b309Dust(x - hw * .6, g, 12, d / .14); b309Dust(x + hw * .6, g, 12, d / .14); });
    for (const b of enemies(S)) if (bodyContact(A.x, A.y, b, A.r) && d < .5) alpha(1 - d / .5, () => { line(b.x, b.y - 30, lerp(b.x, x, .3), b.y - 24, AW, W(S, 2)); poly([[b.x - 6, b.y - 44], [b.x, b.y - 52], [b.x + 6, b.y - 44]], AB, AD, W(S, 1)); });
  }

  // ---------------- 42 TRIGON (floating triangular prism) ----------------
  const TG = '#91d6c4', TW = '#e4fff6', TD = '#1f3a40', SPEC = ['#ff7a7a', '#ffb45c', '#ffe56a', '#7be38f', '#6fb6ff', '#b48cff'];
  const prism = (S, x, y, s, k, hot) => alpha(k, () => { gpoly([[x, y - s], [x + s * .9, y + s * .6], [x - s * .9, y + s * .6]], y - s, y + s * .6, hot ? TW : 'rgba(145,214,196,.85)', 'rgba(31,58,64,.9)', TW, W(S, 1.4)); line(x, y - s, x, y + s * .6, TW + 'aa', W(S, 1)); });
  // Real link segments: E = prism0->prism1 (or caster->prism), Q = caster->prisms closed loop. Hit tick = first link cue.
  const links = S => { const p = S.state.prisms, o = { x: S.ax, y: S.ay }; if (S.kind === 'E') return p.length > 1 ? [[p[0], p[1]]] : p.length ? [[o, p[0]]] : []; if (S.kind === 'Q') { const q = [o, ...p]; const out = []; for (let i = 1; i < q.length; i++) out.push([q[i - 1], q[i]]); if (q.length > 2) out.push([q.at(-1), q[0]]); return out; } return []; };
  const hitT = S => { const c = S.cues.find(c => c.kind === 'beam' || /PrismNode|PrismHit|prismBand|PrismSweep|TrigonBurst/.test(c.style)); return c ? c.t : S.kind === 'Q' ? 38 : 0; };
  const edges = (S, p, t, hw, ink, k, dash) => alpha(k, () => { const an = Math.atan2(t.y - p.y, t.x - p.x), nx = -Math.sin(an) * hw, ny = Math.cos(an) * hw; if (dash) ctx.setLineDash([6, 5]); for (const s of [-1, 1]) st([[p.x + s * nx, p.y + s * ny], [t.x + s * nx, t.y + s * ny]], ink, W(S, 1.3)); ctx.setLineDash([]); });
  // 1: prism spectrum. S: the prism lands and splits light into six coloured rays that hit the floor across exactly the true
  // chord; a spectrum strip lights between the chord ends. E/Q: every real link is a white beam that splits into six colour
  // lines spread to the true path width (white edge lines mark +-30) and re-converges into a white flash at the next node;
  // enemies on a link flash in the colour of the band that crossed them. Tell = dashed path edges. Colour, not gold, keeps it
  // apart from Parallax's gold range rails and triangle shots.
  function trigon1(S) {
    const P = S.state.prisms;
    if (S.kind === 'S') {
      const A = cur(S, .2, 1.2).at(-1); if (!A) return; const [g, hw] = FL(A), d = A.d, land = E(clamp(d / .08, 0, 1)), py = A.y - 40;
      prism(S, A.x, lerp(A.y - 120, py, land), 10, 1, d < .1);
      if (d < .02) return; const u = E((d - .02) / .14), k = 1 - clamp((d - .5) / .5, 0, 1);
      // Light leaves the prism as one white line, splits sideways into six colours at prism height across the true chord,
      // and each colour falls straight down to the floor (a spectrum curtain, never a fan or triangle).
      alpha(k, () => { glow(S, [[A.x - hw * u, py + 8], [A.x + hw * u, py + 8]], TW, 1.4); SPEC.forEach((c, i) => { const x = A.x + hw * (-1 + 2 * i / 5) * u, fall = E((d - .06) / .14); if (fall <= 0) return; st([[x, py + 8], [x, lerp(py + 8, g - 1, fall)]], TD, W(S, 3.4)); st([[x, py + 8], [x, lerp(py + 8, g - 1, fall)]], c, W(S, 1.8)); });
        SPEC.forEach((c, i) => st([[A.x - hw * u, g - 1 - i * 2], [A.x + hw * u, g - 1 - i * 2]], c, W(S, 1.4)));
        if (u > .9) for (const s of [-1, 1]) { post(S, A.x + s * hw, g, 16, team(S)); prism(S, A.x + s * hw, g - 22, 5, 1, true); } });
      if (d > .02 && d < .16) alpha(1 - (d - .02) / .14, () => tw(A.x, py, 18, TW, TG));
      return;
    }
    const T = hitT(S), d = (S.now - T) / 120, L = links(S), hw = 30;
    for (const q of P) prism(S, q.x, q.y, 9, d > .5 ? 1 - clamp((d - .5) / .4, 0, 1) : 1, d >= 0 && d < .12);
    if (d < 0) { for (const [p, t] of L) edges(S, p, t, hw, TW, .45 + .4 * (1 + d / .35), true); return; }
    const k = 1 - clamp((d - .45) / .5, 0, 1), u = E(d / .12);
    for (const [p, t] of L) {
      const an = Math.atan2(t.y - p.y, t.x - p.x), nx = -Math.sin(an), ny = Math.cos(an);
      edges(S, p, t, hw, TW, k * .8, false);
      alpha(k, () => SPEC.forEach((c, i) => { const off = (-1 + 2 * i / 5) * hw * .85, pts = []; for (let j = 0; j <= 20; j++) { const s = j / 20 * u, w = Math.min(1, s / .12, (1 - s) / .12); pts.push([lerp(p.x, t.x, s) + nx * off * w, lerp(p.y, t.y, s) + ny * off * w]); } st(pts, TD, W(S, 3)); st(pts, c, W(S, 1.6)); }));
      if (u > .95 && d < .25) alpha(1 - d / .25, () => tw(t.x, t.y, 20, TW, TG));
    }
    for (const b of enemies(S)) { const on = L.some(([p, t]) => { const dx = t.x - p.x, dy = t.y - p.y, s = clamp(((b.x - p.x) * dx + (b.y - 28 - p.y) * dy) / Math.max(1, dx * dx + dy * dy), 0, 1); return Math.hypot(b.x - p.x - dx * s, b.y - 28 - p.y - dy * s) <= hw + 11; }); if (on && d < .4) alpha(1 - d / .4, () => { SPEC.slice(0, S.low ? 3 : 6).forEach((c, i) => line(b.x, b.y - 30, b.x + Math.cos(i * 1.05) * 16, b.y - 30 + Math.sin(i * 1.05) * 16, c, W(S, 1.6))); tw(b.x, b.y - 30, 12, TW, TG); }); }
  }
  // 2: refraction shards. S: the prism lands and cracks; glass shards skid along the floor and stand at the true chord ends.
  // E/Q: thin glass panes stand along both real path edges (+-30), flash white on the hit, then shatter into shards that fall;
  // enemies on a link get a shard stuck in them.
  const shard = (S, x, y, s, a, ink) => rot(x, y, a, () => poly([[-s * .3, -s], [s * .35, -s * .2], [s * .1, s], [-s * .35, s * .3]], ink, TD, W(S, 1)));
  function trigon2(S) {
    const P = S.state.prisms;
    if (S.kind === 'S') {
      const A = cur(S, .2, 1.2).at(-1); if (!A) return; const [g, hw] = FL(A), d = A.d, land = E(clamp(d / .08, 0, 1)), py = A.y - 40;
      prism(S, A.x, lerp(A.y - 120, py, land), 10, 1, d < .1); if (d > .05 && d < .4) alpha(1 - d / .4, () => st([[A.x - 4, py - 6], [A.x + 2, py], [A.x - 2, py + 5]], TW, W(S, 1.4)));
      if (d < .04) return; const u = E((d - .04) / .2), k = 1 - clamp((d - .6) / .5, 0, 1), n = S.low ? 4 : 8;
      alpha(k, () => { for (let i = 0; i < n; i++) { const s = i % 2 ? 1 : -1, t = (Math.floor(i / 2) + 1) / (n / 2), x = A.x + s * hw * t * u, y = g - 4 - (1 - u) * 18 * hash(i, 7); shard(S, x, y, 8 + 4 * (t === 1), s * (1 - u) * 3 + s * .3, t === 1 ? TW : SPEC[i % 6]); }
        if (u > .9) for (const s of [-1, 1]) post(S, A.x + s * hw, g, 16, team(S)); });
      if (d < .14) alpha(1 - d / .14, () => tw(A.x, py, 16, TW, TG));
      return;
    }
    const T = hitT(S), d = (S.now - T) / 120, L = links(S), hw = 30;
    for (const q of P) prism(S, q.x, q.y, 9, d > .3 ? 1 - clamp((d - .3) / .3, 0, 1) : 1, d >= 0 && d < .12);
    for (const [p, t] of L) {
      const an = Math.atan2(t.y - p.y, t.x - p.x), nx = -Math.sin(an) * hw, ny = Math.cos(an) * hw, len = Math.hypot(t.x - p.x, t.y - p.y), n = Math.max(2, Math.floor(len / (S.low ? 34 : 22)));
      for (const sd of [-1, 1]) for (let i = 0; i < n; i++) {
        const s0 = (i + .1) / n, s1 = (i + .9) / n, x0 = lerp(p.x, t.x, s0) + sd * nx, y0 = lerp(p.y, t.y, s0) + sd * ny, x1 = lerp(p.x, t.x, s1) + sd * nx, y1 = lerp(p.y, t.y, s1) + sd * ny;
        if (d < 0) { const k = .4 + .5 * (1 + d / .35); if (s0 < 1 + d / .35 + .1) alpha(k, () => { ctx.setLineDash([4, 4]); st([[x0, y0], [x1, y1]], TW, W(S, 1.3)); ctx.setLineDash([]); }); continue; }
        if (d < .14) { gpoly([[x0, y0], [x1, y1], [x1 - sd * nx * .25, y1 - sd * ny * .25], [x0 - sd * nx * .25, y0 - sd * ny * .25]], Math.min(y0, y1) - 8, Math.max(y0, y1) + 8, d < .06 ? 'rgba(228,255,246,.75)' : 'rgba(145,214,196,.45)', 'rgba(145,214,196,.08)', TW, 1.2); continue; }
        const f = (d - .14) / .6; if (f > 1) continue; alpha(1 - f, () => { for (let j = 0; j < (S.low ? 1 : 2); j++) shard(S, lerp(x0, x1, .3 + j * .4) + (hash(i, j + sd) - .5) * 30 * f, lerp(y0, y1, .5) + f * f * 90 + j * 4, 4, f * 6 * sd + j, SPEC[(i + j) % 6]); });
      }
    }
    if (d >= 0) for (const b of enemies(S)) { const on = L.some(([p, t]) => { const dx = t.x - p.x, dy = t.y - p.y, s = clamp(((b.x - p.x) * dx + (b.y - 28 - p.y) * dy) / Math.max(1, dx * dx + dy * dy), 0, 1); return Math.hypot(b.x - p.x - dx * s, b.y - 28 - p.y - dy * s) <= hw + 11; }); if (on && d < .9) alpha(1 - clamp((d - .5) / .4, 0, 1), () => { shard(S, b.x - 5, b.y - 36, 5, .4, TW); shard(S, b.x + 6, b.y - 26, 4, -.5, SPEC[4]); if (d < .14) tw(b.x, b.y - 30, 12, TW, TG); }); }
  }
  const TABLE = { 23: [cantor1, cantor2], 27: [anchor1, anchor2], 41: [trigon1, trigon2] };
  return S => { ctx.save(); try { TABLE[S.hero][S.variant - 1](S); } finally { ctx.restore(); } };
})();

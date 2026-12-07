/* Shared by the combat renderer and the B290 effects lab. */
const B290_EFFECT_SHAPES = Object.freeze({
  b270Basic: 'cut', b270Pull: 'pull', b270Spin: 'spin', b270Push: 'push',
  b270Lift: 'lift', b270AirHit: 'air', b270Ult: 'ult', b270Echo: 'echo',
  b270Speed: 'speed', b73bReverse: 'reverse', b290PendWind: 'wind', b290PendEchoWind: 'echoWind',
  b290VitalisLane: 'lane'
});
function drawB290Effect(ctx, effect, viewerTeam, low = false) {
 const {style, r, x, y, angle = 0, art = {}} = effect;
 const kind = B290_EFFECT_SHAPES[style];
 if (!kind) return false;
 const q = Math.min(1, Math.max(0, 1 - effect.life / Math.max(.001, effect.max)));
 const team = viewerTeam === effect.team ? '#a3e8f4' : '#ffa090';
 const gold = '#ffe2a2', edge = '#fff2e4', violet = '#be96f2', shadow = '#241c33';
 const tau = 2 * Math.PI;
 const p = (radius, radians) => [Math.cos(radians) * radius, Math.sin(radians) * radius];
 const line = (a, b, color, width) => {
  ctx.beginPath(); ctx.moveTo(...a); ctx.lineTo(...b); ctx.strokeStyle = color; ctx.lineWidth = width; ctx.stroke();
 };
 const arc = (radius, lo, hi, color, width) => {
  ctx.beginPath(); ctx.arc(0, 0, radius, lo, hi); ctx.strokeStyle = color; ctx.lineWidth = width; ctx.stroke();
 };
 const shape = (points, color, stroke, width = 1) => {
  ctx.beginPath(); ctx.moveTo(...points[0]);
  for (const point of points.slice(1)) ctx.lineTo(...point);
  ctx.closePath(); ctx.fillStyle = color; ctx.fill();
  if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = width; ctx.stroke(); }
 };
 const boundary = (span, warning = false) => {
  arc(r, -span, span, shadow, 5);
  if (warning) ctx.setLineDash([6, 5]);
  arc(r, -span, span, team, 2.2);
  ctx.setLineDash([]);
  if (span < Math.PI) for (const a of [-span, span]) line(p(r * .75, a), p(r, a), team, 2);
 };
 const pivot = (s, color = gold) => {
  shape([[0,-s], [s,0], [0,s], [-s,0]], shadow, color, 1.6);
  line([-s*.36,0], [s*.36,0], color, 2);
 };
 const blade = (lo, hi, radius, thickness, color) => {
  const steps = low ? 8 : 14, outer = [], inner = [];
  for (let j = 0; j <= steps; j++) {
   const t = j / steps, a = lo + (hi - lo) * t;
   outer.push(p(radius * (.92 + Math.sin(t * Math.PI) * .08), a));
   inner.unshift(p(radius * (.92 - thickness * Math.sin(t * Math.PI)), a));
  }
  shape([...outer, ...inner], '#61447cdd', shadow, 4);
  shape([...outer, ...inner], '#a276c89c', color, 2);
  for (let j = 1; j < outer.length; j++) line(outer[j - 1], outer[j], edge, 3.6);
  const tip = outer[Math.floor(steps * .67)];
  line(inner[Math.floor(steps * .31)], tip, color, 2.2);
 };
 ctx.save();
 try {
  ctx.translate(x, y);
  ctx.rotate(angle);
  ctx.lineCap = ctx.lineJoin = 'round';
  if (kind === 'lane') {
   const length = art?.length ?? 0;
   ctx.globalAlpha *= .9 * (1 - q);
   ctx.beginPath();
   if (length > .01) {
    ctx.moveTo(0,-r); ctx.lineTo(length,-r); ctx.arc(length,0,r,-Math.PI/2,Math.PI/2);
    ctx.lineTo(0,r); ctx.arc(0,0,r,Math.PI/2,Math.PI*1.5);
   } else ctx.arc(0,0,r,0,tau);
   ctx.closePath(); ctx.fillStyle = '#64d4a722'; ctx.fill();
   ctx.strokeStyle = '#163e38'; ctx.lineWidth = 5; ctx.stroke();
   ctx.strokeStyle = '#a0e9cf'; ctx.lineWidth = 2.2; ctx.stroke();
   line([0,0], [length,0], '#d0fff0', 2.5);
   for (let j = 0; j < (low ? 3 : 5); j++) {
    const d = length * ((q + j / 5) % 1);
    line([d-4,0], [d+4,0], '#eaffeb', 2.7);
    line([d,-4], [d,4], '#eaffeb', 2.7);
   }
   return true;
  }
  if (kind === 'wind' || kind === 'echoWind') {
   const span = art?.arc ?? 1.16;
   ctx.globalAlpha *= .74 + q * .22;
   boundary(span, true);
   arc(r * .90, -span, -span + Math.max(.02, q * span * 2), gold, 2.5);
   pivot(kind === 'echoWind' ? 9 : 6);
   return true;
  }
  ctx.globalAlpha *= Math.pow(1 - q, .64);
  if (kind === 'air') {
   for (const d of [-1, 1]) shape([[d*3,6], [d*14,-r*.40], [d*5,-r*.97], [d*5,-r*.45]], violet, edge, 2);
   line([0,7],[0,-r*.83],gold,3.5);
   return true;
  }
  if (kind === 'speed') {
   for (const d of [-1, 1]) {
    const shift = -r * q * .4;
    shape([[shift-r*.9,d*5],[shift+4,d*5],[shift+10,d*10],[shift-8,d*10]], '#b8a6e5', edge, 1.5);
   }
   return true;
  }
  const full = ['spin','push','ult'].includes(kind);
  const n = kind === 'ult' ? 3 : full ? 2 : 1;
  const dir = art?.dir < 0 || kind === 'reverse' || art?.stage === 2 ? -1 : 1;
  boundary(full ? Math.PI : 1.16);
  pivot(kind === 'ult' ? 14 : kind === 'echo' ? 10 : 6, kind === 'echo' && art?.stage !== 2 ? violet : gold);
  for (let j = 0; j < n; j++) {
   const spin = j * tau / n + dir * (q * .62 - .30);
   const start = full ? spin - .69 : Math.max(-1.16, spin - .70);
   const end = full ? spin + .78 : Math.min(1.16, spin + .70);
   const reach = r * (kind === 'pull' ? 1 - q * .29 : .99 - q * .09);
   const tone = kind === 'ult' || kind === 'reverse' || art?.stage === 2 ? gold : violet;
   line(p(kind === 'ult' ? 21 : 13, spin), p(reach * .83, spin), shadow, 7);
   line(p(kind === 'ult' ? 21 : 13, spin), p(reach * .83, spin), tone, 3);
   blade(start, end, reach, kind === 'echo' || kind === 'ult' ? .27 : .20, tone);
   if (!low && kind !== 'cut') arc(reach * .72, start + .18, end - .15, tone, 2.2);
  }
  if (kind === 'pull' || kind === 'lift' || kind === 'push') {
   const count = kind === 'push' ? 4 : 3;
   for (let j = 0; j < count; j++) {
    const a = kind === 'push' ? j * tau / count : -.74 + j * .74;
    const spot = p(r * (kind === 'pull' ? .78 - q * .29 : .64 + q * .17), a);
    ctx.save(); ctx.translate(...spot); ctx.rotate(kind === 'lift' ? -Math.PI / 2 : a + (kind === 'pull' ? Math.PI : 0));
    shape([[-9,-5],[10,0],[-9,5],[-3,0]], gold, shadow, 1.25); ctx.restore();
   }
  }
  return true;
 } finally { ctx.restore(); }
}

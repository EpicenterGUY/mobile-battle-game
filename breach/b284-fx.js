'use strict';

// Shared by the combat renderer and the FX lab.
function drawB284Effect(ctx, effect, ownTeam, low = false) {
 const {style = '', x, y, r, angle = 0, art = {}, team} = effect;
 const match = /^b(254|255|256)(Strike|Rush|Barrier|Absorb|Resolve|Link|Intercept|Ward|Ult|Charge|Ammo|Launch|Hit|Basic|Drive|Crush|Armor|Aid|Speed|Warning)$/.exec(style);
 if (!match) return false;
 const [, family, kind] = match;
 const rampart = family === '254', caliber = family === '255';
 const a = art || {}, enemy = team !== ownTeam;
 const q = Math.max(0, Math.min(1, 1 - effect.life / effect.max));
 const color = rampart ? '#efc17a' : caliber ? '#ffc479' : '#ffae84';
 const light = '#fff4d6', dark = '#302630', support = enemy ? '#f8b2b5' : '#a7f2d4';
 const edge = enemy ? '#ff8d83' : '#9be9ff', tau = Math.PI * 2;
 const sides = [-1, 1];
 const line = (x1,y1,x2,y2,c,w) => {
  ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x2,y2);
  ctx.strokeStyle = c; ctx.lineWidth = w; ctx.stroke();
 };
 const arc = (radius,start,end,c,w) => {
  ctx.beginPath(); ctx.arc(0,0,Math.max(.01,radius),start,end);
  ctx.strokeStyle = c; ctx.lineWidth = w; ctx.stroke();
 };
 const plate = (points,fill,stroke,w = 2) => {
  ctx.beginPath(); ctx.moveTo(...points[0]);
  for (const point of points.slice(1)) ctx.lineTo(...point);
  ctx.closePath(); ctx.fillStyle = fill; ctx.fill();
  ctx.strokeStyle = stroke; ctx.lineWidth = w; ctx.stroke();
 };
 const boundary = (half, aid) => {
  const c = aid ? support : edge;
  ctx.setLineDash(aid ? [4,6] : enemy ? [9,5] : []);
  arc(r,-half,half,dark,4); arc(r,-half,half,c,2);
  if (half < Math.PI) for (const d of sides) {
   line(0,0,r*Math.cos(half),d*r*Math.sin(half),c,1.5);
  }
  ctx.setLineDash([]);
 };
 const crest = (size,c) => {
  plate([[-size,-size*.65],[0,-size],[size,-size*.65],[size*.76,size*.42],[0,size],[-size*.76,size*.42]],dark,c,2.5);
  line(-size*.50,0,0,size*.42,c,2.5); line(0,size*.42,size*.50,0,light,2.5);
 };
 const label = (value) => {
  ctx.fillStyle = '#222334'; ctx.fillRect(-37,-9,74,18);
  ctx.fillStyle = light; ctx.textAlign = 'center'; ctx.font = 'bold 11px system-ui';
  ctx.fillText(value,0,4);
 };
 ctx.save();
 try {
  ctx.translate(x,y); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.globalAlpha *= kind === 'Warning' ? .92 : 1 - .86*q;
  if (kind === 'Charge' || kind === 'Resolve' || kind === 'Ammo') {
   const n = Math.min(3,a.n || 0);
   for (let i = 0; i < n; i++) {
    ctx.save(); ctx.translate((i-(n-1)/2)*13,-r);
    if (rampart) crest(5,color);
    else if (caliber) plate([[-3,5],[-3,-4],[0,-8],[3,-4],[3,5]],kind === 'Ammo' ? dark : color,light,1.4);
    else plate([[-5,-5],[5,-5],[5,1],[3,5],[-3,5],[-5,1]],dark,color);
    ctx.restore();
   }
   if (a.speed) for (const d of sides) {
    line(d*14,5,d*14,-9,support,2); line(d*14,-9,d*19,-4,support,2);
   }
  } else if (kind === 'Link' || kind === 'Aid' || (kind === 'Ward' && rampart)) {
   boundary(Math.PI,true);
   const marks = low ? 4 : 8;
   for (let i = 0; i < marks; i++) {
    ctx.save(); ctx.rotate(i*tau/marks); ctx.translate(r*.83,0);
    if (rampart) crest(8,support);
    else plate([[-5,-7],[5,-7],[9,0],[5,7],[-5,7],[-9,0]],dark,support);
    ctx.restore();
   }
  } else if (kind === 'Intercept' || kind === 'Barrier' || kind === 'Absorb' || kind === 'Armor' || kind === 'Ward' || kind === 'Speed') {
   if (rampart) {
    crest(r*(kind === 'Absorb' ? .60+.27*q : .82),kind === 'Intercept' ? support : color);
    if (kind === 'Absorb') for (const d of sides) line(d*r*.65,-r*.48,d*r*.30,r*.05,light,3);
   } else if (kind === 'Speed') {
    for (const d of sides) plate([[d*6,7],[d*12,0],[d*6,-9],[d*16,0]],dark,support);
   } else {
    for (const d of sides) plate([[d*6,-r*.7],[d*r*.84,-r*.35],[d*r*.84,r*.30],[d*6,r*.65]],dark,kind === 'Ward' ? support : color,2.5);
   }
  } else if (caliber) {
   ctx.rotate(angle);
   const k = a.k ?? -1, size = kind === 'Hit' ? r*(.50+.50*q) : r;
   const width = k === 2 ? 8 : k === 1 && !a.twin ? 7 : 3.5;
   if (kind === 'Launch') {
    plate([[0,-width*.45],[size*.4,-width],[size,0],[size*.4,width],[0,width*.45]],dark,color);
    line(0,0,size*.88,0,light,k === 1 ? 3.5 : 2.4);
    if (k === 2) for (let i = 0, n = a.count || 3; i < n; i++) {
     line(size*.28,0,size,(i-(n-1)/2)*5,i%2 ? light : color,2);
    }
    else if (a.twin) for (const d of sides) line(size*.18,d*5,size*.75,d*4,light,1.8);
   } else {
    for (const d of sides) {
     line(0,0,size*.86,d*size*.45,dark,8);
     line(size*.15,d*size*.08,size*.93,d*size*.50,color,3);
     line(size*.18,d*size*.05,size*.60,d*size*.32,light,2);
    }
    if (a.impact) arc(size*.74,-.99,.99,light,3);
   }
  } else if (kind === 'Ult' || kind === 'Warning') {
   const echo = a.stage === 2;
   boundary(Math.PI,false);
   ctx.beginPath(); ctx.arc(0,0,r,0,tau); ctx.clip();
   const reach = r*(kind === 'Warning' ? .78 : .40+.60*q);
   const spokes = low ? 5 : rampart ? 8 : 10;
   for (let i = 0; i < spokes; i++) {
    ctx.save(); ctx.rotate(i*tau/spokes + (echo ? .22 : 0));
    if (rampart) {
     plate([[reach*.54,-10],[reach*.87,-15],[reach,0],[reach*.87,15],[reach*.54,10]],'#456b79',color,3);
     line(reach*.61,-8,reach*.84,-12,light,2.6);
     line(reach*.84,12,reach*.61,8,light,2.6);
     line(reach*.67,0,reach*.93,0,light,2.2);
    } else {
     const d = i%2 ? -1 : 1;
     plate([[0,0],[reach*.29,d*11],[reach*.54,d*-10],[reach*.80,d*7],[reach,0],[reach*.76,d*15],[reach*.51,d*-1],[reach*.26,d*17]],dark,color,echo ? 2 : 3);
     line(reach*.54,d*-10,reach*.80,d*7,light,2.5);
    }
    ctx.restore();
   }
   if (kind === 'Warning') arc(r*.91,-Math.PI/2,-Math.PI/2+tau*q,light,3);
   if (!rampart && a.count > 1) label(echo ? '여진 2/2' : '파쇄 1/2');
  } else {
   ctx.rotate(angle);
   boundary(1.16,false);
   const reach = r*(.56+.44*q), compressed = a.full || a.heavy;
   if (rampart) {
    for (const d of sides) {
     plate([[reach*.44,0],[reach*.51,d*reach*.55],[reach*.76,d*reach*.64],[reach*.96,d*reach*.24],[reach,0]],dark,color,compressed ? 4 : 2.7);
     line(reach*.74,d*reach*.50,reach*.96,d*reach*.19,light,3);
    }
    if (kind === 'Rush') line(reach*.14,0,reach*.80,0,light,3.5);
   } else {
    const count = kind === 'Basic' ? 1 : kind === 'Drive' ? 2 : 3;
    for (let i = 0; i < count; i++) {
     const lateral = (i-(count-1)/2)*reach*.29;
     plate([[reach*.19,lateral*.35],[reach*.59,lateral-7],[reach*.83,lateral-7],[reach*.93,lateral],[reach*.83,lateral+7],[reach*.59,lateral+7]],dark,color,compressed ? 4 : 2.5);
     line(reach*.58,lateral,reach*.85,lateral,light,3);
    }
    if (compressed) arc(reach*.90,-.88,.88,light,3.5);
   }
  }
 } finally {
  ctx.restore();
 }
 return true;
}

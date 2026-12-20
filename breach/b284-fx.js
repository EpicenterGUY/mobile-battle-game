'use strict';

// Shared by the combat renderer and the FX lab.
function drawB284Effect(ctx, effect, ownTeam, low = false) {
 const {style = '', x, y, r, angle = 0, art = {}, team} = effect;
 const match = /^b(254|255|256)(Strike|Rush|Barrier|Absorb|Resolve|Link|Intercept|Ward|Ult|Charge|Ammo|Launch|Hit|Cover|Lock|Recoil|Vent|Basic|Drive|Crush|Armor|Aid|Speed|Warning)$/.exec(style);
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
    if(kind==='Intercept'&&!enemy&&Number.isFinite(a.guardianX+a.guardianY)){
     const d=Math.hypot(a.guardianX,a.guardianY);
     if(d>14){
      const ux=a.guardianX/d,uy=a.guardianY/d;
      line(ux*r*.68,uy*r*.68,a.guardianX,a.guardianY,dark,5);
      line(ux*r*.68,uy*r*.68,a.guardianX,a.guardianY,support,2.2);
      const at=(.2+.7*q)*d;
      for(const sign of sides)line(ux*(at-7)-sign*uy*5,uy*(at-7)+sign*ux*5,ux*at,uy*at,light,2);
     }
    }
   } else if (kind === 'Speed') {
    for (const d of sides) plate([[d*6,7],[d*12,0],[d*6,-9],[d*16,0]],dark,support);
   } else {
    for (const d of sides) plate([[d*6,-r*.7],[d*r*.84,-r*.35],[d*r*.84,r*.30],[d*6,r*.65]],dark,kind === 'Ward' ? support : color,2.5);
   }
  } else if (caliber) {
   ctx.rotate(angle);
   const k = a.k ?? -1, size = kind === 'Hit' ? r*(.50+.50*q) : r;
   const width = k === 2 ? 8 : k === 1 && !a.twin ? 7 : 3.5;
   if(kind==='Lock'){
    const gap=3+14*Math.pow(Math.max(0,1-q*3),2);
    for(const d of sides){
     plate([[d*gap,-8],[d*(gap+9),-5],[d*(gap+9),5],[d*gap,8]],dark,color,2);
     line(d*gap,-6,d*gap,6,light,2);
    }
    if(q>.3)line(-7,0,7,0,edge,3);
   }else if(kind==='Cover'){
    for(const d of sides){
     const x=-size*(.6+q),y=d*size*(.22+q);
     plate([[0,0],[x*.6,y*.35],[x,y]],'#855638',light,1.6);
    }
   }else if(kind==='Recoil'){
    const x=r*(.2+.8*q);
    plate([[0,0],[x,-5],[x*.68,-2],[x,2]],'#694732',color,1.6);
    line(x*.4,0,x*.8,0,light,2);
   }else if(kind==='Vent'){
    // Both branches resolve immediately, including a clipped end at cover.
    const w=Math.min(r*.22,(a.asc?12:10)*(1-.8*q));
    ctx.lineCap='butt';
    plate([[0,0],[r*.17,-w],[r*.66,-w*.47],[r,0],[r*.45,w*.62],[r*.22,w*.45]],'#b95626b0',color,1.7);
    line(0,0,r,0,light,3.6*(1-.7*q));
    line(r,-w*.42,r,w*.42,edge,2.6);
    if(!low)for(const d of sides){
     const x=r*(.15+.56*q);
     line(x,d*w*.7,x+r*.2,d*w*.38,'#fff0af',2);
    }
   }else if(kind==='Launch'){
    const flash=Math.max(0,1-q*1.6),z=size*(.28+.72*flash);
    if(a.rays){
     for(const [x,y,h] of a.rays){
      ctx.save();ctx.translate(x,y);ctx.rotate(h);
      const l=z*1.38;
      plate([[0,0],[l*.47,-2.5],[l,0],[l*.38,2.5]],'#cc7534',light,1.3);
      ctx.restore();
     }
    }else if(a.sealed||k===1){
     const w=(a.sealed?14:8)+(a.charge||0);
     for(const d of sides){
      const y=d*w*(1-.52*q);
      plate([[0,0],[-6,y*.7],[z*.29,y],[z*.61,y*.52],[z*.24,y*.45]],dark,color,2);
      line(0,y*.63,z*.25,y*.82,light,2);
     }
     line(0,0,z,0,light,a.sealed?5:3);
    }else{
     plate([[0,0],[5,-width],[z,0],[4,width]],'#dd8540',light,1.5);
     if(k===0)line(-3,0,z*1.4,0,light,2);
    }
    if(!low&&!a.twin&&k!==2){
     ctx.translate(-24-13*q,-7-35*q+28*q*q);ctx.rotate(-q*5);
     plate([[-4,-2],[4,-2],[4,2],[-4,2]],'#986036',color,1);
     line(-4,-2,3,-2,light,1);
    }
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
   if(rampart){
    const reach=r*(.46+.54*q),width=r*(.16+.035*q);
    for(let i=0;i<4;i++){
     ctx.save();ctx.rotate(i*tau/4);
     plate([[reach*.62,-width],[reach*.89,-width],[reach,0],[reach*.89,width],[reach*.62,width],[reach*.71,0]],'#274553',color,3);
     line(reach*.79,-width*.78,reach*.92,0,light,2.7);
     line(reach*.92,0,reach*.79,width*.78,light,2.7);
     if(!low)line(reach*.85,-width*.53,reach*.85,width*.53,support,1.6);
     ctx.restore();
    }
   }else{
    const warning=kind==='Warning',reach=r*(warning?.73:.34+.61*q),y=r*.27;
    for(const d of sides){
     const tip=d*reach;
     line(0,y,tip*.43,y-7,dark,warning?4:9);
     line(tip*.43,y-7,tip*.65,y+8,dark,warning?4:9);
     line(tip*.65,y+8,tip,y,dark,warning?4:9);
     line(0,y,tip*.43,y-7,warning?edge:light,warning?2:3);
     line(tip*.43,y-7,tip*.65,y+8,color,2.4);
     line(tip*.65,y+8,tip,y,warning?edge:light,2.3);
     if(!warning){
      plate([[tip*.36,y-8],[tip*.58,y-24],[tip*.73,y-14],[tip*.60,y-7]],dark,color,2.4);
      if(!low)line(tip*.52,y+8,tip*.59,y+22,color,2);
     }
    }
    if(warning)arc(r*.91,-Math.PI/2,-Math.PI/2+tau*q,light,3);
    else if(!echo)line(-r*.08,y-r*.5,0,y,light,3.5);
   }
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

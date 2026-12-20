'use strict';

function drawB293Effect(ctx, effect, viewer, low = false) {
 const {style, x, y, r, team} = effect;
 const art = effect.art ?? {};
 if (style==='b293FistImpact'||style==='b293GrenadeContact') return drawB293Impact(ctx,effect,low);
 if (style?.startsWith('b293Siege')) return drawB293Monolith(ctx,effect,viewer,low);
 if (style?.startsWith('b293Draw')) return drawB293Shigure(ctx,effect,viewer,low);
 if (!style?.startsWith('b293Deck')) return false;
 const q = effect.max ? Math.max(0, Math.min(1, 1 - effect.life / effect.max)) : 0;
 const ally = viewer == null || team === viewer;
 const edge = ally ? '#91eee0' : '#ffab8e';
 const core = ally ? '#e4fff3' : '#fff0dc';
 const base = ally ? '#294957' : '#55363a';
 const line = (x1, y1, x2, y2, color, width) => {
  ctx.strokeStyle = color;
  ctx.lineWidth = width;
  ctx.beginPath();
  ctx.moveTo(x1, y1);
  ctx.lineTo(x2, y2);
  ctx.stroke();
 };
 const path = (points, fill, stroke, width) => {
  ctx.beginPath();
  for (const [i, [px, py]] of points.entries()) {
   if (i === 0) ctx.moveTo(px, py);
   else ctx.lineTo(px, py);
  }
  ctx.closePath();
  if (fill) { ctx.fillStyle = fill; ctx.fill(); }
  if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = width; ctx.stroke(); }
 };
 ctx.save();
 try {
  ctx.translate(x, y);
  if (style === 'b293DeckLive') {
   const expiring = art.left < 1.15;
   path([[-r,0],[r,0],[r-5,8],[-r+5,8]], base, edge, 1.4);
   line(-r, 0, r, 0, expiring ? '#ffd785' : core, 2.5);
   for (let d = -1; d <= 1; d += 2) {
    path([[d*r,0],[d*(r-8),0],[d*(r-13),8],[d*(r-5),8]], edge);
   }
   if (!low) {
    for (let x = -r + 17; x < r - 12; x += 15) line(x,7,x+5,2,edge,1.2);
   }
   if (expiring) line(-r+3, 8, -r+3+(r*2-6)*Math.max(0,art.left/1.15), 8, '#ffe4a2', 2.2);
   if (art.boost) {
    for (const d of [-1, 1]) {
     line(d*r*.42-5,-4,d*r*.42,-11,edge,1.5);
     line(d*r*.42,-11,d*r*.42+5,-4,edge,1.5);
    }
   }
  } else if (style === 'b293DeckBuild' || style === 'b293DeckPreview' || style === 'b293DeckInvalid') {
   const invalid = style === 'b293DeckInvalid';
   const color = invalid ? '#ff8e83' : edge;
   ctx.setLineDash([7, 4]);
   line(-r, 0, r, 0, color, 2.3);
   ctx.setLineDash([]);
   for (const d of [-1, 1]) line(d*r, -9, d*r, 7, color, 2.1);
   if (invalid) {
    line(-7,-12,7,2,color,2.4);
    line(7,-12,-7,2,color,2.4);
   } else if (effect.max) {
    const reach = r * (.2 + q*.8);
    line(-reach, -8*(1-q), reach, -8*(1-q), art.tier ? '#ffda97' : core, 3);
   }
  } else if (style === 'b293DeckFade') {
   ctx.globalAlpha *= 1-q;
   for (const d of [-1,1]) line(d*r*(1-q*.72),q*8,d*r*.12,q*13,edge,3);
  } else if (style === 'b293DeckLock') {
   ctx.globalAlpha *= 1-q;
   line(-r, 0, r, 0, core, 4);
   for (const d of [-1,1]) line(d*(r-3),-13*q,d*(r-3),-3,edge,2.7);
  } else {
   const ult = style === 'b293DeckUlt' || style === 'b293DeckImpact';
   const radius = r;
   const sides = ult ? 8 : 6;
   const points = Array.from({length:sides}, (_,i) => {
    const a = (i+.5)*Math.PI*2/sides;
    return [Math.cos(a)*radius,Math.sin(a)*radius];
   });
   ctx.globalAlpha *= ult ? .6 + .4*q : 1-q*.55;
   path(points, ult ? '#f3c98121' : null, ult ? '#ffe1a2' : edge, ult ? 4 : 3);
   if (art.linked || ult) {
    for (const d of [-1,1]) {
     const h = radius*.72;
     line(d*h,-h*.46,d*h,h*.46,core,2.5);
     line(d*h,h*.46,d*h*.55,h*.46,core,2.5);
    }
   }
  }
 } finally {
  ctx.restore();
 }
 return true;
}

function drawB293Shigure(ctx,effect,viewer,low){
 const {x,y,r,style,angle=0,life,max}=effect,art=effect.art??{};
 const q=Math.max(0,Math.min(1,1-life/max)),energy=1-q;
 const silver='#e6fff6',jade='#73ddc3',violet='#a595da';
 const line=(x,y,u,v,color,width)=>{
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(u,v);ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke();
 };
 ctx.save();
 try{
  ctx.translate(x,y);ctx.rotate(angle);ctx.lineCap='round';
  if(style==='b293DrawSlash'){
   const stage=art.stage||0,edge=art.ult&&stage===2?'#ffcf91':stage===1?violet:jade;
   const arc=art.arc??1.25,lo=-arc,hi=arc;
   const head=stage===1?lo:hi,tail=stage===1?hi:lo;
   ctx.globalAlpha*=energy**.59;
   ctx.beginPath();ctx.arc(0,0,r,lo,hi);
   ctx.arc(0,0,r*(art.ult&&stage===2?.81:.91),hi,lo,true);
   ctx.closePath();ctx.fillStyle=edge;ctx.fill();
   ctx.beginPath();ctx.arc(0,0,r-2,Math.min(head,tail*.78),Math.max(head,tail*.78));
   ctx.strokeStyle=silver;ctx.lineWidth=art.ult&&stage===2?4.1:2.6;ctx.stroke();
   if(art.ult&&stage===2)line(r*.2,-r*.19,r*.88,r*.20,edge,6.2);
   if(!low)for(let i=0;i<5;i++){
    const at=lo+(hi-lo)*i/4,ux=Math.cos(at),uy=Math.sin(at);
    line(ux*r*(1+q*.12),uy*r*(1+q*.12),ux*r*(1.06+q*.15),uy*r*(1.06+q*.15),silver,1.7);
   }
  }else if(style==='b293DrawTrail'){
   ctx.globalAlpha*=energy*.65;line(-r,-5,0,-5,jade,2.4);line(-r*.58,5,4,2,silver,1.4);
  }else{
   const warn=style==='b293DrawEchoWarn',hit=style==='b293DrawEchoHit',guard=style==='b293DrawEchoGuard';
   const edge=viewer!=null&&effect.team!==viewer?'#ffb194':jade;
   ctx.globalAlpha*=warn?.90:energy;
   if(warn){
    ctx.setLineDash([4,5]);ctx.beginPath();ctx.arc(0,0,r,0,Math.PI*2);
    ctx.strokeStyle=edge;ctx.lineWidth=2;ctx.stroke();ctx.setLineDash([]);
    ctx.beginPath();ctx.arc(0,0,r-5,-Math.PI/2,-Math.PI/2+Math.PI*2*q);
    ctx.strokeStyle=silver;ctx.lineWidth=2.5;ctx.stroke();
    line(-r*.40,r*.22,r*.40,-r*.22,violet,2);
   }else if(hit){
    line(-r*.86,r*.46,r*.86,-r*.46,silver,5);
    line(-r*.63,r*.45,r*.66,-r*.31,edge,2.2);
   }else if(guard){
    line(-r*.40,-r*.12,0,r*.32,edge,2.5);
    line(0,r*.32,r*.40,-r*.12,edge,2.5);
   }else{
    for(const d of [-1,1])line(d*r*(.52+.20*q),-4,d*r*(.82+.12*q),-8,edge,1.8);
   }
  }
 }finally{ctx.restore();}
 return true;
}

function drawB293Monolith(ctx,effect,viewer,low){
 const {style,x,y,r,angle=0,team}=effect,art=effect.art??{};
 const q=effect.max?Math.max(0,Math.min(1,1-effect.life/effect.max)):0;
 const edge=team===viewer?'#a8d8e1':'#ff9d85',copper='#e4a568',core='#fff2ce';
 const line=(x,y,u,v,color,width)=>{
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(u,v);ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke();
 };
 const flash=(points,color)=>{
  ctx.beginPath();
  for(const [i,[px,py]] of points.entries()){if(i===0)ctx.moveTo(px,py);else ctx.lineTo(px,py);}
  ctx.closePath();ctx.fillStyle=color;ctx.fill();
 };
 ctx.save();
 try{
  ctx.translate(x,y);ctx.rotate(angle);ctx.lineCap='round';
  if(style==='b293SiegeSight'){
   ctx.globalAlpha*=.34+q*.51;
   ctx.setLineDash([12,9]);line(0,0,r,0,art.ult?copper:edge,art.ult?2.7:1.7);ctx.setLineDash([]);
   if(art.through)line(art.through,-8,art.through,8,copper,2.8);
  }else if(style==='b293SiegeBase'||style==='b293SiegeDeploy'||style==='b293SiegeFold'){
   const phase=style==='b293SiegeBase'?1:style==='b293SiegeDeploy'?q:1-q;
   flash([[-r*.6,0],[r*.6,0],[r*.46,4],[-r*.46,4]],'#28353e');
   line(-r*.6,0,r*.6,0,edge,2.6);
   for(const d of [-1,1]){
    line(d*r*.53,0,d*r*.20,-15*phase,'#273643',5);
    line(d*r*.53,0,d*r*.20,-15*phase,edge,1.9);
   }
   line(-r*.26,-15*phase,r*.26,-15*phase,art.loaded?core:copper,3.3);
  }else if(style==='b293SiegeMuzzle'){
   ctx.globalAlpha*=(1-q)**.6;
   const z=r*(.54+q*.63),wide=art.ult?13:art.planted?9:6;
   flash([[0,-wide*.28],[z*.28,-wide],[z*.47,-wide*.40],[z,0],[z*.47,wide*.40],[z*.28,wide],[0,wide*.28]],copper);
   flash([[0,-2],[z*.35,-wide*.43],[z*.84,0],[z*.35,wide*.43],[0,2]],core);
   if(art.ult||art.planted){
    for(const d of [-1,1])line(z*.15,d*(wide+q*16),z*.56,d*(wide*.36+q*24),edge,art.ult?4:2.8);
   }
  }else{
   ctx.globalAlpha*=1-q;
   const pierce=style==='b293SiegePierce';
   line(-r*.55,0,r*(pierce?1.25:.36),0,core,pierce?4.1:2.8);
   for(let i=0;i<(low?3:6);i++){
    const d=i%2?1:-1,u=(i+1)*r*.12;
    line(-u*.17,d*u*.2,u*(.4+q),d*u*(.54+q*.3),copper,pierce?2.6:1.6);
   }
  }
 }finally{ctx.restore();}
 return true;
}

function drawB293Impact(ctx,effect,low){
 const {style,x,y,r,angle=0,life,max}=effect,art=effect.art??{};
 const q=Math.max(0,Math.min(1,1-life/max)),fist=style==='b293FistImpact';
 const primary=fist?'#aaa2fc':'#ffc486',core=fist?'#f4eeff':'#fff4c9',dark=fist?'#383056':'#644132';
 ctx.save();
 try{
  ctx.translate(x,y);ctx.rotate(angle);ctx.lineCap='round';ctx.globalAlpha*=1-(q*.81);
  if(!fist){
   ctx.beginPath();ctx.arc(0,0,r,0,Math.PI*2);ctx.strokeStyle=primary;ctx.lineWidth=1.9;ctx.stroke();
  }
  const count=fist?art.hook?5:art.rip?6:4:art.heavy?8:6;
  const reach=r*(art.hit===false?.40:.58+q*.42),spread=fist?art.hook?1.22:.68:Math.PI;
  for(let i=0;i<(low?Math.min(count,4):count);i++){
   const a=(i/(count-1)*2-1)*spread,px=Math.cos(a)*reach,py=Math.sin(a)*reach;
   ctx.beginPath();ctx.moveTo(px*.14,py*.14);
   ctx.lineTo(px*.64-py*.13,py*.64+px*.13);ctx.lineTo(px,py);
   ctx.lineTo(px*.59+py*.10,py*.59-px*.10);ctx.closePath();
   ctx.fillStyle=i%2===0?primary:dark;ctx.fill();ctx.strokeStyle=core;ctx.lineWidth=art.rip||art.heavy?2.4:1.5;ctx.stroke();
  }
  ctx.fillStyle=core;const focus=fist?art.hit?4:2:art.heavy?8:5;
  ctx.fillRect(-focus,-focus,focus*2,focus*2);
 }finally{ctx.restore();}
 return true;
}

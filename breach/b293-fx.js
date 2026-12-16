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

// One load-bearing assembly. The top follows the rendered support hand,
// while the pads stay on the original support surface even during kickback.
function b313Mount(ctx,art,edge,phase,hostile){
 const {left,right,dx,dy,loaded}=art;
 const q=Math.max(0,Math.min(1,phase)),open=q*(2-q);
 const hx=dx*open,hy=-4+(dy+4)*q*q*(3-2*q);
 ctx.save();
 ctx.lineCap='butt';
 for(const side of [-1,1]){
  const end=side<0?left:right,x=end*(.25+.75*open);
  const foot=Math.min(7,Math.abs(end)*.45);
  ctx.fillStyle='#121f28';ctx.fillRect(x-foot,-4,foot*2,4);
  ctx.fillStyle='#89959a';ctx.fillRect(x-foot,-4,foot*2,1.4);
  const j=hx+side*3*open,k=hy+2;
  const bar=(t,u,col,w)=>{
   ctx.strokeStyle=col;ctx.lineWidth=w;ctx.beginPath();
   ctx.moveTo(x+(j-x)*t,-3+(k+3)*t);ctx.lineTo(x+(j-x)*u,-3+(k+3)*u);ctx.stroke();
  };
  bar(0,1,'#101e29',7);bar(.04,1,'#9babab',3.3);
  bar(0,.57,'#495960',6);bar(.05,.5,'#708186',2);
  const load=(art.drive||0)*.032;
  bar(.47-load,.58-load,edge,5.5);
  // The shoe takes the load after the upper support starts travelling.
  if(load>0){
   ctx.fillStyle='#c2cdd0';ctx.fillRect(x-foot,-3,foot*2,1.8);
   ctx.fillStyle='#e8bd82';ctx.fillRect(x-3,-5-load*27,6,2+load*27);
  }
  // Flat ally shoe versus a raised hostile tooth. Both end at the platform.
  ctx.fillStyle=edge;
  if(hostile){
   ctx.beginPath();ctx.moveTo(x-foot,-1);ctx.lineTo(x,-7);ctx.lineTo(x+foot,-1);ctx.fill();
  }else ctx.fillRect(x-foot,-4,2*foot,3);
 }
 ctx.translate(hx,hy);
 ctx.fillStyle='#13232d';ctx.fillRect(-9,-4,18,8);
 ctx.fillStyle='#60777c';ctx.fillRect(-8,-3,16,5);
 ctx.fillStyle='#16252b';ctx.fillRect(-6,-2,12,3);
 if(loaded){
  // The carrier rises with the foot, then seats into the moving saddle.
  const feed=Math.min(1,Math.max(0,(q-.52)/.42)),offset=(1-feed)**2;
  ctx.translate(-Math.sign(dx)*9*offset,6*offset);
  ctx.fillStyle='#b86e36';ctx.fillRect(-7,-2,14,4);
  ctx.fillStyle='#ffd182';ctx.fillRect(-6,-2,12,2.5);
  ctx.fillStyle='#fff4c8';ctx.fillRect(-6,-2,8,1.4);
 }
 ctx.restore();
}

function b313MassRound(ctx,s){
 const rail=s.rail,mount=s.b293Siege,heavy=rail||mount;
 const len=rail?51:mount?35:s.wallPierce===0?31:25,h=rail?6:mount?5:2.8;
 ctx.save();
 const metal=ctx.createLinearGradient(0,-h,0,h);
 for(const [t,c] of [[0,'#5b7384'],[.24,'#ebffff'],[.42,'#91a5ab'],[.53,'#40515a'],[1,'#18262e']])metal.addColorStop(t,c);
 const wake=ctx.createLinearGradient(-len-31,0,-len,0);
 wake.addColorStop(0,'#dbf5ff00');wake.addColorStop(1,'#b4e3ec99');
 ctx.fillStyle=wake;ctx.fillRect(-len-31,-1,32,2);
 ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(-10,-h);ctx.lineTo(-len,-h);
 ctx.lineTo(-len-3,0);ctx.lineTo(-len,h);ctx.lineTo(-10,h);ctx.closePath();
 ctx.fillStyle=metal;ctx.fill();ctx.strokeStyle='#162530';ctx.lineWidth=1;ctx.stroke();
 if(heavy){
  for(const d of [-1,1]){
   ctx.beginPath();ctx.moveTo(-len+3,d*2);ctx.lineTo(-len-5,d*(h+2));
   ctx.lineTo(-len+8,d*h);ctx.lineTo(-len+13,d*2);ctx.closePath();
   ctx.fillStyle=rail?'#82b5c9':'#bf7441';ctx.fill();
   ctx.strokeStyle='#e7fbff';ctx.stroke();
  }
  if(mount){
   ctx.fillStyle='#bc572c';ctx.fillRect(-len+5,-h,6,2*h);
   ctx.fillStyle='#ffd480';ctx.fillRect(-len+5,-h,2,2*h);
  }
  if(rail){ctx.fillStyle='#efffff';ctx.fillRect(-len+12,-1,19,2);}
 }
 // B313q attribution by shape (shared rule with Ricochet): own rounds carry a white
 // rear fletch, a same-team Monolith's rounds an open driving band, enemy rounds a
 // filled red band. With several mounts firing together the owner reads by silhouette.
 const viewer=typeof me!=='undefined'?me:null;
 if(viewer){
  const own=s.a===viewer,mate=!own&&s.a.team===viewer.team,x=-12-(heavy?6:0),bh=h+1.6;
  ctx.lineWidth=1.4;
  if(own){
   for(const d of [-1,1]){
    ctx.beginPath();ctx.moveTo(-len-2,0);ctx.lineTo(-len-11,d*(h+5));
    ctx.strokeStyle='#0d1820';ctx.lineWidth=3.6;ctx.stroke();
    ctx.strokeStyle='#f4ffff';ctx.lineWidth=1.7;ctx.stroke();
   }
  }else if(mate){
   ctx.strokeStyle='#8ed4e8';ctx.strokeRect(x-1.5,-bh,3,bh*2);
  }else{
   ctx.fillStyle='#ff9481';ctx.fillRect(x-1.5,-bh,3,bh*2);
   ctx.strokeStyle='#3a1610';ctx.strokeRect(x-1.5,-bh,3,bh*2);
  }
 }
 ctx.restore();
}

function drawB293Monolith(ctx,effect,viewer,low){
 const {style,x,y,r,angle=0,team}=effect,art=effect.art??{};
 const q=effect.max?Math.max(0,Math.min(1,1-effect.life/effect.max)):0;
 const edge=team===viewer?'#8ed4e8':'#ff9481',hot='#ffb366',core='#ecffff';
 const line=(x,y,u,v,color,width)=>{
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(u,v);ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke();
 };
 const plane=(points,color)=>{
  ctx.beginPath();for(const [px,py] of points)ctx.lineTo(px,py);
  ctx.closePath();ctx.fillStyle=color;ctx.fill();
 };
 ctx.save();
 try{
  ctx.translate(x,y);ctx.rotate(angle);ctx.lineCap='butt';
  if(style==='b293SiegeSight'){
   // The continuous centre is always the gameplay preview, even at low density.
   ctx.globalAlpha*=.48+q*.45;
   line(0,0,r,0,'#172831',art.ult?3.6:2.6);line(0,0,r,0,edge,art.ult?2:1.5);
   // Attach one S or two Q vanes to the muzzle, even on overlapping sight lines.
   for(let i=0;i<(art.ult?2:1);i++){
    const t=6+12*i+5*q;
    if(t+10>r)break;
    for(const d of [-1,1]){
     const h=d*(art.ult?8:6);
     plane([[t,h],[t+5,h],[t+10,d],[t+5,d]],edge);
    }
   }
   if(art.through){
    const u=art.through;
    for(const d of [-1,1])line(u-6,d*9,u,d*2,hot,3);
   }
   if(art.ult){
    // Traverse the actual warning segment and close the two pressure fronts.
    const head=r*q,step=Math.min(110,head),gap=2+10*(1-q)**2;
    for(const d of [-1,1]){
     const u=d*gap;
     plane([[0,0],[Math.min(r,33),u],[Math.min(154,r),0]],'#aedce854');
     line(head-step,u,head,0,core,1.6);
    }
   }
  }else if(style==='b293SiegeFold'||style==='b293SiegeBase'||style==='b293SiegeDeploy'){
   // The standalone FX lab has no actor. Supply its static support pose
   // only there. A live fold without a rendered mount has nothing to detach.
   const fold=style==='b293SiegeFold';
   if(fold&&art.left==null&&effect.owner!=null)return true;
   const mount=art.left!=null?art:{left:-23,right:23,dx:28,dy:-30,phase:1,loaded:art.loaded??true};
   if(fold)ctx.globalAlpha*=Math.min(1,(1-q)*3);
   b313Mount(ctx,mount,edge,fold?mount.phase*(1-q):style==='b293SiegeDeploy'?q:1,team!==viewer);
  }else if(style==='b293SiegeMuzzle'){
   const ult=art.ult,heavy=ult||art.planted;
   const z=r*(.24+.58*Math.sin(Math.PI*Math.min(1,q*2.4))+.17*q),wide=ult?16:heavy?10:5;
   const alpha=ctx.globalAlpha;
   ctx.globalAlpha*=Math.max(0,1-q*2.5);
   plane([[0,-2],[z*.32,-wide*.6],[z,0],[z*.4,wide*.5],[0,2]],art.planted?hot:edge);
   plane([[0,-2],[z*.32,-wide*.3],[z*.76,0],[z*.23,wide*.32],[0,2]],core);
   ctx.globalAlpha=alpha*(1-q)**1.45;
   for(const d of [-1,1]){
    const v=wide*(.35+q*1.9),u=q*16;
    plane([[u,d*v*.3],[u+6,d*v],[u+wide,d*v*1.18],[u+wide*.65,d*v*.62]],heavy?hot:'#93b8bf');
    if(ult){
     const m=6+58*q;
     plane([[m,0],[m-14,d*v],[m+4,d*v*.76],[m+22,d*2]],'#b7e2eb8c');
     line(m+2,d*2,m-9,d*v,core,2.6);
    }
   }
  }else if(style==='b293SiegePierce'||style==='b293SiegeImpact'){
   const through=style==='b293SiegePierce'||art.pass,wall=art.wall,ult=art.ult;
   const z=r*(.35+.7*Math.sqrt(q)),spread=ult?1:.78;
   ctx.globalAlpha*=(1-q)**1.2;
   // B313q: a body hit after a wall breach is the second, weaker beat (the round lost
   // 20% in the wall). No bright core: the slug lands dark and pressed, wall grit rides
   // in with it, and a flat compression arc follows a moment later.
   const after=art.after&&!wall;
   if(after){
    const k=Math.min(1,q/.16);
    plane([[-z*.7,0],[-2,-3.4*k],[z*.42,-1.6],[z*.42,1.6],[-2,3.4*k]],'#2a3540');
    line(-z*.7,0,z*.42,0,edge,1.6*(1-q));
    if(q>.12){
     const m=Math.min(1,(q-.12)/.3),rx=3+z*.28*m,ry=5+z*.55*m;
     ctx.beginPath();ctx.ellipse(z*.12,0,rx,ry,0,-1.25,1.25);
     ctx.strokeStyle=hot;ctx.lineWidth=2.2*(1-m*.7);ctx.stroke();
    }
   }else if(through)plane([[-z*.55,0],[0,-4],[z,0],[2,3]],core);
   else line(-12,0,0,0,core,3*(1-q));
   // Stopped impacts shed fragments back toward the source. Breaches
   // eject a broken slab downrange, with gravity in world coordinates.
   for(let i=0;i<(low?3:wall||ult?6:4);i++){
    const d=i%2?1:-1,u=(through?1:-1)*z*(.18+(i*7%5)*.17);
    const v=d*z*(.22+i*.105)*spread,g=46*q*q;
    const px=u+Math.sin(angle)*g,py=v+Math.cos(angle)*g;
    const w=(wall?6:ult?4.8:3)*(1-q*.73),ink=i%2?edge:hot;
    line(u*.18,v*.09,px,py,ink,1.4*(1-q));
    ctx.save();ctx.translate(px,py);ctx.rotate(d*(.6+i+q*4));
    plane([[-w,-w*.3],[w*.54,-w*.6],[w,w*.5],[-w*.6,w*.62]],wall||after&&i%2?'#617581':'#b68454');
    line(-w,-w*.3,w*.54,-w*.6,core,1.4);ctx.restore();
   }
   if(ult&&through&&!after){
    // A short, flattened wake breaks into separate strips at the point of impact.
    const a=ctx.globalAlpha;
    ctx.globalAlpha*=Math.max(0,1-q*2.4);
    for(const d of [-1,1]){
     const v=d*(5+q*24);
     plane([[-z*1.5,0],[-z*.52,v*.36],[4,v],[z*.44,v*.8],[z,0]],'#9dcada80');
     line(-z*.56,v*.25,0,v,core,2.2);
    }
    ctx.globalAlpha=a;
   }
   if((ult||wall)&&!after)for(const d of [-1,1]){
    const v=d*z*.62;
    plane([[0,0],[-5,v*.45],[-2,v],[5,v*.36]],wall?'#ccd7dca8':'#cbeefaae');
    line(0,d*2,-2,v,core,2*(1-q));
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

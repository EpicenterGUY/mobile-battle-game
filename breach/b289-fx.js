'use strict';

const B289_EFFECTS=new Set([
 'b289PrecisionShot','b289BurstShot','b289PrecisionHit','b289ScatterHit',
 'b289Morph','b289Gate','b289Intercept','b289Sweep','b289Protocol','b289Service'
]);

function drawB289Effect(ctx,f,ownTeam,low=false){
 const k=f.style;
 if(!B289_EFFECTS.has(k))return false;
 const art=f.art||{},r=f.r,q=Math.max(0,Math.min(1,1-f.life/Math.max(.001,f.max)));
 const allied=f.team===ownTeam,team=allied?'#98f0eb':'#ff9b86',ice='#c0fff0',hot='#ffc075',white='#fffde5',ink='#162733';
 const z=r*(.60+.40*q);
 function stroke(points,c,w){
  ctx.beginPath();ctx.moveTo(...points[0]);for(const p of points.slice(1))ctx.lineTo(...p);
  ctx.strokeStyle=c;ctx.lineWidth=w;ctx.stroke();
 }
 function poly(points,fill,edge,w){
  ctx.beginPath();ctx.moveTo(...points[0]);for(const p of points.slice(1))ctx.lineTo(...p);ctx.closePath();
  ctx.fillStyle=fill;ctx.fill();if(edge){ctx.strokeStyle=edge;ctx.lineWidth=w;ctx.stroke();}
 }
 function arc(radius,lo,hi,c,w,x=0){
  ctx.beginPath();ctx.arc(x,0,radius,lo,hi);ctx.strokeStyle=c;ctx.lineWidth=w;ctx.stroke();
 }
 function axis(x,y,t,c){
  poly([[x-t,y],[x-2,y-t*.5],[x+t,y],[x+2,y+t*.5]],ink,c,2);
  stroke([[x-t*.58,y],[x+t*.65,y]],white,2);
 }
 const hinge=(x,y,w,h,sign,col)=>poly([[x-sign*w,y-h],[x,y-h],[x+sign*w*.42,y],[x,y+h],[x-sign*w,y+h],
  [x-sign*w*.38,y]],ink,col,2.4);
 ctx.save();
 try{
  ctx.translate(f.x,f.y);ctx.rotate(f.angle||0);
  ctx.lineJoin='round';ctx.lineCap='round';ctx.globalAlpha*=k==='b289Gate'?1:(1-q)**.53;
  if(k==='b289Gate'||k==='b289Intercept'){
   const L=art.length||0,warning=k==='b289Gate',armed=art.armed;
   if(L<1)return true;
   if(warning){
    const edgeWidth=armed?2.7:2;
    ctx.setLineDash(allied?armed?[]:[8,5]:armed?[12,5]:[6,7]);
    for(const d of [-1,1])stroke([[0,d*r],[L,d*r]],team,edgeWidth);
    arc(r,Math.PI/2,Math.PI*1.5,team,edgeWidth);
    arc(r,-Math.PI/2,Math.PI/2,team,edgeWidth,L);
    ctx.setLineDash([]);
    const step=Math.max(44,L/(low?5:9));
    for(let x=step*.55;x<L;x+=step)hinge(x,0,8,6,1,armed?team:'#a3bcc4');
    stroke([[0,0],[Math.min(L,L*(armed?1:.25+q*.75)),0]],armed?ice:'#75929a',armed?2.8:1.5);
   }else{
    poly([[0,-4],[L*.22,-r*.57],[L*.85,-5],[L,0],[L*.85,5],[L*.22,r*.57],[0,4]],'#315b67',ice,2.6);
    stroke([[0,0],[L,0]],ink,9);stroke([[0,0],[L,0]],ice,5);stroke([[0,0],[L,0]],white,2.6);
    for(const x of [L*.23,L*.53,L*.80])hinge(x,0,10,Math.min(10,r*.72),1,white);
   }
   return true;
  }
  if(k==='b289Morph'){
   const col=art.armor?'#b1f5bf':art.burst?hot:ice;
   for(const d of [-1,1]){
    const y=d*(5+11*q);
    hinge(z*.38,y,12,5,1,col);hinge(-z*.28,y,10,4,-1,col);
    stroke([[-z*.33,y],[z*.39,y]],col,2.5);
   }
   axis(0,0,9,col);
  }else if(k==='b289Protocol'){
   for(const d of [-1,1]){
    const x=d*z*.47,y=d*z*.24;
    poly([[x-d*z*.22,y-8],[x+d*z*.20,y-14],[x+d*z*.40,y],[x+d*z*.20,y+14],[x-d*z*.22,y+8]],'#2a3b4a',d<0?ice:hot,3);
    stroke([[x-d*6,y],[x+d*z*.28,y]],white,3.3);
    hinge(x+d*z*.33,y,8,7,d,white);
   }
   axis(0,0,art.asc?14:11,white);
  }else if(k==='b289Sweep'){
   const span=art.arc||.77,reach=r*(.83+.16*q);
   ctx.beginPath();ctx.moveTo(0,0);ctx.arc(0,0,r,-span,span);ctx.closePath();ctx.clip();
   ctx.setLineDash(allied?[]:[9,5]);arc(r-.8,-span,span,team,3.5);ctx.setLineDash([]);
   for(const d of [-1,0,1]){
    ctx.save();ctx.rotate(d*span*.61);
    poly([[reach*.12,0],[reach*.51,-9],[reach*.86,-9],[reach*.99,0],[reach*.80,9],[reach*.37,4]],
     '#894e36',hot,2.8);
    stroke([[reach*.33,0],[reach*.88,0]],white,3.4);
    if(!low)hinge(reach*.71,6,10,3,art.back?-1:1,team);
    ctx.restore();
   }
  }else if(k==='b289PrecisionShot'){
   poly([[0,-2],[z*.32,-8],[z*.89,-3],[z,0],[z*.89,3],[z*.32,8],[0,2]],'#36636e',ice,3);
   stroke([[0,0],[z*.92,0]],white,4);
   hinge(z*.32,0,7,9,-1,ice);
  }else if(k==='b289PrecisionHit'){
   axis(0,0,z*.43,ice);
   for(const d of [-1,1]){
    poly([[-z*.22,0],[z*.21,d*z*.66],[z*.85,d*z*.37],[z*.52,d*z*.10]],'#37676d',ice,2.4);
    stroke([[z*.09,0],[z*.52,d*z*.31]],white,3.3);
   }
   if(!low)arc(z*.69,-1.10,1.10,white,3);
  }else if(k==='b289BurstShot'||k==='b289ScatterHit'){
   for(const d of [-1,1]){
    const end=z*(k==='b289BurstShot'?1:.83);
    poly([[0,d*2],[end*.47,d*8],[end,d*3],[end*.6,d*.5]],'#85513c',hot,2.5);
    stroke([[end*.12,d*2],[end*.78,d*4]],white,2.6);
   }
   if(k==='b289ScatterHit')hinge(0,0,6,4,-1,hot);
  }else{
   for(let i=0;i<(art.n||1);i++)hinge(-8+i*8,-12-q*7,4,8,1,'#abf1bd');
   stroke([[-10,0],[0,-5],[10,0]],ice,2.4);
  }
  return true;
 }finally{ctx.restore();}
}

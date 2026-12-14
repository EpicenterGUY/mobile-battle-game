'use strict';

// Geometry comes from combat. Decorative pieces stay within the action silhouette.
const B288_EFFECTS = new Set([
 'b288PrismHit','b286PrismDeploy','b286PrismNode','b286PrismPulse','b286PrismBeam',
 'b288SwitchShot','b260Hit','b286Cross','b286Step',
 'b261Punch','b261Drive','b261Counter','b261Ult','b261Echo','b288FistHit',
 'b269Hop','b266BeastHit','b266Summon','b288BeastDamage',
 'b264Hit','b255Hit','b108BloomE','b108BloomWard',
 'b55Jab','b55Hook','b55Upper','b268Hit','b288ChronosFail'
]);

function drawB288Effect(ctx,f,ownTeam,low=false){
 const k=f.style;
 if(!B288_EFFECTS.has(k))return false;
 const q=Math.max(0,Math.min(1,1-f.life/Math.max(.001,f.max))),r=f.r,a=f.art||{};
 const enemy=f.team!==undefined&&f.team!==ownTeam,edge=enemy?'#ff9a8e':'#abecff';
 const white='#fff6dc',ink='#182330',mint='#aaf9e0',gold='#ffc17e',tau=2*Math.PI;
 const rt=r*(.47+.53*q),peak=Math.sin(Math.PI*Math.min(1,q*1.14));
 function line(x,y,X,Y,c,w){
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(X,Y);ctx.strokeStyle=c;ctx.lineWidth=w;ctx.stroke();
 }
 function arc(x,y,R,lo,hi,c,w){
  if(R<=0)return;
  ctx.beginPath();ctx.arc(x,y,R,lo,hi);ctx.strokeStyle=c;ctx.lineWidth=w;ctx.stroke();
 }
 function poly(points,c,stroke,w=1){
  ctx.beginPath();ctx.moveTo(...points[0]);for(const p of points.slice(1))ctx.lineTo(...p);ctx.closePath();
  if(c){ctx.fillStyle=c;ctx.fill();}if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=w;ctx.stroke();}
 }
 function boundary(R=r,span=Math.PI,c=edge){
  arc(0,0,R,-span,span,ink,4.3);ctx.setLineDash(enemy?[7,5]:[]);
  arc(0,0,R,-span,span,c,2.2);ctx.setLineDash([]);
 }
 function around(n,fn,phase=0){
  for(let i=0;i<n;i++){ctx.save();ctx.rotate(i*tau/n+phase);fn(i);ctx.restore();}
 }
 function facet(x,y,z,c=mint){
  poly([[x-z,y],[x,y-z*.68],[x+z,y],[x,y+z*.68]],ink,c,2);
  poly([[x-z,y],[x,y-z*.68],[x+z,y],[x+z*.17,y-z*.12]],c,white,1);
 }
 function strike(z,c=gold,strong=false){
  for(const [i,d] of [-1,1].entries()){
   const h=z*(strong?.36:.27);
   poly([[z*.08,0],[z*.46,d*h*.42],[z*.87,d*h],[z*.70,d*h*.33],[z,d*h*.22],[z*.44,d*h*.13]],'#41404e',c,2.3);
   line(z*.20,0,z*.8,d*h*.21,white,strong?3.6:2.4);
   if(!low)facet(z*(.54+i*.18),d*h*1.15,z*.11,c);
  }
 }
 ctx.save();
 try{
  ctx.translate(f.x,f.y);ctx.lineJoin='round';ctx.lineCap='round';
  ctx.globalAlpha*=(1-q)**.68;
  if(k==='b286PrismBeam'){
   ctx.rotate(f.angle||0);
   const L=a.length||140,heavy=a.ultimate,wide=heavy?15:9,spread=Math.min(r*.56,heavy?20:13);
   ctx.lineCap='round';line(0,0,L,0,'#445b7240',r*2);
   ctx.lineCap='butt';ctx.setLineDash(enemy?[8,5]:[]);
   for(const d of [-1,1])line(0,d*r,L,d*r,edge,2.3);
   arc(0,0,r,Math.PI/2,Math.PI*1.5,edge,2.3);arc(L,0,r,-Math.PI/2,Math.PI/2,edge,2.3);
   ctx.setLineDash([]);
   for(const d of [-1,1]){
    poly([[0,0],[L*.24,d*spread],[L*.67,d*spread],[L,0],[L*.62,d*spread*.3],[L*.30,d*spread*.4]],d<0?'#957ce6a0':'#69d5cbb0',undefined);
    line(L*.20,d*spread*.52,L*.78,d*spread*.52,d<0?'#dfc5ff':mint,2.6);
   }
   line(0,0,L,0,ink,wide+7);line(0,0,L,0,mint,wide);line(0,0,L,0,'#f4fffa',heavy?5:3);
   facet(0,0,heavy?14:10);facet(L,0,heavy?14:10);
   return true;
  }
  if(k==='b286PrismNode'||k==='b286PrismPulse'||k==='b286PrismDeploy'||k==='b288PrismHit'){
   if(k==='b286PrismPulse'||k==='b286PrismDeploy')boundary();
   const open=k==='b286PrismDeploy',node=k==='b286PrismNode',hit=k==='b288PrismHit',z=rt*(open?.83:.94);
   around(3,()=>{
    const outer=z*(open?1-.38*q:1);
    poly([[0,-outer],[z*.24,-z*.27],[z*.09,-z*.38],[-z*.21,-z*.22]],'#486f80',mint,node?3:2);
    line(0,-outer,z*.10,-z*.37,white,3);
    if(node&&!low)facet(z*.33,-z*.55,5,'#d2b3ff');
   },hit?f.angle||0:node?.42+q*.3:0);
   facet(0,0,Math.max(3,z*(open?.21:.13)),mint);
   return true;
  }
  if(k==='b288SwitchShot'||k==='b260Hit'||k==='b286Cross'||k==='b286Step'){
   ctx.rotate(f.angle||0);
   if(k==='b286Cross'){
    const separation=Number.isFinite(a.incoming)?a.incoming-(f.angle||0):.72;
    for(const t of [0,separation]){
     ctx.save();ctx.rotate(t);
     poly([[-rt,-4],[-rt*.22,-7],[rt*.93,0],[-rt*.22,7],[-rt,4]],ink,gold,2.4);
     line(-rt*.86,0,rt*.73,0,white,3.5);ctx.restore();
    }
    facet(0,0,rt*.24,white);
   }else if(k==='b286Step'){
    for(const d of [-1,1]){
     const y=d*(a.burst?7:11);
     poly([[-rt*.6,y-4],[rt*.52,y-6],[rt,y],[rt*.52,y+5],[-rt*.6,y+3]],ink,a.burst?gold:mint,2.2);
     line(-rt*.45,y,rt*.57,y,white,2.7);
    }
   }else if(k==='b288SwitchShot'&&!a.burst){
    poly([[0,-2],[rt*.36,-6],[rt,0],[rt*.36,6],[0,2]],ink,mint,2.5);
    line(0,0,rt*.93,0,'#eafff7',3.4);
   }else{
    strike(rt,a.burst||String(a.kind).startsWith('burst')?gold:mint,k==='b288SwitchShot');
    facet(0,0,4);
   }
   return true;
  }
  if(k==='b261Punch'||k==='b261Drive'){
   ctx.rotate(f.angle||0);boundary(r,1.16);
   const drive=k==='b261Drive',z=r*(.76+.22*q);
   if(!drive){
    poly([[z*.24,-7],[z*.74,-19],[z*.93,-13],[z,0],[z*.84,14],[z*.66,10]],'#8e6559',gold,3);
    line(z*.48,-4,z*.90,-4,white,4.1);strike(z*.70,gold);
   }else{
    poly([[z*.34,-z*.56],[z*.67,-z*.49],[z*.86,-5],[z*.71,12],[z*.55,6]],'#9e6a4c',gold,3.4);
    line(z*.46,-z*.44,z*.71,1,white,5);
    for(const d of [-1,1])line(z*.62,2,z*.79,d*13,gold,3);
   }
   return true;
  }
  if(k==='b55Jab'||k==='b55Hook'||k==='b55Upper'){
   ctx.rotate(f.angle||0);
   const hook=k==='b55Hook',upper=k==='b55Upper',span=a.arc??(hook?1.25:upper?.88:.60);
   const z=r*(.76+.24*q);
   boundary(r,span);
   if(hook){
    const pts=[[z*.41,-z*.58],[z*.75,-z*.52],[z,-8],[z*.89,14],[z*.68,10],[z*.8,-2],[z*.60,-z*.33]];
    poly(pts,'#925944',gold,3);line(z*.56,-z*.44,z*.83,-6,white,4);
   }else if(upper){
    poly([[z*.37,7],[z*.64,-z*.39],[z*.87,-z*.47],[z*.72,-z*.16],[z*.91,-2],[z*.66,8]],'#925944',gold,3);
    line(z*.49,5,z*.74,-z*.32,white,4.3);
   }else{
    poly([[z*.15,-5],[z*.67,-9],[z*.94,-6],[z,0],[z*.94,6],[z*.67,9],[z*.15,5]],'#925944',gold,2.6);
    line(z*.39,0,z*.92,0,white,3.3);
   }
   return true;
  }
  if(k==='b268Hit'){
   ctx.rotate(f.angle||0);
   const tight=a.k==='dense'||a.k==='focus',z=rt;
   for(const d of [-1,1]){
    poly([[-z*.68,0],[-z*.3,d*z*.28],[z*.9,d*z*.91],[z*.3,d*z*.24],[z*.6,d*z*.10]],
     '#254d50',mint,tight?2.8:2.2);
    line(-z*.35,0,z*.58,d*z*.68,'#eeffe3',2.3);
   }
   facet(z*.08,0,tight?6:4,mint);
   return true;
  }
  if(k==='b288ChronosFail'){
   const z=r*(.60+.4*q);
   for(const d of [-1,1]){
    poly([[d*z*.86,-z*.64],[d*z*.44,-z*.64],[d*z*.27,-z*.19],[d*z*.58,z*.17],[d*z*.41,z*.64],[d*z*.92,z*.64]],
     '#493a57','#efc9ff',2.8);
    line(d*z*.74,-z*.34,d*z*.60,z*.32,white,2.5);
   }
   line(-z*.29,z*.46,z*.27,-z*.46,'#ffc486',3.5);
   return true;
  }
  if(k==='b255Hit'){
   ctx.rotate(f.angle||0);
   const z=r*(.55+.45*peak);
   if(a.k===-1){
    const x=-z*(.4+.6*q);
    line(0,0,x,-z*.55,gold,2.3);
    line(0,0,x*.55,z*.36,'#d77c39',2);
    line(-3,0,2,0,white,2.4);
    return true;
   }
   if(a.k===0){
    const cut=z*(1-.68*q);
    poly([[-cut,1],[-1,-2],[cut*.96,-1],[0,2]],'#eefaff','#87bfd5',1.3);
    for(const d of [-1,1]){
     const y=d*z*(.28+.52*q);
     line(-4,y,1,y*.4,edge,1.8);
    }
    return true;
   }
   if(a.k===1){
    const x=z*(.08+.45*q),w=z*(.36+.48*peak);
    for(const d of [-1,1]){
     poly([[x,0],[x+3,d*w*.56],[x-6,d*w],[x-4,d*w*.4],[-7,0]],'#6e392b',gold,1.8);
     line(x,0,x+1,d*w*.54,white,2.4);
     line(x-6,d*w,x-10,d*(w+2),edge,2);
    }
    return true;
   }
   const heavy=a.sealed;
   for(const d of [-1,1]){
    const x=heavy?z*(.26+q*.36):-z*.86,y=d*z*(heavy?.85:a.k===2?.58:.32);
    poly([[0,0],[x*.4-4,y*.52],[x,y],[x*.55+2,y*.42]],'#96552c',gold,1.7);
    line(0,0,x*.7,y*.7,white,2);
    if(heavy)line(x-5,y,x+2,y*.78,edge,2.4);
   }
   line(-z*.45,0,z*.24,0,white,heavy?4:2);
   return true;
  }
  if(k==='b264Hit'){
   ctx.rotate(f.angle||0);
   const heavy=a.k==='last'||a.k==='six',z=rt;
   around(heavy?6:3,()=>{
    const radius=z*(heavy?.74:.58);
    arc(0,0,radius,-.28,.28,gold,heavy?3.3:2.5);
    if(heavy)line(radius*.92,0,radius+4,0,white,2.4);
   },q*.45);
   poly([[-z*.51,0],[0,-4],[z*.83,0],[0,4]],'#b16a45',white,2.6);
   return true;
  }
  if(k==='b288FistHit'){
   ctx.rotate(f.angle||0);
   strike(rt,gold,true);facet(0,0,6,white);
   arc(rt*.16,0,rt*.73,-1.08,1.08,white,2.9);
   return true;
  }
  if(k==='b261Counter'||k==='b261Ult'||k==='b261Echo'||k==='b266BeastHit'){
   const inner=a.inner||0,ultimate=k==='b261Ult',echo=k==='b261Echo',counter=k==='b261Counter';
   boundary();if(inner)boundary(inner);
   const wave=inner+(r-inner)*(.42+.56*q);
   around(low?4:ultimate?8:6,(i)=>{
    const start=inner||wave*(i%2?.36:.19),end=Math.max(start+1,wave);
    if(counter){
     poly([[end-20,-11],[end,-9],[end,9],[end-20,11],[end-13,0]],'#744959',gold,2.8);
     line(end-13,-6,end-3,0,white,3);line(end-3,0,end-13,6,white,3);
    }else{
     poly([[start,0],[start+(end-start)*.50,-8],[end-9,-5],[end,0],[end-7,8],[start+(end-start)*.4,5]],
      echo?'#694d53':'#855b49',gold,ultimate?3.1:2.4);
     line(start+(end-start)*.22,0,end-4,-1,white,ultimate?4:2.6);
    }
   },echo?.23:0);
   if(ultimate){
    for(const d of [-1,1])line(d*rt*.12,rt*.23,d*rt*.23,-rt*.36,white,5);
    arc(0,0,rt*.43,.2,Math.PI-.2,gold,4.4);
   }
   return true;
  }
  if(k==='b269Hop'||k==='b266Summon'||k==='b288BeastDamage'){
   if(k==='b288BeastDamage'){strike(rt,'#f49983',true);return true;}
   for(const d of [-1,1]){
    const z=k==='b266Summon'?rt:rt*.7,y=a.drop?rt*.25:-rt*.45;
    poly([[d*z,z*.3],[d*z*.52,y],[d*z*.27,y-z*.22],[d*z*.48,y+z*.27]],'#275448',mint,2.3);
    line(d*z*.82,z*.19,d*z*.36,y,mint,3.2);
   }
   if(k==='b266Summon')facet(0,0,rt*.38,mint);
   return true;
  }
  const ward=k==='b108BloomWard',attack=!!a.attack,c=ward||!attack?'#a7f7c5':'#f7acce';
  boundary(r,Math.PI,attack?edge:c);
  around(low?5:7,()=>{
   const z=rt*(ward?1:.94),h=z*(attack?.16:.10);
   if(ward){
    poly([[z*.67,-h],[z*.91,-h*1.45],[z,-h*.72],[z,h*.72],[z*.91,h*1.45],[z*.67,h]],'#285647',c,2.6);
    line(z*.86,-h*.64,z*.86,h*.64,white,2.4);
   }else{
    ctx.beginPath();ctx.moveTo(z*.29,0);ctx.quadraticCurveTo(z*.62,-h*2,z,0);ctx.quadraticCurveTo(z*.76,h*1.47,z*.29,0);
    ctx.fillStyle=attack?'#93496fb8':'#327663a0';ctx.fill();ctx.strokeStyle=c;ctx.lineWidth=2.8;ctx.stroke();
    line(z*.51,0,z*.86,0,white,3);
    if(!attack)line(z*.69,-6,z*.69,6,c,3);
   }
  },attack?q*.23:0);
  if(attack&&peak>.2)facet(0,0,rt*.12,'#ffc1df');
  return true;
 }finally{ctx.restore();}
}

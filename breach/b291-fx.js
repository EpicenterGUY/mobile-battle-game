/* Procedural combat effects shared by Breach and its B291 lab. */
const B291_FX_COLORS=['#fff0ca','#ffb56c','#b8ddff'];
function drawB291Effect(ctx,f,viewerTeam,low=false){
 const k=f.style;
 if(!k?.startsWith('b291'))return false;
 const {r}=f,q=Math.max(0,Math.min(1,1-f.life/Math.max(.01,f.max))),art=f.art||{};
 const warn=k==='b291DeckWarning',team=f.team===viewerTeam?'#9ef0ed':'#ff9a89';
 const tint=B291_FX_COLORS[art.index]||'#d0efd4',light='#f8fff1',dark='#1d3037';
 const line=(x,y,X,Y,color,width)=>{
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(X,Y);ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke();
 };
 const arc=(radius,a,b,color,width)=>{
  ctx.beginPath();ctx.arc(0,0,radius,a,b);ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke();
 };
 const poly=(points,fill,edge,width)=>{
  ctx.beginPath();ctx.moveTo(...points[0]);
  for(let i=1;i<points.length;i++)ctx.lineTo(...points[i]);
  ctx.closePath();ctx.fillStyle=fill;ctx.fill();ctx.strokeStyle=edge;ctx.lineWidth=width;ctx.stroke();
 };
 ctx.save();
 try{
  ctx.translate(f.x,f.y);ctx.rotate(f.angle||0);ctx.lineJoin=ctx.lineCap='round';
  ctx.globalAlpha*=warn||k==='b291StakeWarning'?.86:Math.pow(1-q,.53);
  if(warn||k==='b291DeckImpact'){
   arc(r,0,Math.PI*2,dark,5);
   if(art.stack){
    if(f.team!==viewerTeam)ctx.setLineDash([5,5]);
   }else if(warn)ctx.setLineDash(f.team===viewerTeam?[7,4]:[4,5]);
   arc(r,0,Math.PI*2,team,2.5);ctx.setLineDash([]);
   const half=r*(.22+q*.59),foot=r*.29;
   for(const d of [-1,1]){
    line(d*half,foot,d*half,-foot*.5,dark,7);
    line(d*half,foot,d*half,-foot*.5,team,3);
    line(d*half,-foot*.5,d*(half-10),-foot,tint,2.4);
   }
   if(warn){
    arc(r*.90,-Math.PI/2,-Math.PI/2+Math.PI*2*q,tint,2.7);
    line(-13,foot,13,foot,tint,3);
   }else{
    poly([[-half,foot],[-half*.42,-foot*.2],[-6,-foot*1.55],[9,-foot*.32],[half*.57,-foot*.82],[half,foot]],'#a3dcb48c',tint,2);
    line(-half,foot,half,foot,light,art.stack?4:3);
   }
   if(art.stack){
    const step=Math.min(3,art.stage||0),w=16+step*5,y=r*.62;
    for(let i=0;i<=step;i++){
     const x=(i-step*.5)*13;
     line(x-4,y,x+4,y,dark,7);
     line(x-4,y,x+4,y,light,low?2.6:3.2);
    }
    line(-w,y+5,w,y+5,team,2);
   }
  }else if(k==='b291CounterReady'||k==='b291CounterGuard'||k==='b291CounterHit'){
   const impact=k==='b291CounterHit',length=r*(impact?.7+q*.45:.85);
   const plate=[[length*.28,-12],[length*.80,-8],[length,0],[length*.80,8],[length*.28,12],[length*.46,0]];
   poly(plate,impact?'#bca364aa':'#5d51379c',impact?light:'#f4cf84',impact?3.6:2);
   for(const y of [-1,1])line(length*.78,y*9,length*.43,y*17,impact?tint:team,2.6);
   if(impact)line(length*.45,0,length,0,light,4);
  }else if((k==='b291LensLaunch'||k==='b291LensHit')&&art.ult){
   const launch=k==='b291LensLaunch',z=r*(.8+.2*q),aperture=launch?17*(1-q)+4:7+20*q;
   for(const d of [-1,1]){
    const y=d*aperture;
    poly([[-6,y],[-2,y+d*6],[z*.48,y+d*2],[z*.70,y-d*3],[z*.22,y-d*2]],
         dark,team,low?2.4:3.3);
    line(-4,y,z*.35,y,light,2.1);
   }
   if (launch) {
    poly([[-4,0],[5,-5],[z,0],[5,5]],dark,'#fff0ae',3);
    line(6,0,z*.92,0,light,2.8);
   } else {
    line(-z*.75,0,z*.9,0,dark,8);
    line(-z*.75,0,z*.9,0,light,3);
    line(0,-aperture,0,aperture,'#fff0ae',2.5);
    if(art.chained)for(const d of [-1,1])line(z*.26,0,z*.61,d*aperture*.72,team,3.1);
   }
  }else if(k==='b291LensLaunch'||k==='b291LensHit'){
   const launch=k==='b291LensLaunch',d=art.range?7:4,z=r*(launch?1:.45+.55*q);
   for(const side of [-1,1]){
    const y=side*d;
    poly([[0,y],[z*.34,y-side*4],[z,y*.4],[z*.33,y+side*4]],'#9ccdff',dark,1.8);
    line(z*.15,y,z*.88,y*.55,light,2.2);
   }
   if(art.range)line(z*.53,-d*1.15,z*.53,d*1.15,tint,2.5);
  }else if(k==='b291Rescue'){
   const z=r*(.72+.28*q);
   for(const d of [-1,1]){
    poly([[d*z,-z*.56],[d*z*.64,-z*.85],[d*z*.42,-z*.70],[d*z*.66,-z*.42],[d*z*.66,z*.41],[d*z*.42,z*.70],[d*z*.65,z*.84],[d*z,z*.55]],'#305d60',team,2.4);
   }
   if(art.heal){line(0,-10,0,10,light,3);line(-9,0,9,0,light,3);}
   else poly([[-8,-7],[8,-7],[7,2],[0,9],[-7,2]],dark,light,2);
  }else if(k==='b291Stake'){
   poly([[-22,13],[-15,7],[15,7],[22,13],[15,18],[-15,18]],'#373927','#f4d08c',1.8);
   poly([[-8,-13],[8,-13],[6,6],[0,13],[-6,6]],'#675444','#fae0aa',2.2);
   line(-7,-9,7,-9,light,2);
   for(let i=0;i<(art.n||0);i++)line(-5+i*4,-4,-5+i*4,5,'#fff2b7',1.7);
  }else if(k==='b291StakeWarning'||k==='b291StakeQuake'){
   const inner=art.inner||0,prep=k==='b291StakeWarning',rival=f.team!==viewerTeam;
   if(prep)ctx.setLineDash(rival?[4,5]:[7,4]);
   arc(r,0,Math.PI*2,dark,5);
   arc(r,0,Math.PI*2,team,2.4);
   if(inner){
    ctx.setLineDash([3,5]);arc(inner,0,Math.PI*2,'#ffe4b8',2.9);
   }
   ctx.setLineDash([]);
   if(prep){
    const stage=art.stage||1,start=-Math.PI/2;
    arc(r-6,start,start+q*Math.PI*2,light,3.6);
    for(let i=0;i<(art.count||2);i++){
     const x=(i-(art.count||2)/2+.5)*13,y=-r*.56;
     poly([[x-4,y],[x,y-5],[x+4,y],[x,y+4]],i===stage-1?light:dark,team,1.6);
    }
    if(stage===3)for(const sign of [-1,1]){
     line(0,0,sign*r*.31,-12,dark,6);line(sign*r*.31,-12,sign*r*.62,7,team,3);
     line(sign*r*.62,7,sign*r*.80,-8,team,2.8);
    }
   }
   const stone=prep?3:low?4:7;
   for(let i=0;i<stone;i++){
    ctx.save();ctx.rotate(i*Math.PI*2/stone+.15);
    const tip=Math.min(r-2,Math.max(inner+15,r*(.62+q*.36)));
    poly([[tip-15,-7],[tip-5,-11],[tip,1],[tip-5,8],[tip-17,5]],'#8e6b49','#ffe0a4',2);
    ctx.restore();
   }
  }else if(k==='b291Cylinder'){
   arc(r*.65,-1.4,1.4,dark,6);
   arc(r*.65,-1.4,1.4,tint,2.7);
   for(let i=0;i<3;i++){
    const a=(i-1)*.68+q*.22;
    ctx.save();ctx.rotate(a);
    poly([[r*.4,-3],[r*.56,-3],[r*.65,0],[r*.56,3],[r*.4,3]],B291_FX_COLORS[i],dark,1);
    ctx.restore();
   }
  }else if(k==='b291RevolverShot'||k==='b291RevolverHit'){
   const launch=k==='b291RevolverShot',size=r*(launch?1:.40+.55*q);
   const wing=art.index===1?.43:art.index===2?.30:.20;
   const shape=[[0,0],[size*.28,-size*wing],[size,0],[size*.23,size*wing]];
   poly(shape,tint,dark,2);
   line(size*.16,0,size*.86,0,light,art.counter?3.6:2);
   if(art.reply)for(const y of [-1,1]){
    line(-size*.34,y*size*.31,size*.24,y*size*.25,dark,5.5);
    line(-size*.34,y*size*.31,size*.24,y*size*.25,light,2.5);
   }
   if(art.index!==0)for(const d of [-1,1]){
    const v=d*size*wing;
    line(size*.18,v*.55,size*.63,v,tint,2.6);
   }
  }else if(k==='b291DuelStep'||k==='b291CoilVault'){
   const spacing=k==='b291DuelStep'?11:14;
   for(let i=0;i<(low?2:3);i++){
    const x=r*.28-i*spacing-r*q*.37;
    poly([[x-12,-8],[x-4,-9],[x+5,0],[x-4,9],[x-12,8],[x-4,0]],'#6a9e929c',tint,2);
   }
  }else return false;
  return true;
 }finally{ctx.restore();}
}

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
  ctx.translate(f.x,f.y);ctx.rotate(k==='b291CoilVault'?0:f.angle||0);ctx.lineJoin=ctx.lineCap='round';
  ctx.globalAlpha*=warn||k==='b291StakeWarning'?.86:Math.pow(1-q,.53);
  if(warn||k==='b291DeckImpact'||k==='b291CoilVault'){
   b313Survey(ctx,f,q,art,warn,team,low,line,poly,arc,viewerTeam);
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
  }else if(k==='b291DuelStep'){
   const spacing=11;
   for(let i=0;i<(low?2:3);i++){
    const x=r*.28-i*spacing-r*q*.37;
    poly([[x-12,-8],[x-4,-9],[x+5,0],[x-4,9],[x-12,8],[x-4,0]],'#6a9e929c',tint,2);
   }
  }else return false;
  return true;
 }finally{ctx.restore();}
}

// Meridian. World +28 is the actual floor below each field centre.
// Calibrated brass rails and ivory enamel stay upright at every zoom.
function b313Survey(ctx,f,q,art,warn,team,low,line,poly,arc,viewerTeam){
 const r=f.r,ink='#182939',brass='#edb863',ivory='#fff8ca',blue='#75d8d4';
 const sat=t=>Math.max(0,Math.min(1,t)),out=t=>1-(1-sat(t))**3;
 const rail=(x,y,X,Y,col=brass,w=3)=>{
  line(x,y,X,Y,ink,w+3);line(x,y,X,Y,col,w);
 };
 const shoe=(x,y,d,size=1)=>{
  const p=(u,v)=>[x+d*u*size,y+v*size];
  poly([p(-9,-3),p(0,-9),p(8,-9),p(12,0),p(-10,0)],'#976736',ink,2);
  line(...p(-7,-2),...p(9,-2),ivory,2.6);
  line(...p(0,-7),...p(7,-7),brass,3);
 };
 if(f.style==='b291CoilVault'){
  // Project the displacement already travelled, never a predicted landing.
  const x=art.dx??(r*q),y=art.dy??(-r*q),d=x<0?-1:1;
  const down=art.down,high=art.high;
  const reach=out(q*4);
  const h=28;
  if(down||high){
   const u=-d*(14+10*reach),top=down?Math.max(28,y):Math.min(y,0);
   const end=down?top:top+16;
   rail(u,h,u,end,team,3);
   const step=down?10:18;
   for(let i=1;i<=Math.abs(end-h)/step;i++){
    const v=h+(down?1:-1)*step*i;
    line(u,v,u-d*(i%3?6:12),v,ivory,2);
   }
   if(!low)line(u+d*6,h,u+d*6,end,brass,1.6);
   // Twin trap doors separate for the drop. A single telescoping staff
   // and a moving horizontal cursor mark the climb.
   for(const sign of [-1,1]){
    const a=sign*(down?11+reach*22:14-9*reach);
    shoe(a,h,sign);
    if(down)rail(a,h-5,a-sign*8,h-19+32*reach,brass,3);
   }
   rail(u-d*10,end,u+d*12,end,ivory,3);
   if(down||Math.abs(x)>12)rail(u,end,x,y,team,2.4);
  }else{
   // Short hop: hinged range rule folds on the horizontal instead.
   const start=0;
   rail(start,h,x,h,team,3);
   for(let i=1;i<=6;i++)
    line(x*i/7,h,x*i/7,h-reach*(i%3?6:12),ivory,2);
   const mid=x*.5;
   poly([[0,h],[mid,y+12],[x,y+17],[mid,y+22]],'#64bdb366',team,1.6);
   rail(start,h,mid,y+12,brass,3);rail(mid,y+12,x,y+17,brass,3);
   shoe(start,h,-d);shoe(x,y+18,d);
  }
  return;
 }
 // Preserve the exact body-contact radius. Only warning marks show the
 // entire boundary; the energy inside it has a different axis for E and Q.
 const stack=art.stack,stage=art.stage||0,final=stage===(art.count||3)-1;
 const progress=warn?sat(1-f.life/(stack&&stage ? .20 : f.max)):1;
 ctx.save();
 if(!warn)ctx.globalAlpha*=1-out((q-.08)/.55);
 arc(r,0,2*Math.PI,ink,5);
 if(f.team!==viewerTeam)ctx.setLineDash([6,5]);
 arc(r,0,2*Math.PI,team,2.5);ctx.setLineDash([]);
 ctx.restore();
 if(!stack){
  // Three surveying feet slide shut. On release the centre weight
  // strikes the datum and two jointed arms unroll along the deck.
  const seat=warn?out(q):1,spread=warn?0:out(q/.5);
  const half=r*(.62-.32*seat+.54*spread);
  const y=warn?-r*(.72-.36*seat):22-36*Math.sin(q*Math.PI)*(1-q);
  const base=28;
  rail(-half,base,half,base,team,4);
  for(const d of [-1,1]){
   const x=d*half;
   rail(x,base-4,0,y,brass,3.4);
   const m=x*(.48+.28*spread),v=y+(base-y)*(.48+.28*spread);
   rail(m,v,x,base-4,ivory,2);
   shoe(x,base,d);
   const n=low?4:7;
   for(let i=1;i<n;i++){
    const t=i/n;
    line(x*t,base-2,x*t,base-(i%2?7:12),ivory,2);
   }
   if(!warn){
    const tip=d*r*(.54+.4*spread),crest=base-r*(.24+.26*Math.sin(q*Math.PI));
    poly([[x*.44,base-4],[x*.83,crest],[tip,crest+11],[x,base-4]],'#77ddc185',team,2);
    rail(x*.83,crest,tip,crest+11,ivory,2.5);
    if(!low)line(x*.57,base-4,x*.86,crest+11,brass,2);
   }
  }
  rail(0,y,0,base,team,2);
  shoe(0,base,1,.82);
  poly([[-10,y-9],[10,y-9],[8,y+1],[0,y+9],[-8,y+1]],'#a77138',ink,2);
  line(-7,y-6,7,y-6,ivory,3);line(-4,y-1,4,y-1,brass,3);
  if(warn)for(const d of [-1,1])rail(d*r*.68,-12,d*r*(.67-.54*q),-12,team,2);
  return;
 }
 // Resonance: read sites in cast order, including reversals at middle floors.
 // The thin transmission between decks is a timing indication, never a hit.
 if(warn){
  const from=art.from||0;
  if(from&&progress>0){
   const v=from*(1-progress);
   line(0,from,0,0,ink,3.5);line(0,from,0,0,team,1.6);
   rail(-8,v,8,v,ivory,3);
   rail(0,v,0,v+Math.sign(from)*15,brass,3);
  }
  const lock=out(progress),gap=11+20*(1-lock);
  for(const d of [-1,1]){
   rail(d*gap,-r*.64,d*gap,26,team,2.6);
   for(let i=0;i<5;i++){
    const y=18-i*18;
    line(d*gap,y,d*(gap+(i%2?6:11)),y,ivory,2);
   }
   shoe(d*gap,28,d);
   const v=d*r*(.8-.64*progress);
   rail(-gap-5,v,gap+5,v,brass,3);
  }
  for(let i=0;i<=stage;i++){
   const x=(i-stage/2)*13;
   rail(x-3,49,x+3,49,final?ivory:team,3);
  }
  return;
 }
 const flare=out(q/.28),fall=out((q-.26)/.74);
 const span=r*(1-.88*fall),w=(final?18:11)*(1-.76*fall);
 const core=final?ivory:'#e5fffd';
 // Collimated flash splits into twin shutters. The last station fans
 // out four curved traces and drains down to the brass foot.
 for(const d of [-1,1]){
  const x=d*w*(1.1+flare);
  poly([[0,-span],[x,-span*.43],[d*w*.79,0],[x,span*.42],[0,span]],
       final?'#ffcc638a':'#5ad3cc94',team,2);
  rail(x,-span*.42,x,span*.42,brass,3);
  if(!low)line(x,-span*.25,x-d*6,-span*.15,ivory,3);
  const u=d*r*(.28+.59*flare);
  rail(d*w,28,u,28,team,3);shoe(u,28,d);
  for(const s of [-1,1]){
   const y=s*span*.68;
   ctx.beginPath();ctx.moveTo(0,y);ctx.quadraticCurveTo(u*.7,y*.65,u*.72,0);
   ctx.strokeStyle=final?ivory:team;ctx.lineWidth=final?3:1.8;ctx.stroke();
   if(final)rail(u*.70,s*7,u*.85,s*19,brass,3);
  }
 }
 rail(0,-span,0,span,core,final?8:5);
 line(0,-span,0,span,'#ffffff',2);
}

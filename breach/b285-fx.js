'use strict';

// Combat and the lab use the same geometry and phase.
function drawB285Effect(ctx, f, ownTeam, low = false) {
 const match = /^(b257|b258|b259|b183)([A-Z][A-Za-z]+)$/.exec(f.style || '');
 if (!match) return false;
 const [, family, kind] = match;
 const medical = family === 'b257', ice = family === 'b258', blade = family === 'b259';
 const styles = medical ? ['Heal','Ward','Critical','Charge','Hit','Mark','Aid','Mixed','Toxin','Ult','Launch','Remote']
  : ice ? ['Launch','Hit','Charge','Shatter','Condense','Break','Vent','Ult','Warning']
  : blade ? ['Basic','Wide','Drive','DriveHit','Reverse','Escape','Zero','Echo','Brake','Mount','Dismount','Boost','Charge','Warning']
  : ['Sanctum','SanctumFirst'];
 if (!styles.includes(kind)) return false;

 const {r, angle = 0} = f;
 const a = f.art || {}, stage = a.stage || 1;
 const q = Math.max(0,Math.min(1,1-f.life/Math.max(.001,f.max)));
 const p = low ? .45+.4*q : .28+.72*q, z = r*p;
 const enemy = f.team !== ownTeam, edge = enemy ? '#ff9b8e' : '#9ce9ff';
 const aid = enemy ? '#f3b2b7' : '#8ef3c3', white = '#f3fcff';
 const ink = medical ? '#25374a' : ice ? '#29486c' : blade ? '#38294f' : '#254448';
 const color = medical ? '#84f1cf' : ice ? '#8fdbff' : blade ? '#c6a7ff' : '#9af1db';
 const tau = Math.PI*2;
 const line = (x,y,u,v,c,w) => {
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(u,v);
  ctx.strokeStyle=c;ctx.lineWidth=w;ctx.stroke();
 };
 const arc = (radius,start,end,c,w) => {
  ctx.beginPath();ctx.arc(0,0,radius,start,end);ctx.strokeStyle=c;ctx.lineWidth=w;ctx.stroke();
 };
 const shape = (points,fill,outline,w=2) => {
  ctx.beginPath();ctx.moveTo(...points[0]);
  for (const point of points.slice(1)) ctx.lineTo(...point);
  ctx.closePath();ctx.fillStyle=fill;ctx.fill();ctx.strokeStyle=outline;ctx.lineWidth=w;ctx.stroke();
 };
 const boundary = (half=Math.PI, support=false) => {
  const tint=support?aid:edge;
  ctx.setLineDash(support?[3,6]:enemy?[8,4]:[]);
  arc(r,-half,half,ink,4);arc(r,-half,half,tint,2);
  if (half < Math.PI) for (const d of [-1,1]) {
   line(0,0,r*Math.cos(half),d*r*Math.sin(half),tint,1.6);
  }
  ctx.setLineDash([]);
 };
 const radial = (count,phase,paint) => {
  for (let i=0;i<count;i++) {
   ctx.save();ctx.rotate(i*tau/count+phase);paint(i);ctx.restore();
  }
 };
 const cross = (x,y,s,c) => {
  line(x-s,y,x+s,y,ink,7);line(x,y-s,x,y+s,ink,7);
  line(x-s,y,x+s,y,c,3.5);line(x,y-s,x,y+s,white,2.6);
 };
 const label = (text,x=0,y=0,width=70) => {
  ctx.fillStyle='#20293a';ctx.fillRect(x-width/2,y-8,width,16);ctx.fillStyle=white;
  ctx.font='bold 10px system-ui';ctx.textAlign='center';ctx.fillText(text,x,y+3);
 };

 ctx.save();
 try {
  ctx.translate(f.x,f.y);ctx.lineJoin='round';ctx.lineCap='round';
  ctx.globalAlpha *= kind==='Warning' ? .90 : 1-.83*q;
  if (kind==='Charge') {
   const n=Math.min(3,a.n||0);
   for (let i=0;i<n;i++) {
    const x=(i-(n-1)/2)*12;
    shape([[x-4,-r],[x,-r-8],[x+4,-r],[x+4,-r+4],[x-4,-r+4]],ink,color,1.7);
    line(x-2,-r+1,x+2,-r+1,white,1.5);
   }
  } else if (medical) {
   if (kind==='Launch'||kind==='Hit'||kind==='Remote') {
    ctx.rotate(angle);
    if (kind==='Remote') {
     line(0,0,r,0,ink,6);
     ctx.setLineDash([5,7]);line(0,0,r,0,aid,2);ctx.setLineDash([]);
     const tip=r*Math.min(1,q*5);
     shape([[tip-12,-4],[tip,0],[tip-12,4],[tip-8,0]],ink,white,2.4);
     ctx.translate(r,0);
     for (const d of [-1,1]) arc(23,d*Math.PI/2-.42,d*Math.PI/2+.42,aid,3);
    } else if (kind==='Launch') {
     shape([[0,-4],[r*.58,-5],[r,0],[r*.58,5],[0,4]],ink,color,2.5);
     line(0,0,r*.82,0,white,2.4);
    } else for (const d of [-1,1]) {
     line(0,0,z*.84,d*z*.52,ink,7);line(z*.3,d*z*.12,z,d*z*.56,color,2.8);
    }
   } else if (kind==='Heal') {
    // Close the seam where the patient actually regained health.
    ctx.translate(0,-25);
    const seam=r*.8;
    const opening=5*(1-Math.min(1,q*3));
    for (const d of [-1,1]) {
     line(-seam,d*opening,seam,d*opening,ink,5);
     line(-seam,d*opening,seam,d*opening,aid,1.7);
    }
    const count=low?3:5;
    for (let i=0;i<count;i++) {
     if (q+.14<i*.055) break;
     const x=-seam+2*seam*i/(count-1);
     line(x-3,-6,x+3,6,ink,5.5);
     line(x-3,-6,x+3,6,white,low?3.3:2.6);
    }
    if (!low&&q<.42) {
     const x=-seam+2*seam*q/.42;
     shape([[x-3,-8],[x+6,-8],[x+9,-4],[x+3,-5]],ink,aid,1.6);
    }
   } else if (['Ward','Critical','Mark'].includes(kind)) {
    cross(0,0,kind==='Critical'?11:8,aid);
    for (const d of [-1,1]) {
     line(d*r*.62,-r*.50,d*r*.62,r*.50,aid,kind==='Critical'?4:2.5);
     line(d*r*.62,-r*.50,d*r*.33,-r*.72,white,2);
    }
   } else {
    const support=kind!=='Toxin', attack=kind!=='Aid';
    boundary(Math.PI,!attack);
    radial(low?(attack?4:2):6,kind==='Ult'?Math.PI/6:0,()=>{
     if (attack) {
      shape([[z*.35,-5],[z*.57,-10],[z*.89,0],[z*.57,10],[z*.35,5]],ink,'#ffadcd',3);
      line(z*.54,0,z*.80,0,white,2.5);
     }
     if (support) cross(z*(attack?.25:.70),0,5.5,aid);
    });
    if (kind==='Ult'||(kind==='Aid'&&a.count>1)) label(a.count>1?'구호 '+stage+'/'+a.count:'긴급 구호');
   }
  } else if (ice) {
   const sat=t=>Math.max(0,Math.min(1,t)),ease=t=>1-(1-sat(t))**3;
   const sea='#174579',deep='#0e2b51',glow='#89edff',foam='#e9ffff';
   const stroke=(u,v,c=white,w=2)=>line(...u,...v,c,w);
   // Layered blue ice. The pale ridge is the broken snow cap, with
   // a dark vein running through the thickness below it.
   const slab=(x,y,w,h,lean,i,split=0)=>{
    const pt=(u,v)=>[x+w*u+lean*v,y-h*v];
    const l=pt(-.50,.79),a=pt(-.24,1),b=pt(.31,.91),d=pt(.52,.66);
    shape([pt(-.4,0),l,a,b,d,pt(.34,0)],i%2?'#357cadde':'#2e679de3',deep,2);
    shape([l,a,pt(.04,.7),pt(-.14,.05),pt(-.4,0)],'#6ddcf5bc',sea,1);
    shape([l,a,b,d,pt(.04,.7)],i%2?'#abebff':foam,color,1.3);
    stroke(l,a,white,2.8);stroke(a,b,white,2);
    stroke(d,pt(.34,.08),glow,1.6);
    if(!low){
     stroke(pt(-.41,.58),pt(.13,.48),color,1.4);
     stroke(pt(.06,.43),pt(.4,.37),sea,2);
    }
    if(split>0){
     const cut=[pt(.18,.94),pt(-.09,.72),pt(.13,.63),pt(-.16,.63-.52*split)];
     for(let j=1;j<cut.length;j++){
      stroke(cut[j-1],cut[j],deep,3);stroke(cut[j-1],cut[j],foam,1);
     }
    }
   };
   const chip=(x,y,w,d)=>{
    shape([[x,y],[x+d*w,y-1.3*w],[x+d*w*1.4,y-.4*w],[x+d*w*.4,y+w*.4]],color,sea,1);
    line(x,y,x+d*w,y-1.3*w,white,1.6);
   };
   if(kind==='Launch'||(kind==='Hit'&&!a.shell)){
    ctx.rotate(angle);
    ctx.rotate(angle);
    const tip=kind==='Launch'?z:r*(.58+.42*ease(q*3));
    shape([[0,-3],[tip*.53,-8],[tip,0],[tip*.53,8],[0,3]],ink,color,2);
    line(tip*.23,0,tip*.84,0,white,2.7);
    if(kind==='Hit')for(const d of [-1,1])chip(tip*.34,d*tip*.49,4,d);
   }else if(kind==='Break'){
    // Only a previously slowed victim produces the paired broken jaws.
    for(const d of [-1,1]){
     const x=d*r*(.48+.62*ease(q));
     slab(x,11,12,29,d*(2+q*9),1,1);
     chip(x,-15-q*9,5,-d);
    }
   }else if(kind==='Warning'){
    // The full stroke is the pending test. Broken arcs preview only
    // the following radius, never the entire queue at once.
    boundary();
    if(a.nextRadius&&a.nextRadius<r){
     ctx.setLineDash([3,7]);arc(a.nextRadius,0,tau,edge,1.6);ctx.setLineDash([]);
    }
    arc(r-5,-Math.PI/2,-Math.PI/2+tau*q,white,3);
    for(const d of [-1,1]){
     const x=d*r*(.94-.31*q);
     for(let i=0;i<3;i++){
      const y=(i-1)*r*.29;
      const k=x-d*r*.08*(i%2);
      line(k+d*9,y-8,k,y,ink,5);line(k,y,k+d*9,y+8,ink,5);
      line(k+d*9,y-8,k,y,foam,2);line(k,y,k+d*9,y+8,edge,2);
     }
    }
    label('빙점 '+stage+'/'+(a.count||3)+(a.sameRadius?' · 재결빙':''),0,-Math.max(94,r*.69),a.sameRadius?112:70);
   }else if(kind==='Hit'){
    // A cracked capsule seeds branching rime rather than a circular wave.
    boundary();
    const grow=ease(q/.48),melt=ease((q-.50)/.5);
    const n=low?7:9;
    for(let i=0;i<n;i++){
     ctx.save();ctx.rotate(tau*i/n+.19*Math.sin(7*i));
     const d=i%2?1:-1,len=r*(.32+.65*grow)*(.96-.19*(i%3)/2);
     const joint=[len*.54,d*len*.11],end=[len,d*len*.03];
     const base=[len*.58*melt,0];
     shape([base,[joint[0],joint[1]-6],end,[joint[0],joint[1]+6]],'#60b9e699',sea,1.4);
     stroke(base,joint,foam,3);stroke(joint,end,glow,2.6);
     for(let j=0;j<(low?2:4);j++){
      const t=.39+.12*j,h=(j%2?1:-1)*len*(.24-j*.035)*grow;
      const u=[len*t,d*len*.08],v=[len*t+Math.abs(h)*.69,u[1]+h];
      stroke(u,v,sea,4);stroke(u,v,white,1.9);
     }
     ctx.restore();
    }
    for(const d of [-1,1])chip(d*grow*r*.24,8-19*grow+q*q*26,10,d);
   }else if(kind==='Shatter'||kind==='Condense'){
    boundary();
    const inwards=kind==='Condense',rise=ease(q/.29),fracture=sat((q-.19)/.32),fall=sat((q-.44)/.56);
    const span=r*(inwards?.87-.43*rise:.48+.32*rise);
    for(const d of [-1,1]){
     // Pressure ridges rise from a shared seam. The compact variant
     // sweeps in from the perimeter and crushes the seam.
     const foot=r*.26;
     stroke([0,foot],[d*span,foot-9],glow,3.5);
     for(let i=2;i>=0;i--){
      const t=(i+.7)/3.5,x=d*(span*t+fall*r*.12+(inwards?13:0));
      const h=r*(.54+.44*rise)*[.92,.68,.43][i]*(1-.78*fall*fall);
      const lean=d*r*(inwards?-.10+.22*fracture:.1+.1*rise+.1*fracture);
      slab(x,foot-i*4+fall*9,r*(inwards?.18:.205),h,lean,i,fracture);
      if(fracture>0)chip(x+lean,foot-h-r*.17*fracture+fall*fall*r*.36,5+i,d);
     }
    }
   }else if(kind==='Vent'){
    boundary();
    for(const d of [-1,1]){
     const x=d*r*ease(q/.74);
     for(let i=0;i<3;i++){
      const y=-16+i*16-10*q;
      const p=[x*(.57-.12*i),y],m=[x*.68,y-6],tip=[x*(.85+.06*(i%2)),y+1];
      stroke(p,m,glow,4);stroke(m,tip,white,2);
      chip(...tip,5,d);
     }
    }
   }else if(kind==='Ult'){
    // The bed freezes across, buckles, then tears down its fault.
    // The fourth pulse closes the fault at the same 75 px radius.
    const seal=stage===4,peak=stage===3;
    const surge=ease(q/.32),open=ease((q-.18)/.54),sink=sat((q-.51)/.49);
    const foot=r*.34;
    ctx.save();ctx.globalAlpha*=1-ease(q/.48);boundary();ctx.restore();
    for(const d of [-1,1]){
     const gap=r*(seal?.19+.14*(1-surge):peak?.20+.17*open:stage===2?.115+.10*open:.03+.11*open);
     const at=(x,y)=>[d*(gap+x*(r-gap)),foot+y*r];
     const bank=[at(.02,-.30),at(.32,-.46),at(.68,-.41),at(.92,-.22),at(.76,.02),at(.31,.13),at(0,.08)];
     shape(bank,stage===1?'#64c8f283':'#346ba6bd',glow,2);
     for(let j=3;j<6;j++)stroke(bank[j],bank[j+1],white,3);
     const split=[at(0,.07),at(.24,-.17),at(.37,-.13),at(.55+.24*surge,-.32)];
     for(let j=1;j<4;j++){
      stroke(split[j-1],split[j],deep,5);stroke(split[j-1],split[j],foam,1.7);
     }
     for(let i=2;i>=0;i--){
      const t=(i+.65)*.27;
      const x=d*(gap+(r-gap)*t),top=[0,.27,.65,1.18,.78][stage];
      const h=r*top*(1-.22*i)*(.69+.31*surge)*(1-.85*sink*sink);
      const lean=d*r*(stage===2?-.09*(1-t):peak?.05+.16*open:seal?-.06:.05);
      slab(x,foot-r*(.14+.035*i),r*(.27-.08*open),h,lean,i,open);
      if(peak||seal)chip(x+lean,foot-h-r*(.1+.21*open)+sink*sink*r*.38,6,d);
     }
    }
    if(peak||seal){
     const h=r*(peak?1.22:.87)*(.73+.27*surge)*(1-.93*sink);
     // Leave the target visible through the cleft at maximum compression.
     ctx.save();ctx.globalAlpha*=.20*(1-open);
     slab(0,foot-5,r*.30,h,0,0,open);ctx.restore();
     for(const d of [-1,1])stroke([d*r*.14,foot-10],[d*r*(.19+.09*open),foot-h*.91],white,2.3);
    }
    // Rime cuffs only at contacts where disarm actually succeeded.
    for(const [x,y] of a.locks||[])for(const d of [-1,1]){
     const u=x+d*(18-6*surge+13*sink);
     line(u,y-10,u,y+9,ink,7);line(u,y-10,u,y+9,white,3.5);
     line(u,y+9,u-d*6,y+6,glow,3);
    }
   }
  } else if (blade) {
   ctx.rotate(angle);
   if (['Drive','Brake','Mount','Dismount','Boost'].includes(kind)) {
    const reach = kind==='Drive'?z:z*.85;
    for (const d of [-1,1]) {
     shape([[-reach,d*12],[-reach*.2,d*16],[reach*.9,d*3],[reach*.15,d*5]],ink,color,2.5);
     line(-reach*.6,d*12,reach*.59,d*5,white,2);
    }
   } else {
    const full=kind==='Escape'||kind==='Zero', half=full?Math.PI:1.16;
    boundary(half);
    const bladeReach=kind==='Warning'?r*.86:z;
    const n=full?(low?4:7):(low?3:5);
    for (let i=0;i<n;i++) {
     const t=-half+(i+.5)*2*half/n;
     ctx.save();ctx.rotate(t);
     shape([[bladeReach*.38,-8],[bladeReach*.69,-13],[bladeReach,0],[bladeReach*.76,10]],ink,color,3);
     line(bladeReach*.55,-4,bladeReach*.92,0,white,2.8);ctx.restore();
    }
    if (kind==='Zero'){
     const inner=13+16*q;
     shape([[-inner,0],[0,-inner*.72],[inner,0],[0,inner*.72]],'#283641',white,2.6);
     line(-inner*.52,0,inner*.52,0,white,4);
     line(0,-inner*.42,0,inner*.42,color,3);
    }
    if (kind==='Warning'||kind==='Echo') {
     const hub=kind==='Warning'?12:12+8*q;
     shape([[hub,0],[0,-hub*.68],[-hub*.66,0],[0,hub*.68]],ink,color,2);
     line(-hub*.25,0,hub*.72,0,white,2.7);
    }
    if (kind==='Warning') arc(r*.93,-half,-half+2*half*q,white,3);
    if (kind==='Echo'||kind==='Warning'||(kind==='Zero'&&a.count)) label('참격 '+stage+'/'+(a.count||2),full?0:r*.5,full?22:0);
   }
  } else {
   boundary();
   radial(low?4:8,kind==='SanctumFirst'?0:Math.PI/8,()=>{
    shape([[z*.48,-6],[z*.77,-11],[z*.96,0],[z*.77,11],[z*.48,6]],ink,color,3);
    line(z*.64,0,z*.90,0,white,3);
   });
   if (kind==='SanctumFirst') cross(0,0,12,aid);
  }
 } finally {
  ctx.restore();
 }
 return true;
}

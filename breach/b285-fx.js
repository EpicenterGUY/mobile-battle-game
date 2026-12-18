'use strict';

// 04U Glacier Q visual life per stage/count, in seconds. Damage, radius,
// status and the 0.25/0.75/1.25/1.70 s pulse clock are unchanged. Spent
// pulses end before the next pulse (0.50 s; 0.45 s before the transcend
// seal). B322_ICE_CHIP is the third hit's falling sliver cue.
const B322_ICE_LIFE={'1/3':.48,'2/3':.48,'3/3':.56,'1/4':.48,'2/4':.48,'3/4':.44,'4/4':.56},B322_ICE_CHIP=.45;

// Combat and the lab use the same geometry and phase.
function drawB285Effect(ctx, f, ownTeam, low = false, layer = 'both') {
 const match = /^(b257|b258|b259|b183)([A-Z][A-Za-z]+)$/.exec(f.style || '');
 if (!match) return false;
 const [, family, kind] = match;
 const medical = family === 'b257', ice = family === 'b258', blade = family === 'b259';
 const styles = medical ? ['Heal','Ward','Critical','Charge','Hit','Mark','Aid','Mixed','Toxin','Ult','Launch','Remote']
  : ice ? ['Launch','Hit','Charge','Shatter','Condense','Break','Fracture','Vent','Ult','Warning']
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
   // Glacier: a clear cut face over a dark fault. Keep opaque ice on the
   // thin sunward edges, not across the silhouette behind the field.
   const face=(pts,c)=>shape(pts,c,'transparent',1);
   const vein=(u,v,w,c)=>{
    const x=v[0]-u[0],y=v[1]-u[1],k=w/Math.max(1,Math.hypot(x,y));
    face([[u[0]-y*k,u[1]+x*k],v,[u[0]+y*k,u[1]-x*k]],c);
   };
   const glass=(u,v)=>{
    if(low)return '#438ec697';
    const g=ctx.createLinearGradient(...u,...v);
    g.addColorStop(0,'#b9faffda');g.addColorStop(.24,'#439cb885');
    g.addColorStop(.54,'#254d9670');g.addColorStop(.76,'#6bbdda90');
    g.addColorStop(1,'#123764cf');return g;
   };
   let qs=q;
   const slab=(x,y,w,h,lean,i,split=0,impact=0)=>{
    const pt=(u,v)=>[x+w*u+lean*v,y-h*v];
    const l=pt(-.5,.77),a=pt(i===1?.04:-.18,1),b=pt(.28,.89),d=pt(.49,.66);
    const base=pt(-.36,0),heel=pt(.32,.02),ridge=pt(.025,.68);
    shape([base,l,a,b,d,heel],glass(l,heel),'#12294fca',1.35);
    face([l,a,ridge,pt(-.14,.05),base],'#7ceaff60');
    face([ridge,d,heel,pt(.22,.34)],'#202e7599');
    face([l,a,b,d,ridge],i%2?'#a7f9fcde':'#dcfbffe6');
    face([ridge,b,d],'#61b1decc');
    vein(l,a,2,foam);vein(a,b,1.65,white);vein(d,heel,1.3,glow);
    vein(ridge,pt(-.12,.11),1.5,'#dbfbffdb');
    if(!low){
     // Refracted strips change direction across the cleavage plane.
     const t=.32+.21*ease(q*2.4);
     face([pt(-.42,t),pt(.01,t+.13),pt(.41,t+.09),pt(.03,t+.05)],'#c1fffc96');
     vein(pt(-.32,.25),pt(-.08,.52),.75,glow);
     vein(pt(.16,.63),pt(.38,.58),1.1,deep);
    }
    if(impact>0){
     // Q only. A deep keel and a bright cut share the existing crown.
     // The reflected strip kinks at the spine as the pressure front rises.
     ctx.save();ctx.globalAlpha=impact;
     const keel=pt(-.09,.12),fold=pt(.09,.56);
     face([a,b,d,pt(.26,.18),keel,fold],'#112f68');
     face([l,a,fold,keel],'#24c8ed');
     face([a,b,fold],'#c4ffff');
     vein(l,keel,w*.105,'#2286bf');
     vein(a,keel,w*.075,white);
     vein(b,d,w*.088,glow);
     vein(l,a,w*.10,foam);
     if(!low){
      const t=.24+.42*ease(qs/.29);
      face([pt(-.39,t),pt(.04,t+.13),pt(.4,t+.04),pt(.06,t+.015)],'#c5ffffdf');
      vein(pt(.29,.32),fold,w*.055,glow);
     }
     ctx.restore();
    }
    if(split>0){
     const cut=[pt(.18,.94),pt(-.09,.72),pt(.13,.63),pt(-.16,.63-.52*split)];
     for(let j=1;j<cut.length;j++){
      vein(cut[j-1],cut[j],2.4,deep);vein(cut[j-1],cut[j],.98,foam);
     }
     if(!low)vein(cut[2],pt(.41,.58-.2*split),1,glow);
    }
   };
   const chip=(x,y,w,d)=>{
    const tip=[x+d*w,y-1.3*w],heel=[x+d*w*.4,y+w*.4];
    shape([[x,y],tip,[x+d*w*1.4,y-.4*w],heel],'#5acde2c9',sea,1);
    face([[x,y],tip,heel],foam);
   };
   // A continuous, team-tinted floor shares the exact field radius.
   // No inner contour: the split in the ridge grants no safe lane.
   const iceFloor=opacity=>{
    ctx.save();ctx.globalAlpha*=opacity;
    ctx.beginPath();ctx.arc(0,0,r,0,tau);ctx.fillStyle=edge;ctx.fill();
    ctx.restore();
   };
   if(kind==='Launch'||(kind==='Hit'&&!a.shell)){
    // The shot already supplies world-space velocity direction.
    ctx.rotate(angle);
    if(kind==='Launch'){
     const pulse=1-ease(q/.84),span=r*(.55+.36*pulse);
     for(const d of [-1,1]){
      const root=[-span*.28,d*span*.46],tip=[span*.9,0];
      face([root,[span*.22,d*span*.18],tip,[0,d*2]],'#74ddfead');
      vein(root,tip,1.45,foam);
     }
     vein([0,0],[span,0],2.5,white);
    }else{
     const t=ease(q/.62);
     for(const d of [-1,1]){
      const tip=[r*(.38+.52*t),d*r*(.35+.57*t)];
      vein([0,0],tip,3,glow);vein([0,0],tip,1.3,white);
      chip(-r*(.18+.44*t),d*r*(.27+.48*t),4,-1);
     }
    }
   }else if(kind==='Fracture'){
    // Stage-three damage bonus on chilled targets. Outward slivers,
    // independent of whether a disarm was applied on this tick.
    // 04U: original 0.32 s flight, then the slivers keep falling to the
    // boots and settle while the outer fade runs out. The tie fades first.
    const s=q*Math.max(.001,f.max)/.32;
    for(const d of [-1,1]){
     const u=d*r*(.60+.28*ease(s)),y=low?-5:Math.min(24,-5-9*ease(s)+14*s*s);
     chip(u,y,4,d);
     ctx.save();ctx.globalAlpha*=1-sat((s-.7)/.4);
     vein([u,y],[d*r*.42,1],1.4,glow);
     ctx.restore();
    }
   }else if(kind==='Break'){
    // Only a previously slowed victim produces the paired broken jaws.
    for(const d of [-1,1]){
     const x=d*r*(.48+.62*ease(q));
     slab(x,11,12,29,d*(2+q*9),1,1);
     chip(x,-15-q*9,5,-d);
    }
   }else if(kind==='Warning'){
    // Only the pending impact has a continuous floor and team perimeter.
    // Inset notches are the NEXT test, never a second live circumference.
    iceFloor((enemy?.145:.10)+.035*q);
    boundary();
    const next=a.nextRadius&&a.nextRadius<r?a.nextRadius:0;
    for(let j=0;j<8;j++){
     ctx.save();ctx.rotate(j*tau/8);
     const h=r-3,w=low?5:5+4*(1-ease(q/.28));
     const tooth=[[h,-w],[h-9,0],[h,w],[h-3,0]];
     shape(tooth,edge,deep,1.35);
     vein([h,-w],[h-9,0],2,foam);
     if(next){
      ctx.globalAlpha*=.68;
      vein([next+6,-5],[next,0],2,edge);
      vein([next+6,5],[next,0],2,edge);
     }
     ctx.restore();
    }
    // A narrowing pair of pressure marks counts down at the top and foot.
    for(const d of [-1,1]){
     const k=d*Math.PI/2,span=(1-q)*.86;
     arc(r-6,k-span,k+span,foam,2);
    }
    label('빙점 '+stage+'/'+(a.count||3)+(a.sameRadius?' · 재결빙':''),0,Math.max(134,r+13),a.sameRadius?112:70);
   }else if(kind==='Hit'){
    // A cracked capsule seeds branching rime rather than a circular wave.
    boundary();
    const grow=ease(q/.48),melt=ease((q-.50)/.5);
    const n=low?7:9;
    for(let i=0;i<n;i++){
     ctx.save();ctx.rotate(tau*i/n+.19*Math.sin(7*i));
     const d=i%2?1:-1,len=r*(.32+.65*grow)*(.96-.19*(i%3)/2);
     const joint=[len*.54,d*len*.11],end=[len,d*len*.03];
     // Forked crystals grow outward; the centre clears as the shell melts.
     const neck=[len*(.16+.53*melt),d*len*.03];
     face([neck,[joint[0],joint[1]-5],end,[joint[0],joint[1]+5]],'#56c5ed73');
     vein(neck,joint,1.3,foam);vein(joint,end,2.5,glow);
     for(let j=0;j<(low?2:3);j++){
      const t=.43+.14*j,h=(j%2?1:-1)*len*(.25-j*.044)*grow;
      const u=[len*t,d*len*.08],v=[len*t+Math.abs(h)*.78,u[1]+h];
      vein(u,v,3.1,sea);vein(u,v,1.65,white);
      if(!low)vein([u[0]+3,u[1]+h*.34],[v[0]+3,u[1]+h*.4],1.1,glow);
     }
     ctx.restore();
    }
    for(const d of [-1,1])chip(d*grow*r*.24,8-19*grow+q*q*26,10,d);
   }else if(kind==='Shatter'||kind==='Condense'){
    if(layer!=='behind')boundary();
    if(layer==='front')return true;
    const inwards=kind==='Condense',rise=ease(q/.29),fracture=sat((q-.19)/.32),fall=sat((q-.44)/.56);
    const span=r*(inwards?.87-.43*rise:.48+.32*rise);
    for(const d of [-1,1]){
     // Pressure ridges rise from a shared seam. The compact variant
     // sweeps in from the perimeter and crushes the seam.
     const foot=r*.26;
     const start=[d*9,foot-3],end=[d*span,foot-9];
     vein(start,end,4,sea);vein(start,end,1.7,glow);
     if(!low)vein([d*span*.6,foot-5],[d*span*.83,foot+5],1.4,foam);
     for(let i=2;i>=0;i--){
      const t=(i+.7)/3.5,x=d*(span*t+fall*r*.12+(inwards?13:0));
      const lift=ease((q-.045*(inwards?2-i:i))/.27);
      const h=r*(.36+.62*lift)*[.90,.67,.49][i]*(1-.82*fall*fall);
      const lean=d*r*(inwards?-.10+.22*fracture:.1+.1*rise+.1*fracture);
      const y=foot-i*4+fall*7;
      // Keep the central facets transparent behind wrists. Outer faces
      // still carry the full cleavage and impact height.
      ctx.save();
      if(!inwards&&i===0)ctx.globalAlpha*=.34+.34*fall;
      slab(x,y,r*(inwards?.18:.21)*(1-.3*fall),h,lean,i,fracture);
      if(!low&&fracture>0&&i<2){
       const seam=[x+lean*.62,y-h*.56];
       vein(seam,[x+lean+d*12*fracture,y-h*.87],1.5,foam);
      }
      ctx.restore();
      if(fracture>0)chip(x+lean,foot-h-r*.17*fracture+fall*fall*r*.36,5+i,d);
     }
    }
   }else if(kind==='Vent'){
    boundary();
    // Two short exhaust slots at the ribs. Pressure peels away from the
    // ports into a translucent wedge, then breaks into receding facets.
    const push=ease(q/.6),split=ease((q-.27)/.5),tail=ease((q-.43)/.52);
    for(const d of [-1,1]){
     const at=(x,y)=>[d*x,y];
     const reach=r*(.29+.62*push),root=8+tail*61;
     const lip=at(root,3),knee=at(root+(reach-root)*.46,-3-5*split),tip=at(reach,-1-10*split);
     if(q<.47){
      shape([at(6,-4),at(13,0),at(11,10),at(6,8)],deep,edge,1.4);
      vein(at(9,-2),at(9,7),2.4,white);
     }
     const top=at(reach*.85,-10-9*push-6*split),base=at(reach*.73,11+8*push);
     ctx.save();ctx.globalAlpha*=1-tail;
     face([lip,top,tip,base],low?'#64eaff77':glass(lip,tip));
     face([knee,top,tip],'#c2faff9c');
     vein(lip,knee,5,sea);vein(lip,knee,3.1,foam);vein(knee,tip,4,glow);
     vein(lip,base,2.3,edge);vein(top,tip,2,white);
     ctx.restore();
     if(q>.18){
      const u=reach*.78+6*split;
      const shard=at(u,8+11*split);
      vein(shard,at(reach,6+6*split),3.2,foam);
      if(!low)chip(u*d,-7-9*split,5,d);
     }
    }
   }else if(kind==='Ult'){
    // The bed freezes across, buckles, then tears down its fault.
    // The fourth pulse closes the fault at the same 75 px radius.
    const seal=stage===4,peak=stage===3,spent=stage<3,last=stage>=(a.count||3);
    // 04U tempo, in seconds since the pulse. Up to h0 the strike keeps the
    // 04T pace, so a longer cue adds a hold and a release, never a slower
    // hit. 1 widens, then settles outside-in. 2 clamps, then gives way at
    // once. 3 holds the open cleft, sheds its facets and leaves the fault.
    const L=Math.max(.001,f.max),T=q*L,g0=T/.4;
    qs=g0;
    const [h0,R]=spent?(stage===1?[.12,.24]:[.10,.17]):[.16,.22];
    // The release would finish two ticks after removal: like the original,
    // the last rendered tick keeps a faint trace instead of a blank frame.
    const H=Math.max(0,L-h0-R),held=sat((T-h0)/Math.max(.001,H)),out=sat((T-h0-H)/(R+1/60));
    const drift=spent?.10:.06,q0=T<h0?g0:Math.min(1,h0/.4+drift*held+(1-h0/.4-drift)*out);
    const surge=ease(q0/.32),open=ease((q0-.18)/.54),sink=sat((g0-.51)/.49);
    const foot=Math.min(32,r*.34),base=ctx.globalAlpha;
    // The floor tint and the outer shelf keep the original 0.40 s envelope,
    // so a spent field never outstays the next warning as an area.
    const fade=Math.pow(1-sat(g0),.47);
    const ground0=base*fade*(spent?.86-.65*ease(g0/.54):1);
    const smooth=t=>t*t*(3-2*t),P=spent?.58:.79,top0=spent?.86:1;
    const stand=T<h0?top0-(top0-P)*(spent?smooth:ease)(T/h0):P;
    const solid=base*stand*(stage===1?1-smooth(out):stage===2?1-sat((out-.2)/.8):1-sat(out/.55));
    // A spent bed keeps half the facets' opacity, so the held ice never
    // floats over a floor that has already gone (no centroid lift, vshake 0).
    const ground=spent?Math.max(ground0,solid*.5):ground0;
    const crumble=i=>stage===1?smooth(sat((out-.15*i)/.7)):stage===2?sat(out/.7)**2:sat(out/.45);
    if(layer!=='front'){
     // A spent pulse is a fracture, never a second danger contour.
     // Hold specular contrast through the initial thrust only. At t+9
     // the first two hits return to the original spent-field rendering.
     const thrust=1-sat(spent?q0/.185:(q0-.105)/.35);
     const relief=seal?0:thrust*thrust*(3-2*thrust);
     const impact=base*fade*relief*(low?.82:1);
     const lifts=stage===1?[.10,.31,.18]:stage===2?[.13,.33,.20]:[0,0,0];
     ctx.globalAlpha=ground0;
     iceFloor((spent?.045:enemy?.16:.11)*(1-sink));
     // Recessed shelf beneath the main ridge.
     if(!low){
      ctx.save();
      const fall=spent?sink:crumble(1);
      ctx.globalAlpha=(spent?ground0:solid)*.48*(1-fall);
      for(const d of [-1,1])for(let j=0;j<2;j++){
       const x=d*r*(.49+j*.22),h=r*(peak?.97:seal?.59:stage===2?.49:.18);
       slab(x,foot-r*.28,r*.24,h*(1-j*.36)*(.6+.4*surge),d*r*.12,j,open);
      }
      ctx.restore();
     }
     // Bridge both banks at boot level even when the target has left.
     // A spent bed fades on the original clock; the last fault lingers.
     const bed=spent?ground:base*stand*(1-smooth(out));
     ctx.globalAlpha=bed;
     const span=r*.54;
     face([[-span,foot-9],[0,foot-16],[span,foot-9],[span*.74,foot+6],[0,foot+10],[-span*.74,foot+6]],enemy?'#b960689c':'#347eacb8');
     for(const d of [-1,1]){
      const seam=[0,foot-4],joint=[d*r*.18,foot-9];
      vein(seam,joint,2.6,edge);vein(joint,[d*span,foot-4],1.8,foam);
      vein([0,foot+5],[d*r*.32,foot+1],2,edge);
     }
     for(const d of [-1,1]){
      const gap=r*(seal?.19+.14*(1-surge):peak?.20+.17*open:stage===2?.115+.10*open:.03+.11*open);
      const at=(x,y)=>[d*(gap+x*(r-gap)),foot+y*r];
      const bank=[at(.02,-.30),at(.32,-.46),at(.68,-.41),at(.92,-.22),at(.76,.02),at(.31,.13),at(0,.08)];
      const front=bank.slice(3).map(([x,y])=>[x,y+r*(.055+.05*surge)*(1-sink)]);
      ctx.globalAlpha=bed;
      face([...bank.slice(3),...front.reverse()],'#112951c9');
      shape(bank,stage===1?'#6fdaf447':'#3976ba73','#96eeffb0',1.35);
      for(let j=3;j<6;j++)vein(bank[j],bank[j+1],2.4,white);
      const split=[at(0,.07),at(.24,-.17),at(.37,-.13),at(.55+.24*surge,-.32)];
      // The last fault cools after its facets fall: a thin seam, no fill.
      if(last&&!spent)ctx.globalAlpha=base*stand*(1-out)**1.6;
      for(let j=1;j<4;j++){
       vein(split[j-1],split[j],3,deep);vein(split[j-1],split[j],1.45,foam);
      }
      if(peak&&impact>0){
       // The third blow splits the visible plinth below the three targets.
       ctx.save();ctx.globalAlpha=impact;
       const heel=at(.31,.19),toe=at(.76,.02),cut=at(.22,-.04);
       face([bank[6],heel,toe,bank[3],cut],'#164a87');
       face([heel,toe,bank[3],bank[5]],'#4dcfe9');
       vein(cut,bank[3],3.6,foam);vein(heel,bank[6],2.3,glow);
       ctx.restore();
      }
      ctx.globalAlpha=solid;
      for(let i=2;i>=0;i--){
       const t=(i+.65)*(peak?.24:.27);
       const x=d*(gap+(r-gap)*t),top=[0,.27,.65,1.18,.78][stage];
       // The first shelf lifts in a broad row, then the second folds in.
       // Keep the last cleft free for the victim and the status tether.
       // Start at the crest on impact. Let the old shelf catch up under
       // the receding facets instead of first rising, then snapping down.
       const lead=spent?1:peak?(low?.45:.85):0;
       // A spent facet outside the next, smaller ring sinks as the flash
       // clears (t+9 to t+19), so the old band never outlasts its 0.40 s
       // original or reads as part of the live warning.
       const beyond=spent&&Math.abs(x)+r*.07>r*(stage===1?.72:.65)?smooth(sat((T-.6*h0)/.085)):0;
       const rise=surge+(1-surge)*relief*lead,fall=Math.max(crumble(2-i),beyond);
       // Hold: 1 keeps leaning out, 2 keeps closing and bows a little.
       const press=stage===2?ease(held):0;
       const stand0=r*top*(1-.22*i)*(.69+.31*rise)*(1-.06*press)+r*lifts[i]*relief*(low?.65:1);
       const h=stand0*(1-.85*fall*fall);
       const bend=low?0:relief*(stage===1?.04:stage===2?-.08:0)+(stage===1?.035:-.045)*(spent?ease(held):0);
       const lean=d*r*(stage===2?-.09*(1-t)+bend:peak?(.06+.18*open)*(1-i*.38):seal?-.06:.05+bend);
       ctx.globalAlpha=solid*(1-.75*beyond);
       slab(x,foot-r*(.14+.035*i),r*(.27-.08*open),h,lean,i,open,impact);
       if(peak||seal){
        // Facets ride the crest, then break off and drop to the floor.
        const y=foot-stand0-r*(.1+.21*open),s=Math.max(0,T-h0-H);
        const air=Math.min(.75*foot+r*.1+stand0,-(60-12*i)*s+2600*s*s);
        ctx.save();ctx.globalAlpha=base*stand*(1-sat((out-.45)/.55));
        chip(x+lean+d*(95+30*i)*s,y+air,6-s*4,d);
        ctx.restore();
       }
      }
     }
     if(peak||seal){
      const h=r*(peak?1.22:.87)*(.73+.27*surge)*(1-.93*crumble(1));
      // Leave the target visible through the cleft at maximum compression.
      ctx.save();ctx.globalAlpha=solid*.09*(1-open);
      slab(0,foot-5,r*.30,h,0,0,open);ctx.restore();
      ctx.globalAlpha=solid;
      for(const d of [-1,1]){
       const root=[d*r*.21,foot-9],tip=[d*r*(.26+.13*open),foot-h*.93];
       vein(root,tip,2,foam);
       if(peak&&!low){
        const lip=[d*r*(.42+.08*open),foot-h*.68];
        face([tip,lip,root],'#79fff83d');
        vein(lip,[d*r*.24,foot-h*.51],1.7,glow);
       }
      }
     }
    }
    if(layer==='behind')return true;
    // The live status tag follows the victim. Do not leave an icon on
    // their old world position, nor redraw the spent field perimeter.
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

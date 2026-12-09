"""Compare air interruption, weapon changes, and familiar return in the live renderer."""
import argparse
from base64 import b64decode
from io import BytesIO
import json
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_b299 import VIEWPORTS
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

PROBE = """({prepare,side,low,current,focus})=>{
 const setup=eval(prepare),table={};
 const ok=(v,label)=>{if(!v)throw Error(label);};
 const place=(a,x,y)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 const reset=(id)=>{
  elapsed=35;clearInput();setup({id,side,dist:104,transcend:true});
  platforms=[{x:0,y:750,w:W},{x:580,y:625,w:150}];reduceMotion=low;
  for(const a of actors)a.locomotion=makeLocomotion(a);
  me.level=8;me.ultLock=0;aim={x:side,y:0};me.angle=side===1?0:Math.PI;syncFacing(me);
  return actors;
 };
 const use=(a,k)=>{ok(skill(a,k),'cast '+k);};
 const go=(t,dir=side)=>{for(let i=0;i<t;i++){clearInput();aim={x:dir,y:0};tick(STEP);}};
 const spot=document.createElement('canvas');spot.width=300;spot.height=224;
 const tile=spot.getContext('2d');
 const original=b170BeginArms;
 let posed,beastInk=null,bodyInk=null;
 const drawBeast=b133DrawBeast,drawLine=line,drawBody=drawWardrobeTorso;
 const silhouette=()=>{const m=ctx.getTransform();return {alpha:ctx.globalAlpha,x:m.e,y:m.f,scale:m.d};};
 drawWardrobeTorso=function(a){
  if(a===me&&a.hero===64)bodyInk=silhouette();
  return drawBody.apply(this,arguments);
 };
 b133DrawBeast=function(a,rig,ink){
  if(a!==me||a.hero!==64)return drawBeast.apply(this,arguments);
  const draw=silhouette(),detail=[];
  line=function(x1,y1,x2,y2,col,w){
   if(col==='#fff2df'&&w===.95)detail.push(ctx.globalAlpha);
   return drawLine.apply(this,arguments);
  };
  try{return drawBeast.apply(this,arguments);}
  finally{line=drawLine;beastInk={...draw,detail};}
 };
 b170BeginArms=function(a,p,preview){if(a===me)posed=p;return original.apply(this,arguments);};
 const read=(frames,save,look=0,span=240)=>{
  posed=null;beastInk=bodyInk=null;qa.poses.length=0;
  const a=me;camX=a.x+look-vw/scale*.5;camY=a.y-vh/scale*.61;shake=0;render(1,0);
  const p=posed,arms=armPresentation(a,p),points=[arms.rear,arms.front,p.point(p.def.tip)];
  ok(points.every(h=>Number.isFinite(h.x)&&Number.isFinite(h.y)),'finite grip and tip');
  const grip=p.def.front&&!arms.free?Math.hypot(p.point(...p.def.front).x-arms.front.x,p.point(...p.def.front).y-arms.front.y):null;
  if(grip!=null)ok(grip<.26,'linked grip on painted handle');
  const row={blade:p.b293Blade??null,knock:a.knock,ground:a.ground,tip:p.def.tip,grip,
   returning:typeof b307PopoReturnWeight==='function'?b307PopoReturnWeight(a):0,
   rear:arms.rear,front:arms.front,y:a.y,form:a.b132?.form,hp:actors[1].hp,weaponFacing:Math.sign(p.ux)};
  if(a.hero===67){
   row.weaponAngle=p.angle;
   row.cutAngle=fx.find(f=>f.style==='b149Hit'&&f.owner===a.id)?.angle??null;
  }
  if(a.hero===66&&a.knock<=0){
   const yaw=p.b437r?.yaw??p.flip,shoulders=[{x:p.body.lean+yaw*1.5,y:p.body.sh},{x:arms.ax,y:arms.ay}];
   row.weaponAxis={x:p.ux,y:p.uy};
   row.motion={angle:a.angle,face:a.face,castAngle:a.castAngle,castKind:a.castKind,castTime:a.castTime,dash:a.dash,bridge:!!p.b437r?.bridge,locked:typeof b307VarkCastAim==='function'&&!!b307VarkCastAim(a)};
   row.weaponTip=points[2];
   if(a.castKind===2)row.impacts=fx.filter(f=>f.hero===66&&f.owner===a.id&&f.style==='b149Hit').map(f=>[f.stage,f.form]);
   row.shoulders=shoulders;row.yaw=yaw;
   const painted=B169_WRISTS.get(a);
   row.elbows=shoulders.map((sh,i)=>{
    const hand=points[i],arm=painted.find(v=>v.support===(i===1)&&Math.hypot(v.x-hand.x,v.y-hand.y)<.001);
    ok(arm,'painted Vark arm ends on the held weapon');
    const j={x:arm.ex,y:arm.ey};
    return {joint:j,upper:Math.hypot(j.x-sh.x,j.y-sh.y),lower:Math.hypot(j.x-hand.x,j.y-hand.y)};
   });
   ok(row.elbows.every(e=>Number.isFinite(e.upper)&&Number.isFinite(e.lower)),'finite Vark elbow lengths');
   if(current)ok(row.elbows.every(e=>Math.min(e.upper,e.lower)>3.5),'Vark visible live elbow segments '+JSON.stringify(row.elbows));
  }
  if(a.hero===64&&current){
   row.returnMix=b307PopoReturnMix(row.returning);
   row.beastInk=beastInk;
   row.bodyInk=bodyInk;
   if(row.returning>0&&beastInk){
    if(bodyInk){
     ok(Math.hypot(beastInk.x-bodyInk.x,beastInk.y-bodyInk.y)<1e-8,'familiar and body have the same rendered foot origin');
     ok(Math.abs(beastInk.alpha+bodyInk.alpha-1)<1e-8,'rendered silhouettes share one opacity handoff');
    }
    ok(beastInk.detail.every(alpha=>Math.abs(alpha-beastInk.alpha*.8)<1e-8),'familiar fur detail inherits return opacity');
   }
  }
  if(save){
   tile.fillStyle='#182638';tile.fillRect(0,0,300,224);
   const crop=span/240;
   tile.drawImage(cv,cv.width*.5-span*.5*(cv.width/vw),cv.height*.61-100*crop*(cv.height/vh),
     span*(cv.width/vw),180*crop*(cv.height/vh),0,0,300,224);
   row.image=spot.toDataURL().split(',')[1];
  }
  frames.push(row);return row;
 };
 const samples=(frames,count,interval=4,look=0,span=240)=>{for(let i=0;i<count;i++){go(1);read(frames,i%interval===0||i===count-1,look,span);}};
 if(focus!=='trio'){
 for(const kind of ['shigure-basic','shigure-dash','shigure-q']){
  const [a,b]=reset('shigure');const frames=[];
  place(a,a.x,681);place(b,b.x,681);b.hp=2000;
  if(kind==='shigure-basic')basic(a);else use(a,kind==='shigure-dash'?0:2);
  go(kind==='shigure-dash'?9:11);
  const before=read(frames,true),hp=b.hp;
  ok(!before.ground&&before.blade>.6,'airborne exposed blade');
  hit(b,a,12,-side*180,-135);go(1);
  const hitFrame=read(frames,true);
  if(current)ok(hitFrame.blade>=before.blade*.8&&hitFrame.knock>0,'interrupted weapon continuity '+kind+' '+JSON.stringify([before.blade,hitFrame.blade,hitFrame.knock]));
  samples(frames,51);
  ok(!a.sgAction&&b.hp===hp&&frames.at(-1).blade===0,'interrupted '+kind+' '+JSON.stringify([!!a.sgAction,b.hp,hp,frames.at(-1).blade,hitFrame.knock]));
  table[kind]=frames;
 }
 // Focused state regression: re-chain before the .085s visual bridge ends,
 // then interrupt and resume before the .22s sheath return completes.
 if(current){
  ok(typeof b307ShigureSample==='function','current Shigure transition sampler');
  const [a,b]=reset('shigure');const frames=[];
  const equalPose=(x,y)=>x.every((v,i)=>Math.abs(v-y[i])<1e-8);
  a.sgVisual=b306ShigureAction(a,'basic',.32,a.angle);
  elapsed+=.13;read(frames,true);
  a.sgVisual=b306ShigureAction(a,'echo',.38,a.angle);
  elapsed+=.025;
  const previous=b307ShigureSample(a.sgVisual);
  ok(!equalPose(previous,b306ShigureTrack(a.sgVisual)),'bridge fixture distinguishes displayed and authored pose');
  a.sgVisual=b306ShigureAction(a,'dash',.42,a.angle);
  ok(equalPose(a.sgVisual.carry.pose,previous)&&equalPose(b307ShigureSample(a.sgVisual),previous),'second chain keeps blended pose');
  elapsed+=.025;read(frames,true);
  const interrupted=b307ShigureSample(a.sgVisual),hp=b.hp;
  a.knock=.2;b293ShigureTick(a,STEP);
  ok(a.sgReturn&&equalPose(a.sgReturn.pose,interrupted),'interruption stores blended pose');
  ok(!a.sgAction&&b.hp===hp,'visual interruption does not add damage');
  elapsed+=.055;a.knock=0;read(frames,true);
  const returning=b307ShigureReturn(a),expected=returning.pose.map(v=>v*returning.swing);
  a.sgVisual=b306ShigureAction(a,'basic',.32,a.angle);
  ok(equalPose(a.sgVisual.carry.pose,expected)&&equalPose(b307ShigureSample(a.sgVisual),expected),'resume from partial sheath return');
  read(frames,true);
  table['shigure-repeat-chain']=frames;
 }
 for(const kind of ['vark-shift','vark-x','vark-q']){
  const [a,b]=reset('vark');const frames=[];const z=b132State(a);
  z.form=1;z.n=2;read(frames,true);
  if(kind==='vark-x')ok(mobility(a),'X switch');else use(a,kind==='vark-shift'?0:2);
  read(frames,true);samples(frames,96,8);
  if(kind!=='vark-q')ok(z.form===2,'spear to hammer');
  else{
   ok(b.hp<2000&&z.jobs.length===0,'completed weapons');
   if(current){
    const impacts=new Map(frames.flatMap(r=>r.impacts||[]));
    ok(impacts.size>=2&&[...impacts].every(([stage,form])=>form===(1+stage)%3),'Q hit sparks carry each landed weapon form');
   }
  }
  if(current)ok(new Set(frames.map(r=>Math.round(r.tip))).size>1,'different weapon lengths');
  table[kind]=frames;
 }
 // Test all three switch directions and E follow-through, with airborne aim reversals.
 if(current){
  // Very close hand targets still need visible upper and lower arm segments.
  const [foldActor]=reset('vark');
  for(const face of [-1,1])for(const yaw of [-1,-.5,0,.5,1])for(const support of [false,true])for(let k=0;k<=36;k++)for(let n=0;n<32;n++){
   const d=k/4,t=n*Math.PI/16,hand={x:d*Math.cos(t),y:d*Math.sin(t)};
   const joint=b306LateFold({hero:foldActor.hero,face},0,0,hand,yaw,support);
   const upper=Math.hypot(joint.x,joint.y),lower=Math.hypot(joint.x-hand.x,joint.y-hand.y);
   ok(Math.min(upper,lower)>(d<=3?3.8:3.5)&&Math.max(upper,lower)<=12.6,'Vark close grip keeps two visible arm segments '+JSON.stringify({face,yaw,support,d,n,upper,lower}));
  }
  // Probe the shortest-angle branch cut directly; a coarse angle grid only checks lengths.
  // The old angle interpolation jumped across this boundary with a stationary grip.
  let seamPeak={jump:0};
  for(const face of [-1,1])for(const yaw of [-1,-.5,0,.5,1])for(const support of [false,true])for(const d of [3.25,3.5,4,4.5,4.75,5,6,9]){
   foldActor.face=face;
   const sign=face*(support?-1:1),start=Math.atan2(5.5,sign*2.5);
   const t=start+Math.PI-sign*Math.PI/2,eps=.001;
   const probeActor={hero:foldActor.hero,face};
   const sample=(angle)=>b306LateFold(probeActor,0,0,{x:d*Math.cos(angle),y:d*Math.sin(angle)},yaw,support);
   const a=sample(t-eps);elapsed+=STEP;
   const b=sample(t+eps),jump=Math.hypot(a.x-b.x,a.y-b.y);
   ok(Number.isFinite(jump),'finite Vark branch cut probe');
   if(jump>seamPeak.jump)seamPeak={jump,face,yaw,support,d,t,before:a,after:b};
  }
  ok(seamPeak.jump<.06,'Vark elbows stay continuous across the former shortest-angle cut');
  table['vark-shift'][0].foldSeam=seamPeak;
  for(const input of ['shift','x','e'])for(const form of [0,1,2]){
   const [a,b]=reset('vark');const z=b132State(a),frames=[];
   z.form=form;z.n=2;place(a,a.x,650);place(b,b.x,650);b.hp=2000;
   read(frames,true).phase='pre-input';
   if(input==='x')ok(mobility(a),'airborne X switch');else use(a,input==='e'?1:0);
   const to=input==='e'?form:(form+1)%3,committedAngle=a.castAngle,committedFace=a.b307VarkCastFace;
   ok(z.form===to,'airborne weapon form '+input+' '+form);
   if(input!=='x'){
    ok(committedFace===side&&Number.isFinite(committedAngle),'cast stores committed direction '+input);
    if(a.knock>0||a.reload>0||(a.dash>0&&input!=='shift'))ok(b307VarkCastAim(a)===null,'interrupt takes priority '+input);
    else ok(b307VarkCastAim(a)?.face===committedFace,'eligible cast exposes committed face '+input);
   }
   // Explicitly sample the actual cast entry before tick mutates aim or movement.
   if(input!=='x')ok(b307VarkEntryWeight(a)<1e-8,'immediate hit starts with no visual impulse');
   else ok(b307VarkEntryWeight(a)===1,'X switch does not use cast entry easing');
   read(frames,true).phase='cast-entry';
   let lockedSamples=0,dashSamples=0,lastEntry=0;
   for(let i=0;i<48;i++){
    clearInput();
    const x=(i%12<6?side:-side)*.08,y=i%24<12?-1:1;
    aim={x,y};tick(STEP);
    const row=read(frames,i%4===0||i===47||(input==='shift'&&form!==0&&i>=5&&i<=18)),v=b172Form(a,true),grip=b307VarkGrip(a);
    row.phase=i===0?'first-tick':'follow-through';
    if(input!=='x'&&a.castTime>0&&a.knock<=0&&(a.dash<=0||input==='shift')&&a.reload<=0){
     lockedSamples++;
     const entry=b307VarkEntryWeight(a);
     ok(entry>=lastEntry-1e-8&&entry<=1,'cast entry ease is monotonic');lastEntry=entry;
     if(a.castDur-a.castTime>=.045)ok(entry===1,'full follow-through after entry ease');
     if(a.dash>0)dashSamples++;
     const committed=b307VarkCastAim(a);
     ok(committed&&Math.abs(b437rDelta(committed.angle,committedAngle))<1e-8&&committed.face===committedFace,'committed cast direction survives live aim reversal');
    }
    ok(grip[2]===[43,54,37][v],'visible form tip matches active head');
    ok(grip[1]<=(v===0?3.5:v===1?7:5)+1e-8,'support palm clears guard');
    ok(grip[0]>=-5&&grip[0]<=-3,'rear palm stays on shaft');
    ok(row.grip!==null,'two handed grip remains linked');
   }
   if(input!=='x')ok(lockedSamples>0,'follow-through was actually sampled '+input+' '+form);
   if(input==='shift')ok(dashSamples>0,'own shift dash direction was actually sampled '+form);
   table['vark-air-'+input+'-'+form]=frames;
  }
  // Moving attacks and the airborne scheduled strikes use the same sockets as the switch.
  for(const [label,form,move,k] of [['advance',1,side,1],['retreat',0,-side,-1],['air-q',2,-side,2]]){
   const [a,b]=reset('vark'),z=b132State(a),frames=[];
   z.form=form;z.n=3;
   const air=k===2;
   place(a,a.x,air?677:750);place(b,a.x+side*85,air?677:750);b.hp=2000;
   const moveTick=()=>{
    clearInput();keys.add(move>0?'d':'a');
    mouse.active=true;mouse.x=(a.x+side*360-camX)*scale;mouse.y=(a.y-28-camY)*scale;
    aim={x:side,y:0};tick(STEP);
   };
   for(let i=0;i<9;i++)moveTick();
   place(b,a.x+side*61,a.y);a.angle=side===1?0:Math.PI;syncFacing(a);
   const before=read(frames,true),health=b.hp;
   ok(Math.sign(a.vx)===move&&before.ground!==air,'Vark movement supplied actual velocity and contact state');
   if(k<0)ok(basic(a),'moving basic');else use(a,k);
   read(frames,true);
   for(let i=0;i<90;i++){moveTick();read(frames,i%6===0||i===89);}
   ok(frames.every(r=>r.grip!==null)&&!z.jobs.length,'Vark moving attacks finish with two attached palms');
   ok(b.hp<health,'Vark moving attacks reached a target '+label);
   table['vark-move-'+label]=frames;
  }
  {
   const [a,b]=reset('vark'),z=b132State(a),frames=[];
   z.form=0;z.n=3;use(a,2);
   // The opponent clears the initial sector before the first scheduled hit.
   place(b,a.x-side*185,a.y);
   const health=b.hp;
   samples(frames,83,7);
   ok(b.hp===health&&frames.every(r=>!r.impacts?.length),'evading the sector prevents damage and contact sparks');
   table['vark-q-evade']=frames;
  }
  // Re-enter from the longest grip even if the currently drawn form came from a Q stage.
  const [a,b]=reset('vark'),z=b132State(a);
  z.form=2;a.b136SwingForm=1;a.b134SwingAt=elapsed;
  b307VarkSwitch(a,z);a.b136SwingForm=null;
  ok(z.form===0&&b307VarkGrip(a)[1]<=3.5,'spear visual to sword guard clearance');
 }
 if(current&&typeof b307ArcLane==='function'){
  {
   const [a,b]=reset('shigure'),frames=[];
   b.hero=65;resetIdentity(b);place(b,a.x+side*82,a.y);b.hp=2000;b.protect=0;
   b67fMark(a,b);a.cool[0]=8;use(a,1);go(18);
   ok(a.sgEchoes.length===1,'Shigure armed a fixed echo');
   const mark=fx.find(f=>f.style==='b293DrawEchoWarn');
   read(frames,true,side*34,250);
   ok(mark&&mark.x===a.sgEchoes[0].x,'Shigure warning is anchored to queued echo');
   const hp=b.hp,cool=a.cool[0],z=b132State(b);z.shield=80;z.shieldUntil=elapsed+1;
   samples(frames,38,3,side*34,250);
   ok(b.hp===hp&&z.shield<80&&fx.some(f=>f.style==='b293DrawEchoGuard')&&a.cool[0]>cool-.5,
      'A shield absorbs the echo without Shigure gaining a recovery bonus');
   table['shigure-guard-echo']=frames;
  }
  for(const mode of ['preblocked','blocked','reopened']){
   const [a,b,ally]=reset('arcanum'),frames=[];
   const hitX=a.x+side*83, farX=a.x+side*208;
   place(b,hitX,a.y);b.hp=2000;b.dummy=true;
   const far=make(0,b.team,farX);actors.push(far);place(far,farX,a.y);far.dummy=true;far.hp=2000;far.protect=0;
   const z=b75bState(a);z.runes=1;z.lastRune=1;
   const wall={id:10000,x:a.x+side*145-8,y:a.y-95,w:16,h:95,hp:500,max:500};
   const aim={x:a.x+side*235,y:a.y-28};
   if(mode==='preblocked'){
    walls=[wall];
    const drag={id:'keyboard',key:'q',k:2,spec:b66t1Spec(a,2),snap:{angle:a.angle},
      stamp:b126aStamp(a,2),touch:false,moved:true,point:aim};
    const preview=b66t1Preview(a,drag);
    ok(Math.abs(preview.p.x-aim.x)<1e-8&&b307ArcLane(muzzle(a),preview.p).blocked,
       'Arcanum drag retains the requested direction and clips the shown corridor');
    qaSkillAim=drag;
    ok(b66t1Finish()&&touchEdgeAim.get('q')?.point?.x===aim.x,
       'Release preserves the same fire corridor aim');
    clearInput();
   }
   a.qaCastPoint=aim;use(a,2);a.qaCastPoint=null;
   const warn=fx.find(f=>f.style==='b294ArcWarn');
   ok(warn&&(mode==='preblocked'?warn.art.blocked:warn.r>80),'Arcanum announced the fire corridor');
   go(8);walls=[wall];
   const blocked=b307ArcWarning(warn);
   ok(blocked.art.blocked&&(mode==='preblocked'?blocked.r===warn.r:blocked.r<warn.r),
      'Live fire warning stops at cover');
   read(frames,true,side*110,340);
   if(mode==='reopened'){
    go(8);wall.hp=0;
    ok(!b307ArcWarning(warn).art.blocked&&b307ArcWarning(warn).r===warn.r,'fire warning reopens on cover destruction');
   }
   samples(frames,57,4,side*110,340);
   const impact=fx.find(f=>f.style==='b294ArcStrike');
   ok(b.hp<2000&&(far.hp<2000)===(mode==='reopened')&&impact?.art.blocked===(mode!=='reopened'),
      'Actual fire stops at cover while the clear portion still hits');
   ok(Math.abs(impact.r-(mode==='reopened'?warn.r:blocked.r))<1e-8,'fire warning matches impact geometry');
   table['arcanum-'+mode]=frames;
  }
 }
 for(const kind of ['popo-manual','popo-expiry','popo-ground-manual','popo-ground-expiry']){
  const [a,b]=reset('popo');const frames=[];const z=b132State(a);
  z.n=2;use(a,2);go(180);
  const ground=kind.includes('-ground-'),manual=kind.endsWith('-manual');
  place(a,a.x,ground?750:678);place(b,b.x,ground?750:681);read(frames,true);
  const health=b.hp;
  if(manual)use(a,2);else z.until=elapsed+STEP*.5;
  samples(frames,65,2);
  ok(!b133Beast(a)&&((b.hp<health)===manual),'return damage only on manual finish');
  if(current){
   ok(frames.some(r=>r.returning>.5)&&frames.at(-1).returning===0,'return blend completes');
   if(visualDensity<2)ok(frames.some(r=>r.returning>0&&r.beastInk?.detail.length),'rendered returning fur detail sampled');
   const start=b307PopoReturnMix(1),end=b307PopoReturnMix(0);
   ok(start.beast===1&&start.body===0&&start.scale===1&&end.beast===0&&end.body===1,'return endpoints');
   let prior=start;
   for(let i=1;i<=100;i++){
    const m=b307PopoReturnMix(1-i/100);
    ok(m.beast<=prior.beast+1e-8&&m.body>=prior.body-1e-8&&m.scale<=prior.scale+1e-8,'monotonic silhouette handoff');
    ok(Math.max(m.beast,m.body)>=.5,'return keeps a readable actor silhouette');
    if(Math.min(m.beast,m.body)>.18)ok(m.scale<.68,'familiar contracts before visible silhouette overlap');
    prior=m;
   }
  }
  table[kind]=frames;
 }
 {
  const [a,b]=reset('tessen');const frames=[];
  b75bState(a).open=true;
  use(a,2);go(4);
  const first=read(frames,true);
  for(let i=0;i<85;i++){go(1,-side);read(frames,i%7===0);}
  if(current)ok(frames.slice(0,22).every(f=>f.weaponFacing===first.weaponFacing),'Tessen fan stays on committed side during aim reversal');
  table['tessen-turn']=frames;
 }
 {
  const [a,b]=reset('baryon');const frames=[];
  const z=b132State(a);z.n=3;
  use(a,1);go(4);read(frames,true);
  const shield=z.shield;hit(b,a,28,0,0);go(3);read(frames,true);
  ok(z.shield<shield&&z.absorbed>0,'shield absorbs with its original collision');
  if(current&&typeof b307BaryonShieldHit==='function'){
   const absorb=fx.find(f=>f.style==='b307BaryonShield');
   ok(absorb&&!absorb.art.broken&&Math.cos(absorb.angle)*side>.9,'shield absorbs in the source direction');
   go(7);const health=a.hp;hit(b,a,180,0,0);go(1);
   const broken=fx.find(f=>f.style==='b307BaryonShield'&&f.art.broken);
   ok(broken&&z.shield===0&&a.hp<health&&z.absorbed>0,'broken shield displays a tell and retains spendable charge');
   read(frames,true);
  }
  go(75);samples(frames,35,4);
  use(a,2);samples(frames,49,5);
  ok(z.absorbed===0&&b.hp<2000,'shield investment discharged with Q');
  table['baryon-shield']=frames;
 }
 }
 if(focus!=='original'){
  for(const id of ['nox','tessen','astraea']){
   const [a,b]=reset(id),frames=[];
   ok(basic(a),'move/basic '+id);
   for(let i=0;i<33;i++){
    clearInput();keys.add(side===1?'d':'a');aim={x:side,y:0};
    tick(STEP);read(frames,i%5===0);
   }
   go(52);
   a.ground=false;a.y=a.py=663;a.vy=-190;
   ok(basic(a),'air basic '+id);
   for(let i=0;i<42;i++){
    clearInput();keys.add(side===1?'a':'d');aim={x:side,y:0};
    tick(STEP);read(frames,i%6===0);
   }
   table[id+'-basic-motion']=frames;
  }
  for(const result of ['hit','cover','cancel']){
   const [a,b]=reset('nox'),frames=[],z=b132State(a);
   const hv=b.hp;
   z.n=1;z.echo=elapsed+6;a.cool[0]=5;
   place(a,a.x,660);place(b,b.x,660);
   if(result==='cover')walls=[{id:11000,x:a.x+side*53-6,y:605,w:12,h:130,hp:500,max:500}];
   use(a,1);read(frames,true);
   if(current)ok(b.hp===hv&&z.reverse?.angle===a.castAngle,'Nox gives a committed windup before impact');
   go(6,-side);read(frames,true);
   if(result==='cancel')a.knock=.22;
   for(let i=0;i<43;i++){go(1,-side);read(frames,i%3===0);}
   if(current){
    ok((b.hp<hv)===(result==='hit'),'Nox E damage agrees with the warned path');
    ok((a.cool[0]<4.0)===(result==='hit'),'Nox charged refund requires actual damage');
    if(result==='hit'){
     const contact=frames.find(f=>f.hp<hv);
     ok(contact.cutAngle!==null&&Math.cos(contact.cutAngle)*side>.99,'Nox damage follows committed heading during aim reversal');
     ok(Math.abs(b437rDelta(contact.weaponAngle,contact.cutAngle))<.35,'Nox blade points into the hit on contact');
    }
   }
   table['nox-e-'+result]=frames;
  }
  {
   const [a,b]=reset('nox'),frames=[],z=b132State(a);
   use(a,2);samples(frames,7,2);
   a.knock=.22;samples(frames,56,6);
   if(current)ok(z.jobs.length===0&&b.hp===2000,'Nox interrupted Q discards all queued cuts');
   table['nox-q-cancel']=frames;
  }
  {
   const [a,b]=reset('tessen'),frames=[],z=b75bState(a);
   for(const opened of [true,false]){
    a.cool[0]=0;
    const start=current?b307FanSpread(z):0;
    use(a,0);
    if(current)ok(z.open===opened&&b307FanSpread(z)===start,'Tessen fold begins at the displayed angle');
    let prev=start;
    for(let i=0;i<22;i++){
     go(1,-side);read(frames,i%2===0);
     if(current){
      const now=b307FanSpread(z);
      ok(Math.abs(now-prev)<.075,'Tessen fan ribs move continuously');
      ok(opened?now>=prev:now<=prev,'Tessen fan does not reverse its fold mid-cast');
      prev=now;
     }
    }
    if(current)ok(prev===(opened?.95:.17),'Tessen fan settles in its combat state');
    go(72);a.angle=side===1?0:Math.PI;
   }
   use(a,1);samples(frames,47,5);
   table['tessen-fold']=frames;
  }
  {
   const [a,b]=reset('tessen'),frames=[],z=b75bState(a);
   z.open=true;use(a,2);
   samples(frames,10,2);
   a.knock=.26;samples(frames,75,6);
   if(current)ok(!z.fanUlt&&b.hp===2000,'Tessen interruption cancels both pending fan cuts');
   table['tessen-q-cancel']=frames;
  }
  for(const result of ['connected','blocked','reopened']){
   const [a,b]=reset('astraea'),frames=[],z=b75bState(a);
   const x=a.x,y=a.y-28;
   place(b,x+side*155,a.y);
   z.stars=[{x:x+side*55,y,until:elapsed+7},{x:x+side*224,y,until:elapsed+7}];
   use(a,2);read(frames,true,side*92,320);
   if(current)ok(z.cross&&z.jobs.some(p=>p.kind==='b79bStarLink'),'Astraea commits both distinct cores');
   const wall={id:11000,x:x+side*101-8,y:y-30,w:16,h:68,hp:500,max:500};
   go(7);
   if(result!=='connected'){walls=[wall];read(frames,true,side*92,320);}
   go(10);
   if(result==='reopened'){wall.hp=0;read(frames,true,side*92,320);}
   samples(frames,19,2,side*92,320);
   if(current){
    ok((b.hp<2000)===(result!=='blocked'),'Astraea linking observes cover at contact');
    ok(fx.some(f=>f.style===(result==='blocked'?'b307StarBreak':'b79bStarImpact')),'Astraea visual marks actual link outcome');
   }
   const before=b.hp;
   samples(frames,34,5,side*92,320);
   ok(b.hp<before,'Astraea isolated center impact follows the link');
   table['astraea-q-'+result]=frames;
  }
 }
 b170BeginArms=original;
 return table;
}"""


def capture(browser, root, viewport, side, current, focus=None):
    width, height = viewport
    with serve(root) as url, browser.new_context(viewport={'width': width, 'height': height},
                                              is_mobile=width != 1280, has_touch=width != 1280) as context:
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page, 58)
        page.evaluate(OBSERVE)
        page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
        result = page.evaluate(PROBE, dict(prepare=PREPARE, side=side, low=width != 1280, current=current, focus=focus))
        assert not errors, errors
        return result


def sheet(path, images):
    canvas = Image.new('RGB', (5*300, ((len(images)+4)//5)*244), '#182638')
    draw = ImageDraw.Draw(canvas)
    for i, image in enumerate(images):
        x, y = i % 5 * 300, i // 5 * 244
        canvas.paste(Image.open(BytesIO(b64decode(image))).convert('RGB'), (x, y+20))
        draw.text((x+4, y+4), str(i+1), fill='white')
    canvas.save(path)


def vark_track_summary(samples):
    """Report pose-derived measurements, not a visual approval or a physics verdict."""
    from math import atan2, hypot, degrees

    def dist(a, b):
        return hypot(a['x'] - b['x'], a['y'] - b['y'])

    valid = [r for r in samples if 'elbows' in r]
    assert len(valid) == len(samples), 'missing unhurt Vark elbow samples'
    lengths = [e[k] for r in valid for e in r['elbows'] for k in ('upper', 'lower')]
    max_delta, max_excess, max_axis, max_tip = 0., 0., 0., 0.
    peak_frame = axis_peak_frame = tip_peak_frame = segment_peak_frame = None
    for i, (a, b) in enumerate(zip(samples, samples[1:]), 1):
        # First two samples may straddle an intentional weapon-form change.
        for role, hand in enumerate(('rear', 'front')):
            e, f = a['elbows'][role], b['elbows'][role]
            delta = max(abs(e[k] - f[k]) for k in ('upper', 'lower'))
            excess = max(0., dist(e['joint'], f['joint']) - dist(a[hand], b[hand]))
            if excess > max_excess:
                max_excess, peak_frame = excess, i
            if delta > max_delta:
                max_delta, segment_peak_frame = delta, i
        u, v = a['weaponAxis'], b['weaponAxis']
        axis = abs(degrees(atan2(u['x']*v['y']-u['y']*v['x'],
                                 u['x']*v['x']+u['y']*v['y'])))
        if axis > max_axis:
            max_axis, axis_peak_frame = axis, i
        if a['tip'] == b['tip']:
            tip_step = dist(a['weaponTip'], b['weaponTip'])
            if tip_step > max_tip:
                max_tip, tip_peak_frame = tip_step, i
    def pair(frame):
        if frame is None:
            return None
        return [dict(phase=r.get('phase'), motion=r.get('motion'), form=r.get('form'), tip=r.get('tip'),
                     elbows=r.get('elbows')) for r in samples[frame-1:frame+1]]

    entry_a, entry_b = samples[:2]
    u, v = entry_a['weaponAxis'], entry_b['weaponAxis']
    entry_axis = abs(degrees(atan2(u['x']*v['y']-u['y']*v['x'], u['x']*v['x']+u['y']*v['y'])))
    entry_tip = dist(entry_a['weaponTip'], entry_b['weaponTip']) if entry_a['tip'] == entry_b['tip'] else None
    min_frame = min(range(len(samples)), key=lambda i: min(e[k] for e in samples[i]['elbows'] for k in ('upper', 'lower')))
    return dict(samples=len(samples), entry_axis_deg=round(entry_axis, 3),
                entry_same_form_tip_px=round(entry_tip, 3) if entry_tip is not None else None,
                min_segment=round(min(lengths), 3),
                min_segment_frame=min_frame,
                min_segment_phase=samples[min_frame].get('phase'),
                elbow_peak_state=pair(peak_frame), axis_peak_state=pair(axis_peak_frame),
                tip_peak_state=pair(tip_peak_frame),
                max_segment=round(max(lengths), 3), max_segment_step=round(max_delta, 3),
                max_elbow_excess=round(max_excess, 3), peak_frame=peak_frame,
                max_axis_step_deg=round(max_axis, 3), max_same_form_tip_step=round(max_tip, 3),
                axis_peak_frame=axis_peak_frame, tip_peak_frame=tip_peak_frame,
                segment_peak_frame=segment_peak_frame)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--width', type=int)
    parser.add_argument('--side', type=int, choices=(-1, 1), help='Replay one direction while iterating')
    parser.add_argument('--baseline', action='store_true')
    parser.add_argument('--focus', choices=('trio', 'original'), help='Replay a subset when iterating')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p, p.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        for viewport in VIEWPORTS:
            if args.width and args.width != viewport[0]:
                continue
            primary = -1 if viewport[0] == 360 else 1
            for side in (args.side,) if args.side else (primary, -primary):
                prefix = str(viewport[0]) if side == primary else f'{viewport[0]}-mirror'
                result = capture(browser, args.root, viewport, side, not args.baseline, args.focus)
                for name, samples in result.items():
                    images = [r.pop('image') for r in samples if 'image' in r]
                    sheet(args.out / f'{prefix}-{name}.png', images)
                    if name == 'vark-shift' and 'foldSeam' in samples[0]:
                        print('VARK_FOLD_SEAM ' + json.dumps(dict(width=viewport[0], side=side,
                              **samples[0]['foldSeam'])), flush=True)
                    if name.startswith('vark-air-'):
                        metrics = vark_track_summary(samples)
                        if not args.baseline:
                            assert metrics['max_segment_step'] <= 3.074, (prefix, name, metrics['max_segment_step'])
                        if name == 'vark-air-shift-1':
                            assert metrics['max_segment_step'] < 2.6, (prefix, metrics['max_segment_step'])
                        print('VARK_TRACK ' + json.dumps(dict(width=viewport[0], side=side,
                              path=name, **metrics)), flush=True)
                (args.out / f'{prefix}-tracks.json').write_text(json.dumps(result, indent=2))
                print(f'{viewport} side={side}: {len(result)} live transition paths', flush=True)


if __name__ == '__main__':
    main()

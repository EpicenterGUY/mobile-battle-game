"""Exercise B307 stance, terrain counterplay, and sustained live combat."""
import argparse
import json
import math
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b307_transitions import ROOT, VIEWPORTS, capture, sheet

PROBE = """({prepare,side,low,current,focus})=>{
 const setup=eval(prepare),cases={};
 const assert=(ok,label)=>{if(!ok)throw Error(label);};
 const aimAt=(a,angle)=>{
  clearInput();mouse.active=true;
  mouse.x=(a.x+Math.cos(angle)*150-camX)*scale;
  mouse.y=(a.y-28+Math.sin(angle)*150-camY)*scale;
 };
 const tickAt=(a,angle,move=0,fire=false)=>{
  aimAt(a,angle);
  if(move)keys.add(move>0?'d':'a');
  firing=fire;tick(STEP);
 };
 const reset=(slug,variants=[0,0])=>{
  elapsed=35;clearInput();setup({id:slug,side,dist:80,transcend:true});
  platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
  const [a,b,c]=actors;
  a.level=10;a.ultLock=0;a.arrivalAt=-100;a.mutations=variants;
  c.hp=maxHP(c);b.hp=2000;
  return [a,b,c];
 };
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 const add=(team,x,y=750)=>{
  const a=make(0,team,x);actors.push(a);place(a,x,y);
  Object.assign(a,{dummy:true,hp:2000,protect:0});return a;
 };
 const angle=(p=0,d=side)=>d>0?p:Math.PI-p;
 const cast=(a,k,dir=angle())=>{a.angle=dir;syncFacing(a);assert(skill(a,k),'skill '+a.hero+'/'+k);};
 const recover=a=>{for(let i=0;i<118;i++)tickAt(a,a.angle);};
 const tile=document.createElement('canvas');tile.width=300;tile.height=224;
 const crop=tile.getContext('2d'),begin=b170BeginArms;
 let tracked=null,rig=null;
 b170BeginArms=function(a,p){if(a===tracked)rig=p;return begin.apply(this,arguments);};
 const delta=(a,b)=>Math.abs(Math.atan2(Math.sin(a-b),Math.cos(a-b)));
 const cue=(a,style)=>fx.find(f=>f.owner===a.id&&f.style===style&&f.life>0);
 const snap=(a,frames,teamView,save=false)=>{
  tracked=a;rig=null;
  camX=a.x-vw*.50/scale;camY=a.y-vh*.59/scale;shake=0;
  const player=me;me=teamView;
  try{render(1,STEP);}finally{me=player;}
  assert(rig,'drawn actor');
  const arms=armPresentation(a,rig);
  const point=(name,hand)=>rig.def[name]?Math.hypot(rig.point(...rig.def[name]).x-hand.x,rig.point(...rig.def[name]).y-hand.y):null;
  const row={elapsed,hp:actors[1].hp,cast:a.castKind,angle:rig.angle,ammo:a.ammo,reload:a.reload,
   vx:a.vx,castTime:a.castTime,hip:rig.body.hipX,retreat:rig.body.retreat,
   wrist:[arms.rear.x-rig.body.lean,arms.rear.y-rig.body.sh],
   support:[arms.front.x-arms.ax,arms.front.y-arms.ay],
   grip:[point('rear',arms.rear),point('front',arms.front)],
   free:arms.free,star:rig.b75e?.starGesture??null,team:a.team,view:teamView.team};
  if(save){
   crop.fillStyle='#182638';crop.fillRect(0,0,300,224);
   crop.drawImage(cv,cv.width*.50-144*cv.width/vw,cv.height*.59-106*cv.height/vh,
    288*cv.width/vw,206*cv.height/vh,0,0,300,224);
   row.image=tile.toDataURL().split(',')[1];
  }
  frames.push(row);return row;
 };
 try{
  if(focus!=='support'){
  for(let s=0;s<3;s++)for(let e=0;e<3;e++){
   const [a,b,c]=reset('nox',[s,e]),frames=[],z=b132State(a),friendly=a;
   const enemyView=(s+e)%2?b:c;
   place(a,465,630);b.dummy=true;z.n=2;z.echo=elapsed+5;
   const pitch=angle(-1.34);
   for(let i=0;i<8;i++){tickAt(a,pitch);snap(a,frames,friendly,false);}
   cast(a,1,pitch);
   const cut=z.reverse,interrupted=(s+e)%3===2;
   for(let i=1;i<=45;i++){
    place(b,a.x+Math.cos(pitch)*77,a.y+Math.sin(pitch)*77);
    if(i===9&&interrupted)a.knock=.24;
    tickAt(a,angle(.45,-side));const row=snap(a,frames,enemyView,[2,9,15,26].includes(i)&&s===e);
    row.reverse=cut.angle;row.hit=cue(a,'b149Hit')?.angle??null;
    if(row.hit!==null)assert(delta(row.hit,cut.angle)<.001,'committed reverse');
   }
   assert(interrupted?b.hp===2000:b.hp<2000,'reverse/interrupt damage '+s+'/'+e);
   assert(z.n===1,'reverse consumes one echo per input');
   cases['nox-e-'+s+e]=frames;
  }
  for(const interrupt of [false,true]){
   const [a,b,c]=reset('nox'),frames=[],z=b132State(a);z.n=1;z.echo=elapsed+4;
   const view=interrupt?b:a,stages=new Set(),hits=new Set();
   cast(a,2);
   const queued=z.jobs.map(p=>({angle:p.angle,stage:p.stage,r:p.r}));
   for(let i=0;i<68;i++){
    place(b,a.x+side*63,a.y);
    if(interrupt&&i===23)a.knock=.31;
    tickAt(a,angle(0,-side));
    const warn=cue(a,'b307NoxUltWarn'),hit=cue(a,'b149Hit');
    if(warn){
     const p=queued[warn.art.stage];stages.add(p.stage);
     assert(delta(warn.angle,p.angle)<.001&&warn.r===p.r,'current cut matches queued angle and range');
    }
    for(const f of fx)if(f.style==='b149Hit'&&f.owner===a.id&&f.life>0)hits.add(f.stage);
    const row=snap(a,frames,view,[4,13,22,32,47,54].includes(i));row.stage=warn?.art.stage??null;row.hit=hit?.stage??null;
   }
   if(current){
    assert([...stages].join(',')===(interrupt?'0,1':'0,1,2'),'Nox warning stages');
    assert([...hits].join(',')===(interrupt?'0':'0,1,2'),'Nox committed contacts');
   }
   cases['nox-q-'+(interrupt?'interrupt':'chain')]=frames;
  }
  for(let s=0;s<3;s++)for(let e=0;e<3;e++){
   const [a,b,c]=reset('astraea',[s,e]),frames=[],z=b75bState(a);
   const p={x:a.x+side*85,y:722},q={x:a.x-side*115,y:722};
   const back=add(b.team,q.x),view=(s+e)%2?b:a;
   place(b,p.x);place(c,p.x+side*15);
   const friendly=c.hp;
   for(const point of [p,q]){
    a.qaCastPoint=point;cast(a,0,Math.atan2(point.y-(a.y-28),point.x-a.x));
    a.qaCastPoint=null;recover(a);a.cool[0]=0;
   }
   assert(z.stars.length===(s===2?1:2),'SHIFT variant anchor count');
   const original=z.stars.at(-1),savedUntil=original.until;
   const before=[b.hp,back.hp];cast(a,1);
   for(let i=0;i<64;i++){
    tickAt(a,angle(-1.35));const row=snap(a,frames,view,[2,13,28,34,50].includes(i)&&s===0);
    row.kept=z.stars.length;row.backHp=back.hp;row.hold=!!cue(a,'b307StarHold');
   }
   assert(c.hp===friendly,'collapse does not affect ally');
   if(current&&s!==2&&e===2){
    assert(z.stars[0]===original&&original.until===savedUntil,'retain newest anchor and expiry');
    assert(b.hp<before[0]&&back.hp===before[1],'sole charge at oldest anchor');
    recover(a);a.cool[0]=0;
    a.qaCastPoint=p;cast(a,0);a.qaCastPoint=null;recover(a);
    assert(z.stars[0]===original&&z.stars.length===2,'can add new anchor after selective collapse');
    a.ult=100;a.ultLock=0;cast(a,2);
    assert(z.jobs.some(p=>p.kind==='b79bStarLink'&&p.from===original),'retained anchor participates in Q');
    for(let i=0;i<73;i++){
     tickAt(a,angle(-1.35,-side));snap(a,frames,view,[2,18,29,42,59].includes(i));
    }
    assert(frames.some(r=>r.star&&Math.hypot(r.star.x,r.star.y)>3),'free hand follows live Q');

   }else if(current){
    assert(z.stars.length===0,'ordinary/single collapse consumes all');
    assert(back.hp<before[1],'newest anchor still detonates when consumed');
   }
   cases['astraea-'+s+e]=frames;
  }
  for(const kind of ['hit','covered','interrupt','open']){
   const [a,b,c]=reset('tessen',[0,2]),frames=[],z=b75bState(a);
   const back=add(b.team,a.x-side*76);place(c,a.x+side*65);
   a.mobCD=5;z.open=kind==='open';
   if(kind==='covered')walls=[{x:a.x+side*36-4,y:662,w:8,h:90,hp:300,team:b.team,id:79}];
   cast(a,1);
   assert(a.auxArmorT>0!==z.open,'folded guard');
   if(current&&kind!=='open')assert(b.hp===2000,'folded commitment has a readable windup');
   for(let i=0;i<47;i++){
    if(i===10&&kind==='interrupt')a.knock=.23;
    tickAt(a,angle(0,-side));
    const row=snap(a,frames,kind==='covered'?b:a,[2,11,19,25,39].includes(i));row.mob=a.mobCD;
   }
   if(current){
    assert(back.hp===2000,'rear target outside committed E');
    assert((b.hp<2000)===(kind==='hit'||kind==='open'),'Tessen real contact '+kind);
    assert((a.mobCD<3)===(kind==='hit'),'only folded valid contact refunds retreat');
   }
   cases['tessen-'+kind]=frames;
  }
  {
   const [a,b]=reset('intercept'),frames=[];
   place(b,a.x+side*440);a.ammo=1;
   const pitch=angle(-1.42),shotsBefore=b111Ammo(a),after=[];
   reload(a);assert(a.reload>0,'reload starts');
   let spent=0,last=a.ammo;
   for(let i=0;i<340;i++){
    const aimed=i<120?pitch:i<180?angle(-1.56):angle(-1.38,-side);
    tickAt(a,aimed,i<244?side:-side,true);
    if(!a.reload&&a.ammo<last)spent+=last-a.ammo;
    if(!a.reload)after.push(frames.length);
    const row=snap(a,frames,a,[0,18,70,120,149,151,165,181,205,250,308].includes(i));
    if(!a.reload)assert(row.grip.every(g=>g===null||g<.26),'moving shots preserve carbine sockets');
    last=a.ammo;
   }
   assert(after.length>10&&spent>=2&&shotsBefore>2,'reload returns to repeated firing in motion');
   cases['intercept-reload']=frames;
  }
  {
   const [a,b,c]=reset('bloom'),frames=[];
   place(b,a.x+side*500);place(c,a.x+side*68);c.dummy=false;c.hp=maxHP(c)*.5;
   for(let i=0;i<105;i++){
    if(i===35){a.qaCastPoint={x:c.x,y:c.y-28};cast(a,1);a.qaCastPoint=null;}
    tickAt(a,angle(),-side);
    snap(a,frames,a,[1,30,35,46,65,82,100].includes(i));
   }
   assert(a.vx*side<0&&frames.some(r=>r.retreat>.5&&r.castTime>0),'Bloom casts while retreating');
   cases['bloom-mobile']=frames;
  }
  }
  if(focus!=='stance'){
   {
    const [a,foe,urgent]=reset('escrow'),frames=[];
    place(urgent,a.x+side*52);
    const selected=add(a.team,a.x+side*108);
    selected.hp=maxHP(selected);
    b66nContract(a,urgent);hit(foe,urgent,38);tickAt(a,angle());
    b66nContract(a,selected);hit(foe,selected,38);
    const before=[b66nDebtTotal(urgent),b66nDebtTotal(selected)],p={x:selected.x,y:selected.y-28};
    assert(before.every(n=>n>0),'competing contracted allies');
    a.qaCastPoint=p;cast(a,1);a.qaCastPoint=null;
    for(let i=0;i<55;i++){
     tickAt(a,angle());const row=snap(a,frames,a,[0,5,16,28,43].includes(i));
     row.debt=[b66nDebtTotal(urgent),b66nDebtTotal(selected)];
    }
    if(current)assert(b66nDebtTotal(urgent)===before[0]&&b66nDebtTotal(selected)<before[1],'explicit target wins over automatic triage');
    cases['escrow-patient']=frames;
   }
   for(const screened of [false,true]){
    const [a,b]=reset('limen'),frames=[];
    a.qaCastPoint={x:a.x+side*66,y:660};cast(a,0);a.qaCastPoint=null;recover(a);
    assert(a.nPlatforms?.length===1,'projected live platform');
    const p={x:a.x+side*167,y:670};place(b,p.x,p.y+28);
    if(screened)walls=[{x:a.x+side*145-3,y:650,w:6,h:24,hp:300,team:b.team,id:80}];
    a.qaCastPoint=p;cast(a,1);a.qaCastPoint=null;
    for(let i=0;i<58;i++){
     tickAt(a,angle());const row=snap(a,frames,screened?b:a,[0,4,12,23,38].includes(i));
     row.linked=!!cue(a,'b293DeckPulse')?.art?.linked;
     row.relay=!!cue(a,'b307DeckRoute');
    }
    assert(b.hp<2000,'local pulse goes off in both cases');
    if(current)assert(frames[0].linked===!screened&&frames[0].relay===!screened,'same screened path controls linked damage and trace');
    cases['limen-'+(screened?'screened':'relay')]=frames;
   }
   {
    const [a,e]=reset('baryon'),frames=[];
    const target=make(a.hero,e.team,e.x);place(e,a.x+side*600);actors.push(target);
    place(target,a.x+side*95);
    Object.assign(target,{dummy:true,hp:2000,protect:0});
    const z=b132State(a),shield=b132State(target);
    Object.assign(z,{n:2,shieldUntil:elapsed+5,absorbed:24});
    Object.assign(shield,{shield:500,shieldUntil:elapsed+5});
    cast(a,0);
    for(let i=0;i<111;i++){
     tickAt(a,angle());const row=snap(a,frames,i<55?e:a,[0,8,18,32].includes(i));row.pressure=z.absorbed;
    }
    assert(target.hp===2000&&shield.shield<500,'first ram hits an intact barrier');
    if(current)assert(z.absorbed===24,'fully blocked ram preserves energy');
    shield.shield=0;a.cool[0]=0;place(target,a.x+side*95);cast(a,0);
    for(let i=0;i<45;i++){
     tickAt(a,angle());const row=snap(a,frames,a,[0,7,19,30].includes(i));row.pressure=z.absorbed;row.target=target.hp;row.spend=!!cue(a,'b307BaryonRamSpend');
    }
    if(current)assert(z.absorbed===0&&target.hp<2000&&frames.some(r=>r.spend),'valid ram consumes energy and shows spend');
    cases['baryon-pressure']=frames;
   }
  }
  // A fully absorbed rail contact must not consume the ascended echo.
  if(focus!=='support'){
   const [a,b]=reset('parallax'),frames=[];
   a.transcend=true;place(b,a.x+side*180);
   cast(a,2);
   const shot=shots.at(-1);
   assert(shot?.b66h2RailAsc,'ascended rail projectile');
   const count=()=>heroFields.filter(f=>f.type==='b66h2Cluster'&&f.owner===a).length;
   const before=count();
   b66h2RailContact(shot,b,false);
   if(current)assert(!shot.b66h2Echo&&count()===before&&!shot.b305RailHit,'absorbed contact preserves echo');
   b66h2RailContact(shot,b,true);
   assert(shot.b66h2Echo&&shot.b305RailHit&&count()===before+1,'valid damage releases echo');
   b66h2RailContact(shot,b,true);
   assert(count()===before+1,'echo is once per projectile');
   snap(a,frames,a,true);cases['parallax-echo-gate']=frames;
  }
  // Exercise the real projectile collision loop, not just the contact callback.
  if(focus!=='support'){
   for(const covered of [false,true]){
    const [a,b]=reset('parallax'),frames=[];
    place(b,a.x+side*230);
    const shielded=make(65,b.team,a.x+side*105);
    actors.push(shielded);place(shielded,a.x+side*105);
    Object.assign(shielded,{dummy:true,hp:2000,protect:0});
    const shield=b132State(shielded);
    Object.assign(shield,{shield:500,shieldUntil:elapsed+5});
    if(covered)walls=[{x:a.x+side*74-4,y:645,w:8,h:105,hp:500,team:b.team,id:81}];
    cast(a,2);
    const shot=shots.at(-1);
    assert(shot?.b66h2RailAsc,'live rail projectile');
    const echoes=()=>heroFields.filter(f=>f.owner===a&&f.type==='b66h2Cluster');
    const initial=echoes().length;
    let absorbed=false,landed=false;
    for(let i=0;i<24;i++){
     simulateShots(STEP);
     if(shot.seen.has(shielded.id)&&!absorbed){
      absorbed=true;
      assert(shield.shield<500&&shielded.hp===2000,'rail meets real absorbing shield');
      if(current)assert(!shot.b66h2Echo&&!shot.b305RailHit&&echoes().length===initial,'no echo at shield contact');
     }
     if(shot.seen.has(b.id)&&!landed){
      landed=true;
      assert(b.hp<2000,'rail damages second target');
      if(current)assert(shot.b66h2Echo&&shot.b305RailHit&&echoes().length===initial+1,'one echo at first HP contact');
     }
     const row=snap(a,frames,covered?b:a,[0,2,4,7,11].includes(i));
     row.shield=shield.shield;row.absorbed=absorbed;row.landed=landed;
     row.echo=echoes().length-initial;
    }
    if(covered){
     assert(walls[0].hp<500&&!absorbed&&!landed&&b.hp===2000,'solid cover stops rail before actors');
     if(current)assert(echoes().length===initial,'wall does not seed echo');
    }else{
     assert(absorbed&&landed,'rail crosses shielded and unshielded actors in order');
     if(current)assert(echoes().length===initial+1,'echo remains single across projectile lifetime');
    }
    cases['parallax-live-'+(covered?'cover':'shield')]=frames;
   }
  }
  // A real SHIFT hit followed by a second shot from a new firing perch.
  if(current&&focus!=='support'){
   for(const kind of ['same','cross','different']){
    const [a,b]=reset('parallax'),frames=[];
    place(b,a.x+side*240);
    const start=a.x;
    cast(a,0);
    for(let i=0;i<12;i++)simulateShots(STEP);
    const token=a.b56Window?.gunToken;
    assert(b.hp<2000&&token?.hit&&token.parallax?.target===b,'observation records real target and shot axis');
    for(let i=0;i<45;i++)tickAt(a,angle());
    assert(b56Ready(a,0),'second shot is available inside the real recast window');
    if(kind!=='same')place(a,start,645);
    let target=b;
    if(kind==='different'){
     place(b,start-side*300);
     target=add(b.team,start+side*240);
    }
    const before=target.hp,charge=tenthCharge(a),ammo=a.ammo;
    assert(charge<3,'cross-shot fixture leaves charge capacity');
    cast(a,0,Math.atan2(target.y-a.y,target.x-a.x));
    const shot=shots.at(-1);
    assert(shot?.b307Parallax&&a.ammo===ammo-1,'recast carries observation and spends one round');
    const rail=cue(a,'b73Rail'),actualAngle=Math.atan2(shot.vy,shot.vx);
    const wrap=d=>Math.atan2(Math.sin(d),Math.cos(d));
    assert(rail&&!cue(a,'b291LensLaunch')&&Math.hypot(rail.x-shot.launchX,rail.y-shot.launchY)<.001&&Math.abs(wrap(rail.angle-actualAngle))<.001,'recast single launch art at actual muzzle and shot axis');
    for(let i=0;i<20;i++){
     simulateShots(STEP);
     const crossCue=cue(a,'b307ParallaxCross');
     const row=snap(a,frames,a,[0,3,6,10].includes(i));row.charge=tenthCharge(a);row.cross=!!crossCue;
     if(crossCue){
      const signed=wrap(actualAngle-shot.b307Parallax.angle);
      assert(Number.isFinite(crossCue.art?.signedTurn)&&Math.abs(wrap(crossCue.art.signedTurn-signed))<.001&&Math.abs(crossCue.art.delta-Math.abs(signed))<.001&&Math.abs(wrap(crossCue.angle-actualAngle))<.001,'cross cue carries signed actual observation axis');
      row.crossTurn=crossCue.art.signedTurn;
     }
    }
    assert(target.hp<before,'second shot deals real HP damage '+kind);
    assert(tenthCharge(a)===charge+(kind==='cross'?1:0),'only new angle on same target grants charge '+kind);
    assert(frames.some(r=>r.cross)===(kind==='cross'),'cross effect follows valid reward '+kind);
    // Continue through actual ticks: simulateShots alone does not advance the pose clock.
    const launchAt=elapsed;
    let recovery=false;
    for(let i=0;i<24;i++){
     tickAt(a,actualAngle);
     const row=snap(a,frames,a,[4,8,12,18,23].includes(i));
     const p=b66RangedPose(a,weaponPose(a,false)),recoil=p.b307LensRecoil;
     row.lensRecoil=recoil?.kind??null;row.lensRecoilWeight=recoil?.e??0;
     if(recoil){
      assert(!low&&recoil.kind==='second'&&recoil.e>0&&recoil.e<=1&&elapsed-launchAt>.075&&elapsed-launchAt<.28,'second-shot recovery follows launch clock');
      recovery=true;
     }
    }
    assert(low?!recovery:recovery,'second-shot recovery respects motion setting');
    cases['parallax-cross-'+kind]=frames;
   }
  }
  // Continuous lens rifle motion: real reload, ordinary fire, jump and landing.
  if(current&&focus!=='support'){
   const [a,b,c]=reset('parallax'),frames=[];
   place(a,W*.5);place(b,a.x+side*480);place(c,a.x-side*200);
   a.ammo=1;
   reload(a);assert(a.reload>0,'lens rifle reload starts');
   let rounds=0,air=false,landed=false,ready=false,last=a.ammo,jumped=false;
   let lastLaunch=null;
   for(let i=0;i<360;i++){
    // Avoid flipping exactly through the vertical singularity in one tick:
    // sweep up and down, then cross to the other side after landing.
    const dir=i<160?angle(-1.32*Math.sin(i*Math.PI/160)):angle(.95*Math.sin((i-160)*Math.PI/200),-side);
    aimAt(a,dir);firing=true;
    if(ready&&!jumped&&a.ground){edges.add('space');jumped=true;}
    const wasReloading=a.reload>0;
    tick(STEP);
    // Reload completion and the next basic shot may share the same tick.
    // Count real launch records, not a net ammo decrease across that tick.
    const launch=B437QA_FLASH.get(a)?.[0];
    const fired=launch?.b307LensRecoil==='basic'&&launch.at===elapsed&&launch!==lastLaunch;
    if(fired){
     const available=wasReloading&&!a.reload?b111Ammo(a):last;
     assert(a.ammo===available-1,'lens rifle basic consumes one round '+i);
     rounds++;lastLaunch=launch;
    }
    if(!a.reload)ready=true;
    if(!a.ground)air=true;
    if(air&&a.ground)landed=true;
    const row=snap(a,frames,a,i%20===0||(!a.ground&&frames.at(-1)?.ground)|| (a.ground&&frames.at(-1)?.ground===false));
    row.ground=a.ground;row.y=a.y;row.knock=a.knock;row.fired=!!fired;
    row.axis=[rig.ux,rig.uy];row.recoil=rig.b307LensRecoil?.kind??null;
    row.aim=dir;row.face=a.face;row.flash=a.flash;row.low=low;
    const arms=armPresentation(a,rig),yaw=rig.b437r?.yaw??rig.flip??a.face;
    const shoulders=[{x:rig.body.lean+yaw*1.5,y:rig.body.sh},{x:arms.ax,y:arms.ay}];
    const painted=B169_WRISTS.get(a)||[];
    row.shoulders=shoulders;row.hands=[arms.rear,arms.front].map(h=>({x:h.x,y:h.y}));
    row.free=!!arms.free;
    row.elbows=[arms.rear,arms.front].map((hand,j)=>{
     const joint=painted.find(p=>p.support===(j===1)&&Math.hypot(p.x-hand.x,p.y-hand.y)<.01);
     if(!joint)return null;
     const sh=shoulders[j];
     return {x:joint.ex,y:joint.ey,upper:Math.hypot(joint.ex-sh.x,joint.ey-sh.y),lower:Math.hypot(joint.ex-hand.x,joint.ey-hand.y)};
    });
    assert([...row.wrist,...row.support,...row.axis].every(Number.isFinite),'finite lens rifle rig '+i);
    assert(row.elbows.every(e=>!e||[e.x,e.y,e.upper,e.lower].every(Number.isFinite)),'finite painted lens rifle elbows '+i);
    if(!a.reload&&!arms.free&&a.knock<=0)assert(row.grip.every(g=>g===null||g<.26),'lens rifle seated grip '+i);
    last=a.ammo;
   }
   assert(ready&&rounds>=2&&jumped&&air&&landed,'lens rifle completes reload, repeat fire, jump and landing '+JSON.stringify({rounds,ready,jumped,air,landed}));
   cases['parallax-sustained-reload-air']=frames;
  }
  // E variants preserve the damage model and expose separate launch/contact art.
  if(current&&focus!=='support'){
   for(const [v,variant] of [[0,'range'],[1,'heavy'],[2,'stride']]){
    for(const distance of [240,600]){
     const [a,b,c]=reset('parallax',[0,v]),frames=[];
     // PREPARE starts at x=465; a leftward 600px target would be outside the map.
     // Keep identical in-world firing distances and avoid the map boundary on both sides.
     place(a,W*.5);place(b,a.x+side*distance);place(c,a.x-side*82);
     assert([a,b,c].every(p=>p.x>60&&p.x<W-60),'E fixture actors inside arena');
     tenthGain(a);tenthGain(a);
     cast(a,1);
     const shot=shots.at(-1),expected=(v===2?24:v===1?28:22)+2*(v===2?5:7);
     assert(shot?.b307ParallaxE===variant&&shot.n===expected&&tenthCharge(a)===0,'E variant preserves damage and charge '+variant);
     assert(cue(a,'b307ParallaxELaunch')?.art.variant===variant,'E launch variant '+variant);
     assert(!!cue(a,'b307ParallaxStride')===(v===2),'only stride grants movement cue');
     assert(!!shot.b66h1Range===(v!==2),'only long-range variants receive distance bonus');
     assert(v===2?a.auxSpeedT>0&&Math.abs(a.auxSpeedValue-.15)<.001:!(a.auxSpeedT>0),'only stride grants actual movement buff');
     let contact=false,rangeBonus=null;
     for(let i=0;i<Math.ceil(.55/STEP)+1;i++){
      simulateShots(STEP);
      const hit=cue(a,'b307ParallaxEHit'),landed=shot.seen.has(b.id)&&b.hp<2000;
      if(landed&&!contact){
       assert(hit?.art.variant===variant,'E target contact art '+variant);
       rangeBonus=!!hit.art.range;contact=true;
      }
      const row=snap(a,frames,a,[0,3,8,14,20].includes(i)||(landed&&!frames.some(r=>r.contact)));
      row.variant=variant;row.distance=distance;row.contact=contact;row.rangeBonus=rangeBonus;
      if(contact)break;
     }
     assert(contact,'E projectile contact '+variant+'/'+distance+'/'+side+' '+JSON.stringify({x:shot.x,y:shot.y,targetX:b.x,targetY:b.y,hp:b.hp,seen:shot.seen.has(b.id)}));
     assert(rangeBonus===(v!==2&&distance===600),'E contact distance bonus '+variant+'/'+distance);
     cases['parallax-e-'+variant+(distance===240?'-near':'')]=frames;
    }
   }
   // A confirmed observation survives stride E only; the original deadline stays fixed.
   // Movement is driven through the player tick, rather than teleporting the shooter.
   for(const [v,variant] of [[0,'range'],[1,'heavy'],[2,'stride']]){
    const [a,b,c]=reset('parallax',[0,v]),frames=[];
    place(a,W*.5);place(b,a.x+side*300);place(c,a.x-side*82);
    cast(a,0);
    for(let i=0;i<12;i++)simulateShots(STEP);
    const w=a.b56Window;
    assert(w?.gunToken?.parallax?.target===b,'variant combo confirmed observation '+variant);
    const deadline=w.until;
    for(let i=0;i<45;i++)tickAt(a,angle());
    assert(b56Ready(a,0),'variant combo initial recast ready '+variant);
    cast(a,1);
    assert(v===2?a.b56Window===w&&w.until===deadline:a.b56Window===null,'only stride retains original observation '+variant);
    const start=a.x;
    for(let i=0;i<25;i++){
     tickAt(a,angle(),-side);
     const row=snap(a,frames,a,[0,8,16,24].includes(i));row.window=!!a.b56Window;row.speed=a.auxSpeedT;
    }
    assert((a.x-start)*-side>20,'real retreat movement '+variant);
    if(v===2){
     assert(a.b56Window===w&&w.until===deadline&&a.auxSpeedT>0,'stride retreat retains observation without refresh');
     for(let i=0;i<18;i++)tickAt(a,angle());
     assert(b56Ready(a,0),'stride recast survives retreat');
     const ammo=a.ammo;
     cast(a,0,Math.atan2(b.y-a.y,b.x-a.x));
     assert(a.ammo===ammo-1&&shots.at(-1)?.b307Parallax?.target===b,'stride recast consumes round and retains observed target');
     assert(!a.b56Window,'recast consumed once');
    }
    cases['parallax-e-combo-'+variant]=frames;
   }
   // Player input edges and real physics: preserve the observation through vertical reposition.
   for(const kind of ['jump','drop']){
    const [a,b,c]=reset('parallax',[0,2]),frames=[];
    const x=W*.5,y=kind==='drop'?610:750;
    place(a,x,y);place(b,x+side*300,y);place(c,x-side*220);
    if(kind==='drop'){
     platforms.push({x:x-95,y,w:190},{x:b.x-75,y,w:150});
     a.ground=b.ground=true;
    }
    const input=(...commands)=>{
     clearInput();mouse.active=true;
     mouse.x=(b.x-camX)*scale;mouse.y=(b.y-29-camY)*scale;
     for(const key of commands)edges.add(key);
     tick(STEP);
    };
    input('shift');
    for(let i=0;i<45;i++)input();
    const w=a.b56Window,p=w?.gunToken?.parallax;
    assert(b.hp<2000&&p?.target===b&&b56Ready(a,0),'vertical input confirms observation '+kind);
    const deadline=w.until;
    input('e');
    assert(a.b56Window===w&&w.until===deadline&&a.auxSpeedT>0,'vertical stride preserves original window '+kind);
    assert(currentStatus(a).some(s=>s.startsWith('이동 측거 · 관측 ')),'stride observation HUD '+kind);
    for(let i=0;i<30;i++)input();
    const startY=a.y;
    input(kind==='jump'?'space':'s');
    let fired=null,charge=null,before=null;
    for(let i=0;i<45&&elapsed<deadline-STEP;i++){
     const dir=Math.atan2(b.y-29-(a.y+bodyPose(a).sh),b.x-a.x);
     const launch=projectileStart(a,dir);
     const moved=(a.y-startY)*(kind==='jump'?-1:1);
     if(moved>45&&!launch.blocked&&b56Ready(a,0)&&b307ParallaxAngle(p,launch.m.x,launch.m.y,launch.angle)){
      charge=tenthCharge(a);before=b.hp;const ammo=a.ammo;
      input('shift');
      fired=shots.find(s=>s.a===a&&s.b307Parallax?.target===b);
      assert(fired&&a.ammo===ammo-1&&!a.b56Window,'vertical recast spends one round and window '+kind);
      snap(a,frames,a,true);break;
     }
     input();const row=snap(a,frames,a,[0,5,10,15,20].includes(i));row.y=a.y;row.window=a.b56Window===w;
     assert(a.b56Window===w&&w.until===deadline,'vertical movement does not refresh window '+kind);
    }
    assert(fired,'vertical reposition yields legal cross shot '+kind);
    let cross=null;
    for(let i=0;i<25;i++){
     input();const row=snap(a,frames,a,[0,3,6,10].includes(i));row.y=a.y;
     const c=cue(a,'b307ParallaxCross');row.cross=!!c;cross=cross||c;
    }
    // The lens recast does not pierce: simulateShots removes it on the first actor
    // contact without adding that actor to seen. Prove the contact by the consumed
    // projectile, the cross cue on the original target's hitbox and its HP loss.
    const onTarget=!!cross&&Math.abs(cross.x-b.x)<=16&&cross.y>=b.y-60&&cross.y<=b.y+3;
    assert(!shots.includes(fired)&&onTarget&&b.hp<before&&tenthCharge(a)===charge+1,'vertical recast hits original target and earns exactly one charge '+kind+' '+JSON.stringify({consumed:!shots.includes(fired),cross:cross&&[cross.x,cross.y],target:[b.x,b.y],hp:b.hp,before}));
    cases['parallax-stride-input-'+kind]=frames;
   }
   // Exercise variant-specific bot decisions through the real cast entry point.
   for(const [v,kind,distance,charge,lowHP,expected] of [
    [0,'range-hold',300,1,false,false],
    [0,'range-fire',650,1,false,true],
    [0,'range-cap',300,3,false,true],
    [1,'heavy-fire',300,1,false,true],
    [2,'stride-hold',240,0,false,false],
    [2,'stride-escape',240,0,true,true]
   ]){
    const [a,b,c]=reset('parallax',[0,v]),frames=[];
    place(a,W*.5);place(b,a.x+side*distance);place(c,a.x-side*82);
    a.ult=0;a.cool[0]=10;a.mobCD=10;a.autoTargetId=b.id;
    if(lowHP)a.hp=maxHP(a)*.60;
    for(let j=0;j<charge;j++)tenthGain(a);
    a.angle=angle();syncFacing(a);
    assert(b307ParallaxEPolicy(a,b,distance)===expected,'E bot decision '+kind);
    const used=b63Bot(a,b,distance);
    assert(used===expected,'E bot actual cast '+kind);
    if(expected){
     const shot=shots.at(-1);
     assert(shot?.b307ParallaxE===(v===0?'range':v===1?'heavy':'stride')&&a.cool[1]>0,'E bot cast variant '+kind);
     assert(tenthCharge(a)===0,'E bot charge spent '+kind);
     if(v===2)assert(a.auxSpeedT>0,'E bot escape actually grants speed');
    }else assert(!shots.length&&tenthCharge(a)===charge,'E bot holds resource '+kind);
    snap(a,frames,a,true);cases['parallax-e-bot-'+kind]=frames;
   }
   // Request a hop through the bot policy, then use normal physics rather than moving the fixture.
   const [a,b]=reset('parallax'),frames=[];
   place(b,a.x+side*300);cast(a,0);
   for(let i=0;i<15;i++)simulateShots(STEP);
   for(let i=0;i<35;i++)tickAt(a,angle());
   const w=a.b56Window,p=w?.gunToken?.parallax;
   assert(p?.target===b&&b56Ready(a,0),'bot observation ready');
   a.brain.plan={x:a.x,land:a.x,kind:'walk'};
   a.angle=angle();syncFacing(a);
   assert(b307ParallaxBot(a,b,300,false,w)&&w.b307Hop&&a.brain.plan.kind==='jump','bot requests legal hop rather than immediate recast');
   const startY=a.y,before=b.hp,charge=tenthCharge(a);
   for(let i=0;i<45&&a.b56Window;i++){
    physics(a,STEP,0,i===0,false);elapsed+=STEP;
    a.angle=Math.atan2(b.y-29-(a.y+bodyPose(a).sh),b.x-a.x);syncFacing(a);a.autoTargetId=b.id;
    if(b56Ready(a,0))b307ParallaxBot(a,b,Math.hypot(a.x-b.x,a.y-b.y),false,w);
    snap(a,frames,a,[0,5,10,15].includes(i));
   }
   assert(a.y<startY-30&&!a.b56Window,'bot policy completes reposition and recast');
   for(let i=0;i<25;i++)simulateShots(STEP);
   assert(b.hp<before&&tenthCharge(a)===charge+1,'bot earns crossing charge through real shot');
   snap(a,frames,a,true);cases['parallax-bot-hop']=frames;
   // Run the entire decision, ordinary fire, navigation and physics loop with one round left.
   {
    const [botActor,target]=reset('parallax'),live=[];
    place(target,botActor.x+side*300);cast(botActor,0);
    for(let i=0;i<15;i++)simulateShots(STEP);
    for(let i=0;i<35;i++)tickAt(botActor,angle());
    const window=botActor.b56Window;
    assert(window?.gunToken?.parallax?.target===target&&b56Ready(botActor,0),'live bot has observed target');
    botActor.isPlayer=false;target.isPlayer=true;target.dummy=false;me=target;
    target.hp=maxHP(target);botActor.ammo=1;botActor.shot=0;botActor.ult=0;
    botActor.cool[1]=10;botActor.botTimer=0;clearInput();
    const groundY=botActor.y,initial=target.hp;
    let fired=false,cross=false,spent=false;
    for(let i=0;i<100;i++){
     tick(STEP);
     const projectile=shots.find(s=>s.a===botActor&&s.b307Parallax);
     fired=fired||!!projectile;cross=cross||!!cue(botActor,'b307ParallaxCross');
     if(window.b307Hop&&botActor.b56Window===window&&botActor.ammo===0)spent=true;
     const row=snap(botActor,live,target,[0,8,16,24,32,48].includes(i));
     row.y=botActor.y;row.hop=!!window.b307Hop;row.cross=cross;row.recast=fired;
     if(cross)break;
    }
    assert(!spent,'live bot must not spend the reserved round on a basic shot');
    assert(window.b307Hop&&live.some(r=>r.y<groundY-30),'live bot executes its hop through navigation');
    assert(fired&&cross&&target.hp<initial,'live bot recast reaches observed target from a new angle');
    cases['parallax-full-bot-last-round']=live;
   }
  }
  return cases;
 }finally{b170BeginArms=begin;}
}"""


def parallax_track(frames):
    """Measure painted joints separately from intentionally commanded direction changes."""
    def phase(row):
        if row['knock'] > 0:
            return 'hit'
        if row['reload'] > 0:
            return 'reload'
        if row.get('flash', 0) > 0:
            return 'shot'
        return 'ground' if row['ground'] else 'air'

    def angular(a, b):
        return abs(math.degrees(math.atan2(math.sin(a-b), math.cos(a-b))))

    def point_delta(a, b):
        return math.hypot(a['x']-b['x'], a['y']-b['y'])

    result = {'frames': len(frames), 'launches': 0, 'missing': [0, 0],
              'minimum_segment': None, 'maximum_segment': None, 'peaks': {}}
    def record_peak(key, value, i, arm=None):
        old = result['peaks'].get(key)
        if old is None or value > old['value']:
            result['peaks'][key] = {'value': round(value, 4), 'frame': i, 'arm': arm}

    for i, row in enumerate(frames):
        result['launches'] += int(row.get('fired', False))
        for arm, e in enumerate(row['elbows']):
            if e is None:
                result['missing'][arm] += 1
                continue
            for name in ('upper', 'lower'):
                value = e[name]
                sample = {'value': round(value, 4), 'frame': i, 'arm': arm,
                          'segment': name, 'phase': phase(row)}
                if result['minimum_segment'] is None or value < result['minimum_segment']['value']:
                    result['minimum_segment'] = sample
                if result['maximum_segment'] is None or value > result['maximum_segment']['value']:
                    result['maximum_segment'] = sample
        if not i:
            continue
        prev = frames[i-1]
        commanded = angular(row['aim'], prev['aim'])
        axis = angular(math.atan2(row['axis'][1], row['axis'][0]),
                       math.atan2(prev['axis'][1], prev['axis'][0]))
        event = ('command-turn' if commanded > 30 else
                 'landing' if row['ground'] and not prev['ground'] else
                 'takeoff' if not row['ground'] and prev['ground'] else
                 phase(prev)+'-to-'+phase(row))
        record_peak(event+'/axis_deg', axis, i)
        for arm, (old, new) in enumerate(zip(prev['elbows'], row['elbows'])):
            if old is None or new is None:
                continue
            record_peak(event+'/elbow_px', point_delta(old, new), i, arm)
            record_peak(event+'/hand_px', point_delta(prev['hands'][arm], row['hands'][arm]), i, arm)
            record_peak(event+'/segment_px', max(abs(new[n]-old[n]) for n in ('upper', 'lower')), i, arm)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--width', type=int)
    parser.add_argument('--side', type=int, choices=(-1, 1))
    parser.add_argument('--baseline', action='store_true')
    parser.add_argument('--focus', choices=('stance', 'support'))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright, playwright.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        for viewport in VIEWPORTS:
            if args.width and args.width != viewport[0]:
                continue
            for side in (args.side,) if args.side else (1, -1):
                cases = capture(browser, args.root, viewport, side, not args.baseline, args.focus, probe=PROBE)
                key = f'{viewport[0]}-{side:+d}'
                track = cases.get('parallax-sustained-reload-air')
                if track:
                    report = parallax_track(track)
                    (args.out / f'{key}-parallax-track.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
                    print('PARALLAX_TRACK', key, json.dumps(report, separators=(',', ':')), flush=True)
                for name, frames in cases.items():
                    images = [row.pop('image') for row in frames if 'image' in row]
                    if images:
                        sheet(args.out / f'{key}-{name}.png', images)
                (args.out / f'{key}.json').write_text(json.dumps(cases), encoding='utf-8')
                print(key, len(cases), sum(map(len, cases.values())), 'painted frames', flush=True)


if __name__ == '__main__':
    main()

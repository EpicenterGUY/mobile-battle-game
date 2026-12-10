// Run: node breach/tests/b307-morrow-rescue.cjs [--report]
// B307 Morrow rescue rework gate. Stage 1 reproduces line-of-sight and Q target defects.
const {runEngine}=require('./engine-harness.cjs');
const REPORT=process.argv.includes('--report');
const mock="\nconst noop=()=>{}, nodes=new Map(), grad={addColorStop:noop};\nconst cvStub=new Proxy({measureText:t=>({width:String(t).length*7}),createLinearGradient:()=>grad,createRadialGradient:()=>grad,createPattern:()=>null},{get:(o,k)=>k in o?o[k]:noop,set:(o,k,v)=>{o[k]=v;return true;}});\nfunction elem(id=''){return {id,style:{setProperty:noop,removeProperty:noop,getPropertyValue:()=>''},classList:{add:noop,remove:noop,toggle:noop,contains:()=>false},dataset:{},hidden:true,value:id==='arena'?'yard':id==='gear'?'sensor':'',width:960,height:411,innerHTML:'',textContent:'',addEventListener:noop,removeEventListener:noop,setAttribute:noop,removeAttribute:noop,appendChild:noop,querySelector:()=>elem(),querySelectorAll:()=>[],closest:()=>elem(),getContext:()=>cvStub,getBoundingClientRect:()=>({left:0,top:0,width:960,height:411}),focus:noop};}\nconst document={getElementById:id=>{if(!nodes.has(id))nodes.set(id,elem(id));return nodes.get(id)},querySelector:()=>elem(),querySelectorAll:()=>[],createElement:()=>elem(),addEventListener:noop,documentElement:elem(),body:elem(),hidden:false};\nconst localStorage={getItem:()=>null,setItem:noop},innerWidth=960,innerHeight=411,devicePixelRatio=2,window={},navigator={},location={protocol:'https:',hostname:'localhost'},addEventListener=noop,requestAnimationFrame=noop,matchMedia=()=>({matches:false,addEventListener:noop});\nlet B45_AUTO=true;\n";
const body=String.raw`
soundEnabled=false;deckMode='practice';selected=52;start();
const report={};let checks=0;const ok=(v,m)=>{if(!v)throw Error(m);checks++;};
function setup(face,x=2400){elapsed=50;resetTactics();walls=[];platforms=[{x:0,y:750,w:W}];shots=[];fx=[];heroFields.length=0;uid=0;me=make(52,0,x,true);const a=me;actors=[a];resetIdentity(a);a.protect=0;a.ground=true;a.y=a.py=750;a.vx=a.vy=0;a.face=a.moveFace=face;a.angle=face>0?0:Math.PI;a.ult=100;a.cool=[0,0,0,0,0];return a;}
function unit(a,dx,team,ratio=1,hero=3){const b=make(hero,team,a.x+dx);resetIdentity(b);b.y=b.py=750;b.protect=0;b.dummy=true;b.ground=true;b.vx=b.vy=0;b.hp=maxHP(b)*ratio;actors.push(b);return b;}
function wall(x){const w={id:walls.length+1,x,y:645,w:18,h:105,hp:999,max:999};walls.push(w);return w;}
// Real engine step (physics, hero ticks, fields, projectiles); dummies stay idle.
function run(t){for(let j=0;j<Math.round(t*120);j++)tick(1/120);}
const cast=(a,k,p)=>{a.qaCastPoint=p;a.cool[k]=0;if(k===2)a.ult=100;const r=skill(a,k);a.qaCastPoint=null;return r;};
// Stage 1 (reproduction). bodyContact() already requires clearLine to the nearest body point or the
// body center, so a full-height wall blocks S1/E/Q healing. Low cover leaves the upper body visible.
report.cover=[];report.qRetarget=[];
for(const face of [-1,1])for(const [label,h] of [['none',0],['low',40],['full',105]]){
 const row={face,cover:label};
 for(const k of [0,1,2]){
  const a=setup(face);if(h)walls.push({id:1,x:a.x+face*80-(face<0?18:0),y:750-h,w:18,h,hp:999,max:999});
  const b=unit(a,face*(k===2?170:150),0,.25);if(k===1)tenthGain(a);const old=b.hp;cast(a,k,{x:a.x+face*55,y:a.y-28});run(.7);
  row['s'+k]=+(b.hp-old).toFixed(2);
 }
 report.cover.push(row);
 if(label==='full')ok(row.s0===0&&row.s1===0&&row.s2===0,'full wall blocks Morrow healing '+face);
 if(label==='none')ok(row.s0>0&&row.s1>0&&row.s2>0,'open control heals '+face);
}
// Q: the most critical ally at cast is pushed out of the zone before the 0.55s follow-up.
for(const face of [-1,1]){
 const a=setup(face),u=unit(a,face*120,0,.2),v=unit(a,face*200,0,.6);const uh=u.hp,vh=v.hp,first={u:0,v:0};cast(a,2,{x:a.x+face*150,y:a.y-28});run(.05);first.u=+(u.hp-uh).toFixed(2);first.v=+(v.hp-vh).toFixed(2);
 const u1=u.hp,v1=v.hp;u.x=a.x+face*420;run(.6);
 report.qRetarget.push({face,firstPulse:first,followCritical:+(u.hp-u1).toFixed(2),followOther:+(v.hp-v1).toFixed(2),
  failCue:fx.some(f=>/Fail|Lost/.test(f.style||f.type||''))});
 // Stage 5 fixed this: no retarget to the other ally, explicit failure cue instead.
 ok(report.qRetarget.at(-1).followOther===0&&report.qRetarget.at(-1).failCue,'Q pushed-out lock fails without retarget '+face);
}
// Stage 2: S1 rescue flare. Direct body contact tags that ally; terrain or full range plants a beacon.
report.s1=[];
for(const team of [0,1])for(const face of [-1,1]){
 const row={team,face};
 const mk=()=>{const a=setup(face);a.team=team;return a;};
 // Direct aim picks the first injured ally on the path even when a more critical ally stands behind it.
 let a=mk(),u=unit(a,face*110,team,.7),w=unit(a,face*200,team,.2),uh=u.hp,wh=w.hp;cast(a,0,{x:a.x+face*240,y:a.y-28});
 ok(a.b307Morrow?.flare&&u.hp===uh,'flare travels before contact');run(.3);
 let t=a.b307Morrow.tag;ok(t&&t.target===u&&t.direct&&!t.beacon&&u.hp>uh&&w.hp===wh,'direct tag first injured ally');
 row.directHeal=+(u.hp-uh).toFixed(2);row.tagLeft=+(t.until-elapsed).toFixed(2);ok(tenthCharge(a)===1,'ally tag charge');
 b307MorrowDraw();drawHeroFields();for(const f of fx.filter(f=>f.kind==='followArt'&&f.style?.startsWith('b307Morrow')))ok(b307MorrowArt(f),'art '+f.style);
 // Healthy allies do not stop the flare.
 a=mk();const full=unit(a,face*90,team,1);w=unit(a,face*190,team,.4);wh=w.hp;cast(a,0,{x:a.x+face*240,y:a.y-28});run(.35);
 ok(a.b307Morrow.tag?.target===w&&w.hp>wh&&full.hp===maxHP(full),'flare passes healthy ally');
 // Full range / ground: beacon tags the most critical visible patient within 110.
 a=mk();u=unit(a,face*215,team,.5);w=unit(a,face*250,team,.25);uh=u.hp;wh=w.hp;cast(a,0,{x:a.x+face*180,y:a.y-14});run(.35);
 t=a.b307Morrow.tag;ok(t&&t.target===w&&t.beacon&&!t.direct&&w.hp>wh&&u.hp===uh,'beacon picks critical patient');row.beaconHeal=+(w.hp-wh).toFixed(2);
 // A wall stops the flare; the patient behind it is not tagged.
 a=mk();walls.push({id:1,x:a.x+face*80-(face<0?18:0),y:645,w:18,h:105,hp:999,max:999});u=unit(a,face*130,team,.3);uh=u.hp;cast(a,0,{x:a.x+face*240,y:a.y-28});run(.35);
 ok(!a.b307Morrow.tag&&u.hp===uh&&fx.some(f=>f.style==='b307MorrowFizzle'),'wall stops flare');
 // Recast cleanses the tagged ally.
 a=mk();u=unit(a,face*120,team,.4);u.slow=1.5;cast(a,0,{x:a.x+face*240,y:a.y-28});run(.3);ok(b56Ready(a,0),'cleanse recast ready');ok(skill(a,0)&&u.slow<=0,'cleanse tagged ally');
 // Tag lasts 4 s and clears when expired or when the patient dies.
 a=mk();u=unit(a,face*120,team,.4);cast(a,0,{x:a.x+face*240,y:a.y-28});run(.3);u.hp=0;u.dead=3;run(.05);ok(!b307MorrowTagged(a),'dead patient clears tag');
 a=mk();cast(a,0,{x:a.x+face*200,y:a.y-28});a.hp=maxHP(a)*.5;const ah=a.hp;cast(a,0,{x:a.x+face*20,y:a.y-28});run(.2);ok(a.hp>ah,'self heal without other patient');
 report.s1.push(row);
}
// Stage 3: rescue resolution. Minimum (failure) = tag heal; success adds bonus, ward, charge and cleanse.
report.rescue=[];
const walk=(b,toX,speed,t)=>{for(let j=0;j<Math.round(t*120);j++){const d=toX-b.x;if(Math.abs(d)>1)b.x=b.px=b.x+Math.sign(d)*Math.min(Math.abs(d),speed/120);tick(1/120);}};
for(const team of [0,1])for(const face of [-1,1])for(const v of [0,1]){
 const mk=()=>{const a=setup(face);a.team=team;a.mutations[0]=v;return a;},row={team,face,v};
 // Patient retreats to Morrow.
 let a=mk(),u=unit(a,face*150,team,.3),h0=u.hp;cast(a,0,{x:a.x+face*240,y:a.y-28});run(.25);ok(b307MorrowTagged(a)?.target===u,'tag before rescue');
 const tagHeal=u.hp-h0,c0=tenthCharge(a);walk(u,a.x+face*40,300,.6);
 ok(a.b307Morrow.last?.result==='save'&&a.b307Morrow.last.via==='morrow','ally reaches Morrow');ok(u.wardT>0&&tenthCharge(a)===c0+1,'save ward and charge');
 row.failMin=+tagHeal.toFixed(2);row.saveTotal=+(u.hp-h0).toFixed(2);ok(row.saveTotal>row.failMin,'save adds heal');
 ok(fx.some(f=>f.style==='b307MorrowSave'),'save cue');
 // Morrow closes the gap himself.
 a=mk();u=unit(a,face*170,team,.3);cast(a,0,{x:a.x+face*240,y:a.y-28});run(.25);walk(a,u.x-face*40,320,.6);ok(a.b307Morrow.last?.result==='save','Morrow reaches ally');
 // Beacon rescue: the patient moves onto the beacon instead of Morrow.
 a=mk();u=unit(a,face*235,team,.25);cast(a,0,{x:a.x+face*150,y:a.y+20});run(.3);let t=b307MorrowTagged(a);ok(t?.beacon&&t.open.beacon,'beacon tag');walk(u,t.beacon.x,300,.5);
 ok(a.b307Morrow.last?.result==='save'&&a.b307Morrow.last.via==='beacon','ally reaches beacon');
 // Already together: no free rescue bonus; the tag heal still applies.
 a=mk();u=unit(a,face*45,team,.3);h0=u.hp;cast(a,0,{x:a.x+face*240,y:a.y-28});run(.6);ok(b307MorrowTagged(a)&&!a.b307Morrow.tag.open.morrow&&!a.b307Morrow.last&&u.hp>h0,'adjacent patient gets no free bonus');
 // Expiry: the patient never comes; heal stays at the tag minimum.
 a=mk();u=unit(a,face*170,team,.3);h0=u.hp;cast(a,0,{x:a.x+face*240,y:a.y-28});run(4.2);
 ok(a.b307Morrow.last?.result==='fail'&&a.b307Morrow.last.reason==='expire'&&fx.some(f=>f.style==='b307MorrowFail'),'expire fails');ok(Math.abs((u.hp-h0)-tagHeal)<1e-6,'fail keeps minimum');
 // A wall between them blocks the rescue even at close range.
 a=mk();u=unit(a,face*150,team,.3);cast(a,0,{x:a.x+face*240,y:a.y-28});run(.25);walls.push({id:1,x:a.x+face*22-(face<0?18:0)-9,y:645,w:18,h:105,hp:999,max:999});u.x=u.px=a.x+face*50;run(.5);
 ok(!a.b307Morrow.last&&b307MorrowTagged(a),'wall blocks rescue');
 // Patient death and Morrow death both fail the rescue.
 a=mk();u=unit(a,face*150,team,.3);cast(a,0,{x:a.x+face*240,y:a.y-28});run(.25);defeatActor(u,null);run(.02);ok(a.b307Morrow.last?.reason==='patient','patient death fails');
 a=mk();u=unit(a,face*150,team,.3);cast(a,0,{x:a.x+face*240,y:a.y-28});run(.25);const failCues=fx.filter(f=>f.style==='b307MorrowFail').length;defeatActor(a,null);ok(fx.filter(f=>f.style==='b307MorrowFail').length===failCues+1,'Morrow death fails');
 // A rescue after the cast window expired still earns the cleanse recast.
 a=mk();u=unit(a,face*170,team,.3);cast(a,0,{x:a.x+face*240,y:a.y-28});run(2.6);ok(!b56Ready(a,0),'cast window gone');u.slow=1.5;walk(u,a.x+face*40,400,.5);
 ok(a.b307Morrow.last?.result==='save'&&b56Ready(a,0),'rescue reopens cleanse');ok(skill(a,0)&&u.slow<=0,'rescued ally cleansed');
 for(const f of fx.filter(f=>f.kind==='followArt'&&f.style?.startsWith('b307Morrow')))for(const life of [f.max,f.max*.5,.01]){f.life=life;ok(b307MorrowArt(f),'art '+f.style);}
 report.rescue.push(row);
}
// Stage 4: E guide light. Directional speed toward home, immediate heal, arrival payoff; knockback cuts it.
report.guide=[];
for(const team of [0,1])for(const face of [-1,1]){
 const mk=(v=0)=>{const a=setup(face);a.team=team;a.mutations[1]=v;return a;},row={team,face};
 // S1 tag -> E: patient gets speed only when moving toward Morrow.
 let a=mk(),u=unit(a,face*200,team,.3),w=unit(a,face*60,team,.5);cast(a,0,{x:a.x+face*240,y:a.y-28});run(.3);
 ok(b307MorrowTagged(a)?.target===w,'nearest injured on line is tagged');
 a=mk();u=unit(a,face*200,team,.3);cast(a,0,{x:a.x+face*240,y:a.y-28});run(.3);a.tenthCharge=2;a.tenthUntil=elapsed+7;
 let h0=u.hp;ok(cast(a,1,{x:u.x,y:u.y-28}),'E cast');let t=b307MorrowTagged(a);ok(t?.guide&&!t.fromE&&u.hp>h0,'guide on rescue tag');row.eImmediate=+(u.hp-h0).toFixed(2);
 u.auxSpeedT=0;u.vx=-face*200;run(1/120);ok(u.auxSpeedT>0&&u.auxSpeedValue>=.29,'speed toward Morrow');
 u.auxSpeedT=0;u.vx=face*200;run(1/120);ok(u.auxSpeedT<=0,'no speed away from Morrow');
 a.auxSpeedT=0;a.vx=face*200;run(1/120);ok(a.auxSpeedT>0,'Morrow speed toward patient');
 // Guided arrival pays the E heal and splash to an ally beside the patient.
 const side=unit(a,face*215,team,.5),s0=side.hp;h0=u.hp;u.vx=0;a.vx=0;
 const walk=(b,toX,t)=>{for(let j=0;j<Math.round(t*120);j++){const d=toX-b.x;if(Math.abs(d)>1)b.x=b.px=b.x+Math.sign(d)*Math.min(Math.abs(d),3);tick(1/120);}};
 const hu=u.hp;walk(a,u.x-face*40,.7);ok(a.b307Morrow.last?.result==='save'&&a.b307Morrow.last.guided,'guided save');row.guidedSave=+(u.hp-hu).toFixed(2);ok(side.hp>s0,'arrival splash');row.splash=+(side.hp-s0).toFixed(2);
 // Knockback cuts the guide: arrival still rescues but without the E payoff.
 a=mk();u=unit(a,face*200,team,.3);cast(a,0,{x:a.x+face*240,y:a.y-28});run(.3);cast(a,1,{x:u.x,y:u.y-28});a.knock=.3;run(1/120);
 ok(b307MorrowTagged(a).guide.cut&&fx.some(f=>f.style==='b307MorrowGuideCut'),'knockback cuts guide');a.knock=0;
 const hc=u.hp;u.x=u.px=a.x+face*40;run(.3);ok(a.b307Morrow.last?.result==='save'&&!a.b307Morrow.last.guided,'cut guide save without E payoff');row.cutSave=+(u.hp-hc).toFixed(2);
 // E without a flare tag guides the injured ally nearest the aim point; success pays only the E part.
 a=mk(1);u=unit(a,face*180,team,.6);w=unit(a,face*-160,team,.2);h0=u.hp;cast(a,1,{x:u.x,y:u.y-28});t=b307MorrowTagged(a);ok(t?.target===u&&t.fromE&&t.guide,'E picks aimed ally');
 const he=u.hp;u.x=u.px=a.x+face*40;run(.4);ok(a.b307Morrow.last?.result==='save'&&a.b307Morrow.last.guided&&u.wardT>=1.5,'E-only rescue with extended ward');row.eOnlySave=+(u.hp-he).toFixed(2);
 // Nobody injured: Morrow lights his own way.
 a=mk();a.hp=maxHP(a)*.6;h0=a.hp;cast(a,1,{x:a.x+face*100,y:a.y-28});ok(a.hp>h0&&a.auxSpeedT>0&&!b307MorrowTagged(a),'self guide');
 // Alternate E and survival mode keep the previous behaviour.
 a=mk(2);const foe=unit(a,face*120,1-team,1);h0=foe.hp;cast(a,1,{x:foe.x,y:foe.y-28});ok(foe.hp<h0&&!b307MorrowTagged(a),'alt E damage unchanged');
 for(const f of fx.filter(f=>f.kind==='followArt'&&f.style?.startsWith('b307Morrow')))for(const life of [f.max,f.max*.5,.01]){f.life=life;ok(b307MorrowArt(f),'art '+f.style);}
 report.guide.push(row);
}
{const old=mode;mode='survival';const a=setup(1),foe=unit(a,120,1,1),h0=foe.hp;a.tenthCharge=1;a.tenthUntil=elapsed+7;cast(a,1,{x:foe.x,y:foe.y-28});ok(foe.hp<h0&&!a.b307Morrow?.tag,'survival E unchanged');mode=old;}
// Stage 5: Q locks its follow-up rescue at cast.
report.q=[];
for(const team of [0,1])for(const face of [-1,1]){
 const mk=()=>{const a=setup(face);a.team=team;return a;},row={team,face};
 // Locked patient stays in the zone: rescued with the full follow-up.
 let a=mk(),u=unit(a,face*120,team,.2),w=unit(a,face*190,team,.5);cast(a,2,{x:a.x+face*150,y:a.y-28});
 let f=heroFields.find(f=>f.type==='b66MedRescue');ok(f?.lock?.target===u,'Q locks most critical at cast');
 b66h2cWarning(f,.5);u.hp=maxHP(u)*.2;w.hp=maxHP(w)*.1;let uh=u.hp,wh=w.hp;run(.6);
 ok(u.hp>uh&&w.hp===wh&&u.wardT>=1.5,'locked rescue ignores later-critical ally');row.follow=+(u.hp-uh).toFixed(2);ok(fx.some(f=>f.style==='b307MorrowSave'&&f.art?.via==='rally'),'rally save cue');
 // Active rescue patient takes priority over a more critical ally.
 a=mk();u=unit(a,face*120,team,.5);w=unit(a,face*200,team,.15);cast(a,0,{x:a.x+face*240,y:a.y-28});run(.25);ok(b307MorrowTagged(a)?.target===u,'tag first');
 cast(a,2,{x:a.x+face*150,y:a.y-28});ok(heroFields.find(f=>f.type==='b66MedRescue').lock.target===u,'Q prefers rescue patient');
 // Locked patient goes behind cover: fail.
 a=mk();u=unit(a,face*120,team,.2);cast(a,2,{x:a.x+face*120,y:a.y-28});walls.push({id:1,x:a.x+face*170-(face<0?18:0),y:645,w:18,h:105,hp:999,max:999});u.x=u.px=a.x+face*215;uh=u.hp;run(.6);
 ok(u.hp===uh&&fx.some(f=>f.style==='b307MorrowFail'&&f.art?.reason==='out'),'cover breaks locked rescue');
 // Locked patient dies: fail.
 a=mk();u=unit(a,face*120,team,.2);cast(a,2,{x:a.x+face*120,y:a.y-28});defeatActor(u,null);run(.6);ok(fx.some(f=>f.style==='b307MorrowFail'&&f.art?.reason==='patient'),'dead lock fails');
 // Locked patient topped up by another source before impact: fall back to the most critical (no wasted rescue).
 a=mk();u=unit(a,face*110,team,.2),w=unit(a,face*190,team,.6);cast(a,2,{x:a.x+face*150,y:a.y-28});ok(heroFields.find(f=>f.type==='b66MedRescue').lock.target===u,'lock before top-up');
 u.hp=maxHP(u);wh=w.hp;run(.6);ok(w.hp>wh,'full lock falls back');
 // Nobody injured at cast: the follow-up picks at impact (previous behaviour); ascended echo still retargets.
 a=mk();a.transcend=true;u=unit(a,face*120,team,1);cast(a,2,{x:a.x+face*120,y:a.y-28});ok(!heroFields.find(f=>f.type==='b66MedRescue').lock,'no lock without patient');u.hp=maxHP(u)*.3;uh=u.hp;run(.6);ok(u.hp>uh,'impact pick without lock');
 u.hp=maxHP(u);w=unit(a,face*150,team,.4);wh=w.hp;run(.6);ok(w.hp>wh,'ascended echo retargets');
 for(const f of fx.filter(f=>f.kind==='followArt'&&f.style?.startsWith('b307Morrow')))for(const life of [f.max,f.max*.5,.01]){f.life=life;ok(b307MorrowArt(f),'art '+f.style);}
 report.q.push(row);
}
// Stage 6: BOT. Morrow aims the flare at a visible patient; tagged ally bots retreat to Morrow or the beacon.
report.bot=[];
// Placement keeps the ally bot's own lane objective on the far side, so only the retreat closes the gap.
const botScene=(face,hp,morrowBot=true)=>{const a=setup(face,face<0?3600:2400);a.isPlayer=!morrowBot;const obs=unit(a,-face*900,0,1);if(morrowBot){me=obs;obs.isPlayer=true;}unit(a,face*900,1,1);const u=unit(a,face*170,0,hp);u.dummy=false;return {a,u};};
const sim=(a,t,stop)=>{for(let i=0;i<Math.round(t*120);i++){tick(1/120);if(stop&&stop())return i;}return -1;};
const orig=b307MorrowBotMove;
for(const face of [-1,1]){
 const row={face};
 // Morrow bot: direct flare tag on the visible patient, then E guide.
 let {a,u}=botScene(face,.6);
 // Aim: through the patient, leading a walking patient by the flare's travel time.
 let aim=b307MorrowBotFlare(a);ok(aim&&Math.sign(aim.x-u.x)===face&&Math.abs(aim.x-u.x)<=12,'bot flare aims through patient');
 u.vx=face*200;const led=b307MorrowBotFlare(a);ok((led.x-aim.x)*face>30&&Math.abs(led.x-aim.x)<=70,'bot flare leads walking patient');u.vx=0;
 sim(a,1.5,()=>b307MorrowTagged(a));let t=b307MorrowTagged(a);ok(t?.target===u,'bot flare tags patient');row.flare=t.direct?'direct':'beacon';
 sim(a,.5,()=>b307MorrowTagged(a)?.guide);ok(b307MorrowTagged(a)?.guide||a.b307Morrow.last?.result==='save','bot E guide or rescued');
 // Isolate the ally: a stationary player Morrow tags it. With retreat -> rescue; without -> the ally fights on.
 for(const retreat of [true,false]){
  b307MorrowBotMove=x=>{if(retreat)orig(x);};
  ({a,u}=botScene(face,.6,false));cast(a,0,{x:u.x,y:u.y-28});sim(a,.4,()=>b307MorrowTagged(a));ok(b307MorrowTagged(a)?.target===u,'tagged '+retreat);
  sim(a,4.2,()=>a.b307Morrow.last);row[retreat?'withRetreat':'control']=a.b307Morrow.last?.result||'none';
 }
 b307MorrowBotMove=orig;ok(row.withRetreat==='save'&&row.control!=='save','tagged ally bot retreats to Morrow');
 // Full bots: Morrow bot also closes the gap.
 ({a,u}=botScene(face,.6));sim(a,1.5,()=>b307MorrowTagged(a));sim(a,4.2,()=>a.b307Morrow.last);row.bothBots=a.b307Morrow.last?.result;ok(row.bothBots==='save','both bots rescue');
 // Beacon: the closer open destination is the beacon; the ally bot walks onto it.
 a=setup(face);const obs=unit(a,-face*900,0,1);unit(a,face*1200,1,1);u=unit(a,face*235,0,.6);u.dummy=false;a.vx=0;
 cast(a,0,{x:a.x+face*150,y:a.y+20});sim(a,.3);t=b307MorrowTagged(a);ok(t?.beacon&&t.open.beacon,'beacon tag for bot');sim(a,3.5,()=>a.b307Morrow.last);
 ok(a.b307Morrow.last?.result==='save'&&a.b307Morrow.last.via==='beacon','ally bot retreats to beacon');row.beacon=a.b307Morrow.last.via;
 // Morrow bot in trouble does not walk out to the patient.
 ({a,u}=botScene(face,.6));sim(a,1.5,()=>b307MorrowTagged(a));a.hp=maxHP(a)*.3;a.brain.plan=null;b307MorrowBotMove(a);ok(!a.brain.plan,'low-HP Morrow holds');
 report.bot.push(row);
}
// B308 R1: failure clearly below success; a hero hit on Morrow weakens an open rescue, and 24
// damage, a knockback right after a hit, or a silence interrupts it (failure keeps the tag heal).
report.b308=[];
for(const row of report.rescue)ok(row.failMin<=row.saveTotal*.55,'failure clearly below success '+row.v);
for(const team of [0,1])for(const face of [-1,1])for(const v of [0,1]){
 const mk=()=>{const a=setup(face);a.team=team;a.mutations[0]=v;return a;},row={team,face,v};
 const foe=a=>unit(a,-face*160,1-team,1,7);
 // Weakened: one light hit, the patient still makes it; payoff is roughly halved.
 let a=mk(),u=unit(a,face*150,team,.3),e=foe(a),h0=u.hp;cast(a,0,{x:a.x+face*240,y:a.y-28});run(.25);const tagHeal=u.hp-h0;
 hit(e,a,3,0,0,{x:a.x-face*20,y:a.y-28});let t=b307MorrowTagged(a);ok(t&&t.shaken!=null&&fx.some(f=>f.style==='b307MorrowShaken'),'hit weakens rescue');
 ok(/피격 약화/.test(b307MorrowHUD(a)),'HUD shows weakened');walk(u,a.x+face*40,300,.6);
 ok(a.b307Morrow.last?.result==='save'&&a.b307Morrow.last.weak,'weakened rescue still saves');row.weakTotal=+(u.hp-h0).toFixed(2);
 const full=report.rescue.find(r=>r.team===team&&r.face===face&&r.v===v).saveTotal;
 ok(row.weakTotal<full-5&&row.weakTotal>tagHeal+5,'weakened payoff between failure and full save');
 // Interrupted by accumulated damage.
 a=mk();u=unit(a,face*150,team,.3);e=foe(a);h0=u.hp;cast(a,0,{x:a.x+face*240,y:a.y-28});run(.25);
 for(let i=0;i<12&&b307MorrowTagged(a);i++){hit(e,a,6,0,0,{x:a.x-face*20,y:a.y-28});run(.05);}
 ok(a.b307Morrow.last?.result==='fail'&&a.b307Morrow.last.reason==='hit','damage interrupts rescue');walk(u,a.x+face*40,300,.6);
 ok(Math.abs((u.hp-h0)-tagHeal)<1e-6,'interrupted keeps only tag heal');row.cutHeal=+(u.hp-h0).toFixed(2);
 ok(/구출 중단/.test(b307MorrowHUD(a)),'HUD shows interrupted');
 // Interrupted by a knockback hit.
 a=mk();u=unit(a,face*150,team,.3);e=foe(a);cast(a,0,{x:a.x+face*240,y:a.y-28});run(.25);
 hit(e,a,2,face*380,-120,{x:a.x-face*20,y:a.y-28});run(.05);ok(a.knock>0||a.b307Morrow.last?.reason==='hit','knock applied');ok(a.b307Morrow.last?.reason==='hit','knockback hit interrupts');
 // Interrupted by silence (no damage).
 a=mk();u=unit(a,face*150,team,.3);e=foe(a);cast(a,0,{x:a.x+face*240,y:a.y-28});run(.25);
 ok(b66s2Apply(e,a,'silence',.5),'silence applied');run(.05);ok(a.b307Morrow.last?.reason==='hit','silence interrupts');
 // Damage taken before the tag exists (flare still in flight or not cast) does not count.
 a=mk();u=unit(a,face*150,team,.3);e=foe(a);hit(e,a,3,0,0,{x:a.x-face*20,y:a.y-28});cast(a,0,{x:a.x+face*240,y:a.y-28});run(.25);
 ok(b307MorrowTagged(a)&&b307MorrowTagged(a).shaken==null,'pre-tag hit ignored');
 for(const f of fx.filter(f=>f.kind==='followArt'&&/b307Morrow(Shaken|Fail|Fizzle)/.test(f.style)))for(const life of [f.max,f.max*.5,.01]){f.life=life;ok(b307MorrowArt(f),'art '+f.style);}
 report.b308.push(row);
}
return {checks,report};`;
const r=runEngine(mock,body);
console.log(JSON.stringify(r,null,1));

// Executed by check_hero_standard.py against the initialized game in Chromium.
(options) => {
 const {prepare, representatives, capture} = options;
 const setup = eval(prepare);
 const stages = [
  [2,'reworkSkill'],[5,'reworkSecond'],[8,'reworkThird'],[11,'reworkFourth'],
  [14,'fifthRework'],[17,'sixthRework'],[20,'seventhRework'],[23,'eighthRework'],
  [26,'ninthRework'],[29,'tenthSkill'],[32,'eleventhSkill'],[33,'rampartSkill'],
  [37,'b44Skill'],[41,'b46Skill'],[45,'b483Skill'],[46,'b52Skill'],
  [49,'b53Skill'],[53,'b63Skill'],[57,'b66nSkill'],[59,'b67fSkill'],
  [63,'b75bSkill'],[69,'b132Skill']
 ];
 const functions = Object.fromEntries(stages.map(([, name]) =>
  [name,typeof window[name] === 'function']));
 const data = HERO.map((h, index) => ({
  index, id:h.id, name:h.name, ko:h.ko, role:h.role, sigil:h.sigil, color:h.color,
  stats:[h.hp,h.speed,h.ammo,h.rate,h.reload], cd:h.cd, slots:[h.s1,h.s2,h.ult],
  desc:SKILL_INFO[index], basic:BASIC_INFO[index], glyphs:SKILL_GLYPHS[index],
  passive:PASSIVES[index], mutations:MUTATIONS[index], alternate:ALT_MUTATIONS[index], transcend:ASCEND[index],
  growth:{
   class:b66g1Type(index),classic:b66g1Stats(index,10),ascension:b71bStats(index,15),
  },
  ai:BOT_STYLE[index], voice:HIT_VOICES[index], castFx:FX_CAST[index],
  silhouette:SILHOUETTES[index], appearance:WARDROBE[index], footwear:FOOTWEAR[index] ?? null,
  equipment:B147_EQUIPMENT[index], rig:RIGS[index], gait:GAIT[index],
  stance:STANCES[index], locomotion:LOCOMOTION[index], retreat:RETREAT_STYLE[index],
  seed:B66N_SRC[index-54] ?? null, bespokeData:!!B66D2C_MOTION[h.id],
  dispatch:stages.find(([end])=>index<=end)?.[1],
  buildRefs:HERO_BUILDS[index]?.flatMap(b=>b.items||[]),
  buildChoices:HERO_BUILDS[index]?.map(b=>b.mutations),
  rating:(typeof B124D_SUMMARY!=='undefined'?B124D_SUMMARY[index]?.[3]:null) ?? null
 }));
 const moduleIds=MODULES.map(m=>m.id);
 const originalArms=b170BeginArms, originalLeg=drawSilhouetteLeg;
 const patch={rig:null,legs:[]};
 b170BeginArms=function(actor,rig,preview){
  if(actor===me)patch.rig=rig;
  return originalArms.apply(this,arguments);
 };
 drawSilhouetteLeg=function(actor,x,y,k,p,color,far){
  if(actor===me)patch.legs.push({x,y,kx:k.x,ky:k.y,fx:p.x,fy:p.y,sole:p.boot.soleY,foot:p.boot.f,far});
  return originalLeg.apply(this,arguments);
 };
 const frames=[], sprite=document.createElement('canvas'),renderCanvas=document.createElement('canvas');
 sprite.width=118;sprite.height=84;renderCanvas.width=320;renderCanvas.height=200;
 function reset(id){
  setup({id,dist:900,transcend:true});paused=true;elapsed=20;
  platforms=[{x:0,y:750,w:W}];actors=[me];me.x=me.px=1550;me.arrivalAt=-100;
  me.angle=0;me.face=me.moveFace=1;me.readyPose=1;me.locomotion=makeLocomotion(me);
  clearInput();reduceMotion=false;return me;
 }
 function pose(){
  patch.legs=[];patch.rig=null;
  const saved=ctx;
  ctx=renderCanvas.getContext('2d');
  try{
   ctx.save();ctx.translate(130-me.x,130-me.y);
   drawActor(me,1);ctx.restore();
  }finally{ctx=saved;}
  return patch.rig;
 }
 const point=p=>[p?.x,p?.y];
 const metrics=(p,a,requireLaunch)=>{
  const ar=armPresentation(p.b437r?.actor||a,p);
  const nominal=[point(ar.rear),point(ar.front)];
  if(p.b162Shoulders)nominal.push(...p.b162Shoulders.map(point));
  let from=null;
  if(requireLaunch)from=projectileStart(a,a.angle);
  return {
   route:p.b289?'rifle':p.b291Prism?'prism':p.b1835Lower?'quiet':'common',
   mods:Object.keys(p).filter(k=>/^b\d/.test(k)), free:!!ar.free,
   grips:[point(p.rear),point(p.front)], nominal,
   reach:p.b162Shoulders?.map((s,i)=>Math.hypot(s.x-nominal[i][0],s.y-nominal[i][1]))??[],
   reachBudget:p.b162Shoulders?(a.hero===38?B161_REACH:B162_REACH):null,
   launch:from&&[from.m.x,from.m.y,from.angle],
   launchBasis:from&&(from.blocked?'cover-fallback':b75aMagic(a.hero)?'magic':'weapon'),
   frontAnchor:!ar.free&&p.def?.front?point(p.point(...p.def.front)):null,
   unreachableSupport:!!p.b162UnreachableSupport, legs:patch.legs,
  };
 };
 try {
  const samples=data.map(row=>{
   const result={};
   for(const [label,angle,ground] of [['idle',0,true],['reverse',Math.PI,true],
    ['high',-1.43,true],['low',1.43,true],['air',-1.10,false]]){
    const a=reset(row.id);a.angle=angle;syncFacing(a);
    a.ground=ground;a.vy=ground?0:-225;b437rUpdate(a,STEP);
    const rig=pose();
    result[label]=rig?metrics(rig,a,row.stats[2]>0):null;
   }
   const a=reset(row.id);a.vx=180;a.moveFace=1;
   const reversal=[];
   for(let i=0;i<32;i++){
    if(i===8){a.angle=Math.PI;syncFacing(a);}
    for(let step=0;step<4;step++){
     elapsed+=STEP;physics(a,STEP,i<8?1:-1,false,false);
    }
    b437rUpdate(a,STEP*4);
    const rig=pose();
    reversal.push({vx:a.vx,face:a.face,legs:patch.legs,grips:rig&&[point(rig.rear),point(rig.front)]});
   }
   return {id:row.id, poses:result,reversal};
  });
  // Elapsed time advances at 120 Hz; every fourth tick is a real Canvas frame.
  for(const id of representatives)for(const purpose of ['forward','backward','native-backward']){
   const a=reset(id),back=purpose!=='forward',fixed=purpose!=='native-backward';
   a.angle=back?Math.PI:0;syncFacing(a);a.locomotion=makeLocomotion(a);
   if(fixed){a.vx=220;a.gait=1;a.retreatPose=back?1:0;}
   const track=[],images=[], ground=750;
   const m=fixed?220/(b66m1Speed(HERO[a.hero],b651Motion(a))*b651Motion(a).speed):1;
   for(let i=0;i<88;i++){
    for(let step=0;step<4;step++){
     elapsed+=STEP;physics(a,STEP,m,false,false);
    }
    b437rUpdate(a,STEP*4);
    if(capture&&back){
     camX=a.x-vw/scale*.5;camY=ground-vh/scale*.69;shake=0;patch.legs=[];
     render(1,0);
     const g=sprite.getContext('2d');
     g.drawImage(cv,Math.round(((a.x-camX)*scale-59)*dpr),
      Math.round(((a.y-camY)*scale-70)*dpr),118*dpr,84*dpr,0,0,118,84);
     images.push(sprite.toDataURL().split(',')[1]);
    }else pose();
    track.push({x:a.x,vx:a.vx,walk:a.walk,legs:patch.legs,retreat:a.retreatPose});
   }
   frames.push({id,purpose,track,images});
  }
  const execute=[];
  let calls;
  const dispatchers=new Map(stages.map(([,name])=>[name,window[name]]));
  for(const [name,original] of dispatchers){
   window[name]=function(...args){
    calls.push(name);return original.apply(this,args);
   };
  }
  try{
   for(const row of data){
    const actions=[];
    for(const slot of [0,1,2]){
     setup({id:row.id,dist:155,transcend:false});
     elapsed=30;paused=true;clearInput();me.arrivalAt=-100;
     platforms=[{x:0,y:750,w:W},{x:490,y:620,w:320}];
     me.level=6;me.qaCastPoint={x:545,y:620};
     if(row.id==='popo')b132State(me).n=3;
     calls=[];
     const accepted=skill(me,slot);
     actions.push({slot,accepted:accepted===true,calls,cast:me.castKind});
    }
    execute.push({id:row.id,actions});
   }
  }finally{for(const [name,original] of dispatchers)window[name]=original;}
  return {data,samples,frames,execute,functions,moduleIds,build:BREACH_BUILD,
   core:['skill','basic','bot','resetIdentity','projectileStart','drawActor']
    .map(name=>[name,typeof window[name]])};
 } finally {b170BeginArms=originalArms;drawSilhouetteLeg=originalLeg;clearInput();}
}

// node metamorph/tests/a13-role-summon-audit.cjs
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),src=fs.readFileSync(path.join(__dirname,'native-combat.cjs'),'utf8');
const marker="return {run,names:C.map(c=>c.name),step:STEP};";
const probe=`return {run,names:C.map(c=>c.name),step:STEP,probe(){
 const result={choices:0,stableIds:0,spawn:0,activeHold:0,retreatHold:0,cooldownHold:0};
 for(let ch=4;ch<8;ch++){
  run({left:[ch,0,1],right:[2,3,8],seconds:.025,seed:9,geometry:'open'});
  elapsed=601;motionClock=601;const p=players[0],e=players[3];
  for(const q of players){q.alive=true;q.hp=stats(q).max;q.shield=0;q.cast=null;q.action=null;q.lock=0;q.goal=null;q.target=null;q.guard=0;q.cd=[999,999,999,999];q.think=Infinity;q.mut=[]}
  p.credits=1;p.adapt={};p.adaptResearch=[0,0,0,0];
  for(const time of [30,601])for(const hp of [.40,.70,.95])for(const build of AI_BUILDS[ch]){
   elapsed=time;p.hp=stats(p).max*hp;p.mut=[];const c=originA13MutationChoice(p,build);
   if(!c||evolutionLock(p,...c)||!MUT[ch][c[0]][c[1]])throw Error('illegal choice '+ch);
   if(time===30&&JSON.stringify(c)!==JSON.stringify(build.mut[0]))throw Error('early build '+ch);
   const old=p.id;p.id=old+100;const d=originA13MutationChoice(p,build);p.id=old;
   if(JSON.stringify(c)!==JSON.stringify(d))throw Error('id dependency '+ch);
   result.choices++;result.stableIds++;
  }
  elapsed=601;motionClock=601;p.hp=stats(p).max;p.mut=[];p.x=75;p.y=80;e.x=80;e.y=80;players[1].x=73;players[1].y=74;players[2].x=73;players[2].y=86;
  const k=SUMMON_SKILLS[ch];p.mut[k]=6;p.cd=[999,999,999,999];p.cd[k]=0;
  if(originA9SummonAI(p,e,true)||aiSkill(p,e,true))throw Error('retreat summon '+ch);result.retreatHold++;
  p.cd[k]=999;if(aiSkill(p,e))throw Error('cooldown summon '+ch);result.cooldownHold++;
  p.cd[k]=0;if(!aiSkill(p,e)||p.cast?.k!==k)throw Error('summon start '+ch);
  const old=labOpponent;labOpponent=()=>{};try{for(let j=0;j<16;j++)tick(.025)}finally{labOpponent=old}
  if(summonCount(p)!==1)throw Error('summon release '+ch);result.spawn++;
  p.cd[k]=0;p.cast=null;p.action=null;p.lock=0;
  if(aiSkill(p,e)||summonCount(p)!==1)throw Error('active summon replacement '+ch);result.activeHold++;
 }
 return result;
}};`;
assert.ok(src.includes(marker));const make=new Function(src.slice(0,src.indexOf('module.exports=')).replace(marker,probe)+'\nreturn createQA;')();
const result=make(html).probe();assert.deepEqual(result,{choices:72,stableIds:72,spawn:4,activeHold:4,retreatHold:4,cooldownHold:4});console.log(JSON.stringify(result));

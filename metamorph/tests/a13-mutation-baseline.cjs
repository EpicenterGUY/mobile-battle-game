// A13 baseline evidence: actual cast -> tick, not visual or balance approval.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),src=fs.readFileSync(path.join(__dirname,'native-combat.cjs'),'utf8');
const marker="return {run,names:C.map(c=>c.name),step:STEP};";
const probe=String.raw`return {run,names:C.map(c=>c.name),step:STEP,probe(){
 const rows=[],oldRandom=Math.random,oldOpponent=labOpponent;
 try{
 for(const ch of [4,5,6,7])for(const k of [0,1,2,3])for(const version of [undefined,...MUT[ch][k].map((_,v)=>v)])for(const geometry of ['open','cover']){
   run({left:[ch,0,1],right:[2,3,8],levelA:5,seconds:.025,seed:9,geometry});
   elapsed=10;motionClock=10;
   const [p,a,b,e,f,g]=players;
   for(const q of players){q.alive=true;q.hp=stats(q).max;q.shield=0;q.cast=null;q.action=null;q.lock=0;q.cd=[999,999,999,999];q.goal=null;q.target=null;q.guard=0;q.mut=[];q.nextBasicAt=999;q.think=Infinity}
   p.x=75;p.y=80;a.x=74;a.y=83;b.x=76;b.y=77;e.x=80;e.y=80;f.x=82;f.y=83;g.x=83;g.y=77;
   for(const q of players){q.px=q.rx=q.x;q.py=q.ry=q.y}
   a.hp=stats(a).max*.5;b.hp=stats(b).max*.75;
   p.cd[k]=0;p.mut[k]=version;fx=[];shots=[];summons=[];
   if(ch===4){p.observation={};orbisMark(p,e,2)}
   if(ch===5)p.structure=65;
   if(ch===6){p.heat=70;p.heatAt=elapsed}
   if(ch===7){p.shadowAnchor={x:74,y:80,until:elapsed+8}}
   let seed=91;Math.random=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/4294967296};
   labOpponent=()=>{};
   const initial=players.map(q=>({hp:q.hp,shield:q.shield,x:q.x,y:q.y})),spell=p.spell,created=p.summonCreated;
   const aimAt=selfSkill(p,k)?{x:p.x,y:p.y}:{x:e.x,y:e.y},point=skillPoint(p,k,aimAt);
   const accepted=skill(p,k,aimAt);
   for(let t=0;t<100;t++)tick(.025);
   const finite=players.every(q=>[q.hp,q.shield,q.x,q.y].every(Number.isFinite));
   const cast=p.spell-spell;
   rows.push({ch,k,version:version??-1,mode:version===undefined?'base':MUT[ch][k][version][2],geometry,point:!!point,accepted,cast,finite,
    enemyHpLoss:Math.round(players.slice(3).reduce((n,q,i)=>n+initial[i+3].hp-q.hp,0)),
    allyHpGain:Math.round(players.slice(1,3).reduce((n,q,i)=>n+q.hp-initial[i+1].hp,0)),
    allyShield:Math.round(a.shield+b.shield),summonsCreated:p.summonCreated-created});
 }
 }finally{Math.random=oldRandom;labOpponent=oldOpponent}
 return rows;
}};`;
assert.ok(src.includes(marker));
const make=new Function(src.slice(0,src.indexOf('module.exports=')).replace(marker,probe)+'\nreturn createQA;')();
const rows=make(html).probe();
assert.ok(rows.length>=200,'missing variant cases');
assert.equal(new Set(rows.map(r=>[r.ch,r.k,r.version,r.geometry].join(':'))).size,rows.length);
assert.ok(rows.every(r=>r.finite&&r.cast>=0&&r.cast<=1),'nonfinite or duplicate casts');
const byHero=[4,5,6,7].map(ch=>{const a=rows.filter(r=>r.ch===ch);return {ch,cases:a.length,accepted:a.filter(r=>r.accepted).length,cast:a.filter(r=>r.cast===1).length,summons:a.filter(r=>r.mode==='summon').map(r=>({geometry:r.geometry,k:r.k,accepted:r.accepted,created:r.summonsCreated})),noCast:a.filter(r=>r.cast===0).map(r=>[r.k,r.version,r.geometry,r.point,r.accepted])}});
const output={method:'controlled actual skill/tick baseline; no quality approval',cases:rows.length,byHero,rows};
if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(output,null,2)+'\n');
console.log(JSON.stringify({cases:rows.length,byHero}));

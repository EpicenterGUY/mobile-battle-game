// node metamorph/tests/a2-skill-audit.cjs
// Real engine functions, mocked browser environment. Not real-device or win-rate approval.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),src=fs.readFileSync(path.join(__dirname,'native-combat.cjs'),'utf8');
const marker='return {run,names:C.map(c=>c.name),step:STEP};';
const probe=`return {run,names:C.map(c=>c.name),step:STEP,probe(){
 run({left:[3,2,0],right:[1,4,5],seconds:.025,seed:2,geometry:'open'});
 const p=players[0],ally=players[1],a=players[3],b=players[4],c=players[5];elapsed=10;fx=[];p.x=75;p.y=80;ally.x=76;ally.y=80;a.x=80;a.y=80;b.x=81;b.y=80;c.x=82;c.y=80;
 const reset=()=>{fx=[];for(const q of players){q.alive=true;q.hp=stats(q).max;q.shield=0;q.poison=0;q.poisonBy=null;}p.venomStacks={};};
 reset();vernokHostR(p,{x:80,y:80},5.6,10);const none=fx.filter(f=>f.type==='targetBomb').length;
 reset();a.poison=20;a.poisonBy=p;b.poison=20;b.poisonBy=p;p.venomStacks[a.id]={n:1,until:20};p.venomStacks[b.id]={n:3,until:20};vernokHostR(p,{x:80,y:80},5.6,10);const bombs=fx.filter(f=>f.type==='targetBomb'),host=bombs[0];const selected=bombs.length===1&&host?.target===b,shape=host?.r===3.4&&host?.life===.85;if(host){b.x+=1;tick(.025);}
 const follows=host?.x===b.x;reset();a.poison=20;a.poisonBy=ally;vernokHostR(p,{x:80,y:80},5.6,10);const foreign=fx.filter(f=>f.type==='targetBomb').length;
 reset();ally.hp=stats(ally).max;p.hp=stats(p).max*.5;const urgent=elysiaUrgentAlly(ally);p.hp=stats(p).max;const healthy=elysiaUrgentAlly(ally);
 return {none,selected,shape,follows,foreign,urgent,healthy};
}};`;
assert.ok(src.includes(marker));const make=new Function(src.slice(0,src.indexOf('module.exports=')).replace(marker,probe)+'\nreturn createQA;')();
const qa=make(html);assert.equal(qa.names.length,40);const result=qa.probe();
assert.deepEqual(result,{none:0,selected:true,shape:true,follows:true,foreign:0,urgent:true,healthy:false});
console.log(JSON.stringify(result));

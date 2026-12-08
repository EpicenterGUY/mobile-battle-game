// node metamorph/tests/a3-chrono-motion-audit.cjs
// Native engine and rig calculation under mocked browser globals.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),src=fs.readFileSync(path.join(__dirname,'native-combat.cjs'),'utf8');
new Function(html.match(/<script\b[^>]*>([\s\S]*?)<\/script>/i)[1]);
const marker='return {run,names:C.map(c=>c.name),step:STEP};';
const probe=`return {run,names:C.map(c=>c.name),step:STEP,probe(){
 run({left:[1,2,3],right:[0,4,5],seconds:.025,seed:9,geometry:'open'});elapsed=10;fx=[];
 const p=players[0],ally=players[1],a=players[3],b=players[4],c=players[5];
 for(const q of players){q.alive=true;q.hp=stats(q).max;q.shield=0;q.goal=null;q.target=null;q.cast=null;q.action=null}
 p.x=75;p.y=80;ally.x=79;ally.y=80;a.x=80;a.y=80;b.x=81;b.y=80;c.x=95;c.y=80;
 chronoDebtR(p,{x:80,y:80},5.6,20);
 const marks=fx.filter(f=>f.chronoDebt),f=marks.find(f=>f.chronoDebt===a),g=marks.find(f=>f.chronoDebt===b);
 const hp=a.hp,stationary=!resolveChronoDebt(f)&&a.hp===hp;
 a.x=83;const move=resolveChronoDebt(f)&&a.hp<hp;b.x=90;const far=!resolveChronoDebt(g);b.x=84;b.alive=false;const dead=!resolveChronoDebt(g);
 return {count:marks.length,primary:f.primary,secondary:!g.primary,stationary,move,far,dead};
},rigProbe(){let count=0,max=0;for(let ch=0;ch<4;ch++)for(let d=0;d<16;d++)for(const phase of ['basicWindup','basicRelease','windup','release'])for(const age of [0,.25,.5,.75,1]){
 const p={char:ch,weapon:ARMAMENTS[ch].family,id:ch,hit:0,alive:true};const ang=d*TAU/16;const clip=phase.startsWith('basic')?null:SKILL_CLIPS[ch][1];const family=clip?.family||(ch===0?'slash':'shot');
 const pose={ang,bodyAng:ang,phase,family,age,ult:false,skillClip:clip,side:profileSide(p,ang),energy:1,shiftX:0,shiftY:0,shrink:1,hit:0};
 const r=handRig(p,30,pose),tip=muzzleLocal(r,pose);if(![r.main.x,r.main.y,r.off.x,r.off.y,r.theta,tip.x,tip.y].every(Number.isFinite))throw Error('rig');max=Math.max(max,Math.hypot(r.off.x,r.off.y)/30);count++;
 }return {count,max};}};`;
assert.ok(src.includes(marker));const make=new Function(src.slice(0,src.indexOf('module.exports=')).replace(marker,probe)+'\nreturn createQA;')();
const qa=make(html),result=qa.probe(),rig=qa.rigProbe();
assert.deepEqual(result,{count:2,primary:true,secondary:true,stationary:true,move:true,far:true,dead:true});
assert.equal(rig.count,1280);console.log(JSON.stringify({result,rig}));

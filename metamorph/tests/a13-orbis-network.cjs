// A13 Orbis W: actual direct attack ownership, network selection and cooldown.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),src=fs.readFileSync(path.join(__dirname,'native-combat.cjs'),'utf8');
const marker="return {run,names:C.map(c=>c.name),step:STEP};";
const probe=String.raw`return {run,names:C.map(c=>c.name),step:STEP,probe(){
 run({left:[4,0,1],right:[2,3,8],levelA:5,seconds:.025,seed:9,geometry:'open'});
 elapsed=10;motionClock=10;const [p,a,b,e,f,g]=players;
 for(const q of players){q.alive=true;q.hp=stats(q).max;q.shield=0;q.cast=null;q.action=null;q.lock=0;q.cd=[999,0,30,999];q.goal=null;q.target=null;q.guard=0;q.mut=[];q.nextBasicAt=999;q.think=Infinity}
 p.x=75;p.y=80;a.x=79;a.y=81;b.x=74;b.y=83;e.x=80;e.y=80;f.x=82;f.y=80;g.x=80;g.y=83;
 p.mut[1]=2;const out={};
 const reset=()=>{p.observation={};p.boost=0;p.orbisAimUntil=0;p.orbisAimPower=0;p.mobilityUntil=0;p.mobilityPower=0;p.cd[2]=30;fx=[];for(const q of players){q.alive=true;q.hp=stats(q).max;q.shield=0;q.track=0;q.teamLinks={}}};
 const arm=()=>executeCore(p,{k:1,x:p.x,y:p.y});
 reset();arm();const power=p.orbisAimPower;out.arm=p.orbisAimUntil===15&&power>125&&!p.boost;
 direct(p,e,20,'skill');out.skillPreserves=p.orbisAimUntil===15&&p.orbisAimPower===power;
 direct(p,e,20,'basic');out.consume=p.orbisAimUntil===0&&p.orbisAimPower===0&&orbisCount(p,e)===2;
 out.link=orbisCount(p,f)===1&&orbisCount(p,g)===1&&orbisCount(p,a)===0&&f.track>elapsed&&g.teamLinks['0:observe']?.source===p;
 out.reward=p.cd[2]===29&&p.mobilityUntil>elapsed&&fx.filter(x=>x.type==='orbisNetwork').length===2;
 direct(p,e,20,'basic');out.once=fx.filter(x=>x.type==='orbisNetwork').length===2&&orbisCount(p,f)===1;
 reset();arm();const wall={x:81,y:79,w:.4,h:2,kind:'stone'};walls.push(wall);indexWalls();direct(p,e,20,'basic');out.wall=orbisCount(p,f)===0&&orbisCount(p,g)===1;walls.pop();indexWalls();
 reset();arm();p.orbisAimUntil=elapsed;direct(p,e,20,'basic');out.expiry=orbisCount(p,f)===0&&!fx.some(x=>x.type==='orbisNetwork');
 reset();arm();e.hp=1;direct(p,e,1000,'basic');out.kill=!e.alive&&p.orbisAimUntil===0&&orbisCount(p,f)===1;
 return out;
}};`;
assert.ok(src.includes(marker));
const make=new Function(src.slice(0,src.indexOf('module.exports=')).replace(marker,probe)+'\nreturn createQA;')();
const r=make(html).probe();assert.ok(Object.values(r).every(Boolean),JSON.stringify(r));console.log(JSON.stringify(r));

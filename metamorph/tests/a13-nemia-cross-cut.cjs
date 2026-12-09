// A13 Nemia E: actual mutation execution, line collision and resource branches.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),src=fs.readFileSync(path.join(__dirname,'native-combat.cjs'),'utf8');
const marker="return {run,names:C.map(c=>c.name),step:STEP};";
const probe=String.raw`return {run,names:C.map(c=>c.name),step:STEP,probe(){
 run({left:[7,0,1],right:[2,3,8],levelA:5,seconds:.025,seed:9,geometry:'open'});
 elapsed=10;motionClock=10;const [p,a,b,e,f,g]=players;
 for(const q of players){q.alive=true;q.hp=stats(q).max;q.shield=0;q.cast=null;q.action=null;q.lock=0;q.cd=[999,999,0,999];q.goal=null;q.target=null;q.guard=0;q.mut=[];q.nextBasicAt=999;q.think=Infinity}
 p.x=75;p.y=80;a.x=76;a.y=80;b.x=74;b.y=83;e.x=76;e.y=80;f.x=82;f.y=80;g.x=76;g.y=84;
 p.mut[2]=2;
 const result={};
 const reset=()=>{p.shadowAnchor={x:72,y:80,until:elapsed+8};p.mobilityUntil=0;p.mobilityPower=0;fx=[];for(const q of players){q.hp=stats(q).max;q.shield=0;q.slow=0}};
 const at={x:82,y:80};
 reset();let h=e.hp,ally=a.hp,off=g.hp;executeCore(p,{k:2,...at});
 result.line=e.hp<h&&!p.shadowAnchor&&p.mobilityUntil>elapsed&&a.hp===ally&&g.hp===off;
 result.fx=fx.some(q=>q.type==='nemiaCrossCut'&&q.x===72&&q.tx===82&&q.r===.8)&&!fx.some(q=>q.type==='delay'&&q.owner===p);
 reset();const wall={x:77,y:79,w:1,h:2,kind:'stone'};walls.push(wall);indexWalls();h=e.hp;executeCore(p,{k:2,...at});result.blocked=!!p.shadowAnchor&&e.hp===h&&!fx.some(q=>q.type==='nemiaCrossCut');walls.pop();indexWalls();
 reset();p.shadowAnchor.until=elapsed;result.expired=!nemiaCrossCut(p,at,100)&&!fx.some(q=>q.type==='nemiaCrossCut');
 reset();result.range=!nemiaCrossCut(p,{x:73,y:80},100)&&!!p.shadowAnchor&&!nemiaCrossCut(p,{x:90,y:80},100)&&!!p.shadowAnchor;
 reset();result.miss=nemiaCrossCut(p,{x:72,y:74},100)&&!p.shadowAnchor&&p.mobilityUntil===0;
 return result;
}};`;
assert.ok(src.includes(marker));
const make=new Function(src.slice(0,src.indexOf('module.exports=')).replace(marker,probe)+'\nreturn createQA;')();
const r=make(html).probe();assert.ok(Object.values(r).every(Boolean),JSON.stringify(r));console.log(JSON.stringify(r));

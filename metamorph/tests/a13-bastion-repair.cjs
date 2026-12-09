// A13 Bastion E: actual mutation execution, wall ownership and conserved budget.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),src=fs.readFileSync(path.join(__dirname,'native-combat.cjs'),'utf8');
const marker="return {run,names:C.map(c=>c.name),step:STEP};";
const probe=String.raw`return {run,names:C.map(c=>c.name),step:STEP,probe(){
 run({left:[5,0,1],right:[2,3,8],levelA:5,seconds:.025,seed:9,geometry:'open'});
 elapsed=10;motionClock=10;const [p,a,b,e,f,g]=players;
 for(const q of players){q.alive=true;q.hp=stats(q).max;q.shield=0;q.cast=null;q.action=null;q.lock=0;q.cd=[999,999,0,999];q.goal=null;q.target=null;q.guard=0;q.mut=[];q.nextBasicAt=999;q.think=Infinity}
 p.x=75;p.y=80;a.x=74;a.y=83;b.x=76;b.y=77;e.x=83;e.y=80;f.x=84;f.y=83;g.x=85;g.y=77;
 p.mut[2]=2;
 const baseWalls=walls.slice(),out={};
 let w;
 const reset=(missing=200)=>{walls=baseWalls.slice();w={x:78.5,y:78,w:1.2,h:4,cover:'crate',bastion:true,owner:p,hp:400-missing,maxHp:400,until:elapsed+9};walls.push(w);indexWalls();p.structure=60;p.hp=stats(p).max*.4;p.poison=p.slow=elapsed+2;p.cast=null;p.action=null;p.lock=0;p.cd=[999,999,0,999];p.guard=0;for(const q of [a,b,e,f,g]){q.shield=0;q.slow=elapsed+2}fx=[]};
 const cast=()=>{const h=p.hp;executeCore(p,{k:2,x:p.x,y:p.y});return p.hp-h};
 reset();const first=cast();out.repair=w.hp===344&&p.structure===0&&w.until===19&&p.poison===0&&p.slow===0;
 out.team=a.shield>0&&b.shield>0&&a.slow===0&&e.shield===0&&e.slow>elapsed;
 out.fx=fx.some(q=>q.type==='bastionRepairLink'&&q.tx===79.1&&q.wallH===4);
 reset(20);const partial=cast();out.cap=w.hp===400&&partial>first;
 reset(0);const full=cast();out.full=w.hp===400&&full>partial&&!fx.some(q=>q.type==='bastionRepairLink');
 reset();walls.push({x:76.5,y:79,w:.4,h:2,kind:'stone'});indexWalls();const blocked=cast();out.blocked=w.hp===200&&Math.abs(blocked-full)<1e-7;
 reset();w.owner=e;const other=cast();out.ownership=w.hp===200&&Math.abs(other-full)<1e-7;
 reset();w.destroyed=true;indexWalls();const dead=cast();out.destroyed=w.hp===200&&Math.abs(dead-full)<1e-7;
 reset();w.until=elapsed;const expired=cast();out.expired=w.hp===200&&Math.abs(expired-full)<1e-7;
 reset();p.structure=0;cast();out.noResource=w.hp===200&&p.structure===0&&a.shield===0;
 reset();p.hp=stats(p).max;p.poison=p.slow=0;out.ai=aiSkill(p,e)&&p.cast?.k===2;
 return out;
}};`;
assert.ok(src.includes(marker));
const make=new Function(src.slice(0,src.indexOf('module.exports=')).replace(marker,probe)+'\nreturn createQA;')();
const r=make(html).probe();assert.ok(Object.values(r).every(Boolean),JSON.stringify(r));console.log(JSON.stringify(r));

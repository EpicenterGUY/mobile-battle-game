// Executed inside the fixed F-01 probe, before input. Only test globals are wrapped.
const horizon=k===2?360:cast==='B'?120:240;
const trace=[],live=new Map(),originalHit=hit;
const actor=x=>x===a?id:x===b?'enemy':x===c?'ally':x?.hero!=null?HERO[x.hero]?.id:'unknown';
const emit=(kind,source,target,...data)=>trace.push([t,kind,source,target,...data]);
let serial=0, core, last=-1, pending=[], completed=false;
const denial=k>=0?b291SkillReason(a,k):null;
let prev=[a,b,c].map(sample), wallHp=walls[0]?.hp;
hit=function(source,target,...args){
 const before=target.hp, result=originalHit.call(this,source,target,...args);
 if(target.hp!==before)emit('damage',actor(source),actor(target),before-target.hp);
 return result;
};
const launchHook=fire;
fire=function(owner,...args){
 const n=launch.length,v=launchHook.call(this,owner,...args);
 if(launch.length>n){
  const s=shots.at(-1);
  live.set(s,++serial);
  emit('launch',actor(owner),'trajectory',serial,...launch.at(-1).slice(1));
 }
 return v;
};
function observe(){
 const now=new Set([...shots,...heroFields]);
 for(const obj of now)if(!live.has(obj)){
  live.set(obj,++serial);
  emit(shots.includes(obj)?'shot':'field',actor(obj.a??obj.owner),obj.type||'trajectory',serial,
       obj.x,obj.y,obj.r,obj.vx,obj.vy);
 }
 for(const [obj,i] of live)if(!now.has(obj)){
  emit('end',actor(obj.a??obj.owner),'object',i,obj.x,obj.y);
  live.delete(obj);
 }
 for(const [i,x] of [a,b,c].entries()){
  const r=sample(x);
  if(r[4]!==prev[i][4])emit('hp','state',actor(x),r[4]-prev[i][4]);
  for(const j of [5,6,7,8,9,10,11,12,13,14,15,24]){
   if(!!r[j]!==!!prev[i][j])emit('status','state',actor(x),j,r[j]||0);
  }
  prev[i]=r;
 }
 if(wallHp!==undefined&&wallHp!==(walls[0]?.hp??0)){
  const hp=walls[0]?.hp??0;emit('cover','state','wall',wallHp-hp);wallHp=hp;
 }
 pending=[];
 if(live.size)pending.push(['live',...live.values()]);
 for(const key of ['castTime','attack','dash','b207Pending','b207DrawAt','b289Gate','mlShot'])
  if(typeof a[key]==='number'?a[key]>0:!!a[key])pending.push(key);
 if(a.skillQueue?.length)pending.push('skillQueue');
 if(bQVolleyActive(a))pending.push('volley');
 if(trace.at(-1)?.[0]===t||pending.length)last=t;
}

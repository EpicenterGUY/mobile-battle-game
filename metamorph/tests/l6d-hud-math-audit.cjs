// Exercise the installed HUD bundle against original display expressions.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
const iife=read('.vite-stage/hud/origin-hud.js'),dist=read('dist/ui/hud.js'),legacy=read('ui/hud.js');
assert.ok(dist.includes(iife),'compiled HUD missing from installed runtime');
const typed=new Function(iife+'\nreturn OriginHudMath;')();
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const formulas={
 clock:"String(Math.floor(elapsed/60)).padStart(2,'0')+':'+String(Math.floor(elapsed%60)).padStart(2,'0')",
 health:"clamp(me.hp/s.max*100,0,100)+'%'",
 cooldown:"Math.round(clamp((me.cd[i]-elapsed)/(C[me.char].cd[i]*(me.mut[i]===4?1.25:1)),0,1)*100)+'%'",
 skill:"me.cd[i]>elapsed?(me.cd[i]-elapsed).toFixed(1):'QWER'[i]",
 dps:"duration=labStartAt===null?0:Math.max(1,(foe.alive&&me.alive?elapsed:labLastHitAt??elapsed)-labStartAt),dps=labTrial?(labHPDamage+labShieldDamage)/20:duration?(labHPDamage+labShieldDamage)/duration:0"
};
for(const [key,expression] of Object.entries(formulas))assert.ok(legacy.includes(expression),key+' legacy formula changed');
for(const name of ['clockText','healthWidth','cooldownWidth','skillClock','labDps'])assert.ok(dist.includes('OriginHudMath.'+name+'('),'missing live call '+name);
const clock=new Function('elapsed','return '+formulas.clock);
const health=new Function('me','s','clamp','return '+formulas.health);
const cool=new Function('me','elapsed','C','i','clamp','return '+formulas.cooldown);
const skill=new Function('me','elapsed','i','return '+formulas.skill);
const dps=new Function('labStartAt','labLastHitAt','elapsed','foe','me','labTrial','labHPDamage','labShieldDamage','let '+formulas.dps+';return dps;');
let count=0;
for(const t of [0,.1,59.99,60,60.5,119.99,120,599.9,600,3600]){assert.equal(typed.clockText(t),clock(t));count++}
for(const hp of [-10,0,1,49.5,50,100,101,300])for(const max of [1,50,100,250,500]){assert.equal(typed.healthWidth(hp,max,clamp),health({hp},{max},clamp));count++}
for(const elapsed of [0,1,15,60])for(const delta of [-10,-.1,0,.01,.1,1,5,10,60])for(const base of [1,5,10,45])for(const mut of [undefined,0,4])for(const i of [0,1,2,3]){
 const cd=elapsed+delta,me={cd:Array(4).fill(cd),char:0,mut:Array(4).fill(mut)},C=[{cd:Array(4).fill(base)}];
 assert.equal(typed.cooldownWidth(cd,elapsed,base,mut,clamp),cool(me,elapsed,C,i,clamp));count++;
 assert.equal(typed.skillClock(cd,elapsed,i),skill(me,elapsed,i));count++;
}
for(const start of [null,0,5])for(const last of [null,undefined,0,15])for(const elapsed of [0,5,20,60])for(const alive of [false,true])for(const trial of [false,true])for(const hp of [0,10,150])for(const shield of [0,25]){
 assert.equal(typed.labDps(start,last,elapsed,alive,trial,hp,shield),dps(start,last,elapsed,{alive},{alive:true},trial,hp,shield));count++;
}
assert.equal(count,4658);
console.log('L6d compiled HUD: '+count+' presentation comparisons PASS');

// B296 common-pose diagnostic only. No runtime code is changed.
// Usage: node breach/tests/gait_common_math.cjs [path/to/index.html]
// Run against a trusted local checkout. Extracts initial profiles (27), not
// the resolved 70-person roster, and evaluates the two original pose functions.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const src = fs.readFileSync(process.argv[2] || path.join(__dirname,'../index.html'),'utf8');
const arrays = ['GAIT','STANCES','RETREAT_STYLE','LOCOMOTION'].map(name => {
  const match = src.match(new RegExp('const '+name+'=\\[[\\s\\S]*?\\n\\];'));
  assert.ok(match, 'missing initial profile: '+name);
  return match[0];
});
function section(start,end){
  const a=src.indexOf(start), b=src.indexOf(end,a);
  assert.ok(a>=0 && b>a, 'source layout changed: '+start);
  return src.slice(a,b);
}
const leg=section('function legPose(', 'function legacyBodyPose(');
const legacy=section('function legacyLegPose(', '// Visual reload phases');
const needle='backX=plant+a.face*';
assert.equal(legacy.split(needle).length,2,'candidate no longer applies uniquely');
const candidate=legacy.replace(needle,'backX=plant*(1-stride)+a.face*');
function load(code){
  return vm.runInNewContext(
    'const clamp=(v,l,h)=>Math.max(l,Math.min(h,v)),lerp=(a,b,t)=>a+(b-a)*t,reduceMotion=false;\n'+
    arrays.join('\n')+'\n'+leg+code+'\n({legPose,LOCOMOTION,GAIT});',
    Object.create(null),{timeout:1000});
}
const before=load(legacy), after=load(candidate);
function pair(f,hero,stride,phase,retreat,dir,idle=false){
  const a={hero,vx:idle?0:220*stride*dir,moveFace:dir,face:retreat?-dir:dir,walk:phase,ground:true};
  const b={idle,stride,retreat,brake:0,up:0,hip:-22,hipX:0,
    loco:{v:{brake:0,crouch:0},p:f.LOCOMOTION[hero],land:0,turn:0,move:dir}};
  return [f.legPose(a,b,0),f.legPose(a,b,1)];
}
function measure(f,hero,stride){
  const values=Array.from({length:72},(_,i)=>{
    const [a,b]=pair(f,hero,stride,i*Math.PI*2/72,1,1);
    return b.x-a.x;
  });
  return [Math.min(...values),Math.max(...values)].map(v=>+v.toFixed(2));
}
function crossed(range){return range[0]<-1.5 && range[1]>1.5;}
const counts={}, examples=[];
for(const stride of [1,.85,.65]){
  let original=0, trial=0;
  for(let hero=0;hero<before.GAIT.length;hero++){
    original+=Number(crossed(measure(before,hero,stride)));
    trial+=Number(crossed(measure(after,hero,stride)));
    for(const dir of [-1,1]) for(let i=0;i<72;i++){
      const phase=i*Math.PI*2/72;
      // The candidate must preserve steady forward and idle poses exactly.
      for(const [gait,idle] of [[stride,false],[0,true]]){
        const a=pair(before,hero,gait,phase,0,dir,idle);
        const b=pair(after,hero,gait,phase,0,dir,idle);
        assert.equal(JSON.stringify(a),JSON.stringify(b));
      }
    }
  }
  counts[stride]={original,trial};
  for(const [hero,id] of [[12,'vantage'],[17,'aurora'],[14,'orbit'],[19,'vector'],[18,'reaper']])
    examples.push({id,stride,original:measure(before,hero,stride),trial:measure(after,hero,stride)});
}
console.log(JSON.stringify({
  scope:'initial profile synthetic pose grid; no physics, final rig, Canvas, or actual input',
  initialProfiles:before.GAIT.length,phaseSamples:72,counts,examples,
  caveat:'Trial is not a runtime patch or a quality pass; low-stride and remaining failures need driven validation.'
},null,2));

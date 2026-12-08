// L6b: byte-preserving bridge except the explicitly compiled math boundary.
import {readFile,writeFile,copyFile,mkdir,rm,readdir,lstat} from 'node:fs/promises';
import {resolve,dirname,join,relative} from 'node:path';
import {fileURLToPath} from 'node:url';
import assert from 'node:assert/strict';
const root=fileURLToPath(new URL('../',import.meta.url));
const stage=join(root,'.vite-stage'),pub=join(stage,'public'),dist=join(root,'dist');
const sw=await readFile(join(root,'sw.js'),'utf8');
const raw=sw.match(/const ASSETS=\[([^\]]+)\]\.map\(/)?.[1];
assert.ok(raw,'precache list format changed');
assert.match(raw,/^\s*'[A-Za-z0-9_./-]+'(?:\s*,\s*'[A-Za-z0-9_./-]+')*\s*$/);
const assets=[...raw.matchAll(/'([^']+)'/g)].map(m=>m[1]).concat('sw.js');
assert.equal(new Set(assets).size,assets.length,'duplicate asset');
for(const p of assets){
  assert.ok(!p.startsWith('/')&&!p.split('/').some(x=>!x||x==='.'||x==='..'),'invalid asset '+p);
  assert.ok((await lstat(join(root,p))).isFile(),'non-file asset '+p);
}
async function files(dir,base=dir){
  const out=[];
  for(const e of await readdir(dir,{withFileTypes:true})){
    const p=join(dir,e.name);
    if(e.isDirectory())out.push(...await files(p,base));
    else {assert.ok(e.isFile(),'unexpected file type '+p);out.push(relative(base,p).replaceAll('\\','/'))}
  }
  return out;
}
async function compiledMath(){
  const code=await readFile(join(stage,'math/origin-math.js'),'utf8');
  // Preserve the legacy classic global API and read runtime dependencies at call time.
  return "'use strict';\n"+code+"\n"+[
    "function joystickVector(x,y,wasActive,mode='full'){return OriginMath.joystickVector(x,y,wasActive,mode,JOY_ENTER,JOY_EXIT,clamp)}",
    "function directSlide(x,y,dx,dy,isBlocked){return OriginMath.directSlide(x,y,dx,dy,isBlocked)}",
    "function qualityScale(w,h,dpr,quality=renderQuality){return OriginMath.qualityScale(w,h,dpr,quality,QUALITY_PRESETS)}",
  ].join('\n')+'\n';
}
async function compiledInput(){
  const code=await readFile(join(stage,'input/origin-input.js'),'utf8');
  let source=await readFile(join(root,'ui/combat-input.js'),'utf8');
  function replaceExact(from,to){
    assert.equal(source.split(from).length,2,'input boundary changed: '+from);
    source=source.replace(from,()=>to);
  }
  replaceExact("function dragPoint(p,dx,dy,reach,k=aimTouch?.k??aim){let m=Math.hypot(dx,dy),distance=skillReach(p,k)*Math.min(1,m/Math.max(1,reach));return {x:clamp(p.x+dx/(m||1)*distance,.5,W-.5),y:clamp(p.y+dy/(m||1)*distance,.5,W-.5)}}",
    "function dragPoint(p,dx,dy,reach,k=aimTouch?.k??aim){return OriginInputGeometry.dragPoint(p,dx,dy,reach,skillReach(p,k),W,clamp)}");
  replaceExact("function dragIntent(q,dx,dy){const m=Math.hypot(dx,dy);return q.moved?(m<=q.cancel?'cancel':'cast'):m>=q.enter?'cast':'tap'}",
    "function dragIntent(q,dx,dy){return OriginInputGeometry.dragIntent(q,dx,dy)}");
  replaceExact("reach:Math.max(48,size*1.05),enter:clamp(size*.13,6,9),cancel:clamp(size*.09,4,6)",
    "...OriginInputGeometry.dragThresholds(size,clamp)");
  assert.ok(source.startsWith("'use strict';"));
  return "'use strict';\n"+code+"\n"+source;
}
async function compiledHud(){
  const code=await readFile(join(stage,'hud/origin-hud.js'),'utf8');
  let source=await readFile(join(root,'ui/hud.js'),'utf8');
  function replaceExact(from,to){
    assert.equal(source.split(from).length,2,'HUD boundary changed: '+from);
    source=source.replace(from,()=>to);
  }
  replaceExact("String(Math.floor(elapsed/60)).padStart(2,'0')+':'+String(Math.floor(elapsed%60)).padStart(2,'0')","OriginHudMath.clockText(elapsed)");
  replaceExact("clamp(me.hp/s.max*100,0,100)+'%'","OriginHudMath.healthWidth(me.hp,s.max,clamp)");
  replaceExact("Math.round(clamp((me.cd[i]-elapsed)/(C[me.char].cd[i]*(me.mut[i]===4?1.25:1)),0,1)*100)+'%'","OriginHudMath.cooldownWidth(me.cd[i],elapsed,C[me.char].cd[i],me.mut[i],clamp)");
  replaceExact("me.cd[i]>elapsed?(me.cd[i]-elapsed).toFixed(1):'QWER'[i]","OriginHudMath.skillClock(me.cd[i],elapsed,i)");
  replaceExact("duration=labStartAt===null?0:Math.max(1,(foe.alive&&me.alive?elapsed:labLastHitAt??elapsed)-labStartAt),dps=labTrial?(labHPDamage+labShieldDamage)/20:duration?(labHPDamage+labShieldDamage)/duration:0","dps=OriginHudMath.labDps(labStartAt,labLastHitAt,elapsed,foe.alive&&me.alive,!!labTrial,labHPDamage,labShieldDamage)");
  assert.ok(source.startsWith("'use strict';"));
  return "'use strict';\n"+code+"\n"+source;
}
if(process.argv[2]==='stage'){
  await rm(stage,{recursive:true,force:true});
  await mkdir(pub,{recursive:true});
  for(const p of assets){const dst=join(pub,p);await mkdir(dirname(dst),{recursive:true});await copyFile(join(root,p),dst)}
  await writeFile(join(stage,'bridge.mjs'),"export const originBuildStage = 'L6a';\n");
  console.log('L6a staged '+assets.length+' runtime assets, no source rewrite');
}else if(process.argv[2]==='install-math'){
  await writeFile(join(dist,'core/math.js'),await compiledMath());
  console.log('L6b installed compiled TypeScript math as the classic-script runtime');
}else if(process.argv[2]==='install-input'){
  await writeFile(join(dist,'ui/combat-input.js'),await compiledInput());
  console.log('L6c installed compiled TypeScript input geometry in the runtime');
}else if(process.argv[2]==='install-hud'){
  await writeFile(join(dist,'ui/hud.js'),await compiledHud());
  console.log('L6d installed compiled TypeScript HUD calculations in the runtime');
}else if(process.argv[2]==='verify'){
  assert.deepEqual((await files(dist)).sort(),[...assets,'vite-bridge.mjs'].sort(),'unexpected/missing build files');
  let bytes=0;
  for(const p of assets){
    const a=p==='core/math.js'?Buffer.from(await compiledMath()):p==='ui/combat-input.js'?Buffer.from(await compiledInput()):p==='ui/hud.js'?Buffer.from(await compiledHud()):await readFile(join(root,p));
    const b=await readFile(join(dist,p));assert.deepEqual(b,a,'asset changed '+p);bytes+=b.length;
  }
  const {originBuildStage}=await import(new URL('../dist/vite-bridge.mjs',import.meta.url));
  assert.equal(originBuildStage,'L6a');
  console.log('L6d verified '+(assets.length-3)+' identical assets + compiled math/input/HUD; '+bytes+' bytes; ESM probe PASS');
}else throw Error('stage, install-math, install-input, install-hud or verify required');

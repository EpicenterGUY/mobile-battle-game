// L2: compare original A12 and extracted functions over deterministic cases.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),{execFileSync}=require('node:child_process');
const root=path.resolve(__dirname,'..'),base='70e81632b5b09340acbc83338da08712ebad038d';
const original=execFileSync('git',['show',base+':metamorph/index.html'],{cwd:root,encoding:'utf8',maxBuffer:8*1024*1024});
const old=original.slice(original.indexOf('function joystickVector('),original.indexOf('const QUALITY_PRESETS='))+original.match(/function qualityScale\([^\n]+/)[0];
const context="const JOY_ENTER=.09, JOY_EXIT=.05, QUALITY_PRESETS={low:[1,1000000],standard:[1.85,2400000],high:[2.5,4200000]}, renderQuality='standard';const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));\n";
const make=src=>new Function(context+src+'\nreturn {joystickVector,directSlide,qualityScale};')();
const target=process.argv[2]||'core/math.js';
assert.ok(['core/math.js','dist/core/math.js'].includes(target),'unsupported math audit target');
const a=make(old),b=make(fs.readFileSync(path.join(root,target),'utf8'));
let count=0;
for(const x of [0,.049,.05,.051,.089,.09,.091,.5,1,-.3,Infinity,NaN])for(const y of [0,.05,.1,-.4])for(const active of [false,true])for(const mode of ['full','analog']){assert.deepEqual(b.joystickVector(x,y,active,mode),a.joystickVector(x,y,active,mode));count++;}
for(const x of [-.4,0,.4])for(const y of [-.4,0,.4])for(const dx of [-1,-.1,0,.1,1])for(const dy of [-1,-.1,0,.1,1])for(const blocked of [()=>false,(x,y)=>x>.45,(x,y)=>x*x+y*y>.5,()=>true]){assert.deepEqual(b.directSlide(x,y,dx,dy,blocked),a.directSlide(x,y,dx,dy,blocked));count++;}
for(const w of [0,411,900,1280,3840])for(const h of [0,411,800,2160])for(const dpr of [0,1,1.5,2,3,4])for(const q of [undefined,'low','standard','high','unknown']){assert.equal(b.qualityScale(w,h,dpr,q),a.qualityScale(w,h,dpr,q));count++;}
assert.equal(count,1692);
console.log('L2 original vs '+target+': '+count+' deterministic cases PASS');

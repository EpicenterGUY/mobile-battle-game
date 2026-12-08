// Compare the actual built IIFE functions and installed boundary with legacy geometry.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
const legacy=fs.readFileSync(path.join(root,'ui/combat-input.js'),'utf8');
const compiled=fs.readFileSync(path.join(root,'dist/ui/combat-input.js'),'utf8');
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
function extract(s,name){const line=s.split('\n').find(l=>l.startsWith('function '+name+'('));assert.ok(line,name);return line}
const iife=fs.readFileSync(path.join(root,'.vite-stage/input/origin-input.js'),'utf8');
assert.ok(compiled.includes(iife),'compiled input missing from actual runtime');
const make=s=>new Function('const W=768,clamp=(v,a,b)=>Math.max(a,Math.min(b,v));let range=10;const skillReach=()=>range;let aim=0,aimTouch=null;\n'+s+'\nreturn {dragPoint,dragIntent,setRange:r=>range=r};')();
const a=make(extract(legacy,'dragPoint')+'\n'+extract(legacy,'dragIntent'));
const b=make(iife+'\n'+extract(compiled,'dragPoint')+'\n'+extract(compiled,'dragIntent'));
const typed=new Function(iife+'\nreturn OriginInputGeometry;')();
let points=0,intents=0,thresholds=0;
for(const p of [{x:.5,y:.5},{x:767.5,y:767.5},{x:300,y:400}])for(const dx of [-100,-10,0,10,100])for(const dy of [-100,-10,0,10,100])for(const reach of [0,1,48,90])for(const range of [0,3,10,40]){
 a.setRange(range);b.setRange(range);
 assert.deepEqual(b.dragPoint(p,dx,dy,reach,0),a.dragPoint(p,dx,dy,reach,0));points++;
}
for(const moved of [false,true])for(const cancel of [4,6])for(const enter of [6,9])for(const dx of [-9,-6,-4,0,4,6,9])for(const dy of [-9,-6,-4,0,4,6,9]){
 const q={moved,cancel,enter};assert.equal(b.dragIntent(q,dx,dy),a.dragIntent(q,dx,dy));intents++;
}
for(const size of [0,24,32,44,48,60,80,120,240]){
 assert.deepEqual(typed.dragThresholds(size,clamp),{reach:Math.max(48,size*1.05),enter:clamp(size*.13,6,9),cancel:clamp(size*.09,4,6)});thresholds++;
}
assert.equal(points,1200);assert.equal(intents,392);assert.equal(thresholds,9);
console.log('L6c compiled input: '+(points+intents+thresholds)+' geometry conditions PASS ('+points+'/'+intents+'/'+thresholds+')');

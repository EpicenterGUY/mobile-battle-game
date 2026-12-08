// Compare the retained inline shotVisual with A12, independent of browser globals.
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{execFileSync}=require('node:child_process');
const root=path.resolve(__dirname,'..');
const original=execFileSync('git',['show','70e81632b5b09340acbc83338da08712ebad038d:metamorph/index.html'],{cwd:root,encoding:'utf8',maxBuffer:4*1024*1024});
const candidate=fs.readFileSync(path.join(root,'index.html'),'utf8');
function extract(s){const a=s.indexOf('function shotVisual(s){'),b=s.indexOf(s.includes('// L5F: projectile visual rendering')?'// L5F: projectile visual rendering':'// Compact screen-space projectile signatures',a);assert.ok(a>=0&&b>a);return s.slice(a,b)}
function make(s){return new Function('let renderAlpha=1;const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));'+extract(s)+'return (s,alpha)=>{renderAlpha=alpha;return shotVisual(s)};')()}
const base=make(original),next=make(candidate);
let count=0;
for(const angle of [0,.8,2.5,-1.4])for(const alpha of [0,.5,1])for(const style of ['arrow','bullet','sniper','orb','rune']){
 const ux=Math.cos(angle),uy=Math.sin(angle),m={x:ux-uy*.3,y:uy+ux*.3,sx:0,sy:0,ux,uy,advance:1};
 for(const mode of ['projectile','straightArrow','cassianStraight','physicalBasic','cassianClose','ray']){
  const s={muzzle:{...m},style,visualChar:12,x:ux*4,y:uy*4,prevX:ux*2,prevY:uy*2,tx:ux*9,ty:uy*9,t:.11,life:.4};
  if(mode!=='ray')s[mode]=true;
  const before=JSON.stringify(s),v=base(s,alpha),w=next(s,alpha);
  const label=JSON.stringify({angle,alpha,style,mode,v,w});
  assert.ok(v&&[v.x,v.y,v.angle,v.travel,v.fade].every(Number.isFinite),label);
  assert.equal(JSON.stringify(s),before,label);assert.deepEqual(w,v,label);
  assert.ok(w.travel>=0&&w.fade>=0&&w.fade<=1,label);count++;
 }
}
assert.equal(count,360);
console.log('L5f: '+count+' isolated original/candidate shot interpolation cases PASS');

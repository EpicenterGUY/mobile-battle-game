// Run: node metamorph/tests/a1-fx-audit.cjs
// Canvas call trace only; not pixel or actual combat approval.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
new Function([...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)].find(m=>m[1].trim())[1]);
const fxSource=html.includes('<script src="./render/skill-fx.js"></script>')?fs.readFileSync(path.join(__dirname,'../render/skill-fx.js'),'utf8'):html;
const start=fxSource.indexOf('function originPhase1Finish('),end=fxSource.indexOf('// Distinct mutation tier marks',start);
assert.ok(start>=0&&end>start);
const src=fxSource.slice(start,end),unique=new Set();let samples=0;
for(const quality of ['low','standard','high']){
 const fn=new Function('renderQuality','fxTheme','vfxLine','clamp','TAU',src+'return originPhase1Finish')(quality,()=>['#000','#fff'],(g,p,c,w)=>{assert.ok(p.every(a=>a.every(Number.isFinite))&&w>0);g.record.push(['line',p])},(v,a,b)=>Math.min(b,Math.max(a,v)),2*Math.PI);
 for(let char=0;char<4;char++)for(let k=0;k<4;k++)for(const kind of ['impact','contact','field','cue'])for(const u of [0,.25,.5,.9,1]){
  let depth=0;const finite=(...a)=>assert.ok(a.every(Number.isFinite));
  const g={record:[],globalAlpha:1,save(){depth++},restore(){depth--},rotate:finite,translate:finite,beginPath(){},arc(x,y,r,a,b){finite(x,y,r,a,b);assert.ok(r>=0);this.record.push(['arc',r,a,b])},moveTo:finite,lineTo:finite,fill(){},stroke(){}};
  fn(g,{char,k},100,u,'#aaa',kind,.3);
  assert.equal(depth,0);assert.equal(g.record.length>0,u<1);
  if(quality==='standard'&&kind==='impact'&&u===.5)unique.add(JSON.stringify(g.record));
  samples++;
 }
}
assert.equal(samples,960);assert.equal(unique.size,16);
console.log(JSON.stringify({samples,distinct:unique.size,scope:'mock Canvas calls'}));

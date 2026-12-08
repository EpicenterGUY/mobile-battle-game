// L3: original vs extracted joystick binding, settings and cleanup.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),{execFileSync}=require('node:child_process');
const root=path.resolve(__dirname,'..'),base='4286357b844c3bc8e440a560938291675bffadc0';
const html=execFileSync('git',['show',base+':metamorph/index.html'],{cwd:root,encoding:'utf8',maxBuffer:8*1024*1024});
const start=html.indexOf('function resetJoy(){'),end=html.indexOf("$('zoomOut').onclick=",start);
assert.ok(start>=0&&end>start);
const math=fs.readFileSync(path.join(root,'core/math.js'),'utf8');
const moduleCode=fs.readFileSync(path.join(root,'ui/joystick.js'),'utf8');
const prefix=String.raw` 
const trace=[],els=new Map(),store={};let captureOK=true,overlay=false,inspect=false,running=true,labPaused=false,elapsed=12;
let joyOriginMode='fixed',joySpeedMode='full',attackMode='continuous',joyId=null,joyVec=null,joyAnchor=null;
let me={alive:true,x:4,y:5,goal:{x:9},route:[1],coverTarget:1,attackChaseUntil:9};
const JOY_ENTER=.09,JOY_EXIT=.05,clamp=(v,a,b)=>Math.min(b,Math.max(a,v));
function emitter(id){return {value:'',style:{},listeners:{},addEventListener(type,fn){(this.listeners[type]??=[]).push(fn);trace.push(id+':'+type)},emit(type,e={}){for(const fn of this.listeners[type]||[])fn(e)}}}
function $(id){if(!els.has(id))els.set(id,emitter(id));return els.get(id)}
const doc=emitter('document'),document=doc,window=emitter('window'),global=emitter('global');
const addEventListener=(type,fn)=>global.addEventListener(type,fn);
$('joy').getBoundingClientRect=()=>({left:0,top:0,width:100,height:100});
function capturePointer(el,id){trace.push('capture:'+id);return captureOK}
function releasePointer(el,id){trace.push('release:'+id)}
function skillInspectOpen(){return inspect}
function closeSkillInspect(){inspect=false;trace.push('closeInspect')}
function combatOverlayOpen(){return overlay}
function resetAttackHold(){trace.push('attackReset')}
function resetCombatPointers(){trace.push('combatReset');resetJoy()}
const localStorage={setItem(k,v){store[k]=v}};
function snapshot(){return JSON.parse(JSON.stringify({joyId,joyVec,joyAnchor,origin:joyOriginMode,speed:joySpeedMode,attack:attackMode,knob:$('joyKnob').style.transform,me,store,trace}))}
function e(id,x,y){return {button:0,pointerId:id,clientX:x,clientY:y,preventDefault(){}}}
`;
const suffix=String.raw`
const out=[snapshot()];
function snap(){out.push(snapshot())}
$('joy').emit('pointerdown',e(1,80,50));snap();
$('joy').emit('pointermove',e(2,0,0));snap();
$('joy').emit('pointermove',e(1,50,80));snap();
$('joy').emit('pointerup',e(2,0,0));snap();
$('joy').emit('pointercancel',e(1,0,0));snap();
$('joyOriginMode').value='touch';$('joySpeedMode').value='analog';$('attackMode').value='hold';$('joyOriginMode').onchange();snap();
$('joy').emit('pointerdown',e(3,50,50));$('joy').emit('pointermove',e(3,60,50));snap();
$('joy').emit('lostpointercapture',e(3,0,0));snap();
captureOK=false;$('joy').emit('pointerdown',e(4,50,50));snap();captureOK=true;
overlay=true;$('joy').emit('pointerdown',e(5,50,50));snap();overlay=false;
$('joy').emit('pointerdown',e(6,50,50));global.emit('blur');snap();
$('joy').emit('pointerdown',e(7,50,50));document.hidden=true;document.emit('visibilitychange');snap();
$('joy').emit('pointerdown',e(8,50,50));window.emit('pagehide');snap();
return out;
`;
const run=src=>new Function(prefix+'\n'+math+'\n'+src+'\n'+suffix)();
const a=run(html.slice(start,end)),b=run(moduleCode+'\nbindOriginJoystick();');
assert.deepEqual(b,a);
assert.equal(b[1].joyId,1);assert.equal(b[1].joyVec.power,1);
assert.deepEqual(b[2].joyVec,b[1].joyVec);
assert.equal(b[5].joyId,null);
assert.equal(JSON.parse(b[6].store['metamorph.controls']).attack,'hold');
assert.ok(b[7].joyVec.power>0&&b[7].joyVec.power<1);
for(const i of [8,9,10,11,12,13])assert.equal(b[i].joyId,null);
console.log('L3 original vs extracted: '+b.length+' joystick/settings/cleanup snapshots PASS');

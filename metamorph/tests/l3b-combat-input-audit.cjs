// L3b: original vs extracted combat input, mocked events (not physical touch).
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),{execFileSync}=require('node:child_process');
const root=path.resolve(__dirname,'..'),base='f98d586ad4a3d02916575c01d2284c8249ba60b4';
const html=execFileSync('git',['show',base+':metamorph/index.html'],{cwd:root,encoding:'utf8',maxBuffer:8*1024*1024});
const i=html.indexOf('function clearInput(p=me)'),j=html.indexOf('function ui(){',i),k=html.indexOf('function attackPress(e)'),l=html.indexOf('for(let i=0;i<4;i++){const h=WAVE9',k);
assert.ok(i>=0&&i<j&&j<k&&k<l);
const target=process.argv[2]||'ui/combat-input.js';
assert.ok(['ui/combat-input.js','dist/ui/combat-input.js'].includes(target),'unsupported input audit target');
const extracted=fs.readFileSync(path.join(root,target),'utf8');
const prefix=String.raw`
const trace=[],els=new Map(),listeners={};let running=true,labPaused=false,aim=-1,aimTouch=null,aimHover=null,attackPointer=null,joyId=null,joyVec=null,attackMode='hold',captureOK=true,overlay=false,inspect=false;
let me={alive:true,x:5,y:6,inputGrace:null,goal:{x:9},route:[1],target:1,attackChaseUntil:5},W=768;
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v));
function node(){return {dataset:{},listeners:{},addEventListener(k,f){(this.listeners[k]??=[]).push(f)},emit(k,e){for(const f of this.listeners[k]||[])f(e)},getBoundingClientRect(){return {width:60,height:60,left:0,top:0}},click(){trace.push('click')}}}
function $(id){if(!els.has(id))els.set(id,node());return els.get(id)}
function addEventListener(k,f){listeners[k]=f}
function skillInspectOpen(){return inspect}function openSkillInspect(i){inspect=true;trace.push(['inspect',i])}function closeSkillInspect(){inspect=false;trace.push('close')}
function combatOverlayOpen(){return overlay}function capturePointer(b,id){trace.push(['capture',id]);return captureOK}function releasePointer(b,id){trace.push(['release',id])}
function resetJoy(){joyId=null}function attack(){trace.push('attack')}function guard(){trace.push('guard')}function tactic(){trace.push('tactic')}function stop(){trace.push('stop')}function map(){trace.push('map')}function collect(){trace.push('collect')}function cycleStance(){trace.push('stance')}function useScan(){trace.push('scan')}function startFacility(){trace.push('facility')}function tell(s){trace.push(s)}
function selfSkill(p,i){return i===1}function skillReach(){return 10}
function ev(id,x=0,y=0,type='touch'){return {button:0,pointerId:id,clientX:x,clientY:y,pointerType:type,preventDefault(){}}}
`;
const suffix=String.raw`
skillReady=()=>true;selectSkill=i=>trace.push(['select',i]);beginAim=i=>{aim=i;trace.push(['begin',i])};commitAim=(i,p)=>{aim=-1;trace.push(['commit',i,p.x,p.y]);return true};
const out=[];const button=node();bindSkillButton(button,0);
function snap(){out.push(JSON.parse(JSON.stringify({trace,aim,attackPointer,held:$('attack').dataset.held,touch:aimTouch&&{id:aimTouch.id,moved:aimTouch.moved,at:aimTouch.at}})))}
button.emit('pointerdown',ev(1));button.emit('pointerup',ev(1));snap();
button.emit('pointerdown',ev(2));button.emit('pointermove',ev(2,40));button.emit('pointerup',ev(2,40));snap();
button.emit('pointerdown',ev(3));button.emit('pointermove',ev(3,40));button.emit('pointerup',ev(3,1));snap();
button.emit('pointerdown',ev(4));button.emit('pointercancel',ev(4));snap();
$('attack').emit('pointerdown',ev(5));snap();$('attack').emit('pointerup',ev(99));snap();$('attack').emit('pointerup',ev(5));snap();
aim=0;$('attack').emit('pointerdown',ev(6));$('attack').emit('pointercancel',ev(6));snap();aim=-1;
captureOK=false;$('attack').emit('pointerdown',ev(7));snap();captureOK=true;
for(const key of ['q','w','e','r','a','d','f','b','t','s','m','c','g','h','i','q','Escape'])listeners.keydown({key});snap();
return out;
`;
const run=src=>new Function(prefix+'\n'+src+'\n'+suffix)();
const a=run(html.slice(i,j)+html.slice(k,l)),b=run(extracted+'\nbindOriginCombatControls();');
assert.deepEqual(b,a);
assert.equal(b.length,10);assert.ok(b[0].trace.some(v=>Array.isArray(v)&&v[0]==='select'));
assert.ok(b[1].trace.some(v=>Array.isArray(v)&&v[0]==='commit'));
assert.equal(b[4].attackPointer,5);assert.equal(b[5].attackPointer,5);assert.equal(b[6].attackPointer,null);
assert.equal(b[9].aim,-1);console.log('L3b original vs '+target+': '+b.length+' combat input snapshots PASS');

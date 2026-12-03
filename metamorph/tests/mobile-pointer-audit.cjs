const fs=require('node:fs');
const path=require('node:path');
function audit(source){
const pick=(name,next)=>{const a=source.indexOf('function '+name+'(');if(a<0)throw Error(name);const b=next?source.indexOf(next,a):source.indexOf('\n',a);if(b<0)throw Error('end '+name);return source.slice(a,b)};
const code=[pick('clearInput'),pick('cancelDrag'),pick('abortAim'),pick('resetAttackHold'),pick('resetCombatPointers'),pick('resetJoy','function joystick('),pick('stop'),pick('map'),pick('attack'),pick('guard'),pick('tactic'),pick('skillReady')].join('\n');
return new Function('check',code+String.raw`
let attackPointer=null,elapsed=10,aim=2,aimHover={x:1},joyId=8,joyVec={active:true},joyAnchor={x:0},running=true,labPaused=false,pendingChoice=null,me={alive:true,x:4,y:5,goal:{x:9},route:[],target:{alive:true},coverTarget:{},inputGrace:{k:2},cast:{kind:'skill',k:1},cd:[0,0,0,0],lock:0},released=[],draws=0;
const elems={attack:{dataset:{},hasPointerCapture:()=>true,releasePointerCapture:id=>released.push(id)},joy:{hasPointerCapture:()=>true,releasePointerCapture:id=>released.push(id)},joyKnob:{style:{transform:'held'}},mapOverlay:{hidden:true},panel:{hidden:true},largeMap:{}};
const $=id=>elems[id];const releasePointer=(el,id)=>{if(el?.hasPointerCapture?.(id))el.releasePointerCapture(id)};const combatOverlayOpen=()=>!elems.mapOverlay.hidden||!elems.panel.hidden;const skillInspectOpen=()=>false;const closeSkillInspect=()=>{};const drawMap=()=>draws++;const tell=()=>{};const comboReason=()=>{};const labComboRun=null;const cancelAction=()=>{};const stats=()=>({max:100});
let aimTouch={id:9,button:{hasPointerCapture:()=>true,releasePointerCapture:id=>released.push(id)}};
const cast=me.cast;
resetCombatPointers();
check(aim===-1&&aimHover===null&&aimTouch===null,'aim cleared');check(joyId===null&&joyVec===null&&joyAnchor===null,'joystick cleared');check(released.join(',')==='9,8','captures released');check(me.inputGrace===null&&me.goal===null&&me.route===null,'transient requests cleared');check(me.cast===cast&&me.target.alive,'committed cast and target preserved');check(elems.joyKnob.style.transform===''&&me.rx===4&&me.ry===5,'knob and interpolation reset');
resetCombatPointers();check(released.length===2,'reset idempotent');
joyId=11;joyVec={active:true};me.inputGrace={k:0};map();check(!elems.mapOverlay.hidden&&draws===1&&joyId===null&&me.inputGrace===null,'map opening releases input');check(!skillReady(0)&&attack()===false&&tactic()===false,'map blocks skill attack tactic');guard();check(me.guard===undefined,'map blocks guard');
me.goal={x:12};map();check(elems.mapOverlay.hidden&&me.goal.x===12,'map selection goal survives closing');
aimTouch={id:13,button:{hasPointerCapture:()=>true,releasePointerCapture:id=>released.push(id)}};check(attack()===false&&tactic()===false,'concurrent attack and tactic preserve drag');guard();check(aimTouch.id===13,'concurrent guard preserves drag');
joyId=14;joyVec={active:true};stop();check(joyId===null&&aimTouch===null&&me.cast===null&&me.target===null&&me.goal===null,'explicit stop cancels drag, movement and cast');check(me.cd[1]===11,'explicit stop retains existing cooldown rule');
return true;
`)( (ok,label)=>{if(!ok)throw Error(label)} );
}
audit(fs.readFileSync(path.join(__dirname,'../index.html'),'utf8')); console.log('Mobile pointer lifecycle: 15 assertions passed');

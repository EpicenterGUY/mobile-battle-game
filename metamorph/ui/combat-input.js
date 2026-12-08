'use strict';
// L3B BEGIN 0
function clearInput(p=me){if(p)p.inputGrace=null}
function requestSkill(p,k,pos){
if(!p?.alive||p.action||!Number.isInteger(k)||k<0||k>3||!Number.isFinite(pos?.x)||!Number.isFinite(pos?.y))return false;
clearInput(p);
if(skill(p,k,pos)){p.target=null;p.coverTarget=null;p.route=null;return true}
let remaining=skillLockAt(p)-elapsed;
if(p!==me||p.cast&&p.cast.end>elapsed+INPUT_GRACE||p.guard>elapsed||p.cd[k]>elapsed||remaining<=0||remaining>INPUT_GRACE+1e-8||p.mut[k]===4&&p.hp<stats(p).max*.35||!skillPoint(p,k,pos))return false;
p.inputGrace={k,x:pos.x,y:pos.y,expires:elapsed+INPUT_GRACE,version:p.mut[k]};
p.target=null;p.coverTarget=null;p.goal=null;p.route=null;return true}
function processInput(p){let q=p.inputGrace;if(!q)return false;
if(!p.alive||p.action||p.guard>elapsed||p.cd[q.k]>elapsed||p.mut[q.k]!==q.version||elapsed>q.expires+1e-8){if(p===me)comboReason(labComboRun,'QWER'[q.k],elapsed>q.expires+1e-8?'입력 보정 만료':'입력 보정 조건 변경');clearInput(p);return false}
if(p.cast||skillLockAt(p)>elapsed+1e-8)return false;
clearInput(p);const ok=skill(p,q.k,q);if(!ok&&p===me)comboReason(labComboRun,'QWER'[q.k],'보정 후 시전 실패');return ok}
function skillReady(i){if(skillInspectOpen()){openSkillInspect(i);return false}if(!running||labPaused||!me?.alive||combatOverlayOpen())return false;if(me.cd[i]>elapsed){comboReason(labComboRun,'QWER'[i],'재사용 대기');tell('재사용까지 '+Math.ceil(me.cd[i]-elapsed)+'초');return false}if(me.mut[i]===4&&me.hp<stats(me).max*.35){comboReason(labComboRun,'QWER'[i],'체력 조건');tell('과잉 변질은 체력 35% 이상이 필요해요');return false}if(me.action||me.guard>elapsed){comboReason(labComboRun,'QWER'[i],'행동/방어 중');tell('현재 행동을 마친 뒤 사용하세요');return false}return true}
function quickTarget(p,k){let q=validManualTarget(p,p.manualTarget)?p.manualTarget:p.target;if(q?.alive&&isEnemy(p,q)&&!q.summon&&dist(p,q)<=skillReach(p,k)&&sight(p,q)&&skillPoint(p,k,q))return q;return players.filter(q=>isEnemy(p,q)&&q.alive&&dist(p,q)<=skillReach(p,k)&&sight(p,q)&&skillPoint(p,k,q)).sort((a,b)=>dist(p,a)-dist(p,b))[0]||null}
function commitAim(i,at){if(!skillReady(i))return false;if(requestSkill(me,i,at)){aim=-1;return true}comboReason(labComboRun,'QWER'[i],!skillPoint(me,i,at)?'조준 경로 차단':me.cast?'다른 시전 중':skillLockAt(me)>elapsed?'회복 동작 중':'사용 조건 미충족');tell('스킬을 사용할 수 없는 위치 또는 상태예요');return false}
function beginAim(i){me.attackChaseUntil=0;aimHover=null;clearInput();me.target=null;me.coverTarget=null;me.goal=null;me.route=null;aim=i;tell(skillName(me,i)+' · 위치 터치 또는 버튼 드래그')}
function selectSkill(i){if(!skillReady(i))return;const reach=moveSkillRange(me,i);if(reach>0&&!selfSkill(me,i)&&joyVec?.active){aim=-1;commitAim(i,{x:me.x+joyVec.x*reach,y:me.y+joyVec.y*reach});return}if(selfSkill(me,i)){aim=-1;commitAim(i,me);return}if(aim===i){aim=-1;tell('조준을 취소했어요');return}if(quickAim){let q=quickTarget(me,i);if(q&&commitAim(i,aimAssistPoint(me,i,q)))return}beginAim(i)}
function dragPoint(p,dx,dy,reach,k=aimTouch?.k??aim){let m=Math.hypot(dx,dy),distance=skillReach(p,k)*Math.min(1,m/Math.max(1,reach));return {x:clamp(p.x+dx/(m||1)*distance,.5,W-.5),y:clamp(p.y+dy/(m||1)*distance,.5,W-.5)}}
function dragIntent(q,dx,dy){const m=Math.hypot(dx,dy);return q.moved?(m<=q.cancel?'cancel':'cast'):m>=q.enter?'cast':'tap'}
function cancelDrag(){let q=aimTouch;aimTouch=null;if(q)releasePointer(q.button,q.id)}
function abortAim(){cancelDrag();aim=-1;aimHover=null;clearInput()}
// Release only transient input, never interrupt an already committed cast.
function resetAttackHold(){const id=attackPointer;attackPointer=null;if(id!==null){releasePointer($('attack'),id);if(me){me.target=null;me.attackChaseUntil=0;if(joyId===null){me.goal=null;me.route=null}}}$('attack').dataset.held='false'}
function resetCombatPointers(){abortAim();resetAttackHold();resetJoy()}
function bindSkillButton(b,i){
 b.addEventListener('pointerdown',e=>{if(e.button!==0||aimTouch||!skillReady(i))return;e.preventDefault();if(selfSkill(me,i)){aim=-1;commitAim(i,me);return}let r=b.getBoundingClientRect(),size=Math.min(r.width,r.height);
 aimTouch={id:e.pointerId,k:i,button:b,x:e.clientX,y:e.clientY,reach:Math.max(48,size*1.05),enter:clamp(size*.13,6,9),cancel:clamp(size*.09,4,6),moved:false,at:null};if(!capturePointer(b,e.pointerId))abortAim()});
 b.addEventListener('pointermove',e=>{let q=aimTouch;if(!q||q.id!==e.pointerId)return;let dx=e.clientX-q.x,dy=e.clientY-q.y;if(!q.moved&&Math.hypot(dx,dy)>=q.enter){q.moved=true;beginAim(i)}if(q.moved){q.dx=dx;q.dy=dy;q.at=dragIntent(q,dx,dy)==='cancel'?null:dragPoint(me,dx,dy,q.reach,i)}});
 b.addEventListener('pointerup',e=>{let q=aimTouch;if(!q||q.id!==e.pointerId)return;e.preventDefault();const dx=e.clientX-q.x,dy=e.clientY-q.y,decision=dragIntent(q,dx,dy),at=decision==='cast'?dragPoint(me,dx,dy,q.reach,i):null;cancelDrag();
 if(decision==='cancel'){abortAim();tell('조준을 취소했어요')}else if(decision==='cast'){if(!q.moved)beginAim(i);if(!commitAim(i,at)){aim=-1;aimHover=null}}else selectSkill(i)});
 for(const event of ['pointercancel','lostpointercapture'])b.addEventListener(event,e=>{if(aimTouch?.id===e.pointerId)abortAim()});
 b.addEventListener('contextmenu',e=>{e.preventDefault();openSkillInspect(i)});b.addEventListener('click',e=>{if(e.detail===0&&!e.pointerType)selectSkill(i)})
}
// L3B END 0
// L3B BEGIN 1
function attackPress(e){if(e.button!==0)return;e.preventDefault();if(attackMode!=='hold'||e.pointerType==='mouse'){attack();return}if(attackPointer!==null||!running||labPaused||!me?.alive||combatOverlayOpen()||aimTouch)return;attackPointer=e.pointerId;if(!capturePointer($('attack'),e.pointerId)){resetAttackHold();return}$('attack').dataset.held='true';if(aim<0&&!me.inputGrace)attack()}
function attackRelease(e){if(e.pointerId===attackPointer)resetAttackHold()}
// L3B END 1
function bindOriginCombatControls(){
// L3B BEGIN 2
$('attack').addEventListener('pointerdown',attackPress);for(const event of ['pointerup','pointercancel','lostpointercapture'])$('attack').addEventListener(event,attackRelease);
$('attack').onclick=e=>{if(!e||e.detail===0&&!e.pointerType)attack()};$('guard').addEventListener('pointerdown',e=>{if(e.button!==0||$('guard').disabled)return;e.preventDefault();guard()});$('guard').onclick=e=>{if(!e||e.detail===0&&!e.pointerType)guard()};$('loot').onclick=()=>{if(running){cancelDrag();aim=-1;clearInput();collect(me)}};$('evoNotice').onclick=()=>{if(running){panelPage='evolution';let k=C[me.char].skills.findIndex((_,i)=>me.mut[i]===undefined);mutSkill=k<0?0:k;pendingChoice=null;$('panel').scrollTop=0;panel()}};$('gear').onclick=()=>{if(running){if($('panel').hidden){panelPage=me.credits?'evolution':'gear';if(me.credits){let k=C[me.char].skills.findIndex((_,i)=>me.mut[i]===undefined);mutSkill=k<0?0:k}panel()}else {pendingChoice=null;$('panel').hidden=true}}};$('tactic').addEventListener('pointerdown',e=>{if(e.button!==0||$('tactic').disabled)return;e.preventDefault();tactic()});$('tactic').onclick=e=>{if(!e||e.detail===0&&!e.pointerType)tactic()};$('stop').onclick=stop;$('mini').onclick=map;$('mapClose').onclick=map;$('largeMap').onclick=e=>{if(!running)return;clearInput();let r=e.currentTarget.getBoundingClientRect();me.target=null;me.coverTarget=null;me.goal={x:clamp((e.clientX-r.left)/r.width*W,1,W-1),y:clamp((e.clientY-r.top)/r.height*W,1,W-1)};map()};
addEventListener('keydown',e=>{if(!running||labPaused||e.repeat)return;let k=e.key.toLowerCase();if(k==='i'){skillInspectOpen()?closeSkillInspect():openSkillInspect();return}if(skillInspectOpen()){if(k==='escape')closeSkillInspect();else if(k.length===1&&'qwer'.includes(k))openSkillInspect('qwer'.indexOf(k));return}if(!me.alive)return;if('qwer'.includes(k)&&k.length===1)selectSkill('qwer'.indexOf(k));else if(k==='a')attack();else if(k==='d')guard();else if(k==='f'){clearInput();collect(me)}else if(k==='b')$('gear').click();else if(k==='t')tactic();else if(k==='s'||k==='escape')stop();else if(k==='m')map();else if(k==='c'){clearInput();cycleStance()}else if(k==='g'){clearInput();useScan()}else if(k==='h'){clearInput();startFacility()}});
// L3B END 2
}

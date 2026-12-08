'use strict';
// L3 BEGIN 0
function resetJoy(){
 const id=joyId;joyId=null;joyVec=null;joyAnchor=null;$('joyKnob').style.transform='';
 if(id!==null)releasePointer($('joy'),id);
 if(me&&id!==null){me.goal=null;me.route=null;me.routeAt=elapsed+.2;me.px=me.x;me.py=me.y;me.rx=me.x;me.ry=me.y}
}
function joystick(e){if(skillInspectOpen()){closeSkillInspect();return}
 if(!joyAnchor)return;
 const a=joyAnchor,x=(e.clientX-a.x)/a.radius,y=(e.clientY-a.y)/a.radius,m=Math.hypot(x,y),d=Math.max(1,m);
 joyVec=joystickVector(x,y,!!joyVec?.active,joySpeedMode);
 $('joyKnob').style.transform='translate('+(x/d*a.knob)+'px,'+(y/d*a.knob)+'px)';
 if(me){me.attackChaseUntil=0;me.coverTarget=null;me.goal=null;me.route=null;me.routeAt=elapsed+.2}
}
// L3 END 0
// L3 BEGIN 2
function saveControls(){joyOriginMode=$('joyOriginMode').value==='touch'?'touch':'fixed';joySpeedMode=$('joySpeedMode').value==='analog'?'analog':'full';attackMode=$('attackMode').value==='hold'?'hold':'continuous';resetAttackHold();try{localStorage.setItem('metamorph.controls',JSON.stringify({origin:joyOriginMode,speed:joySpeedMode,attack:attackMode}))}catch(e){}}
// L3 END 2
// L3 BEGIN 4
function joyStop(e){if(e.pointerId===joyId)resetJoy()}
// L3 END 4
function bindOriginJoystick(){
// L3 BEGIN 1
$('joyOriginMode').value=joyOriginMode;$('joySpeedMode').value=joySpeedMode;$('attackMode').value=attackMode;
// L3 END 1
// L3 BEGIN 3
$('joyOriginMode').onchange=saveControls;$('joySpeedMode').onchange=saveControls;$('attackMode').onchange=saveControls;
$('joy').addEventListener('pointerdown',e=>{
 if(e.button!==0||!running||labPaused||!me?.alive||joyId!==null||combatOverlayOpen())return;e.preventDefault();
 const r=$('joy').getBoundingClientRect(),cx=r.left+r.width/2,cy=r.top+r.height/2;
 joyId=e.pointerId;joyVec=null;joyAnchor={x:joyOriginMode==='touch'?e.clientX:cx,y:joyOriginMode==='touch'?e.clientY:cy,radius:Math.max(1,Math.min(r.width,r.height)*.37),knob:Math.min(r.width,r.height)*.31};
 if(!capturePointer($('joy'),e.pointerId)){resetJoy();return}joystick(e);
});
$('joy').addEventListener('pointermove',e=>{if(e.pointerId===joyId)joystick(e)});
// L3 END 3
// L3 BEGIN 5
for(const event of ['pointerup','pointercancel','lostpointercapture'])$('joy').addEventListener(event,joyStop);
addEventListener('blur',()=>{if(running)resetCombatPointers()});
document.addEventListener('visibilitychange',()=>{if(document.hidden&&running)resetCombatPointers()});
 window.addEventListener('pagehide',()=>{if(running)resetCombatPointers()});
// L3 END 5
}

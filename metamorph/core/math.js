'use strict';
// L2 BEGIN MOVEMENT
function joystickVector(x,y,wasActive,mode='full'){
 const m=Math.hypot(x,y),active=m>(wasActive?JOY_EXIT:JOY_ENTER);
 if(!active||!Number.isFinite(m))return {x:0,y:0,active:false,power:0};
 return {x:x/m,y:y/m,active:true,power:mode==='analog'?clamp((m-JOY_EXIT)/(.85-JOY_EXIT),0,1):1};
}
function directSlide(x,y,dx,dy,isBlocked){
 const steps=Math.max(1,Math.ceil(Math.hypot(dx,dy)/.12)),sx=dx/steps,sy=dy/steps;
 for(let i=0;i<steps;i++){
  if(!isBlocked(x+sx,y+sy)){x+=sx;y+=sy;continue}
  const canX=Math.abs(sx)>1e-9&&!isBlocked(x+sx,y),canY=Math.abs(sy)>1e-9&&!isBlocked(x,y+sy);
  if(canX&&(!canY||Math.abs(sx)>=Math.abs(sy)))x+=sx;else if(canY)y+=sy;
 }
 return {x,y};
}
// L2 END MOVEMENT
// L2 BEGIN QUALITY
function qualityScale(w,h,dpr,quality=renderQuality){const [cap,budget]=QUALITY_PRESETS[quality]||QUALITY_PRESETS.standard;return Math.min(Math.max(1,dpr||1),cap,Math.sqrt(budget/Math.max(1,w*h)))}
// L2 END QUALITY

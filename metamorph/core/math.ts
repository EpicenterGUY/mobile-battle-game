// L6b: pure calculation core; explicit dependencies at the classic runtime boundary.
export type Point = {x:number;y:number};
export type JoystickResult = Point & {active:boolean;power:number};
export type Clamp = (value:number,min:number,max:number)=>number;
export type Blocked = (x:number,y:number)=>boolean;
export type QualityPresets = Readonly<Record<string,readonly [number,number]>>;

export function joystickVector(x:number,y:number,wasActive:boolean,mode:string,enter:number,exit:number,clamp:Clamp):JoystickResult{
 const m=Math.hypot(x,y),active=m>(wasActive?exit:enter);
 if(!active||!Number.isFinite(m))return {x:0,y:0,active:false,power:0};
 return {x:x/m,y:y/m,active:true,power:mode==='analog'?clamp((m-exit)/(.85-exit),0,1):1};
}
export function directSlide(x:number,y:number,dx:number,dy:number,isBlocked:Blocked):Point{
 const steps=Math.max(1,Math.ceil(Math.hypot(dx,dy)/.12)),sx=dx/steps,sy=dy/steps;
 for(let i=0;i<steps;i++){
  if(!isBlocked(x+sx,y+sy)){x+=sx;y+=sy;continue}
  const canX=Math.abs(sx)>1e-9&&!isBlocked(x+sx,y),canY=Math.abs(sy)>1e-9&&!isBlocked(x,y+sy);
  if(canX&&(!canY||Math.abs(sx)>=Math.abs(sy)))x+=sx;else if(canY)y+=sy;
 }
 return {x,y};
}
export function qualityScale(w:number,h:number,dpr:number,quality:string,presets:QualityPresets):number{
 const [cap,budget]=presets[quality]||presets.standard;
 return Math.min(Math.max(1,dpr||1),cap,Math.sqrt(budget/Math.max(1,w*h)));
}

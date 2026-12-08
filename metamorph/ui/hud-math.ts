// L6d: HUD presentation calculations only; never writes combat state.
import type {Clamp} from '../core/math';

export function clockText(elapsed:number):string{
 return String(Math.floor(elapsed/60)).padStart(2,'0')+':'+String(Math.floor(elapsed%60)).padStart(2,'0');
}
export function healthWidth(hp:number,max:number,clamp:Clamp):string{
 return clamp(hp/max*100,0,100)+'%';
}
export function cooldownWidth(cd:number,elapsed:number,base:number,mutation:number|undefined,clamp:Clamp):string{
 return Math.round(clamp((cd-elapsed)/(base*(mutation===4?1.25:1)),0,1)*100)+'%';
}
export function skillClock(cd:number,elapsed:number,i:number):string{
 return cd>elapsed?(cd-elapsed).toFixed(1):'QWER'[i];
}
export function labDps(start:number|null,lastHit:number|null|undefined,elapsed:number,bothAlive:boolean,trial:boolean,hpDamage:number,shieldDamage:number):number{
 const duration=start===null?0:Math.max(1,(bothAlive?elapsed:lastHit??elapsed)-start);
 return trial?(hpDamage+shieldDamage)/20:duration?(hpDamage+shieldDamage)/duration:0;
}

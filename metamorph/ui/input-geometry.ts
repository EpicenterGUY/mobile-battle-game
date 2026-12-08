// L6c: input geometry only. Event ownership, cast rules and state stay in classic JS.
import type {Point, Clamp} from '../core/math';
export type DragState={moved:boolean;cancel:number;enter:number};
export type DragDecision='cancel'|'cast'|'tap';
export function dragPoint(p:Point,dx:number,dy:number,reach:number,skillRange:number,worldSize:number,clamp:Clamp):Point{
 const m=Math.hypot(dx,dy),distance=skillRange*Math.min(1,m/Math.max(1,reach));
 return {x:clamp(p.x+dx/(m||1)*distance,.5,worldSize-.5),y:clamp(p.y+dy/(m||1)*distance,.5,worldSize-.5)};
}
export function dragIntent(q:DragState,dx:number,dy:number):DragDecision{
 const m=Math.hypot(dx,dy);return q.moved?(m<=q.cancel?'cancel':'cast'):m>=q.enter?'cast':'tap';
}
export function dragThresholds(size:number,clamp:Clamp):{reach:number;enter:number;cancel:number}{
 return {reach:Math.max(48,size*1.05),enter:clamp(size*.13,6,9),cancel:clamp(size*.09,4,6)};
}

type Key = string | null;
type KeyEventLike = { code?: string; key?: string };
type Rect = { left:number; right:number; top:number; bottom:number };
type MoveOwner<E> = { k:Key; el:E; order:number };
type ActionElement = { classList:{ remove(name:string):void } };
type ActionOwner<E> = { el:E };
// Input policy helpers extracted unchanged from B297; event ownership remains in the engine.
function physicalKey(e:KeyEventLike){if(e.code==='Space'||e.key===' ')return 'space';if(/^Key[A-Z]$/.test(e.code||''))return e.code!.slice(3).toLowerCase();if(/^Digit[0-9]$/.test(e.code||''))return e.code!.slice(5);return String(e.key||'').toLowerCase();}
function b126eAcceptKey(repeat:boolean,held:boolean){return !repeat||held;}
function b126eCanResume(hidden:readonly boolean[]){return hidden.length>0&&hidden.every(v=>v===true);}
function b66h4ResizeChanged(old:{w:number;h:number},w:number,h:number){return old.w!==w||old.h!==h;}
function b66MoveDirection(x:number,y:number,left:Rect,right:Rect,prev:Key):Key{
 const pad=10,inside=(r:Rect)=>x>=r.left-pad&&x<=r.right+pad&&y>=r.top-pad&&y<=r.bottom+pad;
 const l=inside(left),r=inside(right),lc=(left.left+left.right)/2,rc=(right.left+right.right)/2,mid=(lc+rc)/2;
 const sameRow=Math.abs((left.top+left.bottom-right.top-right.bottom)/2)<=Math.min(left.bottom-left.top,right.bottom-right.top)*.5,bridge=sameRow&&Math.abs(lc-rc)<=Math.max(left.right-left.left,right.right-right.left)*2.2&&x>=Math.min(lc,rc)&&x<=Math.max(lc,rc)&&y>=Math.max(left.top,right.top)-pad&&y<=Math.min(left.bottom,right.bottom)+pad;
 if(!l&&!r&&!bridge)return null;if(!bridge&&l!==r)return l?'a':'d';
 return Math.abs(x-mid)<5&&prev?prev:(x<mid)===(lc<rc)?'a':'d';
}

// Movement ownership transitions; the engine still owns state, event registration and feedback.
function breachReleaseMove<E>(id:number,pointers:Map<number,MoveOwner<E>>,keyboard:Set<Key>,held:Set<Key>){
 const v=pointers.get(id);if(!v)return false;pointers.delete(id);
 if(!keyboard.has(v.k)&&![...pointers.values()].some(x=>x.k===v.k))held.delete(v.k);return true;
}
function breachSetMove<E>(id:number,k:Key,el:E,pointers:Map<number,MoveOwner<E>>,keyboard:Set<Key>,held:Set<Key>,nextOrder:()=>number){
 const old=pointers.get(id);if(old?.k===k)return false;pointers.delete(id);if(k)pointers.set(id,{k,el,order:nextOrder()});else if(old)pointers.set(id,{k:null,el:old.el,order:0});
 if(old?.k&&!keyboard.has(old.k)&&![...pointers.values()].some(v=>v.k===old.k))held.delete(old.k);if(k)held.add(k);return true;
}

// Keyboard and input-owner cleanup; scalar state, aim cancellation, feedback and actual capture release stay in the engine.
function breachReleaseKeyboard<E>(k:Key,keyboardHeld:Set<Key>,keyboardMoveOrder:Map<Key,number>,movePointers:Map<number,MoveOwner<E>>,keys:Set<Key>){keyboardHeld.delete(k);keyboardMoveOrder.delete(k);if(![...movePointers.values()].some(v=>v.k===k))keys.delete(k);}
function breachClearInputOwners<E extends ActionElement>(movePointers:Map<number,MoveOwner<E>>,firePointer:number|null,fireOwner:E|null,keyboardHeld:Set<Key>,keyboardMoveOrder:Map<Key,number>,actionPointers:Map<number,ActionOwner<E>>){const captures:[number,E][]=[...movePointers.entries()].map(([id,v])=>[id,v.el]);if(firePointer!==null&&fireOwner)captures.push([firePointer,fireOwner]);movePointers.clear();keyboardHeld.clear();keyboardMoveOrder.clear();for(const [id,v] of actionPointers){captures.push([id,v.el]);v.el.classList.remove('held');}actionPointers.clear();return captures;}

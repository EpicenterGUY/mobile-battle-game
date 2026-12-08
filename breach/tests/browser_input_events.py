"""Compare actual engine DOM input handlers; synthetic events, not hardware latency."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_quality import serve
from browser_regression import ROOT, select_hero

PROBE = """() => {
 const out=[];
 const left=document.querySelector('[data-hold="a"]'), right=document.querySelector('[data-hold="d"]');
 const fire=document.getElementById('fire');
 const key=(type,code,k,repeat=false)=>window.dispatchEvent(new KeyboardEvent(type,{code,key:k,repeat,bubbles:true,cancelable:true}));
 const pointer=(target,type,id,kind='touch',button=0)=>{
   const r=target.getBoundingClientRect();
   target.dispatchEvent(new PointerEvent(type,{pointerId:id,pointerType:kind,button,
     buttons:type==='pointerdown'?1:0,clientX:r.left+r.width/2,clientY:r.top+r.height/2,bubbles:true,cancelable:true}));
 };
 const sample=(label)=>{
   const s={label,held:[...keys].sort(),keyboard:[...keyboardHeld].sort(),
     moves:[...movePointers].map(([id,v])=>[id,v.k,v.order]),moveOrder,keyboardOrder:[...keyboardMoveOrder],intent:movementIntent(keys,movePointers),
     actions:[...actionPointers.keys()],firing,queued:fireQueued,firePointer,touchAimHeld,touchAutoAim,
     left:left.classList.contains('held'),right:right.classList.contains('held'),edges:[...edges].sort(),touchEdges:[...touchSkillEdges].sort(),touchEdgeAimKeys:[...touchEdgeAim.keys()].sort(),aiming:qaSkillAim!==null,fireOwner:fireOwner?.id??null,fireStart:fireStart!==null,fireAim:fireAimSnapshot!==null,actionHeld:document.querySelector('[data-action="space"]').classList.contains('held'),skillQueue:me.skillQueue.length,jumpBuffer:me.jumpBufferUntil};
   out.push(s);return s;
 };
 const check=(v,label)=>{if(!v)throw Error(label);};
 clearInput();
 key('keydown','KeyA','a');check(sample('keyboard left').intent===-1,'left');
 key('keydown','KeyD','d');check(sample('keyboard latest right').intent===1,'right priority');
 key('keyup','KeyD','d');check(sample('release right').intent===-1,'left remains');
 pointer(right,'pointerdown',21);check(sample('touch overrides key').intent===1,'touch priority');
 pointer(right,'pointercancel',21);check(sample('cancel touch').intent===-1,'keyboard remains');
 pointer(left,'pointerdown',22);key('keyup','KeyA','a');check(sample('shared key release').intent===-1,'touch remains');
 pointer(left,'pointerup',22);check(sample('last owner release').intent===0,'no owner');
 key('keydown','KeyD','d',true);check(sample('orphan repeat').intent===0,'repeat rejected');
 key('keydown','KeyD','d');window.dispatchEvent(new Event('blur'));
 check(sample('blur').held.length===0,'blur clears');
 key('keydown','KeyD','d',true);check(sample('repeat after blur').intent===0,'repeat after blur');
 pointer(cv,'pointerdown',31,'mouse',2);check(!sample('secondary mouse').firing,'secondary rejected');
 pointer(cv,'pointerdown',32,'mouse');check(sample('mouse fire').firing,'mouse fire');
 pointer(fire,'pointerdown',33);check(sample('other pointer rejected').firePointer===32,'owner retained');
 pointer(cv,'pointercancel',32,'mouse');let s=sample('mouse cancel');check(!s.firing&&!s.queued&&s.firePointer===null,'mouse cancel');
 pointer(fire,'pointerdown',34);s=sample('touch fire');check(s.firing&&s.touchAimHeld,'touch fire');
 pointer(fire,'pointerup',34);s=sample('touch release');check(!s.firing&&!s.touchAimHeld&&s.firePointer===null,'touch release');
 pointer(left,'pointerdown',41);pointer(left,'pointerdown',42);
 check(sample('two owners same direction').moves.length===2,'two owners');
 pointer(left,'lostpointercapture',41);check(sample('lost capture retains other owner').intent===-1,'one owner remains');
 pointer(right,'pointerdown',43);check(sample('new opposing touch').intent===1,'latest touch wins');
 pointer(right,'pointercancel',43);check(sample('opposing touch canceled').intent===-1,'older touch remains');
 pointer(left,'pointerup',42);check(sample('all touch owners released').intent===0,'all released');
 pointer(left,'pointerup',42);check(sample('duplicate release ignored').moves.length===0,'duplicate ignored');
 // Synthetic mixed ownership plus explicitly seeded pending action state; no hardware capture claim.
 key('keydown','KeyA','a');pointer(right,'pointerdown',51);pointer(fire,'pointerdown',52);
 const action=document.querySelector('[data-action="space"]');
 actionPointers.set(53,{key:'space',el:action,touch:true});action.classList.add('held');
 edges.add('space');touchSkillEdges.add('space');touchEdgeAim.set('space',{});me.jumpBufferUntil=123;
 s=sample('mixed owners before pagehide');check(s.moves.length===1&&s.firing&&s.actionHeld&&s.actions.length===1,'mixed ownership fixture');
 window.dispatchEvent(new Event('pagehide'));
 s=sample('pagehide clears all owners');check(!s.held.length&&!s.keyboard.length&&!s.moves.length&&!s.actions.length&&!s.edges.length&&!s.touchEdges.length&&!s.touchEdgeAimKeys.length&&!s.actionHeld&&!s.firing&&!s.queued&&s.firePointer===null&&s.fireOwner===null&&!s.fireStart&&!s.fireAim&&!s.aiming&&s.moveOrder===0&&!s.keyboardOrder.length&&s.jumpBuffer===0,'full cleanup');
 clearInput();s=sample('repeated cleanup');check(!s.held.length&&!s.actions.length&&!s.actionHeld,'idempotent');
 window.dispatchEvent(new Event('pageshow'));s=sample('pageshow cleanup');check(!s.held.length&&!s.moves.length&&!s.firing,'lifecycle');
 clearInput();sample('final clear');return out;
}"""

def probe(browser, root):
    with serve(root) as url, browser.new_context(viewport={"width":1280,"height":720},service_workers="block") as context:
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda error:errors.append(str(error)))
        page.goto(url+"index.html")
        select_hero(page,0)
        result=page.evaluate(PROBE)
        assert len(result)==27
        assert not errors,errors
        return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path="/usr/bin/chromium")
        old,new=probe(browser,args.reference),probe(browser,ROOT)
        browser.close()
    assert old==new,"DOM handler state diverged"
    args.out.write_text(json.dumps(new,ensure_ascii=False)+"\n",encoding="utf-8")
    print("27 DOM event state checkpoints identical; synthetic events only.")

if __name__=="__main__":
    main()

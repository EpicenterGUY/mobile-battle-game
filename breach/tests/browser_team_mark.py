"""Compare team marker pixels and actual caller paths against B296.
Run with --reference pointing to an unmodified B296 checkout.
"""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import ROOT, PREPARE, select_hero
from browser_b296 import TRACE_AND_PAINT, CASES

PROBE = """prepare=>{
 eval(prepare)({id:'talon',dist:90});
 elapsed=20;paused=true;clearInput();
 const board=document.createElement('canvas');board.width=320;board.height=240;
 const scratch=board.getContext('2d'),saved={ctx,me,actors,heroFields,onScreen,visibleInFrame,b270TeamMark};
 const rows=[];let calls=[],shown=true;
 const capture=(label,draw,expected)=>{
  scratch.reset();scratch.globalAlpha=.81;scratch.translate(2,3);scratch.lineWidth=5;
  const state=()=>[scratch.globalAlpha,scratch.lineWidth,...Object.values(scratch.getTransform().toJSON()).slice(0,6)];
  const before=state();calls=[];draw();
  if(JSON.stringify(before)!==JSON.stringify(state()))throw Error('Canvas state leak: '+label);
  if(calls.length!==expected)throw Error(label+': '+JSON.stringify(calls));
  const data=scratch.getImageData(0,0,320,240).data;
  let painted=0;for(let i=3;i<data.length;i+=4)if(data[i])painted++;
  if(expected&&!painted)throw Error('empty marker '+label);
  rows.push({label,calls,painted,png:board.toDataURL()});
 };
 try{
  ctx=scratch;
  b270TeamMark=function(...args){calls.push(args);return saved.b270TeamMark.apply(this,args);};
  for(const enemy of [false,true])for(const r of [2,6,9,17,35])for(const alpha of [.25,.8,1]){
   capture('direct:'+enemy+':'+r+':'+alpha,()=>b270TeamMark(160,110,enemy,alpha,r),1);
  }
  for(const own of [0,1])for(const team of [0,1,undefined]){
   me={team:own};
   for(const [r,life] of [[23,1],[24,.17],[24,.18],[58,.7],[200,1]]){
    capture('cue:'+own+':'+team+':'+r+':'+life,()=>b270TeamCue({team,x:160,y:110,r,life,max:1}),
      team!==undefined&&r>=24&&life>=.18?1:0);
   }
  }
  // Real drawHeroFields path, with an isolated real lanceBurst field.
  me=saved.me;actors=[];onScreen=()=>true;visibleInFrame=()=>shown;
  for(const own of [0,1])for(const team of [0,1])for(const visible of [true,false]){
   me.team=own;shown=visible;
   const owner={hero:16,team};
   heroFields=[{owner,type:'lanceBurst',x:160,y:110,r:60,t:1,total:1,next:.5,period:1}];
   capture('field:'+own+':'+team+':'+visible,()=>drawHeroFields(),team===own||visible?1:0);
  }
 }finally{ctx=saved.ctx;me=saved.me;me.team=0;actors=saved.actors;heroFields=saved.heroFields;
 onScreen=saved.onScreen;visibleInFrame=saved.visibleInFrame;b270TeamMark=saved.b270TeamMark;}
 return rows;
}"""

def collect(browser, root):
    with serve(root) as url, browser.new_context(service_workers="block") as context:
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda error:errors.append(str(error)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page,39)
        page.evaluate("window.qaManualFrames=true")
        marks=page.evaluate(PROBE,PREPARE)
        fx=page.evaluate(TRACE_AND_PAINT,CASES)
        assert not errors,errors
        return marks,fx

def offline(browser):
    with serve(ROOT) as url, browser.new_context() as context:
        page=context.new_page()
        page.goto(url)
        page.evaluate("navigator.serviceWorker.ready")
        page.wait_for_function("navigator.serviceWorker.controller!==null")
        assert page.evaluate("async()=>!!(await caches.match(new URL('effects/team-mark.js',location.href)))")
        context.set_offline(True)
        page.reload()
        assert page.evaluate("typeof drawBreachTeamMark==='function'")
        assert len(page.evaluate(TRACE_AND_PAINT,CASES[:1]))==6

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference",type=Path,required=True)
    args=p.parse_args()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path="/usr/bin/chromium")
        try:
            old=collect(browser,args.reference)
            new=collect(browser,ROOT)
            assert len(old[0])==len(new[0])==68
            assert len(old[1])==len(new[1])==90
            for a,b in zip(old[0]+old[1],new[0]+new[1],strict=True):
                assert a==b,(a.get("label",a.get("style")),b.get("label",b.get("style")))
            offline(browser)
        finally:
            browser.close()
    print("68 exact mark/caller samples, 90 exact follow-FX samples and offline module: PASS",flush=True)

if __name__=="__main__":
    main()

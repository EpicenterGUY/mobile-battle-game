"""B297/B298 full-engine comparison of special forms through impact and turns."""

import argparse
from base64 import b64decode
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

PROBE = """({prepare,capture})=>{
 const fixture=eval(prepare), results={};
 for(const id of ['forge','inertia','ballast','popo','switchback'])for(const low of [false,true])for(const side of [1,-1]){
  elapsed=35;fixture({id,dist:180});paused=true;clearInput();reduceMotion=low;
  platforms=[{x:0,y:750,w:W}];walls=[];
  const a=me, attacker=actors[1];actors=[a,attacker];
  a.level=10;a.ult=100;a.ultLock=0;a.protect=0;a.arrivalAt=-100;
  a.angle=side>0?0:Math.PI;syncFacing(a);
  const form=()=>id==='popo'?b133Beast(a):id==='switchback'?a.b46Burst:b651Mode(a)?.id||null;
  const advance=(ticks,move,jump=false)=>{
   for(let i=0;i<ticks;i++){
    elapsed+=STEP;physics(a,STEP,move,jump&&i===0,false);
    b651Update(a,STEP);if(id==='switchback')b289Tick(a);b437rUpdate(a,STEP);
   }
  };
  if(id==='popo')b132State(a).n=1;
  if(id==='ballast'){
   if(!b54Cast(a,4))throw Error('summon');
   // The second command is a fixture for a ready mount.
   a.extraCool[4]=0;a.actionLock=0;
   if(!b54Cast(a,4))throw Error('mount');
  }else if(id==='inertia'){if(!b54Cast(a,4))throw Error('bike');}
  else if(!skill(a,id==='switchback'?0:2))throw Error('activate '+id);
  const trace=[],images=[];
  const read=(label)=>{
   camX=a.x-vw/scale*.5;camY=a.y-vh/scale*.68;shake=0;
   render(1,0);
   const grips=qa.poses.at(-1)?.coordinates??null;
   if(grips&&!grips.every(Number.isFinite))throw Error('grip '+id);
   trace.push({label,hp:a.hp,knock:a.knock,form:form(),x:a.x,y:a.y,vx:a.vx,vy:a.vy,ground:a.ground,face:a.face,
    grips,ballasted:!!b651Companion(a)});
   if(capture&&side===1&&!low&&id==='forge')images.push(cv.toDataURL().split(',')[1]);
  };
  advance(36,-side);read('retreat');
  if(!form())throw Error('inactive '+id);
  const hp=a.hp;
  hit(attacker,a,10,-side*180,-135);
  advance(1,-side);read('impact');
  if(a.hp>=hp||!(a.knock>0))throw Error('impact '+id);
  if(id==='ballast'&&(form()||!b651Companion(a)))throw Error('rider knock dismount '+id);
  a.angle=side>0?Math.PI:0;syncFacing(a);
  for(let i=0;i<8;i++){advance(4,side);read('turn-'+i);}
  advance(84,0);read('settle');
  if(!a.ground)throw Error('landing '+id);
  results[[id,low,side].join('/')]= {trace,images};
 }
 return results;
}"""


def collect(browser, root, capture):
    with serve(root) as url, browser.new_context(viewport={"width":1280,"height":800}) as context:
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda error:errors.append(str(error)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page,8)
        page.evaluate(OBSERVE)
        page.evaluate("window.qaManualFrames=true")
        data=page.evaluate(PROBE,{"prepare":PREPARE,"capture":capture})
        assert not errors,errors
        return data


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference",type=Path,required=True)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    with sync_playwright() as playwright:
        browser=playwright.chromium.launch(executable_path="/usr/bin/chromium")
        before=collect(browser,args.reference,bool(args.out))
        after=collect(browser,ROOT,bool(args.out))
        browser.close()
    assert len(before)==len(after)==20
    for case in before:
        assert before[case]["trace"]==after[case]["trace"],case
    if args.out:
        args.out.mkdir(parents=True,exist_ok=True)
        for label,data in (("before",before),("after",after)):
            for i,png in enumerate(data["forge/false/1"]["images"]):
                (args.out/f"forge-{label}-{i:02}.png").write_bytes(b64decode(png))
    print("20 special-form damage, turn, grip and landing trajectories match the reference.")


if __name__=="__main__":
    main()

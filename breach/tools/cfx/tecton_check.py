"""Compare Tecton's live E/Q combat state and grounded hammer against an earlier checkout."""
import argparse
import json
import os
import shutil
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tests"))
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

PROBE = """prepare=>{
 const setup=eval(prepare),rows=[],poses=[],original=b170BeginArms;
 let rig;
 b170BeginArms=function(a,p){if(a===me)rig=p;return original.apply(this,arguments);};
 try{
  for(const side of [1,-1])for(const k of [1,2])
  for(const test of ['base','empty','edge','outside','wall','silence','follow','death','variant','raised','reduced','enemy']){
   elapsed=12;clearInput();paused=true;Math.random=()=>.37;
   setup({id:'tecton',dist:85,side,charge:test==='empty'?0:3,mutation:k===1&&test==='variant',transcend:k===2&&test==='variant'});
   const [a,b]=actors;platforms=[{x:0,y:750,w:W}];a.face=side;syncFacing(a);a.arrivalAt=-100;
   reduceMotion=test==='reduced';a.cool[k]=0;
   const reach=k===1?b256Reach(a,1):160;
   if(test==='edge'||test==='outside')b.x=b.px=a.x+side*(reach+(test==='edge'?10:12));
   if(test==='wall')walls=[{id:901,x:a.x+side*42-8,y:665,w:16,h:85,hp:300,max:300,dead:0}];
   if(test==='silence')b66s2Apply(b,a,'silence',.7);
   if(test==='raised'){a.readyPose=1;a.angle=side===1?-.45:Math.PI+.45;}
   const paint=()=>{
    camX=clamp(a.x-vw*.5/scale,0,W-vw/scale);camY=verticalCamera(a.y);shake=0;
    if(test==='enemy')me=b;
    try{render(1,STEP);}finally{me=a;}
   };
   paint();
   const edge=()=>rig.point(rig.def.tip,7),pre=edge();
   skill(a,k);paint();
   const hit=edge(),cue=fx.find(f=>f.style===(k===1?'b256Crush':'b256Ult'));
   if(k===2&&['base','raised','reduced'].includes(test)){
    const ar=armPresentation(a,rig);
    const grip=['rear','front'].map(key=>{
     const p=rig.point(...rig.def[key]);return Math.hypot(ar[key].x-p.x,ar[key].y-p.y);
    });
    poses.push({test,side,pre,hit,grip,damage:2000-b.hp});
   }
   const state=()=>[a.hp,b.hp,b.slow,tenthCharge(a),a.ammo,a.ult,a.castTime,a.attack,a.actionLock,
    ...a.cool,a.x,a.y,a.dead,walls[0]?.hp??null];
   const frames=[state()];
   if(test==='death'){defeatActor(a,b);frames.push(state());spawn(a);paint();frames.push(state());}
   if(test==='follow'||test==='variant'){
    for(let t=1;t<=80;t++){
     if(test==='follow'&&[1,18,36].includes(t))skill(a,k===1?2:1);
     tick(STEP);if(t%8===0){paint();frames.push(state());}
    }
   }
   rows.push({side,k,test,range:cue?.r??null,team:cue?.team??null,frames});
  }
 }finally{b170BeginArms=original;}
 return {rows,poses};
}"""


def run(browser, root, probe=PROBE):
    with serve(root) as url:
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page, 35)
        page.evaluate(OBSERVE)
        page.evaluate("window.qaManualFrames=true")
        data = page.evaluate(probe, PREPARE)
        page.close()
        assert not errors, errors
        return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM") or shutil.which("chromium") or "/opt/pw-browsers/chromium")
        old, new = (run(browser, root) for root in (args.reference, ROOT))
        browser.close()
    args.out.write_text(json.dumps({"before": old, "after": new}, ensure_ascii=False))
    for before, after in zip(old["rows"], new["rows"], strict=True):
        assert before == after, (before, after)
        frame = after["frames"][0]
        if after["test"] in ("edge", "base"):
            assert frame[1] < 2000 and frame[3] == 0, after
        if after["test"] in ("outside", "silence"):
            assert frame[1] == 2000, after
        if after["test"] == "wall":
            assert frame[-1] < 300 and frame[1] == 2000, after
    for p in new["poses"]:
        print(p)
        assert p["damage"] > 0 and max(p["grip"]) < .01, p
        if p["test"] == "raised":
            assert abs(p["hit"]["y"] - p["pre"]["y"]) < 9, p
        else:
            assert -1.5 <= p["hit"]["y"] <= 0, p
    print(len(new["rows"]), "identical E/Q scenarios")


if __name__ == "__main__":
    main()

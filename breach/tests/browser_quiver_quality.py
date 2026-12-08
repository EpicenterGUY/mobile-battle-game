"""Capture actual B300 Quiver skill and pose baseline for the reopened quality review.

Uses the existing B300 combat harness; no aesthetic approval is inferred.
"""
import argparse
import base64
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_b300 import COMBAT
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

POSE = """({prepare,heroes})=>{
 const fixture=eval(prepare),results={};
 paused=true;clearInput();
 for(const id of heroes){
  const samples=[];
  for(const form of (id==='quiver'||id==='switchback'?[0,1]:[0])){
   for(const ground of [true,false])for(const deg of [0,45,90,135,180,225,270,315]){
    elapsed=35;fixture({id,dist:300,transcend:false});
    const a=me;
    if(id==='quiver')b132State(a).form=form;
    a.readyPose=1;a.arrivalAt=-100;
    a.ground=ground;a.vy=ground?0:-210;
    if(!ground)a.y=a.py=680;
    a.angle=deg*Math.PI/180;syncFacing(a);
    b437rUpdate(a,.035);
    const canvas=document.createElement('canvas');canvas.width=280;canvas.height=220;
    const saved=ctx,scratch=canvas.getContext('2d');
    ctx=scratch;ctx.save();
    try{
     ctx.fillStyle='#111c29';ctx.fillRect(0,0,280,220);
     ctx.translate(140,152);ctx.scale(1.7,1.7);ctx.translate(-a.x,-a.y);
     drawActor(a,1);
    }finally{ctx.restore();ctx=saved;}
    samples.push({form,ground,deg,png:canvas.toDataURL()});
   }
  }
  results[id]=samples;
 }
 return results;
}"""


def save_png(path,url):
    if not url.startswith("data:image/png;base64,"):
        raise ValueError("expected PNG canvas")
    path.write_bytes(base64.b64decode(url.split(",",1)[1],validate=True))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    with serve(ROOT) as url, sync_playwright() as pw, pw.chromium.launch(executable_path="/usr/bin/chromium") as browser:
        with browser.new_context(viewport={"width":1280,"height":800},service_workers="block") as context:
            page=context.new_page()
            errors=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page,68)
            page.evaluate(OBSERVE)
            page.evaluate("window.qaManualFrames=true")
            build=page.evaluate("BREACH_BUILD")
            combat=page.evaluate(COMBAT,dict(prepare=PREPARE,heroes=["quiver"],capture=True,current=True))
            combat={k:v for k,v in combat.items() if k.startswith("quiver/")}
            assert len(combat)==15
            for key,row in combat.items():
                for n,img in enumerate(row.pop("images")):
                    save_png(args.out/(key.replace("/","-")+f"-{n:02}.png"),img)
            poses=page.evaluate(POSE,dict(prepare=PREPARE,heroes=["quiver","switchback","caliber","vantage","fulcrum"]))
            for hero,rows in poses.items():
                for row in rows:
                    save_png(args.out/(f'{hero}-pose-{row["form"]}-{int(row["ground"])}-{row["deg"]}.png'),row.pop("png"))
            assert len(poses["quiver"])==32
            assert not errors,errors
            result={"build":build,"combat":combat,"pose_cases":poses,
                    "limits":"Controlled Chromium captures. No subjective quality, live gameplay, real-device or role approval."}
            (args.out/"baseline.json").write_text(json.dumps(result,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
            print("CAPTURE",build,"combat",len(combat),"pose",sum(map(len,poses.values())))


if __name__=="__main__":
    main()

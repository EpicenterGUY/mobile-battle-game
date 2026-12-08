"""Screen actual rendered support-hand contact for the existing 70 base forms.

Uses the established QA observer and renderer. Missing/unsupported poses remain
visible. This is not a naturalness, elbow, shoulder or muzzle accuracy approval.
"""
import argparse
import json
import math
from collections import Counter
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

SCREEN="""({prepare,ids})=>{
 const fixture=eval(prepare),rows=[];
 paused=true;clearInput();
 for(const id of ids){
  for(const ground of [true,false])for(const deg of [0,45,90,135,180,225,270,315]){
   elapsed=35;fixture({id,dist:300});
   const a=me;
   a.readyPose=1;a.arrivalAt=-100;
   a.ground=ground;a.vy=ground?0:-210;
   if(!ground)a.y=a.py=680;
   a.angle=deg*Math.PI/180;syncFacing(a);
   b437rUpdate(a,.035);
   qa.poses.length=0;
   const scratch=document.createElement('canvas').getContext('2d'),saved=ctx;
   ctx=scratch;ctx.save();
   try{ctx.translate(120-a.x,145-a.y);drawActor(a,1);}
   finally{ctx.restore();ctx=saved;}
   rows.push({id,ground,deg,poses:qa.poses.map(p=>({coordinates:p.coordinates,linked:p.linked,grip:p.grip,supportFree:p.supportFree,reload:p.reload}))});
  }
 }
 return rows;
}"""


def classify(row,threshold):
    poses=row["poses"]
    if not poses:
        return "unsupported-or-incomplete",None
    linked=[]
    for pose in poses:
        coords=pose["coordinates"]
        if len(coords)!=4 or any(type(v) not in (int,float) or not math.isfinite(v) for v in coords):
            return "invalid-geometry",None
        if pose["linked"]:
            grip=pose["grip"]
            if type(grip) not in (int,float) or not math.isfinite(grip) or grip<0:
                return "invalid-geometry",None
            linked.append(grip)
    if not linked:
        return "no-linked-support-contact",None
    worst=max(linked)
    return ("review-candidate" if worst>=threshold else "screen-pass"),worst


def self_test():
    p={"coordinates":[1,2,3,4],"linked":True,"grip":0.1}
    assert classify({"poses":[p]},.25)==("screen-pass",.1)
    assert classify({"poses":[{**p,"grip":.25}]},.25)[0]=="review-candidate"
    assert classify({"poses":[{**p,"linked":False}]},.25)[0]=="no-linked-support-contact"
    assert classify({"poses":[]},.25)[0]=="unsupported-or-incomplete"
    assert classify({"poses":[{**p,"grip":None}]},.25)[0]=="invalid-geometry"
    print("PASS grip screening fixtures")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path)
    p.add_argument("--hero",action="append")
    p.add_argument("--root",type=Path,default=ROOT,help="serve the specified reference or candidate tree")
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test:
        self_test();return
    if not a.out:
        p.error("--out required")
    threshold=.25 # existing browser_regression linked-grip tolerance
    with serve(a.root.resolve()) as url,sync_playwright() as pw,pw.chromium.launch(executable_path="/usr/bin/chromium") as browser:
        page=browser.new_page(viewport={"width":1280,"height":800},service_workers="block")
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page,68)
        page.evaluate(OBSERVE)
        page.evaluate("window.qaManualFrames=true")
        build=page.evaluate("BREACH_BUILD")
        roster=page.evaluate("HERO.map(h=>h.id)")
        assert len(roster)==len(set(roster))==70
        if a.hero and set(a.hero)-set(roster):
            p.error("unknown hero")
        ids=[h for h in roster if not a.hero or h in a.hero]
        rows=[]
        for hero in ids:
            samples=page.evaluate(SCREEN,dict(prepare=PREPARE,ids=[hero]))
            assert len(samples)==16 and not errors,errors
            for row in samples:
                status,grip=classify(row,threshold)
                rows.append(dict(id=row["id"],ground=row["ground"],deg=row["deg"],status=status,max_grip=grip))
        assert len(rows)==16*len(ids)
        counts=dict(Counter(r["status"] for r in rows))
        report={"build":build,"heroes":len(ids),"cases":len(rows),"threshold":threshold,"status_counts":counts,
                "rows":rows,"limits":"Base form only, static 45-degree poses, actual linked support-hand distance only. Not full motion, weapon or quality approval."}
        a.out.parent.mkdir(parents=True,exist_ok=True)
        a.out.write_text(json.dumps(report,ensure_ascii=False,allow_nan=False,separators=(",",":")),encoding="utf-8")
        print(json.dumps({k:v for k,v in report.items() if k!="rows"},ensure_ascii=False))


if __name__=="__main__":
    main()

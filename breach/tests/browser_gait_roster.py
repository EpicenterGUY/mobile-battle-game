"""Draft full-roster gait screen; uses real physics and Canvas, not a pose grid.

Run from repo root:
  python breach/tests/browser_gait_roster.py --report /tmp/gait-roster.json
  python breach/tests/browser_gait_roster.py --hero aurora --hero vantage

This is a screening tool, not a visual quality approval or real-device test.
"""
import argparse
import json
import math
import statistics
from pathlib import Path

from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_b294_gait import gait_metrics
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

TRACK = """({prepare,id,dir,back,fixed,burst})=>{
 const setup=eval(prepare);
 setup({id,dist:960,transcend:false});
 elapsed=20;paused=true;clearInput();reduceMotion=false;
 platforms=[{x:0,y:750,w:W}];walls=[];actors=[me];
 const a=me;
 a.x=a.px=W*.5;a.arrivalAt=-100;a.walk=0;
 const facing=back?-dir:dir;
 a.angle=facing===1?0:Math.PI;syncFacing(a);
 a.moveFace=dir;a.locomotion=makeLocomotion(a);
 if(id==='switchback')a.b46Burst=burst;
 if(fixed){a.vx=dir*220;a.gait=1;a.retreatPose=back?1:0;}
 const savedCtx=ctx,paint=drawSilhouetteLeg;
 const canvas=document.createElement('canvas');
 canvas.width=240;canvas.height=200;
 const scratch=canvas.getContext('2d');
 let feet=[];
 drawSilhouetteLeg=function(actor,x,y,k,p,color,far){
  if(actor===a)feet.push({x,y,kx:k.x,ky:k.y,fx:p.x,fy:p.y,
   sole:p.boot.soleY,foot:p.boot.f,far});
  return paint.apply(this,arguments);
 };
 const rows=[];
 try{
  for(let frame=0;frame<140;frame++){
   for(let i=0;i<4;i++){
    const style=b651Motion(a);
    const input=fixed?dir*220/(b66m1Speed(HERO[a.hero],style)*style.speed):dir;
    elapsed+=STEP;physics(a,STEP,input,false,false);
   }
   b437rUpdate(a,STEP*4);
   if(frame<20)continue;
   feet=[];ctx=scratch;
   scratch.clearRect(0,0,240,200);scratch.save();
   try{scratch.translate(120-a.x,140-a.y);drawActor(a,1);}
   finally{scratch.restore();ctx=savedCtx;}
   rows.push({x:a.x,vx:a.vx,walk:a.walk,ground:a.ground,
    facing:a.face,retreat:a.retreatPose,legs:feet});
  }
 }finally{ctx=savedCtx;drawSilhouetteLeg=paint;clearInput();}
 return rows;
}"""


def classify(rows, direction, fixed, backward):
    if not rows or any(len(r["legs"]) != 2 for r in rows):
        return {"status":"unsupported-or-incomplete", "reason":"not two rendered leg samples"}
    if any(not r["ground"] or r["vx"]*direction <= 0 for r in rows):
        return {"status":"insufficient-coverage", "reason":"left steady grounded movement"}
    if any(r["facing"] != (-direction if backward else direction) for r in rows):
        return {"status":"insufficient-coverage", "reason":"aim direction changed"}
    speeds=[abs(r["vx"]) for r in rows]
    if fixed and any(abs(v-220)>.05 for v in speeds):
        return {"status":"insufficient-coverage", "reason":"matched speed not maintained",
                "speed_range":[min(speeds),max(speeds)]}
    if any(not math.isfinite(v) for r in rows for l in r["legs"]
           for v in (l["fx"],l["fy"],l["sole"],l["kx"],l["ky"])):
        return {"status":"invalid-geometry"}
    metrics=gait_metrics(rows,direction)
    metrics["speed_mean"]=round(statistics.mean(speeds),2)
    metrics["speed_range"]=[round(min(speeds),2),round(max(speeds),2)]
    metrics["retreat_mean"]=round(statistics.mean(r["retreat"] or 0 for r in rows),3)
    metrics["frames"]=len(rows)
    if metrics["cycles"]<2:
        metrics["status"]="insufficient-coverage"
    elif metrics["crossings"]<4 or min(metrics["contact"])==0:
        metrics["status"]="review-candidate"
    else:
        metrics["status"]="screen-pass"
    return metrics


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hero",action="append")
    parser.add_argument("--root",type=Path,default=ROOT,help="serve an unchanged reference checkout")
    parser.add_argument("--report",type=Path,required=False)
    args=parser.parse_args()
    results=[]
    with serve(args.root.resolve()) as url, sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path="/usr/bin/chromium")
        try:
            with browser.new_context(viewport={"width":1280,"height":800}) as context:
                page=context.new_page()
                errors=[]
                page.on("pageerror",lambda error:errors.append(str(error)))
                page.add_init_script(FREEZE_LOOP)
                page.goto(url)
                select_hero(page,39)
                page.evaluate(OBSERVE)
                page.evaluate("window.qaManualFrames=true")
                build=page.evaluate("BREACH_BUILD")
                roster=page.evaluate("HERO.map(h=>h.id)")
                if len(roster)!=70 or len(set(roster))!=70:
                    raise RuntimeError("Unexpected roster identity")
                if args.hero and set(args.hero)-set(roster):
                    raise ValueError("Unknown hero IDs: "+str(set(args.hero)-set(roster)))
                for hero in roster:
                    if args.hero and hero not in args.hero:
                        continue
                    for burst in ([False,True] if hero=="switchback" else [False]):
                        for fixed in (True,False):
                            for back in (False,True):
                                for direction in (1,-1):
                                    rows=page.evaluate(TRACK,{"prepare":PREPARE,"id":hero,
                                        "dir":direction,"back":back,"fixed":fixed,"burst":burst})
                                    row={"id":hero,"burst":burst,"fixed":fixed,
                                         "backward":back,"direction":direction,
                                         **classify(rows,direction,fixed,back)}
                                    results.append(row)
                                    if errors:
                                        raise RuntimeError(errors)
                    print(hero,flush=True)
        finally:
            browser.close()
    summary={}
    for row in results:
        status=row["status"]
        summary[status]=summary.get(status,0)+1
    report={"build":build,"scenario_counts":summary,
            "review_ids":sorted({r["id"] for r in results if r["status"]=="review-candidate"}),
            "rows":results,"scope":"grounded base-form physics and actual Canvas; not visual approval"}
    if args.report:
        args.report.parent.mkdir(parents=True,exist_ok=True)
        args.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k!="rows"},ensure_ascii=False))


if __name__=="__main__":
    main()

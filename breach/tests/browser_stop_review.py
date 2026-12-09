"""Capture actual rendered joints through movement, stop, restart and aim reversal.

A diagnostic only: missing samples and review flags are not visual approvals.
"""
import argparse
import base64
import io
import json
import math
from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

RUN = """({prepare,id,side,reduced,liveTurn=false})=>{
 const oldRandom=Math.random;let seed=2026;
 Math.random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
 const originalArm=b162PaintArm,originalBoot=drawWardrobeBoot;
 try{
  paused=true;elapsed=35;clearInput();eval(prepare)({id,side,dist:280});
  const a=me;platforms=[{x:0,y:750,w:W}];a.arrivalAt=-100;
  a.locomotion=makeLocomotion(a);reduceMotion=reduced;visualDensity=reduced?2:0;
  const canvas=document.createElement('canvas');canvas.width=260;canvas.height=210;
  const scratch=canvas.getContext('2d'),rows=[];let arms=[],boots=[];
  b162PaintArm=function(actor,x,y,hand,...rest){
   const result=originalArm.apply(this,arguments);
   if(actor===a){
    const j=B169_WRISTS.get(actor)?.at(-1);
    if(j)arms.push({support:j.support,shoulder:[x,y],elbow:[j.ex,j.ey],hand:[hand.x,hand.y]});
   }
   return result;
  };
  drawWardrobeBoot=function(actor,p,j,far){
   if(actor===a)boots.push({far,foot:[p.x,p.y],knee:[j.x,j.y]});
   return originalBoot.apply(this,arguments);
  };
  const capture=new Set([0,12,23,24,30,40,59,60,72,83,84,96,107,108,120,143]);
  // Evidence windows from the 65b58dd full-roster continuity log.
  // Retain the original sampling and capture five neighboring frames at each measured peak.
  const peakFrames={anchor:[130],bloom:[60,142],ballast:[140],intercept:[135],tecton:[125],parallax:[60],inertia:[107],quiver:[60],monolith:[60],arcanum:[60]};
  for(const peak of peakFrames[id]||[])for(let n=peak-2;n<=peak+2;n++)capture.add(n);
  if(id==='vark')for(const n of [100,101,102,103])capture.add(n);
  for(let n=0;n<144;n++){
   const moving=n<24||n>=60&&n<84,dir=n<60?side:-side;
   const pitch=n>=108?Math.PI/2*(n-108)/35:0;
   const aim=dir===1?pitch:Math.PI-pitch;
   keys.clear();edges.clear();if(moving)keys.add(dir===1?'d':'a');
   mouse.active=true;mouse.x=(a.x+Math.cos(aim)*155-camX)*scale;
   mouse.y=(a.y+bodyPose(a).sh+Math.sin(aim)*155-camY)*scale;
   firing=n>=84&&n<108;
   tick(STEP);
   if(liveTurn)b437rUpdate(a,STEP);
   qa.poses.length=0;arms=[];boots=[];
   scratch.setTransform(1,0,0,1,0,0);scratch.fillStyle='#182635';scratch.fillRect(0,0,260,210);
   scratch.strokeStyle='#64748b';scratch.beginPath();scratch.moveTo(0,180);scratch.lineTo(260,180);scratch.stroke();
   const saved=ctx;ctx=scratch;ctx.save();
   try{ctx.translate(130,180);ctx.scale(2,2);ctx.translate(-a.x,-a.y);drawActor(a,1);}
   finally{ctx.restore();ctx=saved;}
   rows.push({n,phase:n<24?'move':n<60?'stop':n<84?'restart':n<108?'fire':'aim',
     vx:a.vx,x:a.x,face:a.face,angle:a.angle,ground:a.ground,arms,boots,
     grip:qa.poses.filter(p=>p.linked).map(p=>p.grip),
     image:capture.has(n)?canvas.toDataURL().split(',')[1]:null});
  }
  return {id,side,reduced,build:BREACH_BUILD,step:STEP,liveTurn,rows};
 }finally{b162PaintArm=originalArm;drawWardrobeBoot=originalBoot;Math.random=oldRandom;}
}"""

def finite_point(p):
    return len(p)==2 and all(type(v) in (int,float) and math.isfinite(v) for v in p)

def continuity(rows):
    # Compare the same uniquely identified painted arm between adjacent ticks.
    # Shoulder-relative coordinates remove whole-body translation. Branch changes
    # and duplicated paint roles are not silently treated as corresponding limbs.
    pairs=[]
    skipped=0
    def roles(row):
        groups={}
        for arm in row["arms"]:
            groups.setdefault(arm["support"],[]).append(arm)
        return {k:v[0] for k,v in groups.items() if len(v)==1}
    def relative(arm,key):
        return tuple(x-y for x,y in zip(arm[key],arm["shoulder"]))
    for before,after in zip(rows,rows[1:]):
        left,right=roles(before),roles(after)
        for role in set(left)|set(right):
            if role not in left or role not in right:
                skipped+=1
                continue
            a,b=left[role],right[role]
            if not all(finite_point(t[k]) for t in (a,b) for k in ("shoulder","elbow","hand")):
                skipped+=1
                continue
            elbow=math.dist(relative(a,"elbow"),relative(b,"elbow"))
            hand=math.dist(relative(a,"hand"),relative(b,"hand"))
            pairs.append({"n":after["n"],"phase":after["phase"],"support":role,
                "elbow_step":elbow,"hand_step":hand,
                "excess":max(0,elbow-hand),
                "upper_change":abs(a["upper"]-b["upper"]),
                "lower_change":abs(a["lower"]-b["lower"])})
    def top(key):
        return sorted(pairs,key=lambda p:p[key],reverse=True)[:5]
    # Stable standstill only; exclude the deceleration and reversal windows.
    quiet=[r for r in rows[40:60] if abs(r["vx"])<.1 and r["ground"]]
    foot_steps=[]
    for a,b in zip(quiet,quiet[1:]):
        if b["n"]!=a["n"]+1:continue
        for far in (False,True):
            x=[p for p in a["boots"] if p["far"]==far]
            y=[p for p in b["boots"] if p["far"]==far]
            if len(x)!=1 or len(y)!=1:continue
            if not finite_point(x[0]["foot"]) or not finite_point(y[0]["foot"]):continue
            foot_steps.append(math.dist((x[0]["foot"][0]+a["x"],x[0]["foot"][1]),
                                        (y[0]["foot"][0]+b["x"],y[0]["foot"][1])))
    return {"matched":len(pairs),"skipped":skipped,"top_elbow":top("elbow_step"),
            "top_excess":top("excess"),"top_upper_change":top("upper_change"),
            "top_lower_change":top("lower_change"),"quiet_frames":len(quiet),
            "quiet_foot_pairs":len(foot_steps),"quiet_foot_max":max(foot_steps,default=None)}

def summarize(case,out):
    rows=case["rows"]
    assert len(rows)==144
    invalid=[]
    missing=[]
    review=[]
    images=[]
    for row in rows:
        n=row["n"]
        if not row["arms"] or not row["boots"]:
            missing.append(n)
        for arm in row["arms"]:
            if not all(finite_point(arm[k]) for k in ("shoulder","elbow","hand")):
                invalid.append(n)
                continue
            arm["upper"]=math.dist(arm["shoulder"],arm["elbow"])
            arm["lower"]=math.dist(arm["elbow"],arm["hand"])
        for boot in row["boots"]:
            if not all(finite_point(boot[k]) for k in ("foot","knee")):
                invalid.append(n)
        for g in row["grip"]:
            if type(g) not in (int,float) or not math.isfinite(g) or g<0:
                invalid.append(n)
            elif g>=.25:
                review.append(n)
        raw=row.pop("image")
        if raw:
            images.append((row,Image.open(io.BytesIO(base64.b64decode(raw))).convert("RGB")))
    sheet=Image.new("RGB",(1040,((len(images)+3)//4)*238),"#101b26")
    draw=ImageDraw.Draw(sheet)
    for i,(row,img) in enumerate(images):
        x=i%4*260;y=i//4*238
        sheet.paste(img,(x,y+28))
        draw.text((x+4,y+5),f'{row["n"]:03} {row["phase"]} vx={row["vx"]:.1f}',fill="white")
    name=f'{case["id"]}-{case["side"]:+d}-{int(case["reduced"])}'
    sheet.save(out/(name+".png"))
    case.update(continuity=continuity(rows),sheet=name+".png",invalid=sorted(set(invalid)),missing=missing,grip_review=sorted(set(review)),
        movement={"initial_peak":max(abs(r["vx"]) for r in rows[:24]),
                  "stop_speed":abs(rows[59]["vx"]),
                  "restart_peak":max(abs(r["vx"]) for r in rows[60:84])})
    return case

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--hero",action="append")
    p.add_argument("--all",action="store_true")
    p.add_argument("--live-turn", action="store_true", help="Advance the renderer turn clock during fixed-step playback")
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=ROOT)
    p.add_argument("--vark-grip",action="store_true",help="Reject folded Levant arm segments while checking movement and attacks")
    args=p.parse_args()
    root=args.root.resolve()
    roster=[h for _,h in json.loads((root/"breach/standards/roster-order.json").read_text(encoding="utf-8"))["order"]]
    assert len(roster)==len(set(roster))==70
    ids=roster if args.all else args.hero or ["aegis","switchback","caliber","aurora"]
    if not set(ids)<=set(roster) or len(set(ids))!=len(ids):
        p.error("unknown or repeated hero")
    args.out.mkdir(parents=True,exist_ok=True)
    cases=[]
    with serve(root) as url,sync_playwright() as pw,pw.chromium.launch(executable_path="/usr/bin/chromium") as browser:
        for hero in ids:
            with browser.new_context(viewport={"width":1280,"height":800},service_workers="block") as context:
                page=context.new_page()
                errors=[]
                page.on("pageerror",lambda e:errors.append(str(e)))
                page.add_init_script(FREEZE_LOOP);page.goto(url);select_hero(page,roster.index(hero))
                page.evaluate(OBSERVE);page.evaluate("window.qaManualFrames=true")
                for side in (1,-1):
                    for reduced in (False,True):
                        data=page.evaluate(RUN,dict(prepare=PREPARE,id=hero,side=side,reduced=reduced,liveTurn=args.live_turn))
                        if errors:raise RuntimeError(str(errors))
                        cases.append(summarize(data,args.out))
    report={"cases":cases,"limits":"Base forms, fixed steps, PC viewport, actor-local captures; numeric screening only, not motion quality approval."}
    (args.out/"report.json").write_text(json.dumps(report,ensure_ascii=False,allow_nan=False),encoding="utf-8")
    for c in cases:
        print(c["id"],c["side"],c["reduced"],c["movement"],"missing",len(c["missing"]),"grip flags",len(c["grip_review"]),flush=True)
        m=c["continuity"]
        print("CONTINUITY",json.dumps({"id":c["id"],"side":c["side"],"reduced":c["reduced"],
            "matched":m["matched"],"skipped":m["skipped"],"elbow":m["top_elbow"][:1],
            "excess":m["top_excess"][:1],"quiet_foot_max":m["quiet_foot_max"],
            "quiet_frames":m["quiet_frames"]},separators=(",",":")),flush=True)
    if args.vark_grip:
        vark_cases=[c for c in cases if c["id"]=="vark"]
        assert len(vark_cases)==4, "Vark grip comparison expects both sides and motion settings"
        for c in vark_cases:
            shortest=min((min(arm["upper"],arm["lower"]), row["n"])
                         for row in c["rows"] for arm in row["arms"])
            assert shortest[0]>3.5, (c["side"],c["reduced"],shortest)
    assert all(not c["invalid"] and c["movement"]["initial_peak"]>0 and c["movement"]["restart_peak"]>0 and c["movement"]["stop_speed"]<.1 for c in cases)

if __name__=="__main__":
    main()

"""Focused stop captures with physical gait slots and rendered sole height."""
import browser_stop_review as review
import json
import math
import sys
from pathlib import Path

def replace_once(s,old,new):
    if s.count(old)!=1:
        raise RuntimeError("capture hook changed: "+old)
    return s.replace(old,new)

run=review.RUN
run=replace_once(run,"const originalArm=b162PaintArm,originalBoot=drawWardrobeBoot;",
"""const originalArm=b162PaintArm,originalBoot=drawWardrobeBoot,originalLeg=b66d1gLegPose;
 const tracks=new WeakMap();let trackActor=null;
 b66d1gLegPose=function(actor,rig,offset,...rest){
   const pose=originalLeg.apply(this,arguments);
   if(actor===trackActor&&pose?.p){
     const rifle=rig.b293RifleLower,prism=rig.b291Prism;
     const slot=rifle&&rifle.face<0?1-offset:offset;
     tracks.set(pose.p,{slot,mode:rifle?'rifle':prism?'prism':'render-slot',
       lowerFacing:rifle?.face??prism?.facing??actor.face,
       hip:[pose.ax,pose.hip],soleY:pose.p.boot?.soleY??null,
       hero:actor.hero,readyWeight:rig.b66d1?.weight??0,idle:!!rig.body.idle,
       bend:pose.p.bend??null,stride:rig.body.stride??0,
       upperLength:Math.hypot(pose.j.x-pose.ax,pose.j.y-pose.hip),
       lowerLength:Math.hypot(pose.p.x-pose.j.x,pose.p.y-pose.j.y)});
   }
   return pose;
 };""")
run=replace_once(run,"const a=me;platforms=", "const a=me;trackActor=a;platforms=")
run=replace_once(run,"boots.push({far,foot:[p.x,p.y],knee:[j.x,j.y]})",
                 "boots.push({far,foot:[p.x,p.y],knee:[j.x,j.y],track:tracks.get(p)??null})")
run=replace_once(run,"drawWardrobeBoot=originalBoot;Math.random=oldRandom;",
                 "drawWardrobeBoot=originalBoot;b66d1gLegPose=originalLeg;Math.random=oldRandom;")
review.RUN=run

def rank(case):
    rows=case["rows"]
    assert all(len(r["boots"])==2 and all(b["track"] is not None for b in r["boots"]) for r in rows), case["id"]
    result=[]
    def by(row,physical):
        out={b["track"]["slot"] if physical else b["far"]:b for b in row["boots"]}
        assert len(out)==2
        return out
    for a,b in zip(rows,rows[1:]):
        n=b["n"]
        if not 24<=n<84 or not a["ground"] or not b["ground"]:
            continue
        for physical in (False,True):
            aa,bb=by(a,physical),by(b,physical)
            for role,x in aa.items():
                y=bb[role]
                p,q=x["track"],y["track"]
                if p["soleY"] is None or q["soleY"] is None:continue
                dx=y["foot"][0]+b["x"]-x["foot"][0]-a["x"]
                knee=math.dist(x["knee"],y["knee"])
                foot=math.dist(x["foot"],y["foot"])
                result.append(dict(n=n,physical=physical,role=role,dx=dx,
                    knee_excess=max(0,knee-foot),sole_contact=abs(p["soleY"])<=.05 and abs(q["soleY"])<=.05,
                    from_slot=p["slot"],to_slot=q["slot"],facing=[p["lowerFacing"],q["lowerFacing"]],
                    vx=b["vx"], ready=[p["readyWeight"],q["readyWeight"]],
                    bend=[p["bend"],q["bend"]],idle=[p["idle"],q["idle"]],
                    length_delta=max(abs(q[k]-p[k]) for k in ("upperLength","lowerLength"))))
    out={}
    for phase,lo,hi in (("decel",24,40),("stop",40,60),("restart",60,84)):
        for physical in (False,True):
            seq=[r for r in result if lo<=r["n"]<hi and r["physical"]==physical]
            out[f"{phase}_{physical}"]=dict(
                max_step=sorted(seq,key=lambda r:abs(r["dx"]),reverse=True)[:3],
                contact_step=sorted((r for r in seq if r["sole_contact"]),key=lambda r:abs(r["dx"]),reverse=True)[:3],
                knee=sorted(seq,key=lambda r:r["knee_excess"],reverse=True)[:3],
                lengths=sorted(seq,key=lambda r:r["length_delta"],reverse=True)[:3])
    # Screen actual standing silhouette, independently of frame-to-frame smoothness.
    # 180 degrees is straight; smaller angles indicate deeper knee flexion.
    poses=[]
    for row in rows:
        if not 40<=row["n"]<60 or not row["ground"]:continue
        for slot,boot in by(row,True).items():
            track=boot["track"]
            hip,knee,foot=track["hip"],boot["knee"],boot["foot"]
            u=[hip[i]-knee[i] for i in range(2)]
            v=[foot[i]-knee[i] for i in range(2)]
            norm=math.hypot(*u)*math.hypot(*v)
            if norm<=1e-9:continue
            angle=math.degrees(math.acos(max(-1,min(1,sum(x*y for x,y in zip(u,v))/norm))))
            poses.append(dict(n=row["n"],slot=slot,knee_angle=angle,
                ready=track["readyWeight"],vx=row["vx"],hip=hip,knee=knee,foot=foot))
    standing=dict(samples=len(poses),deepest=sorted(poses,key=lambda p:p["knee_angle"])[:3],
        settled_deepest=sorted((p for p in poses if abs(p["vx"])<=.05),
                               key=lambda p:p["knee_angle"])[:3])
    return dict(id=case["id"],side=case["side"],reduced=case["reduced"],results=out,standing=standing)

if __name__=="__main__":
    review.main()
    path=Path(sys.argv[sys.argv.index("--out")+1])
    cases=json.loads((path/"report.json").read_text())["cases"]
    results=[rank(c) for c in cases]
    (path/"track-ranking.json").write_text(json.dumps(results,indent=2,allow_nan=False))
    for r in results:
        print("TRACK",json.dumps(r,separators=(",",":")),flush=True)

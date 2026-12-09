"""Rank lower-body transition anomalies using saved browser_stop_review reports.

Screening only: lower visible boot is a contact proxy, not a physics contact flag.
No new browser execution. Do not compare far/near roles across facing reversals.
"""
import argparse
import json
import math
from pathlib import Path

def unique_boots(row):
    return {role: boots[0] for role in (False, True)
            if len(boots := [b for b in row["boots"] if b["far"] == role]) == 1}

def summarize(case):
    rows=case["rows"]
    assert len(rows)==144 and [r["n"] for r in rows]==list(range(144))
    phases={"deceleration": [], "restart": [], "steady_stop": []}
    skips=0
    for a,b in zip(rows,rows[1:]):
        n=b["n"]
        phase=("deceleration" if 24<=n<40 else "steady_stop" if 40<=n<60
               else "restart" if 60<=n<84 else None)
        if phase is None:
            continue
        aa,bb=unique_boots(a),unique_boots(b)
        if a["face"]!=b["face"] or not a["ground"] or not b["ground"] or len(aa)!=2 or len(bb)!=2:
            skips+=1
            continue
        for role in (False,True):
            x,y=aa[role],bb[role]
            foot=math.dist(x["foot"],y["foot"])
            knee=math.dist(x["knee"],y["knee"])
            # Renderer uses actor-local joints; translate x to world space.
            world_dx=(y["foot"][0]+b["x"])-(x["foot"][0]+a["x"])
            # Near the lower visible boot at both endpoints, with little vertical motion.
            # This is only a heuristic for possible planted-foot sliding.
            low=all(v[role]["foot"][1]>=max(t["foot"][1] for t in v.values())-0.5 for v in (aa,bb))
            contact_proxy=low and abs(y["foot"][1]-x["foot"][1])<=0.5
            phases[phase].append(dict(n=n,far=role,vx=b["vx"],
                knee_step=knee,foot_step=foot,knee_excess=max(0,knee-foot),
                world_dx=world_dx,contact_proxy=contact_proxy))
    result={}
    for name,items in phases.items():
        planted=[v for v in items if v["contact_proxy"]]
        result[name]=dict(samples=len(items),contact_proxy_samples=len(planted),
            knee_excess_top=sorted(items,key=lambda v:v["knee_excess"],reverse=True)[:3],
            slip_proxy_top=sorted(planted,key=lambda v:abs(v["world_dx"]),reverse=True)[:3])
    return dict(id=case["id"],side=case["side"],reduced=case["reduced"],skipped_pairs=skips,phases=result)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("report",type=Path)
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    cases=json.loads(args.report.read_text())["cases"]
    assert len(cases)==len({(c["id"],c["side"],c["reduced"]) for c in cases})==280
    rows=[summarize(c) for c in cases]
    ranking={}
    for phase in ("deceleration","restart","steady_stop"):
        for field,metric in (("knee_excess_top",lambda v:v["knee_excess"]),
                             ("slip_proxy_top",lambda v:abs(v["world_dx"]))):
            best={}
            for r in rows:
                items=r["phases"][phase][field]
                if not items:continue
                v=items[0]
                item=dict(id=r["id"],side=r["side"],reduced=r["reduced"],**v)
                if r["id"] not in best or metric(item)>metric(best[r["id"]]):
                    best[r["id"]]=item
            key=phase+"_"+field
            ranking[key]=sorted(best.values(),key=metric,reverse=True)
            print(key,json.dumps(ranking[key][:8],separators=(",",":")))
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(dict(cases=rows,ranking=ranking,
        limits="Contact proxy only; verify video and authored special poses before engine changes."),indent=2,allow_nan=False))

if __name__=="__main__":
    main()

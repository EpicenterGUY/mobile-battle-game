"""Screen actual gait-roster reports for coverage and measurable regressions.

No universal quality score. Does not approve motion or change the engine.
"""
import argparse
import json
import math
from pathlib import Path
from collections import Counter
from gait_digest import load

METRICS=("plant_drift","cycles","crossings","contact")
PASS="screen-pass"


def measure(row):
    if row["status"]!=PASS:
        return None
    values=[row.get(k) for k in METRICS]
    drift,cycles,crossings,contact=values
    def number(v):
        return type(v) in (int,float) and math.isfinite(v) and v>=0
    if not all(number(v) for v in (drift,cycles,crossings)) or not isinstance(contact,list) or len(contact)!=2 or not all(number(v) for v in contact):
        raise ValueError("invalid passing metrics")
    if cycles<2 or crossings<4 or min(contact)==0:
        raise ValueError("passing status contradicts gait metrics")
    return drift,cycles,crossings,min(contact)


def assess(before,after,expected,drift_delta=1.0):
    old,a=before; new,b=after
    def wanted():
        return {(h,burst,fixed,back,direction) for h in expected
                for burst in ([False,True] if h=="switchback" else [False])
                for fixed in (True,False) for back in (True,False) for direction in (1,-1)}
    keys=wanted()
    missing=sorted(keys-b.keys())
    missing_baseline=sorted(keys-a.keys())
    extra=sorted(b.keys()-keys)
    flags=[]
    for key in sorted(keys&b.keys()):
        row=b[key]; v=measure(row)
        prev=a.get(key)
        p=measure(prev) if prev else None
        if v is None:
            flags.append({"case":key,"kind":"screen_not_passed","status":row["status"],"reason":row.get("reason")})
        elif p is not None:
            if v[0]-p[0]>=drift_delta:
                flags.append({"case":key,"kind":"contact_drift_increase","before":p[0],"after":v[0],"delta":round(v[0]-p[0],2)})
            if v[2]<p[2]:
                flags.append({"case":key,"kind":"fewer_leg_crossings","before":p[2],"after":v[2]})
    return {"baseline_build":old["build"],"candidate_build":new["build"],"expected_cases":len(keys),
            "covered_cases":len(keys&b.keys()),"missing":missing,"missing_baseline":missing_baseline,"unexpected":extra,
            "candidate_status_counts":dict(Counter(b[k]["status"] for k in keys&b.keys())),
            "review_flags":flags,"flag_counts":dict(Counter(r["kind"] for r in flags)),
            "drift_review_threshold_px_per_sample":drift_delta,
            "limits":"Relative gait screen only. Flags are review candidates, not diagnoses or visual approval. No arm, weapon or attack assessment."}


def self_test():
    keys={( "fixture",False,f,b,d) for f in (True,False) for b in (True,False) for d in (1,-1)}
    row={"status":PASS,"plant_drift":2,"cycles":3,"crossings":6,"contact":[20,20]}
    a={k:dict(row) for k in keys}; b={k:dict(row) for k in keys}
    info={"build":"fixture"}
    assert not assess((info,a),(info,b),["fixture"])["review_flags"]
    key=next(iter(keys));b[key]["plant_drift"]=4
    assert assess((info,a),(info,b),["fixture"])["flag_counts"]=={"contact_drift_increase":1}
    del b[key]
    assert len(assess((info,a),(info,b),["fixture"])["missing"])==1
    b[key]={**row,"status":"unsupported-or-incomplete"}
    assert assess((info,a),(info,b),["fixture"])["flag_counts"]=={"screen_not_passed":1}
    print("PASS motion screen: equal, relative drift, missing and unsupported coverage")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("before",type=Path,nargs="?")
    p.add_argument("after",type=Path,nargs="?")
    p.add_argument("--hero",action="append")
    p.add_argument("--drift-delta",type=float,default=1.0)
    p.add_argument("--self-test",action="store_true")
    args=p.parse_args()
    if args.self_test:
        self_test()
    elif args.before and args.after and math.isfinite(args.drift_delta) and args.drift_delta>0:
        roster=json.loads((Path(__file__).resolve().parents[1]/"standards/roster-order.json").read_text(encoding="utf-8"))["order"]
        ids=[h for _,h in roster]
        if args.hero and set(args.hero)-set(ids):
            p.error("unknown hero")
        a,ar,ah,_=load(args.before);b,br,bh,_=load(args.after)
        result=assess((a,ar),(b,br),args.hero or ids,args.drift_delta)
        result.update(baseline_sha256=ah,candidate_sha256=bh)
        print(json.dumps(result,ensure_ascii=False,allow_nan=False,separators=(",",":")))
    else:
        p.error("provide two reports and positive review threshold")

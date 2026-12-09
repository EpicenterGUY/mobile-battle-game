"""Compare two browser_stop_review report.json files without rerunning Chromium.

Diagnostic, not an automatic visual approval. Uses matched hero/side/quality,
tick and uniquely identified arm role; records projected length loss separately.
"""
import argparse
import json
import math
from pathlib import Path

def load(path):
    cases=json.loads(path.read_text(encoding="utf-8"))["cases"]
    out={}
    for c in cases:
        key=(c["id"],c["side"],c["reduced"])
        if key in out:
            raise ValueError(f"duplicate case {key}")
        out[key]=c
    return out

def roles(row):
    groups={}
    for arm in row["arms"]:
        groups.setdefault(arm["support"],[]).append(arm)
    return {k:v[0] for k,v in groups.items() if len(v)==1}

def length(arm,a,b):
    return math.dist(arm[a],arm[b])

def compare(a,b):
    if a["step"]!=b["step"]:
        raise ValueError("different simulation steps")
    old={r["n"]:r for r in a["rows"]}
    new={r["n"]:r for r in b["rows"]}
    if old.keys()!=new.keys() or len(old)!=144:
        raise ValueError("different or incomplete tick sets")
    losses=[]
    unmatched=0
    anchor_max=0.0
    for n,x in old.items():
        y=new[n]
        if x["phase"]!=y["phase"]:
            raise ValueError(f"phase mismatch at {n}")
        aa,bb=roles(x),roles(y)
        unmatched+=len(aa.keys()^bb.keys())+len(x["arms"])-len(aa)+len(y["arms"])-len(bb)
        for role in aa.keys()&bb.keys():
            p,q=aa[role],bb[role]
            anchor_max=max(anchor_max,math.dist(p["shoulder"],q["shoulder"]),math.dist(p["hand"],q["hand"]))
            for part,u,v in (("upper","shoulder","elbow"),("lower","elbow","hand")):
                before,after=length(p,u,v),length(q,u,v)
                if not math.isfinite(before+after):
                    raise ValueError("nonfinite segment")
                losses.append(dict(n=n,phase=x["phase"],support=role,part=part,
                    before=before,after=after,loss=before-after,
                    fraction=(before-after)/before if before>1e-6 else None))
    def peak(c,k,v):
        return max((p[v] for p in c["continuity"][k]),default=None)
    return dict(matched_segments=len(losses),unmatched_roles=unmatched,
        anchor_max=anchor_max,
        excess_before=peak(a,"top_excess","excess"),
        excess_after=peak(b,"top_excess","excess"),
        quiet_foot_before=a["continuity"]["quiet_foot_max"],
        quiet_foot_after=b["continuity"]["quiet_foot_max"],
        invalid_before=a["invalid"],invalid_after=b["invalid"],
        missing_before=a["missing"],missing_after=b["missing"],
        grip_before=a["grip_review"],grip_after=b["grip_review"],
        worst_loss=sorted(losses,key=lambda p:p["loss"],reverse=True)[:10],
        worst_fraction=sorted((p for p in losses if p["fraction"] is not None),
                              key=lambda p:p["fraction"],reverse=True)[:10])

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("baseline",type=Path)
    p.add_argument("candidate",type=Path)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--allow-subset",action="store_true")
    args=p.parse_args()
    old,new=load(args.baseline),load(args.candidate)
    if not new or not new.keys()<=old.keys() or (not args.allow_subset and old.keys()!=new.keys()):
        p.error("case coverage differs; use --allow-subset for a deliberate focused comparison")
    rows=[dict(id=k[0],side=k[1],reduced=k[2],**compare(old[k],new[k])) for k in sorted(new)]
    result=dict(baseline_cases=len(old),candidate_cases=len(new),cases=rows,
                limits="Projected 2D segment lengths, not anatomical 3D lengths; manual image comparison required.")
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,allow_nan=False),encoding="utf-8")
    for row in rows:
        top=row["worst_loss"][0] if row["worst_loss"] else None
        print(row["id"],row["side"],row["reduced"],"excess",row["excess_before"],"->",row["excess_after"],
              "worst projected shortening",top,"anchor delta",row["anchor_max"],"unmatched",row["unmatched_roles"])

if __name__=="__main__":
    main()

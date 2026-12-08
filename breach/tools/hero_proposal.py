"""Verify a review-only proposal against its original and edited design drafts.

Does not apply changes, approve quality, or register a hero.
"""
import argparse
import json
import math
from pathlib import Path

from hero_draft import read, inspect, compatibility, roster_lock, SCHEMA


def unique_object(pairs):
    out={}
    for k,v in pairs:
        if k in out:
            raise ValueError("duplicate JSON key")
        out[k]=v
    return out


def strict_read(path):
    def reject(x):
        raise ValueError("nonfinite JSON number")
    if path.stat().st_size>1048576:
        raise ValueError("input larger than 1 MiB")
    return json.loads(path.read_text(encoding="utf-8"),object_pairs_hook=unique_object,parse_constant=reject)


def equal(a,b):
    if type(a) is bool or type(b) is bool:
        return type(a) is type(b) and a==b
    if isinstance(a,(int,float)) and isinstance(b,(int,float)):
        return math.isfinite(a) and math.isfinite(b) and a==b
    if type(a) is not type(b):
        return False
    if isinstance(a,dict):
        return a.keys()==b.keys() and all(equal(a[k],b[k]) for k in a)
    if isinstance(a,list):
        return len(a)==len(b) and all(equal(x,y) for x,y in zip(a,b))
    return a==b


def diff(a,b,path=()):
    if isinstance(a,dict) and isinstance(b,dict):
        rows=[]
        for key in sorted(a.keys()|b.keys(),key=lambda k:k.encode("utf-16-be",errors="surrogatepass")):
            p=list(path+(key,))
            if key not in a:
                rows.append(dict(path=p,beforePresent=False,afterPresent=True,after=b[key]))
            elif key not in b:
                rows.append(dict(path=p,beforePresent=True,afterPresent=False,before=a[key]))
            else:
                rows.extend(diff(a[key],b[key],path+(key,)))
        return rows
    if equal(a,b):
        return []
    return [dict(path=list(path),beforePresent=True,afterPresent=True,before=a,after=b)]


def verify(original,edited,proposal,order,schema):
    for draft in (original,edited):
        if not isinstance(draft,dict) or draft.get("schemaVersion")!=1 or type(draft.get("schemaVersion")) is bool:
            raise ValueError("expected version 1 draft object")
        if compatibility(draft,order):
            raise ValueError("invalid identity or roster slot")
        if draft["identity"]["id"] not in dict((h,i) for i,h in order):
            raise ValueError("existing roster only")
        if not isinstance(draft.get("evidence"),dict) or draft["evidence"].get("status")!="draft":
            raise ValueError("draft status required")
    a,b=original["identity"],edited["identity"]
    if not equal([a["id"],a["legacyIndex"]],[b["id"],b["legacyIndex"]]):
        raise ValueError("locked identity changed")
    rows=diff(original,edited)
    expected=dict(kind="breach-design-proposal",version=1,hero=a["id"],slot=a["legacyIndex"],
                  baseline="imported local draft; not verified runtime",status="review-only",changes=rows)
    if not rows or not equal(expected,proposal):
        raise ValueError("proposal does not exactly describe the supplied drafts")
    issues=inspect(edited,schema,order)
    return {"state":"EXACT_DRAFT_DIFF","hero":a["id"],"changed_fields":len(rows),
            "paths":[r["path"] for r in rows],"draft_schema":"INCOMPLETE_OR_INVALID" if issues else "VALID_DESIGN_ONLY",
            "schema_issue_count":len(issues),"issue_sample":[s[:240] for s in issues[:8]],
            "limits":"Original draft is not verified runtime. No application, registration or approval."}


def self_test():
    import copy
    from hero_draft import TEMPLATE
    schema,order=read(SCHEMA),roster_lock()
    a=read(TEMPLATE)
    a["identity"].update(id="rupture",legacyIndex=0)
    b=copy.deepcopy(a)
    b["stats"]["health"]=175
    p=dict(kind="breach-design-proposal",version=1,hero="rupture",slot=0,
           baseline="imported local draft; not verified runtime",status="review-only",changes=diff(a,b))
    assert verify(a,b,p,order,schema)["state"]=="EXACT_DRAFT_DIFF"
    for bad in ({**p,"changes":[]},{**p,"slot":False},{**p,"status":"approved"}):
        try:
            verify(a,b,bad,order,schema)
        except ValueError:
            pass
        else:
            raise AssertionError("accepted altered proposal")
    assert diff({"x":None},{})==[dict(path=["x"],beforePresent=True,afterPresent=False,before=None)]
    assert diff([1,2],[2,1])[0]["path"]==[]
    assert not equal(True,1)
    print("PASS exact proposal, missing/null, array, identity and approval guards")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--original",type=Path)
    p.add_argument("--edited",type=Path)
    p.add_argument("--proposal",type=Path)
    p.add_argument("--self-test",action="store_true")
    args=p.parse_args()
    if args.self_test:
        self_test()
    elif args.original and args.edited and args.proposal:
        try:
            result=verify(*(strict_read(x) for x in (args.original,args.edited,args.proposal)),roster_lock(),read(SCHEMA))
        except (OSError,ValueError,KeyError,TypeError,OverflowError,RecursionError) as e:
            p.exit(2,"Verification failed: "+str(e)+"\n")
        print(json.dumps(result,ensure_ascii=False,allow_nan=False,separators=(",",":")))
    else:
        p.error("provide original, edited and proposal JSON files")

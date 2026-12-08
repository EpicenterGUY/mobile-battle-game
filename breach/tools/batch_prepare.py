"""Prepare one bounded hero batch navigation packet from a current index.

Planning only: no runtime edits, tests skipped, or quality approval.
"""
import argparse
import json
import re
from pathlib import Path

from dev_plan import BASELINE
from hero_index import GROUPS, load_current
from hero_batch import collect


def prepare(data, names, groups, limit):
    batch = collect(data,names,groups,limit)
    ids = [h["id"] for h in batch["heroes"]]
    if any(not re.fullmatch(r"[a-z0-9_-]+",hid) for hid in ids):
        raise ValueError("invalid hero ID")
    flags = [v for hid in ids for v in ("--hero",hid)]
    return {"navigation":batch,
            "required_baseline":BASELINE,
            "suggested_checks":[
                ["python","breach/tests/browser_gait_roster.py",*flags,"--report","/tmp/breach-target-gait.json"],
                ["python","breach/tests/browser_gait_visual_review.py","--reference","<previous-checkout>",*flags,"--out","/tmp/breach-target-visual"],
                ["python","breach/tests/browser_b297.py","--reference","<previous-checkout>","--focused-only"],
                ["python","breach/tests/browser_b294.py","--match-only"]],
            "required_review":["Read AGENTS.md and latest relevant handoff.",
                "Inspect full functions, callers, late overrides and shared dependencies.",
                "Verify all 12 existing checklist categories and actual target skill paths.",
                "Repeat relevant prior heroes and unresolved regressions.",
                "Add target-specific combat, FX, ultimate, input, AI and team probes.",
                "Inspect visual before/after, physical device and gameplay quality separately."],
            "limits":"Navigation and additive test suggestions only; historical tests do not establish target coverage. No execution or approval."}


def self_test():
    r={"path":"breach/index.html","line":3,"symbol_hint":"shared"}
    def hero(i,n):
        return {"index":i,"id":n,"name":n,"ko":n,"role":"test",
                "hits":{g:[r] for g in GROUPS},"counts":{g:2 for g in GROUPS}}
    data={"source_digest":"fixture","heroes":[hero(0,"a"),hero(1,"b")]}
    out=prepare(data,["a","b"],["combat"],1)
    assert len(out["navigation"]["locations"])==1
    assert len(out["suggested_checks"])==4 and out["required_baseline"]==BASELINE
    assert out["suggested_checks"][0].count("--hero")==2
    assert out["navigation"]["heroes"][0]["groups"]["combat"]["not_shown"]==1
    assert any("12" in x for x in out["required_review"])
    print("PASS batch preparation: shared navigation, baseline and mandatory review retained")


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--index",type=Path)
    p.add_argument("--hero",action="append",default=[])
    p.add_argument("--group",action="append",choices=GROUPS)
    p.add_argument("--limit",type=int,default=3)
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test:
        self_test()
    elif a.index and 1<=len(a.hero)<=12 and 1<=a.limit<=12:
        print(json.dumps(prepare(load_current(a.index),a.hero,list(dict.fromkeys(a.group or GROUPS)),a.limit),ensure_ascii=False,separators=(",",":")))
    else:
        p.error("provide current --index, 1-12 heroes and limit 1-12")

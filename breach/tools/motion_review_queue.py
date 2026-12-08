"""Summarize a motion assessment into a bounded, actionable review queue.

The raw assessment remains the source of truth; no automatic quality approval.
"""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path


def summarize(report, limit=6):
    expected=report["expected_cases"]
    covered=report["covered_cases"]
    missing=report["missing"]
    baseline=report["missing_baseline"]
    flags=report["review_flags"]
    if type(expected) is not int or type(covered) is not int or not 0<=covered<=expected or len(missing)!=expected-covered:
        raise ValueError("inconsistent coverage")
    if sum(report["candidate_status_counts"].values())!=covered:
        raise ValueError("inconsistent status counts")
    if dict(Counter(f["kind"] for f in flags))!=report["flag_counts"]:
        raise ValueError("inconsistent flag counts")
    groups=defaultdict(lambda:{"cases":set(),"kinds":Counter(),"examples":[]})
    def add(case,kind,example):
        if not isinstance(case,(list,tuple)) or len(case)!=5 or not isinstance(case[0],str):
            raise ValueError("invalid case identity")
        g=groups[case[0]]
        g["cases"].add(tuple(case))
        g["kinds"][kind]+=1
        if len(g["examples"])<3:
            g["examples"].append(example)
    for kind,items in (("missing_candidate",missing),("missing_baseline",baseline),("unexpected_case",report["unexpected"])):
        for case in items:
            add(case,kind,{"case":case,"kind":kind})
    for flag in flags:
        add(flag["case"],flag["kind"],flag)
    priority={"missing_candidate","missing_baseline","unexpected_case","screen_not_passed"}
    rows=[{"hero":hero,"affected_cases":len(g["cases"]),"review_counts":dict(g["kinds"]),
           "coverage_or_screen_issue":bool(priority&g["kinds"].keys()),"examples":g["examples"]}
          for hero,g in groups.items()]
    rows.sort(key=lambda r:(not r["coverage_or_screen_issue"],-r["affected_cases"],r["hero"]))
    return {"baseline_build":report["baseline_build"],"candidate_build":report["candidate_build"],
            "expected_cases":expected,"covered_cases":covered,
            "status_counts":report["candidate_status_counts"],"flag_counts":report["flag_counts"],
            "heroes_requiring_review":len(rows),"review_queue":rows[:limit],
            "heroes_not_shown":max(0,len(rows)-limit),
            "limits":"Review ordering, not a score. Inspect original cases and motion in browser. No automatic approval."}


def self_test():
    case=["a",False,True,False,1]
    case2=["b",False,True,True,1]
    report={"baseline_build":"B0","candidate_build":"B1","expected_cases":2,"covered_cases":1,
            "missing":[case2],"missing_baseline":[],"unexpected":[],
            "candidate_status_counts":{"screen-pass":1},
            "review_flags":[{"case":case,"kind":"contact_drift_increase","delta":2}],
            "flag_counts":{"contact_drift_increase":1}}
    result=summarize(report,1)
    assert result["review_queue"][0]["hero"]=="b"
    assert result["heroes_not_shown"]==1
    assert result["heroes_requiring_review"]==2
    try:
        summarize({**report,"flag_counts":{}},1)
    except ValueError:
        pass
    else:
        raise AssertionError("inconsistent counts accepted")
    print("PASS motion queue: missing-first review, bounded examples, preserved totals and count guard")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("report",type=Path,nargs="?")
    p.add_argument("--limit",type=int,choices=range(1,71),default=6)
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test:
        self_test()
    elif a.report:
        data=json.loads(a.report.read_text(encoding="utf-8"))
        print(json.dumps(summarize(data,a.limit),ensure_ascii=False,allow_nan=False,separators=(",",":")))
    else:
        p.error("provide assessment report")

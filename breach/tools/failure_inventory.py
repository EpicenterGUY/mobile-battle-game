"""Group byte-identical failure logs without conflating different test outcomes.

Local read-only analysis. Matching log bytes are not proof of a common cause.
"""
import argparse
import json
import tempfile
from pathlib import Path

from failure_digest import failures


def inventory(paths, lines=24, width=240):
    groups = {}
    summaries = []
    for path in paths:
        data = failures(path, lines, width)
        row = {k:data[k] for k in ("status","head","dirty","profile","summary_sha256","setup_error")}
        row["path"] = str(path.resolve())
        row["failed_steps"] = []
        for item in data["failed_steps"]:
            step = {k:v for k,v in item.items() if k!="evidence"}
            if "evidence" in item:
                evidence = item["evidence"]
                sha = evidence["sha256"]
                groups.setdefault(sha,evidence)
                step["log_sha256"] = sha
            row["failed_steps"].append(step)
        summaries.append(row)
    return {"summaries":summaries,"unique_failure_logs":list(groups.values()),
            "failure_occurrences":sum(len(x["failed_steps"]) for x in summaries),
            "limits":"Exact byte grouping only. Inspect original logs and relevant source; do not infer identical root cause or skip verification."}


def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        paths=[]
        for i,text in enumerate(("AssertionError: A","AssertionError: A","AssertionError: B")):
            d=root/str(i); d.mkdir()
            (d/"test.log").write_text(text,encoding="utf-8")
            p=d/"summary.json"
            p.write_text(json.dumps({"head":str(i),"dirty":False,"profile":"full","passed":False,
                       "expected_steps":["test"],"steps":[{"name":"test","exit":1,"log":"test.log"}]}),encoding="utf-8")
            paths.append(p)
        out=inventory(paths)
        assert out["failure_occurrences"]==3 and len(out["unique_failure_logs"])==2
        assert [x["head"] for x in out["summaries"]]==["0","1","2"]
        assert all(x["status"]=="FAILED" for x in out["summaries"])
        assert out["summaries"][0]["failed_steps"][0]["log_sha256"]==out["summaries"][1]["failed_steps"][0]["log_sha256"]
        (root/"0"/"test.log").unlink()
        assert inventory(paths)["summaries"][0]["failed_steps"][0]["evidence_missing_or_unsafe"]
    print("PASS repeated failure inventory: exact-byte groups, distinct runs and missing evidence retained")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("summaries",type=Path,nargs="*")
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test:
        self_test()
    elif 1<=len(a.summaries)<=20:
        print(json.dumps(inventory(a.summaries),ensure_ascii=False,separators=(",",":")))
    else:
        p.error("provide 1-20 summaries or --self-test")

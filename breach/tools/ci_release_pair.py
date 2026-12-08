"""Collect exact-run status for release and Pages in one read-only command.

Never treats a missing run, pending step, or artifact as product approval.
"""
import argparse
import json
import re
import subprocess
from ci_status import summarize


def collect(head, release, pages):
    rows = {"release":summarize(release,head),"pages":summarize(pages,head)}
    states = [x["state"] for x in rows.values()]
    if release.get("databaseId") == pages.get("databaseId"):
        state = "UNVERIFIED"
    elif any(x=="WRONG_COMMIT" for x in states):
        state = "WRONG_COMMIT"
    elif any(x=="NON_SUCCESS" for x in states):
        state = "NON_SUCCESS"
    elif all(x=="RUN_SUCCESS_RECORDED" for x in states):
        state = "BOTH_RUNS_SUCCESS_RECORDED"
    elif any(x=="UNVERIFIED" for x in states):
        state = "UNVERIFIED"
    else:
        state = "PENDING"
    return {"state":state,"head":head,"runs":rows,
            "run_ids":{"release":release.get("databaseId"),"pages":pages.get("databaseId")},
            "limits":"Explicit run IDs only; verify workflow identities and actual public deployment separately. No quality approval."}


def read_run(repo, run):
    p = subprocess.run(["gh","run","view",str(run),"--repo",repo,"--json",
                        "databaseId,headSha,status,conclusion,jobs,url,workflowName,workflowDatabaseId"],
                       capture_output=True,text=True,encoding="utf-8",timeout=45,check=True)
    d=json.loads(p.stdout)
    if d.get("databaseId")!=run:
        raise ValueError("unexpected run ID")
    return d


def self_test():
    head="a"*40
    release={"databaseId":1,"headSha":head,"status":"completed","conclusion":"success",
             "jobs":[{"name":"release","status":"completed","conclusion":"success","steps":[{"name":"build","status":"completed","conclusion":"success"}]}]}
    pages={**release,"databaseId":2}
    assert collect(head,release,pages)["state"]=="BOTH_RUNS_SUCCESS_RECORDED"
    assert collect(head,release,release)["state"]=="UNVERIFIED"
    assert collect(head,release,{**pages,"headSha":"b"*40})["state"]=="WRONG_COMMIT"
    assert collect(head,release,{**pages,"status":"in_progress"})["state"]=="PENDING"
    assert collect(head,release,{**pages,"conclusion":"failure"})["state"]=="NON_SUCCESS"
    assert collect(head,release,{**pages,"jobs":[]})["state"]=="UNVERIFIED"
    incomplete = {**pages,"jobs":[{**pages["jobs"][0],"steps":[]}]}
    assert collect(head,release,incomplete)["state"]=="UNVERIFIED"
    print("PASS paired CI status: distinct runs, exact SHA, pending, failures and missing jobs")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",default="EpicenterGUY/mobile-battle-game")
    p.add_argument("--head")
    p.add_argument("--release",type=int)
    p.add_argument("--pages",type=int)
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test:
        self_test()
    elif a.head and re.fullmatch(r"[0-9a-f]{40}",a.head) and a.release and a.pages and min(a.release,a.pages)>0 and a.release!=a.pages:
        r=read_run(a.repo,a.release)
        d=read_run(a.repo,a.pages)
        if r.get("workflowDatabaseId")!=445506494 or d.get("workflowDatabaseId")!=268929921:
            raise SystemExit("unexpected workflow IDs: "+str([(x.get("workflowDatabaseId"),x.get("workflowName")) for x in (r,d)]))
        print(json.dumps(collect(a.head,r,d),ensure_ascii=False,separators=(",",":")))
    else:
        p.error("provide full SHA and distinct positive release and Pages run IDs")

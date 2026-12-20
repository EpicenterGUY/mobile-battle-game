"""Read-only GitHub Actions status for a specific run and expected commit.

Uses an authenticated gh CLI. Optional bounded watch keeps repeated polling
out of the AI conversation, not out of GitHub's API. Never approves a release.
"""
import argparse
import json
import re
import subprocess


def summarize(data, expected):
    same = data.get("headSha") == expected
    jobs = data.get("jobs")
    if not isinstance(jobs, list):
        raise ValueError("missing jobs")
    rows = []
    for job in jobs:
        steps = job.get("steps") or []
        pending = [{"name":s["name"],"status":s.get("status"),"conclusion":s.get("conclusion")}
                   for s in steps if s.get("status") != "completed" or s.get("conclusion") != "success"]
        rows.append({"name":job["name"],"status":job.get("status"),"conclusion":job.get("conclusion"),
                     "successful_steps":sum(s.get("status")=="completed" and s.get("conclusion")=="success" for s in steps),
                     "total_steps":len(steps),"remaining_or_non_success":pending})
    status = data.get("status")
    conclusion = data.get("conclusion")
    state = "UNVERIFIED"
    if not same:
        state = "WRONG_COMMIT"
    elif status != "completed":
        state = "PENDING"
    elif conclusion != "success":
        state = "NON_SUCCESS"
    elif rows and all(
        j["status"] == "completed" and j["conclusion"] == "success"
        and j["successful_steps"] > 0
        and all(s["status"] == "completed" and s["conclusion"] == "skipped"
                for s in j["remaining_or_non_success"])
        for j in rows
    ):
        state = "RUN_SUCCESS_RECORDED"
    return {"state":state,"expected_head":expected,"recorded_head":data.get("headSha"),
            "status":status,"conclusion":conclusion,"url":data.get("url"),"jobs":rows,
            "limits":"One named run only. Not full release, visual, device, or gameplay approval."}


def self_test():
    sha = "a"*40
    good = {"headSha":sha,"status":"completed","conclusion":"success","jobs":[
        {"name":"release","status":"completed","conclusion":"success","steps":[
            {"name":"build","status":"completed","conclusion":"success"}]}]}
    assert summarize(good,sha)["state"]=="RUN_SUCCESS_RECORDED"
    assert summarize(good,"b"*40)["state"]=="WRONG_COMMIT"
    assert summarize({**good,"jobs":[]},sha)["state"]=="UNVERIFIED"
    assert summarize({**good,"status":"in_progress"},sha)["state"]=="PENDING"
    assert summarize({**good,"conclusion":"cancelled"},sha)["state"]=="NON_SUCCESS"
    bad = {**good["jobs"][0],"conclusion":"failure","steps":[
        {"name":"build","status":"completed","conclusion":"failure"}]}
    assert summarize({**good,"jobs":[bad]},sha)["state"]=="UNVERIFIED"
    assert summarize({**good,"jobs":[bad]},sha)["jobs"][0]["remaining_or_non_success"][0]["name"]=="build"
    job = good["jobs"][0]
    for steps in ([], [{"name":"build","status":"completed","conclusion":"failure"}],
                  [*job["steps"], {"name":"test","status":"in_progress","conclusion":None}]):
        assert summarize({**good,"jobs":[{**job,"steps":steps}]},sha)["state"]=="UNVERIFIED"
    skipped = {**job,"steps":[*job["steps"],{"name":"optional","status":"completed","conclusion":"skipped"}]}
    assert summarize({**good,"jobs":[skipped]},sha)["state"]=="RUN_SUCCESS_RECORDED"
    print("PASS CI summary: exact commit, pending, failed, cancelled, missing jobs and contradictory evidence")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",default="EpicenterGUY/mobile-battle-game")
    p.add_argument("--run",type=int)
    p.add_argument("--head")
    p.add_argument("--wait",type=int,default=0,help="maximum watch seconds (0: single view)")
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test:
        self_test()
        return
    if not a.run or a.run<1 or not a.head or not re.fullmatch(r"[0-9a-f]{40}",a.head) or not 0<=a.wait<=900:
        p.error("positive run ID, full 40-character SHA, and wait 0-900 seconds required")
    base=["gh","run"]
    target=[str(a.run),"--repo",a.repo]
    watch="not_requested"
    if a.wait:
        try:
            r=subprocess.run(base+["watch"]+target+["--interval","60","--exit-status"],
                             stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=a.wait,check=False)
            watch="exited_"+str(r.returncode)
        except subprocess.TimeoutExpired:
            watch="time_budget_reached"
    r=subprocess.run(base+["view"]+target+["--json","headSha,status,conclusion,jobs,url"],
                     capture_output=True,text=True,encoding="utf-8",timeout=45,check=True)
    result=summarize(json.loads(r.stdout),a.head)
    result["watch"]=watch
    print(json.dumps(result,ensure_ascii=False,separators=(",",":")))


if __name__=="__main__":
    main()

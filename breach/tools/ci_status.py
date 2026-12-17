"""Read-only GitHub Actions status for a specific run and expected commit.

Uses an authenticated gh CLI. Optional bounded watch keeps repeated polling
out of the AI conversation, not out of GitHub's API. Never approves a release.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import time
from pathlib import Path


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


def runtime_identity():
    """Bind the shipped client, offline worker and labs, independent of review files."""
    from dev import BREACH, git

    digest = hashlib.sha256()
    count = 0
    for name in git("ls-files", "-z", "--", "breach").split("\0"):
        if not name:
            continue
        rel = Path(name).relative_to("breach")
        if rel.parts[0] in {"tools", "tests", "evidence", "standards", "docs", "server", "vite-lab"}:
            continue
        if rel.suffix.lower() == ".md":
            continue
        digest.update(name.encode() + b"\0" + hashlib.sha256((BREACH / rel).read_bytes()).digest())
        count += 1
    return digest.hexdigest(), count


def candidate_record(raw, env, head, dirty, index_hash):
    """Project dev.py output onto public fields. Never copy logs or exception text."""
    from dev_plan import report_summary

    profile = env["PROFILE"]
    run = int(env["GITHUB_RUN_ID"])
    attempt = int(env["GITHUB_RUN_ATTEMPT"])
    event = env["GITHUB_EVENT_NAME"]
    branch = env["GITHUB_REF"]
    if (branch != "refs/heads/breach-b313-c-batch" or
            {"push": "syntax", "workflow_dispatch": "full"}.get(event) != profile):
        raise ValueError("unexpected candidate context")
    expected_sha = env["GITHUB_SHA"]
    if not re.fullmatch("[0-9a-f]{40}", expected_sha):
        raise ValueError("invalid candidate SHA")
    expected = raw.get("expected_steps", [])
    if not all(re.fullmatch(r"[A-Za-z0-9_.-]{1,120}", name) for name in expected):
        raise ValueError("unsafe check name")
    steps = []
    for s in raw.get("steps", []):
        if len(steps) >= len(expected) or s["name"] != expected[len(steps)]:
            raise ValueError("unexpected step order")
        steps.append({"name": s["name"], "exit": int(s["exit"]), "seconds": float(s["seconds"])})
    outcome = env["OUTCOME"]
    failure = next((s for s in steps if s["exit"]), None)
    reason = None
    if outcome == "cancelled":
        state = "cancelled"
    elif outcome == "skipped":
        state, reason = "not_run", "setup failed before checks"
    elif not raw or "setup_error" in raw:
        state, reason = "failure", "verification setup or missing summary"
    elif (expected_sha != head or raw.get("head") != head or raw.get("profile") != profile
          or raw.get("index_sha256") != index_hash or dirty or raw.get("dirty") is not False):
        state, reason = "failure", "checkout, runtime, profile or clean-tree mismatch"
    elif failure:
        state, reason = "failure", f"{failure['name']} exited {failure['exit']}"
    elif (outcome != "success" or report_summary(raw)[0] != "PROFILE PASSED (recorded)"
          or (profile == "syntax" and expected[-2:] != ["b66h2b", "b652r-rider"])):
        state, reason = "failure", "incomplete verification"
    else:
        state = "success"
    artifact = f"breach-{profile}-{run}-{attempt}"
    return {
        "task": "D-02", "branch": branch.removeprefix("refs/heads/"), "event": event,
        "run_id": run, "attempt": attempt, "head": head, "expected_head": expected_sha,
        "index_sha256": index_hash, "dirty": dirty, "profile": profile,
        "state": state, "passed": state == "success", "first_failure": reason,
        "expected_steps": expected, "steps": steps, "not_run": expected[len(steps):],
        "evidence": artifact + "/summary.json", "B290": "intermittent, unresolved; not run",
        "unverified": (["full"] if profile == "syntax" else []) +
                      ["visual review", "physical Fold7", "audio", "endurance", "release"],
    }


def publish_candidate(source, dest):
    from dev import BREACH, git

    raw = json.loads(source.read_text()) if source.is_file() else {}
    record = candidate_record(raw, os.environ, git("rev-parse", "HEAD"),
                              bool(git("status", "--porcelain")),
                              hashlib.sha256((BREACH / "index.html").read_bytes()).hexdigest())
    record["runtime_sha256"], record["runtime_files"] = runtime_identity()
    record["seconds_before_upload"] = max(0, int(time.time()) - int(os.environ["STARTED"]))
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(record, indent=2, allow_nan=False) + "\n")
    print("D-02", record["profile"], record["head"], record["state"],
          record["first_failure"] or "", record["evidence"])
    if os.environ["OUTCOME"] == "success" and not record["passed"]:
        raise SystemExit(1)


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

    env = dict(PROFILE="syntax", OUTCOME="success", GITHUB_RUN_ID="123", GITHUB_RUN_ATTEMPT="1",
               GITHUB_SHA=sha, GITHUB_EVENT_NAME="push", GITHUB_REF="refs/heads/breach-b313-c-batch")
    names = ["inline-0", "b66h2b", "b652r-rider"]
    raw = dict(profile="syntax", head=sha, dirty=False, index_sha256="f"*64, passed=True,
               expected_steps=names, steps=[dict(name=n, exit=0, seconds=.2, log="PRIVATE") for n in names])

    def fixture(data, outcome="success", head=sha):
        return candidate_record(data, dict(env, OUTCOME=outcome), head, False, "f"*64)

    assert fixture(raw)["state"] == "success" and "PRIVATE" not in json.dumps(fixture(raw))
    assert not fixture(raw, head="b"*40)["passed"]
    assert not fixture(dict(raw, steps=raw["steps"][:-1]))["passed"]
    assert fixture({}, "cancelled")["state"] == "cancelled"
    assert fixture({}, "skipped")["state"] == "not_run"
    assert "PRIVATE" not in json.dumps(fixture({"setup_error":"PRIVATE"}, "failure"))
    bad = fixture(dict(raw, passed=False, steps=[dict(raw["steps"][0], exit=17)]), "failure")
    assert bad["state"] == "failure" and bad["not_run"] == names[1:]
    assert bad["first_failure"] == "inline-0 exited 17"
    print("PASS sanitized candidate states, SHA, incomplete checks and failure propagation")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",default="EpicenterGUY/mobile-battle-game")
    p.add_argument("--run",type=int)
    p.add_argument("--head")
    p.add_argument("--wait",type=int,default=0,help="maximum watch seconds (0: single view)")
    p.add_argument("--self-test",action="store_true")
    p.add_argument("--candidate-summary",type=Path)
    p.add_argument("--out",type=Path)
    a=p.parse_args()
    if a.candidate_summary:
        if not a.out:
            p.error("candidate summary requires --out")
        publish_candidate(a.candidate_summary,a.out)
        return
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

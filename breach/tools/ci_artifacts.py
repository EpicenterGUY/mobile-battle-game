"""Inventory exact-run GitHub Actions artifacts without downloading archives.

Missing, expired and mismatched artifacts are reported, not treated as approval.
Uses authenticated gh CLI. Does not alter the repository or workflow.
"""
import argparse
import json
import re
import subprocess

from ci_release_pair import read_run


def manifest(run,head,artifacts,expected):
    rows=[]
    for a in artifacts:
        owner=a.get("workflow_run") or {}
        valid=(owner.get("id")==run and owner.get("head_sha")==head)
        rows.append({"id":a.get("id"),"name":a.get("name"),"bytes":a.get("size_in_bytes"),
                     "expired":a.get("expired"),"digest":a.get("digest"),
                     "exact_run_and_head":valid})
    found={r["name"] for r in rows if r["exact_run_and_head"] and r["expired"] is False}
    missing=sorted(set(expected)-found)
    return {"run":run,"head":head,"artifacts":rows,"missing_expected":missing,
            "state":"EXPECTED_ARTIFACTS_PRESENT" if expected and not missing else "INCOMPLETE",
            "limits":"Metadata only. No archive contents, digest integrity, test coverage or approval verified."}


def artifact_pages(output):
    # gh 2.46 has --paginate but not --slurp. --jq emits one JSON array per page.
    pages = [json.loads(line) for line in output.splitlines() if line.strip()]
    if not pages or not all(isinstance(page, list) for page in pages):
        raise ValueError("missing or malformed artifact page")
    return [item for page in pages for item in page]


def read_artifacts(repo,run):
    r=subprocess.run(["gh","api","--paginate","--jq",".artifacts | @json",f"repos/{repo}/actions/runs/{run}/artifacts?per_page=100"],
                     capture_output=True,text=True,encoding="utf-8",timeout=45,check=True)
    return artifact_pages(r.stdout)


def self_test():
    sha="a"*40
    a={"id":2,"name":"report","expired":False,"workflow_run":{"id":1,"head_sha":sha}}
    assert artifact_pages("[]\n"+json.dumps([a])+"\n"+json.dumps([a])) == [a,a]
    assert artifact_pages("[]") == []
    for invalid in ("", "null", "{}"):
        try:
            artifact_pages(invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid page accepted")
    assert manifest(1,sha,[a],["report"])["state"]=="EXPECTED_ARTIFACTS_PRESENT"
    for rows in ([],[{**a,"expired":True}],[{**a,"workflow_run":{"id":2,"head_sha":sha}}],[{**a,"workflow_run":{"id":1,"head_sha":"b"*40}}]):
        assert manifest(1,sha,rows,["report"])["missing_expected"]==["report"]
    assert manifest(1,sha,[a],[])["state"]=="INCOMPLETE"
    print("PASS artifact manifest: exact provenance, missing, expired and wrong-run evidence")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",default="EpicenterGUY/mobile-battle-game")
    p.add_argument("--run",type=int)
    p.add_argument("--head")
    p.add_argument("--expect",action="append",default=[])
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test:
        self_test()
    elif a.run and a.run>0 and a.head and re.fullmatch(r"[0-9a-f]{40}",a.head) and 1<=len(a.expect)<=20:
        run=read_run(a.repo,a.run)
        if run.get("headSha")!=a.head:
            raise SystemExit("run SHA mismatch")
        artifacts=read_artifacts(a.repo,a.run)
        result=manifest(a.run,a.head,artifacts,a.expect)
        result["run_status"]=run.get("status")
        result["run_conclusion"]=run.get("conclusion")
        print(json.dumps(result,ensure_ascii=False,separators=(",",":")))
    else:
        p.error("provide positive run ID, full SHA and 1-20 expected artifact names")

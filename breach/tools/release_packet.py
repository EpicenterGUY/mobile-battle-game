"""Collect release, Pages and artifact metadata in one bounded report.

No downloads, polling, repository writes or product approval.
"""
import argparse
import json
import re

from ci_release_pair import collect, read_run
from ci_artifacts import manifest, read_artifacts


def report(repo, head, release, pages):
    r=read_run(repo,release)
    p=read_run(repo,pages)
    if r.get("workflowDatabaseId")!=445506494 or p.get("workflowDatabaseId")!=268929921:
        raise ValueError("unexpected repository workflow IDs")
    pair=collect(head,r,p)
    if r.get("headSha")!=head:
        evidence={"state":"UNVERIFIED","reason":"release SHA mismatch"}
    else:
        evidence=manifest(release,head,read_artifacts(repo,release),["breach-release-readiness"])
    return {"ci":pair,"artifact_metadata":evidence,
            "limits":"Recorded run and archive metadata only. Inspect selected original evidence and public game separately; no automatic approval."}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",default="EpicenterGUY/mobile-battle-game")
    p.add_argument("--head",required=True)
    p.add_argument("--release",type=int,required=True)
    p.add_argument("--pages",type=int,required=True)
    a=p.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}",a.head) or min(a.release,a.pages)<=0 or a.release==a.pages:
        p.error("provide full SHA and distinct positive run IDs")
    print(json.dumps(report(a.repo,a.head,a.release,a.pages),ensure_ascii=False,separators=(",",":")))

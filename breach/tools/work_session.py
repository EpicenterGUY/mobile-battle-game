"""Hero-specific test recommendations and explicit work handoff snapshots.

No auto-commit, network, release, or quality-grade changes.
"""
import argparse
import hashlib
import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

from dev import ROOT, BREACH
from dev_plan import BASELINE, changed_paths, classify, report_summary
from hero_index import load_current, resolve_hero

FOCUS = ("motion", "fx", "combat", "ai", "team", "all")
HUMAN = "Manual review required: visual quality, actual device, gameplay balance and release readiness."


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True, encoding="utf-8").strip()


def hero_plan(index, names, focus):
    data = load_current(index)
    heroes = [resolve_hero(data, name) for name in names]
    ids = list(dict.fromkeys(h["id"] for h in heroes))
    if not all(re.fullmatch(r"[a-z0-9_-]+", hid) for hid in ids):
        raise ValueError("invalid hero ID")
    print("Targets:", ", ".join(f'{h["ko"]} ({h["id"]})' for h in heroes))
    print("Focus:", focus)
    print("Required existing baseline:", BASELINE)
    flags = " ".join("--hero " + shlex.quote(h) for h in ids)
    if focus in ("motion", "all"):
        print("Targeted gait: python breach/tests/browser_gait_roster.py", flags, "--report /tmp/breach-target-gait.json")
        print("Visual comparison: python breach/tests/browser_gait_visual_review.py --reference <previous-checkout>", flags, "--out /tmp/breach-target-visual")
        print("Repeat relevant previous heroes, special forms and common gait if shared motion changed.")
    if focus in ("fx", "all"):
        print("Team/range FX comparison: python breach/tests/browser_b297.py --reference <previous-checkout> --focused-only")
        print("Also inspect actual target attack/skill/ultimate frames and ally/enemy/self cues.")
    if focus in ("combat", "ai", "team", "all"):
        print("Native match regression: python breach/tests/browser_b294.py --match-only")
        print("Add actual target skill branches, AI/physics, adversarial and team composition probes; historical match test is not target coverage.")
    print("Related test files (heuristic; not proof that each file tests the target):")
    for h in heroes:
        seen = set()
        paths = []
        for row in h["hits"]["tests"]:
            if row["path"] not in seen:
                seen.add(row["path"])
                paths.append(row["path"])
        print(f'  {h["id"]}: ' + (", ".join(paths[:5]) or "none indexed; search/add target probes"))
    print("Recommendations are additive; inspect actual changed files with dev_plan.py plan.")
    print(HUMAN)


def evidence_record(data, head, dirty, index_hash):
    status, passed, failed, expected = report_summary(data)
    same_clean = (not dirty and data.get("dirty") is False and
                  data.get("head") == head and data.get("index_sha256") == index_hash)
    return {"profile": data.get("profile", "unknown"),
            "status": status, "passed": passed, "failed": failed, "expected": expected,
            "recorded_head": data.get("head"), "recorded_dirty": data.get("dirty"),
            "same_clean_head_and_html": same_clean,
            "note": "Recorded profile only; not full product approval."}


def snapshot(args):
    out = args.out.resolve()
    if out.is_relative_to(ROOT.resolve()):
        raise ValueError("write handoff evidence outside the repository; review before committing excerpts")
    if out.exists() and not args.replace:
        raise ValueError("output exists; choose a new path or explicitly --replace")
    head = git("rev-parse", "HEAD")
    branch = git("rev-parse", "--abbrev-ref", "HEAD")
    base, paths = changed_paths(args.base)
    dirty = bool(git("status", "--porcelain"))
    index_hash = hashlib.sha256((BREACH / "index.html").read_bytes()).hexdigest()
    areas, _ = classify(paths, [])
    evidence = []
    for p in args.evidence:
        record = evidence_record(json.loads(p.read_text(encoding="utf-8")), head, dirty, index_hash)
        evidence.append(record)
    record = {
        "head": head, "branch": branch, "base": base, "dirty": dirty,
        "index_sha256": index_hash, "changed_path_count": len(paths),
        "changed_paths": paths, "recommended_areas": areas,
        "task": args.task, "changes_reported": args.change,
        "blockers_reported": args.blocker, "next": args.next,
        "evidence": evidence, "quality_approval": "not assigned",
        "limits": ["Local repository only; remote state not queried.",
                   "Reported changes and blockers are explicit operator input, not inferred.",
                   "Clean HEAD and HTML match is a provenance hint, not independent test attestation.",
                   HUMAN],
    }
    # Check for a changed tree identity during collection. Dirty content may still
    # change without a status change; never label dirty evidence as matched.
    if head != git("rev-parse", "HEAD") or dirty != bool(git("status", "--porcelain")) or index_hash != hashlib.sha256((BREACH / "index.html").read_bytes()).hexdigest():
        raise ValueError("repository changed while collecting snapshot")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(record, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print_summary(record)


def print_summary(record):
    print(f'{record["branch"]} | {record["head"][:12]} | dirty={record["dirty"]}')
    print("Task:", record["task"])
    print("Changed paths:", record["changed_path_count"], "| areas:", ", ".join(record["recommended_areas"]) or "none")
    for ev in record["evidence"]:
        print(f'{ev["profile"]}: {ev["status"]}, {ev["passed"]}/{ev["expected"]} passed; clean identity match={ev["same_clean_head_and_html"]}')
    if not record["evidence"]:
        print("Evidence: none supplied")
    for label, key in (("Change", "changes_reported"), ("Blocker", "blockers_reported")):
        for item in record[key]:
            print(f"{label}: {item}")
    print("Next:", record["next"])
    print("Quality approval: not assigned. Remote status must be refreshed.")


def self_test():
    data = {"head": "abc", "dirty": False, "index_sha256": "hash", "profile":"full",
            "passed": True, "expected_steps": ["a"], "steps": [{"name":"a","exit":0}]}
    assert evidence_record(data, "abc", False, "hash")["same_clean_head_and_html"]
    assert not evidence_record(data, "xyz", False, "hash")["same_clean_head_and_html"]
    assert not evidence_record(data, "abc", True, "hash")["same_clean_head_and_html"]
    assert not evidence_record({**data, "dirty": True}, "abc", False, "hash")["same_clean_head_and_html"]
    assert not evidence_record(data, "abc", False, "other")["same_clean_head_and_html"]
    assert evidence_record({**data, "steps":[]}, "abc", False, "hash")["status"].startswith("INCOMPLETE")
    assert evidence_record({**data, "steps":[{"name":"a","exit":1}]}, "abc", False, "hash")["status"] == "FAILED"
    print("PASS work session evidence identity and incomplete/failed cases")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="action", required=True)
    sub.add_parser("self-test")
    hp = sub.add_parser("hero-plan")
    hp.add_argument("--index", type=Path, required=True)
    hp.add_argument("--hero", action="append", required=True)
    hp.add_argument("--focus", choices=FOCUS, default="all")
    sp = sub.add_parser("snapshot")
    sp.add_argument("--base", required=True)
    sp.add_argument("--task", required=True)
    sp.add_argument("--change", action="append", default=[])
    sp.add_argument("--blocker", action="append", default=[])
    sp.add_argument("--next", required=True)
    sp.add_argument("--evidence", action="append", type=Path, default=[])
    sp.add_argument("--out", type=Path, required=True)
    sp.add_argument("--replace", action="store_true")
    rp = sub.add_parser("resume")
    rp.add_argument("snapshot", type=Path)
    a = p.parse_args()
    if a.action == "self-test":
        self_test()
    elif a.action == "hero-plan":
        hero_plan(a.index, a.hero, a.focus)
    elif a.action == "snapshot":
        snapshot(a)
    else:
        record = json.loads(a.snapshot.read_text(encoding="utf-8"))
        print_summary(record)
        if record["head"] != git("rev-parse", "HEAD") or record["dirty"] or bool(git("status", "--porcelain")) or record["index_sha256"] != hashlib.sha256((BREACH / "index.html").read_bytes()).hexdigest():
            print("WARNING: current tree differs or is dirty; reverify evidence and scope.")
        else:
            print("Recorded clean HEAD and index hash match local state; refresh remote separately.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(2)

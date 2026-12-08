"""Conservative change-to-test recommendations and compact evidence rendering.

This is a planning helper, not a test selector, release gate, or call graph.
"""
import argparse
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASELINE = "python breach/tools/dev.py verify --profile full --out /tmp/breach-full"
RULES = {
    "runtime": ("full baseline; inspect actual changed execution paths", BASELINE),
    "fx": ("FX shape, team/self/hostile, timing, hit boundary and visual comparison",
           "python breach/tests/browser_b297.py --reference <previous-checkout> --focused-only"),
    "motion": ("pose, gait, muzzle/grip, facing, special forms and visual frames",
               "python breach/tests/browser_gait_roster.py --report /tmp/breach-gait.json"),
    "motion-lab": ("paired engine instances, rewind, mobile layout, storage and offline cache",
                   "python breach/tests/browser_b298_lab.py"),
    "team": ("team combat, skill use, objectives, route and support; use actual candidate tests",
             "python breach/tests/browser_b294.py --match-only"),
    "release": ("build, manual, resource list, upgrade/offline and release notes",
                "python breach/tests/browser_release_notes.py"),
    "tests": ("run changed tests and prove positive/negative fixtures still detect failures", None),
    "tooling": ("helper unit tests and independent CI; preserve full baseline", 
                "python breach/tools/dev.py self-test"),
    "docs": ("review facts, links, current head and pending evidence; no runtime approval", None),
    "unknown": ("manual scope review; do not omit existing required checks", None),
}


def changed_paths(base):
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=ROOT)
    # Resolve the revision first; avoid interpreting a user value as a git option.
    sha = git("rev-parse", "--verify", "--end-of-options", base+"^{commit}").decode().strip()
    if len(sha) not in (40, 64) or any(c not in "0123456789abcdef" for c in sha):
        raise ValueError("invalid base commit")
    # No renames: include old and new paths. Include staged, unstaged and untracked files.
    tracked = git("diff", "--name-only", "--no-renames", "-z", sha, "--")
    untracked = git("ls-files", "--others", "--exclude-standard", "-z")
    paths = {p.decode("utf-8", errors="surrogateescape") for p in
             (tracked + untracked).split(b"\0") if p}
    return sha, sorted(paths)


def classify(paths, focus):
    areas = set()
    reasons = {}
    for path in paths:
        tags = set()
        if path.startswith(".github/workflows/breach"):
            tags.update(("tooling", "tests"))
        elif path.startswith("breach/"):
            rel = path[len("breach/"):]
            if rel.endswith(".md"):
                tags.add("docs")
            elif rel.startswith("tools/"):
                tags.add("tooling")
            elif rel.startswith(("tests/", "standards/")):
                tags.add("tests")
            elif rel == "index.html":
                # The monolith contains all of these, so no narrow approval.
                tags.update(("runtime", "fx", "motion", "team", "release"))
            elif rel in ("motion-lab.html", "motion-lab.js"):
                tags.update(("runtime", "motion", "motion-lab", "release"))
            elif rel.startswith("effects/") or rel.endswith("-fx.js"):
                tags.update(("runtime", "fx", "release"))
            elif rel.startswith(("animation/", "render/")) or rel == "b289-switchback.js":
                tags.update(("runtime", "motion", "fx", "release"))
            elif rel.startswith(("combat/", "heroes/", "ai/", "maps/", "systems/")):
                tags.update(("runtime", "team", "motion", "fx", "release"))
            elif rel.startswith("ui/") or rel in ("sw.js", "manual.html", "manifest.webmanifest"):
                tags.update(("runtime", "release"))
            else:
                tags.update(("runtime", "unknown"))
        else:
            tags.add("unknown")
        reasons[path] = sorted(tags)
        areas.update(tags)
    areas.update(focus)
    return sorted(areas), reasons


def plan(base, focus):
    sha, paths = changed_paths(base)
    areas, reasons = classify(paths, focus)
    print("BASE", sha)
    print("Changed paths:", len(paths))
    for path in paths[:20]:
        print(" ", repr(path), "=>", ", ".join(reasons[path]))
    if len(paths) > 20:
        print(" …", len(paths)-20, "more (all classified)")
    if not paths and not focus:
        print("No changed paths; specify --focus for planned work.")
    print("Suggested checks (additive, not approval):")
    for tag in areas:
        reason, command = RULES[tag]
        print(f"- {tag}: {reason}")
        if command:
            print("  ", command)
    print("Keep AGENTS.md requirements and prior unresolved regressions.")
    print("Reference paths must be real previous checkouts; no commands were run.")


def report_summary(data):
    steps = data.get("steps")
    expected = data.get("expected_steps")
    if not isinstance(steps, list) or any(not isinstance(s, dict) or
        not isinstance(s.get("name"), str) or type(s.get("exit")) is not int for s in steps):
        raise ValueError("invalid step records")
    passed = sum(s["exit"] == 0 for s in steps)
    failed = len(steps)-passed
    known = isinstance(expected, list) and all(isinstance(s, str) for s in expected)
    names = [s["name"] for s in steps]
    complete = known and bool(expected) and names == expected
    if failed:
        status = "FAILED"
    elif data.get("passed") is True and complete:
        status = "PROFILE PASSED (recorded)"
    else:
        status = "INCOMPLETE / unverified step list"
    return status, passed, failed, len(expected) if known else None


def report(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    status, passed, failed, expected = report_summary(data)
    print(status)
    print("Recorded HEAD:", data.get("head", "unknown"), "| dirty:", data.get("dirty", "unknown"))
    print("Profile:", data.get("profile", "unknown"), "| index SHA256:", data.get("index_sha256", "unknown"))
    print(f"Steps: {passed} passed, {failed} failed, {expected if expected is not None else '?'} planned")
    for step in data["steps"]:
        if step["exit"]:
            print("FAIL", step["name"], "exit", step["exit"], "log", step.get("log", "unknown"))
    if data.get("setup_error"):
        print("Setup failed:", str(data["setup_error"])[:300])
    print("Recorded evidence only; not current-tree, visual, balance, device or release approval.")


def self_test():
    a, r = classify(["breach/index.html", "breach/effects/team-cues.js", "breach/AGENTS.md"], [])
    assert set(a) == {"runtime", "fx", "motion", "team", "release", "docs"}
    assert r["breach/AGENTS.md"] == ["docs"]
    assert classify(["breach/tools/dev.py", ".github/workflows/breach-dev-helper.yml"], [])[0] == ["tests", "tooling"]
    assert classify(["other/file"], ["motion"])[0] == ["motion", "unknown"]
    assert classify([], ["team"])[0] == ["team"]
    assert classify(["breach/motion-lab.js"], [])[0] == ["motion", "motion-lab", "release", "runtime"]
    good = {"passed": True, "expected_steps": ["a"], "steps": [{"name":"a","exit":0}]}
    assert report_summary(good) == ("PROFILE PASSED (recorded)",1,0,1)
    assert report_summary({**good, "steps":[]})[0].startswith("INCOMPLETE")
    assert report_summary({**good, "steps":[{"name":"a","exit":2}]})[0] == "FAILED"
    assert report_summary({**good, "expected_steps":["a","b"]})[0].startswith("INCOMPLETE")
    assert report_summary({"passed":True,"steps":good["steps"]})[0].startswith("INCOMPLETE")
    print("PASS change planner and evidence summary unit tests")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="action", required=True)
    sub.add_parser("self-test")
    pp = sub.add_parser("plan")
    pp.add_argument("--base", required=True, help="local commit/ref; no network fetch")
    pp.add_argument("--focus", action="append", choices=sorted(RULES), default=[])
    rp = sub.add_parser("report")
    rp.add_argument("summary", type=Path)
    args = p.parse_args()
    if args.action == "self-test":
        self_test()
    elif args.action == "plan":
        plan(args.base, args.focus)
    else:
        report(args.summary)


if __name__ == "__main__":
    main()

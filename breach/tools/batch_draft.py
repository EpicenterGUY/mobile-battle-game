"""Render explicit handoff snapshot data as reviewable Markdown drafts.

No automatic approval, release, publishing, or edits to project documentation.
"""
import argparse
import json
from pathlib import Path

from evidence_inventory import identity


def literal(value):
    if not isinstance(value, str):
        raise ValueError("expected text field")
    # Keep user-entered lines inside a single Markdown list item.
    return value.replace("\r", " ").replace("\n", " ").replace("<", "&lt;").replace(">", "&gt;")


def draft(data, current):
    head, dirty, html = current
    if data.get("quality_approval") != "not assigned":
        raise ValueError("unexpected snapshot approval")
    same = (not dirty and data.get("dirty") is False and
            data.get("head") == head and data.get("index_sha256") == html)
    lines = ["# Batch review draft — NOT APPROVED", "",
             "- Task: " + literal(data["task"]),
             "- Snapshot HEAD: " + literal(data["head"]),
             "- Clean local identity match: " + str(same),
             "- Remote CI and deployment: UNVERIFIED",
             "", "## Reported changes (operator input, review before release)"]
    changes = data["changes_reported"]
    lines.extend("- " + literal(x) for x in changes)
    if not changes:
        lines.append("- No changes supplied.")
    lines.extend(["", "## Recorded verification (not independent attestation)"])
    for e in data["evidence"]:
        match = (same and e.get("same_clean_head_and_html") is True and
                 e.get("recorded_head") == head and e.get("recorded_dirty") is False)
        lines.append("- " + literal(e["profile"]) + ": " + literal(e["status"]) +
                     f'; {e["passed"]}/{e["expected"]} passed, {e["failed"]} failed; current clean match: {match}')
    if not data["evidence"]:
        lines.append("- No recorded evidence supplied.")
    lines.extend(["", "## Pending / unresolved (operator input)"])
    lines.extend("- " + literal(x) for x in data["blockers_reported"])
    lines.extend(["- Visual review, actual device, gameplay balance and target-specific checks: manual verification required.",
                  "- Keep all AGENTS.md requirements and previously unresolved regressions.",
                  "", "## Next task", "- " + literal(data["next"]),
                  "", "## Update log draft — review before copying"])
    lines.extend("- " + literal(x) for x in changes)
    if not changes:
        lines.append("- No update text supplied.")
    lines.append("- Release status: not assigned; do not publish this draft automatically.")
    return "\n".join(lines) + "\n"


def self_test():
    e = {"profile":"full","status":"FAILED","passed":1,"expected":2,"failed":1,
         "recorded_head":"abc","recorded_dirty":False,"same_clean_head_and_html":True}
    d = {"head":"abc","dirty":False,"index_sha256":"hash","task":"batch",
         "changes_reported":["change\nsecond line"],"blockers_reported":["missing device"],
         "next":"review","evidence":[e],"quality_approval":"not assigned"}
    out = draft(d, ("abc",False,"hash"))
    assert "FAILED; 1/2 passed, 1 failed; current clean match: True" in out
    assert "change second line" in out and "NOT APPROVED" in out
    assert "current clean match: False" in draft(d, ("other",False,"hash"))
    assert "current clean match: False" in draft(d, ("abc",True,"hash"))
    assert "current clean match: False" in draft(d, ("abc",False,"changed"))
    assert "No recorded evidence supplied." in draft({**d,"evidence":[]}, ("abc",False,"hash"))
    try:
        draft({**d,"quality_approval":"approved"}, ("abc",False,"hash"))
    except ValueError:
        pass
    else:
        raise AssertionError("unexpected approval accepted")
    print("PASS batch draft: failures, stale/dirty snapshots, missing evidence, explicit human approval")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("snapshot", type=Path, nargs="?")
    p.add_argument("--self-test", action="store_true")
    a = p.parse_args()
    if a.self_test:
        self_test()
    elif a.snapshot:
        current = identity()
        result = draft(json.loads(a.snapshot.read_text(encoding="utf-8")), current)
        if current != identity():
            raise SystemExit("repository identity changed during draft")
        print(result, end="")
    else:
        p.error("provide a snapshot or --self-test")

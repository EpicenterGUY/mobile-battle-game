"""Inventory prior verification summaries without trusting them as test caches.

Duplicate summaries are grouped, but different outcomes and every log location
remain visible. Never skips a test or assigns release approval.
"""
import argparse
import hashlib
import json
import tempfile
from pathlib import Path

from dev import BREACH, git
from evidence_digest import digest


def identity():
    return (git("rev-parse", "HEAD"), bool(git("status", "--porcelain")),
            hashlib.sha256((BREACH / "index.html").read_bytes()).hexdigest())


def inventory(paths, current):
    head, dirty, html = current
    records = {}
    for path in paths:
        path = path.resolve()
        record = digest(path)
        key = record["summary_sha256"]
        same = (not dirty and record["dirty"] is False and
                record["head"] == head and record["index_sha256"] == html)
        entry = records.setdefault(key, {
            "summary_sha256": key, "profile": record["profile"],
            "status": record["status"], "recorded_head": record["head"],
            "recorded_dirty": record["dirty"], "same_clean_head_and_html": same,
            "passed": record["passed"], "planned": record["planned"],
            "failed": record["failed"], "failed_steps": record["failed_steps"],
            "sources": []})
        # Identical summaries can have different or missing companion logs.
        source = {"path": str(path), "missing_or_unsafe_logs": record["missing_or_unsafe_logs"],
                  "available_log_bytes": record["available_log_bytes"]}
        if source not in entry["sources"]:
            entry["sources"].append(source)
    return {"current_head":head, "current_dirty":dirty, "current_index_sha256":html,
            "input_count":len(paths), "unique_summaries":len(records),
            "records":list(records.values()),
            "limits":"Recorded evidence inventory only. No test skipping, log integrity attestation, visual or release approval."}


def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        good = {"head":"abc","dirty":False,"index_sha256":"hash","profile":"full",
                "passed":True,"expected_steps":["a"],"steps":[{"name":"a","exit":0,"log":"a.log"}]}
        def write(name, data):
            path = root / name / "summary.json"
            path.parent.mkdir()
            path.write_text(json.dumps(data), encoding="utf-8")
            return path
        a = write("a", good)
        (a.parent/"a.log").write_text("ok")
        b = write("b", good)
        c = write("c", {**good,"passed":False,"steps":[{"name":"a","exit":1,"log":"a.log"}]})
        d = write("d", {**good,"head":"older"})
        result = inventory([a,b,c,d], ("abc",False,"hash"))
        assert result["unique_summaries"] == 3
        one, two, three = result["records"]
        assert one["same_clean_head_and_html"] and len(one["sources"]) == 2
        assert one["sources"][0]["missing_or_unsafe_logs"] == []
        assert one["sources"][1]["missing_or_unsafe_logs"] == ["a"]
        assert two["status"] == "FAILED" and two["same_clean_head_and_html"]
        assert not three["same_clean_head_and_html"]
        assert not inventory([a], ("abc",True,"hash"))["records"][0]["same_clean_head_and_html"]
        assert not inventory([a], ("abc",False,"different"))["records"][0]["same_clean_head_and_html"]
    print("PASS evidence inventory: duplicate summaries, separate logs, failed/stale/dirty identity")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("summaries", type=Path, nargs="*")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    if args.self_test:
        self_test()
    elif 1 <= len(args.summaries) <= 20:
        current = identity()
        result = inventory(args.summaries,current)
        if current != identity():
            raise SystemExit("repository identity changed during review")
        print(json.dumps(result,ensure_ascii=False,separators=(",",":")))
    else:
        p.error("provide 1-20 summaries or --self-test")

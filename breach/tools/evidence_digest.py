"""Compact recorded evidence; never rerun tests or approve visual quality.

Usage: python breach/tools/evidence_digest.py /tmp/breach-full/summary.json
       python breach/tools/evidence_digest.py --self-test
"""
import argparse
import hashlib
import json
import math
import tempfile
from pathlib import Path

from dev_plan import report_summary


def digest(path):
    raw = path.read_bytes()
    data = json.loads(raw)
    status, passed, failed, expected = report_summary(data)
    root = path.resolve().parent
    log_bytes = 0
    missing = []
    failures = []
    seconds = 0.0
    for step in data["steps"]:
        name = step["name"]
        log = step.get("log")
        # Do not follow paths outside the evidence directory, including symlinks.
        if isinstance(log, str) and Path(log).name == log and log not in ("", ".", ".."):
            candidate = root / log
            if candidate.is_file() and candidate.resolve().parent == root:
                log_bytes += candidate.stat().st_size
            else:
                missing.append(name)
        else:
            missing.append(name)
        t = step.get("seconds")
        if type(t) in (int, float) and math.isfinite(t) and t >= 0:
            seconds += t
        if step["exit"]:
            failures.append({"name": name, "exit": step["exit"], "log": log})
    return {
        "status": status, "profile": data.get("profile"),
        "head": data.get("head"), "dirty": data.get("dirty"),
        "index_sha256": data.get("index_sha256"),
        "passed": passed, "failed": failed, "planned": expected,
        "recorded_step_seconds": round(seconds, 2),
        "failed_steps": failures, "missing_or_unsafe_logs": missing,
        "setup_error": str(data.get("setup_error") or "")[:300],
        "summary_sha256": hashlib.sha256(raw).hexdigest(),
        "summary_bytes": len(raw), "available_log_bytes": log_bytes,
        "limits": "Recorded evidence only. No current-tree, visual, balance, device or release approval."
    }


def render(record):
    # Report size in UTF-8 bytes; not an estimate of tokens or account limits.
    payload = json.dumps(record, ensure_ascii=True, separators=(",", ":"))
    return payload


def self_test():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        path = root / "summary.json"
        (root / "a.log").write_bytes(b"x" * 20000)
        good = {"head": "abc", "dirty": False, "profile": "full",
                "index_sha256": "hash", "passed": True,
                "expected_steps": ["a"],
                "steps": [{"name": "a", "exit": 0, "seconds": 1.25, "log": "a.log"}]}
        def sample(data):
            path.write_text(json.dumps(data), encoding="utf-8")
            return digest(path)
        result = sample(good)
        assert result["status"] == "PROFILE PASSED (recorded)"
        assert result["available_log_bytes"] == 20000
        assert result["recorded_step_seconds"] == 1.25
        size = len(render(result).encode("utf-8"))
        assert size < 2000
        assert sample({**good, "steps": []})["status"].startswith("INCOMPLETE")
        bad = {**good, "steps": [{**good["steps"][0], "exit": 1, "log": "../a.log"}]}
        result = sample(bad)
        assert result["status"] == "FAILED"
        assert result["missing_or_unsafe_logs"] == ["a"]
        assert result["failed_steps"][0]["exit"] == 1
        assert sample({**good, "expected_steps": ["a", "b"]})["status"].startswith("INCOMPLETE")
        print(f"PASS digest fixtures: synthetic log 20000 bytes, digest {size} bytes; not token savings")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("summary", type=Path, nargs="?")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    if args.self_test:
        self_test()
    elif args.summary:
        print(render(digest(args.summary)))
    else:
        p.error("provide summary or --self-test")


if __name__ == "__main__":
    main()

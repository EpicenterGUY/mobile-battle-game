"""Compare recorded gait reports without reading every frame into AI context.

Exact row comparison, not a gait scoring algorithm or visual approval.
Both input reports remain untouched.
"""
import argparse
import hashlib
import json
import tempfile
from collections import Counter
from pathlib import Path

KEYS = ("id", "burst", "fixed", "backward", "direction")


def load(path):
    raw = path.read_bytes()
    report = json.loads(raw)
    if not isinstance(report.get("build"), str) or not isinstance(report.get("rows"), list):
        raise ValueError("invalid gait report")
    rows = {}
    for row in report["rows"]:
        key = tuple(row[k] for k in KEYS)
        if (not isinstance(key[0], str) or any(type(v) is not bool for v in key[1:4])
                or type(key[4]) is not int or key[4] not in (-1, 1)
                or not isinstance(row.get("status"), str)):
            raise ValueError("invalid gait row identity")
        if key in rows:
            raise ValueError("duplicate gait row identity")
        rows[key] = row
    if not rows:
        raise ValueError("empty gait report")
    counts = dict(Counter(r["status"] for r in rows.values()))
    if report.get("scenario_counts") != counts:
        raise ValueError("scenario count mismatch")
    return report, rows, hashlib.sha256(raw).hexdigest(), len(raw)


def compare(before, after, limit):
    a, old, ah, ab = load(before)
    b, new, bh, bb = load(after)
    common = old.keys() & new.keys()
    removed, added = old.keys() - new.keys(), new.keys() - old.keys()
    changed = sorted(k for k in common if old[k] != new[k])
    differences = []
    for key in changed[:limit]:
        fields = sorted(f for f in old[key].keys() | new[key].keys()
                        if f not in old[key] or f not in new[key] or old[key][f] != new[key][f])
        differences.append({"case": key, "fields": fields,
                            "status_before": old[key]["status"], "status_after": new[key]["status"]})
    return {"before": {"build": a["build"], "sha256": ah, "bytes": ab, "rows": len(old)},
            "after": {"build": b["build"], "sha256": bh, "bytes": bb, "rows": len(new)},
            "equal": len(common) - len(changed), "changed": len(changed),
            "removed": len(removed), "added": len(added),
            "changed_examples": differences, "removed_examples": sorted(removed)[:limit],
            "added_examples": sorted(added)[:limit],
            "changed_not_shown": max(0, len(changed)-limit),
            "removed_not_shown": max(0, len(removed)-limit),
            "added_not_shown": max(0, len(added)-limit),
            "before_status": a["scenario_counts"], "after_status": b["scenario_counts"],
            "exact_rows_match": not (changed or removed or added),
            "limits": "Recorded rows only; no approval of motion, visual quality, coverage, or release."}


def self_test():
    with tempfile.TemporaryDirectory() as d:
        a, b = Path(d)/"a.json", Path(d)/"b.json"
        row = {"id":"fixture","burst":False,"fixed":True,"backward":True,"direction":1,
               "status":"ok","sample":[1,2]}
        def write(path, rows):
            path.write_text(json.dumps({"build":"fixture","rows":rows,
                            "scenario_counts":dict(Counter(r["status"] for r in rows))}), encoding="utf-8")
        write(a,[row])
        write(b,[row])
        assert compare(a,b,1)["exact_rows_match"]
        write(b,[{**row,"sample":[1,3]}])
        result = compare(a,b,1)
        assert result["changed"] == 1 and not result["exact_rows_match"]
        assert result["changed_examples"][0]["fields"] == ["sample"]
        write(b,[{**row,"direction":-1}])
        result = compare(a,b,1)
        assert result["added"] == result["removed"] == 1
        write(b,[row,row])
        try:
            compare(a,b,1)
        except ValueError:
            pass
        else:
            raise AssertionError("duplicate identity accepted")
    print("PASS gait report comparison fixtures: equal, changed, missing, duplicate")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("before", type=Path, nargs="?")
    p.add_argument("after", type=Path, nargs="?")
    p.add_argument("--limit", type=int, choices=range(1,21), default=5)
    p.add_argument("--self-test", action="store_true")
    p.add_argument("--require-equal", action="store_true")
    args = p.parse_args()
    if args.self_test:
        self_test()
    elif args.before and args.after:
        result = compare(args.before,args.after,args.limit)
        print(json.dumps(result,ensure_ascii=False,separators=(",",":")))
        if args.require_equal and not result["exact_rows_match"]:
            raise SystemExit(1)
    else:
        p.error("provide before and after gait reports or --self-test")

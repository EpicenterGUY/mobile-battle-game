"""Apply the strict B297 retreat gait gate to two browser_gait_roster JSON reports."""

import argparse
from collections import Counter
import json
from pathlib import Path
from statistics import mean


def key(row):
    return tuple(row[field] for field in ("id", "burst", "fixed", "backward", "direction"))


def compare(baseline, candidate):
    before = {key(row): row for row in baseline}
    after = {key(row): row for row in candidate}
    assert len(baseline) == len(before) == len(candidate) == len(after) == 568
    assert before.keys() == after.keys()
    counts = Counter((before[k]["status"], after[k]["status"]) for k in before)
    assert counts == {("screen-pass", "screen-pass"): 396, ("review-candidate", "screen-pass"): 172}, counts
    assert all(before[k] == after[k] for k in before if not before[k]["backward"])
    retreats = [k for k in before if before[k]["backward"]]
    assert len(retreats) == 284
    original = mean(before[k]["plant_drift"] for k in retreats)
    improved = mean(after[k]["plant_drift"] for k in retreats)
    changes = [round(after[k]["plant_drift"] - before[k]["plant_drift"], 2) for k in retreats]
    assert improved < original and max(changes) <= .02, (original, improved, max(changes))
    return {
        "before_pass": 396, "after_pass": 568, "improved": 172, "regressed": 0,
        "forward_changed": 0, "retreat_drift_before": original, "retreat_drift_after": improved,
        "increased": sum(x > 0 for x in changes), "decreased": sum(x < 0 for x in changes),
        "unchanged": changes.count(0), "max_increase": max(changes),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    print(json.dumps(compare(json.loads(args.baseline.read_text())["rows"],
                             json.loads(args.candidate.read_text())["rows"]), indent=2))


if __name__ == "__main__":
    main()

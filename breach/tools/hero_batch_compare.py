"""Compare navigation outputs using the same actual roster index.

Measures bytes and elapsed time, not tokens, model usage, or quality approval.
The batch representation intentionally omits excerpts; inspect referenced source.
"""
import argparse
import contextlib
import io
import json
import time
from pathlib import Path

from hero_batch import collect
from hero_index import GROUPS, load_current, lookup, resolve_hero


def compare(index, names):
    start = time.perf_counter()
    old = io.StringIO()
    with contextlib.redirect_stdout(old):
        for name in names:
            lookup(index, name)
    old_seconds = time.perf_counter() - start
    start = time.perf_counter()
    data = load_current(index)
    batch = collect(data, names, GROUPS, 3)
    new = json.dumps(batch, ensure_ascii=False, separators=(",", ":")) + "\n"
    new_seconds = time.perf_counter() - start
    loc = {r["ref"]: (r["path"], r["line"]) for r in batch["locations"]}
    expected_total = 0
    for name, result in zip(names, batch["heroes"], strict=True):
        hero = resolve_hero(data, name)
        assert result["id"] == hero["id"]
        for group in GROUPS:
            expected = [(r["path"], r["line"]) for r in hero["hits"][group][:3]]
            entry = result["groups"][group]
            assert [loc[n] for n in entry["refs"]] == expected, (name, group)
            assert entry["matches"] == hero["counts"][group]
            assert entry["not_shown"] == max(0, entry["matches"] - len(expected))
            expected_total += len(expected)
    print(json.dumps({
        "heroes": len(names), "roster": len(data["heroes"]),
        "reference_occurrences": expected_total, "unique_locations": len(loc),
        "old_output_bytes": len(old.getvalue().encode("utf-8")),
        "batch_output_bytes": len(new.encode("utf-8")),
        "old_seconds": round(old_seconds, 3), "batch_seconds": round(new_seconds, 3),
        "same_selected_locations_and_counts": True,
        "limits": "Single-run navigation benchmark; batch omits excerpts. Not token or quota savings."
    }, ensure_ascii=False))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--index", required=True, type=Path)
    p.add_argument("--hero", required=True, action="append")
    args = p.parse_args()
    compare(args.index, args.hero)

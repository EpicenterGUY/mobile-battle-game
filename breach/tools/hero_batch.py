"""Read a current hero index once for a bounded multi-hero review.

This is a source-navigation hint, never a complete call graph or quality approval.
"""
import argparse
import json
from pathlib import Path

from hero_index import GROUPS, LIMIT, load_current, resolve_hero


def collect(data, names, groups, limit):
    heroes = [resolve_hero(data, name) for name in names]
    if len({hero["id"] for hero in heroes}) != len(heroes):
        raise ValueError("duplicate hero selection")
    locations = {}
    results = []
    for hero in heroes:
        result = {"id": hero["id"], "ko": hero["ko"], "role": hero["role"], "groups": {}}
        for group in groups:
            rows = hero["hits"][group]
            refs = []
            for row in rows[:limit]:
                key = (row["path"], row["line"])
                if key not in locations:
                    locations[key] = {"ref": len(locations) + 1, "path": key[0], "line": key[1],
                                      "symbol_hint": row["symbol_hint"]}
                refs.append(locations[key]["ref"])
            result["groups"][group] = {"matches": hero["counts"][group], "refs": refs,
                                       "not_shown": max(0, hero["counts"][group] - len(refs))}
        results.append(result)
    return {"source_digest": data["source_digest"], "heroes": results,
            "locations": list(locations.values()),
            "limits": "Hints only; omitted or indirect paths require inspection. No quality approval."}


def self_test():
    row = {"path": "breach/index.html", "line": 42, "symbol_hint": "shared"}
    def hero(i, hid, count):
        return {"index": i, "id": hid, "name": hid, "ko": hid, "role": "test",
                "hits": {"combat": [row]}, "counts": {"combat": count}}
    data = {"source_digest": "fixture", "heroes": [hero(0, "a", 9), hero(1, "b", 1)]}
    result = collect(data, ["a", "b"], ["combat"], 3)
    assert len(result["locations"]) == 1
    assert result["heroes"][0]["groups"]["combat"] == {"matches": 9, "refs": [1], "not_shown": 8}
    assert result["heroes"][1]["groups"]["combat"]["refs"] == [1]
    try:
        collect(data, ["a", "0"], ["combat"], 3)
    except ValueError:
        pass
    else:
        raise AssertionError("duplicate alias accepted")
    print("PASS batch lookup: shared locations deduplicated, omitted hits explicit")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--index", type=Path)
    p.add_argument("--hero", action="append", default=[])
    p.add_argument("--group", action="append", choices=GROUPS)
    p.add_argument("--limit", type=int, choices=range(1, LIMIT + 1), default=3)
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    if args.self_test:
        self_test()
        return
    if not args.index or not 1 <= len(args.hero) <= 12:
        p.error("provide --index and 1 to 12 --hero values")
    data = load_current(args.index)
    groups = list(dict.fromkeys(args.group or GROUPS))
    print(json.dumps(collect(data, args.hero, groups, args.limit), ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()

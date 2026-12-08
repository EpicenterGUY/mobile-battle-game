"""Combine literal symbol discovery with bounded, deduplicated source windows.

Windows are previews, NOT complete function bodies or resolved dependencies.
"""
import argparse
import json

from dev import ROOT, BREACH
from hero_index import source_files
from symbol_nav import locate
from source_packet import packet


def windows(result, root, radius):
    spans = set()
    for symbol in result["symbols"]:
        for group in ("definition_or_assignment", "call_like"):
            for row in symbol["groups"][group]["locations"]:
                path = (root / row["path"]).resolve()
                if not path.is_relative_to(BREACH.resolve()):
                    continue
                count = len(path.read_text(encoding="utf-8").splitlines())
                line = row["line"]
                spans.add(f"{path.relative_to(BREACH.resolve()).as_posix()}:{max(1,line-radius)}:{min(count,line+radius)}")
    return sorted(spans)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--symbol", action="append", required=True)
    p.add_argument("--limit", type=int, default=3)
    p.add_argument("--radius", type=int, default=5)
    p.add_argument("--budget", type=int, default=12000)
    p.add_argument("--plan-only", action="store_true")
    a = p.parse_args()
    if not 1 <= len(a.symbol) <= 6 or not 1 <= a.limit <= 8 or not 0 <= a.radius <= 30 or not 500 <= a.budget <= 60000:
        p.error("invalid symbol count, limit, radius or byte budget")
    result = locate(source_files(), a.symbol, ROOT, a.limit)
    spans = windows(result, ROOT, a.radius)
    output = {"navigation": result, "spans": spans,
              "warning": "Preview only; explicitly inspect complete definitions, callers and overrides before editing."}
    if not a.plan_only and spans:
        if len(spans) > 24:
            p.error("too many spans; narrow query or use --plan-only")
        output["packet"] = packet(BREACH, spans, a.budget)
    encoded = json.dumps(output, ensure_ascii=False, separators=(",", ":"))
    if len(encoded.encode("utf-8")) > a.budget:
        p.error("combined output exceeds budget; narrow query or raise budget explicitly")
    print(encoded)


if __name__ == "__main__":
    main()

"""Measure exact requested source line reuse, with no omitted unique lines."""
import argparse
import json

from dev import BREACH
from source_packet import packet


def measure(spans):
    single = [packet(BREACH, [s], 60000) for s in spans]
    merged = packet(BREACH, spans, 60000)

    def rows(p):
        return [(f["path"], b["start"]+i, line)
                for f in p["files"] for b in f["blocks"]
                for i, line in enumerate(b["lines"])]

    old = [r for p in single for r in rows(p)]
    new = rows(merged)
    if set(old) != set(new) or len(new) != len(set(new)):
        raise ValueError("merged source coverage mismatch")
    if any(f["sha256"] != next(m["sha256"] for m in merged["files"] if m["path"] == f["path"])
           for p in single for f in p["files"]):
        raise ValueError("source changed during benchmark")
    def size(p):
        return len((json.dumps(p,ensure_ascii=False,separators=(",",":"))+"\n").encode("utf-8"))
    return {"requested_lines":len(old),"unique_lines":len(new),
            "duplicate_lines_removed":len(old)-len(new),
            "separate_packets_bytes":sum(size(p) for p in single),
            "merged_packet_bytes":size(merged),"exact_unique_source_coverage":True,
            "limits":"Explicit source spans only; output bytes are not tokens or quota."}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--span", action="append", required=True)
    args = p.parse_args()
    if not 1 <= len(args.span) <= 24:
        p.error("provide 1-24 spans")
    print(json.dumps(measure(args.span),ensure_ascii=False))

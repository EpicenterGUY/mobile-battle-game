"""Collect explicitly requested source spans once, merging overlap.

No inferred dependencies, no silent truncation, no writes to source.
"""
import argparse
import hashlib
import json
import tempfile
from pathlib import Path

from dev import BREACH, TEXT_SUFFIX


def packet(root, spans, budget):
    root = root.resolve()
    requested = {}
    for span in spans:
        name, start, end = span.rsplit(":", 2)
        start, end = int(start), int(end)
        path = (root / name).resolve()
        if not path.is_relative_to(root) or not path.is_file() or path.suffix.lower() not in TEXT_SUFFIX:
            raise ValueError("expected text file under breach/")
        if not 1 <= start <= end or end-start+1 > 100:
            raise ValueError("request 1-100 lines per span")
        requested.setdefault(path, []).append((start,end))
    files = []
    before = after = 0
    for path, ranges in sorted(requested.items()):
        raw = path.read_bytes()
        lines = raw.decode("utf-8").splitlines()
        merged = []
        for start,end in sorted(ranges):
            if end > len(lines):
                raise ValueError("span beyond end of file: " + str(path.relative_to(root)))
            before += end-start+1
            if merged and start <= merged[-1][1]+1:
                merged[-1][1] = max(end,merged[-1][1])
            else:
                merged.append([start,end])
        blocks = []
        for start,end in merged:
            after += end-start+1
            blocks.append({"start":start,"end":end,"lines":lines[start-1:end]})
        files.append({"path":path.relative_to(root).as_posix(),
                      "sha256":hashlib.sha256(raw).hexdigest(),"blocks":blocks})
    result = {"requested_lines":before,"unique_lines":after,"duplicates_removed":before-after,
              "files":files,"limits":"Explicit spans only; inspect all relevant functions, callers and overrides."}
    output = json.dumps(result,ensure_ascii=False,separators=(",",":"))
    if len(output.encode("utf-8")) > budget:
        raise ValueError("packet exceeds byte budget; narrow spans or raise budget explicitly")
    return result


def self_test():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root/"a.js").write_text("one\ntwo\nthree\nfour\n",encoding="utf-8")
        (root/"b.js").write_text("five\n",encoding="utf-8")
        result = packet(root,["a.js:1:3","a.js:2:4","b.js:1:1"],4000)
        assert result["requested_lines"] == 7 and result["unique_lines"] == 5
        assert result["duplicates_removed"] == 2
        assert result["files"][0]["blocks"] == [{"start":1,"end":4,"lines":["one","two","three","four"]}]
        for spans,budget in [(["a.js:1:4"],10),(["a.js:1:5"],4000),(["../outside.js:1:1"],4000)]:
            try:
                packet(root,spans,budget)
            except ValueError:
                pass
            else:
                raise AssertionError("invalid or over-budget request accepted")
    print("PASS source packet: overlap, exact lines, bounds and explicit budget")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--span",action="append",default=[],help="path relative to breach/:start:end")
    p.add_argument("--budget",type=int,default=12000)
    p.add_argument("--self-test",action="store_true")
    args=p.parse_args()
    if args.self_test:
        self_test()
    else:
        if not 1 <= len(args.span) <= 24 or not 500 <= args.budget <= 60000:
            p.error("provide 1-24 spans and a 500-60000 byte budget")
        print(json.dumps(packet(BREACH,args.span,args.budget),ensure_ascii=False,separators=(",",":")))

#!/usr/bin/env python3
"""Reproducible static bundle comparison; not network transfer, FPS or AI tokens."""
import argparse
import ast
import gzip
import hashlib
import json
import re
from pathlib import Path
from dev import Scripts

def snapshot(root):
    root = (root / "breach").resolve()
    html = (root / "index.html").read_text(encoding="utf-8")
    parser = Scripts()
    parser.feed(html)
    sw = (root / "sw.js").read_text(encoding="utf-8")
    match = re.search(r"const\s+resources\s*=\s*(\[[^\n]*?\])\s*;", sw)
    if not match:
        raise ValueError("SW resource list format changed; inspect explicitly")
    resources = ast.literal_eval(match.group(1))
    if not isinstance(resources, list) or not all(isinstance(x, str) for x in resources):
        raise ValueError("invalid resource list")
    def measure(names):
        files = {}
        for name in names:
            name = name.split("?")[0].split("#")[0] or "index.html"
            path = (root / name).resolve()
            if not path.is_relative_to(root) or not path.is_file():
                raise ValueError(f"unresolved local resource: {name}")
            key = path.relative_to(root).as_posix()
            if key in files:
                continue
            data = path.read_bytes()
            files[key] = {"bytes": len(data),
                          "gzip9_bytes": len(gzip.compress(data, compresslevel=9, mtime=0)),
                          "sha256": hashlib.sha256(data).hexdigest()}
        return {"files": len(files), "bytes": sum(x["bytes"] for x in files.values()),
                "gzip9_bytes": sum(x["gzip9_bytes"] for x in files.values()), "detail": files}
    return {"html": measure(["index.html"]),
            "startup_classic": measure(["index.html", *parser.sources]),
            "offline_with_sw": measure([*resources, "sw.js"])}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reference", type=Path, required=True)
    p.add_argument("--candidate", type=Path, default=Path(__file__).resolve().parents[2])
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    old, new = snapshot(a.reference), snapshot(a.candidate)
    report = {"reference": old, "candidate": new, "delta": {}}
    for key in old:
        report["delta"][key] = {k: new[key][k] - old[key][k] for k in ("files", "bytes", "gzip9_bytes")}
        print(key, "old", {k: old[key][k] for k in report["delta"][key]},
              "new", {k: new[key][k] for k in report["delta"][key]}, "delta", report["delta"][key])
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()

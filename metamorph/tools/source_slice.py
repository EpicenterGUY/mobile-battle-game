#!/usr/bin/env python3
"""Bounded source inspection for Origin; not a JavaScript parser."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def runtime_files():
    """Only the entry HTML and its explicitly loaded local scripts/styles."""
    index = ROOT / "index.html"
    html = index.read_text(encoding="utf-8")
    files = [index]
    for match in re.finditer(r'<(?:script\b[^>]*\bsrc|link\b[^>]*\bhref)="(\./[^"]+)"', html, re.I):
        path = (ROOT / match.group(1)).resolve()
        if ROOT in path.parents and path.suffix in (".js", ".css") and path.is_file() and path not in files:
            files.append(path)
    return files

def all_sources(args, parser):
    files = runtime_files()
    if args.lines is not None:
        parser.error("--all supports --find or --stats, not --lines")
    if args.stats:
        total = 0
        for path in files:
            size = len(path.read_bytes().decode("utf-8"))
            total += size
            print(f"{path.relative_to(ROOT)}: {size:,} characters")
        print(f"{len(files)} runtime files; {total:,} total characters")
        return
    if not args.find or not 1 <= args.limit <= 100:
        parser.error("nonempty search and limit 1..100 required")
    total = shown = 0
    counts = []
    for path in files:
        count = 0
        for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            at = line.find(args.find)
            if at < 0:
                continue
            count += 1
            if shown < args.limit:
                start = max(0, at - 100)
                excerpt = ("..." if start else "") + line[start:start+240] + ("..." if start+240<len(line) else "")
                print(f"{path.relative_to(ROOT)}:{i}: {excerpt}")
                shown += 1
        if count:
            counts.append(f"{path.relative_to(ROOT)}={count}")
        total += count
    print("Files with hits: " + (", ".join(counts) or "none"))
    print(f"{total} matching lines; shown {shown} (global limit {args.limit})")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    scope = p.add_mutually_exclusive_group()
    scope.add_argument("--file", default="index.html", help="Path relative to metamorph/")
    scope.add_argument("--all", action="store_true", help="Search/inventory entry HTML and linked runtime modules")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--stats", action="store_true")
    g.add_argument("--find", metavar="TEXT")
    g.add_argument("--lines", nargs=2, type=int, metavar=("START", "END"))
    p.add_argument("--limit", type=int, default=20)
    args = p.parse_args()
    if args.all:
        all_sources(args, p)
        return
    path = (ROOT / args.file).resolve()
    if ROOT not in path.parents or not path.is_file():
        p.error("file must be inside metamorph/")
    data = path.read_bytes().decode("utf-8")
    lines = data.splitlines()
    if args.stats:
        print(f"{path.relative_to(ROOT)}: {len(data):,} characters; {len(data.encode('utf-8')):,} UTF-8 bytes; {len(lines):,} lines")
        for tag in ("script", "style"):
            for m in re.finditer(r"<" + tag + r"\b[^>]*>(.*?)</" + tag + r">", data, re.S | re.I):
                print(f"inline {tag}: {len(m.group(1)):,} characters")
        return
    if args.find is not None:
        if not args.find or not 1 <= args.limit <= 100:
            p.error("nonempty search and limit 1..100 required")
        count = 0
        for i, line in enumerate(lines, 1):
            at = line.find(args.find)
            if at < 0:
                continue
            count += 1
            if count <= args.limit:
                start = max(0, at - 100)
                print(f"{i}: {'...' if start else ''}{line[start:start+240]}{'...' if start+240<len(line) else ''}")
        print(f"{count} matching lines; shown {min(count,args.limit)}")
        return
    start, end = args.lines
    if not 1 <= start <= end <= len(lines) or end - start >= 200:
        p.error("valid 1-based range of at most 200 lines required")
    size = sum(len(s) for s in lines[start-1:end])
    if size > 24000:
        p.error("range exceeds 24,000 characters; narrow range or use --find")
    for i in range(start, end + 1):
        print(f"{i}: {lines[i-1]}")

if __name__ == "__main__":
    main()

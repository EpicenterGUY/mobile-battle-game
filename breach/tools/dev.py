#!/usr/bin/env python3
"""Small, local, read-only-by-default entry point for Breach development.

No network calls, no commits, no automatic approval, no third-party Python deps.
Browser profiles require the same environment as breach-verification.yml.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import time
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BREACH = ROOT / "breach"
TEXT_SUFFIX = {".html", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".mts", ".cts", ".css", ".py", ".md", ".json", ".yml", ".yaml"}
PROFILES = {
    "syntax": [],
    "full": [
        ["python", "breach/tests/check_hero_standard.py"],
        ["python", "breach/tests/browser_regression.py"],
        ["python", "breach/tests/browser_release_notes.py"],
    ],
}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True, encoding="utf-8").strip()


def tracked_paths(scope):
    paths = []
    for line in git("ls-files", "--", "breach").splitlines():
        p = ROOT / line
        if not p.is_file() or p.suffix.lower() not in TEXT_SUFFIX:
            continue
        rel = p.relative_to(BREACH)
        test = rel.parts[0] in ("tests", "standards", "tools")
        doc = p.suffix == ".md"
        if scope == "all" or scope == "tests" and test or scope == "docs" and doc or scope == "runtime" and not test and not doc:
            paths.append(p)
    return paths


def excerpt(line, at, width):
    start = max(0, at - width // 3)
    end = min(len(line), start + width)
    start = max(0, end - width)
    return ("…" if start else "") + line[start:end] + ("…" if end < len(line) else "")


def find_hits(query, paths, limit=12, width=180):
    if not query:
        raise ValueError("empty query")
    hits = []
    total = 0
    for p in paths:
        for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            # Match literal text; report lines, not a JavaScript AST or call graph.
            match = re.search(re.escape(query), line, re.IGNORECASE)
            if match is None:
                continue
            at = match.start()
            total += 1
            priority = 0 if re.search(r"\b(?:function|const|let|class|def)\s+" + re.escape(query) + r"(?![\w$])", line) else 1
            hits.append((priority, str(p), n, at, excerpt(line, at, width)))
    hits.sort(key=lambda h: h[:4])
    return total, hits[:limit]


def show_range(path, start, end, budget):
    if start < 1 or end < start or end - start + 1 > 100:
        raise ValueError("select 1–100 lines")
    if not path.is_file() or not path.resolve().is_relative_to(BREACH.resolve()):
        raise ValueError("path must be an existing file under breach/")
    lines = path.read_text(encoding="utf-8").splitlines()
    remaining = budget
    for n in range(start, min(end, len(lines)) + 1):
        prefix = f"{n}: "
        line = lines[n - 1]
        if remaining < len(prefix) + 50:
            print("[output budget reached; request a narrower range]")
            return
        if len(line) + len(prefix) + 1 > remaining:
            print(prefix + line[:remaining - len(prefix) - 45] + " … [line truncated; use locate for exact term]")
            return
        print(prefix + line)
        remaining -= len(prefix) + len(line) + 1


def status():
    print("HEAD", git("rev-parse", "HEAD"))
    print("branch", git("rev-parse", "--abbrev-ref", "HEAD"))
    rows = git("status", "--short").splitlines()
    print(f"working-tree entries: {len(rows)}")
    for row in rows[:20]:
        print(row)
    if len(rows) > 20:
        print(f"… {len(rows)-20} more")
    for name in ("index.html", "AGENTS.md", "REWORK_HANDOFF.md", "DEV_START.md"):
        p = BREACH / name
        if p.is_file():
            print(f"{name}: {p.stat().st_size:,} bytes")
    print("Read DEV_START.md first; confirm remote main and active candidate before editing.")
    print("Local HEAD only; this command does not fetch or verify remote state.")


class Scripts(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.active = False
        self.chunks = []
        self.blocks = []
        self.sources = []

    def handle_starttag(self, tag, attrs):
        if tag == "script":
            a = dict(attrs)
            classic = a.get("type", "") in ("", "text/javascript", "application/javascript")
            if classic and "src" in a:
                self.sources.append(a["src"])
            self.active = "src" not in a and classic
            self.chunks = []

    def handle_data(self, data):
        if self.active:
            self.chunks.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.active:
            self.blocks.append("".join(self.chunks))
            self.active = False


def commands(profile, tmp, engine=False):
    parser = Scripts()
    parser.feed((BREACH / "index.html").read_text(encoding="utf-8"))
    if not parser.blocks:
        raise RuntimeError("no classic inline scripts found")
    out = []
    for i, block in enumerate(parser.blocks):
        p = Path(tmp) / f"inline-{i}.js"
        p.write_text(block, encoding="utf-8")
        out.append((f"inline-{i}", ["node", "--check", str(p)]))
    for src in [*parser.sources, "sw.js"]:
        p = (BREACH / src.split("?")[0].split("#")[0]).resolve()
        if not p.is_relative_to(BREACH.resolve()) or not p.is_file():
            raise RuntimeError(f"unresolved local script: {src}")
        name = "js-" + p.relative_to(BREACH).as_posix().replace("/", "__")
        out.append((name, ["node", "--check", str(p)]))
    for cmd in PROFILES[profile]:
        out.append((Path(cmd[1]).stem, [sys.executable, *cmd[1:]]))
    if engine:
        # The same dependency-free combat and rider fixtures as release-ready.
        for name in ("b66h2b", "b652r-rider"):
            out.append((name, ["node", f"breach/tests/{name}.cjs"]))
    return out


def verify(profile, output, engine=False):
    output = output.resolve()
    report = {"head": git("rev-parse", "HEAD"), "dirty": bool(git("status", "--porcelain")),
              "index_sha256": hashlib.sha256((BREACH / "index.html").read_bytes()).hexdigest(),
              "profile": profile, "expected_steps": [], "steps": [], "passed": False}
    output.mkdir(parents=True, exist_ok=True)
    def save():
        (output / "summary.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    save()
    with tempfile.TemporaryDirectory() as tmp:
        try:
            steps = commands(profile, tmp, engine)
        except (OSError, RuntimeError, ValueError) as e:
            report["setup_error"] = str(e)
            save()
            raise
        report["expected_steps"] = [name for name, _ in steps]
        save()
        for name, cmd in steps:
            path = output / f"{name}.log"
            t = time.monotonic()
            try:
                with path.open("w", encoding="utf-8") as log:
                    result = subprocess.run(cmd, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT, check=False)
                rc = result.returncode
            except OSError as e:
                path.write_text(str(e), encoding="utf-8")
                rc = 127
            report["steps"].append({"name": name, "exit": rc, "seconds": round(time.monotonic()-t, 2), "log": path.name})
            print(f"{'PASS' if rc == 0 else 'FAIL'} {name} ({rc})", flush=True)
            save()
            if rc:
                print(f"Stopped; remaining steps not run. Read {path}")
                return rc if rc > 0 else 1
    report["passed"] = True
    save()
    print(f"Profile {profile} passed. Evidence: {output / 'summary.json'}")
    print("No visual, balance, device or release approval implied.")
    return 0


def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "sample.js"
        p.write_text("call foo()\nfunction foo(){return 1;}\n" + "x"*800 + "foo end\n", encoding="utf-8")
        total, hits = find_hits("foo", [p], 2, 60)
        assert total == 3 and len(hits) == 2 and hits[0][2] == 2
        assert len(excerpt("x"*800+"foo", 800, 60)) <= 62
        assert "foo" in excerpt("x"*800+"foo", 800, 60)
        assert find_hits("foo(", [p], 5, 60)[0] == 2
        q = Scripts()
        q.feed('<script src="x.js"></script><script>let a=1;</script><script type="application/json">{}</script>')
        assert q.blocks == ["let a=1;"] and q.sources == ["x.js"]
    print("PASS dev helper unit tests")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="action", required=True)
    sub.add_parser("status")
    sub.add_parser("self-test")
    loc = sub.add_parser("locate")
    loc.add_argument("query")
    loc.add_argument("--scope", choices=("runtime", "tests", "docs", "all"), default="runtime")
    loc.add_argument("--limit", type=int, default=12, choices=range(1, 41), metavar="1-40")
    show = sub.add_parser("show")
    show.add_argument("path", help="relative to breach/")
    show.add_argument("start", type=int)
    show.add_argument("end", type=int)
    show.add_argument("--budget", type=int, default=6000)
    check = sub.add_parser("verify")
    check.add_argument("--profile", choices=PROFILES, required=True)
    check.add_argument("--engine", action="store_true", help="append two existing Node engine regressions")
    check.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    if args.action == "status":
        status()
    elif args.action == "self-test":
        self_test()
    elif args.action == "locate":
        total, hits = find_hits(args.query, tracked_paths(args.scope), args.limit)
        for _, path, n, at, line in hits:
            print(f"{Path(path).relative_to(ROOT)}:{n}:{at+1}: {line}")
        print(f"{len(hits)}/{total} matching lines; literal search, declarations ranked heuristically.")
    elif args.action == "show":
        if not 500 <= args.budget <= 20000:
            p.error("--budget must be 500–20000 characters")
        show_range(BREACH / args.path, args.start, args.end, args.budget)
    else:
        return verify(args.profile, args.out, args.engine)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, RuntimeError, subprocess.CalledProcessError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(2)

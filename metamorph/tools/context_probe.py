#!/usr/bin/env python3
"""Measure code payloads, not actual model tokens, work quality or quota."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "70e81632b5b09340acbc83338da08712ebad038d"
original = subprocess.check_output(["git", "show", BASE + ":metamorph/index.html"], cwd=ROOT).decode("utf-8")
tool = [sys.executable, str(ROOT / "tools/source_slice.py")]
tasks = [
    ("joystick", "function joystickVector(", "core/math.js"),
    ("aim", "function dragPoint(", "ui/combat-input.js"),
    ("hud", "function labHUD(", "ui/hud.js"),
    ("terrain", "function fieldAtlas(", "render/battlefield-art.js"),
    ("projectile", "function shotVisual(", "index.html"),
]
rows = []
for task, query, filename in tasks:
    lookup = subprocess.check_output(tool + ["--all", "--find", query, "--limit", "6"], text=True)
    source = (ROOT / filename).read_bytes().decode("utf-8")
    assert query in original and query in source, task
    assert any(line.startswith(filename + ":") and query in line for line in lookup.splitlines()), task
    total = len(lookup) + len(source)
    rows.append({"task": task, "path": filename, "lookup_chars": len(lookup),
                 "target_file_chars": len(source), "combined_chars": total,
                 "reduction_vs_full_monolith_pct": round(100*(1-total/len(original)), 2)})
result = {"baseline_commit": BASE, "baseline_full_html_chars": len(original),
          "candidate_html_chars": len((ROOT/"index.html").read_bytes().decode("utf-8")),
          "method": "bounded search output plus entire identified legacy target file vs full original HTML, not equivalent completed tasks or Codex usage",
          "cases": rows}
print(json.dumps(result, ensure_ascii=False, indent=2))
if len(sys.argv) == 2:
    Path(sys.argv[1]).write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")

#!/usr/bin/env python3
"""Stage a private play candidate: runtime files + a candidate badge showing the exact game SHA.

usage: python3 breach/tools/cfx/stage_candidate.py --out /tmp/stage [--sha <git sha>] [--branch <name>] [--label "C-FX 텍톤"]
The staged folder is what Claude's private artifact serves (see AI_RESUME "후보 재현"). sw.js is deliberately NOT staged:
the host forbids service-worker scripts (403 is the only expected console error). Nothing here changes game logic.
"""
import argparse, pathlib, shutil, subprocess, sys
RUNTIME = ["index.html", "manifest.webmanifest", "icon-192.svg", "audio/tone-scheduler.js", "effects/contact-cues.js",
 "effects/follow-art-dispatch.js", "effects/team-cues.js", "input/rules.js", "settings/storage.js", "ui/control-view.js",
 "ui/hud-combat-view.js", "ui/hud-match-view.js", "ui/release-notes.js"] + [f"b{n}-fx.js" for n in range(284, 295)] + ["b289-switchback.js"]
SEARCH_META = '<meta name="claude:search" content="METAMORPH BREACH candidate build for visual review. A 2D side-scrolling hero action game with 70 heroes, playable on desktop and touch screens. This is a development candidate, not the public release.">'
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--sha"); ap.add_argument("--branch")
    ap.add_argument("--label", default=""); ap.add_argument("--artifact-meta", action="store_true", help="add the claude:search meta (Claude artifact only)")
    a = ap.parse_args(); root = pathlib.Path(__file__).resolve().parents[2]; out = pathlib.Path(a.out)
    git = lambda *x: subprocess.run(["git", "-C", str(root), *x], capture_output=True, text=True).stdout.strip()
    sha = a.sha or git("rev-parse", "--short=7", "HEAD"); br = a.branch or git("rev-parse", "--abbrev-ref", "HEAD")
    if out.exists(): shutil.rmtree(out)
    for rel in RUNTIME:
        src = root / rel
        if not src.exists(): sys.exit(f"missing runtime file: {rel}")
        (out / rel).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(src, out / rel)
    p = out / "index.html"; s = p.read_text(encoding="utf-8")
    badge = ('<div style="position:fixed;left:6px;bottom:6px;z-index:99999;font:11px/1.3 system-ui,sans-serif;color:#d8f3ec;background:#0b1a22cc;'
             f'border:1px solid #2f5a5a;border-radius:4px;padding:3px 6px;pointer-events:none">후보 {br} · 게임 {sha}{" · " + a.label if a.label else ""} · 공개판 아님</div>')
    assert s.count("</body>") >= 1 or True
    anchor = "<meta name=\"breach-build\""
    if a.artifact_meta and anchor in s: s = s.replace(anchor, SEARCH_META + anchor, 1)
    i = s.rfind("</body>"); s = s[:i] + badge + s[i:] if i >= 0 else s + badge
    p.write_text(s, encoding="utf-8"); print(f"staged {len(RUNTIME)} files -> {out} (badge: {br} {sha})")
if __name__ == "__main__": main()

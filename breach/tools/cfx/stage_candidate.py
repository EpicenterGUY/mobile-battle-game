#!/usr/bin/env python3
"""Stage a private play candidate: runtime files + a candidate badge showing the exact game SHA.

usage: python3 breach/tools/cfx/stage_candidate.py --out /tmp/stage [--sha <git sha>] [--branch <name>] [--label "C-FX 텍톤"]
The staged folder is what Claude's private artifact serves (see AI_RESUME "후보 재현"). sw.js is deliberately NOT staged:
the host forbids service-worker scripts (403 is the only expected console error). Nothing here changes game logic.
"""
import argparse, base64, html, json, pathlib, re, shutil, subprocess, sys
RUNTIME = ["index.html", "manifest.webmanifest", "icon-192.svg", "audio/tone-scheduler.js", "effects/contact-cues.js",
 "effects/follow-art-dispatch.js", "effects/team-cues.js", "input/rules.js", "settings/storage.js", "ui/control-view.js",
 "ui/hud-combat-view.js", "ui/hud-match-view.js", "ui/release-notes.js"] + [f"b{n}-fx.js" for n in range(284, 295)] + ["b289-switchback.js"]
SEARCH_META = '<meta name="claude:search" content="METAMORPH BREACH candidate build for visual review. A 2D side-scrolling hero action game with 70 heroes, playable on desktop and touch screens. This is a development candidate, not the public release.">'
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--sha"); ap.add_argument("--branch")
    ap.add_argument("--label", default=""); ap.add_argument("--artifact-meta", action="store_true", help="add the claude:search meta (Claude artifact only)")
    ap.add_argument("--standalone", type=pathlib.Path, help="also write one HTML file for local play without a server")
    ap.add_argument("--review", help="private practice panel, comma-separated ids, current first (caliber,tecton)")
    a = ap.parse_args(); root = pathlib.Path(__file__).resolve().parents[2]; out = pathlib.Path(a.out)
    git = lambda *x: subprocess.run(["git", "-C", str(root), *x], capture_output=True, text=True).stdout.strip()
    sha = a.sha or git("log", "-1", "--format=%h", "--", "index.html"); br = a.branch or git("rev-parse", "--abbrev-ref", "HEAD")
    if not sha or not br: sys.exit("provide --sha and --branch outside a game checkout")
    if out.exists() and any(out.iterdir()): sys.exit("choose an empty staging folder")
    if a.standalone and a.standalone.exists(): sys.exit("choose a new standalone file")
    for rel in RUNTIME:
        src = root / rel
        if not src.exists(): sys.exit(f"missing runtime file: {rel}")
        (out / rel).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(src, out / rel)
    p = out / "index.html"; s = p.read_text(encoding="utf-8")
    badge = ('<style>body:has(#hud:not([hidden])) #candidateBadge{left:50%;transform:translateX(-50%)}'
             'body:has(#hud:not([hidden])) #candidateBadge span{display:none}</style>'
             '<div id="candidateBadge" style="position:fixed;bottom:6px;z-index:99999;font:11px/1.3 system-ui,sans-serif;color:#d8f3ec;background:#0b1a22cc;'
             f'border:1px solid #2f5a5a;border-radius:4px;padding:3px 6px;pointer-events:none">후보 <span>{html.escape(br)} · </span>게임 {html.escape(sha)}<span>{" · " + html.escape(a.label) if a.label else ""} · 공개판 아님</span></div>')
    if a.review:
        ids = a.review.split(',')
        if len(ids) != len(set(ids)) or not all(re.fullmatch('[a-z0-9_]+', i) for i in ids):
            sys.exit("invalid review ids")
        panel = pathlib.Path(__file__).with_name("review_panel.html").read_text(encoding="utf-8")
        badge += panel.replace("__REVIEW_IDS__", json.dumps(ids))
        # A static review build has no worker. Keep preferences readable but never
        # persist practice presets, selection or other writes from this page.
        worker = "if('serviceWorker' in navigator&&window.isSecureContext)"
        if s.count(worker) != 1: sys.exit("check service worker registration")
        s = s.replace(worker, "if(false)")
        storage = out / 'settings/storage.js'
        js = storage.read_text(encoding="utf-8")
        for token, replacement in [
            ("const keys=", "const preview=new Map();\n const keys="),
            ("localStorage.getItem(key)", "preview.has(key)?preview.get(key):localStorage.getItem(key)"),
            ("localStorage.setItem(key,value)", "preview.set(key,String(value))")
        ]:
            if js.count(token) != 1: sys.exit("check review storage adapter")
            js = js.replace(token, replacement)
        storage.write_text(js, encoding="utf-8")
    anchor = "<meta name=\"breach-build\""
    if a.artifact_meta and anchor in s: s = s.replace(anchor, SEARCH_META + anchor, 1)
    i = s.rfind("</body>"); s = s[:i] + badge + s[i:] if i >= 0 else s + badge
    p.write_text(s, encoding="utf-8"); print(f"staged {len(RUNTIME)} files -> {out} (badge: {br} {sha})")
    if a.standalone:
        # Data URLs preserve script order, including the deferred release notes.
        s = s.replace('<link rel="manifest" href="./manifest.webmanifest">', '')
        for rel in RUNTIME:
            if rel.endswith('.js'):
                attr, mime = 'src', 'text/javascript'
            elif rel.endswith('.svg'):
                attr, mime = 'href', 'image/svg+xml'
            else:
                continue
            token = f'{attr}="./{rel}"'
            # A release may version its script URL to bypass the preceding HTTP cache.
            if attr == 'src' and token not in s:
                build = re.search(r'<meta name="breach-build" content="(B[0-9.]+)">', s)
                if build:
                    token = f'src="./{rel}?v={build[1]}"'
            if token not in s: sys.exit(f"missing script or icon reference: {rel}")
            data = base64.b64encode((out / rel).read_bytes()).decode('ascii')
            s = s.replace(token, f'{attr}="data:{mime};base64,{data}"')
        a.standalone.write_text(s, encoding="utf-8")
if __name__ == "__main__": main()

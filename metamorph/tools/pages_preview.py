#!/usr/bin/env python3
"""Local-only Pages subpath rehearsal; never deploys or writes tracked source."""
import argparse
import functools
import hashlib
import http.server
import io
import json
import re
import subprocess
import tarfile
import tempfile
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
COMPILED = ("core/math.js", "ui/combat-input.js", "ui/hud.js")

def sha(data):
    return hashlib.sha256(data).hexdigest()

def snapshot(path):
    return {p.relative_to(path).as_posix(): sha(p.read_bytes())
            for p in path.rglob("*") if p.is_file()}

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

def rehearsal():
    dist = ROOT / "dist"
    assert (dist / "index.html").is_file(), "npm run build required"
    before_dist = snapshot(dist)
    assert all(p in before_dist for p in (*COMPILED, "sw.js", "index.html"))
    source_sw = (ROOT / "sw.js").read_text(encoding="utf-8")
    assert (dist / "sw.js").read_bytes() == (ROOT / "sw.js").read_bytes()
    match = re.search(r"const ASSETS=\[([^\]]+)\]\.map\(", source_sw)
    assert match, "missing precache"
    assets = set(re.findall(r"'([^']+)'", match[1]))
    assert assets | {"sw.js", "vite-bridge.mjs"} == set(before_dist), "build asset inventory differs"
    assert all(before_dist[p] != sha((ROOT / p).read_bytes()) for p in COMPILED)
    fingerprint = sha(json.dumps(before_dist, sort_keys=True).encode())[:16]
    version = "metamorph-vA12-L6f-" + fingerprint
    with tempfile.TemporaryDirectory(prefix="origin-pages-") as temp:
        site = Path(temp) / "mobile-battle-game"
        site.mkdir()
        archive = subprocess.check_output(["git", "archive", "--format=tar", "HEAD"], cwd=REPO)
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            tar.extractall(site, filter="data")
        before = snapshot(site)
        for name in before_dist:
            dest = site / "metamorph" / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes((dist / name).read_bytes())
        sw = site / "metamorph/sw.js"
        staged, n = re.subn(r"const VERSION='metamorph-v[^']+'", "const VERSION='"+version+"'", source_sw, count=1)
        assert n == 1, "missing version"
        sw.write_text(staged, encoding="utf-8")
        after = snapshot(site)
        changed = sorted(p for p in before.keys() | after.keys() if before.get(p) != after.get(p))
        permitted = {"metamorph/" + p for p in before_dist}
        assert set(changed) <= permitted, changed
        assert all(after["metamorph/"+p] == before_dist[p] for p in before_dist if p != "sw.js")
        assert all("metamorph/"+p in changed for p in COMPILED)
        assert "metamorph/sw.js" in changed
        assert before["breach/index.html"] == after["breach/index.html"]
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=temp))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{server.server_port}/mobile-battle-game/"
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch()
                context = browser.new_context(viewport={"width": 960, "height": 411}, is_mobile=True, has_touch=True)
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                assert page.goto(url + "metamorph/").ok
                page.locator("#titlePlay").wait_for()
                verify = """() => typeof OriginMath==='object' && typeof OriginInputGeometry==='object' && typeof OriginHudMath==='object'
                    && OriginMath.directSlide(1,2,0,0,()=>false).x===1
                    && OriginInputGeometry.dragIntent({moved:false,enter:6,cancel:4},0,0)==='tap'
                    && OriginHudMath.clockText(61)==='01:01'"""
                assert page.evaluate(verify), "compiled runtime globals or results absent"
                assert page.evaluate("""() => [...document.querySelectorAll('a')].some(a=>a.href===new URL('../breach/',location.href).href)"""), "Breach link absent"
                assert context.request.get(url + "breach/index.html").ok, "sibling route inaccessible"
                page.evaluate("navigator.serviceWorker.register('./sw.js',{scope:'./'})")
                page.wait_for_function("!!navigator.serviceWorker.controller", timeout=30000)
                assert page.evaluate("async () => (await navigator.serviceWorker.ready).scope") == url+"metamorph/"
                assert page.evaluate("async v => (await caches.keys()).includes(v)", version)
                for p in COMPILED:
                    assert page.evaluate("""async ([v,p]) => !!(await (await caches.open(v)).match(new URL(p,location.href).href))""", [version,p]), p
                context.set_offline(True)
                page.reload(wait_until="load")
                page.locator("#titlePlay").wait_for()
                assert page.evaluate(verify), "compiled functions absent offline"
                page.locator("#titleLab").click()
                assert page.locator("#labLaunch").is_enabled()
                assert not errors, errors
                context.close()
                browser.close()
        finally:
            server.shutdown()
            server.server_close()
        assert snapshot(dist) == before_dist, "dist changed during rehearsal"
        return {"mode":"local Pages subpath rehearsal, not deployment",
                "cache_version":version, "compiled_assets":list(COMPILED),
                "changed_paths":changed, "non_origin_changes":0,
                "unchanged_breach_index_sha256":before["breach/index.html"],
                "runtime_online_offline":"PASS"}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    result = rehearsal()
    args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))

"""04U-V: representative-eight render isolation (tecton_isolation's probe), repeated, with the
adaptive-quality governor pinned.

Cause of the 04U flake (40/48): b124zSample raises b124zPerf.level from real frame cost
(performance.now) while the page loads and the practice scene starts. frameDensity() returns
max(level, ...), so render(1,STEP) in the probe used visual density 1 in some runs and 0 in
others. Caliber B/S/E and Inertia E crops change with density; the other 40 do not. Seeding
Math.random or freezing Date.now did not help; freezing performance.now or pinning the
governor did (6/6 each). This tool pins level/hot/cool to 0 right before each render and
records the level it found, so a run that would have drifted is visible, not hidden.
Every run is reported; nothing is selected.
Usage: glacier_04uv_iso8.py REF CAND OUT.json [--runs 3] [--no-pin]
"""
import argparse, base64, hashlib, json, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tecton_isolation as ti  # noqa: E402
import tecton_check as tc  # noqa: E402
from tecton_check import sync_playwright  # noqa: E402

IDS = "['caliber','inertia','morrow','rampart','reaper','rupture','tecton','trigon']"


def probe(pin):
    js = ti.PROBE.replace("['rupture','rampart','trigon','tecton']", IDS)
    old = "shake=0;render(1,STEP);"
    assert js.count(old) == 1
    return js.replace(old, "shake=0;(window.__lv??={})[id+'-'+k+'-'+side]=b124zPerf.level;"
                      + ("b124zPerf.level=0;b124zPerf.hot=0;b124zPerf.cool=0;" if pin else "") + "render(1,STEP);")


def once(browser, root, js):
    with tc.serve(root) as url:
        pg = browser.new_page(viewport={'width': 1280, 'height': 800})
        errors = []
        pg.on('pageerror', lambda e: errors.append(str(e)))
        pg.add_init_script(tc.FREEZE_LOOP)
        pg.goto(url)
        tc.select_hero(pg, 35)
        pg.evaluate(tc.OBSERVE)
        pg.evaluate('window.qaManualFrames=true')
        d = pg.evaluate(js, tc.PREPARE)
        levels = pg.evaluate('window.__lv')
        pg.close()
        assert not errors, errors
    return {k: hashlib.sha256(base64.b64decode(v)).hexdigest() for k, v in d.items()}, sorted(set(levels.values()))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('ref', type=Path)
    ap.add_argument('cand', type=Path)
    ap.add_argument('out', type=Path)
    ap.add_argument('--runs', type=int, default=3)
    ap.add_argument('--no-pin', action='store_true')
    a = ap.parse_args()
    js = probe(not a.no_pin)
    rows = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=shutil.which('chromium') or '/usr/bin/chromium')
        for n in range(a.runs):
            for pair in (('ref', 'ref'), ('ref', 'cand')):
                (h1, l1), (h2, l2) = (once(b, a.ref if p == 'ref' else a.cand, js) for p in pair)
                assert len(h1) == len(h2) == 48
                diff = sorted(k for k in h1 if h1[k] != h2[k])
                rows.append(dict(run=n+1, pair='-'.join(pair), identical=48-len(diff), differ=diff,
                                 levelsFound=[l1, l2], hashes=h2 if pair[1] == 'cand' else None))
                print(n+1, '-'.join(pair), 48-len(diff), '/48', 'levels found', l1, l2, diff[:3], flush=True)
        b.close()
    ok = all(r['identical'] == 48 for r in rows)
    a.out.write_text(json.dumps(dict(pinned=not a.no_pin, runs=a.runs, ok=ok, rows=rows), indent=1)+'\n')
    print('ISO8', 'PASS' if ok else 'FAIL', f'{sum(r["identical"]==48 for r in rows)}/{len(rows)} comparisons 48/48')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()

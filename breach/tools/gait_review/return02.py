"""C-RETURN 02 gait comparison: the walk.py probe (diagnose=True) on a reference and a candidate checkout.

Per hero and direction, 750 samples at 60 fps (two 120 Hz ticks each), 35% movement request for the first
60 samples (or the first 240 in the 'slow' run). Sequence (D->A): forward f<240, reverse f240, back f240-379,
stop f380-409, forward f410+, jump f416, fire f510-561, reload f566. A->D mirrors the keys (inverse=True).
The 35% run only lowers the movement request passed to physics(); it is not a touch-stick measurement.

Reported, never re-thresholded (contact = boot.soleY >= -0.25 px, the legacy gate):
 - reversal: knee max step, P95, strongest 2-frame return (metrics.reversals) in f240-270, plus every
   3-sample window over the whole run with a >= 8 px out-and-back (count and frames).
 - grounded double-unsupported runs (both soles above the gate while a.ground) longer than 2 frames, per window.
 - landing: frames from touch-down until one sole is in contact.
 - per window (metrics.section): knee/ankle P95, kneeAboveHip, maxReach, hand/elbow/weapon-tip P95, lean.
 - slow 35%: metrics.contacts on world heel/toe (fixed, drag, blend, blendDrag, swing, transition, ordinary).
 - heavy eight: forward f90-240 and back f270-380 plant pairs and P95 (stride_check windows), and the 35% run:
   grounded double-unsupported frames and runs, contact slip per heavy phase. The probe labels the plant
   phase 'blend' and drag 'blendDrag' below 118 px/s (walk.py), whatever the runtime weight is.
Render conditions are pinned: b124zPerf level/hot/cool = 0, reduceMotion false, visualDensity 0.
Usage: return02.py REF CAND OUT.json [--heroes reaper,caliber,tecton] [--film DIR]
"""
import argparse, base64, json, math, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from metrics import contacts, reversals, section, contact  # noqa: E402
from walk import PROBE, serve, FREEZE_LOOP, select_hero, OBSERVE, PREPARE, sync_playwright  # noqa: E402

PIN = "b124zPerf.level=0;b124zPerf.hot=0;b124zPerf.cool=0;reduceMotion=false;"
PROBE_PINNED = PROBE.replace("elapsed=12;paused=true;", "elapsed=12;paused=true;" + PIN, 1)
assert PROBE_PINNED != PROBE
LITE = False
PROBE_PINNED = PROBE_PINNED.replace("b437rUpdate(a,2*STEP);", "b124zPerf.level=0;b437rUpdate(a,2*STEP);", 1)


def returns(rows, threshold=8.0):
    out = []
    for foot in range(2):
        for a, b, c in zip(rows, rows[1:], rows[2:]):
            p, q, r = [v['legs'][foot][3:5] for v in (a, b, c)]
            if sum((j-i)*(k-j) for i, j, k in zip(p, q, r)) < 0:
                excess = (math.dist(p, q)+math.dist(q, r)-math.dist(p, r))/2
                if excess >= threshold:
                    out.append(dict(foot=foot, frames=[a['f'], b['f'], c['f']], returnPx=round(excess, 3)))
    return out


def unsupported_runs(rows):
    runs, cur = [], None
    for r in rows:
        if r['ground'] and not any(contact(l) for l in r['legs']):
            if cur is None:
                cur = [r['f'], r['f']]
            else:
                cur[1] = r['f']
        else:
            if cur:
                runs.append(cur)
            cur = None
    if cur:
        runs.append(cur)
    return [dict(frames=c, length=c[1]-c[0]+1) for c in runs]


def landing(rows):
    land = next((r['f'] for p, r in zip(rows, rows[1:]) if not p['ground'] and r['ground'] and r['f'] > 400), None)
    if land is None:
        return None
    first = next((r['f'] for r in rows if r['f'] >= land and any(contact(l) for l in r['legs'])), None)
    return dict(touchdown=land, firstSole=first, frames=None if first is None else first-land,
                ms=None if first is None else round((first-land)*1000/60, 1))


WINDOWS = [('slow', 20, 60), ('accel', 60, 85), ('forward', 90, 240), ('reverse', 240, 270), ('back', 270, 380),
           ('stop', 380, 410), ('land', None, 510), ('attack', 510, 562)]


def summarise(frames):
    byf = {r['f']: r for r in frames}
    land = landing(frames)
    out = {'landing': land, 'returns8': returns(frames), 'unsupported>2': {}}
    for name, s, e in WINDOWS:
        if s is None:
            s = land['touchdown'] if land else 470
        rows = [byf[f] for f in range(s, e) if f in byf]
        sec = section(rows)
        out[name] = {k: sec[k] for k in ('knee95', 'ankle95', 'kneeAboveHip', 'maxReach', 'unsupported', 'hand95', 'elbow95',
                                          'tip95', 'tipY', 'leanX', 'plantPairs', 'plant95', 'slip', 'slip95', 'ms')}
        out['unsupported>2'][name] = [u for u in unsupported_runs(rows) if u['length'] > 2]
    rel = [r for r in frames if r['reload'] > 0]
    if rel:
        sec = section(rel)
        out['reload'] = {k: sec[k] for k in ('hand95', 'elbow95', 'tip95', 'knee95')}
    rv = reversals([byf[f] for f in range(240, 270)])
    out['reversal'] = {k: rv[k] for k in ('max', 'p95', 'frames', 'foot', 'strongestReturn')}
    out['combat'] = dict(path=[round(r['x'], 4) for r in frames], v=[round(r['v'], 4) for r in frames],
                         shots=[r['shots'] for r in frames], ammo=[r['ammo'] for r in frames], reload=[r['reload'] for r in frames],
                         attack=[r['attack'] for r in frames], walk=[round(r['walk'], 6) for r in frames])
    return out


def run_root(browser, root, heroes, heavy_ids, film):
    with serve(root) as url:
        pg = browser.new_page(viewport={'width': 1280, 'height': 800})
        errors = []
        pg.on('pageerror', lambda e: errors.append(str(e)))
        pg.add_init_script(f"({FREEZE_LOOP})();Math.random=()=>.37")
        pg.goto(url)
        select_hero(pg, 37)
        pg.evaluate(OBSERVE)
        pg.evaluate('window.qaManualFrames=true')
        res = {}
        for hero in heroes:
            h = res[hero] = {}
            for mode in ('DA', 'AD'):
                fr = pg.evaluate(PROBE_PINNED, dict(prepare=PREPARE, id=hero, diagnose=True, inverse=mode == 'AD',
                                                     film=list(range(228, 300)) + list(range(462, 492)) if film else False))['frames']
                if film:
                    for r in fr:
                        if 'image' in r:
                            (film/f"{hero}-{mode}-{r['f']:04}.jpg").write_bytes(base64.b64decode(r.pop('image')))
                h[mode] = summarise(fr)
            if LITE:
                continue
            slow = pg.evaluate(PROBE_PINNED, dict(prepare=PREPARE, id=hero, diagnose=True, film=False, limit=240, slowEnd=240))['frames']
            rows = slow[30:240]
            c = contacts(rows)
            h['slow35'] = dict(stats=c['stats'], unsupported=sum(1 for r in rows if r['ground'] and not any(contact(l) for l in r['legs'])),
                               unsupportedRuns=[u for u in unsupported_runs(rows) if u['length'] > 2],
                               runs=len(c['runs']), speed=section(rows)['speed'], knee95=section(rows)['knee95'])
        heavy = {}
        for hid in ([] if LITE else heavy_ids):
            fr = pg.evaluate(PROBE_PINNED, dict(prepare=PREPARE, id=hid, film=False, limit=380, slowEnd=60))['frames']
            heavy[hid] = {w: {k: section(fr[s:e])[k] for k in ('plantPairs', 'plant95', 'plant', 'unsupported')} for w, s, e in
                          (('forward', 90, 240), ('back', 270, 380))}
            heavy[hid]['path'] = [round(r['x'], 4) for r in fr]
            sl = pg.evaluate(PROBE_PINNED, dict(prepare=PREPARE, id=hid, diagnose=True, film=False, limit=240, slowEnd=240))['frames'][30:240]
            st = contacts(sl)['stats']
            heavy[hid]['slow35'] = dict(unsupported=sum(1 for r in sl if r['ground'] and not any(contact(l) for l in r['legs'])),
                                        runs=[u for u in unsupported_runs(sl) if u['length'] > 2],
                                        plantSlow={k: st[k] for k in ('blend', 'blendDrag', 'transition', 'fixed', 'drag', 'swing')},
                                        path=[round(r['x'], 4) for r in sl])
        pg.close()
        assert not errors, errors
        return dict(heroes=res, heavy=heavy)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('ref', type=Path)
    ap.add_argument('cand', type=Path)
    ap.add_argument('out', type=Path)
    ap.add_argument('--heroes', default='reaper,caliber,tecton')
    ap.add_argument('--film', type=Path)
    ap.add_argument('--lite', action='store_true', help='D->A and A->D runs only (no 35%% run, no heavy windows); --heroes all = 70')
    a = ap.parse_args()
    global LITE
    LITE = a.lite
    if a.film:
        a.film.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw, pw.chromium.launch(executable_path=shutil.which('chromium') or '/usr/bin/chromium') as b:
        with serve(a.cand.resolve()) as url:
            pg = b.new_page()
            pg.add_init_script(f"({FREEZE_LOOP})();")
            pg.goto(url)
            heavy_ids = pg.evaluate('()=>[...C3_HEAVY.keys()].map(i=>HERO[i].id)')
            ids = pg.evaluate('()=>HERO.map(h=>h.id)')
            pg.close()
        heroes = ids if a.heroes == 'all' else a.heroes.split(',')
        assert len(heavy_ids) == 8
        out = {}
        for tag, root in (('ref', a.ref), ('cand', a.cand)):
            film = None
            if a.film:
                film = a.film/tag
                film.mkdir(exist_ok=True)
            out[tag] = run_root(b, root.resolve(), heroes, heavy_ids, film)
    same = {}
    for hero in heroes:
        for mode in ('DA', 'AD'):
            x, y = out['ref']['heroes'][hero][mode]['combat'], out['cand']['heroes'][hero][mode]['combat']
            same[f'{hero}-{mode}'] = {k: x[k] == y[k] for k in x}
    for hid in out['ref']['heavy']:
        same[f'heavy-{hid}-path'] = out['ref']['heavy'][hid]['path'] == out['cand']['heavy'][hid]['path']
        same[f'heavy-{hid}-slowpath'] = out['ref']['heavy'][hid]['slow35']['path'] == out['cand']['heavy'][hid]['slow35']['path']
    out['combatSame'] = same
    a.out.write_text(json.dumps(out, separators=(',', ':'))+'\n')
    for hero in heroes:
        for mode in ('DA', 'AD'):
            r, c = out['ref']['heroes'][hero][mode], out['cand']['heroes'][hero][mode]
            print(hero, mode, 'rev max', r['reversal']['max'], '->', c['reversal']['max'], '| returns>=8', len(r['returns8']), '->', len(c['returns8']),
                  '| fwd knee95', r['forward']['knee95'], '->', c['forward']['knee95'], '| unsup>2', sum(map(len, r['unsupported>2'].values())), '->',
                  sum(map(len, c['unsupported>2'].values())), '| land', r['landing'] and r['landing']['frames'], '->', c['landing'] and c['landing']['frames'])
    print('combat identical:', all(all(v.values()) if isinstance(v, dict) else v for v in same.values()))


if __name__ == '__main__':
    main()

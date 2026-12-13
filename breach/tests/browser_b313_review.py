"""B313: read 28 cast tracks against the B312 shake gate, or render a compact kit comparison."""
import argparse
import json
from pathlib import Path

from browser_b309_lens_compare import PROBE, ROOT, PREPARE, FREEZE_LOOP, OBSERVE, load, select_hero, serve, sheet
from playwright.sync_api import sync_playwright

HEROES = (54, 0, 44, 7, 50, 63, 9)


def tracks(files):
    result = {}
    for path in files:
        assert 'e2-full' in path.name, 'requires --every 2 --full'
        for hero in json.loads(path.read_text()):
            result[hero['slug']] = hero['casts']
    return result


def compare(before, after, path):
    ref, cand = tracks(before), tracks(after)
    assert set(ref) == set(cand) and len(ref) == len(HEROES)
    report = {}
    failures = []
    for hero in ref:
        for cast in 'BSEQ':
            key = f'{hero}-{cast}'
            a, b = ref[hero][cast], cand[hero][cast]
            report[key] = {k: [a[k], b[k]] for k in ('visible', 'shape', 'vshake', 'fade')}
            if b['vshake'] > a['vshake'] + .15 or (a['visible'] and not b['visible']):
                failures.append(key)
    path.write_text(json.dumps(report, indent=1))
    assert not failures, failures
    print(len(report), 'B312 vshake + 0.15 gates passed')


def kits(browser, width, side, folder):
    mobile = width != 1280
    size = dict(width=width, height=840 if mobile else 800)
    view = 'enemy' if mobile else 'ally'
    probe = PROBE.replace("for(const view of ['ally','enemy'])", f"for(const view of ['{view}'])")
    with serve(ROOT) as url, browser.new_context(viewport=size, is_mobile=mobile, has_touch=mobile) as context:
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page, 0)
        page.evaluate(OBSERVE)
        page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
        for hid in HEROES:
            rows = []
            for cast in 'BSEQ':
                ticks = [2, 10, 18, 24, 32, 46] if cast == 'B' else [2, 10, 20, 36, 70, 110]
                if (hid, cast) == (0, 'S'):
                    ticks = [2, 20, 360, 384, 396, 424]
                r = page.evaluate(probe, dict(prepare=PREPARE, id=hid, cast=cast, side=side,
                                              low=mobile, ticks=ticks, attribute=False, dist=90 if cast == 'B' else 140))
                rows.append((cast + (' (cast rejected)' if not r['ok'] else ''),
                             [(f['label'], load(f['image'])) for f in r['frames']]))
            sheet(folder / f"kit-{hid+1:02}-{width}.jpg", f"{r['slug']} {width} {view} side {side}", rows, .72)
            print(width, r['slug'], [x for x, _ in rows], flush=True)
        assert not errors, errors


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--before', type=Path, nargs='+')
    parser.add_argument('--after', type=Path, nargs='+')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    if args.before and args.after:
        compare(args.before, args.after, args.out / 'shake.json')
    else:
        with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
            kits(browser, 1280, 1, args.out)
            kits(browser, 360, -1, args.out)

"""B312g: Tecton basic attack (36 Tecton, runtime id 35) close-up frames, public B311 vs candidate, same ticks.

Real engine scene of browser_b309_lens_compare (PROBE, fixed 1/120 s ticks, hold-fire basic at 70 px), cropped tight enough
to read the torso, both arms, the hammer axis, the strike contact and the fault line. Per tick it also records the
attack state (attack timer, basic-art timer, whether the b256Basic cue is live, damage dealt) and a body-only crop
(all FX removed) so the original body motion can be compared separately from the B312d FX.

Rows per side and view: BEFORE full, AFTER full, BODY (candidate, FX removed). BEFORE body and AFTER body are compared pixel
by pixel; a difference there would mean the body motion (not the FX) changed.

  python breach/tests/browser_b312g_tecton_basic.py --reference <public B311 checkout> --out <dir> [--width 360] [--low]
"""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw
from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_b309_lens_compare import PROBE as BASE
from browser_b309_ring_audit import load
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

HERO = 35
TICKS = (2, 6, 10, 14, 18, 20, 22, 24, 26, 28, 30, 33, 37, 42, 52, 66)
COLS = 8
VIEW_W, VIEW_H = 250, 150  # world px of the crop; the hero and the target stand 70 px apart

PROBE = BASE.replace("ww=520,wh=250,ow=364,oh=175", f"ww={VIEW_W},wh={VIEW_H},ow={VIEW_W * 2},oh={VIEW_H * 2}")
PROBE = PROBE.replace("cx=a.x+side*120,cy=a.y-50", "cx=a.x+side*30,cy=a.y-42")
OLD = "frame.rings=total;frame.full=full;out.frames.push(frame);"
assert PROBE.count(OLD) == 1
PROBE = PROBE.replace(OLD, """frame.rings=total;frame.full=full;
    frame.state={attack:+a.attack.toFixed(3),dur:+(a.attackDur||0).toFixed(3),art:+(a.basicArtT||0).toFixed(3),lock:+(a.actionLock||0).toFixed(3),
     cue:fx.filter(f=>f.style==='b256Basic'&&f.life>0).length,dmg:+(2000-b.hp).toFixed(1),face:a.face,angle:+a.angle.toFixed(3)};
    {const F=fx;fx=[];paint(cx,cy,viewer);frame.body=crop('body').image;fx=F;paint(cx,cy,viewer);}
    out.frames.push(frame);""")


def run(root, width, low, hero=HERO, ticks=TICKS, probe=PROBE):
    size = {1280: 800, 360: 840, 656: 728}[width]
    mobile = width != 1280
    out = {}
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(root) as url, browser.new_context(viewport={'width': width, 'height': size}, is_mobile=mobile,
                                                   has_touch=mobile) as context:
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, 0)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            for side in (1, -1):
                out[side] = page.evaluate(probe, dict(prepare=PREPARE, id=hero, cast='B', side=side, low=low,
                                                      ticks=list(ticks), attribute=False, dist=70))
            assert not errors, errors
    return out


def tiles(frames, key='image'):
    out = []
    for f in frames:
        im = load(f[key]).convert('RGB')
        d = ImageDraw.Draw(im)
        s = f['state']
        d.text((3, 3), f"{f['label']} atk {s['attack']:.2f}/{s['dur']:.2f} art {s['art']:.2f} cue {s['cue']} dmg {s['dmg']}", fill='#ffffff')
        out.append(im)
    return out


def block(img, y, label, ims, colour):
    tw, th = ims[0].size
    d = ImageDraw.Draw(img)
    d.text((4, y), label, fill=colour)
    y += 14
    for i, im in enumerate(ims):
        img.paste(im, (4 + (i % COLS) * (tw + 4), y + (i // COLS) * (th + 4)))
    return y + ((len(ims) + COLS - 1) // COLS) * (th + 4) + 6


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--reference', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--width', type=int, default=1280, choices=(1280, 360, 656))
    parser.add_argument('--low', action='store_true')
    parser.add_argument('--tag', default='')
    parser.add_argument('--before-label', default='public B311 0ed0da2')
    parser.add_argument('--after-label', default='candidate')
    parser.add_argument('--shrink', type=float, default=.6)
    parser.add_argument('--banneret', action='store_true', help='B313 hammer contact and body parity')
    args = parser.parse_args()
    name, prefix = 'Tecton', 'b312g-tecton'
    hero, ticks, probe = HERO, TICKS, PROBE
    if args.banneret:
        name, prefix, hero = 'Banneret', 'b313-banneret', 54
        ticks = (8, 14, 18, 20, 21, 22, 23, 24, 25, 26, 28, 30, 34, 40, 48, 56)
        probe = PROBE.replace('b256Basic', 'b292BannerHammer').replace(
            'face:a.face', "tip:fx.find(f=>f.style==='b292BannerHammer')?.b313Tip,face:a.face")
    args.out.mkdir(parents=True, exist_ok=True)
    low = args.width != 1280 or args.low
    tag = f"{args.width}{'-low' if low else ''}{args.tag}"
    before, after = (run(root, args.width, low, hero, ticks, probe) for root in (args.reference, args.root))
    report = {}
    for side in (1, -1):
        b, a = before[side], after[side]
        n = len(ticks)
        for v, view in enumerate(('ally', 'enemy')):
            bf, af = b['frames'][v * n:(v + 1) * n], a['frames'][v * n:(v + 1) * n]
            bb, ab = [load(f['body']).convert('RGB') for f in bf], [load(f['body']).convert('RGB') for f in af]
            diff = [ImageChops.difference(x, y).getbbox() is not None for x, y in zip(bb, ab)]
            report[f'side{side:+d}-{view}'] = {
                'body_differs_at_ticks': [t for t, dd in zip(ticks, diff) if dd],
                'before_state': [f['state'] for f in bf], 'after_state': [f['state'] for f in af],
                'damage': [b['enemy_ally'], a['enemy_ally']] if view == 'ally' else [b['enemy_enemy'], a['enemy_enemy']]}
            tbf, taf = tiles(bf), tiles(af)
            tw, th = tbf[0].size
            rows = ((len(ticks) + COLS - 1) // COLS)
            height = 18 + 3 * (14 + rows * (th + 4) + 6)
            img = Image.new('RGB', (4 + COLS * (tw + 4), height), '#10161f')
            ImageDraw.Draw(img).text((4, 3), f"{name} basic @{tag} side {side:+d} {view} view; ticks are 1/120 s after the first press",
                                     fill='#ffd27a')
            y = 18
            y = block(img, y, f'BEFORE ({args.before_label})', tbf, '#ffb27a')
            y = block(img, y, f'AFTER ({args.after_label})', taf, '#9fe3ff')
            y = block(img, y, 'BODY ONLY, FX removed (candidate)', [x.convert('RGB') for x in ab], '#b8e6a0')
            if args.shrink != 1:
                img = img.resize((int(img.width * args.shrink), int(img.height * args.shrink)), Image.LANCZOS)
            img.save(args.out / f"{prefix}-basic-{tag}-side{side:+d}-{view}.jpg", quality=80)
        print('BANNERET-B' if args.banneret else 'TECTON-B', tag, 'side', side, 'body differs at', report[f'side{side:+d}-ally']['body_differs_at_ticks'],
              'damage', report[f'side{side:+d}-ally']['damage'], flush=True)
    (args.out / f'{prefix}-basic-{tag}.json').write_text(json.dumps(report, ensure_ascii=False, indent=1))
    for key, r in report.items():
        if args.banneret:
            assert not r['body_differs_at_ticks'], key
            for before_state, after_state in zip(r['before_state'], r['after_state']):
                assert {k: v for k, v in after_state.items() if k != 'tip'} == {k: v for k, v in before_state.items() if k != 'tip'}, key
            states = r['after_state']
            contact = next(t for t, s in zip(ticks, states) if s['cue'])
            damage = next(t for t, s in zip(ticks, states) if s['dmg'] > 0)
            assert contact == damage == 23, (key, contact, damage)
            tip = states[ticks.index(contact)]['tip']
            assert tip['x'] > 0 and tip['ux'] > 0, (key, tip)
            assert all(s.get('tip') == tip for s in states if s['cue']), key
        assert r['damage'][0] == r['damage'][1], ('damage changed', key, r['damage'])


if __name__ == '__main__':
    main()

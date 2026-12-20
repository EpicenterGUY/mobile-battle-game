"""04U-V: transcend Glacier Q (four pulses) with three mixed targets, at real game size.

Same probe and scene as glacier_04s_frames.py (QM: three enemies, one ally, 215 px), plus
`a.transcend=true`, so the fourth pulse (re-freeze at the same 75 px, t204) runs. Views:
mobile 360x840 dpr3, cover 915x412 (Fold folded), inner 840x760 (Fold open), low 360x840 dpr1
with low quality and reduced motion. Each frame also stores the live warnings, the Q cues
(stage, life, max), targets, disarm cuffs and sliver positions.
Usage: glacier_04uv_frames.py CHECKOUT OUT VIEW... [-- CASE...]   CASE = QTM, QTM-enemy
"""
import sys, json, base64
from pathlib import Path
import glacier_d03 as d
from glacier_d03 import lens

TICKS = sorted(set([0, 24, 30, 36, 60, 84, 88, 89, 90, 91, 96, 120] + list(range(140, 266, 2)) + [149, 151, 203, 205]))


def main():
    root, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
    args = sys.argv[3:]
    views = args[:args.index('--')] if '--' in args else args
    cases = args[args.index('--')+1:] if '--' in args else ['QTM', 'QTM-enemy']
    out.mkdir(parents=True, exist_ok=True)
    js = d.probe().replace('(vw===1280?tile:cv)', 'cv')
    for old, new in [
        ("if(cast==='QT')a.transcend=true;", "if(cast==='QT'||cast==='QTM')a.transcend=true;"),
        ('frame.scale=scale;', """frame.scale=scale;frame.crop=[(cx-camX)*scale*cv.width/vw,(cy-camY)*scale*cv.height/vh,scale*cv.width/vw];
          frame.cues=fx.filter(f=>f.style==='b258Ult').map(f=>[f.art.stage,f.art.count,+f.life.toFixed(5),f.max,f.x,f.y,f.r]);
          frame.slivers=fx.filter(f=>f.b319Fracture).map(f=>[f.x,f.y,+f.life.toFixed(5),f.max]);
          frame.fields=heroFields.filter(f=>f.type==='b66h2Ice').map(f=>[f.b258Stage,f.r,+f.next.toFixed(4)]);""")]:
        assert js.count(old) == 1, old
        js = js.replace(old, new)
    with lens.sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser, lens.serve(root) as url:
        for view in views:
            w, h, dpr = {'mobile': (360, 840, 3), 'cover': (915, 412, 2.625), 'inner': (840, 760, 2), 'low': (360, 840, 1)}[view]
            pg = browser.new_page(viewport={'width': w, 'height': h}, device_scale_factor=dpr, is_mobile=w < 1000, has_touch=w < 1000)
            errors = []
            pg.on('pageerror', lambda e: errors.append(str(e)))
            pg.add_init_script(f"({lens.FREEZE_LOOP})();Math.random=()=>.37")
            pg.goto(url)
            lens.select_hero(pg, 37)
            pg.evaluate(lens.OBSERVE)
            pg.evaluate('window.qaManualFrames=true')
            for c in cases:
                data = pg.evaluate(js, dict(prepare=lens.PREPARE, id=37, cast=c.split('-')[0], side=1, dist=215, ticks=TICKS,
                                            low=view == 'low', attribute=c.endswith('enemy')))
                assert not errors and data['ok'], errors
                hp, hits = 2000, []
                # This probe paints one view per run, so the track holds a single pass.
                for t, row in enumerate(data['track']):
                    if row[0] < hp:
                        hits.append(t)
                    hp = row[0]
                for f in data['frames']:
                    (out/f"{view}-{c}-{f['t']:03}.jpg").write_bytes(base64.b64decode(f.pop('image')))
                    for k in ('rings', 'full', 'low', 'reduce', 'cuffs'):
                        f.pop(k, None)
                (out/f'{view}-{c}.json').write_text(json.dumps(dict(hits=hits, frames=data['frames'], sites=data.get('sites')), separators=(',', ':')))
                print(view, c, 'hits', hits, flush=True)
            pg.close()


if __name__ == '__main__':
    main()

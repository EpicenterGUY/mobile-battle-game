"""Extra close-up and linked-cast checks for the two hammer kits."""
import argparse
import json
from pathlib import Path
from PIL import ImageChops
import browser_b306_followup as quake
import browser_b312g_tecton_basic as close
import browser_b309_lens_compare as lens


def basics(reference, out, width):
    ticks = [16, 20, 21, 22, 23, 24, 26, 30, 36, 42]
    rows, result = [], {}
    for hero, name, impact in [(53,'Cairn',22),(54,'Banneret',23)]:
        cue = "f.kind==='slash'&&f.hero===53" if hero==53 else "f.style==='b292BannerHammer'"
        tip = 'b313RockTip' if hero==53 else 'b313Tip'
        probe = close.PROBE.replace("f.style==='b256Basic'",cue).replace(
            'face:a.face',f"tip:fx.find(f=>{cue})?.{tip},face:a.face")
        before, after = [close.run(root,width,width!=1280,hero,ticks,probe) for root in (reference,lens.ROOT)]
        for side in (1,-1):
            for v,view in enumerate(('ally','enemy')):
                key=f'{name} {side:+} {view}'
                sl=slice(v*len(ticks),(v+1)*len(ticks))
                a,b=before[side]['frames'][sl],after[side]['frames'][sl]
                assert len(a)==len(b)==len(ticks)
                for old,new in zip(a,b):
                    bodies=[lens.load(f['body']).convert('RGB') for f in (old,new)]
                    assert not ImageChops.difference(*bodies).getbbox(),key
                    assert all(new['state'][k]==val for k,val in old['state'].items() if k!='tip'),key
                hit=next(t for t,f in zip(ticks,b) if f['state']['dmg'])
                assert hit==impact==next(t for t,f in zip(ticks,b) if f['state']['cue']),key
                state=b[ticks.index(hit)]['state']
                point=state['tip']
                assert point['x']>0 and point['ux']>0 and point.get('x')!=59,key
                result[key]=dict(tick=hit,contact=state,body_frames_equal=len(b))
                if (side,v)==((1,0) if width==1280 else (-1,1)):
                    for label,frames in [('original',a),('candidate',b)]:
                        rows.append((key+' '+label,[(f['label'],lens.load(f['image'])) for f in frames]))
    lens.sheet(out/f'close-{width}.jpg',f'{width} / 70 px / both hammers',rows,.48)
    return result


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--reference',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    report={}
    for width in (1280,360,656):
        report[width]=basics(args.reference,args.out,width)
        print(width,'basic body and impact match',flush=True)
    with lens.sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        for layout in quake.VIEWPORTS:
            a,b=[quake.fault_frames(browser,root,layout,True) for root in (args.reference,lens.ROOT)]
            assert a['hp']==b['hp']
            report['quake '+str(layout)]=b['hp']
    (args.out/'contact.json').write_text(json.dumps(report,indent=1)+'\n')


if __name__=='__main__':
    main()

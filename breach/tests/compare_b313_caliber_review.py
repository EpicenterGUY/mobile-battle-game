"""Compare recorded Caliber poses and impacts, then show projectile and contact details."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw
from browser_b309_lens_compare import load


def read(path):
    return json.loads(path.read_text())


def summarize(reference, current, out):
    stats = {}
    for w in (360, 656, 1280):
        rows = read(current/f'report-{w}.json')
        count = {'pairs':len(rows), 'poses':0, 'frames':0, 'ticks':0, 'launch':0,
                 'contact':0, 'numbers':0, 'overlaps':0}
        for key, r in rows.items():
            name = f"{w}-{key.replace('/', '-')}.json"
            a,b = read(reference/name),read(current/name)
            for field in ('launch','track','contacts','impacts','poses','hits'):
                assert a.get(field)==b.get(field),(name,field)
            count['poses'] += sum(p is not None for t,p in b['poses'])
            count['launch'] += r['delta'] is not None
            count['contact'] += len(r['contacts'])
            count['ticks'] += r['ticks']
            count['frames'] += r['frames']
            count['numbers'] += r['labels'][1][0]
            count['overlaps'] += r['labels'][1][1]
        stats[w]=count
    (out/'comparison.json').write_text(json.dumps(stats,indent=2)+'\n')


def sheet(reference,current,out):
    # Relative canvas crops recorded by browser_b313_caliber.grab at 0.94 px/unit.
    sheet = Image.new('RGB',(4*260,6*156),'#101821')
    draw = ImageDraw.Draw(sheet)
    for i,(c,dist) in enumerate([('B',414),('S',414),('E',162)]):
        for j,path in enumerate([reference,current]):
            data=read(path/f'360-{c}-1.json')
            hit,x,_=data['contacts'][0]
            frames={f['t']:f for f in data['frames']}
            for col,t in enumerate([hit//2,hit-1,hit,hit+3]):
                img=load(frames[t]['image'])
                target=data['track'][t][-2][0][0] if col==0 else x
                px=round(img.width*.5+(target-data['track'][0][0]-dist*.5)*.94)
                py=round(img.height*.5+(730-666)*.94)
                tile=img.crop((px-74,py-40,px+54,py+26))
                left,top=col*260,(2*i+j)*156
                draw.text((left+4,top+2),f"{c}   {'BEFORE' if not j else 'AFTER'}   t{t}",
                          fill='#ffd59d' if not j else '#8debee')
                sheet.paste(tile.resize((256,132),Image.Resampling.NEAREST),(left,top+20))
    sheet.save(out/'rounds.png')


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for field in ('reference','current','out'):
        ap.add_argument('--'+field,type=Path,required=True)
    args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    sheet(args.reference,args.current,args.out)
    summarize(args.reference,args.current,args.out)

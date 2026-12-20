"""Matched 90 px hammer kit captures and combat timeline checks."""
import argparse
import json
from pathlib import Path
import browser_b309_lens_compare as lens

TIMES = dict(B=[0,4,10,16,20,22,23,24,28,36,46,56], S=[0,3,7,12,18,25,32,41,50,58],
             E=[0,1,3,6,10,15,20,26,35,48], Q=[1,15,21,22,29,30,37,48,57,66,81,82,83,92,105,117,137])
CASES = [(h,c,t,90) for h in (54,53) for c,t in TIMES.items()]
anchor = 'tick(STEP);firing=false;if(i>=1)a.qaCastPoint=null;'
assert lens.PROBE.count(anchor)==1
lens.PROBE=lens.PROBE.replace(anchor,anchor+"""
 (out.track??=[]).push([b.hp,b.x,b.y,a.x,a.y,a.attack,a.actionLock,...a.cool,a.dash,a.ult,a.nShield?.hp]);
 if(ticks.includes(i)&&view==='ally')(out.scenes??=[]).push([i,2000-b.hp,fx.filter(f=>f.style||f.kind==='slash').map(f=>f.style||f.kind)]);""")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--cache',type=Path,required=True)
    ap.add_argument('--root',type=Path,default=lens.ROOT)
    ap.add_argument('--reference',type=Path)
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    for p in (args.cache,args.out):p.mkdir(exist_ok=True,parents=True)
    for w in (1280,360,656):
        run=lens.run(args.root,w,w!=1280,None,CASES)
        rows,stats=[],{}
        for h,c,t,_ in CASES:
            for side in (1,-1):
                a=run[h,c,side]
                name=f"{a['slug']}-{c}-{side}"
                assert a['ok'],name
                file=name+f'-{w}.json'
                (args.cache/file).write_text(json.dumps(a))
                versions=[('new',a)]
                if args.reference:
                    b=json.loads((args.reference/file).read_text())
                    assert a['track']==b['track'],name
                    versions=[('base',b),('new',a)]
                stats[name]=dict(hit=next((i for i,v in enumerate(a['track']) if v[0]<2000),None),
                                 hp=[a['enemy_ally'],a['enemy_enemy']])
                for j,view in enumerate(('ally','enemy')):
                    for label,data in versions:
                        if not args.reference and (j or side<0):continue
                        frames=data['frames'][len(t)*j:len(t)*(j+1)]
                        rows.append((name+' '+view+' '+label,[(f['label'],lens.load(f['image'])) for f in frames]))
            if args.reference:
                lens.sheet(args.out/f'{h}-{c}-{w}.jpg',f'{w} / 120 Hz / 90 px',rows,.66)
                rows=[]
        if not args.reference:
            lens.sheet(args.out/f'kit-{w}.jpg',str(w),rows,.6)
        (args.out/f'{w}.json').write_text(json.dumps(stats,indent=1)+'\n')
        print(w,'ok',flush=True)

if __name__=='__main__':
    main()

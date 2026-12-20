"""Matched 90 px scythe and fan kit captures and combat timeline checks."""
import argparse
import json
from pathlib import Path
import browser_b309_lens_compare as lens

TIMES = dict(B=[0,8,14,17,18,19,22,27,33,43,54], S=[0,1,3,6,9,12,16,20,24,28,33,41],
             E=[0,1,3,6,9,12,16,20,24,28,33,41,48], Q=[0,12,20,21,25,26,27,36,50,65,70,71,72,78,90,112,138])
CASES = [(h,c,t,90) for h in (18,63) for c,t in TIMES.items()]
# Start with either fan stance and a separate outer-blade/soul test.
CASES += [(h,c+'P',TIMES[c],120 if h==18 else 90) for h in (18,63) for c in 'SE']
lens.PROBE=lens.PROBE.replace("out.ok=!!skill(a,k);", """
 if(cast.endsWith('P')){
   if(id===63)b75bState(a).open=true;
   if(id===18){a.souls=3;a.soulUntil=elapsed+10;}
 }
 out.ok=!!skill(a,k);""")
lens.PROBE=lens.PROBE.replace("const hp0=b.hp;", "const hp0=2000;")
anchor = 'tick(STEP);firing=false;if(i>=1)a.qaCastPoint=null;'
assert lens.PROBE.count(anchor)==1
lens.PROBE=lens.PROBE.replace(anchor,anchor+"""
 (out.track??=[]).push([b.hp,b.x,b.y,a.x,a.y,a.attack,a.actionLock,...a.cool,a.dash,a.ult,b.slow,a.mobCD,a.auxArmorT,a.auxSpeedT,a.souls,a.b75b?.open,a.castTime,...fx.filter(f=>f.owner===a.id).map(f=>[f.style,f.x,f.y,f.angle,f.r,f.life])]);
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
        for h,c,t,dist in CASES:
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
                    if c in ('B','Q'):
                        assert [f['image'] for f in a['frames']]==[f['image'] for f in b['frames']],name
                    versions=[('base',b),('new',a)]
                stats[name]=dict(hit=next((i for i,v in enumerate(a['track']) if v[0]<2000),None),
                                 hp=[a['enemy_ally'],a['enemy_enemy']],changes=[[i,2000-v[0]] for i,v in enumerate(a['track'][:len(a['track'])//2]) if v[0]!=(a['track'][i-1][0] if i else 2000)])
                for j,view in enumerate(('ally','enemy')):
                    for label,data in versions:
                        if not args.reference and (j or side<0):continue
                        frames=data['frames'][len(t)*j:len(t)*(j+1)]
                        rows.append((name+' '+view+' '+label,[(f['label'],lens.load(f['image'])) for f in frames]))
            if args.reference:
                lens.sheet(args.out/f'{h}-{c}-{w}.jpg',f'{w} / 120 Hz / {dist} px',rows,.66)
                rows=[]
        if not args.reference:
            lens.sheet(args.out/f'kit-{w}.jpg',str(w),rows,.6)
        (args.out/f'{w}.json').write_text(json.dumps(stats,indent=1)+'\n')
        print(w,'ok',flush=True)

if __name__=='__main__':
    main()

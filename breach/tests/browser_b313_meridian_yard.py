"""Confirm real Transit Yard platforms and the 4-level ultimate with Tempest S."""
import argparse
import json
from pathlib import Path
from browser_b313_meridian import inject,lens

inject("if(k===0||k===2||cast==='EA'){","""arena='yard';mapInit();
 place(a,2700-side*175);place(b,2700);place(c,a.x-side*90);
 if(k===2){""")
inject('for(const y of [585,420,255])platforms.push({x:b.x-400,y,w:800});','')
inject("if(cast==='QT')a.transcend=true;","if(k===2)a.transcend=true;")
inject("if(cast.endsWith('M')&&[34,46,70,94].includes(i)", "if(cast.endsWith('M')&&[46,70,94,118].includes(i)")
inject('cy=k===2?520','cy=k===2?478')

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--reference',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    cases=[(30,'QM',[0,42,45,46,58,69,70,84,93,94,104,116,117,118,119,120,121,122,132,141,166],175)]
    pre,post=[lens.run(root,360,True,None,cases) for root in (args.reference,lens.ROOT)]
    report={}
    for key,a in post.items():
        b=pre[key]
        assert a['ok'] and a['join']
        assert [s[:3] for s in a['sites']]==[[2700,y,105] for y in (722,557,392,227)]
        for field in ['sites','track','states','scenes']:
            assert a[field]==b[field],(key,field)
        assert [f['count'] for f in a['frames']]==[f['count'] for f in b['frames']]
        assert not any(f['overlaps'] for f in a['frames'])
        report[str(key)]=dict(sites=a['sites'],ticks=len(a['track']),frames=len(a['frames']),
            labels=[[sum(f[k] for f in d['frames']) for k in ('count','overlaps')] for d in (b,a)])
        if key[2]==1:
            lens.sheet(args.out/'yard.jpg','Transit Yard / four impacts / Tempest S',[
                (tag,[(f['label'],lens.load(f['canvas'])) for f in d['frames'] if 'canvas' in f])
                for tag,d in [('before',b),('after',a)]],1)
    (args.out/'yard.json').write_text(json.dumps(report,indent=1)+'\n')
    print(report)

if __name__=='__main__':
    main()

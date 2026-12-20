"""Check actual instant S/E damage just inside and outside the cone and radial limits."""
import argparse
import json
from pathlib import Path
from browser_b313_blades import lens

# Standing target extends 11 px sideways. Aim stays fixed as the dummy moves.
anchor="out.ok=!!skill(a,k);"
assert lens.PROBE.count(anchor)==1
lens.PROBE=lens.PROBE.replace(anchor,"""
 const prepared=cast.endsWith('P'),angleCase=cast.includes('A'),miss=cast.includes('M');
 const r=id===18?(k===0?145:155):k===0?(prepared?100:135):(prepared?155:115);
 const angle=angleCase?(miss?1.18:1.14):0,d=angleCase?85:r+(miss?12:10);
 place(b,a.x+side*d*Math.cos(angle),750-d*Math.sin(angle));
 out.ok=!!skill(a,k);
 out.test={loss:2000-b.hp,cool:a.cool[k],slow:b.slow,vx:b.vx,r,angle,d};
 return out;
""")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--reference',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    cases=[(h,c+test+stance,[0],90) for h in (18,63) for c in 'SE'
           for test in ('R','RM','A','AM') for stance in ('','P')]
    pre,post=[lens.run(root,1280,False,None,cases) for root in (args.reference,lens.ROOT)]
    assert pre==post
    report={}
    for (h,c,side),d in post.items():
        assert d['ok'] and (d['test']['loss']>0)==('M' not in c),(h,c,side,d['test'])
        report[f"{d['slug']}-{c}-{side}"]=d['test']
    args.out.mkdir(exist_ok=True,parents=True)
    (args.out/'ranges.json').write_text(json.dumps(report,indent=1)+'\n')
    print(len(report),'range and angle cases identical')

if __name__=='__main__':
    main()

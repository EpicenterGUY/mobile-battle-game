"""Reaper resource thresholds, extra skill, interruption and steep aim at cover scale."""
import argparse
import json
from pathlib import Path
from browser_b313_reaper import lens, inject

inject("out.ok=!!skill(a,k);", """
 if(cast.startsWith('SZ')){
   a.souls=cast==='SZ0'?0:1;a.soulUntil=elapsed+7;a.extraCool={};
   out.ok=!!skill(a,4);
 }else{
   if(cast==='SU')a.angle=side===1?-1.38:Math.PI+1.38;
   out.ok=!!skill(a,k);
 }""")
inject("if(cast==='B')firing=i<60;", """
 if(cast==='B'){firing=i===0;if(i===10)a.knock=.15;}""")
inject("const hp0=2000;", """
 out.difficulty=B124D_SUMMARY.map(s=>s[3]);
 out.extra=b54Extras(18).map(d=>[d.key,d.name]);
 const hp0=2000;""")
inject('if(!ticks.includes(i))continue;',"""
 (out.extraTrack??=[]).push([a.extraCool?.[4],a.knock,a.b76a2?.pending]);
 if(!ticks.includes(i))continue;""")

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--reference',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    times=[0,5,9,10,11,17,18,19,25,34,44]
    cases=[(18,c,times,d) for c,d in [('SZ0',110),('SZin',90),('SZtip',110),
                                     ('B',105),('SU',100),('S94',94),('S95',95)]]
    pre,post=[lens.run(root,360,True,None,cases) for root in (args.reference,lens.ROOT)]
    rows,report=[],{}
    for key,v in post.items():
        _,c,side=key
        for k in ('track','conditions','extraTrack','ok','extra','difficulty'):
            assert v[k]==pre[key][k],(key,k)
        assert v['ok']==(c!='SZ0'),c
        if c in ('SZ0','SZin','B','SZtip'):
            assert (v['enemy_ally']>0)==(c=='SZtip'),c
        if c in ('S94','S95'):
            assert v['track'][0][18]==int(c=='S95'),v['track'][0]
        report[str(key)]=[v['ok'],v['enemy_ally'],v['track'][0],v['extraTrack'][10]]
        if side==1:
            rows.append((c,[(f['label'],lens.load(f['image'])) for f in v['frames'][:len(times)]]))
    report.update(extra=v['extra'],difficulty=v['difficulty'])
    args.out.mkdir(exist_ok=True,parents=True)
    lens.sheet(args.out/'conditions.jpg','360 / extra, interruption, steep S, soul threshold',rows,.68)
    (args.out/'conditions.json').write_text(json.dumps(report,ensure_ascii=False,indent=1)+'\n')
    print(v['extra'],v['difficulty'])

if __name__=='__main__':
    main()

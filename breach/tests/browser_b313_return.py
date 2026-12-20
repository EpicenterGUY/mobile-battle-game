"""Focused hook return and overlapping casts, compared to 96f1e765."""
import argparse
import json
from pathlib import Path
from browser_b313_reaper import lens, inject

inject("if(cast.endsWith('A'))", """
 if(cast==='QMC'){
  const ally=make(1,a.team,a.x+side*23);
  place(ally,a.x+side*23);ally.dummy=true;ally.protect=0;actors.push(ally);
 }
 if(cast.endsWith('A'))""")
inject("if(!ticks.includes(i))continue;", """
 if(cast==='QMC'&&i===97){
  const ally=actors.at(-1);
  ally.angle=side===1?0:Math.PI;syncFacing(ally);
  ally.qaCastPoint=p;ally.cool=[0,0,0,0,0];ally.actionLock=0;
  out.join=!!skill(ally,0);
 }
 if(cast==='S'&&i===1)p.x=a.x-side*230;
 if(!ticks.includes(i))continue;""")
inject('ww=414,wh=376,ow=310,oh=282','ww=450,wh=530,ow=315,oh=371')
inject('cy=a.y-50','cy=a.y-104')
inject("const boxes=[],stamp=P.strokeText;", """
 const tags=[],steel=b313ScytheSteel;
 let gap=null;
 b313ScytheSteel=(point,...args)=>{
  if(cast==='S'||cast==='S1'){
   const tip=b313EdgeOrigin({owner:a.id,hero:18}),end=point(1,0);
   if(tip)gap=+Math.hypot(end[0]-tip[0],end[1]-tip[1]).toFixed(2);
  }
  return steel(point,...args);
 };
 const boxes=[],stamp=P.strokeText;""")
inject('if(this===ctx&&fx.some', """if(this===ctx&&HERO.some(h=>h.name===t))tags.push([t,x,y]);
 if(this===ctx&&fx.some""")
inject('frame.count=boxes.length;', """
 b313ScytheSteel=steel;frame.gap=gap;frame.tags=tags;
 frame.names=actors.filter(e=>fx.some(f=>f.damageTarget===e.id)).map(e=>HERO[e.hero].name);
 frame.count=boxes.length;""")
CASES=[(18,c,list(range(15,28)),90) for c in ('S','S1')]
CASES+=[(18,c,list(range(101,114)),89) for c in ('QC','QMC')]
CASES+=[(18,c,[0,4,12,19,25] if c not in ('B','QT') else
         ([17,18,19,24] if c=='B' else [21,62,103,144,152]),110)
        for c in ('B','E','E1','E2','S2','QT')]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--reference',required=True,type=Path)
    ap.add_argument('--out',required=True,type=Path)
    ap.add_argument('--width',type=int)
    args=ap.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    for w in ([args.width] if args.width else [360,656,1280]):
        pre,post=[lens.run(root,w,w!=1280,None,CASES) for root in (args.reference,lens.ROOT)]
        report={}
        rows=[]
        for key,a in post.items():
            b=pre[key]
            _,c,side=key
            assert a['ok'] and (c!='QMC' or a['join'])
            for field in ['track','conditions','scenes']:
                assert a[field]==b[field],(key,field)
            assert [f['count'] for f in a['frames']]==[f['count'] for f in b['frames']]
            if c in ('B','E','E1','E2','S2','QT'):
                assert a['frames']==b['frames'],key
            if c.startswith('Q') and c.endswith('C'):
                for frame in a['frames']:
                    assert sorted(t[0] for t in frame['tags'])==sorted(frame['names']) and len(frame['tags'])>=3
            if c in ('S','S1'):
                for j in (0,13):
                    assert a['frames'][j+8]['gap']<4 and a['frames'][j+10]['gap'] is None
            report[str(key)]=dict(ticks=len(a['track']),labels=sum(f['count'] for f in a['frames']),
                overlaps=[sum(f['overlaps'] for f in v['frames']) for v in (b,a)],
                gap=[f['gap'] for f in a['frames'][:13]],tags=a['frames'][2]['tags'],scene=a['scenes'][2])
            if side==(-1 if w==360 else 1) and c in ('S','S1','QC','QMC'):
                for label,data in [('before',b),('after',a)]:
                    start=13 if w==656 else 0
                    rows.append((c+' '+label,[(f['label'],lens.load(f['image'])) for f in data['frames'][start:start+13]]))
        lens.sheet(args.out/f'return-{w}.jpg',str(w)+' / 120 Hz',rows,.85)
        (args.out/f'{w}.json').write_text(json.dumps(report,indent=1)+'\n')
        print(w,report[str((18,'QMC',1))],flush=True)
        assert all(x['overlaps'][1]==0 for x in report.values())

if __name__=='__main__':
    main()

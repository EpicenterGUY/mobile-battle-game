"""Supplement the forced knock cases with a real incoming hit and a lethal interruption."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tests'))
from browser_b313_glacier import inject, lens

inject("if(cast.endsWith('K')&&i===6)a.knock=.2;", """
 if(i===(cast==='QL'?56:6)){
  a.protect=0;
  const prev=a.hp;
  hit(b,a,cast==='QL'?9999:20,-130*side,-50,{x:b.x,y:b.y-28});
  out.impact=[prev,a.hp,a.knock];
 }""")
ticks=[5,6,7,16,17,18,30,55,56,57,90,150]
cases=[(37,c,ticks,215) for c in ('SK','QK','QL')]
def capture(path):
    return lens.run(path,360,True,None,cases)
old=capture(Path(sys.argv[1]))
current=capture(lens.ROOT)
result={}
rows=[]
for key,a in current.items():
    _,c,d=key
    b=old[key]
    assert all(a[k]==b[k] for k in ('impact','track','states','scenes','sites','ok'))
    before,after,knock=a['impact']
    assert before>after and (after<=0 if c=='QL' else knock>0 and after>0)
    n=len(a['track'])//2
    hits=[i for i in range(1,n) if a['track'][i][0]<a['track'][i-1][0]]
    assert hits=={'SK':[17],'QK':[30,90,150],'QL':[30]}[c],(c,hits)
    result[f'{c}-{d}']=dict(impact=a['impact'],hits=hits,ticks=2*n)
    if d==1:
        wanted={'SK':[5,6,7,16,17,18],'QK':[5,6,7,30,90,150],'QL':[30,55,56,57,90,150]}[c]
        rows.append((c,[(f['label'],lens.load(f['image'])) for t,f in zip(ticks,a['frames']) if t in wanted]))
out=Path(sys.argv[2])
(out/'impact.json').write_text(json.dumps(result,indent=1)+'\n')
lens.sheet(out/'impact.jpg','Glacier / incoming hits / 120 Hz',rows,1)

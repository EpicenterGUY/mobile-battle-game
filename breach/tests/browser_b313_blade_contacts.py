"""Measure the drawn blade and fan against the actual cast frame, in world px."""
import argparse
import json
import math
from pathlib import Path
from browser_b313_blades import lens, CASES

# Independently project the actual vertices sent to poly(), before rasterization.
START = """
 const originalPoly=poly,originalMap=drawMap;
 let inverse,tip;
 drawMap=(...args)=>{inverse=ctx.getTransform().inverse();return originalMap(...args);};
 poly=(points,...args)=>{
   const reaper=id===18&&points.length===8&&points[0][0]===36&&points[3][0]===57;
   const fan=id===63&&points.length===20&&points[0][0]===5&&points[10][0]===35;
   if(inverse&&(reaper||fan)){
    const [x,y]=points[reaper?3:10];
    tip=inverse.transformPoint(ctx.getTransform().transformPoint({x,y}));
   }
   return originalPoly(points,...args);
 };
"""
RECORD = """
 const viewer=view==='ally'?a:b;
 tip=null;paint(cx,cy,viewer);
 const f=fx.find(f=>f.owner===a.id&&f.b313Edge);
 const atHit=i===0&&'SE'.includes(cast[0]);
 const relative=(x,y)=>[side*(x-a.x),y-a.y+28].map(n=>+n.toFixed(3));
 const origin=f&&relative(f.x+side*f.b313Edge[0],f.y+f.b313Edge[1]);
 (out.samples??=[]).push({i,view,hp:b.hp,x:b.x-a.x,y:b.y-a.y,tip:tip&&relative(tip.x,tip.y),
  origin:atHit?origin:undefined,r:atHit&&f?f.r:undefined,angle:atHit&&f?f.angle:undefined});
 continue;
"""
probe=lens.PROBE.replace("const setup=eval(prepare)",START+"const setup=eval(prepare)")
probe=probe.replace("}finally{P.arc=arc;", "}finally{poly=originalPoly;drawMap=originalMap;P.arc=arc;")
probe=probe.replace("const viewer=view==='ally'?a:b,total=",RECORD+"const unused=view==='ally'?a:b,total=")
lens.PROBE=probe


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--width',type=int,choices=[1280,360,656])
    args=ap.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    for w in ([args.width] if args.width else [1280,360,656]):
        result={}
        cases=[]
        for h,c,t,d in CASES:
            hits=([18] if c=='B' else ([21,62,103] if h==18 else [26,71]) if c=='Q' else [0])
            times=sorted(set(t+[i+x for i in hits for x in (-1,0,1) if i+x>=0]))
            cases.append((h,c,times,d))
        for (h,c,side),v in lens.run(lens.ROOT,w,w!=1280,None,cases).items():
            for view in ['ally','enemy']:
                a=[s for s in v['samples'] if s['view']==view]
                key=f"{v['slug']}-{c}-{side}-{view}"
                hp=2000
                hit=[]
                for s in a:
                    if s['hp']<hp:
                        hit.append(s['i'])
                        assert s.get('tip'),(key,s)
                    hp=s['hp']
                s=a[0]
                if c in ('B','Q'):
                    assert hit==([18] if c=='B' else [21,62,103] if h==18 else [26,71]),(key,hit)
                else:
                    assert hit==[0] and s.get('origin') and math.dist(s['tip'],s['origin'])<.01,(key,s)
                    assert 0<s['tip'][0]<s['r'] and math.cos(s['angle'])*side>.99,(key,s)
                result[key]=dict(hits=hit,contact=[s for s in a if s['i'] in hit],
                    path=[[s['i'],s.get('tip')] for s in a])
        (args.out/f'contact-{w}.json').write_text(json.dumps(result,ensure_ascii=False)+'\n')
        print(w,len(result),'contact timelines',flush=True)


if __name__=='__main__':
    main()

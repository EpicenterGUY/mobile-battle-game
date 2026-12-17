"""Measure per-branch RGB change near Caliber's sealed Q contact, not a body mask."""
import argparse
import json
from pathlib import Path
from caliber_frames import lens, probe

js=probe().replace("let t=0,pose,boxes=[];", """let t=0,pose,boxes=[];
 const real=b316CaliberFX;out.vent=[];
 b316CaliberFX=function(f){
  if(f.style!=='b255Vent')return real(f);
  const m=ctx.getTransform(),p=m.transformPoint({x:f.x,y:f.y}),r=Math.round(22*Math.hypot(m.a,m.b));
  const read=()=>ctx.getImageData(Math.round(p.x)-r,Math.round(p.y)-r,2*r,2*r).data;
  const old=read(),result=real(f),after=read();
  let n=0;
  for(let i=0;i<old.length;i+=4)for(let j=0;j<3;j++)n+=Math.abs(old[i+j]-after[i+j]);
  out.vent.push([t,f.r,n]);return result;
 }
""").replace("hit=damage;b437qaFlash", "b316CaliberFX=real;hit=damage;b437qaFlash")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    d={}
    with lens.sync_playwright() as pw,pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        for tag,path in [('before',args.reference),('after',Path(__file__).resolve().parents[3])]:
            with lens.serve(path.resolve()) as url:
                page=browser.new_page(viewport=dict(width=1280,height=800),device_scale_factor=1)
                page.add_init_script(lens.FREEZE_LOOP);page.goto(url);lens.select_hero(page,34)
                page.evaluate(lens.OBSERVE);page.evaluate('window.qaManualFrames=true;Math.random=()=>.37')
                x=page.evaluate(js,dict(prepare=lens.PREPARE,cast='QC',side=1,ticks=list(range(43)),dist=210,low=False,movie=True))
                d[tag]=x['vent'];page.close()
    assert len(d['before'])>=50 and [v[:2] for v in d['before']]==[v[:2] for v in d['after']]
    for t,u in [(11,15),(15,22),(22,43)]:
        print(t,u,[sum(n for j,L,n in rows if t<=j<u) for rows in d.values()])
    args.out.write_text(json.dumps(d,indent=1))


if __name__ == '__main__':
    main()

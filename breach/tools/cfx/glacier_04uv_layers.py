"""04U-V: Glacier Q layer split over every 120 Hz tick of the real cue life (not one phase).

For each stage/count (1-3 of 3, 1-4 of 4), low and normal quality, ally and enemy colours, every
tick from creation to removal (life read from the checkout like glacier_04u_timing.py):
 - front layer paints nothing (all Q ice stays behind characters and weapons);
 - behind + front composited equals 'both' (no draw lost or doubled between passes);
 - no exception, no NaN geometry (a NaN path paints nothing; checked via a finite-coordinate hook);
 - spill: legible pixels (alpha >= 96) farther than r + 3 from the centre, per tick (reported).
Usage: glacier_04uv_layers.py CHECKOUT OUT.json
"""
import json, shutil, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
import glacier_04u_timing as timing  # noqa: E402

JS = r"""({lives,own})=>{
 const W=420,cv=document.createElement('canvas');cv.width=cv.height=W;
 const ctx=cv.getContext('2d',{willReadFrequently:true});
 const P=CanvasRenderingContext2D.prototype,bad=[];
 for(const k of ['moveTo','lineTo','arc'])if(!P['__'+k]){P['__'+k]=P[k];}
 for(const k of ['moveTo','lineTo','arc'])P[k]=function(...a){if(a.slice(0,2).some(v=>!Number.isFinite(v)))bad.push(k);return P['__'+k].apply(this,a)};
 const paint=(f,layer,low,enemy)=>{
  ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,W,W);ctx.translate(W/2,W/2);
  ctx.globalAlpha=own?1:Math.pow(Math.max(0,f.life/f.max),.47);
  drawB285Effect(ctx,{...f,team:+enemy},0,low,layer);
  return ctx.getImageData(0,0,W,W).data;
 };
 const out=[];
 for(const [stage,count] of [[1,3],[2,3],[3,3],[1,4],[2,4],[3,4],[4,4]]){
  const r=[0,160,115,75,75][stage],max=lives[stage+'/'+count],n=Math.ceil(max*120-1e-6);
  for(const low of [false,true])for(const enemy of [false,true]){
   let frontInk=0,mismatch=0,spillMax=0,spillTicks=0,errors=[];
   for(let k=0;k<n;k++){
    const f={x:0,y:0,r,style:'b258Ult',life:max-k/120,max,angle:0,art:{stage,count,locks:[]}};
    try{
     const both=paint(f,'both',low,enemy).slice();
     const front=paint(f,'front',low,enemy).slice();
     for(let i=3;i<front.length;i+=4)if(front[i])frontInk++;
     // composite: behind, then front on top (same canvas, no clear between passes)
     ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,W,W);ctx.translate(W/2,W/2);
     for(const layer of ['behind','front']){ctx.save();ctx.globalAlpha=own?1:Math.pow(f.life/f.max,.47);drawB285Effect(ctx,{...f,team:+enemy},0,low,layer);ctx.restore();}
     const comp=ctx.getImageData(0,0,W,W).data;
     let diff=0;for(let i=0;i<comp.length;i++)if(Math.abs(comp[i]-both[i])>1)diff++;
     if(diff)mismatch++;
     let spill=0;for(let y=0;y<W;y++)for(let x=0;x<W;x++){const a=both[(y*W+x)*4+3];if(a>=96&&Math.hypot(x+.5-W/2,y+.5-W/2)>r+3)spill++;}
     if(spill){spillTicks++;spillMax=Math.max(spillMax,spill);}
    }catch(e){errors.push(k+':'+e.message);}
   }
   out.push({stage,count,low,enemy,ticks:n,frontInk,mismatchTicks:mismatch,spillTicks,spillMax,nan:bad.length,errors});
   bad.length=0;
  }
 }
 return out;
}"""


def main():
    root, out = Path(sys.argv[1]), Path(sys.argv[2])
    lives, own, chip = timing.lives(root)
    with sync_playwright() as pw, pw.chromium.launch(executable_path=shutil.which('chromium') or '/usr/bin/chromium') as b:
        pg = b.new_page()
        pg.add_script_tag(path=str(root/'breach'/'b285-fx.js'))
        rows = pg.evaluate(JS, dict(lives=lives, own=own))
    ok = all(r['frontInk'] == 0 and r['mismatchTicks'] == 0 and r['nan'] == 0 and not r['errors'] for r in rows)
    out.write_text(json.dumps(dict(ok=ok, lives=lives, rows=rows), indent=1)+'\n')
    for r in rows:
        print(r['stage'], r['count'], 'low' if r['low'] else 'full', 'enemy' if r['enemy'] else 'ally', 'ticks', r['ticks'],
              'front', r['frontInk'], 'mismatch', r['mismatchTicks'], 'nan', r['nan'], 'spill ticks/max', r['spillTicks'], r['spillMax'], r['errors'][:1])
    print('LAYERS', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()

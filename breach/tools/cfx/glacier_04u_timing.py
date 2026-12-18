"""Glacier Q per-hit timing: isolated behind layer, each 120 Hz tick of the real cue life.

Renders drawB285Effect('b258Ult', layer='behind') on a 380 px transparent canvas with the
same outer fade the game applies (b1832Fade 'ult', (life/max)^.47). Cue lives are read from
the checkout's index.html (B322_ICE_LIFE when present, else the fixed b73Cue life).

Per tick: form = pixels with alpha >= 160 (solid ice silhouette, the faint floor excluded),
bright = 04T metric (G*A > 40000 and B > 210), top = height of the highest solid pixel above
the foot, outer = legible pixels (alpha >= 96) outside the NEXT pulse radius (115 after 1,
75 after 2; 75 after 3 only before the transcend seal), the band that could read as live. cy = alpha-weighted centroid Y relative to the pulse centre. reach = how far (world px, 1 canvas px = 1 world px)
the farthest legible pixel lies outside the NEXT radius, measured from the pulse centre (0 when none); side =
how far (world px) the farthest legible pixel of the outer band lies beyond the next radius horizontally. read = pixels with alpha >= 96 (a facet still legible over the map). Phases per column:
 rise = first tick >= 90% of peak, hold = ticks >= 80% of peak, decay = ticks from the
 end of hold until form < 15% of peak, visible = ticks with form >= 5% of peak.
Usage: glacier_04u_timing.py CHECKOUT OUT.json [--label NAME]
"""
import argparse, json, re, shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

JS = r"""({lives,stages,low,enemy,own,chip})=>{
 const cv=document.createElement('canvas');cv.width=cv.height=380;
 const ctx=cv.getContext('2d',{willReadFrequently:true});
 const out={};
 for(const [stage,count] of stages){
  const r=[0,160,115,75,75][stage],next=[0,115,75,count>3?75:0,0][stage],max=lives[stage+'/'+count],n=Math.round(max*120);
  const rows=[];
  for(let k=0;k<=n;k++){
   const life=Math.max(0,max-k/120);
   if(life<=0)break;
   ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,380,380);ctx.translate(190,250);
   ctx.globalAlpha=own?1:Math.pow(Math.max(0,Math.min(1,life/max)),.47);
   drawB285Effect(ctx,{x:0,y:0,r,style:'b258Ult',life,max,angle:0,team:+enemy,art:{stage,count,locks:[]}},0,low,'behind');
   const p=ctx.getImageData(0,0,380,380).data;
   let form=0,bright=0,top=999,outer=0,sum=0,read=0,my=0,reach=0,side=0;
   for(let y=0;y<380;y++)for(let x=0;x<380;x++){
    const i=(y*380+x)*4,a=p[i+3];sum+=a;my+=a*y;if(a>=96){read++;if(next&&Math.abs(x-190)>next){outer++;side=Math.max(side,Math.abs(x+.5-190)-next);}const dd=Math.hypot(x+.5-190,y+.5-250);if(next&&dd>next)reach=Math.max(reach,dd-next);}
    if(p[i+1]*a>40000&&p[i+2]>210)bright++;
    if(a>=160){form++;if(y<top)top=y;}
   }
   const foot=Math.min(32,r*.34);
   rows.push([k,form,bright,top===999?0:Math.round(250+foot-top),outer,Math.round(sum/255),read,sum?+(my/sum-250).toFixed(2):0,+reach.toFixed(1),+side.toFixed(1)]);
  }
  out[stage+'/'+count]={max,ticks:rows.length,rows};
 }
 // Third-hit slivers: a 25 px ring cue, generic 'combat' fade (life/max)^.58.
 const rows=[],n=Math.round(chip*120);
 for(let k=0;k<n;k++){
  const life=chip-k/120;
  ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,380,380);ctx.translate(190,190);
  ctx.globalAlpha=Math.pow(life/chip,.58);
  drawB285Effect(ctx,{x:0,y:0,r:25,style:'b258Fracture',life,max:chip,team:+enemy,art:{}},0,low);
  const p=ctx.getImageData(0,0,380,380).data;let sum=0,lowY=0;
  for(let i=3;i<p.length;i+=4){sum+=p[i];if(p[i]>40)lowY=Math.max(lowY,(i>>2)/380|0);}
  rows.push([k,0,0,lowY-190,0,Math.round(sum/255)]);
 }
 out.chip={max:chip,ticks:rows.length,rows};
 return out;
}"""


def lives(root):
    """Cue lives, whether the caller fades the Q pulse, and the third-hit sliver life."""
    src = (root/'breach/index.html').read_text()+(root/'breach/b285-fx.js').read_text()
    own = "f.style==='b258Ult'?1:" in src
    table = re.search(r"const B322_ICE_LIFE=\{([^}]*)\},B322_ICE_CHIP=([0-9.]+)", src)
    if table:
        return {k: float(v) for k, v in re.findall(r"'(\d/\d)':([0-9.]+)", table.group(1))}, own, float(table.group(2))
    life = float(re.search(r"b73Cue\(a,'b258Ult',f\.x,f\.y,f\.r,0,([0-9.]+)", src).group(1))
    return {k: life for k in ('1/3', '2/3', '3/3', '1/4', '2/4', '3/4', '4/4')}, own, .32


def phases(rows, col):
    """col 5 = alpha mass, col 1 = solid form, col 6 = legible. Ticks at 120 Hz from the pulse."""
    v = [r[col] for r in rows]
    peak = max(v) or 1
    hold = [i for i, x in enumerate(v) if x >= .7*peak]
    end = max(hold)
    fall = next((i for i, x in enumerate(v) if i > end and x < .1*peak), len(v))
    vis = [i for i, x in enumerate(v) if x >= .05*peak]
    half = [i for i, x in enumerate(v) if x >= .5*peak]
    return dict(peak=peak, peakTick=v.index(peak), rise=next(i for i, x in enumerate(v) if x >= .9*peak),
                hold=len(hold), holdEnd=end, half=len(half), decay=fall-end, visible=len(vis), lastVisible=max(vis))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('root', type=Path)
    ap.add_argument('out', type=Path)
    ap.add_argument('--label', default='')
    args = ap.parse_args()
    lv, own, chip = lives(args.root)
    stages = [(1, 3), (2, 3), (3, 3), (3, 4), (4, 4)]
    res = {'label': args.label, 'lives': lv, 'ownEnvelope': own, 'chip': chip, 'cases': {}}
    with sync_playwright() as pw, pw.chromium.launch(executable_path=shutil.which('chromium') or '/usr/bin/chromium') as browser:
        pg = browser.new_page()
        pg.add_script_tag(path=str(args.root/'breach'/'b285-fx.js'))
        for low in (0, 1):
            for enemy in (0, 1):
                data = pg.evaluate(JS, dict(lives=lv, stages=stages, low=bool(low), enemy=bool(enemy), own=own, chip=chip))
                c = data.pop('chip')
                res['cases'][f"{'low' if low else 'full'}-{'enemy' if enemy else 'ally'}-chip"] = dict(max=c['max'], life=c['ticks'], mass=phases(c['rows'], 5), rows=c['rows'])
                for key, v in data.items():
                    name = f"{'low' if low else 'full'}-{'enemy' if enemy else 'ally'}-{key}"
                    rows = v['rows']
                    res['cases'][name] = dict(max=v['max'], life=len(rows), mass=phases(rows, 5), form=phases(rows, 1), read=phases(rows, 6),
                                              brightPeak=max(r[2] for r in rows), topPeak=max(r[3] for r in rows),
                                              outer=[r[4] for r in rows], rows=rows)
    args.out.write_text(json.dumps(res, separators=(',', ':')))
    for name, v in res['cases'].items():
        if '-ally-' in name:
            m = v['mass']
            print(name, 'life', v['life'], 'mass: half', m['half'], 'visible', m['visible'], 'peak', m['peak'],
                  *(('read: hold', v['read']['hold'], 'half', v['read']['half'], 'decay', v['read']['decay'], 'visible', v['read']['visible'],
                     'form: hold', v['form']['hold'], 'bright', v['brightPeak'], 'top', v['topPeak']) if 'form' in v else ()))


if __name__ == '__main__':
    main()

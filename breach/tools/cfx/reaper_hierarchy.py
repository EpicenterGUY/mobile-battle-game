"""Isolate Reaper's decorative pixels and semantic arcs on a level platform."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'tests'))
from browser_b313_reaper import lens

# Deliberately omit the actor. This probes the draw routine with fixed geometry,
# while reaper_frames and reaper_interrupt cover live weapon and cast positions.
PROBE = """() => {
 const saved=platforms,arc=arcLine,stamp=ctx.strokeText,out={};
 const x=320,y=220;
 platforms=[{x:0,w:640,y:y+28}];
 ctx.save();
 try{
  for(const [kind,r] of [['basic',125],['hook',145],['execute',140]]){
   for(const side of [-1,1])for(const pitch of [0,.38])for(const enemy of [false,true]){
    const angle=side===1?pitch:Math.PI-pitch;
    const f={x,y,hero:18,r,angle,team:enemy?1-me.team:me.team,owner:-999,
     art:{kind,landed:true,wide:false,step:0,souls:3}};
    const cuts=[];
    for(const q of [0,.19,.36]){
     const arcs=[];
     arcLine=(x,y,r,a,b,ink,w)=>arcs.push([r,a,b,ink,w,ctx.getLineDash(),ctx.globalAlpha]);
     ctx.setTransform(1,0,0,1,0,0);
     ctx.clearRect(0,0,640,440);
     ctx.save();ctx.translate(x,y);b312dAim(f);b313ReapBlade(f,q,false);ctx.restore();
     const pixels=ctx.getImageData(0,0,640,440).data;
     let below=0,above=0;
     for(let i=3;i<pixels.length;i+=4){
      const h=Math.floor(i/2560)-y;
      if(h>=56)below+=pixels[i];
      if(h<=28)above+=pixels[i];
     }
     cuts.push({q,arcs,below,above});
    }
    out[[kind,side,pitch,enemy].join('/')]=cuts;
   }
  }
  // Read the real on-canvas font and stroke, not the initial effect's size.
  const labels=[];
  const victim=actors.find(a=>a.team!==me.team);
  ctx.strokeText=function(t,x,y){labels.push([t,this.font,this.measureText(t).width+this.lineWidth]);};
  for(const crit of [false,'crit']){
   const label=damageLabel(me,victim,44,44,crit);
   drawDamageLabel(label,[],null);
  }
  return {out,labels,scale};
 }finally{ctx.restore();platforms=saved;arcLine=arc;ctx.strokeText=stamp;}
}"""


def run(root):
    with lens.sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser, lens.serve(root.resolve()) as url:
        page=browser.new_page(viewport={'width':915,'height':412},is_mobile=True,has_touch=True,device_scale_factor=2.625)
        page.add_init_script(lens.FREEZE_LOOP)
        page.goto(url)
        lens.select_hero(page,18)
        return page.evaluate(PROBE)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    before,after=run(args.reference),run(lens.ROOT)
    args.out.write_text(json.dumps(dict(before=before,after=after),indent=1))
    assert len(after['out'])==24 and len(after['labels'])==2
    assert before['scale']==after['scale']
    for a,b in zip(before['labels'],after['labels']):
        assert a[0]==b[0] and b[2]<=a[2]
    for key,cuts in after['out'].items():
        for a,b in zip(before['out'][key],cuts):
            assert a['arcs']==b['arcs'] and len(b['arcs'])==2,key
            assert bool(b['arcs'][0][5])==key.endswith('true')
            assert b['below']<=a['below'],(key,a,b)
        assert any(c['above']>0 for c in cuts)
    for row in [before,after]:
        print(row['labels'],sum(c['below'] for cuts in row['out'].values() for c in cuts))


if __name__=='__main__':
    main()

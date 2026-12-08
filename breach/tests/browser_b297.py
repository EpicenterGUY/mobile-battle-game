"""Compare B297 team cues and B296 with the real renderer and service worker."""

import argparse
from base64 import b64decode
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_b296 import MODULE, assert_equivalent, collect, upgrade
from browser_quality import serve
from browser_regression import ROOT

CUE_SAMPLES = """() => {
 const frame=document.createElement('canvas');
 frame.width=360;frame.height=240;
 ctx=frame.getContext('2d');camX=camY=0;scale=1;elapsed=30;
 const viewer=make(0,0,150,true);
 me=viewer;actors=[];renderVision=null;
 const samples=[];
 const capture=(name, visible, draw)=>{
  ctx.reset();
  ctx.globalAlpha=.65;
  ctx.setLineDash([2,3]);
  draw();
  if(Math.abs(ctx.globalAlpha-.65)>.001||ctx.getLineDash().join()!=='2,3'||
     !ctx.getTransform().isIdentity)throw Error('Canvas state leaked: '+name);
  const pixels=ctx.getImageData(0,0,360,240).data;
  let painted=0;
  for(let i=3;i<pixels.length;i+=4)if(pixels[i])painted++;
  if((painted>0)!==visible)throw Error('visibility: '+name);
  samples.push({name,painted,png:frame.toDataURL().split(',')[1]});
 };
 const center={x:170,y:115};
 for(const low of [false,true]){
  reduceMotion=low;visualDensity=low?2:0;
  for(const team of [0,1]){
   const suffix=team+'-'+Number(low);
   const fx={...center,team,r:76,life:.6,max:1,x2:270,y2:145};
   capture('follow-cue-'+suffix,true,()=>b1832Scope('trail',()=>b270TeamCue(fx)));
   capture('beam-edge-'+suffix,true,()=>b1832Scope('trail',()=>b270BeamEdge(fx)));
   for(const support of [false,true])for(const progress of [0,.64]){
    capture('boundary-'+suffix+'-'+Number(support)+'-'+progress,true,()=>{
     ctx.save();ctx.translate(center.x,center.y);
     b1832Scope('field',()=>fieldBoundary(fx.r,team!==viewer.team,support,progress));
     ctx.restore();
    });
   }
   const owner=make(0,team,center.x);
   heroFields=[{...center,r:76,owner,type:'wire',t:.6,total:1,next:.2}];
   mode='practice';
   capture('live-field-'+suffix,true,()=>b1832Scope('field',drawHeroFields));
  }
 }
 mode='ascension';
 capture('enemy-field-outside-vision',false,()=>b1832Scope('field',drawHeroFields));
 capture('expired-follow-cue',false,()=>b270TeamCue({...center,team:1,r:76,life:.17,max:1}));
 capture('small-follow-cue',false,()=>b270TeamCue({...center,team:1,r:23,life:.6,max:1}));
 capture('missing-team',false,()=>b270TeamCue({...center,r:76,life:.6,max:1}));
 capture('invalid-beam',false,()=>b270BeamEdge({...center,team:1,x2:NaN,y2:145}));
 return samples;
}"""


def collect_cues(browser, root):
    with serve(root) as url, browser.new_context(service_workers="block") as context:
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.add_init_script(FREEZE_LOOP)
        page.add_init_script("window.qaManualFrames=true")
        page.goto(url)
        samples = page.evaluate(CUE_SAMPLES)
        assert not errors, errors
        return samples


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, required=True, help="B296 checkout")
    parser.add_argument("--focused-only", action="store_true", help="compare just the changed cue painters")
    parser.add_argument("--screenshots", type=Path)
    args = parser.parse_args()
    reference = args.reference.resolve()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path="/usr/bin/chromium")
        before, current = collect_cues(browser, reference), collect_cues(browser, ROOT)
        for left, right in zip(before, current, strict=True):
            assert left == right, right["name"]
        assert len(current) == 33
        print(f"{len(current)} exact team cue/boundary samples, including visibility and Canvas state", flush=True)
        if not args.focused_only:
            assert_equivalent(collect(browser, reference), collect(browser, ROOT))
            upgrade(browser, reference,
                    previous=("B296", "breach-offline-v296-b296"),
                    target=("B297", "breach-offline-v297-b297"),
                    resources=(MODULE, "effects/team-cues.js"))
        browser.close()
    if args.screenshots:
        args.screenshots.mkdir(parents=True, exist_ok=True)
        for row in current:
            if row["painted"]:
                (args.screenshots / f"{row['name']}.png").write_bytes(b64decode(row["png"]))


if __name__ == "__main__":
    main()

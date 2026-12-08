"""Compare B297 team cues and B296 with the real renderer and service worker."""

import argparse
from base64 import b64decode
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_b296 import MODULE, assert_equivalent, collect, upgrade
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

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


PROBE = """prepare=>{
 eval(prepare)({id:'talon',dist:90});
 elapsed=20;paused=true;clearInput();
 const board=document.createElement('canvas');board.width=320;board.height=240;
 const scratch=board.getContext('2d'),saved={ctx,me,actors,heroFields,onScreen,visibleInFrame};
 const extracted=typeof teamCueArt!=='undefined';
 const original=extracted?teamCueArt.mark:b270TeamMark;
 const mark=(...args)=>extracted?teamCueArt.mark(ctx,arcLine,poly,...args):b270TeamMark(...args);
 const rows=[];let calls=[],shown=true;
 const capture=(label,draw,expected)=>{
  scratch.reset();scratch.globalAlpha=.81;scratch.translate(2,3);scratch.lineWidth=5;
  const state=()=>[scratch.globalAlpha,scratch.lineWidth,...Object.values(scratch.getTransform().toJSON()).slice(0,6)];
  const before=state();calls=[];draw();
  if(JSON.stringify(before)!==JSON.stringify(state()))throw Error('Canvas state leak: '+label);
  if(calls.length!==expected)throw Error(label+': '+JSON.stringify(calls));
  const data=scratch.getImageData(0,0,320,240).data;
  let painted=0;for(let i=3;i<data.length;i+=4)if(data[i])painted++;
  if(expected&&!painted)throw Error('empty marker '+label);
  rows.push({label,calls,painted,png:board.toDataURL()});
 };
 try{
  ctx=scratch;
  const observed=function(...args){
   calls.push(extracted?args.slice(3):args);
   return original.apply(this,args);
  };
  if(extracted)teamCueArt.mark=observed;
  else b270TeamMark=observed;
  for(const enemy of [false,true])for(const r of [2,6,9,17,35])for(const alpha of [.25,.8,1]){
   capture('direct:'+enemy+':'+r+':'+alpha,()=>mark(160,110,enemy,alpha,r),1);
  }
  for(const own of [0,1])for(const team of [0,1,undefined]){
   me={team:own};
   for(const [r,life] of [[23,1],[24,.17],[24,.18],[58,.7],[200,1]]){
    capture('cue:'+own+':'+team+':'+r+':'+life,()=>b270TeamCue({team,x:160,y:110,r,life,max:1}),
      team!==undefined&&r>=24&&life>=.18?1:0);
   }
  }
  // Real drawHeroFields path, with an isolated real lanceBurst field.
  me=saved.me;actors=[];onScreen=()=>true;visibleInFrame=()=>shown;
  for(const own of [0,1])for(const team of [0,1])for(const visible of [true,false]){
   me.team=own;shown=visible;
   const owner={hero:16,team};
   heroFields=[{owner,type:'lanceBurst',x:160,y:110,r:60,t:1,total:1,next:.5,period:1}];
   capture('field:'+own+':'+team+':'+visible,()=>drawHeroFields(),team===own||visible?1:0);
  }
 }finally{ctx=saved.ctx;me=saved.me;me.team=0;actors=saved.actors;heroFields=saved.heroFields;
 onScreen=saved.onScreen;visibleInFrame=saved.visibleInFrame;
 if(extracted)teamCueArt.mark=original;else b270TeamMark=original;}
 return rows;
}"""

def collect_marks(browser, root):
    with serve(root) as url, browser.new_context(service_workers="block") as context:
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda error:errors.append(str(error)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page,39)
        page.evaluate(OBSERVE)
        page.evaluate("window.qaManualFrames=true")
        marks=page.evaluate(PROBE,PREPARE)
        assert not errors,errors
        return marks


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
        old_marks, new_marks = collect_marks(browser, reference), collect_marks(browser, ROOT)
        assert len(old_marks) == len(new_marks) == 68
        for left, right in zip(old_marks, new_marks, strict=True):
            assert left == right, right["label"]
        print("68 exact direct, cue and field team mark samples", flush=True)
        if not args.focused_only:
            assert_equivalent(collect(browser, reference), collect(browser, ROOT))
            upgrade(browser, reference,
                    previous=("B296", "breach-offline-v296-b296"),
                    target=("B297", "breach-offline-v297-b297"),
                    resources=(MODULE, "effects/team-cues.js", "ui/release-notes.js"))
        browser.close()
    if args.screenshots:
        args.screenshots.mkdir(parents=True, exist_ok=True)
        for row in current:
            if row["painted"]:
                (args.screenshots / f"{row['name']}.png").write_bytes(b64decode(row["png"]))


if __name__ == "__main__":
    main()

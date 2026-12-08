"""Compare Glyph’s four live rune reactions across PC and two Fold viewports."""
from pathlib import Path
import argparse, json
from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_quiver_quality import save_png
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

RUN="""({prepare,side,low})=>{
 const fixture=eval(prepare),result={};
 for(const [name,seq] of Object.entries({standard:[0,0,0],weave:[0,1,0],flare:[0,0,1],seal:[1,1,0]})){
  elapsed=35;paused=true;clearInput();fixture({id:'glyph',side,dist:195,charge:3});
  const [a,b]=actors,p={x:a.x+side*90,y:a.y-28};
  clearInput();a.level=10;a.ultLock=0;a.arrivalAt=-100;
  a.angle=side===1?0:Math.PI;a.qaCastPoint=p;syncFacing(a);
  platforms=[{x:0,y:750,w:W}];reduceMotion=low;
  for(const k of seq){
   a.actionLock=a.castTime=0;a.cool[k]=0;
   if(!skill(a,k))throw Error('rune recording '+name);
   for(let i=0;i<39;i++){clearInput();tick(STEP);}
  }
  a.actionLock=a.castTime=0;
  const state=b132State(a),runes=[...state.runes],plan=b139RunePlan(runes);
  if(plan.kind!==name)throw Error('rune branch '+name);
  const targetX=p.x+side*165;
  Object.assign(b,{x:targetX,px:targetX,y:750,py:750,vx:0,vy:0,hp:2000,slow:0,knock:0,ground:true});
  shots=[];fx=[];
  const hp=b.hp;
  if(!skill(a,2))throw Error('rune Q '+name);
  const cue=fx.find(f=>f.kind==='b134'&&f.type==='ult');
  if(cue?.r!==plan.radius||cue.runeKind!==name||state.runes.length)throw Error('live cue/consumption '+name);
  const frames=[];
  for(let i=0;i<=66;i++){
   if(i){clearInput();tick(STEP);}
   if(![0,11,22,38,55,66].includes(i))continue;
   camX=p.x-vw/scale*.5;camY=p.y-vh/scale*.62;shake=0;
   if(side<0)me=b;
   try{render(1,0)}finally{me=a;}
   frames.push(cv.toDataURL());
  }
  const {x,y,r}=cue;
  result[name]={range:r,runes,hp:hp-b.hp,slow:b.slow,center:[x,y],frames};
 }
 return result;
}"""

def capture(browser,root,out):
    out.mkdir(parents=True,exist_ok=True)
    samples={}
    with serve(root) as url:
        for width,height,side,low in ((1280,800,1,False),(360,840,-1,True),(656,728,-1,True)):
            with browser.new_context(viewport={'width':width,'height':height},
                                     is_mobile=low,has_touch=low,service_workers='block') as context:
                page=context.new_page()
                errors=[]
                page.on('pageerror',lambda error:errors.append(str(error)))
                page.add_init_script(FREEZE_LOOP)
                page.goto(url,wait_until='domcontentloaded')
                select_hero(page,69)
                page.evaluate(OBSERVE)
                page.evaluate('window.qaManualFrames=true')
                rows=page.evaluate(RUN,dict(prepare=PREPARE,side=side,low=low))
                for kind,row in rows.items():
                    for index,image in enumerate(row.pop('frames')):
                        save_png(out/f'{width}-{kind}-{index}.png',image)
                samples[str(width)]=rows
                assert not errors,errors
    (out/'timeline.json').write_text(json.dumps(samples,ensure_ascii=False,indent=2)+'\n')
    return samples


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        baseline=capture(browser,args.reference,args.out/'before')
        candidate=capture(browser,ROOT,args.out/'after')
    assert baseline==candidate,'Glyph rune effects changed combat results'
    for viewport in baseline:
        for kind in baseline[viewport]:
            filename=f'{viewport}-{kind}-2.png'
            assert (args.out/'before'/filename).read_bytes() != (args.out/'after'/filename).read_bytes(),filename
    print('12 matched Glyph rune outcomes and visibly changed Canvas samples',flush=True)


if __name__=='__main__':
    main()

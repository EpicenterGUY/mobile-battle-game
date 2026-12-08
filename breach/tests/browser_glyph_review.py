"""Compare Glyph’s four live rune reactions across PC and two Fold viewports."""
from pathlib import Path
import argparse, json
from math import isclose
from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_quiver_quality import save_png
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

RUN="""({prepare,side,low,candidate})=>{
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
  const frames=[],warning=[];
  const paint=()=>{
   camX=p.x-vw/scale*.5;camY=p.y-vh/scale*.62;shake=0;
   if(side<0)me=b;
   try{render(1,0)}finally{me=a;}
   return cv.toDataURL();
  };
  if(candidate){
   const warn=fx.find(f=>f.kind==='b134'&&f.type==='glyphWarn');
   if(warn?.r!==plan.radius||warn.runeKind!==name||b.hp!==hp)throw Error('warning without premature damage '+name);
   const origin=a.x;
   warning.push(paint());
   a.x=a.px=origin-side*40;
   for(let i=1;i<=28;i++){
    clearInput();tick(STEP);
    if(i===17)warning.push(paint());
   }
   if(b.hp!==hp||!state.seal)throw Error('warning ended before due '+name);
   a.x=a.px=origin;
   clearInput();tick(STEP);
  }
  const cue=fx.find(f=>f.kind==='b134'&&f.type==='ult');
  if(cue?.r!==plan.radius||cue.runeKind!==name||state.runes.length||cue.x!==p.x||cue.y!==p.y)
   throw Error('fixed cue/consumption '+name);
  for(let i=0;i<=66;i++){
   if(i){clearInput();tick(STEP);}
   if([0,11,22,38,55,66].includes(i))frames.push(paint());
  }
  const {x,y,r}=cue;
  result[name]={range:r,runes,hp:hp-b.hp,slow:b.slow,step:STEP,center:[x,y],frames,warning};
 }
 return result;
}"""


CONTROL="""prepare=>{
 const setup=(runes=[])=>{
  elapsed=35;paused=true;clearInput();
  eval(prepare)({id:'glyph',dist:110});
  const [a,b]=actors;
  a.level=10;a.ultLock=0;a.arrivalAt=-100;a.angle=0;syncFacing(a);
  a.qaCastPoint={x:b.x,y:b.y-28};platforms=[{x:0,y:750,w:W}];
  Object.assign(b132State(a),{runes:[...runes],n:runes.length});
  return [a,b];
 };
 const wait=()=>{for(let n=0;n<38;n++){clearInput();tick(STEP);}};
 for(const scenario of ['exit','knock','death','respawn','hit','transcend']){
  const [a,b]=setup(['열','결','열']),hp=b.hp;
  a.transcend=scenario==='transcend';
  if(!skill(a,2)||b.hp!==hp)throw Error('Q windup '+scenario);
  if(scenario==='exit')b.x=b.px+=280;
  if(scenario==='knock')a.knock=.1;
  if(scenario==='death')defeatActor(a,b);
  if(scenario==='respawn')resetIdentity(a);
  wait();
  const damaged=b.hp<hp;
  if(damaged!==['hit','transcend'].includes(scenario)||a.b132?.seal)throw Error('Q result '+scenario);
 }
 let [a,b]=setup();
 if(!skill(a,0))throw Error('heat cast');
 const shot=shots.find(s=>s.bGlyphHeat),heat=fx.find(f=>f.type==='glyphHeat');
 if(!shot||heat?.x!==shot.launchX||heat.y!==shot.launchY)throw Error('heat muzzle');
 [a,b]=setup(['열']);
 a.mutations[1]=2;
 if(!skill(a,1)||!fx.some(f=>f.type==='glyphBind'&&f.r===100)||b.slow<2.5)throw Error('alternate bind');
 [a,b]=setup(['열','결','열']);
 if(!mobility(a,1)||b132State(a).runes.join('')!=='열결결')throw Error('last rune flips');
 [a,b]=setup(['열','열']);
 if(!b132Bot(a,b,110)||b132State(a).runes.join('')!=='열열결'||a.ult!==100)throw Error('AI finishes the sequence');
 return true;
}"""


def capture(browser,root,out,candidate):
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
                rows=page.evaluate(RUN,dict(prepare=PREPARE,side=side,low=low,candidate=candidate))
                for kind,row in rows.items():
                    for index,image in enumerate(row.pop('warning')):
                        save_png(out/f'{width}-{kind}-warning-{index}.png',image)
                    for index,image in enumerate(row.pop('frames')):
                        save_png(out/f'{width}-{kind}-{index}.png',image)
                if candidate and not low:
                    assert page.evaluate(CONTROL,PREPARE)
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
        baseline=capture(browser,args.reference,args.out/'before',False)
        candidate=capture(browser,ROOT,args.out/'after',True)
    assert baseline.keys()==candidate.keys()
    for viewport in baseline:
        assert baseline[viewport].keys()==candidate[viewport].keys()
        for kind in baseline[viewport]:
            old,new=baseline[viewport][kind],candidate[viewport][kind]
            # B301 hits outside the step. B302 hits in the caster’s update,
            # so the target’s update has already elapsed one slow tick.
            assert isclose(new['slow'],max(0,old['slow']-old['step']),abs_tol=1e-9),(viewport,kind,old,new)
            assert {k:v for k,v in old.items() if k!='slow'}=={k:v for k,v in new.items() if k!='slow'},(viewport,kind,old,new)
            filename=f'{viewport}-{kind}-2.png'
            assert (args.out/'before'/filename).read_bytes() != (args.out/'after'/filename).read_bytes(),filename
    print('12 matched Glyph rune outcomes and visibly changed Canvas samples',flush=True)


if __name__=='__main__':
    main()

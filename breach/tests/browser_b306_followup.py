"""Current Switchback protocol and Cairn phase review, plus targeted second passes."""
import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b286 import capture_ult, colossus, cue, motion_sheet, ready, target_mouse, trigon
from browser_b291 import cairn
from browser_b293 import FREEZE_LOOP
from browser_b299 import VIEWPORTS, paired_frames
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, prepare, select_hero


PHASES = """({prepare,current,low})=>{
 const check=(ok,message)=>{if(!ok)throw Error(message);};
 elapsed=30;paused=true;clearInput();eval(prepare)({id:'cairn',dist:105,charge:2,transcend:true});
 platforms=[{x:0,y:750,w:W}];reduceMotion=low;
 const [a,b]=actors,site={x:a.x+120,y:a.y-28,until:elapsed+5};
 a.stake=site;a.arrivalAt=-100;a.ultLock=0;a.level=10;
 const outer=make(3,1,site.x+133);resetIdentity(outer);
 Object.assign(outer,{hp:1800,dummy:true,protect:0});
 actors.push(outer);
 for(const t of actors)t.locomotion=makeLocomotion(t);
 const assign=(t,x)=>Object.assign(t,{x,px:x,y:750,py:750,vy:0,vx:0,knock:0,ground:true});
 assign(b,site.x+8);assign(outer,site.x+133);
 const original=drawB291Effect,warnings=[],images=[],hp=[];
 drawB291Effect=(context,f,team,compact)=>{
  if(f.style==='b291StakeWarning')warnings.push([f.r,f.art.inner,f.art.stage??null]);
  return original(context,f,team,compact);
 };
 // B309 stage 5: the Cairn Q warning is drawn by b309CairnWarn (floor pre-crack); same one-warning-per-phase contract.
 const cairnWarn=typeof b309CairnWarn==='function'?b309CairnWarn:null;
 if(cairnWarn)b309CairnWarn=(f,progress)=>{warnings.push([f.r,f.inner||0,f.b306FaultStage??null]);return cairnWarn(f,progress);};
 try{
  check(skill(a,2)&&!a.stake,'real Cairn Q consumed the placed anchor');
  const start=elapsed;
  for(const t of [.09,.37,.90,1.22]){
   while(elapsed<start+t){
    assign(b,site.x+8);assign(outer,site.x+133);
    clearInput();tick(STEP);
   }
   camX=site.x-vw/scale*.50;camY=a.y-vh/scale*.72;shake=0;
   render(1,0);images.push(cv.toDataURL());hp.push([b.hp,outer.hp]);
  }
  check(hp[1][0]<hp[0][0]&&hp[2][0]===hp[1][0]&&hp[2][1]<hp[1][1]&&hp[3][0]<hp[2][0],
       'the center is safe in phase two and exposed in phase three');
  if(current)check(JSON.stringify(warnings)==='[[100,0,1],[180,75,2],[180,0,3]]','one active warning '+JSON.stringify(warnings));
  return {images,hp};
 }finally{drawB291Effect=original;if(cairnWarn)b309CairnWarn=cairnWarn;}
}"""


def switchback_protocol(page):
    prepare(page, 'switchback', dist=165, charge=3, transcend=True)
    target_mouse(page)
    page.keyboard.press('KeyQ')
    cue(page, 'b289Protocol')
    ready(page)
    page.keyboard.press('KeyE')
    cue(page, 'b289Intercept')
    assert page.evaluate("b289Protocol(me)?.used[0] && actors[1].hp<2000")
    ready(page)
    page.keyboard.press('ShiftLeft')
    cue(page, 'b289Morph')
    page.wait_for_function("me.b46Burst&&!b289MorphTime(me)")
    target_mouse(page)
    page.keyboard.press('KeyE')
    cue(page, 'b289Sweep')
    assert page.evaluate("b289Protocol(me)?.used.every(Boolean)")


def fault_frames(browser, root, layout, current):
    width, height = layout
    with serve(root) as url, browser.new_context(
        viewport={'width': width, 'height': height}, is_mobile=width != 1280,
        has_touch=width != 1280, service_workers='block'
    ) as context:
        page = context.new_page()
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page, 53)
        page.evaluate(OBSERVE)
        page.evaluate('window.qaManualFrames=true;Math.random=()=>.37')
        return page.evaluate(PHASES, dict(prepare=PREPARE, current=current, low=width != 1280))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--reference', type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as runtime, runtime.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(ROOT) as url:
            for hero, case in ((39,switchback_protocol),(40,colossus),(41,trigon)):
                with browser.new_context(viewport={'width': 1280, 'height': 800}) as context:
                    page = context.new_page()
                    page.set_default_timeout(8000)
                    page.goto(url)
                    select_hero(page, hero)
                    page.evaluate(OBSERVE)
                    case(page)
                    motion_sheet(page, hero, 'b306', args.out)
                    capture_ult(page, hero, url, 'b306', args.out)
                    print(f'Hero {hero + 1}: current mechanism, pose and ultimate Canvas', flush=True)
            with browser.new_context(viewport={'width': 1280, 'height': 800}) as context:
                page = context.new_page()
                page.set_default_timeout(8000)
                cairn(page, url, args.out)
        for layout in VIEWPORTS:
            old = fault_frames(browser, args.reference, layout, False)
            new = fault_frames(browser, ROOT, layout, True)
            assert old['hp'] == new['hp'], layout
            pairs = paired_frames(old['images'], new['images'], 'Cairn', ('B305', 'B306'))
            for i, pair in enumerate(pairs):
                pair.save(args.out / f'{layout[0]}-cairn-phase-{i}.png')
        print('Cairn: three stage warnings, safe center and equal damage at all three viewports', flush=True)


if __name__ == '__main__':
    main()

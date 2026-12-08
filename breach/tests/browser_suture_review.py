"""Compare Suture's actual healing, ward and targeting with the public build."""

import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_b299 import VIEWPORTS, paired_frames
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero


SCENES = """({prepare,low})=>{
 const fixtures=eval(prepare),result={},random=Math.random;
 const check=(ok,label)=>{if(!ok)throw Error(label);};
 const step=n=>{for(let t=0;t<n;t++){clearInput();tick(STEP);}};
 Math.random=()=>.37;
 try{
  for(const name of ['remote','blocked','local','toxin']){
   paused=true;elapsed=35;clearInput();
   fixtures({id:'suture',dist:123,charge:3});
   platforms=[{x:0,y:750,w:W}];reduceMotion=low;
   const [a,b,c]=actors;
   a.level=10;a.ultLock=0;a.arrivalAt=-100;
   c.dummy=false;c.x=c.px=a.x+(name==='local'?60:184);
   c.hp=maxHP(c)-100;
   const full=make(0,0,c.x+41);
   resetIdentity(full);
   Object.assign(full,{y:750,py:750,ground:true,protect:0});
   full.hp=maxHP(full);actors.push(full);
   for(const actor of actors)actor.locomotion=makeLocomotion(actor);
   if(name!=='local'){
    a.qaCastPoint={x:c.x,y:c.y-28};
    aim={x:1,y:0};syncFacing(a);
    check(skill(a,0)&&b77bPatient(a)===c,'Shift marks the healed patient: '+name);
    a.actionLock=a.castTime=0;
   }
   if(name==='blocked'){
    walls=[{x:a.x+80,y:640,w:14,h:110,hp:1000,max:1000,dead:0}];
    check(!b77bPatient(a),'wall breaks link');
   }
   if(name==='toxin')a.mutations[1]=2;
   fx=[];qa.cues.length=0;
   const hp=c.hp;
   check(skill(a,1)&&!a.b77bPatient,'E consumes the mark');
   const heals=qa.cues.filter(f=>f.style==='b257Heal');
   const delivered=qa.cues.some(f=>f.style==='b257Remote');
   const toxin=qa.cues.some(f=>f.style==='b257Toxin');
   const expect=name==='remote'||name==='local';
   check((c.hp>hp)===expect&&heals.length===Number(expect),'patient recovery: '+name);
   check(!expect||heals[0].x===c.x&&heals[0].y===c.y-28,'real recipient');
   check(delivered===(name==='remote')&&toxin===(name==='toxin'),'delivery outcome');
   check(full.hp===maxHP(full)&&!b.wardT,'full-health and enemy isolation');
   check((full.wardT>0)===expect,'ward-only recipient stays distinct');
   const state={hp:actors.map(t=>t.hp),ward:actors.map(t=>t.wardT),delivered,toxin,heals};
   const images=[];
   if(expect){
    for(const n of [4,7,8]){
     step(n);
     camX=a.x-vw/scale*.35;camY=a.y-vh/scale*.72;shake=0;
     render(1,0);images.push(cv.toDataURL());
    }
    check(qa.painted.has('b257Heal'),'real game painted the confirmed heal');
   }
   result[name]={state,images};
  }
 }finally{Math.random=random;}
 return result;
}"""


def scenes(browser, root, width, height):
    mobile = width != 1280
    with serve(root) as url, browser.new_context(
        viewport={'width': width, 'height': height}, is_mobile=mobile, has_touch=mobile,
        service_workers='block'
    ) as context:
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page, 36)
        page.evaluate(OBSERVE)
        page.evaluate('window.qaManualFrames=true')
        result = page.evaluate(SCENES, {'prepare': PREPARE, 'low': mobile})
        assert not errors, errors
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', type=Path, required=True)
    parser.add_argument('--screenshots', type=Path)
    parser.add_argument('--chromium', help='Use a system Chromium executable')
    args = parser.parse_args()
    if args.screenshots:
        args.screenshots.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as runtime, runtime.chromium.launch(executable_path=args.chromium) as browser:
        for width, height in VIEWPORTS:
            before = scenes(browser, args.reference, width, height)
            after = scenes(browser, ROOT, width, height)
            for name, row in after.items():
                assert row['state'] == before[name]['state'], (width, name)
                if row['images']:
                    assert row['images'] != before[name]['images'], (width, name)
                    images = paired_frames(before[name]['images'], row['images'], name,
                                           ('B304', 'Suture candidate'))
                    if args.screenshots:
                        for i, image in enumerate(images):
                            image.save(args.screenshots / f'{width}-{name}-{i}.png')
            print(f'{width}×{height}: four matched healing, ward and targeting scenarios')


if __name__ == '__main__':
    main()

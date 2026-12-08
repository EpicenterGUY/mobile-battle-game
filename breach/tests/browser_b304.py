"""B304 paired combat, protection, spread and aftershock review."""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

import browser_b300 as combat
from browser_b293 import FREEZE_LOOP
from browser_b299 import VIEWPORTS, live_input, paired_frames
from browser_quality import serve
from browser_quiver_quality import save_png
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero


ROSTER = ((33,'rampart'),(34,'caliber'),(35,'tecton'))

SCENES = """({prepare,current,low})=>{
 const fixture=eval(prepare),result={},rr=Math.random;
 const check=(ok,label)=>{if(!ok)throw Error(label);};
 const step=n=>{for(let i=0;i<n;i++){clearInput();tick(STEP);}};
 function setup(id,side=1){
  elapsed=35;paused=true;clearInput();fixture({id,dist:100,charge:3,side,transcend:true});
  const [a,b,c]=actors;
  a.level=10;a.ultLock=0;a.arrivalAt=-100;reduceMotion=low;
  for(const t of actors)t.locomotion=makeLocomotion(t);
  a.angle=side===1?0:Math.PI;syncFacing(a);
  platforms=[{x:0,y:750,w:W}];
  return [a,b,c];
 }
 function paint(a,b,hostile=false){
  camX=a.x-vw/scale*.50;camY=a.y-vh/scale*.68;shake=0;
  if(hostile)me=b;
  try{render(1,0);return cv.toDataURL();}finally{me=a;}
 }
 Math.random=()=>.37;
 try{
  {
   const [a,b,c]=setup('rampart'), before=[a.hp,c.hp];
   c.x=c.px=a.x+65;c.dummy=false;
   check(skill(a,1),'Rampart link');
   hit(b,c,25);
   const f=fx.find(f=>f.style==='b254Intercept');
   check(f&&f.x===c.x&&f.y===c.y-28,'intercept emitter');
   if(current)check(f.art.guardianX===a.x-c.x&&f.art.guardianY===a.y-c.y,'transfer direction');
   step(7);
   result.rampart={state:[before,a.hp,c.hp,a.rampartLink.budget],images:[paint(a,b),paint(a,b,true)]};
  }
  {
   const [a,b]=setup('caliber',low?-1:1);
   check(skill(a,2),'Caliber Q');
   const rounds=shots.filter(s=>s.a===a&&s.b255Kind===2),cues=fx.filter(f=>f.style==='b255Launch');
   check(rounds.length===4&&cues.length===1&&cues[0].art.count===4,'one discharge, four actual rounds');
   if(current){
    const f=cues[0],ux=Math.cos(f.angle),uy=Math.sin(f.angle);
    for(const [i,[x,y,angle]] of f.art.rays.entries()){
     const s=rounds[i];
     check(Math.hypot(f.x+ux*x-uy*y-s.launchX,f.y+uy*x+ux*y-s.launchY)<1e-6,'actual muzzle');
     check(Math.abs(Math.sin(f.angle+angle-Math.atan2(s.vy,s.vx)))<1e-7,'actual launch angle');
    }
    check(f.art.rays.length===4,'four valid rays');
   }
   result.caliber={state:rounds.map(s=>[s.x,s.y,s.vx,s.vy,s.n]),images:[paint(a,b,low)]};
   const [c]=setup('caliber');
   walls=[{x:c.x+6,y:630,w:18,h:120,hp:1000,max:1000,dead:0}];
   check(skill(c,2)&&shots.filter(s=>s.a===c).every(s=>s.b123aBlocked),'covered muzzle setup');
   check(!fx.some(f=>f.style==='b255Launch'),'covered muzzle cue');
  }
  {
   const [a,b]=setup('tecton'), hp=b.hp;
   check(skill(a,2),'Tecton Q');
   const f=heroFields.find(f=>f.type==='qaTectonEcho');
   check(f?.r===160&&b.hp<hp,'live Q and warning radius');
   const initial=b.hp,images=[paint(a,b,low)];
   step(32);
   images.push(paint(a,b,low));
   const before=b.hp;
   step(33);
   check(b.hp<before&&qa.cues.some(f=>f.style==='b256Ult'&&f.art?.stage===2&&f.r===160),'live aftershock');
   images.push(paint(a,b,low));
   result.tecton={state:[hp,initial,b.hp,f.r],images};
  }
 }finally{Math.random=rr;}
 return result;
}"""


def screenshots(browser, root, out, current):
    state={}
    with serve(root) as url:
        for width,height in VIEWPORTS:
            mobile=width!=1280
            with browser.new_context(viewport={'width':width,'height':height},
                                     is_mobile=mobile,has_touch=mobile,service_workers='block') as context:
                page=context.new_page()
                errors=[]
                page.on('pageerror',lambda error:errors.append(str(error)))
                page.add_init_script(FREEZE_LOOP)
                page.goto(url,wait_until='domcontentloaded')
                select_hero(page,33)
                page.evaluate(OBSERVE)
                page.evaluate('window.qaManualFrames=true')
                scenes=page.evaluate(SCENES,dict(prepare=PREPARE,current=current,low=mobile))
                for id,data in scenes.items():
                    for i,image in enumerate(data.pop('images')):
                        save_png(out/f'{id}-{width}-{i}.png',image)
                    state[(width,id)]=data['state']
                assert not errors,errors
    return state


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--reference',type=Path,required=True)
    cli.add_argument('--out',type=Path,required=True)
    cli.add_argument('--live-input',action='store_true')
    args=cli.parse_args()
    old,new=args.out/'before',args.out/'after'
    old.mkdir(parents=True,exist_ok=True)
    new.mkdir(parents=True,exist_ok=True)
    combat.ROSTER=ROSTER
    with sync_playwright() as pw,pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        initial=combat.combat(browser,args.reference,True,True)
        changed=combat.combat(browser,ROOT,True,True)
        assert initial.keys()==changed.keys()
        for key,data in changed.items():
            assert data['timeline']==initial[key]['timeline'],key
            before,after=initial[key]['images'],data['images']
            if before and key.split('/')[0]!='baryon':
                frames=paired_frames(before,after,key,('B303','B304'))
                frames[0].save(args.out/(key.replace('/','-')+'.gif'),save_all=True,
                               append_images=frames[1:],duration=125,loop=0)
        print(f'{len(changed)} matched combat sequences',flush=True)
        assert screenshots(browser,args.reference,old,False)==screenshots(browser,ROOT,new,True)
        print('Actual interception, four muzzle rays, occluded muzzle and delayed aftershock pass on PC and Fold',flush=True)
        assert combat.aim_rows(browser,args.reference)==combat.aim_rows(browser,ROOT)
        print('864 matched rendered hand and muzzle samples',flush=True)
        if args.live_input:
            live_input(browser,args.out,ROSTER)


if __name__=='__main__':
    main()

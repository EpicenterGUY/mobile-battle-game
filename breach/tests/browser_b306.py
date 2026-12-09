"""Caliber: actual shot, chamber, recoil, pressure and Web Audio event comparison."""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_b299 import VIEWPORTS, paired_frames
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero


PROBE = """({prepare,current,low,side})=>{
 const setup=eval(prepare),out={};
 const check=(value,label)=>{if(!value)throw Error(label);};
 const signals=[],send=tone;
 let soundKind='';
 tone=(...args)=>{signals.push([soundKind,elapsed,...args]);return send(...args);};
 const run=(seconds)=>{
  const last=elapsed+seconds;
  for(let i=0;elapsed<last&&i<200;i++){clearInput();tick(STEP);}
 };
 const position=(t,x,y)=>Object.assign(t,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0});
 function frame(a=me){
  camX=a.x-vw/scale*.43;camY=a.y-vh/scale*.70;shake=0;
  render(1,0);return cv.toDataURL();
 }
 for(const name of ['spread','sealed','vent-wall','muzzle-wall','shield','recoil','empty','twin','miss','far']){
  paused=true;elapsed=35;clearInput();signals.length=0;lastImpactSound=-1;
  setup({id:'caliber',side,dist:135,charge:name==='empty'?0:2,transcend:true});
  const [a,b,c]=actors;
  a.level=10;a.ammo=4;a.ultLock=0;reduceMotion=low;
  platforms=[{x:0,y:750,w:W}];
  for(const t of actors)t.locomotion=makeLocomotion(t);
  a.angle=side===1?0:Math.PI;aim={x:side,y:0};syncFacing(a);
  const initial=a.x;
  const q=['spread','sealed','vent-wall','muzzle-wall','shield'].includes(name);
  const locked=q&&name!=='spread';
  const images=[frame()];
  if(locked){
   check(skill(a,0),'Shift fires');
   run(.31);
   check(a.b56Window?.gunToken?.hit&&b56Ready(a,0),'Shift hit enables cycle');
   const ammo=a.ammo;
   check(skill(a,0)&&a.ammo>ammo,'real cycle returns a round');
   if(current)check(b306Chamber(a)?.until>elapsed,'cycle locks chamber');
   run(.12);images.push(frame());run(.25);
  }
  a.angle=side===1?0:Math.PI;syncFacing(a);
  position(b,a.x+side*144,750);b.hp=1800;b.knock=0;b.protect=name==='shield'?5:0;
  if(name==='miss')position(b,b.x,460);
  if(name==='far')position(b,a.x+side*455,750);
  if(name==='twin')a.mutations[1]=2;
  const branch=make(3,1,a.x+side*185);
  resetIdentity(branch);
  Object.assign(branch,{hp:1500,dummy:true,protect:q?0:5});
  position(branch,a.x+side*185,698);branch.locomotion=makeLocomotion(branch);
  actors.push(branch);
  if(name==='vent-wall')walls=[{x:a.x+side*157-(side<0?9:0),y:650,w:9,h:51,hp:1000,max:1000,dead:0}];
  if(name==='muzzle-wall')walls=[{x:a.x+side*10-(side<0?8:0),y:655,w:8,h:95,hp:1000,max:1000,dead:0}];
  qa.cues.length=0;
  const start=tenthCharge(a),hp=b.hp,branchHP=branch.hp;
  soundKind='launch';
  check(skill(a,q?2:1),'cast '+name);
  const actual=shots.filter(s=>s.a===a);
  const shotCount=actual.length;
  if(current&&q){
   check(shotCount===(locked?1:4),'actual projectile count '+name);
   check(!b306Chamber(a),'Q consumes chamber');
   if(name==='spread'){
    const cue=qa.cues.find(f=>f.style==='b255Launch'),ux=Math.cos(cue.angle),uy=Math.sin(cue.angle);
    check(cue.art.rays.every(([x,y,angle],i)=>Math.hypot(cue.x+x*ux-y*uy-actual[i].launchX,
      cue.y+x*uy+y*ux-actual[i].launchY)<1e-6&&
      Math.abs(Math.sin(cue.angle+angle-Math.atan2(actual[i].vy,actual[i].vx)))<1e-7),'actual spread rays');
   }
   if(name==='muzzle-wall')check(!qa.cues.some(f=>f.style==='b255Launch'),'blocked muzzle suppresses cue');
  }
  if(current&&!q)check(tenthCharge(a)===start-(start>0&&name!=='twin'?1:0),'pressure selection');
  run(.035);images.push(frame());soundKind='contact';
  run(.085);images.push(frame());run(name==='far'?.26:.12);images.push(frame());
  const vents=qa.cues.filter(f=>f.style==='b255Vent');
  const recoil=qa.cues.some(f=>f.style==='b255Recoil');
  if(current){
   if(name==='sealed')check(b.hp<hp&&branch.hp<branchHP&&vents.length===2,'confirmed branch damage');
   if(name==='vent-wall')check(b.hp<hp&&branch.hp===branchHP&&vents.length===2&&Math.min(...vents.map(f=>f.r))<65,
                               'vent clipped by cover');
   if(name==='shield'||name==='muzzle-wall')check(b.hp===hp&&!vents.length,'no vent without a damaging first hit');
   if(name==='recoil')check(recoil&&(a.x-initial)*side<-8&&signals.some(s=>s[0]==='contact'),
                            'confirmed recoil changes position and reports impact sound');
   if(['empty','twin','miss'].includes(name))check(!recoil,'no undeserved recoil '+name);
   if(name==='far')check(b.hp<hp&&!recoil,'late hit keeps its damage without moving Caliber');
   if(name==='muzzle-wall')check(!signals.some(s=>s[0]==='launch'),'no blocked muzzle discharge sound');
  }
  check(qa.poses.length&&qa.poses.every(p=>p.coordinates.every(Number.isFinite)),'actual finite rig '+name);
  out[name]={images,pressure:tenthCharge(a),hp:[b.hp,branch.hp],recoil,position:a.x,shotCount,
   signals:signals.slice(),vents:vents.map(f=>[f.r,f.angle])};
 }
 if(current){
  const a=me;
  b306LockChamber(a);a.lifeStart++;
  check(!b306Chamber(a),'new life invalidates a lock');
  b306LockChamber(a);elapsed+=7.1;
  check(!b306Chamber(a),'expired chamber opens');
 }
 return out;
}"""


def run(browser, root, viewport, current):
    width, height = viewport
    mobile = width != 1280
    with serve(root) as url, browser.new_context(
        viewport={'width': width, 'height': height}, is_mobile=mobile,
        has_touch=mobile, service_workers='block'
    ) as context:
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page, 34)
        page.evaluate(OBSERVE)
        page.evaluate('window.qaManualFrames=true;Math.random=()=>.37')
        result = page.evaluate(PROBE, dict(prepare=PREPARE, current=current, low=mobile,
                                          side=-1 if width == 656 else 1))
        assert not errors, errors
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--width', type=int)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as runtime, runtime.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        for layout in VIEWPORTS:
            width, _ = layout
            if args.width and width != args.width:
                continue
            before = run(browser, args.reference, layout, False)
            after = run(browser, ROOT, layout, True)
            for name, evidence in after.items():
                if name in ('spread','sealed','vent-wall','recoil','twin'):
                    pairs = paired_frames(before[name]['images'], evidence['images'], name, ('B305', 'B306'))
                    for i, pair in enumerate(pairs):
                        pair.save(args.out / f'{width}-{name}-{i}.png')
                del before[name]['images'], evidence['images']
            (args.out / f'{width}-caliber.json').write_text(json.dumps({'before': before, 'after': after})+'\n')
            print(f'{width}: {len(after)} pairs, live collision, pose, FX and tone events', flush=True)


if __name__ == '__main__':
    main()

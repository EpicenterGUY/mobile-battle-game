"""B307 branch comparisons in Chromium, with game controls and before/after frames."""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_b296 import upgrade
from browser_b299 import VIEWPORTS, live_input, paired_frames
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero


ROSTER = ((42, 'halberd'), (43, 'fulcrum'), (44, 'bloom'), (54, 'banneret'))
PROBE = """({prepare,current,low,side})=>{
 const setup=eval(prepare),out={};
 const check=(condition,message)=>{if(!condition)throw Error(message);};
 const face=(a,dir)=>{a.angle=dir===1?0:Math.PI;aim={x:dir,y:0};syncFacing(a);};
 const move=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 const ready=a=>{a.actionLock=a.castTime=a.ultLock=a.hit=a.shot=0;return a;};
 let capture=false;
 const step=(seconds)=>{for(let i=0;i<Math.ceil(seconds/STEP);i++){clearInput();tick(STEP);}};
 const frame=(a=me)=>{
  camX=a.x-vw/scale*.48;camY=a.y-vh/scale*.66;shake=0;
  render(1,0);return capture?cv.toDataURL():null;
 };
 const init=(id,dist=100,transcend=false)=>{
  elapsed=35;paused=true;clearInput();
  setup({id,side,dist,charge:2,transcend});
  visualDensity=low?2:0;reduceMotion=low;
  platforms=[{x:0,y:750,w:W}];
  for(const a of actors)a.locomotion=makeLocomotion(a);
  me.level=10;face(me,side);
  return actors;
 };
 const cue=name=>qa.cues.find(c=>c.style===name);
 const wall=(x,y=636,h=114)=>({x:x-5,y,w:10,h,hp:1000,max:1000});
 const expectPose=()=>{
  check(qa.poses.length&&qa.poses.every(p=>p.coordinates.every(Number.isFinite)), 'finite rendered rig');
 };
 for(const type of ['tip','miss','inner','push','expired','protected']){
  const [a,b]=init('halberd',108);capture=type==='tip';
  check(skill(a,0)&&a.b78Edge>elapsed,'SHIFT creates a tip opportunity');
  step(.36);ready(a);
  move(b,a.x+side*(type==='miss'?270:type==='inner'?59:158));
  b.protect=type==='protected'?5:0;
  a.mutations[1]=type==='push'?2:0;
  face(a,side);
  const before=b.hp,images=[frame()];
  check(skill(a,1),'hook executes');
  step(.11);images.push(frame());ready(a);
  if(current){
   const confirmed=type==='tip'||type==='expired';
   check(!!cue('b307HookSet')===confirmed,'outer hook damage '+type);
   check((a.b78Edge===0)===confirmed,'unconfirmed hook preserves stance '+type);
   if(type==='tip')check(b.hp<before,'extra reach confirms damage');
  }
  if(type==='expired')step(1.85);
  const start=a.x;check(mobility(a),'X');step(.12);images.push(frame());
  if(current)check(!!cue('b307HookSlip')===(type==='tip')&&
    (type==='tip'?(a.x-start)*side<-14:!a.dash),'opt-in retreat '+type);
  expectPose();
  out['halberd-'+type]={images,hp:b.hp,retreat:a.x-start};
 }
 for(const type of ['duel','brake','breach','protected','miss','late','advance','counter']){
  const [a,b]=init('fulcrum',148);capture=type==='brake'||type==='counter';
  if(type==='advance'){a.mutations[1]=2;move(b,a.x+side*270);}
  if(type==='brake'||type==='breach')a.ammo-=type==='brake'?2:1;
  let ammo=a.ammo;
  check(skill(a,1),'E changes position');
  const direction=a.vx*side;
  check(type==='advance'?direction>0:direction<0,'direction '+type);
  step(type==='late'?1.30:.28);ready(a);face(a,side);
  const images=[frame()],start=elapsed,cool=a.cool[1],hp=b.hp;
  if(type==='protected')b.protect=5;
  if(type==='miss')move(b,b.x,480);
  if(type==='breach')walls=[wall(a.x+side*85)];
  if(type==='counter'){
   check(skill(a,2),'Q keeps its own window');
   ammo=a.ammo;
   move(actors[2],a.x-side*105);
   move(a,a.x);
   fire(b,side===1?Math.PI:0,36,1450,.45,'#fff');
  }else basic(a);
  step(.37);images.push(frame());step(.14);images.push(frame());
  const confirmed=['duel','brake','advance'].includes(type);
  const recovered=cool-(elapsed-start)-a.cool[1];
  if(current){
   check(!!cue('b307ReplyHit')===confirmed,'damage-only refund '+type);
   if(type!=='counter')check(confirmed?Math.abs(recovered-2)<.04:Math.abs(recovered)<.04,'cooldown refund '+type+': '+recovered);
   if(type==='counter')check(!!cue('b291CounterHit')&&a.ammo===ammo-1,'actual counter round '+JSON.stringify([a.ammo,ammo,!!cue('b291CounterHit'),a.hp,b.hp,direction,a.x,b.x]));
   if(type==='brake')check(b.slow>0,'brake retains slow');
   if(type==='breach')check(walls[0].hp<1000&&b.hp===hp,'breach retains wall role');
  }
  expectPose();
  out['fulcrum-'+type]={images,hp:b.hp,ammo:a.ammo,recovered};
 }
 for(const type of ['relay','keep','cut','cover','life','ward']){
  const [a,b,c]=init('bloom',93,true);capture=type==='relay'||type==='cut';
  a.b71Growth=true;c.dummy=false;c.hp=maxHP(c)*.30;
  move(c,a.x+side*117);face(a,side);
  check(skill(a,0)&&a.b78Seeds.some(z=>z.b===c),'real healing plants seed');
  step(.48);ready(a);
  const extra=make(3,0,a.x+side*258);
  resetIdentity(extra);move(extra,extra.x);
  Object.assign(extra,{hp:maxHP(extra)*.4,dummy:true,protect:0,locomotion:makeLocomotion(extra)});
  actors.push(extra);
  c.dummy=true;
  move(c,a.x+side*123);
  if(type==='keep')face(a,-side);
  if(type==='cover')walls=[wall(a.x+side*69)];
  const images=[frame()];
  check(skill(a,type==='ward'?1:2),'bloom exits setup');
  const seeded=a.b78Seeds.some(z=>z.b===c),field=heroFields.find(f=>f.type==='qaBloomHeal');
  if(current){
   check(!!field?.b307Seed===['relay','cut','life'].includes(type),'focused relay '+type);
   check(seeded===['keep','cover'].includes(type),'seed retained or spent '+type);
  }
  if(type==='cut'){
   step(.15);
   move(c,a.x+side*232);
  }
  if(type==='life')c.lifeStart++;
  step(.09);images.push(frame());
  const before=extra.hp;
  step(.58);images.push(frame());
  if(current){
   check((extra.hp>before)===(type==='relay'),'far ally receives only relayed pulse '+type);
   check(!!cue('b307BloomBreak')===['cut','life'].includes(type),'link break '+type);
   if(type==='ward')check(c.wardT>0&&!extra.wardT,'E preserves seed ward alternative');
   if(type==='relay')check(cue('b307BloomPulse')?.x===c.x&&!!cue('b307BloomPetals'),'actual bloom location and heal');
  }
  expectPose();
  out['bloom-'+type]={images,hp:[a.hp,c.hp,extra.hp],ward:c.wardT,seeded};
 }
 for(const type of ['advance','reserve','carry','blocked','steps','broken','expired','dodge']){
  const [a,b,c]=init('banneret',300,true);capture=type==='advance'||type==='steps';
  a.mutations[0]=type==='carry'?2:0;
  check(skill(a,0),'wall installs');
  const shield=b66nShield(a);
  check(!!shield,'live shield');
  if(type==='broken'){
   const angle=side===1?Math.PI:0;
   move(c,a.x-side*105);
   b.x=b.px=a.x+side*160;
   fire(b,angle,160,1050,.5,'#fff');
   step(.23);
   check(!b66nShield(a),'real incoming projectile breaks wall');
  }else if(type==='expired')step(3.05);
  else if(['advance','steps','dodge'].includes(type))move(a,a.x-side*50);
  else step(.32);
  ready(a);face(a,type==='reserve'?-side:side);
  if(type==='blocked')walls=[wall(a.x+side*83)];
  if(type==='steps'){
   platforms.push({x:shield.x+side*65-16,y:700,w:32});
   a.angle=side===1?-.6:Math.PI+.6;
  }
  const x=a.x,images=[frame()];
  check(skill(a,2),'siege casts');
  const fields=heroFields.filter(f=>f.type==='nBannerFault');
  step(.12);images.push(frame());
  if(type==='dodge'){platforms.push({x:b.x-46,y:550,w:92});move(b,b.x,550);}
  step(.17);images.push(frame());step(.52);images.push(frame());
  if(current){
   const anchored=['advance','steps','dodge'].includes(type);
   check(!!cue('b307BannerLaunch')===anchored,'shield branch '+type);
   check(!!b66nShield(a)===['reserve','blocked'].includes(type),'cover retained '+type);
   if(anchored)check(fields.length===4&&fields[0].x===shield.x+side*65,'first site comes from shield');
   if(type==='steps')check(fields[0].y===686,'site follows its upper surface');
   if(type==='dodge')check(b.hp===2000,'elevation avoids staged fault');
   check(fields.every((f,i)=>f.b307Banner.stage===i+1),'staged cues '+type);
  }
  expectPose();
  out['banneret-'+type]={images,sites:fields.map(f=>[f.x-x,f.y,f.next]),hp:b.hp};
 }
 return out;
}"""


def compare(browser, root, viewport, current):
    width, height = viewport
    with serve(root) as url, browser.new_context(
        viewport={'width': width, 'height': height}, is_mobile=width != 1280,
        has_touch=width != 1280, service_workers='block'
    ) as context:
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page, 42)
        page.evaluate('window.qaManualFrames=true;Math.random=()=>.37')
        page.evaluate(OBSERVE)
        result = page.evaluate(PROBE, dict(prepare=PREPARE, current=current, low=width != 1280,
                                           side=1 if width == 1280 else -1))
        assert not errors, errors
        return result


def bloom_aim_input(browser, out):
    with serve(ROOT) as url:
        for width, height in VIEWPORTS:
            mobile = width != 1280
            with browser.new_context(viewport={'width': width, 'height': height},
                                     is_mobile=mobile, has_touch=mobile) as context:
                page = context.new_page()
                page.goto(url)
                select_hero(page, 44)
                page.evaluate(OBSERVE)
                page.evaluate(PREPARE, dict(id='bloom', dist=135, charge=2, transcend=True))
                page.evaluate("""() => {
                 platforms=[{x:0,y:750,w:W}];
                 const b=actors[2];
                 b.x=b.px=me.x-120;
                 b.hp=maxHP(b)*.35;
                 const near=make(0,0,me.x-63);
                 resetIdentity(near);
                 Object.assign(near,{dummy:true,y:750,py:750,ground:true,protect:0,hp:maxHP(near)*.35});
                 actors.splice(2,0,near);
                 me.level=10;me.ultLock=0;
                }""")
                if mobile:
                    page.locator('#touchSkill1').tap()
                else:
                    page.keyboard.press('ShiftLeft')
                page.wait_for_function('b493Wait(me)<=0 && [actors[2],actors[3]].every(b=>me.b78Seeds?.some(z=>z.b===b))')
                point = page.evaluate("""() => ({
                 x:(actors[3].x-camX)*scale,y:(actors[3].y-28-camY)*scale
                })""")
                if mobile:
                    button = page.locator('#touchUlt').bounding_box()
                    session = context.new_cdp_session(page)
                    session.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [
                        {'x': button['x']+button['width']/2, 'y': button['y']+button['height']/2}]})
                    session.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [point]})
                else:
                    page.mouse.move(point['x'], point['y'])
                    page.keyboard.down('KeyQ')
                page.wait_for_function("qaSkillAim?.spec.kind==='bloomRelay' && b66t1Manual(qaSkillAim)")
                marks = page.evaluate("""() => {
                  const paint=poly, colors=[];
                  poly=(_points,_fill,stroke)=>colors.push(stroke);
                  try{ for(const a of actors.slice(2,4))b307BloomSeedMark(a); }
                  finally{ poly=paint; }
                  return colors;
                }""")
                assert marks == ['#a6dcbd', '#fff2cf'], (width, marks)
                page.screenshot(path=out / f'{width}-bloom-aim-preview.png')
                if mobile:
                    session.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
                else:
                    page.keyboard.up('KeyQ')
                page.wait_for_function("heroFields.some(f=>f.b307Seed?.b===actors[3])")
                page.wait_for_function("qa.cues.some(c=>c.style==='b307BloomPulse')")
                print(f'Bloom {width}×{height}: real aiming input transferred the pulse', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--width', type=int)
    parser.add_argument('--paths-only', action='store_true')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as runtime, runtime.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        for viewport in VIEWPORTS:
            if args.width and args.width != viewport[0]:
                continue
            before = compare(browser, args.reference, viewport, False) if args.reference else {}
            current = compare(browser, ROOT, viewport, True)
            for name, row in current.items():
                images = row.pop('images')
                if name in before:
                    old_images = before[name].pop('images')
                    if not images[0]:
                        continue
                    for i, pair in enumerate(paired_frames(old_images, images, name, ('B306', 'B307'))):
                        pair.save(args.out / f'{viewport[0]}-{name}-{i}.png')
            (args.out / f'{viewport[0]}-paths.json').write_text(json.dumps(
                {'before': before, 'after': current}, ensure_ascii=False, indent=2))
            print(f'{viewport}: {len(current)} combat paths', flush=True)
        if not args.paths_only:
            bloom_aim_input(browser, args.out)
            live_input(browser, args.out, ROSTER + ((33, 'rampart'), (34, 'caliber'), (36, 'suture')))
            if args.reference:
                upgrade(browser, args.reference, previous=('B306', 'breach-offline-v306-b306'),
                        target=('B307', 'breach-offline-v307-b307'),
                        resources=('index.html', 'manual.html', 'sw.js', 'ultimate-lab.html', 'ui/release-notes.js'))


if __name__ == '__main__':
    main()

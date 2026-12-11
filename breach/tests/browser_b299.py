"""B299 six-hero combat comparison and B298 motion lab captures."""

import argparse
import json
from base64 import b64decode
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_b296 import upgrade
from browser_b298_lab import position
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, aim, select_hero


HEROES = ('tessen', 'popo', 'baryon', 'anchor', 'ricochet', 'relaya')
MOTION_PAIRS = (('tessen', 'anchor'), ('popo', 'relaya'), ('baryon', 'ricochet'),
                ('forge', 'aurora'), ('switchback', 'tecton'))
VIEWPORTS = ((1280, 800), (360, 840), (656, 728))
PROBE = """({prepare,heroes,capture,current})=>{
 const result={};
 for(const id of heroes)for(const variant of [0,1,2]){
  const side=variant===1?-1:1,low=variant===1,alt=variant===2;
  for(const action of ['basic','shift','e','q','aux']){
   const random=Math.random;
   Math.random=()=>.37;
   try{
    elapsed=35;qa.poses.length=0;clearInput();
    eval(prepare)({id,side,dist:id==='ricochet'?120:72,charge:3,transcend:alt});
    const [a,b,c]=actors;
    platforms=[{x:0,y:750,w:W}];
    heroFields=[];paused=true;reduceMotion=low;
    a.level=10;a.ultLock=0;a.arrivalAt=-100;
    a.mutations=alt?[2,2]:[0,0];
    c.dummy=false;c.hp=maxHP(c)*.52;
    c.x=c.px=a.x+side*38;
    a.hp=maxHP(a)-(alt?0:16);
    qa.poses.length=0;
    // A controlled practice ally remains targetable without issuing bot inputs.
    for(const t of [a,b,c])t.locomotion=makeLocomotion(t);
    if(id==='tessen')b75bState(a).open=variant!==0;
    if(id==='popo'||id==='baryon')b132State(a).n=3;
    if(id==='popo'&&action==='e'&&alt)c.hp=maxHP(c);
    if(id==='baryon'&&action==='q'){
     if(!skill(a,1))throw Error('shield prerequisite');
     hit(b,a,18);
     a.actionLock=a.castTime=0;
     fx=[];
    }
    if(id==='anchor'&&(action==='e'||action==='q')){
     anchorPlant(a,{x:a.x+side*55,y:a.y-28},95,8);
     a.actionLock=a.castTime=0;fx=[];b.hp=2000;
    }
    if(id==='ricochet'&&action==='q'){
     const x=a.x+side*175;
     walls=[{x:x-5,y:610,w:10,h:140,hp:1000,max:1000,dead:0}];
     b.x=b.px=a.x-side*80;
    }
    aim={x:side,y:0};a.angle=side===1?0:Math.PI;syncFacing(a);
    a.qaCastPoint={x:a.x+side*94,y:a.y-28};
    const startHP=[a.hp,b.hp,c.hp],startClock=elapsed;
    const accepted=action==='basic'?(basic(a),true):action==='aux'?mobility(a,side):
     skill(a,{shift:0,e:1,q:2}[action]);
    if(!accepted)throw Error(id+' '+variant+' '+action+' rejected');
    const timeline=[], images=[], effects=new Set(), fields=new Set();
    const observe=()=>{
     for(const f of fx)effects.add(f.style||f.kind+':'+(f.type||''));
     for(const f of heroFields)fields.add(f.type);
    };
    const frames=[0,12,27,48,73,102,144,200,240];
    for(let frame=0;frame<=240;frame++){
     if(frame>0){
      // Keep the caster stationary except for the engine's dash and knockback.
      clearInput();tick(STEP);
     }
     observe();
     if(!frames.includes(frame))continue;
     const z=a.b132;
     timeline.push({
      frame,hp:[a.hp,b.hp,c.hp],vx:[a.vx,b.vx],x:[a.x,b.x],y:[a.y,b.y],
      slow:b.slow,ward:c.wardT,cast:a.castKind,form:id==='popo'&&b133Beast(a),
      state:[z?.n,z?.shield,z?.absorbed],cool:[...a.cool],ult:a.ult,
      shots:shots.filter(s=>s.a===a).map(s=>[s.x,s.y,s.bounce??null,!!s.reflected])
     });
     camX=a.x-vw/scale*.43;camY=a.y-vh/scale*.69;shake=0;
     render(1,0);
     if(capture&&['e','q'].includes(action)){
      if(alt){me=b;try{render(1,0);}finally{me=a;}}
      const frame=document.createElement('canvas');frame.width=480;frame.height=270;
      frame.getContext('2d').drawImage(cv,0,0,frame.width,frame.height);
      images.push(frame.toDataURL());
     }
    }
    const key=[id,variant,action].join('/');
    if(!qa.poses.length||qa.poses.some(p=>!p.coordinates.every(Number.isFinite)))throw Error('rendered grip '+key);
    if(id==='popo'&&action==='e'){
     if(alt){
      if(!(b.hp<startHP[1])||effects.has('b134:heal'))throw Error('fallback');
     }else if(!(c.hp>startHP[2])||b.hp<startHP[1]||current&&!effects.has('b134:heal'))throw Error('heal dispatch');
    }
    if(current&&id==='baryon'&&action==='q'&&(!effects.has('b134:impact')||!(b.hp<startHP[1])))
     throw Error('gravity impact');
    if(id==='ricochet'&&action==='q'&&(!effects.has('b250Bounce')||!effects.has('b250Hit')))
     throw Error('ricochet impact');
    if(id==='anchor'&&action==='q'&&(!fields.has('anchorPulse')||!effects.has('b249Quake')||!(b.hp<startHP[1])))
     throw Error('anchor quake');
    if(id==='relaya'&&action==='q'&&(!fields.has('relayaPulse')||!effects.has('b251RelayUlt')||!(c.hp>startHP[2])))
     throw Error('relaya pulse');
    result[key]={timeline,effects:[...effects],fields:[...fields],images,time:elapsed-startClock};
   }finally{Math.random=random;}
  }
 }
 return result;
}"""

FAN_WARNING = """prepare=>{
 eval(prepare)({id:'tessen',dist:120});elapsed=35;paused=true;clearInput();
 const a=me,z=b75bState(a);z.open=true;a.level=10;a.ultLock=0;
 if(!skill(a,2))throw Error('cast');
 const bounds=[],draw=b88Boundary;
 b88Boundary=f=>bounds.push([f.x,f.y,f.r,f.arc,f.team]);
 try{
  const initial=fx.find(f=>f.style==='b79bFanWarn');
  a.x+=50;b79bFanTick(a,z);b299FanArt(initial);
  if(initial.x!==a.x||bounds.at(-1)[0]!==a.x||bounds.at(-1)[2]!==135||bounds.at(-1)[3]!==1.16)throw Error('moving cone');
  elapsed+=.23;b79bFanTick(a,z);
  const final=fx.findLast(f=>f.style==='b79bFanWarn');
  b299FanArt(initial);b299FanArt(final);
  if(bounds.length!==2||bounds.at(-1)[2]!==170||bounds.at(-1)[3]!==Math.PI)throw Error('stage boundary');
  a.knock=.2;b79bFanTick(a,z);b299FanArt(final);
  if(bounds.length!==2||z.fanUlt)throw Error('interrupted warning');
 }finally{b88Boundary=draw;}
 return bounds;
}"""



FAMILIAR = """({prepare,current})=>{
 eval(prepare)({id:'popo',dist:60});elapsed=35;paused=true;clearInput();
 platforms=[{x:0,y:750,w:W}];
 const [a,b,c]=actors,z=b132State(a);
 a.level=10;a.ultLock=0;
 if(skill(a,2))throw Error('Q accepted without starlight');
 z.n=1;
 if(!skill(a,2)||!b133Beast(a)||z.until!==elapsed+8)throw Error('familiar duration');
 const settle=()=>{
  c.dummy=true;
  for(let i=0;i<105;i++)tick(STEP);
  Object.assign(b,{x:a.x+60,px:a.x+60,y:a.y,py:a.y,vx:0,vy:0,knock:0,ground:true});
 };
 settle();
 const first=b.hp;
 if(!basic(a)||b.hp>=first||b137Pose(a).kind!=='claw')throw Error('familiar claw');
 settle();
 Object.assign(c,{dummy:false,x:a.x-55,px:a.x-55,y:a.y,py:a.y,hp:maxHP(c)*.5});
 const eHP=[b.hp,c.hp];
 if(!skill(a,1)||b.hp>=eHP[0]||c.hp<=eHP[1]||current&&!fx.some(f=>f.kind==='b134'&&f.type==='heal'))
  throw Error('familiar E damage and heal');
 settle();
 const last=b.hp;
 if(!skill(a,2)||b133Beast(a)||b.hp>=last||z.n!==0||!fx.some(f=>f.kind==='b134'&&f.type==='finish'))
  throw Error('familiar Q recast');
}"""


def decode(data):
    return Image.open(BytesIO(b64decode(data.split(',', 1)[1]))).convert('RGB')


def paired_frames(before, after, label, versions=('B298', 'B299')):
    frames = []
    for tick, (old, new) in enumerate(zip(before, after, strict=True)):
        frame = Image.new('RGB', (960, 298), '#0d1720')
        for column, data, version in ((0, old, versions[0]), (480, new, versions[1])):
            image = decode(data)
            image.thumbnail((480, 269))
            frame.paste(image, (column, 27))
            ImageDraw.Draw(frame).text((column+8, 7), f'{version} {label} / {tick+1}', fill='white')
        frames.append(frame)
    return frames


def compare_combat(browser, root, *, current, capture):
    with serve(root) as url, browser.new_context(
        viewport={'width': 1280, 'height': 800}, service_workers='block'
    ) as context:
        page=context.new_page()
        errors=[]
        page.on('pageerror',lambda error:errors.append(str(error)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page, 63)
        page.evaluate(OBSERVE)
        page.evaluate('window.qaManualFrames=true')
        result=page.evaluate(PROBE, dict(prepare=PREPARE,heroes=HEROES,capture=capture,current=current))
        page.evaluate(FAMILIAR,dict(prepare=PREPARE,current=current))
        if current:
            page.evaluate(FAN_WARNING, PREPARE)
        assert not errors,errors
        return result


def motion(browser, root, out):
    result={}
    with serve(root) as url:
        for width,height in VIEWPORTS:
            mobile=width!=1280
            with browser.new_context(viewport={'width':width,'height':height},
                                     is_mobile=mobile,has_touch=mobile) as context:
                page=context.new_page()
                errors=[]
                page.on('pageerror',lambda error:errors.append(str(error)))
                page.goto(url+'motion-lab.html')
                page.locator('#settings:not([disabled])').wait_for()
                panels=page.locator('#stage article')
                page.locator('#speed').select_option('fixed')
                page.locator('#guides').check()
                for first,second in MOTION_PAIRS:
                    panels.nth(0).locator('select').select_option(first)
                    panels.nth(1).locator('select').select_option(second)
                    for scenario,ticks in (('idle',(0,)),('forward',(100,130,160,190,220,250)),
                                            ('retreat',(100,130,160,190,220,250)),
                                            ('turn',(230,246,295)),('jump',(103,125,172,245,320))):
                        page.locator('#scenario').select_option(scenario)
                        for side in ('1','-1'):
                            page.locator('#facing').select_option(side)
                            for tick in ticks:
                                position(page,tick)
                                stats=page.locator('#stage output').all_text_contents()
                                canvas=page.locator('#stage canvas').evaluate_all('nodes=>nodes.map(c=>c.toDataURL())')
                                result[(width,first,second,scenario,side,tick)]=(stats,canvas)
                    if out:
                        page.screenshot(path=out/f'lab-{width}-{first}-{second}.png')
                assert not errors,errors
            print(f'Motion lab {width}×{height}: {len(MOTION_PAIRS)} pairs, 2 directions',flush=True)
    return result



def live_input(browser, out, roster=tuple(zip((63,64,65,27,28,29),HEROES,strict=True))):
    with serve(ROOT) as url:
        for width,height in VIEWPORTS:
            mobile=width!=1280
            with browser.new_context(viewport={'width':width,'height':height},is_mobile=mobile,
                                     has_touch=mobile,service_workers='block') as context:
                for hero,name in roster:
                    page=context.new_page()
                    errors=[]
                    page.on('pageerror',lambda error:errors.append(str(error)))
                    page.set_default_timeout(9000)
                    page.goto(url, wait_until='domcontentloaded', timeout=45000)
                    select_hero(page,hero)
                    page.evaluate(OBSERVE)
                    page.evaluate(PREPARE,dict(id=name,dist=75,charge=3))
                    page.evaluate("""low=>{
                     platforms=[{x:0,y:750,w:W}];reduceMotion=low;
                     me.level=10;me.ultLock=0;me.arrivalAt=-100;
                     if(me.hero===64)b132State(me).n=3;
                    }""",mobile)
                    if mobile:
                        page.locator('#fire').tap()
                    else:
                        aim(page,1,125)
                        page.keyboard.down('KeyA')
                        page.wait_for_function('me.vx < -30 && Math.cos(me.angle) > .75')
                        page.keyboard.up('KeyA')
                        page.keyboard.press('KeyW')
                        page.wait_for_function('!me.ground && me.vy < 0')
                        page.wait_for_function('me.ground')
                        aim(page,-1,120)
                        page.mouse.down()
                        page.wait_for_function('me.basicArtT>0||me.shot>0||qa.cues.length>0')
                        page.mouse.up()
                    page.wait_for_function('me.basicArtT>0||me.shot>0||qa.cues.length>0')
                    for k,key,control in ((0,'ShiftLeft','#touchSkill1'),(1,'KeyE','#touchSkill2'),
                                          (2,'KeyQ','#touchUlt')):
                        page.wait_for_function('b493Wait(me)<=0 && me.knock<=0')
                        if mobile:
                            page.locator(control).tap()
                        else:
                            aim(page,-1 if k%2 else 1,125)
                            page.keyboard.press(key)
                        page.wait_for_function('k=>me.castKind===k&&me.castTime>0',arg=k)
                    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
                    if out:
                        page.screenshot(path=out/f'input-{width}-{name}.png')
                    assert not errors,(width,name,errors)
                    page.close()
            print(f'Live input {width}×{height}: {len(roster)} roster selections, basic, SHIFT, E and Q',flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference',type=Path)
    parser.add_argument('--out',type=Path)
    parser.add_argument('--motion',action='store_true')
    parser.add_argument('--live-input',action='store_true')
    args=parser.parse_args()
    if args.out:
        args.out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path='/usr/bin/chromium')
        old=compare_combat(browser,args.reference,current=False,capture=bool(args.out)) if args.reference else {}
        new=compare_combat(browser,ROOT,current=True,capture=bool(args.out and args.reference))
        for key,row in old.items():
            assert row['timeline']==new[key]['timeline'],key
            if key.split('/')[0] in HEROES[3:]:
                # B311 documented FX delta (Relaya relay ribbon): the quiet pulse drops the hero-colour 'ring:' and adds
                # the delayed after-cue 'b311RelayAfter'; timelines and fields must still match exactly.
                fx_old,fx_new=set(row['effects']),set(new[key]['effects'])
                if key.startswith('relaya/'):fx_old-={'ring:','b311RelayAfter'};fx_new-={'ring:','b311RelayAfter'}
                # B312 documented FX delta (Anchor chain tether): the quiet stake pulse / pull drop 'ring:' and the delayed
                # after-cue 'b312After' is added. Both sides drop the after-cues so the public B311 reference also compares.
                if key.startswith('anchor/'):fx_old-={'ring:','b312After'};fx_new-={'ring:','b312After'}
                assert fx_old==fx_new and row['fields']==new[key]['fields'],key
            before,after=row.pop('images'),new[key].pop('images')
            if before and args.out:
                frames=paired_frames(before,after,key)
                frames[0].save(args.out/(key.replace('/','-')+'.gif'),save_all=True,
                               append_images=frames[1:],duration=140,loop=0)
                if key.endswith('/q'):
                    frames[3].save(args.out/(key.replace('/','-')+'.png'))
        print(f'{len(new)} combat timelines, skill and rendered grip checks',flush=True)
        if args.out:
            (args.out/'combat.json').write_text(json.dumps(new,ensure_ascii=False,indent=2)+'\n')
        if args.motion:
            previous=motion(browser,args.reference,None) if args.reference else {}
            current=motion(browser,ROOT,args.out)
            for key,frames in previous.items():
                assert frames==current[key],key
            print(f'{len(previous)} same motion lab frames with state and canvas comparisons',flush=True)
        if args.live_input:
            live_input(browser,args.out)
        if args.reference:
            upgrade(browser,args.reference,previous=('B298','breach-offline-v298-b298'),
                    target=('B299','breach-offline-v299-b299'),
                    resources=('motion-lab.html','motion-lab.js','manual.html','ui/release-notes.js'))
        browser.close()


if __name__=='__main__':
    main()

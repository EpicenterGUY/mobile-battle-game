"""B300 paired combat, dense Baryon encounter, actual controls and cache migration."""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_b296 import upgrade
from browser_b299 import compare_combat, live_input, motion, paired_frames
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero


ROSTER = ((66, 'vark'), (67, 'nox'), (68, 'quiver'),
          (30, 'meridian'), (31, 'updraft'), (32, 'lattice'))

COMBAT = """({prepare,heroes,capture,current,quiverMode='legacy',includeBaryon=true})=>{
 const result={}, baseline=eval(prepare), random=Math.random;
 const frames=[0,10,18,28,42,57,76,100,130,168,228];
 const snapshot=()=>{
  camX=me.x-vw/scale*.43;camY=me.y-vh/scale*.78;shake=0;
  render(1,0);
  const image=document.createElement('canvas');image.width=480;image.height=270;
  image.getContext('2d').drawImage(cv,0,0,image.width,image.height);
  return image.toDataURL();
 };
 Math.random=()=>.37;
 try{
  for(const id of includeBaryon?[...heroes,'baryon']:heroes)for(let variant=0;variant<3;variant++){
   if(id==='baryon'&&variant===0)continue;
   const side=variant===1?-1:1,alt=variant===2;
   for(const action of id==='baryon'?['q']:['basic','shift','e','q','aux']){
    const key=[id,variant,action].join('/');
    elapsed=35;paused=true;clearInput();
    baseline({id,side,dist:120,charge:3,transcend:alt});
    const [a,b,c]=actors;
    platforms=[{x:0,y:750,w:W}];reduceMotion=variant===1;
    a.level=10;a.ultLock=0;a.arrivalAt=-100;
    a.mutations=alt?[2,2]:[0,0];
    a.angle=side===1?0:Math.PI;aim={x:side,y:0};syncFacing(a);
    a.qaCastPoint={x:a.x+side*120,y:a.y-28};
    if(id==='vark'||id==='nox'||id==='baryon')b132State(a).n=2;
    if(id==='vark')b132State(a).form=variant;
    if(id==='nox'){
     const wallX=a.x-side*65;
     walls=[{x:wallX-5,y:630,w:10,h:120,hp:1000,max:1000,dead:0}];
     if(variant!==0){a.y=a.py=690;a.ground=false;}
     b132State(a).echo=elapsed+6;
    }
    if(id==='quiver'){
     b132State(a).form=variant===0?0:1;
     a.ammo=action==='aux'?variant+2:variant===0?2:4;
    }
    if(id==='meridian')platforms.push(...[585,420,255].map(y=>({x:200,y,w:700})));
    if(id==='lattice'&&['e','q'].includes(action)&&variant!==0){
     a.lattice={...a.qaCastPoint,until:elapsed+5,r:120};
    }
    let distant,blocked;
    if(id==='baryon'){
     b.x=b.px=a.x+side*82;
     const other=(hero,team,x)=>{
      const t=make(hero,team,x);
      resetIdentity(t);
      Object.assign(t,{y:750,py:750,ground:true,protect:0,hp:2000,dummy:true});
      actors.push(t);
      return t;
     };
     distant=other(32,1,a.x+side*230);
     blocked=other(31,1,a.x-side*112);
     const wallX=a.x-side*70;
     walls=[{x:wallX-5,y:630,w:10,h:120,hp:1000,max:1000,dead:0}];
     c.hero=31;c.x=c.px=a.x-side*49;
     c.angle=side===1?0:Math.PI;c.qaCastPoint={...a.qaCastPoint};
     a.angle=c.angle;
     skill(c,1);
     if(!skill(a,1))throw Error('Baryon barrier');
     hit(b,a,20);
     a.actionLock=a.castTime=0;
     b132Melee(a,108,12);
    }
    for(const t of actors)t.locomotion=makeLocomotion(t);
    const hp=actors.map(t=>t.hp),ammo=a.ammo;
    const ok=action==='basic'?basic(a):action==='aux'?mobility(a,side):skill(a,{shift:0,e:1,q:2}[action]);
    if(!ok)throw Error(key+' rejected');
    const cue=fx.find(f=>f.kind==='b134'&&f.type===(action==='q'?'ult':action)&&f.hero===a.hero);
    if(current&&id==='quiver'&&['q','e','aux'].includes(action)){
     const cost=action==='aux'?a.ammo-ammo:ammo-a.ammo;
     if(quiverMode==='current'&&action!=='aux'){
      const owned=shots.filter(s=>s.a===a);
      const expected=action==='q'?Math.min(4,ammo):(variant?3:1);
      const type=action==='q'?'quiverQLaunch':variant?'quiverVolley':'quiverPrecisionLaunch';
      const launch=fx.filter(f=>f.kind==='b134'&&f.hero===a.hero&&f.type===type);
      if(cost!==expected||owned.length!==1||launch.length!==1||cue)throw Error(key+' current round tally');
      const shot=owned[0],mark=launch[0];
      if(Math.hypot(mark.x-shot.launchX,mark.y-shot.launchY)>1e-6||
         Math.cos(mark.angle-Math.atan2(shot.vy,shot.vx))<.999)throw Error(key+' muzzle');
      if(action==='q'&&(mark.stage!==cost||shot.bQReturnPhase!==0))throw Error(key+' Q return tally');
      if(action==='e'&&variant&&(!bQVolleyActive(a)||shot.bQVolleyStage!==0||
         fx.filter(f=>f.kind==='b134'&&f.hero===a.hero&&f.type==='quiverReserve').length!==1))
         throw Error(key+' volley reservation');
      if(action==='e'&&!variant&&!shot.bQRecover)throw Error(key+' precision recovery');
     }else{
      if(!cost||cue?.stage!==cost)throw Error(key+' round tally');
      if(action==='q'&&shots.filter(s=>s.a===a).length!==(variant?cost:1))throw Error(key+' fired rounds');
     }
    }
    // B307 moved Nox Q's warning from the shared b134 'ult' FX to its own b307NoxUltWarn cue, linked to the first
    // hit job; check that contract (same radius/angle as the real first hit) instead of the retired FX.
    if(current&&id==='nox'&&action==='q'){
     const job=a.b132.jobs[0],warn=fx.find(f=>f.style==='b307NoxUltWarn'&&f.hero===a.hero);
     if(!job||!warn||job.warning!==warn||warn.r!==job.r||warn.angle!==job.angle)throw Error(key+' boundary');
    }
    if(current&&id==='vark'&&action==='q'){
     const marks=[],real=b88Boundary;
     b88Boundary=f=>marks.push(f);
     try{b134DrawFX(fx.find(f=>f.kind==='b134'&&f.type==='ult'));}
     finally{b88Boundary=real;}
     const job=a.b132.jobs[0];
     if(marks[0]?.r!==job.r||marks[0].angle!==job.angle||marks[0].arc!==1.35)throw Error(key+' boundary');
    }
    if(id==='baryon'){
     const hitMarks=fx.filter(f=>f.kind==='b134'&&f.type==='impact');
     if(b.hp>=hp[1]||distant.hp!==hp[3]||blocked.hp!==hp[4]||hitMarks.length!==1)throw Error(key+' targets');
     if(current&&(hitMarks[0].x!==b.x||hitMarks[0].y!==b.y-65))throw Error(key+' marker position');
    }
    const timeline=[],images=[],effects=new Set();
    for(let frame=0;frame<=228;frame++){
     if(frame){clearInput();tick(STEP);}
     for(const f of fx)if(f.hero===a.hero&&f.style)effects.add(f.style);
     if(!frames.includes(frame))continue;
     const row={frame,actors:actors.map(t=>[t.hp,t.x,t.y,t.vx,t.vy,t.slow,t.wardT]),
      ammo:a.ammo,ult:a.ult,cool:[...a.cool],mob:a.mobCD,tenth:tenthCharge(a),b132:a.b132?{
      form:a.b132.form,n:a.b132.n,jobs:a.b132.jobs.map(t=>[t.at,t.r,t.angle,t.form]),shield:a.b132.shield}:null,
      fields:heroFields.map(f=>[f.type,f.x,f.y,f.r,f.next]),
      projectiles:shots.map(s=>[s.x,s.y,s.vx,s.vy,s.life])};
     timeline.push(row);
     if(capture&&(['q','e'].includes(action)||id==='updraft'&&action==='shift')){
      if(side<0){me=b;try{images.push(snapshot());}finally{me=a;}}
      else images.push(snapshot());
     }else if(frame===0||frame===28||frame===76)render(1,0);
    }
    const expect=id==='meridian'&&action==='q'?'b291DeckImpact':
      id==='updraft'&&action==='q'?'b252WindUlt':
      id==='lattice'&&action==='q'?'b253Ult':
      id==='lattice'&&action==='e'?(variant===1?'b77bGrid':'b253Fallback'):null;
    if(expect&&!effects.has(expect))throw Error(key+' missing '+expect);
    const poses=qa.poses;
    if(!poses.length||poses.some(p=>p.coordinates.some(v=>!Number.isFinite(v))))throw Error(key+' rendered grips');
    result[key]={timeline,images};
   }
  }
 }finally{Math.random=random;}
 return result;
}"""


def combat(browser, root, capture, current, *, quiver_mode='legacy', quiver_only=False):
    with serve(root) as url, browser.new_context(viewport={'width': 1280, 'height': 800},
                                                 service_workers='block') as context:
        page = context.new_page()
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page, 66)
        page.evaluate(OBSERVE)
        page.evaluate('window.qaManualFrames=true')
        return page.evaluate(COMBAT, dict(prepare=PREPARE, heroes=['quiver'] if quiver_only else [name for _, name in ROSTER],
                                          capture=capture, current=current, quiverMode=quiver_mode,
                                          includeBaryon=not quiver_only))


def compare(browser, reference, out):
    old = combat(browser, reference, bool(out), False)
    new = combat(browser, ROOT, bool(out), True)
    assert old.keys() == new.keys()
    for key, row in new.items():
        assert row['timeline'] == old[key]['timeline'], key
        if not row['images'] or not out:
            continue
        frames = paired_frames(old[key]['images'], row['images'], key, ('B299', 'B300'))
        name = out / key.replace('/', '-')
        frames[0].save(name.with_suffix('.gif'), save_all=True, append_images=frames[1:],
                       duration=145, loop=0)
        for sample in (1, 3, 6):
            frames[sample].save(name.with_name(f'{name.name}-{sample}.png'))
    if out:
        (out/'combat.json').write_text(json.dumps({k: v['timeline'] for k, v in new.items()})+'\n')
    print(f'{len(new)} matched combat timelines, including two overlapping Baryon encounters', flush=True)


def aim_rows(browser, root):
    with serve(root) as url, browser.new_context(service_workers='block') as context:
        page = context.new_page()
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page, 66)
        page.evaluate(OBSERVE)
        page.evaluate('window.qaManualFrames=true')
        return page.evaluate("""({prepare,heroes})=>{
         const result={},fixture=eval(prepare),draw=b170BeginArms;
         paused=true;elapsed=35;
         let rows;
         b170BeginArms=function(a,p,preview){
          if(a===me&&!preview){
           const ar=armPresentation(p.b437r?.actor||a,p),muzzle=p.point(p.def.tip,0);
           rows.push([a.face,...[ar.rear,ar.front,muzzle].flatMap(({x,y})=>[x,y])]);
          }
          return draw.apply(this,arguments);
         };
         try{
          for(const id of heroes){
           fixture({id});rows=[];me.readyPose=1;
           for(const ground of [true,false])for(const low of [false,true]){
            me.ground=ground;me.vy=ground?0:-210;reduceMotion=low;visualDensity=low?2:0;
            for(let i=0;i<72;i++){
             me.angle=i*Math.PI/36;syncFacing(me);b437rUpdate(me,.035);
             ctx.save();ctx.translate(-390,-610);drawActor(me,1);ctx.restore();
            }
           }
           if(rows.length!==288||rows.some(row=>row.some(v=>!Number.isFinite(v))))throw Error(id+' sweep');
           result[id]=rows;
          }
         }finally{b170BeginArms=draw;}
         return result;
        }""", dict(prepare=PREPARE, heroes=[name for _, name in ROSTER]))


def previous(browser, reference, motion_checks):
    baseline = compare_combat(browser, reference, current=True, capture=False)
    current = compare_combat(browser, ROOT, current=True, capture=False)
    assert baseline == current
    print(f'{len(baseline)} matched B299 combat timelines and effect dispatches', flush=True)
    if motion_checks:
        assert motion(browser, reference, None) == motion(browser, ROOT, None)
        print('B299 motion lab frames and canvas match', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', type=Path)
    parser.add_argument('--out', type=Path)
    parser.add_argument('--only', choices=('combat', 'prior', 'input', 'upgrade', 'aim', 'quiver-current'))
    args = parser.parse_args()
    if args.only != 'quiver-current' and args.reference is None:
        parser.error('--reference is required for historical comparison')
    if args.out:
        args.out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        if args.only == 'quiver-current':
            from browser_quiver_combat import CASES
            results = combat(browser, ROOT, False, True, quiver_mode='current', quiver_only=True)
            assert len(results) == 15, 'current Quiver fixture coverage'
            with serve(ROOT) as url, browser.new_context(service_workers='block') as context:
                page = context.new_page()
                page.add_init_script(FREEZE_LOOP)
                page.goto(url)
                select_hero(page, 68)
                page.evaluate(OBSERVE)
                page.evaluate('window.qaManualFrames=true')
                print(json.dumps(page.evaluate(CASES, PREPARE)), flush=True)
            print('15 current Quiver action paths and dedicated combat cases passed', flush=True)
        if args.only in (None, 'combat'):
            compare(browser, args.reference, args.out)
        if args.only in (None, 'aim'):
            assert aim_rows(browser, args.reference) == aim_rows(browser, ROOT)
            print('1728 rendered hand and muzzle samples match at 5-degree intervals', flush=True)
        if args.only in (None, 'prior'):
            previous(browser, args.reference, True)
        if args.only in (None, 'input'):
            live_input(browser, args.out, ROSTER)
        if args.only in (None, 'upgrade'):
            upgrade(browser, args.reference, previous=('B299', 'breach-offline-v299-b299'),
                    target=('B300', 'breach-offline-v300-b300'),
                    resources=('b291-fx.js', 'ultimate-lab.html', 'manual.html', 'ui/release-notes.js'))


if __name__ == '__main__':
    main()

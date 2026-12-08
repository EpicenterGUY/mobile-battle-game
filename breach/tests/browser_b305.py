"""Compare live B305 support, ice, rider and rail scenarios across viewports."""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_b299 import VIEWPORTS, paired_frames
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero


PROBE = """({prepare,current,low})=>{
 const fixture=eval(prepare),out={};
 const check=(ok,label)=>{if(!ok)throw Error(label);};
 const advance=(n,shot=false)=>{
  for(let i=0;i<n;i++){clearInput();if(shot){elapsed+=STEP;simulateShots(STEP);}else tick(STEP);}
 };
 function setup(id,side=1){
  elapsed=35;paused=true;clearInput();fixture({id,side,dist:118,charge:2,transcend:true});
  platforms=[{x:0,y:750,w:W}];reduceMotion=low;
  const a=me;a.arrivalAt=-100;a.ultLock=0;a.level=10;a.angle=side===1?0:Math.PI;
  aim={x:side,y:0};syncFacing(a);
  actors.forEach(t=>t.locomotion=makeLocomotion(t));
  a.qaCastPoint={x:a.x+90*side,y:a.y-28};
  return actors;
 }
 function extra(a,hero,team,dx,hp){
  const t=make(hero,team,a.x+dx);
  resetIdentity(t);
  Object.assign(t,{y:750,py:750,ground:true,protect:0,hp:hp??maxHP(t),dummy:true});
  t.locomotion=makeLocomotion(t);actors.push(t);return t;
 }
 function frame(focus=me){
  camX=focus.x-vw/scale*.50;camY=focus.y-vh/scale*.71;shake=0;render(1,0);return cv.toDataURL();
 }
 {
  const [a,b,c]=setup('suture');
  c.x=c.px=a.x+93;c.dummy=false;c.hp=maxHP(c)-140;
  const patient=extra(a,34,0,115,14),full=extra(a,51,0,151);
  patient.dummy=full.dummy=false;
  const foe=extra(a,69,1,118,600),hp=[c.hp,patient.hp,full.hp];
  check(skill(a,0)&&b77bPatient(a)===patient,'Shift picks lowest actual healed ally');
  const images=[frame()];
  advance(34);check(skill(a,1)&&!b77bPatient(a),'E consumes priority');
  advance(5);images.push(frame());
  advance(8);images.push(frame());
  check(c.hp>hp[0]&&patient.hp>hp[1]&&full.hp===hp[2]&&full.wardT>0&&!foe.wardT,'dense heal and ward targets');
  out.suture={images,state:actors.map(t=>[t.hp,t.wardT])};
 }
 {
  const [a]=setup('glacier');
  const near=extra(a,1,1,82,1600),outer=extra(a,1,1,237,1600);
  const original=drawB285Effect,warnings=[];
  drawB285Effect=(ctx,f,team,lite)=>{
   if(f.style==='b258Warning')warnings.push([f.r,f.art.stage,f.art.nextRadius??null,!!f.art.sameRadius]);
   return original(ctx,f,team,lite);
  };
  try{
   check(skill(a,2),'Glacier Q');
   const images=[],hp=[];
   const start=elapsed;
   for(const time of [.08,.46,.96,1.47,1.82]){
    for(let i=0;elapsed<start+time&&i<240;i++)advance(1);
    images.push(frame());hp.push([near.hp,outer.hp]);
   }
   check(hp[0][0]===1600&&hp[1][1]<1600&&hp[4][1]===hp[1][1]&&hp[4][0]<hp[1][0],'actual contracting hits');
   if(current)check(JSON.stringify(warnings)==='[[160,1,115,false],[115,2,75,false],[75,3,75,true],[75,4,null,false]]',
                    'actual current and next radii: '+JSON.stringify(warnings));
   out.glacier={images,state:hp,warnings};
  }finally{drawB285Effect=original;}
 }
 for(const side of [1,-1]){
  const [a]=setup('inertia',side);
  const original=b652rSeatRig,poses=[];
  b652rSeatRig=(actor,p)=>{
   const r=original(actor,p);
   if(actor===me){
    const bar=r.b652r.bar;
    poses.push([r.body.hip,r.body.sh,r.rear.x,r.rear.y,bar.x,bar.y,...r.b652r.legs.map(l=>l.y)]);
    const grip=r.point(...r.def.rear);
    check(Math.hypot(r.rear.x-grip.x,r.rear.y-grip.y)<1e-7,'weapon tracks hand');
    check(Math.hypot(bar.x-(r.body.lean-r.b652r.face*2),bar.y-r.body.sh)<=B161_REACH+1e-6,'reachable handle');
   }
   return r;
  };
  try{
   const images=[frame()];check(b652Toggle(a),'actual mount');
   for(const n of [1,5,14]){advance(n);images.push(frame());}
   a.y=a.py=666;a.vy=480;a.ground=false;
   advance(4);images.push(frame());
   for(let i=0;!a.ground&&i<25;i++)advance(1);
   check(a.ground&&b652Mounted(a)&&a.landPose>0,'mounted high landing');
   images.push(frame());advance(7);images.push(frame());a.extraCool[4]=0;
   check(b652Toggle(a)&&!b652Mounted(a),'grounded dismount');
   images.push(frame());advance(10);images.push(frame());
   check(poses.flat().every(Number.isFinite),'finite rider poses');
   if(current&&!low){
    check(poses[0][0]!==poses[2][0],'rider settles onto saddle');
    check(poses[4][0]>poses[5][0]&&poses[4][6]===poses[5][6],'landing compresses above a fixed pedal');
   }
   out['inertia-'+side]={images,poses,state:[a.hp,a.x,a.y,a.vx,a.vy,a.ground]};
  }finally{b652rSeatRig=original;}
 }
 for(const name of ['e-close','e-long','q-single','q-line','q-shield','q-wall']){
  const [a,b]=setup('parallax'),q=name.startsWith('q');
  const offset=name==='e-long'||name==='q-single'?625:125;
  a.transcend=false;b.x=b.px=a.x+offset;b.hp=2000;
  const d=q&&name!=='q-single'?extra(a,3,1,269,2000):null;
  if(name==='q-shield')b.protect=2;
  if(name==='q-wall')walls=[{x:a.x+180,y:625,w:20,h:125,hp:1000,max:1000}];
  check(skill(a,q?2:1)&&shots.length===1,'Parallax live projectile');
  const images=[frame()];advance(Math.ceil(.38/STEP),true);images.push(frame());
  const cues=qa.cues.filter(f=>f.style==='b291LensHit').map(f=>f.art);
  if(current&&q){
   const expected=name==='q-line'?[false,true]:[false];
   check(JSON.stringify(cues.map(cue=>cue.chained))===JSON.stringify(expected),'confirmed chain: '+name);
  }
  if(name==='q-shield')check(b.hp===2000&&d.hp<2000,'protection excludes first contact');
  if(name==='q-wall')check(b.hp<2000&&d.hp===2000,'cover stops Q');
  out[name]={images,state:[2000-b.hp,d?2000-d.hp:null],cues};
 }
 {
  const [a,b,c]=setup('rivet',-1);
  a.y=a.py=690;a.ground=false;a.vy=30;
  b.x=b.px=a.x-72;
  c.x=c.px=a.x+104;
  const other=extra(a,37,1,-103,800);
  other.y=other.py=694;
  check(skill(a,2),'Rivet aerial Q');
  const images=[],timeline=[],start=elapsed;
  for(const time of [.10,.54,1.04]){
   for(let i=0;elapsed<start+time&&i<240;i++)advance(1);
   images.push(frame());
   timeline.push([a.ground,b.hp,other.hp]);
  }
  const links=qa.cues.filter(f=>f.style==='b66ChainInHit'||f.style==='b66ChainOutHit');
  check(links.length===2&&links[0].r===165&&links[1].r===145,'separate chain radius and phases');
  check(timeline[0][1]<=2000&&timeline[0][2]<800&&qa.poses.every(r=>r.coordinates.every(Number.isFinite)),
        'two threats and valid left-facing airborne grip');
  out.rivet={images,state:timeline};
 }
 {
  const [a,b,c]=setup('morrow');
  c.x=c.px=a.x+89;c.hp=maxHP(c)*.20;c.dummy=false;
  const d=extra(a,34,0,127);d.hp=maxHP(d)*.24;d.dummy=false;
  a.hp=9;
  check(skill(a,2),'Morrow contested rescue');
  const images=[],start=elapsed,chosen=[];
  const pick=b66h2cPatient;
  b66h2cPatient=(actor,point,radius)=>{
   const patient=pick(actor,point,radius);
   const eligible=[c,d].filter(t=>b47Live(t)&&t.hp<maxHP(t)&&bodyContact(point.x,point.y,t,radius));
   check(eligible.includes(patient)&&eligible.every(t=>patient.hp/maxHP(patient)<=t.hp/maxHP(t)),
         'choose the lowest eligible ally at each pulse');
   chosen.push(patient.id);return patient;
  };
  try{
   for(const time of [.10,.61,1.17]){
    for(let i=0;elapsed<start+time&&i<240;i++)advance(1);
    images.push(frame());
   }
  }finally{
   b66h2cPatient=pick;
  }
  const cues=qa.cues.filter(f=>f.style==='b291Rescue');
  check(chosen.includes(c.id)&&chosen.includes(d.id)&&cues.length===2&&cues.every(f=>f.art.heal),
        'each pulse reevaluates priority over the caster: '+JSON.stringify([chosen,c.id,d.id,a.id]));
  check(c.wardT>0&&d.wardT>0&&!b.wardT,'only the two supported allies gain ward');
  out.morrow={images,state:actors.map(t=>[t.hp,t.wardT])};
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
        select_hero(page, 36)
        page.evaluate('window.qaManualFrames=true;Math.random=()=>.37')
        page.evaluate(OBSERVE)
        result = page.evaluate(PROBE, {'prepare': PREPARE, 'current': current, 'low': mobile})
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
        for viewport in VIEWPORTS:
            width, _ = viewport
            if args.width and width != args.width:
                continue
            old = run(browser, args.reference, viewport, False)
            new = run(browser, ROOT, viewport, True)
            for name, row in new.items():
                before = old[name]
                if name not in ('q-single', 'q-line'):
                    assert row['state'] == before['state'], (width, name, row['state'], before['state'])
                if name in ('suture', 'glacier', 'inertia-1', 'inertia--1', 'e-close', 'q-line', 'rivet', 'morrow'):
                    images = paired_frames(before['images'], row['images'], name, ('B304', 'B305'))
                    for i, image in enumerate(images):
                        image.save(args.out / f'{width}-{name}-{i}.png')
                del row['images'], before['images']
            assert new['q-single']['state'][0] < old['q-single']['state'][0]
            assert new['q-line']['state'][0] == old['q-line']['state'][0]
            assert new['q-line']['state'][1] > old['q-line']['state'][1]
            (args.out / f'{width}-outcomes.json').write_text(json.dumps({'before': old, 'after': new})+'\n')
            print(f'{width}: {len(new)} paired B305 routes', flush=True)


if __name__ == '__main__':
    main()

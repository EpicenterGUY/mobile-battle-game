"""Replay the seams under review using the live game canvas."""
import argparse
import json
import math
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b307_transitions import ROOT, VIEWPORTS, capture, sheet

PROBE = """({prepare,side,low,current})=>{
 const table={},setup=eval(prepare);
 const originalArm=b162PaintArm,originalBoot=drawWardrobeBoot,originalRig=b170BeginArms;
 const canvas=document.createElement('canvas');canvas.width=300;canvas.height=224;
 const crop=canvas.getContext('2d');
 let limbs=[],boots=[],rig=null;
 const lastPaint=new WeakMap();
 const reset=(id,air=false)=>{
  elapsed=35;clearInput();setup({id,side,dist:100,transcend:true});
  platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
  const a=me;a.level=10;a.ultLock=0;a.arrivalAt=-100;
  if(air){a.y=a.py=640;a.ground=false;a.vy=-120;}
  return a;
 };
 b162PaintArm=function(a,x,y,h,...rest){
  const result=originalArm.apply(this,arguments);
  if(a===me){
   const j=B169_WRISTS.get(a)?.at(-1);
   if(j)limbs.push({support:j.support,shoulder:[x,y],joint:[j.ex,j.ey],hand:[h.x,h.y]});
  }
  return result;
 };
 drawWardrobeBoot=function(a,p,j,far){
  if(a===me)boots.push({far,x:p.x,y:p.y});
  return originalBoot.apply(this,arguments);
 };
 b170BeginArms=function(a,p){
  if(a===me)rig=p;
  return originalRig.apply(this,arguments);
 };
 const step=(a,angle,move=0,fire=false)=>{
  clearInput();mouse.active=true;
  mouse.x=(a.x+Math.cos(angle)*155-camX)*scale;
  mouse.y=(a.y+bodyPose(a).sh+Math.sin(angle)*155-camY)*scale;
  if(move)keys.add(move===1?'d':'a');firing=fire;tick(STEP);
 };
 const read=(a,n,frames,save)=>{
  limbs=[];boots=[];rig=null;camX=a.x-vw*.5/scale;camY=a.y-vh*.62/scale;shake=0;
  // Advance the render clock by the simulated time since the previous frame.
  // A zero-delta render freezes neutral aim and manufactures a jump at firing.
  const dt=elapsed-(lastPaint.get(a)??elapsed);
  lastPaint.set(a,elapsed);
  render(1,dt);
  const rear=rig.point(...rig.def.rear),front=rig.def.front?rig.point(...rig.def.front):null;
  const row={n,yaw:rig.b437r?.yaw??rig.flip,angle:a.angle,weaponAngle:rig.angle,
   limbs,boots,hip:rig.body.hip,hipX:rig.body.hipX,lean:rig.body.lean,retreat:rig.body.retreat,
   stride:rig.body.stride,walk:a.walk,vx:a.vx,cast:a.castTime,knock:a.knock,
   line:fx.find(f=>f.style==='b149Hit'&&f.owner===a.id)?.angle??null,
   hp:actors[1].hp,rear,front,shared:!!front&&!armPresentation(a,rig).free,
   starOff:rig.b75e?.off??null,starGesture:rig.b75e?.starGesture??null,
   cues:fx.filter(f=>f.owner===a.id).map(f=>[f.kind,f.style??f.type??null])};
  if(save){
   crop.fillStyle='#182638';crop.fillRect(0,0,300,224);
   crop.drawImage(cv,cv.width*.5-130*cv.width/vw,cv.height*.62-104*cv.height/vh,
    260*cv.width/vw,184*cv.height/vh,0,0,300,224);
   row.image=canvas.toDataURL().split(',')[1];
  }
  frames.push(row);
 };
 const cast=(a,k)=>{if(!skill(a,k))throw Error('casting '+k+' on '+a.hero);};
 const pitch=(p,d=side)=>d===1?p:Math.PI-p;
 try{
  for(const p of [-1.43,1.43]){
   for(const interrupted of [false,true]){
    const a=reset('nox',true),frames=[],b=actors[1];
    b.x=b.px=a.x+side*18;b.y=b.py=a.y+Math.sign(p)*68;b.ground=false;
    b132State(a).n=1;b132State(a).echo=elapsed+3;
    for(let t=0;t<7;t++){step(a,pitch(p));read(a,t-7,frames,t===6);}
    cast(a,1);read(a,0,frames,true);
    for(let i=1;i<=35;i++){
     if(interrupted&&i===11)a.knock=.23;
     step(a,pitch(p,-side));read(a,i,frames,[6,10,12,15,18,23,34].includes(i));
    }
    table['nox-'+(p<0?'up':'down')+(interrupted?'-interrupt':'')]=frames;
   }
   const a=reset('astraea',true),frames=[],z=b75bState(a);
   const y=a.y-28+Math.sign(p)*86;
   z.stars=[{x:a.x-side*55,y:y+22,until:elapsed+5},{x:a.x+side*40,y,until:elapsed+5}];
   for(let t=0;t<7;t++){step(a,pitch(p));read(a,t-7,frames,t===6);}
   cast(a,2);read(a,0,frames,true);
   for(let i=1;i<=62;i++){step(a,pitch(p,-side));read(a,i,frames,[6,14,22,30,45,60].includes(i));}
   table['astraea-'+(p<0?'up':'down')]=frames;
  }
  {
   const a=reset('intercept'),frames=[];
   for(let i=0;i<85;i++){
    const angle=pitch(-Math.min(1.56,i*.032),i>=57?-side:side);
    step(a,angle,0,i>=40);read(a,i,frames,[0,24,42,52,56,57,59,64,76].includes(i));
   }
   table['intercept-high']=frames;
  }
  {
   const a=reset('bloom'),frames=[];
   actors[1].x=actors[1].px=a.x+side*380;
   actors[2].x=actors[2].px=a.x+side*470;
   for(let i=0;i<102;i++){
    step(a,pitch(0),i<8?0:i<88?-side:0);
    read(a,i,frames,[0,22,40,47,54,61,68,75,89,101].includes(i));
   }
   table['bloom-back']=frames;
  }
  for(const open of [false,true]){
   const a=reset('tessen'),frames=[];
   const rear=make(0,1,a.x-side*95);actors.push(rear);
   Object.assign(rear,{x:a.x-side*95,px:a.x-side*95,y:a.y,py:a.y,ground:true,dummy:true,hp:2000,protect:0});
   b75bState(a).open=open;cast(a,2);
   for(let i=0;i<=84;i++){
    step(a,pitch(0,-side));read(a,i,frames,[0,9,20,26,31,42,61,72,80].includes(i));
    frames.at(-1).rearHp=rear.hp;
   }
   table['tessen-'+(open?'open':'folded')]=frames;
  }
  return table;
 }finally{b162PaintArm=originalArm;drawWardrobeBoot=originalBoot;b170BeginArms=originalRig;}
}"""


def check_cases(cases, reduced):
    for rows in cases.values():
        for row in rows:
            assert {arm['support'] for arm in row['limbs']} == {False, True}, row
            assert all(math.isfinite(v) for arm in row['limbs']
                       for point in ('shoulder', 'joint', 'hand') for v in arm[point]), row
    def angular_delta(a, b):
        return abs(math.remainder(a-b, math.tau))

    for pitch in ('up', 'down'):
        attack = cases[f'nox-{pitch}']
        hit = next(row for row in attack if row['line'] is not None)
        assert angular_delta(hit['weaponAngle'], hit['line']) < .18, hit
        stopped = cases[f'nox-{pitch}-interrupt']
        assert stopped[-1]['hp'] == stopped[0]['hp'], stopped[-1]
        for rows in (attack, stopped):
            assert min(math.dist(arm['joint'], arm[point]) for row in rows
                       for arm in row['limbs'] for point in ('shoulder', 'hand')) >= 3.99
        stars = cases[f'astraea-{pitch}']
        assert any(row['starGesture'] and math.hypot(*row['starGesture'].values()) > 1 for row in stars)
        assert min(math.dist(arm['joint'], arm[point]) for row in stars for arm in row['limbs']
                   if arm['support'] for point in ('shoulder', 'hand')) >= 5.19
    lifted = cases['intercept-high']
    assert angular_delta(lifted[39]['weaponAngle'], lifted[39]['angle']) < .22, lifted[39]
    for row in lifted:
        assert row['shared'], row
        for arm in row['limbs']:
            socket = row['front' if arm['support'] else 'rear']
            assert math.dist(arm['hand'], (socket['x'], socket['y'])) < .25, row
    if reduced:
        backward = [row for row in cases['bloom-back'] if row['retreat'] > .85]
        assert len(backward) > 50
        assert min(abs(row['boots'][0]['x']-row['boots'][1]['x']) for row in backward) > 5.5
    folded, opened = cases['tessen-folded'], cases['tessen-open']
    assert all(row['rearHp'] == 2000 for row in folded)
    assert opened[45]['rearHp'] == 2000 and opened[-1]['rearHp'] < 2000
    assert all(('followArt', 'b124kUlt') not in map(tuple, row['cues']) for row in folded + opened)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--width', type=int)
    parser.add_argument('--side', type=int, choices=(-1, 1))
    parser.add_argument('--baseline', action='store_true', help='Capture the unmodified reference without candidate assertions')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p, p.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        for viewport in VIEWPORTS:
            if args.width and viewport[0] != args.width:
                continue
            for side in (args.side,) if args.side else (1, -1):
                cases = capture(browser, args.root, viewport, side, True, probe=PROBE)
                key = f'{viewport[0]}-{side:+d}'
                for name, frames in cases.items():
                    snapshots = [row.pop('image') for row in frames if 'image' in row]
                    sheet(args.out / f'{key}-{name}.png', snapshots)
                (args.out / f'{key}.json').write_text(json.dumps(cases), encoding='utf-8')
                if not args.baseline:
                    check_cases(cases, viewport[0] != 1280)
                print(key, len(cases), sum(map(len, cases.values())), 'painted frames', flush=True)


if __name__ == '__main__':
    main()

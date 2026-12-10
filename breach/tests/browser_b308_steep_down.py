"""B308: Parallax steep-down pose — painted frames and joint tracks.

Renders the live engine for Parallax (hero 51) holding a steep downward aim
(0.75 / 1.05 rad below horizontal) on the ground and through a jump/landing,
with fire held, facing both ways. Saves enlarged crops (contact sheets) and a
per-frame JSON of painted joints so baseline and candidate can be compared at
identical ticks:

  python breach/tests/browser_b308_steep_down.py --out /tmp/b308-cand
  python breach/tests/browser_b308_steep_down.py --root /tmp/b308-base --out /tmp/b308-base-out
"""
import argparse
from base64 import b64decode
import json
import math
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b307_transitions import ROOT, sheet
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, select_hero

PROBE = """({prepare,side,low,angles,hero,slug,every,patch})=>{
 const setup=eval(prepare),cases={};
 if(patch)eval(patch);
 const assert=(ok,label)=>{if(!ok)throw Error(label);};
 const aimAt=(a,angle)=>{
  clearInput();mouse.active=true;
  mouse.x=(a.x+Math.cos(angle)*150-camX)*scale;
  mouse.y=(a.y-28+Math.sin(angle)*150-camY)*scale;
 };
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 const tile=document.createElement('canvas');tile.width=300;tile.height=280;
 const crop=tile.getContext('2d'),begin=b170BeginArms;
 let tracked=null,rig=null;
 b170BeginArms=function(a,p){if(a===tracked)rig=p;return begin.apply(this,arguments);};
 const segDist=(p,a,b)=>{const vx=b.x-a.x,vy=b.y-a.y,l=vx*vx+vy*vy||1,t=Math.max(0,Math.min(1,((p.x-a.x)*vx+(p.y-a.y)*vy)/l));return Math.hypot(a.x+vx*t-p.x,a.y+vy*t-p.y);};
 const snap=(a,save)=>{
  tracked=a;rig=null;
  camX=a.x-vw*.50/scale;camY=a.y-vh*.59/scale;shake=0;
  render(1,STEP);
  assert(rig,'drawn actor');
  const arms=armPresentation(a,rig),yaw=rig.b437r?.yaw??rig.flip??a.face;
  const shoulders=[{x:rig.body.lean+yaw*1.5,y:rig.body.sh},{x:arms.ax,y:arms.ay}];
  const painted=B169_WRISTS.get(a)||[];
  const elbows=[arms.rear,arms.front].map((hand,j)=>{
   const joint=painted.find(p=>p.support===(j===1)&&Math.hypot(p.x-hand.x,p.y-hand.y)<.01);
   if(!joint)return null;const sh=shoulders[j];
   return {x:joint.ex,y:joint.ey,upper:Math.hypot(joint.ex-sh.x,joint.ey-sh.y),lower:Math.hypot(joint.ex-hand.x,joint.ey-hand.y)};
  });
  const b=rig.body,head={x:b.headX,y:b.head};
  // Rifle body from butt (x=0) to muzzle in weapon space.
  const butt=rig.point(0,0),tip=rig.point(rig.def.tip);
  const row={i:0,ground:a.ground,y:a.y,vy:a.vy,flash:a.flash,attack:a.attack,reload:a.reload,
   angle:rig.angle,axis:[rig.ux,rig.uy],head,butt,tip,
   hands:[arms.rear,arms.front].map(h=>({x:h.x,y:h.y})),shoulders,elbows,free:!!arms.free,
   body:{lean:b.lean,sh:b.sh,hip:b.hip,hipX:b.hipX,head:b.head,headX:b.headX},
   faceClear:segDist(head,butt,tip),
   rearReach:Math.hypot(arms.rear.x-shoulders[0].x,arms.rear.y-shoulders[0].y),
   buttAboveHead:head.y-butt.y,muzzle:(m=>({x:m.x-a.x,y:m.y-a.y}))(muzzle(a)),x:a.x,vx:a.vx,headLast:b124oHeadLast(a),loco:b.loco?{crouch:b.loco.crouchDelta,land:b.loco.land,move:b.loco.move,brake:b.loco.v?.brake,turn:b.loco.turn}:null,k:typeof b307LocoReturn==='function'?b307LocoReturn(a):null};
  if(save){
   crop.fillStyle='#182638';crop.fillRect(0,0,300,280);
   const k=cv.width/vw*scale;crop.imageSmoothingEnabled=false;
   crop.drawImage(cv,cv.width*.50-75*k,cv.height*.59-112*k,150*k,140*k,0,0,300,280);
   crop.fillStyle='#fff';crop.font='14px monospace';
   crop.fillText(`${a.ground?'G':'A'} f${a.face>0?'+':'-'} ${a.flash>0?'F':''}`,6,272);
   row.image=tile.toDataURL().split(',')[1];
  }
  return row;
 };
 try{
  for(const d of angles){
   const dir=side>0?d:Math.PI-d;
   for(const kind of ['ground','jump']){
    elapsed=35;clearInput();setup({id:slug,side,dist:80,transcend:true});
    platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
    const [a,b,c]=actors;a.level=10;a.ultLock=0;a.arrivalAt=-100;
    place(a,W*.5);place(b,a.x+side*480);place(c,a.x-side*260);
    b.hp=c.hp=99999;
    const frames=[],keys18=new Set();let air=false,landed=0,jumped=false;
    for(let i=0;i<(kind==="jump"?320:150);i++){
     aimAt(a,dir);firing=i>=12;a.ammo=Math.max(a.ammo,2);
     if(kind==='jump'&&i>=40&&!air&&a.ground){edges.add('space');keys.add('space');jumped=true;}
     tick(STEP);
     if(!a.ground)air=true;if(air&&a.ground)landed++;
     // Key frames: every basic launch and the recoil 18 ticks later (0.15 s).
     const fired=!!(B437QA_FLASH.get(a)?.[0]?.at===elapsed);if(fired)keys18.add(i+18);
     const key=fired?'fire':keys18.has(i)?'recoil':null;
     const row=snap(a,i%every===0||!!key);row.i=i;row.fired=fired;row.key=key;
     frames.push(row);
     if(kind==='jump'&&landed>40)break;
    }
    if(kind==='jump')assert(jumped&&air&&landed,'jump and landing '+d);
    cases[kind+'-'+d.toFixed(2)]=frames;
   }
  }
  return cases;
 }finally{b170BeginArms=begin;}
}"""


def summarize(frames):
    def step(a, b):
        return math.hypot(a['x']-b['x'], a['y']-b['y'])
    out = {'frames': len(frames), 'elbow_step': [0, 0], 'elbow_step_at': [None, None], 'hand_step': [0, 0],
           'shoulder_step': 0, 'min_face_clear': None, 'max_butt_above_head': None,
           'min_rear_reach': None, 'over3': [0, 0], 'missing': [0, 0]}
    for i, r in enumerate(frames):
        fc, bh, rr = r['faceClear'], r['buttAboveHead'], r['rearReach']
        out['min_face_clear'] = fc if out['min_face_clear'] is None else min(out['min_face_clear'], fc)
        out['max_butt_above_head'] = bh if out['max_butt_above_head'] is None else max(out['max_butt_above_head'], bh)
        out['min_rear_reach'] = rr if out['min_rear_reach'] is None else min(out['min_rear_reach'], rr)
        for j in (0, 1):
            if r['elbows'][j] is None:
                out['missing'][j] += 1
        if not i:
            continue
        p = frames[i-1]
        out['shoulder_step'] = max(out['shoulder_step'], step(p['shoulders'][0], r['shoulders'][0]))
        for j in (0, 1):
            out['hand_step'][j] = max(out['hand_step'][j], step(p['hands'][j], r['hands'][j]))
            if p['elbows'][j] and r['elbows'][j]:
                s = step(p['elbows'][j], r['elbows'][j])
                if s > 3:
                    out['over3'][j] += 1
                if s > out['elbow_step'][j]:
                    out['elbow_step'][j] = s
                    out['elbow_step_at'][j] = r['i']
    return {k: [round(x, 2) if isinstance(x, float) else x for x in v] if isinstance(v, list)
            else round(v, 2) if isinstance(v, float) else v for k, v in out.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--hero', default='parallax')
    parser.add_argument('--angles', default='0.75,1.05')
    parser.add_argument('--every', type=int, default=6)
    parser.add_argument('--width', type=int, default=1280, choices=(1280, 360, 656),
                        help='viewport as in browser_b299 (360/656 use mobile touch and low quality like the B307 tests)')
    parser.add_argument('--low', action='store_true', help='force reduced motion / low density')
    parser.add_argument('--key-frames', action='store_true', help='also write each fire/recoil frame as its own PNG')
    parser.add_argument('--no-images', action='store_true')
    parser.add_argument('--tiles', action='store_true', help='also write every captured tile as <case>-iNNN.png (before/after sheets)')
    parser.add_argument('--patch', help='experimental JS evaluated in the page before probing (prototype only)')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    angles = [float(x) for x in args.angles.split(',')]
    summary = {}
    with sync_playwright() as playwright, playwright.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        size = {1280: 800, 360: 840, 656: 728}[args.width]
        mobile = args.width != 1280
        low = args.low or mobile
        with serve(args.root) as url, browser.new_context(viewport={'width': args.width, 'height': size},
                                                      is_mobile=mobile, has_touch=mobile) as context:
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, 51)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            for side in (1, -1):
                cases = page.evaluate(PROBE, dict(prepare=PREPARE, side=side, low=low, angles=angles,
                                                  hero=51, slug=args.hero, every=args.every,
                                                  patch=Path(args.patch).read_text() if args.patch else None))
                assert not errors, errors
                for name, frames in cases.items():
                    key = f'{name}{side:+d}'
                    if args.key_frames:
                        for row in frames:
                            if row.get('key') and 'image' in row:
                                (args.out / f"{key}-i{row['i']:03d}-{row['key']}.png").write_bytes(b64decode(row['image']))
                    if args.tiles:
                        for row in frames:
                            if 'image' in row:
                                (args.out / f"{key}-i{row['i']:03d}.png").write_bytes(b64decode(row['image']))
                    images = [row.pop('image') for row in frames if 'image' in row]
                    if images and not args.no_images:
                        sheet(args.out / f'{key}.png', images)
                    (args.out / f'{key}.json').write_text(json.dumps(frames), encoding='utf-8')
                    summary[key] = summarize(frames)
                    print('B308_STEEP', key, json.dumps(summary[key], separators=(',', ':')), flush=True)
    (args.out / 'summary.json').write_text(json.dumps(summary, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()

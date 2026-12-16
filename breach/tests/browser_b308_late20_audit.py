"""B308 late-20 (display 51-70, runtime IDs 50-69) comprehensive-approval evidence probe.

Diagnostic, not an approval. For every hero, both facing sides and one viewport per run
(1280 desktop normal quality; 360/656 mobile touch, low quality + reduced motion like the
B307 tests), the real engine runs the same scripted sequence and the real renderer paints
every tick:
  idle -> forward walk -> backward walk (aim held) -> jump/apex/landing   (one life)
  basic attack held 0.5 s                                                (fresh reset)
  SHIFT / E / Q cast at the enemy (support heroes: S1 at the injured ally) (fresh reset each)
Per tick it records the painted arm joints (B169_WRISTS elbows, arm segment lengths, elbow
step between ticks, hand-to-grip distance), the projectile launch point against the drawn
muzzle, skill results (cast, enemy/ally/self HP change) and the follow-art styles produced.
Key frames are cropped into one sheet per hero and viewport.

  python breach/tests/browser_b308_late20_audit.py --width 1280 --out /tmp/late20
  python breach/tests/browser_b308_late20_audit.py --width 360 --ids 55,66 --out /tmp/late20
  python breach/tests/browser_b308_late20_audit.py --ids 53 --strip 53:skill2:74-98 --out /tmp/late20
"""
import argparse
from base64 import b64decode
from io import BytesIO
import json
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

LATE20 = list(range(50, 70))
SUPPORT_S1_ALLY = {52, 56}  # Morrow rescue flare / Escrow contract target the injured ally

PROBE = """({prepare,id,side,low,allyS1,strips})=>{
 const setup=eval(prepare),slug=HERO[id].id,out={hero:id,slug,name:HERO[id].name,ko:HERO[id].ko,side,phases:{},frames:[],errors:[],strips:[]};
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 let tracked=null,rig=null;const begin=b170BeginArms;
 b170BeginArms=function(a,p){if(a===tracked)rig=p;return begin.apply(this,arguments);};
 const tile=document.createElement('canvas'),tc=tile.getContext('2d');
 // Actor-only ring of the last three sampled ticks (same drawActor call, no extra state), 1.7x.
 const ring=[0,1,2].map(()=>{const c=document.createElement('canvas');c.width=180;c.height=170;return c;});let ringAt=0;
 // Stored peak frames carry a joint overlay (shoulder-elbow-hand, rear red / support cyan) on a 2x copy.
 const keep=c=>{const o=document.createElement('canvas');o.width=360;o.height=340;const g=o.getContext('2d');g.imageSmoothingEnabled=false;g.drawImage(c,0,0,360,340);
  const j=c.joints;if(j)for(const k of [0,1]){const S=j.sh[k],E=j.elbows[k],H=j.hands[k];if(!S||!E||!H)continue;const P=q=>[(90+q.x*1.7)*2,(150+q.y*1.7)*2];
   g.strokeStyle=k?'#4ff4ff':'#ff4f6a';g.lineWidth=2;g.beginPath();g.moveTo(...P(S));g.lineTo(...P(E));g.lineTo(...P(H));g.stroke();for(const q of [S,E,H]){g.fillStyle=g.strokeStyle;g.beginPath();g.arc(...P(q),3.5,0,TAU);g.fill();}}
  return o.toDataURL().split(',')[1];};
 const crop=(cx,cy,ww,wh,ow,oh,label)=>{
  camX=cx-vw*.5/scale;camY=cy-vh*.6/scale;shake=0;
  tracked=null;render(1,STEP);
  const k=cv.width/vw*scale;tile.width=ow;tile.height=oh;tc.imageSmoothingEnabled=false;
  tc.fillStyle='#182638';tc.fillRect(0,0,ow,oh);
  tc.drawImage(cv,cv.width*.5-ww/2*k,cv.height*.6-wh/2*k,ww*k,wh*k,0,0,ow,oh);
  out.frames.push({label,kind:ow>250?'wide':'pose',image:tile.toDataURL().split(',')[1]});
 };
 const pose=(a,label)=>crop(a.x,a.y-34,118,104,204,180,label);
 const wide=(a,b,label)=>crop((a.x+b.x)/2,Math.min(a.y,b.y)-46,420,190,388,176,label);
 const aimAt=(a,p)=>{mouse.active=true;mouse.x=(p.x-camX)*scale;mouse.y=(p.y-camY)*scale;};
 // Painted-arm sample for the tracked actor (same derivation as the B307/B308 followup probes).
 const sample=a=>{
  // Only the tracked actor is painted, off-screen, after the same per-frame presentation update
  // render() runs first (b437rUpdate, frame density); the joints match a full render.
  for(const x of actors)b437rUpdate(x,running&&!paused?STEP:0);visualDensity=frameDensity(fx.length+shots.length);
  tracked=a;rig=null;const rc=ring[ringAt++%3],main=ctx;ctx=rc.getContext('2d');
  try{ctx.setTransform(1,0,0,1,0,0);ctx.fillStyle='#182638';ctx.fillRect(0,0,180,170);ctx.setTransform(1.7,0,0,1.7,90-a.x*1.7,150-a.y*1.7);drawActor(a,1);}finally{ctx=main;}
  rc.joints=null;
  if(!rig)return null;
  let arms=null;try{arms=armPresentation(a,rig);}catch(e){return {noArms:String(e).slice(0,80)};}
  if(!arms||!arms.rear)return {noArms:'none'};
  const yaw=rig.b437r?.yaw??rig.flip??a.face,shoulders=[{x:rig.body.lean+yaw*1.5,y:rig.body.sh},{x:arms.ax,y:arms.ay}];
  const painted=B169_WRISTS.get(a)||[];
  const hands=[arms.rear,arms.front];
  const elbows=hands.map((h,j)=>{if(!h)return null;const p=painted.find(q=>q.support===(j===1)&&Math.hypot(q.x-h.x,q.y-h.y)<.01);if(!p)return null;const s=shoulders[j];return {x:p.ex,y:p.ey,upper:Math.hypot(p.ex-s.x,p.ey-s.y),lower:Math.hypot(p.ex-h.x,p.ey-h.y),reach:Math.hypot(h.x-s.x,h.y-s.y)};});
  const grip=(name,h)=>rig.def&&rig.def[name]&&h?Math.hypot(rig.point(...rig.def[name]).x-h.x,rig.point(...rig.def[name]).y-h.y):null;
  // C3: a bow's draw hand follows the nock along the bow axis, not the fixed rear grip; measure bow hands against
  // the bow grip (point 19) and the live nock (rig.bowNock) instead of def.rear/def.front.
  const bowGrip=rig.b205Bow?[arms.rear?Math.hypot(rig.point(rig.bowNock).x-arms.rear.x,rig.point(rig.bowNock).y-arms.rear.y):null,arms.front?Math.hypot(rig.point(19).x-arms.front.x,rig.point(19).y-arms.front.y):null]:null;
  const finite=[...hands.flatMap(h=>h?[h.x,h.y]:[]),...elbows.flatMap(e=>e?[e.x,e.y,e.upper,e.lower]:[])].every(Number.isFinite);
  rc.joints={sh:shoulders,hands:hands.map(h=>h&&{x:h.x,y:h.y}),elbows:elbows.map(e=>e&&{x:e.x,y:e.y})};
  return {sh:shoulders,free:!!arms.free,hands:hands.map(h=>h?{x:h.x,y:h.y}:null),elbows,finite,painted:painted.length,
   grip:bowGrip||(arms.free||a.reload>0?[null,null]:[grip('rear',hands[0]),grip('front',hands[1])])};
 };
 const track=(name,a)=>{const z={ticks:0,missing:[0,0],painted0:0,elbowStep:[0,0],elbowStepAt:[null,null],handAtPeak:[0,0],over6:[0,0],pop:[0,0],popAt:[null,null],flip:[0,0],flipAt:[null,null],upper:[1e9,0],lower:[1e9,0],grip:0,nonFinite:0,noArms:0,last:null,peak:null};out.phases[name]=z;let want=null;
  return t=>{const s=sample(a);z.ticks++;if(!s){z.noArms++;return;}if(s.noArms){z.noArms++;return;}if(!s.finite)z.nonFinite++;if(!s.painted)z.painted0++;
   const st=()=>({attack:+(a.attack||0).toFixed(3),cast:a.castTime>0?a.castKind:-1,castQ:a.castTime>0&&a.castDur>0?+(1-a.castTime/a.castDur).toFixed(3):null,reload:+(a.reload||0).toFixed(3),ground:!!a.ground,vx:Math.round(a.vx||0),face:a.face,knock:+(a.knock||0).toFixed(3)});
   // C3: record when and in what state the shortest segment happens, and a per-tick joint trace inside strip windows.
   s.elbows.forEach((e,j)=>{if(!e)return;const m=Math.min(e.upper,e.lower);if(!z.minSeg||m<z.minSeg.seg)z.minSeg={seg:+m.toFixed(2),t,arm:j,upper:+e.upper.toFixed(2),lower:+e.lower.toFixed(2),sh:[+s.sh[j].x.toFixed(2),+s.sh[j].y.toFixed(2)],el:[+e.x.toFixed(2),+e.y.toFixed(2)],hand:[+s.hands[j].x.toFixed(2),+s.hands[j].y.toFixed(2)],state:st()};});
   {const win=strips&&strips[name];if(win&&t>=win[0]&&t<=win[1])(out.trace=out.trace||[]).push({phase:name,t,state:st(),arms:s.elbows.map((e,j)=>e&&{sh:[+s.sh[j].x.toFixed(2),+s.sh[j].y.toFixed(2)],el:[+e.x.toFixed(2),+e.y.toFixed(2)],hand:[+s.hands[j].x.toFixed(2),+s.hands[j].y.toFixed(2)],upper:+e.upper.toFixed(2),lower:+e.lower.toFixed(2)})});}
   s.elbows.forEach((e,j)=>{if(!e){if(s.hands[j]&&s.painted)z.missing[j]++;return;}z.upper[0]=Math.min(z.upper[0],e.upper);z.upper[1]=Math.max(z.upper[1],e.upper);z.lower[0]=Math.min(z.lower[0],e.lower);z.lower[1]=Math.max(z.lower[1],e.lower);
    const p=z.last?.elbows?.[j],ph=z.last?.hands?.[j],h=s.hands[j],sh=s.sh[j],psh=z.last?.sh?.[j];
    if(p&&ph&&h){const d=Math.hypot(e.x-p.x,e.y-p.y),hd=Math.hypot(h.x-ph.x,h.y-ph.y);if(d>6)z.over6[j]++;if(d>8&&d>2.5*hd+3){z.pop[j]++;z.popAt[j]=t;}
     // Elbow branch flip: the elbow jumps (>6 px) across the shoulder-hand line while the hand
     // barely moves. A still elbow beside a folded wrist that circles the shoulder is not a flip.
     const side=(H,E,S)=>{const vx=H.x-S.x,vy=H.y-S.y,l=Math.hypot(vx,vy)||1;return (vx*(E.y-S.y)-vy*(E.x-S.x))/l;},s0=side(ph,p,psh),s1=side(h,e,sh);
     if(Math.sign(s0)!==Math.sign(s1)&&Math.abs(s0)>2&&Math.abs(s1)>2&&hd<4&&d>6){z.flip[j]++;z.flipAt[j]=t;}
     if(d>z.elbowStep[j]){z.elbowStep[j]=d;z.elbowStepAt[j]=t;z.handAtPeak[j]=+hd.toFixed(2);if(d>6){z.peak={t,arm:j,step:+d.toFixed(2),hand:+hd.toFixed(2),frames:[ring[(ringAt+1)%3],ring[(ringAt+2)%3]].map(keep)};want=z.peak;}}}});
   if(want&&want.t===t-1){want.frames.push(keep(ring[(ringAt+2)%3]));want=null;}
   // Consecutive-frame strip (actor only, joint overlay) for a requested tick window.
   const win=strips&&strips[name];if(win&&t>=win[0]&&t<=win[1])out.strips.push({phase:name,t,image:keep(ring[(ringAt+2)%3])});
   for(const g of s.grip)if(g!==null&&g>z.grip)z.grip=g;z.last=s;};
 };
 const tick1=(a,fn)=>{tick(STEP);fn&&fn();};
 const reset=()=>{
  elapsed=35;clearInput();setup({id:slug,side,dist:300,transcend:false});
  platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
  const [a,b,c]=actors;a.level=5;a.ultLock=0;a.arrivalAt=-100;a.mutations=[0,0];a.cool=[0,0,0,0,0];a.ult=100;
  place(a,W*.45);place(b,a.x+side*300);b.dummy=true;b.protect=0;b.hp=2000;
  place(c,a.x-side*90);c.dummy=true;c.protect=0;c.hp=maxHP(c)*.5;
  for(const x of actors)x.locomotion=makeLocomotion(x);
  return [a,b,c];
 };
 const guard=(name,fn)=>{try{fn();}catch(e){out.errors.push(name+': '+String(e&&e.stack||e).slice(0,300));}};
 // 1. Locomotion (aim held at the enemy).
 guard('move',()=>{
  const [a,b]=reset(),t=track('move',a),aim={x:b.x,y:b.y-28};
  for(let i=0;i<30;i++){clearInput();aimAt(a,aim);tick1(a,()=>t(i));}pose(a,'idle');
  for(let i=0;i<48;i++){clearInput();aimAt(a,aim);keys.add(side>0?'d':'a');tick1(a,()=>t(30+i));if(i===40)pose(a,'forward');}
  for(let i=0;i<48;i++){clearInput();aimAt(a,{x:a.x+side*300,y:a.y-28});keys.add(side>0?'a':'d');tick1(a,()=>t(78+i));if(i===40)pose(a,'backward');}
  let air=false,apex=null,landed=0;
  for(let i=0;i<150;i++){clearInput();aimAt(a,{x:a.x+side*300,y:a.y-28});if(i===4){edges.add('space');keys.add('space');}
   tick1(a,()=>t(126+i));if(!a.ground)air=true;if(air&&!apex&&a.vy>=0&&!a.ground){apex=1;pose(a,'apex');}if(air&&a.ground){landed++;if(landed===3)pose(a,'land');}if(landed>20)break;}
  out.jump={air,landed:landed>0};
 });
 // 2. Basic attack held for 0.5 s.
 guard('basic',()=>{
  const [a,b]=reset(),t=track('basic',a),aim={x:b.x,y:b.y-28},hp0=b.hp,seen=new Set();let first=null,origin=null,spawned=0;
  for(let i=0;i<60;i++){
   clearInput();aimAt(a,aim);firing=true;const before=shots.length;tick(STEP);firing=false;if(shots.length>before)spawned+=shots.length-before;
   if(shots.length>before&&origin===null){const s=shots[shots.length-1],m=muzzle(a);origin=+Math.hypot((s.launchX??s.x)-m.x,(s.launchY??s.y)-m.y).toFixed(2);}
   if(first===null&&(a.attack>0||a.flash>0)){first=i;}
   t(i);for(const f of fx)if((f.owner===a.id||f.hero===a.hero)&&(f.style||f.kind))seen.add(f.style||f.kind);
   if(first!==null&&(i===first+1||i===first+12))pose(a,i===first+1?'basic':'basic+0.1');
  }
  for(let i=0;i<60;i++){clearInput();tick(STEP);}
  out.basic={first,launchVsMuzzle:origin,shots:spawned,enemyDamage:+(hp0-b.hp).toFixed(1),styles:[...seen]};
 });
 // 3. Skills.
 out.skills=[];
 for(const k of [0,1,2])guard('skill'+k,()=>{
  const [a,b,c]=reset(),t=track('skill'+k,a),target=k===0&&allyS1?c:b,p={x:target.x,y:target.y-28};
  for(let i=0;i<6;i++){clearInput();aimAt(a,p);tick(STEP);}
  const hb=b.hp,hc=c.hp,ha=a.hp,seen=new Set();
  a.qaCastPoint=p;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);syncFacing(a);a.cool[k]=0;if(k===2)a.ult=100;
  let ok=false,primed=false;
  // Q runs in the ultimate-lab prepared resource state (same priming as b294UltimateStudy).
  if(k===2){primed=true;a.tenthCharge=3;a.tenthUntil=elapsed+8;if(id===60)Object.assign(b75bState(a),{runes:3,lastRune:1});if(id===61)for(let i=0;i<3;i++)b75bBlood(a);if(id===62)b75bState(a).stars=[{x:p.x-80,y:722,until:elapsed+7},{x:p.x+80,y:722,until:elapsed+7}];if(id===64)b132State(a).n=3;}
  try{ok=!!skill(a,k);}finally{}
  const keyTicks=k===2?[6,40]:[6,30];
  for(let i=0;i<=150;i++){clearInput();aimAt(a,p);tick(STEP);if(i>=1)a.qaCastPoint=null;t(i);
   for(const f of fx)if((f.owner===a.id||f.hero===a.hero)&&(f.style||f.kind))seen.add(f.style||f.kind);
   for(const f of heroFields)if(f.owner===a)seen.add('field:'+f.type);
   if(keyTicks.includes(i))wide(a,target,['S','E','Q'][k]+' +'+(i/120).toFixed(2)+'s');
   if(i===keyTicks[0])pose(a,['S','E','Q'][k]+' pose');}
  a.qaCastPoint=null;
  out.skills.push({k,cast:ok,primed,enemy:+(hb-b.hp).toFixed(1),ally:+(c.hp-hc).toFixed(1),self:+(a.hp-ha).toFixed(1),styles:[...seen].slice(0,14)});
 });
 b170BeginArms=begin;
 for(const z of Object.values(out.phases)){delete z.last;if(z.peak){out.peaks=out.peaks||[];out.peaks.push({phase:Object.keys(out.phases).find(k=>out.phases[k]===z),...z.peak});delete z.peak;}z.elbowStep=z.elbowStep.map(v=>+v.toFixed(2));z.upper=z.upper.map(v=>+v.toFixed(2));z.lower=z.lower.map(v=>+v.toFixed(2));z.grip=+z.grip.toFixed(2);}
 return out;
}"""


def sheet(path, rows, title):
    tiles = [[(f['label'], Image.open(BytesIO(b64decode(f['image']))).convert('RGB')) for f in r[1]] for r in rows]
    width = max(sum(t.width + 4 for _, t in row) for row in tiles) + 90
    height = 22 + sum(max(t.height for _, t in row) + 14 for row in tiles)
    canvas = Image.new('RGB', (width, height), '#10161f')
    draw = ImageDraw.Draw(canvas)
    draw.text((6, 5), title, fill='#ffd27a')
    y = 22
    for (name, _), row in zip(rows, tiles):
        h = max(t.height for _, t in row)
        draw.text((4, y + h // 2), name, fill='#9fe3ff')
        x = 90
        for label, t in row:
            canvas.paste(t, (x, y + 12))
            draw.text((x + 2, y), label, fill='white')
            x += t.width + 4
        y += h + 14
    canvas.save(path, quality=84)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--width', type=int, default=1280, choices=(1280, 360, 656))
    parser.add_argument('--ids', help='comma-separated runtime IDs (default 50-69)')
    parser.add_argument('--strip', action='append', default=[],
                        help='consecutive frames: ID:PHASE:FROM-TO (phase move/basic/skill0-2), repeatable')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    ids = [int(x) for x in args.ids.split(',')] if args.ids else LATE20
    size = {1280: 800, 360: 840, 656: 728}[args.width]
    mobile = args.width != 1280
    report = {}
    with sync_playwright() as playwright, playwright.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(args.root) as url, browser.new_context(viewport={'width': args.width, 'height': size},
                                                      is_mobile=mobile, has_touch=mobile) as context:
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, ids[0])
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            for hid in ids:
                rows = []
                for side in (1, -1):
                    wins = {ph: [int(x) for x in rng.split('-')] for h, ph, rng in (z.split(':') for z in args.strip) if int(h) == hid}
                    r = page.evaluate(PROBE, dict(prepare=PREPARE, id=hid, side=side, low=mobile, allyS1=hid in SUPPORT_S1_ALLY, strips=wins))
                    frames = r.pop('frames')
                    by_phase = {}
                    for f in r.pop('strips'):
                        by_phase.setdefault(f['phase'], []).append(f)
                    for ph, fs in by_phase.items():
                        imgs = [Image.open(BytesIO(b64decode(f['image']))).convert('RGB').resize((180, 170)) for f in fs]
                        img = Image.new('RGB', (184 * len(imgs), 186), '#10161f')
                        d = ImageDraw.Draw(img)
                        for i, (f, t) in enumerate(zip(fs, imgs)):
                            img.paste(t, (i * 184, 16))
                            d.text((i * 184 + 2, 2), f"t{f['t']}", fill='#ffd27a')
                        img.save(args.out / f"strip-{hid:02d}-{r['slug']}-{args.width}{side:+d}-{ph}.png")
                    for pk in r.pop('peaks', []):
                        strip = [Image.open(BytesIO(b64decode(f))).convert('RGB') for f in pk.pop('frames')]
                        img = Image.new('RGB', (360 * len(strip) + 4 * (len(strip) - 1), 356), '#10161f')
                        d = ImageDraw.Draw(img)
                        for i, t in enumerate(strip):
                            img.paste(t, (i * 364, 16))
                        d.text((2, 2), f"{hid} {r['slug']} {pk['phase']} t{pk['t']-1}..{pk['t']+1} arm{pk['arm']} elbow {pk['step']}px hand {pk['hand']}px", fill='#ffd27a')
                        img.save(args.out / f"peak-{hid:02d}-{r['slug']}-{args.width}{side:+d}-{pk['phase']}.png")
                        r.setdefault('peak_list', []).append(pk)
                    rows.append((f'{side:+d} poses', [f for f in frames if f['kind'] == 'pose']))
                    rows.append((f'{side:+d} skills', [f for f in frames if f['kind'] == 'wide']))
                    report[f'{hid}{side:+d}'] = r
                    print('LATE20', args.width, hid, side, r['slug'], 'errors', len(r['errors']),
                          json.dumps({k: {'miss': v['missing'], 'step': v['elbowStep'], 'over6': v['over6'], 'grip': v['grip'], 'noArms': v['noArms']}
                                      for k, v in r['phases'].items()}, separators=(',', ':')), flush=True)
                name = report[f'{hid}+1']['slug']
                sheet(args.out / f'{hid:02d}-{name}-{args.width}.jpg', rows, f'{hid} {name} @{args.width} ({"mobile low" if mobile else "desktop normal"})')
            assert not errors, errors
    (args.out / f'late20-{args.width}.json').write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()

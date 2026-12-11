"""B309 Parallax FX audit (diagnostic, no runtime change, not an approval).

Consecutive real-engine frames of Parallax's basic fire, observation shot, the three E variants
(range / heavy / stride) and the ultimate, from the owner view and the enemy view, plus the same
basic fire / signature shot / ultimate for the other long-range riflemen (Vantage, Monolith, Volt)
for cross-hero comparison. Crossing tiers 1/2 come from browser_b308_parallax_audit.py.

Each frame also records an "FX footprint": the share of the frame's pixels that change when the
caster's FX and projectiles are removed from the same frame (a size/visual-weight indicator,
not a quality grade), and the live FX styles owned by the caster.

  python breach/tests/browser_b309_parallax_fx.py --width 1280 --out <dir>
"""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_b309_ring_audit import load
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

# (label, runtime id, action, mutations, target distance, ticks at 1/120 s)
CASES = [
    ('parallax basic', 51, 'B', [0, 0], 420, (1, 3, 6, 10, 16, 26)),
    ('parallax S observe', 51, 'S', [0, 0], 420, (1, 3, 6, 10, 16, 40)),
    ('parallax E range', 51, 'E', [0, 0], 520, (1, 3, 6, 10, 16, 30)),
    ('parallax E heavy', 51, 'E', [0, 1], 520, (1, 3, 6, 10, 16, 30)),
    ('parallax E stride', 51, 'E', [0, 2], 520, (1, 3, 6, 10, 16, 30)),
    ('parallax Q', 51, 'Q', [0, 0], 520, (1, 4, 8, 14, 24, 44)),
    ('vantage basic', 12, 'B', [0, 0], 420, (1, 3, 6, 10, 16, 26)),
    ('vantage Q', 12, 'Q', [0, 0], 520, (1, 4, 8, 14, 24, 44)),
    ('monolith basic', 59, 'B', [0, 0], 420, (1, 3, 6, 10, 16, 26)),
    ('monolith Q', 59, 'Q', [0, 0], 520, (1, 4, 8, 14, 24, 44)),
    ('volt basic', 4, 'B', [0, 0], 420, (1, 3, 6, 10, 16, 26)),
    ('volt Q', 4, 'Q', [0, 0], 520, (1, 4, 8, 14, 24, 44)),
]

PROBE = """({prepare,id,action,mutations,dist,ticks,side,low})=>{
 const setup=eval(prepare),out={frames:[]};
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 elapsed=35;clearInput();setup({id:HERO[id].id,side,dist,transcend:false});platforms=[{x:0,y:750,w:W}];walls=[];
 reduceMotion=low;visualDensity=low?2:0;
 const [a,b,c]=actors;a.level=10;a.ultLock=0;a.arrivalAt=-100;a.mutations=mutations;a.cool=[0,0,0,0,0];a.ult=100;
 place(a,W*.4);place(b,a.x+side*dist);b.dummy=true;b.protect=0;b.hp=3000;place(c,a.x-side*300);
 for(const x of actors)x.locomotion=makeLocomotion(x);
 const aim=()=>Math.atan2(b.y-28-(a.y-28),b.x-a.x);
 const hold=()=>{clearInput();mouse.active=true;mouse.x=(b.x-camX)*scale;mouse.y=(b.y-28-camY)*scale;};
 for(let i=0;i<20;i++){hold();tick(STEP);}
 if(id===51&&action==='E'){tenthGain(a);tenthGain(a);if(mutations[1]!==2){a.angle=aim();syncFacing(a);skill(a,0);for(let i=0;i<50;i++){hold();tick(STEP);simulateShots(STEP);}a.cool=[0,0,0,0,0];}}
 const tile=document.createElement('canvas'),tc=tile.getContext('2d'),scratch=document.createElement('canvas'),sc=scratch.getContext('2d');
 const ww=Math.min(dist+260,vw/scale*.98),wh=230,mx=(a.x+b.x)/2,my=a.y;
 const paint=(view)=>{camX=mx-vw*.5/scale;camY=my-vh*.62/scale;shake=0;const keep=me,run=running;me=view;running=false;try{render(1,STEP);}finally{me=keep;running=run;}
  const k=cv.width/vw*scale,sx=cv.width*.5-ww/2*k,sy=cv.height*.62-(wh-50)*k,sw=ww*k,sh=wh*k;return [sx,sy,sw,sh];};
 const grab=(r)=>{scratch.width=Math.round(r[2]);scratch.height=Math.round(r[3]);sc.drawImage(cv,r[0],r[1],r[2],r[3],0,0,scratch.width,scratch.height);return sc.getImageData(0,0,scratch.width,scratch.height).data;};
 const shot=(view,label)=>{
  const r=paint(view),full=grab(r);
  tile.width=Math.round(ww*1.6);tile.height=Math.round(wh*1.6);tc.imageSmoothingEnabled=true;tc.drawImage(cv,r[0],r[1],r[2],r[3],0,0,tile.width,tile.height);
  const image=tile.toDataURL('image/png').split(',')[1];
  const F=fx,S=shots;fx=fx.filter(f=>f.owner!==a.id&&f.team!==a.team||f.kind==='damage'||f.kind==='text');shots=shots.filter(s=>s.a!==a);paint(view);const bare=grab(r);fx=F;shots=S;
  let changed=0;for(let i=0;i<full.length;i+=4)if(Math.abs(full[i]-bare[i])+Math.abs(full[i+1]-bare[i+1])+Math.abs(full[i+2]-bare[i+2])>60)changed++;
  return {label,image,footprint:+(100*changed/(full.length/4)).toFixed(2),styles:[...new Set(F.filter(f=>f.owner===a.id&&f.life>0).map(f=>f.style||f.kind))]};};
 const k=action==='B'?-1:'SEQ'.indexOf(action),hp=b.hp;
 a.angle=aim();syncFacing(a);
 if(k>=0){a.qaCastPoint={x:b.x,y:b.y-28};out.ok=!!skill(a,k);}else out.ok=true;
 for(let i=0;i<=Math.max(...ticks);i++){
  hold();if(k<0)firing=i<2;tick(STEP);simulateShots(STEP);firing=false;a.qaCastPoint=null;
  if(ticks.includes(i)){out.frames.push(shot(a,'owner t'+i));out.frames.push(shot(b,'enemy t'+i));}
 }
 out.damage=+(hp-b.hp).toFixed(1);out.ko=HERO[id].ko;return out;}"""


def sheet(path, title, rows, shrink=.42):
    tw, th = rows[0][1][0][1].size
    tw, th = int(tw * shrink), int(th * shrink)
    cols = max(len(r[1]) for r in rows)
    img = Image.new('RGB', (cols * (tw + 4) + 4, 22 + len(rows) * (th + 32)), '#10161f')
    d = ImageDraw.Draw(img)
    d.text((4, 4), title, fill='#ffd27a')
    y = 22
    for label, row in rows:
        d.text((4, y), label, fill='#9fe3ff')
        for i, (cap, t) in enumerate(row):
            x = 4 + i * (tw + 4)
            d.text((x + 2, y + 14), cap, fill='white')
            img.paste(t.resize((tw, th), Image.LANCZOS), (x, y + 28))
        y += th + 32
    img.save(path, quality=74)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--width', type=int, default=1280, choices=(1280, 360, 656))
    parser.add_argument('--low', action='store_true', help='1280 only: low quality + reduced motion')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    low = args.width != 1280 or args.low
    tag = f"{args.width}{'-low' if low else ''}"
    size = {1280: 800, 360: 840, 656: 728}[args.width]
    mobile = args.width != 1280
    report, rows_by_hero = {}, {}
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(args.root) as url, browser.new_context(viewport={'width': args.width, 'height': size},
                                                        is_mobile=mobile, has_touch=mobile) as context:
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, 0)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            for label, hid, action, muts, dist, ticks in CASES:
                for side in (1, -1):
                    r = page.evaluate(PROBE, dict(prepare=PREPARE, id=hid, action=action, mutations=muts, dist=dist,
                                                  ticks=list(ticks), side=side, low=low))
                    frames = r.pop('frames')
                    report[f'{label} {side:+d}'] = {'ok': r['ok'], 'damage': r['damage'],
                                                    'footprint': [[f['label'], f['footprint']] for f in frames],
                                                    'styles': sorted({s for f in frames for s in f['styles']})}
                    peak = max(f['footprint'] for f in frames)
                    print('PRX', tag, label, side, 'ok', r['ok'], 'dmg', r['damage'], 'peak footprint %', peak, flush=True)
                    group = label.split()[0]
                    for view in ('owner', 'enemy'):
                        rows_by_hero.setdefault(group, []).append(
                            (f'{label} side {side:+d} {view} view',
                             [(f"{f['label']} fx {f['footprint']}%", load(f['image'])) for f in frames if f['label'].startswith(view)]))
            assert not errors, errors
    for group, rows in rows_by_hero.items():
        sheet(args.out / f'prx-{group}-{tag}.jpg',
              f'B309 Parallax FX audit @{tag}: {group} - rows action/side/view, columns ticks (1/120 s); fx% = pixels changed by the caster FX + projectiles',
              rows)
    key = [row for rows in rows_by_hero.values() for row in rows if 'side +1 owner' in row[0]]
    sheet(args.out / f'prx-key-{tag}.jpg', f'B309 Parallax vs riflemen @{tag}: side +1 owner view, consecutive ticks; fx% = pixels changed by caster FX + projectiles', key, .45)
    (args.out / f'prx-{tag}.json').write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()

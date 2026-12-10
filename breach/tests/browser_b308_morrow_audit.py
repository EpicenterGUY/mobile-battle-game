"""B308: Morrow rescue audit on the live renderer (no runtime change).

Same scenarios for Morrow and its comparison supports (Suture, Escrow), on any checkout
(current branch, the breach-b307-morrow-rescue candidate, ...):
  select   - three injured allies: 60% at the aim point, 35% 80 px away (inside 110),
             20% 170 px away (outside); who is helped, by how much, with which cue
  cover    - one 40% ally behind a wall between the support and the ally
  selfhit  - the support is knocked and damaged 0.1 s after the cast
  route    - the helped ally walks toward the support (escape) vs is knocked away by an enemy
Records ally/enemy HP over 3 s, follow-art styles, and owner-view frames.

  python breach/tests/browser_b308_morrow_audit.py --hero morrow --out /tmp/b308-morrow
  python breach/tests/browser_b308_morrow_audit.py --hero morrow --root <candidate checkout> --tag candidate --out ...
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

PROBE = """({prepare,slug,side,low,keys,only})=>{
 const setup=eval(prepare),out={};
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 const ally=(a,x,ratio)=>{const b=make(0,a.team,x);actors.push(b);place(b,x);Object.assign(b,{dummy:true,protect:0,arrivalAt:-100});b.hp=maxHP(b)*ratio;return b;};
 const tile=document.createElement('canvas'),tc=tile.getContext('2d');
 const frame=(a,cx,label)=>{
  camX=cx-vw*.5/scale;camY=a.y-vh*.62/scale;shake=0;render(1,STEP);
  const k=cv.width/vw*scale,ww=Math.min(420,vw/scale*.98),wh=200;
  tile.width=Math.round(ww*2);tile.height=Math.round(wh*2);tc.imageSmoothingEnabled=false;
  tc.drawImage(cv,cv.width*.5-ww/2*k,cv.height*.62-(wh-40)*k,ww*k,wh*k,0,0,tile.width,tile.height);
  return {label,image:tile.toDataURL().split(',')[1]};
 };
 const styles=a=>[...new Set(fx.filter(f=>f.owner===a.id&&f.life>0).map(f=>f.style||f.kind).filter(Boolean))];
 const reset=()=>{
  elapsed=35;clearInput();setup({id:slug,side,dist:400,transcend:false});
  platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
  const [a,b,c]=actors;a.level=5;a.ultLock=0;a.arrivalAt=-100;a.mutations=[0,0];
  place(a,W*.4);b.dummy=true;b.protect=0;place(b,a.x+side*520);c.hp=maxHP(c);place(c,a.x-side*500);c.dummy=true;
  for(const x of actors)x.locomotion=makeLocomotion(x);
  return [a,b];
 };
 const run=(name,build,afterCast)=>{
  if(only&&!only.includes(name))return;
  const [a,b]=reset(),ctx=build(a,b),hp0=ctx.allies.map(x=>x.hp);
  a.qaCastPoint={x:ctx.point.x,y:ctx.point.y};a.angle=Math.atan2(ctx.point.y-(a.y-28),ctx.point.x-a.x);syncFacing(a);
  const ok=skill(a,0);const frames=[],seen=new Set(),log=[];
  for(let i=0;i<=360;i++){
   if(afterCast)afterCast(a,b,ctx,i);
   tick(STEP);
   for(const s of styles(a))seen.add(s);
   const t=+(i*STEP).toFixed(2);
   if((keys||[2,36,120,240,360]).includes(i)){frames.push(frame(a,(a.x+ctx.point.x)/2,`${name} +${t}s`));log.push({t,hp:ctx.allies.map((x,j)=>+(x.hp-hp0[j]).toFixed(1)),self:+(a.hp/maxHP(a)).toFixed(2),styles:styles(a)});}
  }
  a.qaCastPoint=null;
  out[name]={cast:ok,healed:ctx.allies.map((x,j)=>+(x.hp-hp0[j]).toFixed(1)),labels:ctx.labels,styles:[...seen],log,frames};
 };
 // 1. Selection among three injured allies.
 run('select',(a)=>{const P=a.x+side*200;const A=ally(a,P,.6),B=ally(a,P+side*80,.35),C=ally(a,P+side*170,.2);return {allies:[A,B,C],labels:['60% at point','35% +80','20% +170 (outside)'],point:{x:P,y:722}};});
 // 2. Ally behind a wall.
 run('cover',(a)=>{const P=a.x+side*200;walls=[{x:a.x+side*110-5,y:640,w:10,h:110,hp:500,team:a.team,id:71}];const A=ally(a,P,.4);return {allies:[A],labels:['40% behind wall'],point:{x:P,y:722}};});
 // 3. Self hit right after the cast.
 run('selfhit',(a)=>{const P=a.x+side*200;const A=ally(a,P,.4);return {allies:[A],labels:['40% at point'],point:{x:P,y:722}};},
  (a,b,ctx,i)=>{if(i===12){hit(b,a,25,-side*180,0,{x:a.x+side*20,y:a.y-28});a.knock=Math.max(a.knock,.35);}});
 // 3b. (B308) Self hit after the rescue tag landed (0.4 s), while the patient walks back.
 run('selfhit-tagged',(a)=>{const P=a.x+side*260;const A=ally(a,P,.4);return {allies:[A],labels:['40% walks back, support hit at +0.4s'],point:{x:P,y:722}};},
  (a,b,ctx,i)=>{const A=ctx.allies[0];if(i===48){hit(b,a,25,-side*180,0,{x:a.x+side*20,y:a.y-28});a.knock=Math.max(a.knock,.35);}if(i>20&&Math.abs(A.x-a.x)>30){A.x-=side*2.2;A.px=A.x;A.face=-side;}});
 run('lighthit-tagged',(a)=>{const P=a.x+side*260;const A=ally(a,P,.4);return {allies:[A],labels:['40% walks back, light hit at +0.4s'],point:{x:P,y:722}};},
  (a,b,ctx,i)=>{const A=ctx.allies[0];if(i===48)hit(b,a,4,0,0,{x:a.x+side*20,y:a.y-28});if(i>20&&Math.abs(A.x-a.x)>30){A.x-=side*2.2;A.px=A.x;A.face=-side;}});
 // 4. Escape route: the helped ally walks toward the support...
 run('route-walk',(a)=>{const P=a.x+side*260;const A=ally(a,P,.4);return {allies:[A],labels:['40% walks back'],point:{x:P,y:722}};},
  (a,b,ctx,i)=>{const A=ctx.allies[0];if(i>20&&Math.abs(A.x-a.x)>30){A.x-=side*2.2;A.px=A.x;A.face=-side;}});
 // ...or is knocked away by an enemy (counterplay).
 run('route-pushed',(a)=>{const P=a.x+side*260;const A=ally(a,P,.4);return {allies:[A],labels:['40% knocked away'],point:{x:P,y:722}};},
  (a,b,ctx,i)=>{const A=ctx.allies[0];if(i===30){hit(b,A,10,side*420,-120,{x:A.x-side*10,y:A.y-28});A.knock=.5;}});
 return out;
}"""


def sheet(path, frames, title):
    tiles = [(f['label'], Image.open(BytesIO(b64decode(f['image']))).convert('RGB')) for f in frames]
    w, h = max(t.width for _, t in tiles), max(t.height for _, t in tiles) + 18
    cols = 5
    canvas = Image.new('RGB', (w * cols, 24 + ((len(tiles) + cols - 1) // cols) * h), '#10161f')
    draw = ImageDraw.Draw(canvas)
    draw.text((6, 6), title, fill='#ffd27a')
    for i, (label, tile) in enumerate(tiles):
        x, y = (i % cols) * w, 24 + (i // cols) * h
        canvas.paste(tile, (x, y + 16))
        draw.text((x + 4, y + 2), label, fill='white')
    canvas.save(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--hero', default='morrow', choices=('morrow', 'suture', 'escrow'))
    parser.add_argument('--tag', default='current')
    parser.add_argument('--keys', help='comma-separated tick indices to capture (120 per second), default 2,36,120,240,360')
    parser.add_argument('--only', help='comma-separated scenario names')
    parser.add_argument('--width', type=int, default=1280, choices=(1280, 360))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    ids = {'morrow': 52, 'suture': 41, 'escrow': None}
    mobile = args.width != 1280
    with sync_playwright() as playwright, playwright.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(args.root) as url, browser.new_context(viewport={'width': args.width, 'height': 800 if not mobile else 840},
                                                      is_mobile=mobile, has_touch=mobile) as context:
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, 52)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            result = page.evaluate(PROBE, dict(prepare=PREPARE, slug=args.hero, side=1, low=mobile,
                                                        keys=[int(k) for k in args.keys.split(',')] if args.keys else None,
                                                        only=args.only.split(',') if args.only else None))
            assert not errors, errors
    tag = f'{args.hero}-{args.tag}-{args.width}'
    frames = [f for r in result.values() for f in r.pop('frames')]
    sheet(args.out / f'{tag}.png', frames, f'{args.hero} ({args.tag}, {args.width}) select / cover / selfhit / selfhit-tagged / lighthit-tagged / route-walk / route-pushed')
    (args.out / f'{tag}.json').write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding='utf-8')
    for name, r in result.items():
        print(name, 'cast', r['cast'], 'healed', dict(zip(r['labels'], r['healed'])), 'styles', r['styles'][:8])


if __name__ == '__main__':
    main()

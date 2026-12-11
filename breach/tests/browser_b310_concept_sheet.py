"""B310 concept sketch sheets for Barrage / Seraph / Updraft (proposal only, NOT runtime and NOT an approval).

Real engine scene (caster, enemy 200 px ahead, 50% ally 120 px ahead between them), real S/E/Q cast with level 5 and no
variants. Pass 1 records every damage area the cast really produces (team edge cue: position, radius, tick). Pass 2 replays
the same cast; at three key ticks per cast (tell / hit / after) it paints:
  - the current engine frame,
  - option 1 and option 2 sketches: the same frame with the cast's own FX removed (team edges and damage labels kept)
    and the sketch drawn in world space from tests/b310_concept_sketches.js using only real positions, radii and timing.
Hit, damage, range and timing are untouched (sketches do not run game logic).

  python breach/tests/browser_b310_concept_sheet.py --out <dir> [--width 1280|360] [--only 21,2,31]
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

SKETCH = (Path(__file__).with_name('b310_concept_sketches.js')).read_text(encoding='utf-8')

# Sheet labels are ASCII (the image font has no Hangul); option names: Barrage 1 착탄 말뚝·낙하 포탄 / 2 연막 포격, Seraph 1 빛기둥·깃털 칼 /
# 2 날개 펼침, Updraft 1 상승 기류 기둥 / 2 돌풍 띠.
# runtime id -> (name, per cast: (tell, hit, after) ticks at 1/120 s, lingering lift zone for Updraft)
CASES = {
    21: ('Barrage barrage', {'S': (30, 54, 140), 'E': (20, 39, 125), 'Q': (30, 95, 225)}),
    2: ('Seraph seraph', {'S': (1, 12, 90), 'E': (1, 12, 90), 'Q': (18, 38, 230)}),
    31: ('Updraft updraft', {'S': (1, 7, 90), 'E': (1, 7, 110), 'Q': (16, 28, 200)}),
}
NAMES = {
    21: ('opt1 impact stake + falling shell', 'opt2 smoke barrage'),
    2: ('opt1 light pillar + feather blades', 'opt2 wing spread'),
    31: ('opt1 updraft columns', 'opt2 gust bands'),
}

PROBE = """({prepare,sketch,id,cast,ticks,low,pass})=>{
 const setup=eval(prepare);if(!window.B310){eval(sketch);const orig=b79bArt;b79bArt=function(f){if(f.style==='b310Sketch'){window.B310(f.art);return true;}return orig(f);};}
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 elapsed=35;clearInput();setup({id:HERO[id].id,side:1,dist:200,transcend:false});platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
 const [a,b,c]=actors;a.level=5;a.ultLock=0;a.arrivalAt=-100;a.mutations=[0,0];a.cool=[0,0,0,0,0];a.ult=100;
 place(a,W*.45);place(b,a.x+200);b.dummy=true;b.protect=0;b.hp=2000;place(c,a.x+120);c.dummy=true;c.protect=0;c.hp=maxHP(c)*.5;
 for(const x of actors)x.locomotion=makeLocomotion(x);
 const ax=a.x,ay=a.y-28,k='SEQ'.indexOf(cast),p={x:b.x,y:b.y-28};
 for(let i=0;i<6;i++){clearInput();tick(STEP);}
 a.qaCastPoint=p;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);syncFacing(a);const face=a.face;const seen=new Set(fx);const ok=!!skill(a,k);
 const zone=id===31?(cast==='S'?{x:ax,y:ay,r:115,until:3}:cast==='E'?{x:p.x,y:p.y,r:105,until:5}:{x:p.x,y:p.y,r:145,until:5}):null;
 const areas=[],frames=[],tile=document.createElement('canvas'),tc=tile.getContext('2d'),cx=ax+190,cy=a.y-60;
 const paint=()=>{const run=running;running=false;try{camX=cx-vw*.5/scale;camY=cy-vh*.6/scale;shake=0;render(1,STEP);}finally{running=run;}};
 const crop=label=>{const ww=600,wh=300,ow=400,oh=200,s=cv.width/vw*scale;tile.width=ow;tile.height=oh;tc.imageSmoothingEnabled=false;
  tc.fillStyle='#182638';tc.fillRect(0,0,ow,oh);tc.drawImage(cv,cv.width*.5-ww/2*s,cv.height*.6-wh/2*s,ww*s,wh*s,0,0,ow,oh);return {label,image:tile.toDataURL().split(',')[1]};};
 for(let i=0;i<=Math.max(...ticks,200);i++){
  for(const f of fx)if(!seen.has(f)){seen.add(f);if((f.kind==='b88Contact'||f.kind==='followArt'&&f.style==='b183Mark')&&f.owner===a.id&&f.r>40&&!areas.some(q=>q.t===i&&Math.abs(q.x-f.x)<1&&Math.abs(q.r-f.r)<1))areas.push({t:i,x:f.x,y:f.y,r:f.r});}
  if(pass===2&&ticks.includes(i)){
   paint();frames.push(crop('t'+i+' current'));
   for(const variant of [1,2]){const F=fx,H=heroFields;fx=F.filter(f=>f.kind==='b88Contact'||f.damageTarget!==undefined);heroFields=[];const D=b77bDrawFields;b77bDrawFields=()=>{};
    fx.push({kind:'followArt',style:'b310Sketch',hero:id,team:a.team,owner:a.id,x:p.x,y:p.y,r:150,angle:0,life:1,max:1,vx:0,vy:0,color:HERO[id].color,
     art:{hero:id,variant,now:i,areas:window.B310_AREAS,ax,ay,face,low,team:a.team,kind:cast,zone}});
    try{paint();}finally{fx=F;heroFields=H;b77bDrawFields=D;}frames.push(crop('t'+i+' option '+variant));}
  }
  clearInput();tick(STEP);if(i===0)a.qaCastPoint=null;
  if(pass===1&&i>=200)break;}
 return {ok,areas,frames};}"""


def sheet(path, title, rows, shrink):
    tw, th = rows[0][1][0][1].size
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
            img.paste(t, (x, y + 28))
        y += th + 32
    if shrink != 1:
        img = img.resize((int(img.width * shrink), int(img.height * shrink)), Image.LANCZOS)
    img.save(path, quality=80)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root', type=Path, default=ROOT)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--width', type=int, default=1280, choices=(1280, 360))
    ap.add_argument('--only', help='comma-separated runtime IDs (21,2,31)')
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    ids = [int(x) for x in args.only.split(',')] if args.only else list(CASES)
    low = args.width == 360
    tag = f"{args.width}{'-low' if low else ''}"
    summary = {}
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(args.root) as url, browser.new_context(viewport={'width': args.width, 'height': 800 if not low else 840},
                                                       is_mobile=low, has_touch=low) as context:
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, 0)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            for hid in ids:
                name, casts = CASES[hid]
                rows = []
                for cast, ticks in casts.items():
                    arg = dict(prepare=PREPARE, sketch=SKETCH, id=hid, cast=cast, ticks=list(ticks), low=low)
                    first = page.evaluate(PROBE, {**arg, 'pass': 1})
                    page.evaluate('a=>{window.B310_AREAS=a;}', first['areas'])
                    second = page.evaluate(PROBE, {**arg, 'pass': 2})
                    assert first['areas'] == second['areas'], 'cast not deterministic'
                    summary[f'{hid + 1}-{cast}'] = {'ok': first['ok'], 'areas': [{**a, 'sec': round(a['t'] / 120, 3)} for a in first['areas']]}
                    fr = second['frames']
                    tl, hi, af = ticks
                    labels = ('current', NAMES[hid][0], NAMES[hid][1])
                    row = [(f't{hi} current (engine)', load(fr[3]['image']))]
                    for v in (1, 2):
                        row += [(f't{t} {labels[v]} {ph}', load(fr[j * 3 + v]['image'])) for j, (t, ph) in enumerate(zip(ticks, ('tell', 'hit', 'after')))]
                    rows.append((f'{hid + 1} {name} {cast}  areas ' + ', '.join(f"{a['t']/120:.2f}s r{a['r']:.0f}" for a in first['areas']), row))
                sheet(args.out / f'b310-concept-{hid + 1:02d}-{name.split()[1]}-{tag}.jpg',
                      f'B310 concept sketch (proposal, not runtime) {hid + 1} {name} @{tag}: current engine frame, then option 1 and 2 '
                      'over the same real cast (own FX and Updraft lift-field art removed, team edges and damage labels kept)', rows, .9 if low else .8)
                print('SHEET', hid + 1, name, tag, flush=True)
            assert not errors, errors
    (args.out / f'b310-concept-areas-{tag}.json').write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()

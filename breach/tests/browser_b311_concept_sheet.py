"""B311 concept sketch sheets for Lattice / Relaya / Nexus (proposal only, NOT runtime and NOT an approval).

Real engine scene (caster, enemy 200 px ahead, 50% ally 120 px ahead between them), real S/E/Q cast with level 5 and no
variants. Lattice E/Q and Relaya E first cast the real S (lattice point / relay link), Nexus E/Q first deploy the real drone,
then the cast is made. Pass 1 records every damage area the cast really produces (team edge cue: position, radius, tick). Pass 2 replays
the same cast; at three key ticks per cast (tell / hit / after) it paints:
  - the current engine frame,
  - option 1 and option 2 sketches: the same frame with the cast's own FX removed (team edges and damage labels kept)
    and the sketch drawn in world space from tests/b310_concept_sketches.js using only real positions, radii and timing.
Hit, damage, range and timing are untouched (sketches do not run game logic).

  python breach/tests/browser_b311_concept_sheet.py --out <dir> [--width 1280|360] [--only 32,29,20]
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

SKETCH = (Path(__file__).with_name('b311_concept_sketches.js')).read_text(encoding='utf-8')

# Sheet labels are ASCII (the image font has no Hangul); option names: Lattice 1 격자 빔 벽 / 2 격자 그물, Relaya 1 중계 리본 /
# 2 중계 탑, Nexus 1 명령 경로 / 2 드론 편대.
# runtime id -> (name, per cast: (tell, hit, after) ticks at 1/120 s)
CASES = {
    32: ('Lattice lattice', {'S': (1, 8, 60), 'E': (1, 10, 70), 'Q': (14, 30, 140)}),
    29: ('Relaya relaya', {'S': (1, 8, 60), 'E': (1, 8, 60), 'Q': (12, 26, 124)}),
    20: ('Nexus nexus', {'S': (1, 30, 90), 'E': (1, 20, 60), 'Q': (1, 8, 60)}),
}
NAMES = {
    32: ('opt1 lattice beam walls', 'opt2 lattice net'),
    29: ('opt1 relay ribbon', 'opt2 relay towers'),
    20: ('opt1 command route', 'opt2 drone flight'),
}

PROBE = """({prepare,sketch,id,cast,ticks,low,pass})=>{
 const setup=eval(prepare);if(!window.B311){eval(sketch);const orig=b79bArt;b79bArt=function(f){if(f.style==='b311Sketch'){window.B311(f.art);return true;}return orig(f);};}
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 elapsed=35;clearInput();setup({id:HERO[id].id,side:1,dist:200,transcend:false});platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
 const [a,b,c]=actors;a.level=5;a.ultLock=0;a.arrivalAt=-100;a.mutations=[0,0];a.cool=[0,0,0,0,0];a.ult=100;
 place(a,W*.45);place(b,a.x+200);b.dummy=true;b.protect=0;b.hp=2000;place(c,a.x+120);c.dummy=true;c.protect=0;c.hp=maxHP(c)*.5;
 for(const x of actors)x.locomotion=makeLocomotion(x);
 const ax=a.x,ay=a.y-28,k='SEQ'.indexOf(cast),p={x:b.x,y:b.y-28};
 for(let i=0;i<6;i++){clearInput();tick(STEP);}
 // Real prerequisite cast (S): lattice point at the target, relay link to the ally, drone short of the target (Nexus E) or at it.
 const pre=(id===32&&cast!=='S')||(id===29&&cast==='E')||(id===20&&cast!=='S');
 if(pre){const q=id===20&&cast==='E'?{x:a.x+80,y:a.y-70}:p;a.qaCastPoint=q;a.angle=Math.atan2(q.y-(a.y-28),q.x-a.x);syncFacing(a);skill(a,0);
  for(let i=0;i<40;i++){clearInput();tick(STEP);a.qaCastPoint=null;}a.cool=[0,0,0,0,0];a.ult=100;a.ultLock=0;a.actionLock=0;a.castTime=0;}
 const snap=()=>{const D=heroFields.find(f=>f.owner===a&&f.type==='drone'&&f.t>0);return {ally:{x:c.x,y:c.y-28},enemy:{x:b.x,y:b.y-28},caster:{x:a.x,y:a.y-28},
  lattice:a.lattice&&a.lattice.until>elapsed?{x:a.lattice.x,y:a.lattice.y,r:a.lattice.r}:null,link:a.linkPoint&&a.linkPoint.until>elapsed?{x:a.linkPoint.x,y:a.linkPoint.y}:null,
  drone:D?{x:D.x,y:D.y,r:D.r,medical:!!D.medical,charge:D.charge||0,dest:D.destination?{x:D.destination.x,y:D.destination.y}:null,route:(D.b292Route||[]).map(q=>({x:q.x,y:q.y}))}:null};};
 a.qaCastPoint=p;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);syncFacing(a);const face=a.face;const seen=new Set(fx);const ok=!!skill(a,k);
 const areas=[],cues=[],frames=[],tile=document.createElement('canvas'),tc=tile.getContext('2d'),cx=ax+190,cy=a.y-60;
 const paint=()=>{const run=running;running=false;try{camX=cx-vw*.5/scale;camY=cy-vh*.6/scale;shake=0;render(1,STEP);}finally{running=run;}};
 const crop=label=>{const ww=600,wh=300,ow=400,oh=200,s=cv.width/vw*scale;tile.width=ow;tile.height=oh;tc.imageSmoothingEnabled=false;
  tc.fillStyle='#182638';tc.fillRect(0,0,ow,oh);tc.drawImage(cv,cv.width*.5-ww/2*s,cv.height*.6-wh/2*s,ww*s,wh*s,0,0,ow,oh);return {label,image:tile.toDataURL().split(',')[1]};};
 for(let i=0;i<=Math.max(...ticks,200);i++){
  for(const f of fx)if(!seen.has(f)){seen.add(f);if(f.kind==='b88Contact'&&f.owner===a.id&&f.r>40&&!areas.some(q=>q.t===i&&Math.abs(q.x-f.x)<1&&Math.abs(q.r-f.r)<1))areas.push({t:i,x:f.x,y:f.y,r:f.r});if(f.kind==='followArt'&&f.owner===a.id&&['b77bGrid','b242NexusCommand'].includes(f.style))cues.push({t:i,style:f.style,x:f.x,y:f.y,r:f.r,angle:f.angle||0});}
  if(pass===2&&ticks.includes(i)){
   paint();frames.push(crop('t'+i+' current'));
   const state=snap();for(const variant of [1,2]){const F=fx,H=heroFields,L=a.lattice,K=a.linkPoint;fx=F.filter(f=>f.kind==='b88Contact'||f.damageTarget!==undefined);heroFields=[];a.lattice=null;a.linkPoint=null;const D=b77bDrawFields;b77bDrawFields=()=>{};
    fx.push({kind:'followArt',style:'b311Sketch',hero:id,team:a.team,owner:a.id,x:p.x,y:p.y,r:150,angle:0,life:1,max:1,vx:0,vy:0,color:HERO[id].color,
     art:{hero:id,variant,now:i,areas:window.B311_AREAS,cues,ax,ay,face,low,team:a.team,kind:cast,state}});
    try{paint();}finally{fx=F;heroFields=H;a.lattice=L;a.linkPoint=K;b77bDrawFields=D;}frames.push(crop('t'+i+' option '+variant));}
  }
  clearInput();tick(STEP);if(i===0)a.qaCastPoint=null;
  if(pass===1&&i>=200)break;}
 return {ok,areas,cues,frames};}"""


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
    ap.add_argument('--only', help='comma-separated runtime IDs (32,29,20)')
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
                    page.evaluate('a=>{window.B311_AREAS=a;}', first['areas'])
                    second = page.evaluate(PROBE, {**arg, 'pass': 2})
                    assert first['areas'] == second['areas'], 'cast not deterministic'
                    summary[f'{hid + 1}-{cast}'] = {'ok': first['ok'], 'areas': [{**a, 'sec': round(a['t'] / 120, 3)} for a in first['areas']], 'cues': first['cues']}
                    fr = second['frames']
                    tl, hi, af = ticks
                    labels = ('current', NAMES[hid][0], NAMES[hid][1])
                    row = [(f't{hi} current (engine)', load(fr[3]['image']))]
                    for v in (1, 2):
                        row += [(f't{t} {labels[v]} {ph}', load(fr[j * 3 + v]['image'])) for j, (t, ph) in enumerate(zip(ticks, ('tell', 'hit', 'after')))]
                    rows.append((f'{hid + 1} {name} {cast}  areas ' + ', '.join(f"{a['t']/120:.2f}s r{a['r']:.0f}" for a in first['areas']), row))
                sheet(args.out / f'b311-concept-{hid + 1:02d}-{name.split()[1]}-{tag}.jpg',
                      f'B311 concept sketch (proposal, not runtime) {hid + 1} {name} @{tag}: current engine frame, then option 1 and 2 '
                      'over the same real cast (own FX, fields, lattice/link state art removed; team edges and damage labels kept)', rows, .9 if low else .8)
                print('SHEET', hid + 1, name, tag, flush=True)
            assert not errors, errors
    (args.out / f'b311-concept-areas-{tag}.json').write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()

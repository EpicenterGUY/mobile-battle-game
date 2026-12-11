"""B312c Trigon Q concept sheets: option 1 (crystal convergence) vs option 2 (refraction chain), consecutive frames over a
real cast (proposal only, NOT runtime and NOT an approval).

Real engine scene as browser_b312_concept_sheet.py: Trigon, enemy 200 px ahead, 50% ally 120 px ahead; two real prisms
(S at the enemy, S above the gap) then the real Q. Pass 1 records the real Q links (b262Ult beams: nodes, half-width) and
their tick. Pass 2 replays the cast with the REAL game camera (the caster's own view, so a spire or shard that leaves the
top of the screen is visibly cut; off-canvas area is painted dark red) and paints consecutive frames from the tell to the
after-beat at ticks relative to the real hit tick (1/120 s):
  row 1 - the current runtime of --root (B312c: interim, rainbow removed; B312d: option 1 implemented),
  row 2 - option 1 sketch, row 3 - option 2 sketch: the same frame with Trigon's own Q art removed (the shared team edge on
          the real link, prisms, characters and damage labels kept) and tests/b312c_trigon_q_sketches.js drawn in world
          space from the real links only.
Hit, damage, range and timing are untouched (sketches run no game logic).

  python breach/tests/browser_b312c_trigon_q_sheet.py --out <dir> [--width 1280|360] [--side 1|-1]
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

SKETCH = (Path(__file__).with_name('b312c_trigon_q_sketches.js')).read_text(encoding='utf-8')
REL = (-36, -26, -18, -10, 0, 6, 14, 24, 36, 54)

PROBE = """({prepare,sketch,side,low,pass,th,rel})=>{
 const setup=eval(prepare);if(!window.B312C){eval(sketch);const orig=b79bArt;b79bArt=function(f){if(f.style==='b312cSketch'){window.B312C(f.art);return true;}return orig(f);};}
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 elapsed=35;clearInput();setup({id:HERO[41].id,side,dist:200,transcend:false});platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
 const [a,b,c]=actors;a.level=5;a.ultLock=0;a.arrivalAt=-100;a.mutations=[0,0];a.cool=[0,0,0,0,0];a.ult=100;
 place(a,W*.45);place(b,a.x+side*200);b.dummy=true;b.protect=0;b.hp=2000;place(c,a.x+side*120);c.dummy=true;c.protect=0;c.hp=maxHP(c)*.5;
 for(const x of actors)x.locomotion=makeLocomotion(x);
 const ax=a.x,ay=a.y-28,p={x:b.x,y:b.y-28};
 for(let i=0;i<6;i++){clearInput();tick(STEP);}
 const reset=()=>{a.cool=[0,0,0,0,0];a.ult=100;a.ultLock=0;a.actionLock=0;a.castTime=0;a.dash=0;a.vx=0;a.vy=0;};
 const cast0=(q,kk)=>{a.qaCastPoint=q;a.angle=Math.atan2(q.y-(a.y-28),q.x-a.x);syncFacing(a);skill(a,kk);for(let i=0;i<40;i++){clearInput();tick(STEP);a.qaCastPoint=null;}reset();};
 cast0(p,0);cast0({x:ax+side*110,y:ay-120},0);place(a,ax);
 a.qaCastPoint=p;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);syncFacing(a);const seen=new Set(fx);const ok=!!skill(a,2);
 const links=[];let hitTick=-1;const frames=[],hp0=b.hp;
 const OWN=f=>f.hero===41&&f.kind==='followArt'&&['b286PrismNode','b288PrismHit','b312After'].includes(f.style);
 const tile=document.createElement('canvas'),tc=tile.getContext('2d');
 const paint=()=>{const run=running;running=false;try{camX=clamp(a.x-vw/scale*.5,0,Math.max(0,W-vw/scale));camY=verticalCamera(a.y);shake=0;render(1,STEP);}finally{running=run;}};
 const crop=(label)=>{const s=cv.width/vw,box=window.B312C_BOX;const sx=(box.x0-camX)*scale*s,sy=(box.y0-camY)*scale*s,sw=(box.x1-box.x0)*scale*s,sh=(box.y1-box.y0)*scale*s,ow=Math.round(sw),oh=Math.round(sh);
  tile.width=ow;tile.height=oh;tc.fillStyle='#3a1820';tc.fillRect(0,0,ow,oh);const cx0=Math.max(0,sx),cy0=Math.max(0,sy),cx1=Math.min(cv.width,sx+sw),cy1=Math.min(cv.height,sy+sh);
  if(cx1>cx0&&cy1>cy0)tc.drawImage(cv,cx0,cy0,cx1-cx0,cy1-cy0,cx0-sx,cy0-sy,cx1-cx0,cy1-cy0);return {label,image:tile.toDataURL('image/png').split(',')[1],cut:sy<0};};
 const want=new Set(rel.map(r=>th+r));
 for(let i=0;i<=Math.max(140,th+60);i++){
  for(const f of fx)if(!seen.has(f)){seen.add(f);if(f.kind==='beam'&&f.b262Ult){if(hitTick<0)hitTick=i;if(i===hitTick)links.push({x:f.x,y:f.y,x2:f.x2,y2:f.y2,r:f.b66PrismRadius});}}
  if(pass===2&&want.has(i)){
   if(!window.B312C_BOX){const L=window.B312C_LINKS,xs=L.flatMap(l=>[l.x,l.x2]),ys=L.flatMap(l=>[l.y,l.y2]);const x0=Math.min(...xs,a.x)-70,x1=Math.max(...xs,a.x)+70;window.B312C_BOX={x0,x1,y0:Math.min(...ys)-90,y1:752+18};}
   paint();frames.push(crop('t'+(i-th)+' current'));
   for(const variant of [1,2]){const F=fx,band=b312TrigonBand;fx=F.filter(f=>!OWN(f));b312TrigonBand=g=>g.b262Ult?true:band(g);
    fx.push({kind:'followArt',style:'b312cSketch',hero:41,team:a.team,owner:a.id,x:p.x,y:p.y,r:150,angle:0,life:1,max:1,vx:0,vy:0,color:HERO[41].color,
     art:{variant,now:i,th,links:window.B312C_LINKS,floor:750,low,team:a.team}});
    try{paint();}finally{fx=F;b312TrigonBand=band;}frames.push(crop('t'+(i-th)+' option '+variant));}
  }
  clearInput();tick(STEP);if(i===0)a.qaCastPoint=null;}
 return {ok,links,hitTick,frames,damage:+(hp0-b.hp).toFixed(1)};}"""


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root', type=Path, default=ROOT)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--width', type=int, default=1280, choices=(1280, 360))
    ap.add_argument('--side', type=int, default=1, choices=(1, -1))
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    low = args.width == 360
    tag = f"{args.width}{'-low' if low else ''}{'-left' if args.side < 0 else ''}"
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
            arg = dict(prepare=PREPARE, sketch=SKETCH, side=args.side, low=low, rel=list(REL))
            first = page.evaluate(PROBE, {**arg, 'pass': 1, 'th': 0})
            assert first['ok'] and first['hitTick'] > 0 and len(first['links']) >= 2, first
            page.evaluate('L=>{window.B312C_LINKS=L;window.B312C_BOX=null;}', first['links'])
            second = page.evaluate(PROBE, {**arg, 'pass': 2, 'th': first['hitTick']})
            assert second['links'] == first['links'] and second['damage'] == first['damage'], 'cast not deterministic'
            assert not errors, errors
    fr = second['frames']
    tiles = [load(f['image']) for f in fr]
    tw, th = tiles[0].size
    rows = (('current runtime of --root (B312d: option 1 implemented)', 0), ('option 1 crystal convergence', 1), ('option 2 refraction chain', 2))
    img = Image.new('RGB', (len(REL) * (tw + 4) + 4, 24 + len(rows) * (th + 30)), '#10161f')
    d = ImageDraw.Draw(img)
    d.text((4, 4), f'B312c Trigon Q concept rows 2-3 (sketch overlays on the runtime) @{tag}: real cast, real camera; hit tick {first["hitTick"]} '
           f'(1/120 s after cast), links r {first["links"][0]["r"]}, damage {first["damage"]}; columns = ticks from the real hit', fill='#ffd27a')
    y = 24
    for label, k in rows:
        d.text((4, y), label, fill='#9fe3ff')
        for j, rel in enumerate(REL):
            x = 4 + j * (tw + 4)
            d.text((x + 2, y + 12), f'{rel:+d}t ({rel / 120:+.2f}s)' + (' HIT' if rel == 0 else ''), fill='white')
            img.paste(tiles[j * 3 + k], (x, y + 26))
        y += th + 30
    shrink = .9 if low else .62
    img = img.resize((int(img.width * shrink), int(img.height * shrink)), Image.LANCZOS)
    img.save(args.out / f'b312c-trigon-q-options-{tag}.jpg', quality=82)
    (args.out / f'b312c-trigon-q-options-{tag}.json').write_text(json.dumps(
        {'hitTick': first['hitTick'], 'links': first['links'], 'damage': first['damage'], 'cut_top': any(f['cut'] for f in fr)}, indent=1), encoding='utf-8')
    print('SHEET', tag, 'hit', first['hitTick'], 'damage', first['damage'], flush=True)


if __name__ == '__main__':
    main()

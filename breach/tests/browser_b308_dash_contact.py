"""B308 P2: shared dash-strike contact boundary (b88ContactCue) before/after evidence.

A dash strike (startDashStrike -> dashStrikeTick) runs area() every tick. Before B308 P2 each
call left one team-coloured contact boundary, so the dash path filled with 25-47 stacked
crescents. The fix keeps one boundary per strike that rides with the striker.

Two parts, both on the real engine:
  --survey   all 70 heroes: basic (0.5 s held) and S/E/Q at a dummy 300 px away; counts the
             contact boundaries pushed, the most alive at once and the enemy damage. With
             --reference the candidate must match the reference damage and cast results for every
             cast, and every cast must keep at most 3 live boundaries.
  frames     the dash casts found by the survey, both facing sides, ally view and enemy view
             (me = caster / me = target), three moments of the dash, reference vs candidate.
             1280 is desktop normal quality; 360/656 are mobile touch, low quality + reduced motion.

  python breach/tests/browser_b308_dash_contact.py --survey --reference <baseline checkout> --out /tmp/p2
  python breach/tests/browser_b308_dash_contact.py --width 360 --reference <baseline checkout> --out /tmp/p2
"""
import argparse
from base64 import b64decode
from contextlib import ExitStack
from io import BytesIO
import json
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

# Runtime ID, skill index (0 S, 1 E, 2 Q): the casts whose dash strike stacked boundaries.
DASH_CASTS = [(1, 1), (3, 0), (16, 0), (16, 2), (22, 0), (33, 0), (38, 0), (50, 0), (54, 1), (67, 0)]
TICKS = (3, 12, 24)
SUPPORT_S1_ALLY = {52, 56}

COMMON = """
 const setup=eval(prepare),slug=HERO[id].id;
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 const aimAt=(a,p)=>{mouse.active=true;mouse.x=(p.x-camX)*scale;mouse.y=(p.y-camY)*scale;};
 const reset=()=>{elapsed=35;clearInput();setup({id:slug,side,dist:300,transcend:false});
  platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
  const [a,b,c]=actors;a.level=5;a.ultLock=0;a.arrivalAt=-100;a.mutations=[0,0];a.cool=[0,0,0,0,0];a.ult=100;
  place(a,W*.45);place(b,a.x+side*300);b.dummy=true;b.protect=0;b.hp=2000;
  place(c,a.x-side*90);c.dummy=true;c.protect=0;c.hp=maxHP(c)*.5;
  for(const x of actors)x.locomotion=makeLocomotion(x);return [a,b,c];};
 // Same prepared ultimate state as the ultimate lab / late-20 audit.
 const cast=(a,k,p)=>{a.qaCastPoint=p;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);syncFacing(a);a.cool[k]=0;if(k===2)a.ult=100;
  if(k===2){a.tenthCharge=3;a.tenthUntil=elapsed+8;if(id===60)Object.assign(b75bState(a),{runes:3,lastRune:1});if(id===61)for(let i=0;i<3;i++)b75bBlood(a);if(id===62)b75bState(a).stars=[{x:p.x-80,y:722,until:elapsed+7},{x:p.x+80,y:722,until:elapsed+7}];if(id===64)b132State(a).n=3;}
  return !!skill(a,k);};
 const live=a=>fx.filter(f=>f.kind==='b88Contact'&&f.owner===a.id&&f.life>0).length;
"""

SURVEY = """({prepare,id,side,low,ally})=>{""" + COMMON + """
 const out={id,slug,casts:{}},C=b88ContactCue;let log=null;
 b88ContactCue=function(a){const n=fx.length,r=C.apply(this,arguments);if(log&&a===log.a&&fx.length>n)log.pushed++;return r;};
 const watch=(name,a,b,hp0,run)=>{log={a,pushed:0,alive:0};run(()=>{log.alive=Math.max(log.alive,live(a));});
  out.casts[name]={pushed:log.pushed,alive:log.alive,enemy:+(hp0-b.hp).toFixed(1)};log=null;};
 try{
  {const [a,b]=reset(),aim={x:b.x,y:b.y-28};watch('basic',a,b,b.hp,step=>{
   for(let i=0;i<60;i++){clearInput();aimAt(a,aim);firing=true;tick(STEP);firing=false;step();}
   for(let i=0;i<60;i++){clearInput();tick(STEP);step();}});}
  for(const k of [0,1,2]){const [a,b,c]=reset(),target=k===0&&ally?c:b,p={x:target.x,y:target.y-28};
   for(let i=0;i<6;i++){clearInput();aimAt(a,p);tick(STEP);}
   watch('SEQ'[k],a,b,b.hp,step=>{out.casts['SEQ'[k]+'cast']=cast(a,k,p);step();
    for(let i=0;i<=200;i++){clearInput();aimAt(a,p);tick(STEP);if(i>=1)a.qaCastPoint=null;step();}a.qaCastPoint=null;});}
 }finally{b88ContactCue=C;}
 return out;}"""

FRAMES = """({prepare,id,k,side,low,ticks})=>{""" + COMMON + """
 const tile=document.createElement('canvas'),tc=tile.getContext('2d'),out={id,slug,k,frames:[],live:[]};
 const crop=(cx,cy,view,label)=>{const ww=430,wh=200,ow=344,oh=160,saved=me;me=view;
  try{camX=cx-vw*.5/scale;camY=cy-vh*.6/scale;shake=0;render(1,STEP);}finally{me=saved;}
  const s=cv.width/vw*scale;tile.width=ow;tile.height=oh;tc.imageSmoothingEnabled=false;tc.fillStyle='#182638';tc.fillRect(0,0,ow,oh);
  tc.drawImage(cv,cv.width*.5-ww/2*s,cv.height*.6-wh/2*s,ww*s,wh*s,0,0,ow,oh);out.frames.push({label,image:tile.toDataURL().split(',')[1]});};
 for(const view of ['ally','enemy']){
  const [a,b]=reset(),p={x:b.x,y:b.y-28},cx=a.x+side*150;
  for(let i=0;i<6;i++){clearInput();aimAt(a,p);tick(STEP);}
  out.cast=cast(a,k,p);
  for(let i=0;i<=Math.max(...ticks);i++){clearInput();aimAt(a,p);tick(STEP);if(i>=1)a.qaCastPoint=null;
   if(ticks.includes(i)){out.live.push(live(a));crop(cx,a.y-40,view==='ally'?a:b,view+' t'+i);}}
  a.qaCastPoint=null;}
 return out;}"""


def open_page(browser, stack, root, width):
    size = {1280: 800, 360: 840, 656: 728}[width]
    mobile = width != 1280
    url = stack.enter_context(serve(root))
    context = stack.enter_context(browser.new_context(viewport={'width': width, 'height': size}, is_mobile=mobile, has_touch=mobile))
    page = context.new_page()
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.add_init_script(FREEZE_LOOP)
    page.goto(url)
    select_hero(page, 0)
    page.evaluate(OBSERVE)
    page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
    return page, errors


def survey(args, pages):
    report = {}
    for name, (page, _) in pages.items():
        report[name] = [page.evaluate(SURVEY, dict(prepare=PREPARE, id=i, side=1, low=False, ally=i in SUPPORT_S1_ALLY))
                        for i in range(70)]
    cand = report['candidate']
    worst = [(r['id'], r['slug'], c, v['alive']) for r in cand for c, v in r['casts'].items()
             if isinstance(v, dict) and v['alive'] > 3]
    changed = []
    if 'reference' in report:
        for ref, new in zip(report['reference'], cand):
            for c, v in ref['casts'].items():
                w = new['casts'][c]
                if isinstance(v, dict):
                    if v['enemy'] != w['enemy']:
                        changed.append((ref['id'], ref['slug'], c, 'enemy', v['enemy'], w['enemy']))
                    if (v['pushed'], v['alive']) != (w['pushed'], w['alive']):
                        print('CUE', ref['id'], ref['slug'], c, 'pushed', v['pushed'], '->', w['pushed'],
                              'alive', v['alive'], '->', w['alive'], flush=True)
                elif v != w:
                    changed.append((ref['id'], ref['slug'], c, 'cast', v, w))
    (args.out / 'dash-contact-survey.json').write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding='utf-8')
    print('SURVEY casts with >3 live boundaries:', worst, flush=True)
    print('SURVEY damage/cast changes vs reference:', changed, flush=True)
    assert not worst, worst
    assert not changed, changed


def frames(args, pages):
    font_row = 16
    summary = {}
    for hid, k in DASH_CASTS:
        rows = []
        for side in (1, -1):
            runs = {name: page.evaluate(FRAMES, dict(prepare=PREPARE, id=hid, k=k, side=side, low=args.width != 1280, ticks=list(TICKS)))
                    for name, (page, _) in pages.items()}
            for view in range(2):
                row = []
                for name in pages:
                    r = runs[name]
                    for j in range(len(TICKS)):
                        f = r['frames'][view * len(TICKS) + j]
                        row.append((f"{name[:4]} {f['label']} live {r['live'][view * len(TICKS) + j]}",
                                    Image.open(BytesIO(b64decode(f['image']))).convert('RGB')))
                rows.append((f"side {side:+d} {['ally', 'enemy'][view]} view", row))
            slug = runs['candidate']['slug']
            summary[f'{hid}-{"SEQ"[k]}{side:+d}'] = {n: {'cast': r['cast'], 'live': r['live']} for n, r in runs.items()}
        tw, th = rows[0][1][0][1].size
        cols = len(rows[0][1])
        img = Image.new('RGB', (cols * (tw + 4) + 4, 20 + len(rows) * (th + font_row + 18)), '#10161f')
        d = ImageDraw.Draw(img)
        d.text((4, 3), f"{hid} {slug} {'SEQ'[k]} dash contact @{args.width} "
                       f"({'mobile low' if args.width != 1280 else 'desktop normal'}) - left: reference, right: candidate", fill='#ffd27a')
        y = 20
        for label, row in rows:
            d.text((4, y), label, fill='#9fe3ff')
            for i, (cap, t) in enumerate(row):
                x = 4 + i * (tw + 4)
                d.text((x + 2, y + font_row), cap, fill='white')
                img.paste(t, (x, y + font_row + 14))
            y += th + font_row + 18
        img.save(args.out / f'dash-{hid:02d}-{slug}-{"SEQ"[k]}-{args.width}.jpg', quality=82)
        print('FRAMES', args.width, hid, slug, 'SEQ'[k], json.dumps({n: r['live'] for n, r in runs.items()}), flush=True)
    (args.out / f'dash-contact-frames-{args.width}.json').write_text(json.dumps(summary, indent=1), encoding='utf-8')
    for key, v in summary.items():
        assert v['candidate']['cast'], key
        assert max(v['candidate']['live']) <= 1, (key, v['candidate']['live'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--reference', type=Path, help='baseline checkout (before P2)')
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--width', type=int, default=1280, choices=(1280, 360, 656))
    parser.add_argument('--survey', action='store_true')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright, playwright.chromium.launch(executable_path='/usr/bin/chromium') as browser, ExitStack() as stack:
        pages = {}
        if args.reference:
            pages['reference'] = open_page(browser, stack, args.reference, args.width)
        pages['candidate'] = open_page(browser, stack, args.root, args.width)
        if args.survey:
            survey(args, pages)
        else:
            frames(args, pages)
        for name, (_, errors) in pages.items():
            assert not errors, (name, errors)


if __name__ == '__main__':
    main()

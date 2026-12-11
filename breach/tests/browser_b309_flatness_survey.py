"""B309 flatness survey: how much each hero's S/E/Q effects lean on shared circles vs unique art (diagnostic only).

Real engine, same practice scene as browser_b309_ring_audit.py (caster, enemy dummy at 150 px, hurt ally dummy behind),
360x840 touch viewport at low quality + reduced motion (the hardest readability case). Per cast it records:
  shared  - hero-colour ring() calls and non-quiet pulseAt() calls (the common expanding circle)
  edges   - full team contact boundaries (b88ContactCue, kept on purpose; reported, not penalised)
  styles  - distinct FX styles the cast created that are not engine-generic (ring/spark/contact/text...)
  turns   - peak circle sweep (arc/ellipse r>=10, in full turns) drawn by the FX layer alone at ticks 3/10/22/40
            (characters and the empty scene are subtracted)
It does not judge beauty, timing or originality; the ranking in B309_FX_FLATNESS_RANKING.md combines these numbers
with a read of the code that draws them.

  python breach/tests/browser_b309_flatness_survey.py --out <dir>
"""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

GENERIC = {'ring', 'spark', 'b88Contact', 'text', 'float', 'hitText', 'dmg', 'shell', 'casing', 'smoke', 'dust', 'trail'}

SURVEY = """({prepare,id,generic,shot,snap})=>{
 const setup=eval(prepare),slug=HERO[id].id,out={id,slug,ko:HERO[id].ko,casts:{}};
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 const aimAt=(a,p)=>{mouse.active=true;mouse.x=(p.x-camX)*scale;mouse.y=(p.y-camY)*scale;};
 const reset=()=>{elapsed=35;clearInput();setup({id:slug,side:1,dist:150,transcend:false});platforms=[{x:0,y:750,w:W}];walls=[];
  reduceMotion=true;visualDensity=2;
  const [a,b,c]=actors;a.level=5;a.ultLock=0;a.arrivalAt=-100;a.mutations=[0,0];a.cool=[0,0,0,0,0];a.ult=100;
  place(a,W*.45);place(b,a.x+150);b.dummy=true;b.protect=0;b.hp=2000;place(c,a.x-90);c.dummy=true;c.protect=0;c.hp=maxHP(c)*.5;
  for(const x of actors)x.locomotion=makeLocomotion(x);return [a,b,c];};
 let turns=0;const P=CanvasRenderingContext2D.prototype,arc=P.arc,ell=P.ellipse;
 const add=(r,s,e)=>{if(r>=10)turns+=Math.min(TAU,Math.abs(e-s))/TAU;};
 P.arc=function(x,y,r,s,e){add(r,s,e);return arc.apply(this,arguments);};
 P.ellipse=function(x,y,rx,ry,rot,s,e){add(Math.max(rx,ry),s,e);return ell.apply(this,arguments);};
 const paint=(a)=>{const saved=me,run=running;me=a;running=false;turns=0;try{camX=a.x+60-vw*.5/scale;camY=a.y-50-vh*.6/scale;shake=0;render(1,STEP);}finally{me=saved;running=run;}return turns;};
 const R=ring,PA=pulseAt;let log=null;
 ring=function(){if(log)log.shared++;return R.apply(this,arguments);};
 pulseAt=function(a,x,y,r,n,slow,burn,quiet){if(log&&!quiet)log.shared++;return PA.apply(this,arguments);};
 const key=f=>f.style||(f.kind==='b134'?'b134:'+f.type:f.kind);
 try{for(const k of [0,1,2]){
  const [a,b]=reset(),p={x:b.x,y:b.y-28};for(let i=0;i<6;i++){clearInput();aimAt(a,p);tick(STEP);}
  if(a.hero===64)b132State(a).n=3;
  log={shared:0,edges:0,styles:[],turns:0,ok:false};const before=new Set(fx),styles=new Set(),edges=new Set();
  a.qaCastPoint=p;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);syncFacing(a);a.cool[k]=0;if(k===2){a.ult=100;a.tenthCharge=3;a.tenthUntil=elapsed+8;}
  log.ok=!!skill(a,k);
  for(let i=0;i<=40;i++){clearInput();aimAt(a,p);tick(STEP);if(i>=1)a.qaCastPoint=null;
   for(const f of fx){if(before.has(f))continue;if(f.kind==='b88Contact'&&f.arc>=Math.PI-.01)edges.add(f);const s=key(f);if(!generic.includes(s)&&!generic.includes(f.kind))styles.add(s);}
   if(i===snap&&shot){const saved=me,run=running;me=a;running=false;try{camX=a.x+60-vw*.5/scale;camY=a.y-50-vh*.6/scale;shake=0;render(1,STEP);}finally{me=saved;running=run;}
    const ww=420,wh=230,ow=300,oh=164,sc=cv.width/vw*scale,t=document.createElement('canvas');t.width=ow;t.height=oh;const tc=t.getContext('2d');tc.fillStyle='#182638';tc.fillRect(0,0,ow,oh);
    tc.drawImage(cv,(a.x+60-camX)*sc-ww/2*sc,(a.y-50-camY)*sc-wh*.55*sc,ww*sc,wh*sc,0,0,ow,oh);log.image=t.toDataURL('image/jpeg',.8).split(',')[1];}
   if([3,10,22,40].includes(i)){const F=fx,H=heroFields,S=shots;fx=[];heroFields=[];shots=[];const base=paint(a);fx=F;heroFields=H;shots=S;log.turns=Math.max(log.turns,+(paint(a)-base).toFixed(2));}}
  a.qaCastPoint=null;log.edges=edges.size;log.styles=[...styles].sort();out.casts['SEQ'[k]]=log;log=null;}
 }finally{ring=R;pulseAt=PA;P.arc=arc;P.ellipse=ell;}
 return out;}"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--sheet', help='comma-separated display numbers: also save one S/E/Q frame each (tick --tick) as a contact sheet')
    parser.add_argument('--tick', type=int, default=10)
    args = parser.parse_args()
    sheet_ids = [int(x) for x in args.sheet.split(',')] if args.sheet else []
    args.out.mkdir(parents=True, exist_ok=True)
    rows = []
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(args.root) as url, browser.new_context(viewport={'width': 360, 'height': 840}, is_mobile=True, has_touch=True) as context:
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, 0)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            for i in (range(70) if not sheet_ids else [n - 1 for n in sheet_ids]):
                r = page.evaluate(SURVEY, dict(prepare=PREPARE, id=i, generic=sorted(GENERIC), shot=bool(sheet_ids), snap=args.tick))
                rows.append(r)
                print('FLAT', i + 1, r['slug'], *(f"{c}:shared={v['shared']},edges={v['edges']},styles={len(v['styles'])},turns={v['turns']},ok={v['ok']}"
                                                 for c, v in r['casts'].items()), flush=True)
            assert not errors, errors
    if sheet_ids:
        from base64 import b64decode
        from io import BytesIO
        from PIL import Image, ImageDraw
        tiles = [[Image.open(BytesIO(b64decode(r['casts'][c]['image']))).convert('RGB') for c in 'SEQ'] for r in rows]
        tw, th = tiles[0][0].size
        img = Image.new('RGB', (3 * (tw + 4) + 4, 20 + len(rows) * (th + 18)), '#10161f')
        d = ImageDraw.Draw(img)
        d.text((4, 4), f'B309 flatness survey @360 low, tick {args.tick} after cast, S / E / Q (enemy dummy 150 px right)', fill='#ffd27a')
        for j, (r, row) in enumerate(zip(rows, tiles)):
            y = 20 + j * (th + 18)
            for k, t in enumerate(row):
                d.text((4 + k * (tw + 4), y), f"{r['id'] + 1} {r['slug']} {'SEQ'[k]}", fill='#9fe3ff')
                img.paste(t, (4 + k * (tw + 4), y + 14))
        img.save(args.out / f"flatness-sheet-{'-'.join(map(str, sheet_ids))}.jpg", quality=78)
        for r in rows:
            for v in r['casts'].values():
                v.pop('image', None)
        return
    (args.out / 'flatness-survey-360-low.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()

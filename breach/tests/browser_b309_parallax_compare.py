"""B309 stage 3 Parallax before/after (diagnostic, not an approval).

Rangefinder rail FX (owner option 1) and the triangulated Q (owner-selected Q variant):
- the B309 Parallax audit cases (basic, S observe, E range/heavy/stride, Q without observation) on a baseline
  checkout and on the candidate: frames side by side and the target damage, which must be equal (FX only);
- scripted sequences on both: S observation hit, the caster moves onto a raised ledge, then
  * cross1 / cross2: the S follow-up shot at a 15-35 / 35+ degree crossing (tier 1 / tier 2 triangle),
  * qtri: Q while the observation is live (candidate: two half shots from the muzzle and the lens token),
  * qtricover: the same with one cover piece on the token-to-target sight line (candidate: only half lands).
  Baseline damage of qtri* is the old single Q; the candidate's is the intended change, recorded separately.

  python breach/tests/browser_b309_parallax_compare.py --reference <baseline checkout> --width 1280 --out <dir>
"""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_b309_parallax_fx import CASES, PROBE, sheet
from browser_b309_ring_audit import load
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

PRX_CASES = [c for c in CASES if c[1] == 51]

SEQ = """({prepare,mode,ticks,side,low})=>{
 const setup=eval(prepare),out={frames:[]};
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 elapsed=35;clearInput();setup({id:'parallax',side,dist:420,transcend:false});platforms=[{x:0,y:750,w:W}];walls=[];
 reduceMotion=low;visualDensity=low?2:0;
 const [a,b,c]=actors;a.level=10;a.ultLock=0;a.arrivalAt=-100;a.mutations=[0,0];a.cool=[0,0,0,0,0];a.ult=0;
 place(a,W*.4);place(b,a.x+side*420);b.dummy=true;b.protect=0;b.hp=3000;place(c,a.x-side*300);
 for(const x of actors)x.locomotion=makeLocomotion(x);
 const aim=()=>Math.atan2(b.y-28-(a.y-28),b.x-a.x);
 const hold=()=>{clearInput();mouse.active=true;mouse.x=(b.x-camX)*scale;mouse.y=(b.y-28-camY)*scale;};
 for(let i=0;i<20;i++){hold();tick(STEP);}
 a.angle=aim();syncFacing(a);skill(a,0);
 let obs=null;for(let i=0;i<60&&!obs;i++){hold();tick(STEP);simulateShots(STEP);obs=b308ParallaxObs(a);}
 out.observed=!!obs;out.hpAfterS=+(3000-b.hp).toFixed(1);
 const H=mode==='cross1'?180:330;platforms.push({x:a.x-50,y:750-H,w:100});place(a,a.x,750-H);
 for(let i=0;i<44;i++){hold();tick(STEP);}
 out.liveBeforeCast=!!b308ParallaxObs(a);
 if(mode==='qtricover'&&obs){const p=obs.p,x=p.x+side*126;walls.push({x:x-10,y:672,w:20,h:78,id:walls.length,hp:999,max:999,dead:0});}
 const tile=document.createElement('canvas'),tc=tile.getContext('2d');
 const ww=Math.min(680,vw/scale*.98),wh=420,mx=(a.x+b.x)/2,my=600;
 const shot=(view,label)=>{camX=mx-vw*.5/scale;camY=my-vh*.5/scale;shake=0;const keep=me,run=running;me=view;running=false;try{render(1,STEP);}finally{me=keep;running=run;}
  const k=cv.width/vw*scale,sx=cv.width*.5-ww/2*k,sy=cv.height*.5-wh/2*k;tile.width=Math.round(ww*1.3);tile.height=Math.round(wh*1.3);tc.imageSmoothingEnabled=true;
  tc.drawImage(cv,sx,sy,ww*k,wh*k,0,0,tile.width,tile.height);return {label,image:tile.toDataURL('image/png').split(',')[1]};};
 const hp=b.hp;a.angle=aim();syncFacing(a);
 if(mode.startsWith('q')){a.ult=100;a.ultLock=0;out.ok=!!skill(a,2);}else out.ok=!!skill(a,0);
 out.shots=shots.filter(s=>s.a===a).length;
 for(let i=0;i<=Math.max(...ticks);i++){hold();tick(STEP);simulateShots(STEP);
  if(ticks.includes(i)){out.frames.push(shot(a,'owner t'+i));out.frames.push(shot(b,'enemy t'+i));}}
 out.damage=+(hp-b.hp).toFixed(1);out.tri=!!b.b308Tri;return out;}"""

SEQ_CASES = [('cross1', (1, 4, 10, 24)), ('cross2', (1, 4, 10, 24)), ('qtri', (1, 3, 6, 12, 30)), ('qtricover', (1, 3, 6, 12, 30))]


def collect(root, width, low):
    size = {1280: 800, 360: 840, 656: 728}[width]
    mobile = width != 1280
    out = {}
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(root) as url, browser.new_context(viewport={'width': width, 'height': size},
                                                   is_mobile=mobile, has_touch=mobile) as context:
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, 0)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            for label, hid, action, muts, dist, ticks in PRX_CASES:
                for side in (1, -1):
                    out[(label, side)] = page.evaluate(PROBE, dict(prepare=PREPARE, id=hid, action=action, mutations=muts,
                                                                   dist=dist, ticks=list(ticks), side=side, low=low))
            for mode, ticks in SEQ_CASES:
                for side in (1, -1):
                    out[(mode, side)] = page.evaluate(SEQ, dict(prepare=PREPARE, mode=mode, ticks=list(ticks), side=side, low=low))
            assert not errors, errors
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--reference', type=Path, required=True)
    parser.add_argument('--before-label', default='baseline')
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--width', type=int, default=1280, choices=(1280, 360, 656))
    parser.add_argument('--low', action='store_true')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    low = args.width != 1280 or args.low
    tag = f"{args.width}{'-low' if low else ''}"
    before, after = collect(args.reference, args.width, low), collect(args.root, args.width, low)
    report, key, bad = {}, [], []
    for name in [c[0] for c in PRX_CASES] + [m for m, _ in SEQ_CASES]:
        rows = []
        for side in (1, -1):
            b, a = before[(name, side)], after[(name, side)]
            intended = name.startswith('qtri')
            entry = {'ok': [b['ok'], a['ok']], 'damage': [b['damage'], a['damage']]}
            for extra in ('observed', 'hpAfterS', 'liveBeforeCast', 'shots', 'tri'):
                if extra in a:
                    entry[extra] = [b.get(extra), a.get(extra)]
            report[f'{name} {side:+d}'] = entry
            same = b['damage'] == a['damage'] and b['ok'] == a['ok'] and b.get('tri') == a.get('tri') and b.get('hpAfterS') == a.get('hpAfterS')
            if not same and not intended:
                bad.append(f'{name} {side:+d}')
            print('PRXCMP', tag, name, side, json.dumps(entry), 'same' if same else ('INTENDED' if intended else 'CHANGED'), flush=True)
            for view in ('owner', 'enemy'):
                for tagname, r in (('BEFORE', b), ('AFTER', a)):
                    rows.append((f'{tagname} side {side:+d} {view} view',
                                 [(f['label'], load(f['image'])) for f in r['frames'] if f['label'].startswith(view)]))
                    if side == 1 and view == 'owner':
                        key.append((f'{name} {tagname}', rows[-1][1]))
        sheet(args.out / f'prx3-{name.replace(" ", "-")}-{tag}.jpg',
              f'B309 stage 3 Parallax {name} @{tag}: BEFORE ({args.before_label}) vs AFTER (rangefinder rail + triangulated Q); columns = ticks (1/120 s)', rows)
    sheet(args.out / f'prx3-key-{tag}.jpg', f'B309 stage 3 Parallax @{tag}: side +1 owner view, BEFORE/AFTER pairs', key, .45)
    (args.out / f'prx3-{tag}.json').write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding='utf-8')
    assert not bad, ('unintended damage/result change', bad)


if __name__ == '__main__':
    main()

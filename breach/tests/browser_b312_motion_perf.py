"""B312 motion helpers: low-quality render cost before/after (diagnostic, not a device FPS claim).

360x840 touch viewport, reduced motion + low density. For each of the ten motion-pass heroes (and Trigon/Nexus) it casts
basic attack, S, E and Q in turn and times render() over the 48 ticks after each cast (wall-clock ms in headless
Chromium on this machine). Reports mean and p95 render ms per root; compare the two numbers, not absolute values.

  python breach/tests/browser_b312_motion_perf.py --reference <checkout> [--root <checkout>]
"""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

IDS = [18, 58, 39, 19, 35, 52, 43, 40, 66, 67, 41, 20]
JS = """({prepare,ids})=>{const setup=eval(prepare),times=[];
 for(const id of ids)for(const cast of ['B','S','E','Q']){elapsed=35;clearInput();setup({id:HERO[id].id,side:1,dist:150,transcend:false});platforms=[{x:0,y:750,w:W}];walls=[];
  reduceMotion=true;const [a,b]=actors;a.level=5;a.ult=100;a.cool=[0,0,0,0,0];Object.assign(b,{x:a.x+150,px:a.x+150});b.dummy=true;b.hp=2000;
  const p={x:b.x,y:b.y-28},k='SEQ'.indexOf(cast);a.qaCastPoint=p;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);syncFacing(a);if(k>=0)skill(a,k);
  for(let i=0;i<48;i++){if(cast==='B'){firing=i<24;}tick(STEP);firing=false;a.qaCastPoint=null;const saved=me,run=running;me=a;running=false;
   const t0=performance.now();try{camX=a.x+60-vw*.5/scale;camY=a.y-50-vh*.6/scale;render(1,STEP);}finally{me=saved;running=run;}times.push(performance.now()-t0);}}
 times.sort((x,y)=>x-y);return {n:times.length,mean:times.reduce((s,x)=>s+x,0)/times.length,p95:times[Math.floor(times.length*.95)]};}"""


def measure(root):
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(root) as url, browser.new_context(viewport={'width': 360, 'height': 840}, is_mobile=True, has_touch=True) as context:
            page = context.new_page()
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, 0)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            page.evaluate(JS, dict(prepare=PREPARE, ids=IDS))  # warm-up
            return [page.evaluate(JS, dict(prepare=PREPARE, ids=IDS)) for _ in range(3)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--reference', type=Path, required=True)
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    res = {'reference': measure(args.reference), 'candidate': measure(args.root)}
    for k, v in res.items():
        print('PERF', k, 'mean ms', [round(x['mean'], 3) for x in v], 'p95 ms', [round(x['p95'], 3) for x in v], flush=True)
    if args.out:
        args.out.mkdir(parents=True, exist_ok=True)
        (args.out / 'b312-motion-perf-360-low.json').write_text(json.dumps(res, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()

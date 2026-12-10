"""B308: Parallax recast + E burst at levels 1/5/10 under tier-2 reward settings.

Real engine damage (shooter and dummy at the same level) for: no crossing, tier 1
(~24 deg), tier 2 (~40 deg) at 240, and the long-range ceiling at 600 (recast >= 400
travel +8, E >= 450 travel +14). Each config sets the tier-2 knobs before running.

  python breach/tests/browser_b308_parallax_damage.py --out /tmp/b308-dmg
  python breach/tests/browser_b308_parallax_damage.py --root <18fbe97 checkout> --baseline --out /tmp/b308-dmg-base
"""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

PROBE = """({prepare,config,levels,targetLevel})=>{
 const setup=eval(prepare),rows=[];
 if(config){B308_TIER2_CHARGES=config[0];B308_TIER2_CROSS=config[1];B308_TRI_BONUS=config[2];}
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 const aim=(a,t)=>Math.atan2(t.y-28-(a.y-28),t.x-a.x);
 const step=(a,b,n)=>{for(let i=0;i<n;i++){clearInput();mouse.active=true;mouse.x=(b.x-camX)*scale;mouse.y=(b.y-29-camY)*scale;tick(STEP);}};
 const fly=n=>{for(let i=0;i<n;i++){simulateShots(STEP);tick(STEP);}};
 for(const level of levels)for(const [kind,dist,rise] of [['none',240,0],['tier1',240,105],['tier2',240,200],['long',600,0]]){
  elapsed=35;clearInput();setup({id:'parallax',side:1,dist:80,transcend:false});
  platforms=[{x:0,y:750,w:W}];walls=[];
  const [a,b,c]=actors;a.level=level;b.level=targetLevel??level;a.ultLock=0;a.arrivalAt=-100;a.mutations=[0,0];
  b.dummy=true;b.protect=0;b.hp=maxHP(b)*20;place(a,W*.4);place(b,a.x+dist);place(c,a.x-400);
  a.angle=aim(a,b);syncFacing(a);skill(a,0);fly(30);step(a,b,20);
  const obs=!!a.b56Window?.gunToken?.parallax;
  if(rise){platforms.push({x:a.x-30,y:750-rise,w:60});place(a,a.x,750-rise);}
  let hp=b.hp;a.angle=aim(a,b);syncFacing(a);const recastOk=b56Ready(a,0)&&skill(a,0);fly(30);
  const recast=hp-b.hp,charge=tenthCharge(a),tri=!!b.b308Tri;
  hp=b.hp;a.cool[1]=0;a.angle=aim(a,b);syncFacing(a);skill(a,1);fly(40);
  rows.push({level,targetLevel:b.level,kind,obs,recastOk,recast:+recast.toFixed(1),charge,tri,e:+(hp-b.hp).toFixed(1),total:+(recast+hp-b.hp).toFixed(1)});
 }
 return rows;
}"""

CONFIGS = {
    'A-current (2 charges, +8, tri +14)': [2, 8, 14],
    'C1 (2 charges, no +8, tri +14)': [2, 0, 14],
    'C2 (1 charge, no +8, tri +14)': [1, 0, 14],
    'C3 (2 charges, +8, no tri bonus)': [2, 8, 0],
    'C2b (1 charge, no +8, tri +10)': [1, 0, 10],
    'C2c (1 charge, no +8, tri +7)': [1, 0, 7],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--baseline', action='store_true', help='run once without knobs (B307 rule checkout)')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    result = {}
    with sync_playwright() as playwright, playwright.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(args.root) as url, browser.new_context(viewport={'width': 1280, 'height': 800}) as context:
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, 51)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            for name, config in ({'B307 baseline': None} if args.baseline else CONFIGS).items():
                result[name] = page.evaluate(PROBE, dict(prepare=PREPARE, config=config, levels=[1, 5, 10], targetLevel=None))
                result[name + ' vs L5 target'] = page.evaluate(PROBE, dict(prepare=PREPARE, config=config, levels=[1, 5, 10], targetLevel=5))
                assert not errors, errors
    (args.out / 'damage.json').write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding='utf-8')
    for name, rows in result.items():
        print(name)
        for r in rows:
            print('  L%-2d vsL%-2d %-6s recast %6.1f  E %6.1f  total %6.1f  charge %d tri %s' % (
                r['level'], r['targetLevel'], r['kind'], r['recast'], r['e'], r['total'], r['charge'], r['tri']))


if __name__ == '__main__':
    main()

"""B309 stage 5: Popo E variant 2 "꽃잎 맡김" level 1/5/10 comparison (intended rule change, not an approval).

Real engine, practice scene: Popo casts human E on a wounded non-dummy ally (50% HP) in reach, then an enemy hits that ally
three times (raw 12 / 20 / 32, i.e. a light, a rifle-like and a heavy hit) inside the petal window, plus a 4-tick DoT-like
burst (raw 3 x4). Variants: 0 (base), 1 (amplify), 2 (candidate: petals; baseline checkout: old +6 heal). Records heal
given, damage the ally took, petals prevented and who got the support credit. Foe level = ally level ('same') or fixed at 10 ('L10'); heal = Popo's healing credit (the scene's own regen excluded).

  python breach/tests/browser_b309_petal_levels.py [--root <checkout>] --out <json>
"""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

PROBE = """({prepare})=>{
 const setup=eval(prepare),out={};
 for(const foe of ['same','L10'])for(const level of [1,5,10])for(const v of [0,1,2])for(const pattern of ['12/20/32','3x4']){
  elapsed=35;clearInput();setup({id:'popo',side:1,dist:300});platforms=[{x:0,y:750,w:W}];walls=[];
  const [a,b,c]=actors;for(const x of actors){x.level=level;x.protect=0;}if(foe==='L10')b.level=10;a.mutations=[0,v];a.cool=[0,0,0,0,0];
  c.dummy=false;c.hp=Math.round(maxHP(c)*.5);c.x=c.px=a.x-82;b.dummy=true;b.hp=2000;b.x=b.px=a.x+300;
  const heal0=a.contrib?.healing||0;
  const ok=!!skill(a,1);tick(1/120);
  const healed=+((a.contrib?.healing||0)-heal0).toFixed(2),petals=c.b309Petals?c.b309Petals.n:0,before=c.hp;
  const raws=pattern==='3x4'?[3,3,3,3]:[12,20,32];const taken=[];
  for(const n of raws){const h=c.hp;hit(b,c,n,0,0,{x:b.x,y:b.y-28});taken.push(+(h-c.hp).toFixed(2));tick(1/120);}
  out[`foe ${foe} L${level} v${v} ${pattern}`]={ok,maxHP:maxHP(c),healed,petalsGiven:petals,taken,totalTaken:+(before-c.hp).toFixed(2),
   petalsLeft:c.b309Petals?c.b309Petals.n:0,popoContrib:a.contrib};
 }
 return out;}"""


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root', type=Path, default=ROOT)
    ap.add_argument('--out', type=Path, required=True)
    args = ap.parse_args()
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(args.root) as url, browser.new_context(viewport={'width': 1280, 'height': 800}) as context:
            page = context.new_page()
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, 0)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            res = page.evaluate(PROBE, dict(prepare=PREPARE))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    for k, v in res.items():
        print(k, 'heal', v['healed'], 'petals', v['petalsGiven'], 'taken', v['taken'], 'total', v['totalTaken'], 'left', v['petalsLeft'])


if __name__ == '__main__':
    main()

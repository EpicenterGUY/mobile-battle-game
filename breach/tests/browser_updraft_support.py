"""Updraft actual skill fields and allied route consumption, separate from natural AI."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_quality import serve

ROOT = Path(__file__).resolve().parents[2]
PROBE = r"""({recipient,slot,variant})=>{
  deckMode='ascension';start();paused=true;
  elapsed=30;uid=0;actors=[];shots=[];fx=[];feed=[];mapInit();resetTactics();
  const x=6000,ground=750,upper=500;
  platforms=[{x:0,y:ground,w:W},{x:x-160,y:upper,w:320}];walls=[];
  const source=make(31,0,x-55),a=make(recipient,0,x),other=make(12,0,x+25),
    enemy=make(recipient,1,x),outside=make(3,0,x+400);
  me=make(0,0,210,true,true);actors=[source,a,other,enemy,outside];clearInput();
  for(const t of actors){
    placeBR(t,{x:t===source?x-55:t===other?x+25:t===outside?x+400:x,y:ground},0);
    t.level=6;recalcBuild(t);t.hp=maxHP(t);t.angle=0;t.face=1;
  }
  source.mutations=[0,0];source.transcend=false;source.ult=100;
  source.tenthCharge=3;source.tenthUntil=elapsed+7;
  if(slot<2)source.mutations[slot]=variant;else source.transcend=!!variant;
  source.brain.supportPoint={x,y:ground-28};
  const accepted=skill(source,slot);source.brain.supportPoint=null;
  const field=b163Winds(source).find(f=>f.slot===['shift','e','q'][slot]);
  const expected=slot===0?(variant===2?1:variant===1?1.4:1.3):
    slot===1?(variant===2?1:1.45):(variant?1.55:1.45);
  const boost=b163JumpBoost(a,false),otherBoost=b163JumpBoost(other,false);
  const enemyBoost=b163JumpBoost(enemy,false),outsideBoost=b163JumpBoost(outside,false);
  const plan=b164LiftPlan(a,x,upper);
  const valid=!!plan&&b168LiftValid(a,plan);
  const row={hero:HERO[a.hero].id,slot,variant,accepted:!!accepted,field:field?.slot??null,
    boost,otherBoost,enemyBoost,outsideBoost,valid};
  const eq=(u,v)=>Math.abs(u-v)<1e-6;
  if(!accepted||!eq(boost,expected)||!eq(otherBoost,expected)||enemyBoost!==1||outsideBoost!==1||
     !!field!==(expected>1)||valid!==(expected>1))throw Error(JSON.stringify(row));
  let minY=a.y;
  for(let i=0;i<240;i++){
    elapsed+=STEP;physics(a,STEP,0,i===0,false);
    if(i===0)row.consumed=a.b163Lift?.owner===source;
    minY=Math.min(minY,a.y);
    if(i>0&&a.ground){row.landing=a.y;break;}
  }
  row.apex=ground-minY;
  a.x=a.px=x;a.y=a.py=ground;a.ground=true;
  row.reenterBoost=b163JumpBoost(a,false);
  row.otherStillEligible=b163JumpBoost(other,false);
  // Other actors retain independent consumption; Q/SHIFT/E never stack per jump.
  if(row.consumed!==(expected>1)||!eq(row.landing??-1,expected>1?upper:ground)||
     row.reenterBoost!==1||!eq(row.otherStillEligible,expected))throw Error(JSON.stringify(row));
  return row;
}"""


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--browser', required=True)
    p.add_argument('--root', type=Path, default=ROOT)
    p.add_argument('--out', type=Path, required=True)
    args = p.parse_args()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    with serve(args.root) as url, sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.browser)
        for hero, expected in ((3, 'aegis'), (12, 'vantage')):
            for slot, variant in ((0,0),(0,1),(0,2),(1,0),(1,1),(1,2),(2,0),(2,1)):
                with browser.new_context(service_workers='block') as ctx:
                    page = ctx.new_page()
                    errors = []
                    page.on('pageerror', lambda e: errors.append(str(e)))
                    page.goto(url)
                    page.locator('#btEnter').click()
                    assert page.evaluate('HERO[31].id') == 'updraft'
                    row = page.evaluate(PROBE, dict(recipient=hero, slot=slot, variant=variant))
                    assert row['hero'] == expected and not errors, (row, errors)
                    rows.append(row)
                    args.out.write_text(json.dumps(rows, indent=2, allow_nan=False))
                    print(row, flush=True)
        browser.close()


if __name__ == '__main__':
    main()

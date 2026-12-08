"""Controlled healthy-ally relay decisions and native bot consumption, not a match win-rate test."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_quality import serve

ROOT = Path(__file__).resolve().parents[2]
PROBE = r"""({recipient, scenario, baseline})=>{
  deckMode='ascension';start();paused=true;
  elapsed=30;uid=0;actors=[];shots=[];fx=[];feed=[];mapInit();resetTactics();
  const x=6000,ground=750,upper=scenario==='normal-height'?610:500;
  platforms=[{x:0,y:ground,w:W},{x:x-160,y:upper,w:320}];walls=[];
  const source=make(29,0,x-80),a=make(recipient,scenario==='enemy-only'?1:0,x),enemy=make(0,1,x);
  me=make(0,0,210,true,true);actors=[source,a,enemy];clearInput();
  const setup=(t,px,py)=>{placeBR(t,{x:px,y:py},0);t.level=6;recalcBuild(t);t.hp=maxHP(t);t.angle=0;t.face=1;};
  setup(source,x-80,ground);setup(a,x,ground);setup(enemy,x,upper);
  source.mutations=[2,0];
  if(scenario!=='no-goal')a.brain.memory={id:enemy.id,x,y:scenario==='ground-goal'?ground:upper,until:elapsed+(scenario==='expired'?-1:3),direct:false};
  if(scenario==='wall')walls=[{x:x-20,y:585,w:40,h:40,hp:100}];
  if(scenario==='other-platform')platforms.push({x:x-100,y:620,w:200});
  let wounded=null;
  if(scenario==='wounded'){wounded=make(3,0,x-35);actors.push(wounded);setup(wounded,x-35,ground);wounded.hp=maxHP(wounded)*.45;}
  if(scenario==='active-link'){if(!skill(source,0))throw Error('setup link failed');source.cool[0]=0;}
  const before=source.linkPoint;
  const cast=botSupport(source,null),target=source.linkPoint?.b100Ally;
  const expected=scenario==='wounded'||(!baseline&&scenario==='upper');
  const row={hero:HERO[a.hero].id,scenario,baseline,cast:!!cast,target:target?HERO[target.hero].id:null,
    targetCorrect:target===(scenario==='wounded'?wounded:a),linkPreserved:source.linkPoint===before,
    boost:b163JumpBoost(a,false),enemyBoost:b163JumpBoost(enemy,false)};
  if(!!cast!==expected||expected&&!row.targetCorrect||scenario==='active-link'&&!row.linkPreserved||row.enemyBoost!==1)throw Error(JSON.stringify(row));
  if(scenario==='upper'&&!baseline){
    const plan=b164LiftPlan(a,x,upper);
    row.plan=!!plan&&b168LiftValid(a,plan);
    if(!row.plan)throw Error(JSON.stringify(row));
    // Feed the actual route planner's output into native bot input. This isolates
    // consumption from the independent tactical target selection stage.
    a.brain.plan=plan;a.botTimer=5;
    for(let i=0;i<240;i++){
      elapsed+=STEP;bot(a,STEP);
      if(i===0)row.consumed=a.b163Lift?.owner===source;
      if(i>0&&a.ground){row.landing=a.y;break;}
    }
    if(!row.consumed||Math.abs((row.landing??-1)-upper)>.01)throw Error(JSON.stringify(row));
  }
  return row;
}"""


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--browser', required=True)
    p.add_argument('--root', type=Path, default=ROOT)
    p.add_argument('--baseline', action='store_true')
    p.add_argument('--out', type=Path, required=True)
    args = p.parse_args()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    scenarios = ('upper', 'no-goal', 'ground-goal', 'normal-height', 'expired',
                 'wall', 'other-platform', 'active-link', 'enemy-only', 'wounded')
    with serve(args.root) as url, sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.browser)
        for hero in (3, 12):
            for scenario in scenarios:
                with browser.new_context(service_workers='block') as ctx:
                    page = ctx.new_page()
                    errors = []
                    page.on('pageerror', lambda e: errors.append(str(e)))
                    page.goto(url)
                    page.locator('#btEnter').click()
                    row = page.evaluate(PROBE, dict(recipient=hero, scenario=scenario, baseline=args.baseline))
                    assert not errors, errors
                    rows.append(row)
                    args.out.write_text(json.dumps(rows, indent=2, allow_nan=False))
                    print(row, flush=True)
        browser.close()


if __name__ == '__main__':
    main()

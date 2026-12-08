"""First-contact seeded 1v1 screen using the real Breach browser engine.

No balance writes, no substitute combat formulas, no claim of PvP balance.
Fresh page per trial; mirrored team/starting side; first defeat or timeout.
"""
import argparse
import json
import math
from collections import Counter
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import ROOT, select_hero

DUEL = """({ids,seed,seconds,swap})=>{
 const original=Math.random;
 let state=seed>>>0;
 Math.random=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state/4294967296;};
 try {
  window.qaManualFrames=true; paused=true;clearInput();
  mode='team';arena='yard';elapsed=0;uid=0;score=[0,0];
  actors=[];shots=[];fx=[];feed=[];hitStop=0;shake=0;
  mapInit();resetTactics();
  platforms=[{x:0,y:750,w:W}];walls=[];supplies=[];
  const indices=ids.map(id=>HERO.findIndex(h=>h.id===id));
  if(indices.some(i=>i<0)||HERO.length!==70)throw Error('unknown hero or roster mismatch');
  const order=swap?[1,0]:[0,1];
  const fighters=order.map((idx,team)=>make(indices[idx],team,W/2+(team?90:-90),false));
  actors=[...fighters];
  // Keep the engine's camera/player reference valid without introducing a third combatant.
  me=make(indices[0],0,W/2,true);
  for(const a of fighters){resetIdentity(a);a.protect=0;a.arrivalAt=-100;a.gear='sensor';}
  if(!(STEP>0&&STEP<=.05))throw Error('invalid simulation step');
  const maxTicks=Math.ceil(seconds/STEP);
  let ticks=0;
  for(;ticks<maxTicks;){
   tick(STEP);ticks++;
   if(fighters.some(a=>a.hp<=0||a.dead>0||a.eliminated))break;
  }
  const defeated=fighters.map(a=>a.hp<=0||a.dead>0||a.eliminated);
  const outcome=defeated.every(Boolean)?'double_ko':defeated.some(Boolean)?(defeated[0]?'right':'left'):'timeout';
  const rows=fighters.map((a,i)=>({hero:ids[order[i]],team:a.team,hp:a.hp,max_hp:maxHP(a),
    damage:a.contrib.damage,dps:a.contrib.damage/(ticks*STEP),taken:a.contrib.taken,healing:a.contrib.healing,self_heal:a.contrib.selfHeal,
    kills:a.kills,deaths:a.deaths,level:a.level}));
  if(rows.some(r=>Object.entries(r).some(([k,v])=>k!=='hero'&&!Number.isFinite(v))))throw Error('non-finite combat metrics');
  return {build:BREACH_BUILD,seed,swap,ticks,seconds:Math.round(ticks*STEP*1e6)/1e6,outcome,rows};
 }finally{Math.random=original;}
}"""


def trial(browser,url,ids,seed,seconds,swap):
    context=browser.new_context(viewport={"width":1280,"height":800},service_workers="block")
    try:
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url,wait_until="load")
        select_hero(page,68)
        result=page.evaluate(DUEL,dict(ids=ids,seed=seed,seconds=seconds,swap=swap))
        if errors:
            raise RuntimeError("browser errors: "+str(errors))
        return result
    finally:
        context.close()


def summarize(rows,ids):
    outcomes=Counter()
    wins=Counter()
    for r in rows:
        outcome=r["outcome"]
        outcomes[outcome]+=1
        if outcome in ("left","right"):
            wins[r["rows"][0 if outcome=="left" else 1]["hero"]]+=1
        elif outcome not in ("timeout","double_ko"):
            raise ValueError("unknown duel outcome")
    return {"trials":len(rows),"outcomes":dict(outcomes),
            "wins":{hero:wins[hero] for hero in ids},
            "limits":"First-defeat flat-map bot screen, not a human win-rate estimate. Timeout/double KO are not wins; no level, equipment, team-role or map balance approval."}


def self_test():
    ids=["a","b"]
    rows=[{"outcome":"left","rows":[{"hero":"a"},{"hero":"b"}]},
          {"outcome":"right","rows":[{"hero":"b"},{"hero":"a"}]},
          {"outcome":"timeout"},{"outcome":"double_ko"}]
    result=summarize(rows,ids)
    assert result["wins"]=={"a":2,"b":0}
    assert result["trials"]==4 and result["outcomes"]["timeout"]==1
    print("PASS balance summary: mirrored attribution and non-win outcomes")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--heroes",nargs=2,default=["quiver","rupture"])
    p.add_argument("--seed",type=int,default=2026)
    p.add_argument("--seeds",type=int,default=2)
    p.add_argument("--seconds",type=int,default=20)
    p.add_argument("--out",type=Path)
    p.add_argument("--repeat-check",action="store_true")
    p.add_argument("--require-contact",action="store_true")
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test:
        self_test();return
    if not a.out or len(set(a.heroes))!=2 or not 1<=a.seeds<=20 or not 5<=a.seconds<=90 or not 0<=a.seed<=2**32-a.seeds:
        p.error("provide two distinct heroes, bounded seeds/time and output")
    with serve(ROOT) as url,sync_playwright() as pw,pw.chromium.launch(executable_path="/usr/bin/chromium") as browser:
        rows=[trial(browser,url,a.heroes,seed,a.seconds,swap)
              for seed in range(a.seed,a.seed+a.seeds) for swap in (False,True)]
        repeat=None
        if a.repeat_check:
            replay=trial(browser,url,a.heroes,a.seed,a.seconds,False)
            repeat=rows[0]==replay
            if not repeat:
                raise RuntimeError("fixed seed replay differs: "+json.dumps([rows[0],replay]))
    if a.require_contact and not any(f["damage"]>0 for row in rows for f in row["rows"]):
        raise RuntimeError("no observed combat damage in smoke trials")
    summary=summarize(rows,a.heroes)
    report={"heroes":a.heroes,"repeat_equal":repeat,"summary":summary,"trials":rows}
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(report,ensure_ascii=False,allow_nan=False,indent=2),encoding="utf-8")
    print(json.dumps({"repeat_equal":repeat,**summary},ensure_ascii=False))


if __name__=="__main__":
    main()

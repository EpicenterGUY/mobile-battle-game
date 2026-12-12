"""B312f: Fulcrum S ammo-gate rule impact in the real engine (manual fixed-step frames, no balance writes).

Compares the B291 rule (S needs 2 rounds) with the owner's option 1 (S allowed from 1 round, still 1 round spent;
0 rounds and reload still refused). The rule is selected per run by overriding b291SkillReason in the page, so the
same build measures both. The local player (me = Fulcrum) holds basic fire through the real player input path and
presses S through the real input edge ('shift') under several S policies; a 1,000,000-HP dummy stands at 300 px.
Levels: 1 (practice), 5 and 10 (ascension growth; level 10 adds the ascension marksman gear, +2 rounds).
Metrics per 60 s: damage to the dummy, basic shots, S casts, S casts made at 1 round (= the round discarded), reloads.
Bots are not exercised: b291FulcrumBot has its own `ammo>1` S condition and never presses S at 1 round.
"""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import ROOT, select_hero

RUN = r"""({rule,policy,level,variant,seconds})=>{
 window.qaManualFrames=true;paused=false;clearInput();
 const old=b291SkillReason;
 b291SkillReason=function(a,k){
  if(a.hero===43&&(k===0||k===2)){
   if(a.reload>0)return '장전 중';
   if(k===0&&a.mutations[0]===2)return a.ammo>=b111Ammo(a)?'약실 가득 참':'';
   const need=k===2?1:(rule==='old'?2:1);
   if(a.ammo<need)return k===2?'탄약 필요':(need===2?'탄약 2발 필요':'탄약 필요');
   if(a.hero===43)return '';
  }
  return old(a,k);
 };
 try{
  mode=level>1?'ascension':'practice';elapsed=0;hitStop=0;shake=0;
  const H=HERO.findIndex(h=>h.id==='fulcrum');
  const a=make(H,0,600,true),foe=make(0,1,900);
  actors=[a,foe];me=a;shots=[];fx=[];walls=[];heroFields=[];
  for(const b of actors){resetIdentity(b);b.y=b.py=750;b.ground=true;b.protect=0;b.arrivalAt=-100;b.vx=b.vy=0;}
  platforms=[{x:0,y:750,w:W}];
  foe.dummy=true;foe.hp=1e6;foe.maxHpOverride=1e6;
  a.mutations=[variant,0];a.angle=0;a.face=1;
  if(level>1){a.b71Growth=true;a.level=level;a.items=level>=10?['asc_marksman']:[];}
  a.ammo=b111Ammo(a);
  const stat={shots:0,casts:0,castsAt1:0,reloads:0,damage:0};
  const fireFn=b291FulcrumShoot;b291FulcrumShoot=function(x){if(x===a)stat.shots++;return fireFn.apply(this,arguments);};
  const skillFn=b291FulcrumSkill;b291FulcrumSkill=function(x,k,v){if(x===a&&k===0){stat.casts++;if(x.ammo===1&&v!==2)stat.castsAt1++;}return skillFn.apply(this,arguments);};
  const reloadFn=reload;reload=function(x){const r0=x.reload;const out=reloadFn.apply(this,arguments);if(x===a&&r0<=0&&x.reload>0)stat.reloads++;return out;};
  const hp0=foe.hp;
  try{
   const n=Math.ceil(seconds/STEP);
   for(let i=0;i<n;i++){
    keys.clear();edges.clear();mouse.active=false;firing=true;
    const idx=b291RoundIndex(a);
    let press=false;
    if(policy==='spam')press=a.cool[0]<=0;
    else if(policy==='brake')press=a.cool[0]<=0&&idx===1;   // skip the shatter round to reach the brake round
    else if(policy==='last')press=a.cool[0]<=0&&a.ammo===1;  // player who presses S exactly at 1 round
    if(press)edges.add('shift');
    foe.hp=Math.max(foe.hp,1e5);foe.x=900;foe.vx=0;
    tick(STEP);
   }
  }finally{b291FulcrumShoot=fireFn;b291FulcrumSkill=skillFn;reload=reloadFn;}
  stat.damage=Math.round(a.contrib?.damage??0);
  stat.maxAmmo=b111Ammo(a);
  return stat;
 }finally{b291SkillReason=old;firing=false;}
}"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--seconds", type=float, default=60)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    rows = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/chromium")
        with serve(args.root) as url:
            context = browser.new_context(viewport={"width": 1280, "height": 800}, service_workers="block")
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url, wait_until="load")
            select_hero(page, 43)
            for level in (1, 5, 10):
                for variant in (0, 1, 2):
                    for policy in ("none", "spam", "brake", "last"):
                        pair = {}
                        for rule in ("old", "new"):
                            pair[rule] = page.evaluate(RUN, dict(rule=rule, policy=policy, level=level,
                                                                 variant=variant, seconds=args.seconds))
                        o, n = pair["old"], pair["new"]
                        delta = (n["damage"] - o["damage"]) / max(1, o["damage"]) * 100
                        rows.append(dict(level=level, variant=variant, policy=policy, old=o, new=n, damage_delta_pct=round(delta, 2)))
                        print(f"RULE L{level:<2} v{variant} {policy:5s} max{o['maxAmmo']} dmg {o['damage']}->{n['damage']} ({delta:+.2f}%) "
                              f"shots {o['shots']}->{n['shots']} S {o['casts']}->{n['casts']} S@1 {o['castsAt1']}->{n['castsAt1']} "
                              f"reload {o['reloads']}->{n['reloads']}", flush=True)
            assert not errors, errors
            context.close()
        browser.close()
    (args.out / "b312f-fulcrum-rule.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()

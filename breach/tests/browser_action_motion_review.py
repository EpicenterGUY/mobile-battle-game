"""Capture real input/engine action sequences for manual motion review.

Candidate evidence only: no naturalness score, approval, or runtime changes.
Run from repo root: python breach/tests/browser_action_motion_review.py --out /tmp/action-motion
"""
import argparse
import json
import math
from base64 import b64decode
from pathlib import Path

from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

DEFAULT = ("caliber", "halberd", "banneret", "glyph")
ACTIONS = ("basic", "moving-basic", "shift", "e", "q")
RELOAD_KNOWN = ("caliber", "switchback")
PROBE = """({prepare,id,side,action,capture})=>{
 const setup=eval(prepare);
 paused=true;elapsed=35;clearInput();mouse.active=true;
 setup({id,side,dist:135,charge:3,transcend:false});
 platforms=[{x:0,y:750,w:W}];
 for(const actor of actors)actor.locomotion=makeLocomotion(actor);
 const a=me;
 a.arrivalAt=-100;a.angle=side===1?0:Math.PI;syncFacing(a);
 if(action==='reload')a.ammo=2;
 const rows=[],legs=[],paint=drawSilhouetteLeg;
 drawSilhouetteLeg=function(actor,x,y,k,p,color,far){
  if(actor===a)legs.push({points:[x,y,k.x,k.y,p.x,p.y],sole:p.boot.soleY,far});
  return paint.apply(this,arguments);
 };
 const value=v=>Number.isFinite(v)?v:null;
 const active=()=>({attack:value(a.attack),cast:value(a.castTime),reload:value(a.reload),
  actionLock:value(a.actionLock),basicArt:!!a.basicArt,ammo:value(a.ammo),
  ult:value(a.ult),castKind:a.castKind??null});
 const frameImage=()=>{
  // Keep the full actual rendered actor crop at native pixel resolution.
  const w=Math.round(180*scale*dpr),h=Math.round(140*scale*dpr);
  const c=document.createElement('canvas');c.width=w;c.height=h;
  const g=c.getContext('2d');
  g.fillStyle='#182533';g.fillRect(0,0,w,h);
  g.drawImage(cv,Math.round((a.x-camX)*scale*dpr-w/2),
   Math.round((a.y-camY)*scale*dpr-h*.78),w,h,0,0,w,h);
  return c.toDataURL('image/png').split(',')[1];
 };
 try{
  // 12 pre-action ticks, then 360 ticks; render at 30 fps with actual engine steps.
  for(let frame=0;frame<=93;frame++){
   for(let k=0;k<4;k++){
    keys.clear();edges.clear();firing=false;fireQueued=false;
    if(action==='moving-basic')keys.add(side===1?'a':'d');
    if(frame===3&&k===0){
     if(action==='basic'||action==='moving-basic')firing=true;
     else edges.add({shift:'shift',e:'e',q:'q',reload:'r'}[action]);
    }
    if(frame===3&&(action==='basic'||action==='moving-basic'))firing=true;
    mouse.x=(a.x+side*135-camX)*scale;
    mouse.y=(a.y+bodyPose(a).sh-camY)*scale;
    tick(STEP);
   }
   shake=0;legs.length=0;qa.poses.length=0;
   render(1,0);
   const row={frame,time:elapsed,x:a.x,y:a.y,vx:a.vx,vy:a.vy,
     ground:a.ground,facing:a.face,angle:a.angle,phase:active(),
     legs:legs.slice(),poses:qa.poses.slice(),cueCount:qa.cues.length,
     hp:actors[1]?.hp??null};
   if(capture)row.image=frameImage();
   rows.push(row);
  }
 }finally{drawSilhouetteLeg=paint;clearInput();}
 return {id,side,action,rows,cues:qa.cues.slice()};
}"""


def inspect(rows, action):
    if len(rows) != 94 or any(r["frame"] != i for i, r in enumerate(rows)):
        raise ValueError("incomplete sequence")
    issues = []
    for row in rows:
        values = [row[k] for k in ("time", "x", "y", "vx", "vy", "angle")]
        if any(type(v) not in (int, float) or not math.isfinite(v) for v in values):
            issues.append({"frame": row["frame"], "kind": "invalid-actor-geometry"})
        if len(row["legs"]) != 2:
            issues.append({"frame": row["frame"], "kind": "leg-observer-incomplete"})
        if not row["poses"]:
            issues.append({"frame": row["frame"], "kind": "arm-observer-incomplete"})
        for limb in row["legs"]:
            coords = limb["points"] + [limb["sole"]]
            if len(coords) != 7 or any(type(v) not in (int, float) or not math.isfinite(v) for v in coords):
                issues.append({"frame": row["frame"], "kind": "invalid-leg-geometry"})
        for pose in row["poses"]:
            coords = pose["coordinates"]
            if len(coords) != 4 or any(type(v) not in (int, float) or not math.isfinite(v) for v in coords):
                issues.append({"frame": row["frame"], "kind": "invalid-arm-geometry"})
    pre = rows[2]
    post = rows[3:]
    def positive(v):
        return type(v) in (int, float) and math.isfinite(v) and v > 0
    if action == "reload":
        evidence = any(positive(r["phase"]["reload"]) or any(p.get("reload") for p in r["poses"]) for r in post)
    elif action in ("basic", "moving-basic"):
        evidence = any(positive(r["phase"]["attack"]) or r["phase"]["basicArt"] or
                       r["phase"]["ammo"] != pre["phase"]["ammo"] for r in post)
    elif action == "q":
        evidence = any(r["phase"]["ult"] != pre["phase"]["ult"] for r in post)
    else:
        evidence = any(r["cueCount"] > pre["cueCount"] or positive(r["phase"]["cast"]) for r in post)
    return {"action_signal_observed": evidence,
            "geometry_review_flags": issues,
            "coverage": "observed-signal" if evidence else "unconfirmed-action",
            "visual_approval": "not assigned"}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=ROOT)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--hero", action="append")
    p.add_argument("--action", action="append", choices=ACTIONS + ("reload",))
    p.add_argument("--no-images", action="store_true", help="geometry screen only; no visual approval")
    args = p.parse_args()
    heroes = tuple(dict.fromkeys(args.hero or DEFAULT))
    args.out.mkdir(parents=True, exist_ok=True)
    summary = []
    with serve(args.root.resolve()) as url, sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/chromium")
        try:
            page = browser.new_page(viewport={"width":1280,"height":800}, service_workers="block")
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page,34)
            page.evaluate(OBSERVE)
            page.evaluate("window.qaManualFrames=true;Math.random=()=>.37")
            build = page.evaluate("BREACH_BUILD")
            roster = page.evaluate("HERO.map(h=>h.id)")
            if len(roster)!=70 or len(set(roster))!=70 or not set(heroes)<=set(roster):
                raise ValueError("unexpected roster or unknown hero")
            for hero in heroes:
                actions = tuple(dict.fromkeys(args.action or (ACTIONS + (("reload",) if hero in RELOAD_KNOWN else ()))))
                if "reload" in actions and hero not in RELOAD_KNOWN:
                    raise ValueError("reload fixture not established for "+hero)
                for action in actions:
                    for side in (1,-1):
                        result = page.evaluate(PROBE, dict(prepare=PREPARE,id=hero,side=side,
                                                          action=action,capture=not args.no_images))
                        if errors:
                            raise RuntimeError(errors)
                        rows = result["rows"]
                        review = inspect(rows,action)
                        folder = args.out / f"{hero}-{action}-{side}"
                        folder.mkdir(parents=True,exist_ok=True)
                        captured = 0
                        for row in rows:
                            encoded = row.pop("image",None)
                            if encoded:
                                (folder / f"{row['frame']:03d}.png").write_bytes(b64decode(encoded))
                                captured += 1
                        if not args.no_images and captured != len(rows):
                            raise ValueError("missing image evidence")
                        result["review"] = review
                        (folder/"trace.json").write_text(json.dumps(result,ensure_ascii=False,allow_nan=False),encoding="utf-8")
                        summary.append(dict(hero=hero,action=action,side=side,frames=len(rows),
                                            images=captured,coverage=review["coverage"],
                                            geometry_flags=len(review["geometry_review_flags"]),folder=folder.name))
        finally:
            browser.close()
    report = {"build":build,"cases":summary,"visual_approval":"not assigned",
              "limits":"PC, base form, fixed-step input path. Signals are coverage hints, not proof of correct skill activation, contact, recovery, or naturalness. Unconfirmed actions require target-specific fixtures. No physical device or team balance approval."}
    (args.out/"action-motion-report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"build":build,"cases":len(summary),
                      "unconfirmed":sum(r["coverage"]=="unconfirmed-action" for r in summary),
                      "visual_approval":"not assigned"},ensure_ascii=False))


if __name__ == "__main__":
    main()

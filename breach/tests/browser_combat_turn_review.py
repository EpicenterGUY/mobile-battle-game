"""Actual combat input turn/shot evidence. No visual approval.
Run: python breach/tests/browser_combat_turn_review.py --out /tmp/breach-combat-turn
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

PROBE = """({prepare,id,side,scenario,metricsOnly})=>{
 const setup=eval(prepare),rows=[],images=[];
 elapsed=35;clearInput();
 setup({id,side:-side,dist:160,charge:0,transcend:false});
 const a=me,b=actors[1];
 a.arrivalAt=-100;a.angle=side===1?0:Math.PI;aim={x:side,y:0};syncFacing(a);
 platforms=[{x:0,y:750,w:W}];
 for(const t of actors)t.locomotion=makeLocomotion(t);
 const original=b170BeginArms,paintArm=b162PaintArm,mixRig=b437rMix,renderRig=b141RenderRig,shieldRig=b184AegisRig;
 const diagnostic=!metricsOnly&&id==='aegis';
 let pose=null,arms=[],stages=[];
 const stage=(name,r)=>({name,angle:r.angle,axis:Math.atan2(r.point(r.def.tip).y-r.point(0).y,r.point(r.def.tip).x-r.point(0).x),yaw:r.b437r?.yaw??null,bridge:!!r.b437r?.bridge});
 if(diagnostic){
  b437rMix=function(t,angle,w){const result=mixRig.apply(this,arguments);if(t===a)stages.push({...stage('mix',result),view:angle,weight:w});return result;};
  b184AegisRig=function(t,r){const result=shieldRig.apply(this,arguments);if(t===a)stages.push(stage('shield',result));return result;};
  b141RenderRig=function(t,r){if(t===a)stages.push(stage('render-in',r));const result=renderRig.apply(this,arguments);if(t===a)stages.push(stage('render-out',result));return result;};
 }
 b162PaintArm=function(t,ax,ay,hand,preferred,c,w,authored){
  const before=B169_WRISTS.get(t)?.length??0;
  const result=paintArm.apply(this,arguments);
  if(t===a){
   const wrist=B169_WRISTS.get(t)?.[before];
   if(wrist)arms.push({support:w<4,shoulder:[ax,ay],elbow:[wrist.ex,wrist.ey],hand:[wrist.x,wrist.y]});
  }
  return result;
 };
 b170BeginArms=function(t,rig,preview){
  if(t===a&&!preview){
   const tip=rig.point(rig.def.tip),origin=rig.point(0);
   const axis=Math.atan2(tip.y-origin.y,tip.x-origin.x);
   pose={angle:rig.angle,axis,origin:[origin.x,origin.y],tip:[tip.x,tip.y],rear:[rig.rear.x,rig.rear.y],
    front:[rig.front.x,rig.front.y],flip:rig.flip,bridge:!!rig.b437r?.bridge};
  }
  return original.apply(this,arguments);
 };
 const savedPaused=paused,savedRunning=running;
 paused=false;running=true;
 const capture=(frame)=>{
  const w=Math.round(180*scale*dpr),h=Math.round(145*scale*dpr);
  const c=document.createElement('canvas');c.width=w;c.height=h;
  const g=c.getContext('2d');g.fillStyle='#182533';g.fillRect(0,0,w,h);
  g.drawImage(cv,Math.round((a.x-camX)*scale*dpr-w/2),
   Math.round((a.y-camY)*scale*dpr-h*.78),w,h,0,0,w,h);
  images.push({frame,data:c.toDataURL('image/png').split(',')[1]});
 };
 try{
  const stopRestart=scenario==='stop-restart';
  for(let frame=0;frame<(stopRestart?120:60);frame++){
   const direction=stopRestart?side:frame<12?side:-side;
   for(let k=0;k<4;k++){
    keys.clear();edges.clear();fireQueued=false;firing=false;
    const moving=stopRestart?(frame<30||frame>=85):!['mouse-turn','mouse-arc','mouse-lower-arc'].includes(scenario)&&(scenario!=='turn-shot'||frame<13);
    if(moving)keys.add(direction===1?'d':'a');
    mouse.active=stopRestart||['mouse-turn','mouse-arc','mouse-lower-arc','retreat'].includes(scenario);
    if(mouse.active){
     const heading=scenario==='retreat'?side:direction;
     const isArc=scenario==='mouse-arc'||scenario==='mouse-lower-arc';
     const arc=isArc?Math.PI*Math.max(0,Math.min(1,(frame-11)/24))*(scenario==='mouse-lower-arc'?-1:1):0;
     const dx=isArc?side*Math.cos(arc):heading;
     mouse.x=(a.x+dx*150-camX)*scale;
     mouse.y=(a.y+bodyPose(a).sh-150*Math.sin(arc)-camY)*scale;
    }
    if(scenario==='turn-shot'&&frame===13&&k===0)firing=true;
    tick(STEP);
   }
   shake=0;pose=null;arms=[];stages=[];qa.poses.length=0;
   // A positive render delta matters: paused render(1,0) freezes turn interpolation.
   render(1,STEP*4);
   rows.push({frame,x:a.x,y:a.y,vx:a.vx,angle:a.angle,face:a.face,
    turn:B437R_TURNS.get(a)?.angle??a.angle,ammo:a.ammo,hp:b.hp,
    phase:{attack:a.attack,flash:a.flash,reload:a.reload},pose,arms:arms.slice(),grips:qa.poses.slice(),stages:stages.slice()});
   if(!metricsOnly&&(stopRestart?(frame%5===0||[29,30,31,84,85,86,119].includes(frame)):(frame>=9&&frame<=(scenario.endsWith('arc')?38:23)||frame===0||frame===59)))capture(frame);
  }
 }finally{
  b170BeginArms=original;b162PaintArm=paintArm;b437rMix=mixRig;b141RenderRig=renderRig;b184AegisRig=shieldRig;clearInput();paused=savedPaused;running=savedRunning;
 }
 return {id,side,scenario,rows,images};
}"""


def angle_error(a, b):
    return abs(math.atan2(math.sin(a-b), math.cos(a-b)))


def joint_screen(rows, is_arc):
    """Actual painted shoulder/elbow/hand evidence; no aesthetic or anatomy approval."""
    observed = 0
    linked = 0
    grip_peak = None
    max_upper = max_fore = 0.0
    jump = {"main": None, "support": None}
    missing = []
    duplicate = []
    prior = {}
    for row in rows:
        frame = row["frame"]
        current = {}
        for arm in row["arms"]:
            role = "support" if arm["support"] else "main"
            shoulder, elbow, hand = (arm[k] for k in ("shoulder", "elbow", "hand"))
            assert all(math.isfinite(v) for p in (shoulder, elbow, hand) for v in p), ("arm geometry", frame, role)
            max_upper = max(max_upper, math.dist(shoulder, elbow))
            max_fore = max(max_fore, math.dist(elbow, hand))
            if role in current:
                duplicate.append({"frame": frame, "role": role})
                continue
            current[role] = [elbow[0]-shoulder[0], elbow[1]-shoulder[1]]
        if not current:
            missing.append(frame)
        else:
            observed += 1
        # Only compare consecutive samples with a unique role in each; abrupt turns
        # and continuous arcs are reported separately by scenario, not hard-gated.
        duplicates = {d["role"] for d in duplicate if d["frame"] == frame}
        for role, point in current.items():
            if role in prior and role not in duplicates:
                delta = math.dist(prior[role], point)
                if jump[role] is None or delta > jump[role]["delta_px"]:
                    jump[role] = {"frame": frame, "delta_px": delta}
        prior = {k:v for k,v in current.items() if k not in duplicates}
        for grip in row["grips"]:
            if grip["linked"]:
                v = grip["grip"]
                assert isinstance(v, (int, float)) and math.isfinite(v), ("invalid linked grip", frame)
                linked += 1
                grip_peak = v if grip_peak is None else max(grip_peak, v)
    return {"observed_frames": observed, "missing_frames": missing,
            "duplicate_role_samples": duplicate,
            "linked_samples": linked, "max_linked_grip_gap_px": grip_peak,
            "max_upper_projected_px": max_upper if observed else None,
            "max_forearm_projected_px": max_fore if observed else None,
            "peak_relative_elbow_step": jump, "continuous_arc": is_arc,
            "limits": "b162PaintArm paths only; projected lengths and jumps are screening metrics; other render paths and layer/wrist appearance need image review"}


def review(trace, observe_horizontal=False, assert_seam=False):
    rows = trace["rows"]
    side, scenario = trace["side"], trace["scenario"]
    expected_frames = 120 if scenario == 'stop-restart' else 60
    assert len(rows) == expected_frames and [r["frame"] for r in rows] == list(range(expected_frames))
    for r in rows:
        p = r["pose"]
        assert p is not None, (trace["id"], scenario, r["frame"], "missing render rig")
        values = [r[k] for k in ("x","y","vx","angle","turn","ammo","hp")]
        values += [p["angle"], p["axis"], *p["origin"], *p["tip"], *p["rear"], *p["front"]]
        assert all(math.isfinite(v) for v in values), (scenario, r["frame"], "nonfinite geometry")
    if scenario == 'stop-restart':
        speed = [r['vx']*side for r in rows]
        assert max(speed[:30]) > 30, 'initial acceleration not observed'
        stopped = [i for i in range(30,85) if abs(speed[i]) <= 1]
        assert len(stopped) >= 5 and all(abs(v)<=1 for v in speed[80:85]), 'complete stop not observed'
        assert max(speed[85:]) > 30, 'restart not observed'
        assert all(r['face']==side for r in rows), 'unexpected aim reversal'
        return {'stop_frame':stopped[0], 'restart_frame':next(i for i in range(85,120) if speed[i]>1), 'peak_speed_px_s':max(speed), 'peak_stop_displacement_px':abs(rows[84]['x']-rows[29]['x']), 'joint_screen':joint_screen(rows,False), 'visual_approval':'not assigned'}
    pre, change = rows[11], rows[12]
    assert pre["face"] == side, (scenario, "initial facing")
    if scenario in ("keyboard-turn","turn-shot"):
        assert change["face"] == -side, (scenario, "movement direction did not change")
        assert angle_error(change["angle"],change["turn"]) < 1e-7, (scenario, "directional turn became aim sweep")
        assert all(angle_error(r["angle"],r["turn"]) < 1e-7 for r in rows[12:13])
    if scenario == "retreat":
        assert all(r["face"] == side for r in rows), "retreat changed aim facing"
        assert any(r["vx"]*side < -10 for r in rows[16:]), "retreat movement not observed"
    if scenario == "keyboard-turn":
        assert any(r["vx"]*side < -10 for r in rows[16:]), "reverse velocity not observed"
    if scenario == "mouse-turn":
        assert change["face"] == -side, "mouse aim did not change"
        if not observe_horizontal:
            assert angle_error(change["angle"],change["turn"]) < 1e-7, "horizontal mouse turn swept vertically"
            assert max(math.degrees(angle_error(r["pose"]["angle"],r["angle"])) for r in rows[12:24]) < 25, "visual turn error remains excessive"
    is_arc=scenario in ("mouse-arc","mouse-lower-arc")
    if is_arc:
        assert rows[-1]["face"] == -side, "continuous aim did not cross sides"
        vertical_sign=-1 if scenario=="mouse-arc" else 1
        assert max(vertical_sign*math.sin(r["angle"]) for r in rows[12:36]) > .95, "vertical aiming not exercised"
        assert max(angle_error(a["angle"],b["angle"]) for a,b in zip(rows,rows[1:])) < .2, "continuous aim fixture jumped"
        assert max(angle_error(a["turn"],b["turn"]) for a,b in zip(rows,rows[1:])) < .25, "continuous aim interpolation jumped"
    if scenario == "turn-shot":
        assert rows[-1]["ammo"] < pre["ammo"], "turn shot did not consume ammunition"
        assert rows[-1]["hp"] < pre["hp"], "turn shot did not hit"
    window = rows[12:37] if is_arc else rows[12:24]
    vertical=min(window,key=lambda r: abs(math.cos(r["angle"]))) if is_arc else None
    vertical_axis_error=math.degrees(angle_error(vertical["pose"]["axis"],vertical["angle"])) if vertical else None
    if assert_seam and vertical and abs(math.cos(vertical["angle"]))<.08:
        assert vertical_axis_error<90, (trace["id"],scenario,side,vertical["frame"],vertical_axis_error,"barrel points into opposite hemisphere")
    peak=max(window,key=lambda r: angle_error(r["pose"]["angle"],r["angle"]))
    return {"peak_visual_angle_error_deg":math.degrees(angle_error(peak["pose"]["angle"],peak["angle"])),
            "peak_visual_angle_error_frame":peak["frame"],
            "peak_axis_error_deg":max(math.degrees(angle_error(r["pose"]["axis"],r["angle"])) for r in window),
            "peak_rig_axis_disagreement_deg":max(math.degrees(angle_error(r["pose"]["axis"],r["pose"]["angle"])) for r in window),
            "vertical_axis_error_deg":vertical_axis_error,
            "vertical_frame":vertical["frame"] if vertical else None,
            "peak_turn_angle_error_deg":max(math.degrees(angle_error(r["turn"],r["angle"])) for r in window),
            "lowest_tip_clearance_px":min(-r["pose"]["tip"][1] for r in window),
            "shot_damage":pre["hp"]-rows[-1]["hp"],
            "joint_screen":joint_screen(rows,is_arc),
            "vertical_stages":vertical.get('stages',[]) if vertical else [],
            "visual_approval":"not assigned"}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=ROOT)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--hero",action="append")
    p.add_argument("--scenario",action="append",choices=("keyboard-turn","retreat","mouse-turn","turn-shot","mouse-arc","mouse-lower-arc","stop-restart"))
    p.add_argument("--gun-screen",action="store_true",help="All actual equipment=gun IDs; numerical mouse screen only")
    p.add_argument("--observe-horizontal",action="store_true",help="Record historical horizontal failures rather than asserting candidate threshold")
    p.add_argument("--assert-seam",action="store_true",help="Require representative vertical barrel hemisphere; candidate only")
    args=p.parse_args()
    if args.gun_screen and args.hero:
        p.error("--gun-screen and --hero are mutually exclusive")
    heroes=tuple(dict.fromkeys(args.hero or ("caliber",)))
    args.out.mkdir(parents=True,exist_ok=True)
    summary=[]
    with serve(args.root.resolve()) as url, sync_playwright() as pw:
        with pw.chromium.launch(executable_path="/usr/bin/chromium") as browser:
            page=browser.new_page(viewport={"width":1280,"height":800},service_workers="block")
            errors=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page,34)
            page.evaluate(OBSERVE)
            page.evaluate("window.qaManualFrames=true;Math.random=()=>.37")
            build=page.evaluate("BREACH_BUILD")
            roster=page.evaluate("HERO.map(h=>h.id)")
            if args.assert_seam:
                assert page.evaluate("""()=>{const L=Math.PI-.13,R=.13,up=-Math.PI/2,down=Math.PI/2;
                    const same=(a,b)=>Math.abs(b437rDelta(a,b))<1e-8;
                    return same(L+b437rGunSeamDelta(L,R,up)*.5,up)&&same(L+b437rGunSeamDelta(L,R,down)*.5,down)&&
                       same(L+b437rGunSeamDelta(L,R,up),R)&&same(b437rGunSeamDelta(-1.6,-1.4,up),.2)}"""),"gun seam angular fixture"
            if args.gun_screen:
                heroes=tuple(page.evaluate("HERO.filter((h,i)=>B147_EQUIPMENT[i]==='gun').map(h=>h.id)"))
                assert heroes and len(heroes)==len(set(heroes))
            assert len(roster)==70 and set(heroes)<=set(roster)
            for hero in heroes:
                for scenario in tuple(dict.fromkeys(args.scenario or (("mouse-turn","mouse-arc","mouse-lower-arc") if args.gun_screen else ("keyboard-turn","retreat","mouse-turn","turn-shot","mouse-arc","mouse-lower-arc")))):
                    for side in (1,-1):
                        trace=page.evaluate(PROBE,dict(prepare=PREPARE,id=hero,side=side,scenario=scenario,metricsOnly=args.gun_screen))
                        assert not errors,errors
                        folder=args.out/f"{hero}-{scenario}-{side}"
                        folder.mkdir(exist_ok=True)
                        images=trace.pop("images")
                        for im in images:
                            (folder/f"{im['frame']:03d}.png").write_bytes(b64decode(im["data"]))
                        (folder/"trace.json").write_text(json.dumps(trace,allow_nan=False),encoding="utf-8")
                        result=review(trace,observe_horizontal=args.observe_horizontal or args.gun_screen,assert_seam=args.assert_seam)
                        summary.append(dict(hero=hero,scenario=scenario,side=side,frames=len(trace['rows']),images=len(images),**result))
    report={"build":build,"heroes":list(heroes),"cases":summary,"gun_screen":args.gun_screen,"limits":"Actual practice tick/render, PC base form. Gun screen is numeric only and observes horizontal failures; visual angle and clearance are measurements, not aesthetic approval."}
    (args.out/"combat-turn-report.json").write_text(json.dumps(report,indent=2,allow_nan=False),encoding="utf-8")
    print(json.dumps(report))


if __name__=="__main__":
    main()

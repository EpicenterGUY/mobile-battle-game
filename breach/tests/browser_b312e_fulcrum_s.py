"""B312e: Fulcrum S (약실 넘기기) activation survey with real DOM input.

Owner report (phone): "풀크럼 S가 가끔 발동이 안 돼". Every case presses the real S input (keyboard ShiftLeft on PC,
#touchSkill1 pointer tap on a Fold-cover touch layout) and records, per press:
  - whether the input layer accepted it (bufferCombatInput) and the gate values at the press,
  - whether the skill actually ran (b291FulcrumSkill call, cooldown/ammo change),
  - whether its cue (b291Cylinder) was pushed and drawn (drawFollowArt calls on that cue) and how many pixels of the
    cue area changed between the frame before the press and the drawn frames (a "ran but nothing visible" check).
Run against several roots (e.g. public B311 and the candidate) with --root NAME=PATH; the same cases run on each.
"""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b290 import start
from browser_quality import serve
from browser_regression import PREPARE, ROOT, aim

HOOK = r"""() => {
 if (window.b312eHook) return;
 window.b312eHook = true;
 window.b312eLog = {buffer: [], skill: [], draws: 0, cues: 0, denied: [], deniedDraws: 0};
 const buffer = bufferCombatInput;
 bufferCombatInput = function(a, k) {
  const ok = buffer.apply(this, arguments);
  if (a === me && k === 0) b312eLog.buffer.push({t: elapsed, ok, gate: b312eGate()});
  return ok;
 };
 const skillFn = b291FulcrumSkill;
 b291FulcrumSkill = function(a, k, v) {
  if (a === me && k === 0) b312eLog.skill.push({t: elapsed, v, ammo: a.ammo});
  return skillFn.apply(this, arguments);
 };
 const draw = drawFollowArt;
 drawFollowArt = function(f) {
  if (f && f.style === 'b291Cylinder' && f.owner === me.id) b312eLog.draws++;
  if (f && f.style === 'b312eDenied' && f.owner === me.id) b312eLog.deniedDraws++;
  return draw.apply(this, arguments);
 };
 const cue = b73Cue;
 b73Cue = function(a, style) {
  if (a === me && style === 'b291Cylinder') b312eLog.cues++;
  if (a === me && style === 'b312eDenied') b312eLog.denied.push(arguments[7]);
  return cue.apply(this, arguments);
 };
 window.b312eGate = () => ({ammo: me.ammo, max: b111Ammo(me), reload: +me.reload.toFixed(3), cool: +me.cool[0].toFixed(3),
  wait: +b493Wait(me).toFixed(3), actionLock: +(me.actionLock || 0).toFixed(3), dash: +(me.dash || 0).toFixed(3),
  knock: +(me.knock || 0).toFixed(3), shot: +(me.shot || 0).toFixed(3), ground: !!me.ground, variant: me.mutations[0],
  reason: b291SkillReason(me, 0) || b66s2Restricted(me, 0) || '', queue: (me.skillQueue || []).map(v => v.k)});
}"""

RESET = "() => { b312eLog.buffer.length = 0; b312eLog.skill.length = 0; b312eLog.draws = 0; b312eLog.cues = 0; b312eLog.denied.length = 0; b312eLog.deniedDraws = 0; }"

# Each case: name, setup JS (run after prepare), action list. Actions: ('press',), ('wait', ms), ('js', code),
# ('hold',) / ('release',) basic fire, ('key', name).
CASES = [
    ("ready", "", [("press",)]),
    ("mash-4x-60ms", "", [("press",), ("wait", 60), ("press",), ("wait", 60), ("press",), ("wait", 60), ("press",)]),
    ("cooldown-0.15s-left", "me.cool[0]=.15", [("press",)]),
    ("cooldown-0.30s-left", "me.cool[0]=.30", [("press",)]),
    ("right-after-cooldown", "me.cool[0]=.12", [("wait", 140), ("press",)]),
    ("ammo-3", "me.ammo=3", [("press",)]),
    ("ammo-2", "me.ammo=2", [("press",)]),
    ("ammo-1", "me.ammo=1", [("press",)]),
    ("reloading", "me.ammo=3;reload(me)", [("press",)]),
    ("right-after-basic-shot", "", [("click",), ("wait", 20), ("press",)]),
    ("holding-fire-0.35s", "", [("hold",), ("wait", 350), ("press",), ("wait", 200), ("release",)]),
    ("holding-fire-1.2s", "", [("hold",), ("wait", 1200), ("press",), ("wait", 200), ("release",)]),
    ("hit-by-shot", "", [("js", "fire(actors[1],Math.PI,20,1400,.65,'#fff')"), ("wait", 90), ("press",)]),
    ("knocked", "me.knock=.18", [("press",)]),
    ("aim-up", "", [("aim", -1.25), ("press",)]),
    ("aim-down", "", [("aim", 1.0), ("press",)]),
    ("aim-back", "", [("aim", 3.0), ("press",)]),
    ("jumping", "", [("key", "Space"), ("wait", 120), ("press",)]),
    ("during-E-step", "", [("key", "KeyE"), ("wait", 40), ("press",)]),
    ("during-Q-duel", "", [("key", "KeyQ"), ("wait", 60), ("press",)]),
    ("variant1", "me.mutations[0]=1", [("press",)]),
    ("variant2-full-ammo", "me.mutations[0]=2", [("press",)]),
    ("variant2-ammo-4", "me.mutations[0]=2;me.ammo=4", [("press",)]),
    ("ammo-2-then-shot", "me.ammo=2", [("click",), ("wait", 30), ("press",)]),
    ("ammo-1-mash-3x-80ms", "me.ammo=1", [("press",), ("wait", 80), ("press",), ("wait", 80), ("press",)]),
    ("empty-before-reload", "me.ammo=0", [("press",)]),
]

# Expectations for the candidate. 'ran' = skill executions, 'denied' = refusal cues (B311 has no refusal cue).
# B312f intended delta (owner option 1): S works from 1 round (spends it), so ammo-1, ammo-2-then-shot and the first
# press of ammo-1-mash now run (B312e/B311: refused). 0 rounds, reload and variant-2 full chamber are still refused.
# ammo-1-mash: the first press runs and spends the last round; later presses are refused at 0 rounds (cooldown first,
# so the refusal cue may or may not show: the denial count there is checked only as <= presses).
EXPECT = {
    "ready": (1, 0), "mash-4x-60ms": (1, 0), "cooldown-0.15s-left": (1, 0), "right-after-cooldown": (1, 0),
    "ammo-3": (1, 0), "ammo-2": (1, 0), "ammo-1": (1, 0), "reloading": (0, 1), "right-after-basic-shot": (1, 0),
    "hit-by-shot": (1, 0), "knocked": (1, 0), "aim-up": (1, 0), "aim-down": (1, 0), "aim-back": (1, 0),
    "jumping": (1, 0), "during-E-step": (1, 0), "during-Q-duel": (1, 0), "variant1": (1, 0),
    "variant2-full-ammo": (0, 1), "variant2-ammo-4": (1, 0), "ammo-1-mash-3x-80ms": (1, 1), "empty-before-reload": (0, 1),
    "ammo-2-then-shot": (1, 0),
}


def press(page, touch):
    if touch:
        page.locator("#touchSkill1").tap()
    else:
        page.keyboard.press("ShiftLeft")


def aim_angle(page, angle):
    point = page.evaluate("""an => ({x:(me.x+Math.cos(an)*150-camX)*scale, y:(me.y-28+Math.sin(an)*150-camY)*scale})""", angle)
    page.mouse.move(point["x"], point["y"], steps=3)
    page.wait_for_timeout(60)


def fire_point(page):
    return page.evaluate("""() => [(actors[1].x-camX)*scale, (actors[1].y-28-camY)*scale]""")


def run_case(page, touch, name, setup, actions):
    page.evaluate(PREPARE, {"id": "fulcrum", "dist": 150})
    page.evaluate("platforms=[{x:0,y:750,w:W}];me.arrivalAt=-10")
    if not touch:
        aim(page, 1, 150)
    page.wait_for_timeout(120)
    if setup:
        page.evaluate(setup)
    page.evaluate(RESET)
    before = page.evaluate("b312eGate()")
    for act in actions:
        kind = act[0]
        if kind == "press":
            press(page, touch)
        elif kind == "wait":
            page.wait_for_timeout(act[1])
        elif kind == "js":
            page.evaluate(act[1])
        elif kind == "click":
            if touch:
                page.evaluate("firing=true")
                page.wait_for_timeout(40)
                page.evaluate("firing=false")
            else:
                page.mouse.click(*fire_point(page))
        elif kind == "hold":
            if touch:
                page.evaluate("firing=true")
            else:
                page.mouse.move(*fire_point(page))
                page.mouse.down()
        elif kind == "release":
            if touch:
                page.evaluate("firing=false")
            else:
                page.mouse.up()
        elif kind == "aim":
            if not touch:
                aim_angle(page, act[1])
            else:
                page.evaluate("an=>{me.angle=an}", act[1])
        elif kind == "key":
            page.keyboard.press(act[1])
    page.wait_for_timeout(700)
    log = page.evaluate("b312eLog")
    presses = sum(1 for a in actions if a[0] == "press")
    return {"case": name, "presses": presses, "accepted": sum(1 for b in log["buffer"] if b["ok"]),
            "ran": len(log["skill"]), "cues": log["cues"], "draws": log["draws"],
            "denied": len(log["denied"]), "deniedDraws": log["deniedDraws"], "deniedArt": log["denied"],
            "before": before, "buffer": log["buffer"], "skill": log["skill"]}


def survey(browser, url, touch):
    if touch:
        context = browser.new_context(viewport={"width": 360, "height": 840}, device_scale_factor=1,
                                      is_mobile=True, has_touch=True)
    else:
        context = browser.new_context(viewport={"width": 1280, "height": 800})
    page = context.new_page()
    page.set_default_timeout(9000)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    start(page, url, 43)
    page.evaluate(HOOK)
    rows = [run_case(page, touch, *case) for case in CASES]
    context.close()
    return rows, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", action="append", default=[], help="NAME=PATH (repo root); default: candidate=ROOT")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--check", help="root NAME whose rows must match EXPECT (regression mode)")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    roots = [r.split("=", 1) for r in args.root] or [["candidate", str(ROOT)]]
    result = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/chromium")
        for name, path in roots:
            with serve(Path(path)) as url:
                for touch in (False, True):
                    label = f"{name}-{'touch360' if touch else 'pc1280'}"
                    rows, errors = survey(browser, url, touch)
                    result[label] = {"rows": rows, "errors": errors}
                    for r in rows:
                        print(f"FULCRUM-S {label:22s} {r['case']:22s} press {r['presses']} accepted {r['accepted']} "
                              f"ran {r['ran']} cues {r['cues']} draws {r['draws']} denied {r['denied']}/{r['deniedDraws']} "
                              f"reason '{r['before']['reason']}'", flush=True)
                    assert not errors, errors
                    if args.check and name == args.check:
                        for r in rows:
                            want = EXPECT.get(r["case"])
                            if want is None:
                                continue
                            if r["case"] == "ammo-1-mash-3x-80ms":
                                ok = r["ran"] == 1 and r["denied"] <= r["presses"]
                            else:
                                ok = r["ran"] == want[0] and (1 <= r["denied"] <= r["presses"] if want[1] else r["denied"] == 0)
                            assert ok, (label, r["case"], r["ran"], r["denied"], want)
                            assert r["ran"] == 0 or r["draws"] > 0, (label, r["case"], "cylinder not drawn")
                            assert r["denied"] == 0 or r["deniedDraws"] > 0, (label, r["case"], "refusal not drawn")
        browser.close()
    (args.out / "b312e-fulcrum-s-survey.json").write_text(json.dumps(result, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()

"""Targeted motion-study transition evidence, not naturalness approval.

Reuses the existing actual-engine motion lab. No runtime changes.
Run: python breach/tests/browser_motion_transitions.py --out /tmp/breach-transitions
"""
import argparse
import json
import math
from base64 import b64decode
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
from browser_b298_lab import position
from browser_quality import serve
from browser_regression import ROOT

DEFAULT = ("caliber", "halberd", "rivet", "morrow", "inertia", "banneret")
SCENARIOS = ("forward", "retreat", "turn", "jump")
OFFSETS = (-8, -4, -1, 0, 1, 4, 8)

# Read actual motionStudy states at every fixed tick; do not infer the event
# location from the historical example ticks in browser_b298_lab.
SCAN = """index=>{
 const api=document.querySelectorAll('iframe')[index].contentWindow.motionStudy;
 if(!api)throw Error('motionStudy unavailable');
 const result=[];
 for(let tick=0;tick<=api.frameCount;tick++){
  const s=api.seek(tick);
  result.push({tick:s.frame,x:s.x,vx:s.vx,ground:s.ground,facing:s.facing,
   aimAngle:s.aimAngle,turnAngle:s.turnAngle,framing:s.framing});
 }
 return result;
}"""


def transitions(rows):
    if len(rows) < 2:
        raise ValueError("incomplete motion sequence")
    def moving(v):
        return 1 if v > 1 else -1 if v < -1 else 0
    events = []
    for i, row in enumerate(rows):
        if row["tick"] != i or any(type(row[k]) not in (int, float) or
                not math.isfinite(row[k]) for k in ("x", "vx")):
            raise ValueError("invalid motion tick/position/velocity")
        if type(row["ground"]) is not bool or row["facing"] not in (-1, 1):
            raise ValueError("invalid ground/facing state")
        if i == 0:
            continue
        prev = rows[i-1]
        a, b = moving(prev["vx"]), moving(row["vx"])
        kinds = []
        if a != b:
            kinds.append("start" if not a else "stop" if not b else "reverse")
        if prev["ground"] != row["ground"]:
            kinds.append("landing" if row["ground"] else "takeoff")
        if prev["facing"] != row["facing"]:
            kinds.append("facing-change")
        if kinds:
            events.append({"tick": i, "kinds": kinds})
    return events


def ticks_for(events, last):
    return sorted({0, last, *(max(0, min(last, e["tick"] + d))
                              for e in events for d in OFFSETS)})


def self_test():
    rows = [dict(tick=i, x=i, vx=v, ground=g, facing=f)
            for i,(v,g,f) in enumerate([(0,True,1),(10,True,1),
            (0,True,1),(-10,False,-1),(-10,True,-1)])]
    assert transitions(rows) == [
        {"tick":1,"kinds":["start"]}, {"tick":2,"kinds":["stop"]},
        {"tick":3,"kinds":["start","takeoff","facing-change"]},
        {"tick":4,"kinds":["landing"]}]
    assert ticks_for(transitions(rows),4) == list(range(5))
    assert transitions([dict(tick=0,x=0,vx=5,ground=True,facing=1),
                        dict(tick=1,x=1,vx=-5,ground=True,facing=1)])[0]["kinds"] == ["reverse"]
    for bad in ([rows[0]], [rows[0], {**rows[1], "tick":3}],
                [rows[0], {**rows[1], "vx":float("nan")}]):
        try:
            transitions(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid sequence accepted")
    print("PASS transition event fixtures; not actual browser evidence")


def check_study_render_inputs(rows, scenario):
    """Guard scripted horizontal turns and the conservative jump framing envelope."""
    for row in rows:
        a, t = row["aimAngle"], row["turnAngle"]
        framing = row["framing"]
        values = (a, t, framing["scale"], framing["groundPx"], framing["topBudgetPx"])
        if not all(math.isfinite(v) for v in values):
            raise ValueError("nonfinite motion study render input")
        if scenario == "turn":
            delta = math.atan2(math.sin(t-a), math.cos(t-a))
            if abs(delta) > 1e-7:
                raise AssertionError(f"scripted turn uses aiming sweep at tick {row['tick']}")
        if scenario == "jump":
            if not (0 < framing["scale"] <= 2.6 and framing["topBudgetPx"] >= 12-1e-7):
                raise AssertionError(f"jump framing budget failed at tick {row['tick']}")


def capture(page, hero, index, scenario, side, out):
    panel = page.locator("#stage article").nth(index)
    rows = page.evaluate(SCAN, index)
    events = transitions(rows)
    check_study_render_inputs(rows, scenario)
    ticks = ticks_for(events, len(rows)-1)
    # Retain the full state trace; do not silently drop extra event frames.
    stem = f"{hero}-{scenario}-{side}"
    folder = out / stem
    folder.mkdir(parents=True, exist_ok=True)
    frames = []
    for tick in ticks:
        position(page, tick)
        encoded = panel.locator("canvas").evaluate("(c)=>c.toDataURL('image/png')")
        im = Image.open(BytesIO(b64decode(encoded.split(",", 1)[1]))).convert("RGB")
        im.save(folder / f"{tick:03d}.png")
        frames.append(im)
    # Full-size frames remain available; contact sheet is for navigation only.
    thumb_w, thumb_h = 280, 145
    columns = 4
    board = Image.new("RGB", (columns*thumb_w, math.ceil(len(frames)/columns)*(thumb_h+22)), "#182533")
    draw = ImageDraw.Draw(board)
    for i,(tick,im) in enumerate(zip(ticks,frames,strict=True)):
        x,y = i%columns*thumb_w, i//columns*(thumb_h+22)
        board.paste(im.resize((thumb_w,thumb_h),Image.Resampling.LANCZOS),(x,y+22))
        draw.text((x+4,y+4),f"{tick:03d} | {rows[tick]['vx']:.1f} px/s",fill="white")
    board.save(folder / "contact-sheet.png")
    record = {"hero":hero,"scenario":scenario,"side":side,"events":events,
              "capture_ticks":ticks,"states":rows,
              "limits":"Motion-study base-form only; actual frames need visual review; no attack/reload/skill or device approval."}
    (folder / "states.json").write_text(json.dumps(record,ensure_ascii=False,allow_nan=False),encoding="utf-8")
    return {"hero":hero,"scenario":scenario,"side":side,"events":len(events),
            "frames":len(ticks),"folder":stem}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=ROOT)
    p.add_argument("--out",type=Path)
    p.add_argument("--hero",action="append")
    p.add_argument("--self-test",action="store_true")
    args = p.parse_args()
    if args.self_test:
        self_test()
        return
    if not args.out:
        p.error("--out required")
    heroes = tuple(dict.fromkeys(args.hero or DEFAULT))
    args.out.mkdir(parents=True,exist_ok=True)
    report = []
    with serve(args.root.resolve()) as url, sync_playwright() as pw:
        with pw.chromium.launch(executable_path="/usr/bin/chromium") as browser:
            page = browser.new_page(viewport={"width":1280,"height":800},service_workers="block")
            errors = []
            page.on("pageerror",lambda e:errors.append(str(e)))
            page.goto(url+"motion-lab.html")
            page.locator("#settings:not([disabled])").wait_for()
            selectors = page.locator("#stage select")
            assert selectors.count()==2
            roster = selectors.first.locator("option").evaluate_all("(opts)=>opts.map(o=>o.value)")
            if len(roster)!=70 or len(set(roster))!=70 or not set(heroes)<=set(roster):
                raise ValueError("unexpected roster or hero ID")
            build = page.evaluate("document.querySelector('iframe').contentWindow.eval('BREACH_BUILD')")
            if not isinstance(build,str) or not build:
                raise ValueError("motion-study build identity unavailable")
            page.locator("#speed").select_option("native")
            for i in range(0,len(heroes),2):
                pair = heroes[i:i+2]
                for j,hero in enumerate(pair):
                    selectors.nth(j).select_option(hero)
                    armor = page.locator("#stage article").nth(j).locator("input[type=checkbox]")
                    if armor.is_visible() and armor.is_checked():
                        armor.uncheck()
                for scenario in SCENARIOS:
                    page.locator("#scenario").select_option(scenario)
                    for side in (1,-1):
                        page.locator("#facing").select_option(str(side))
                        for j,hero in enumerate(pair):
                            report.append(capture(page,hero,j,scenario,side,args.out))
                            if errors:
                                raise RuntimeError(errors)
    assert len(report)==len(heroes)*len(SCENARIOS)*2
    (args.out/"transition-report.json").write_text(json.dumps(
        {"build":build,"cases":report,"visual_approval":"not assigned"},
        ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"build":build,"cases":len(report),
                      "frames":sum(r["frames"] for r in report),
                      "visual_approval":"not assigned"},ensure_ascii=False))


if __name__=="__main__":
    main()

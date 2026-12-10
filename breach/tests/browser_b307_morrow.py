"""B307 Morrow rescue rework: real DOM input and rendered captures.

Run from the repository root:
  python breach/tests/browser_b307_morrow.py --screenshots /tmp/b307-morrow
PC uses keyboard/mouse; Fold7 cover/inner use touch buttons. Captures are frozen engine frames
(paused, stepped with the real tick) so flight, tag and resolution moments are reproducible.
"""
import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b286 import cue, ready
from browser_b290 import capture, start
from browser_quality import serve
from browser_regression import PREPARE, ROOT, aim

MORROW = 52


def scene(page, side, ally_dx, ally_ratio=.4, foe_dx=320):
    page.evaluate(PREPARE, {"id": "morrow", "side": side, "dist": foe_dx})
    page.evaluate("""({side,allyDx,ratio}) => {
      platforms=[{x:0,y:750,w:W}];me.arrivalAt=-10;me.cool=[0,0,0,0,0];
      const b=actors[2];b.x=b.px=me.x+side*allyDx;b.hp=maxHP(b)*ratio;b.dummy=true;
      qa.cues.length=0;
    }""", {"side": side, "allyDx": ally_dx, "ratio": ally_ratio})


def aim_at(page, dx, y):
    point = page.evaluate("""({dx,y}) => ({x:(me.x+dx-camX)*scale, y:(y-camY)*scale})""", {"dx": dx, "y": y})
    page.mouse.move(point["x"], point["y"], steps=3)
    page.wait_for_function("dx => Math.cos(me.angle)*Math.sign(dx) > .5", arg=dx)


def freeze(page):
    page.evaluate("paused=true")


def step(page, seconds):
    page.evaluate("s=>{for(let i=0;i<Math.round(s/STEP);i++)tick(STEP);render(1,0);}", seconds)


def shot(page, out, name, low=False):
    if not out:
        return
    page.evaluate("low=>{reduceMotion=low;render(1,0);}", low)
    capture(page, 620, 330, 250).save(out / f"{name}.png")
    page.evaluate("reduceMotion=false")


def pc(page, url, out):
    start(page, url, MORROW)
    for side, label in ((1, "right"), (-1, "left")):
        # Direct aim: the flare travels and tags the first injured ally on the line.
        scene(page, side, 130)
        aim(page, side, 130)
        page.keyboard.press("ShiftLeft")
        page.wait_for_function("!!me.b307Morrow?.flare||!!me.b307Morrow?.tag")
        freeze(page)
        if page.evaluate("!!me.b307Morrow.flare"):
            shot(page, out, f"pc-{label}-s1-flight")
        step(page, .25)
        assert page.evaluate("b307MorrowTagged(me)?.target===actors[2]&&b307MorrowTagged(me).direct")
        shot(page, out, f"pc-{label}-s1-tag")
        shot(page, out, f"pc-{label}-s1-tag-low", low=True)
        page.evaluate("paused=false")
        ready(page)
        # Beacon: the flare strikes the floor and the patient near the impact is tagged.
        scene(page, side, 235, .25)
        aim_at(page, side*150, 748)
        page.keyboard.press("ShiftLeft")
        page.wait_for_function("!!me.b307Morrow?.flare||!!me.b307Morrow?.tag")
        freeze(page)
        step(page, .4)
        assert page.evaluate("b307MorrowTagged(me)?.beacon?.grounded===true"), page.evaluate("me.b307Morrow")
        shot(page, out, f"pc-{label}-s1-beacon")
        page.evaluate("paused=false")
        ready(page)
    print("PC keyboard/mouse: S1 direct tag and beacon both directions", flush=True)
    for side, label in ((1, "right"), (-1, "left")):
        # Morrow walks to the tagged patient with real movement keys: rescue success.
        scene(page, side, 170)
        aim(page, side, 170)
        page.keyboard.press("ShiftLeft")
        page.wait_for_function("!!b307MorrowTagged(me)")
        key = "KeyD" if side == 1 else "KeyA"
        page.keyboard.down(key)
        page.wait_for_function("me.b307Morrow?.last?.result==='save'", timeout=4000)
        page.keyboard.up(key)
        freeze(page)
        page.evaluate("fx=fx.filter(f=>f.style!=='b307MorrowSave');const z=me.b307Morrow.last.target;b73Cue(me,'b307MorrowSave',z.x,z.y-62,34,0,.62,{via:'morrow'})")
        step(page, .2)
        shot(page, out, f"pc-{label}-rescue-save")
        assert page.evaluate("b56Ready(me,0)||me.b56Window?.kind==='morrowClear'")
        page.evaluate("paused=false")
        page.wait_for_timeout(250)
        ready(page)
        # Nobody moves: the tag expires and the rescue fails (heal from the tag stays).
        scene(page, side, 170)
        aim(page, side, 170)
        page.keyboard.press("ShiftLeft")
        page.wait_for_function("!!b307MorrowTagged(me)")
        freeze(page)
        step(page, 4.05)
        assert page.evaluate("me.b307Morrow.last?.result==='fail'")
        page.evaluate("for(let i=0;i<24;i++)tick(STEP);render(1,0)")
        shot(page, out, f"pc-{label}-rescue-fail")
        page.evaluate("paused=false")
        ready(page)
    print("PC keyboard: Morrow walks in for rescue success; expiry failure both directions", flush=True)
    for side, label in ((1, "right"), (-1, "left")):
        # S1 tag -> E guide (real key) -> Morrow walks in: guided rescue.
        scene(page, side, 210)
        page.evaluate("me.tenthCharge=2;me.tenthUntil=elapsed+7")
        aim(page, side, 210)
        page.keyboard.press("ShiftLeft")
        page.wait_for_function("!!b307MorrowTagged(me)")
        ready(page)
        page.keyboard.press("KeyE")
        page.wait_for_function("!!b307MorrowTagged(me)?.guide")
        freeze(page)
        step(page, .12)
        shot(page, out, f"pc-{label}-guide")
        shot(page, out, f"pc-{label}-guide-low", low=True)
        page.evaluate("paused=false")
        key = "KeyD" if side == 1 else "KeyA"
        page.keyboard.down(key)
        page.wait_for_function("me.b307Morrow?.last?.result==='save'", timeout=4000)
        page.keyboard.up(key)
        assert page.evaluate("me.b307Morrow.last.guided")
        ready(page)
        # Knockback fixture on Morrow cuts the guide.
        scene(page, side, 210)
        aim(page, side, 210)
        page.keyboard.press("ShiftLeft")
        page.wait_for_function("!!b307MorrowTagged(me)")
        ready(page)
        page.keyboard.press("KeyE")
        page.wait_for_function("!!b307MorrowTagged(me)?.guide")
        freeze(page)
        page.evaluate("me.knock=.25")
        step(page, .1)
        assert page.evaluate("b307MorrowTagged(me).guide.cut")
        shot(page, out, f"pc-{label}-guide-cut")
        page.evaluate("me.knock=0;paused=false")
        ready(page)
    print("PC keyboard: E guide, guided rescue walk-in and knockback cut both directions", flush=True)
    for side, label in ((1, "right"), (-1, "left")):
        # Q (real key): the patient locked at cast is shown with a tow line, then rescued.
        scene(page, side, 120, .2, 260)
        page.evaluate("me.qaCastPoint=null")
        aim(page, side, 130)
        page.keyboard.press("KeyQ")
        page.wait_for_function("heroFields.some(f=>f.type==='b66MedRescue'&&f.lock)")
        freeze(page)
        assert page.evaluate("heroFields.find(f=>f.type==='b66MedRescue').lock.target===actors[2]")
        step(page, .25)
        shot(page, out, f"pc-{label}-q-lock")
        shot(page, out, f"pc-{label}-q-lock-low", low=True)
        step(page, .4)
        assert page.evaluate("qa.cues.some(f=>f.style==='b307MorrowSave')")
        page.evaluate("paused=false")
        ready(page)
        # Push-out fixture: the locked patient is moved out of the zone before impact -> failure cue.
        scene(page, side, 120, .2, 260)
        aim(page, side, 130)
        page.keyboard.press("KeyQ")
        page.wait_for_function("heroFields.some(f=>f.type==='b66MedRescue'&&f.lock)")
        freeze(page)
        page.evaluate("side=>{const b=actors[2];b.x=b.px=me.x-side*70;}", side)
        step(page, .3)
        shot(page, out, f"pc-{label}-q-pushed")
        step(page, .3)
        assert page.evaluate("qa.cues.some(f=>f.style==='b307MorrowFail')")
        page.evaluate("for(let i=0;i<10;i++)tick(STEP);render(1,0)")
        shot(page, out, f"pc-{label}-q-fail")
        page.evaluate("paused=false")
        ready(page)
    print("PC keyboard: Q lock tow line, rescue and push-out failure both directions", flush=True)


def fold(browser, url, out):
    for label, width, height in (("cover", 360, 840), ("inner", 656, 728)):
        context = browser.new_context(viewport={"width": width, "height": height}, device_scale_factor=3,
                                      is_mobile=True, has_touch=True)
        p = context.new_page()
        p.set_default_timeout(8500)
        errors = []
        p.on("pageerror", lambda e: errors.append(str(e)))
        start(p, url, MORROW)
        # Touch auto-aims toward the enemy; the injured ally standing on that line is tagged.
        scene(p, 1, 110, .4, 260)
        assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
        p.locator("#touchSkill1").tap()
        p.wait_for_function("!!b307MorrowTagged(me)")
        freeze(p)
        step(p, .05)
        shot(p, out, f"fold7-{label}-s1-tag")
        shot(p, out, f"fold7-{label}-s1-tag-low", low=True)
        p.evaluate("paused=false")
        assert not errors, errors
        context.close()
        print(f"Fold7 {label}: touch S1 tag normal/low", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--screenshots", type=Path)
    args = parser.parse_args()
    out = args.screenshots
    if out:
        out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/chromium")
        with serve(ROOT) as url:
            page = browser.new_page(viewport={"width": 1280, "height": 800})
            page.set_default_timeout(8500)
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            pc(page, url, out)
            assert not errors, errors
            page.close()
            fold(browser, url, out)
        browser.close()


if __name__ == "__main__":
    main()

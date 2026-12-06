"""B287 combat regression and matching B286/B287 renderer captures."""

import argparse
from base64 import b64decode
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b286 import ARM_SWEEP, HANDS, aurora, cue, ready, switchback, target_mouse, touch
from browser_quality import RENDER_POSES, serve
from browser_regression import OBSERVE, PREPARE, ROOT, prepare, screenshot, select_hero

BATCH = {42: "halberd", 43: "fulcrum", 44: "bloom", 6: "shade", 7: "weaver", 8: "forge"}


def halberd(page):
    prepare(page, "halberd", dist=102, transcend=True)
    page.mouse.click(*target_mouse(page))
    cue(page, "b263Basic")
    assert page.evaluate("qa.cues.find(f=>f.style==='b263Basic').r===125 && actors[1].hp<2000")
    ready(page)
    page.keyboard.press("ShiftLeft")
    cue(page, "b263Edge")
    assert page.evaluate("me.b78Edge>elapsed")
    ready(page)
    page.keyboard.press("KeyE")
    cue(page, "b263Hook")
    assert page.evaluate("qa.cues.find(f=>f.style==='b263Hook').r===165 && !me.b78Edge")
    prepare(page, "halberd", dist=130, transcend=True)
    page.evaluate("""() => {
     window.sweeps=[];
     const begin=b170BeginArms;
     b170BeginArms=function(a,p){
      if(a===me&&a.castKind===2&&a.castTime>0)sweeps.push({age:a.castDur-a.castTime,side:p.flip});
      return begin.apply(this,arguments);
     };
    }""")
    page.keyboard.press("KeyQ")
    page.wait_for_function("qa.cues.filter(f=>f.style==='qaHalberd').length===3")
    cuts=page.evaluate("qa.cues.filter(f=>f.style==='qaHalberd')")
    assert [f["r"] for f in cuts]==[175,155,175]
    assert [f["art"]["stage"] for f in cuts]==[1,2,3]
    assert page.evaluate("""() => [[.17,.36,1],[.53,.72,-1],[.92,1.02,1]].every(
      ([lo,hi,side])=>sweeps.some(f=>f.age>=lo&&f.age<=hi&&f.side===side)
    )"""), page.evaluate("sweeps")


def fulcrum(page):
    prepare(page,"fulcrum",dist=140,charge=2,transcend=True)
    page.evaluate("me.ammo=2")
    page.keyboard.press("KeyE")
    page.wait_for_function("qa.cues.some(f=>f.style==='b264Launch'&&f.art.k==='last')")
    assert page.evaluate("qa.poses.some(p=>p.supportFree) && me.b122cVisualShot.b264Kind==='last'")
    page.wait_for_function("actors[1].hp<2000")
    ready(page)
    page.keyboard.press("KeyQ")
    page.wait_for_function("qa.cues.some(f=>f.style==='b264Launch'&&f.art.k==='six')")
    assert page.evaluate("qa.cues.filter(f=>f.style==='b264Launch'&&f.art.k==='six').length===1")
    prepare(page,"fulcrum",dist=140)
    page.evaluate("walls=[{x:477,y:670,w:18,h:80,hp:100,max:100,dead:0}]")
    page.mouse.click(*target_mouse(page))
    page.wait_for_function("me.b122cVisualShot?.blocked")
    assert page.evaluate("!qa.cues.some(f=>f.style==='b264Launch') && actors[1].hp===2000")


def bloom(page):
    prepare(page,"bloom",dist=105,charge=3)
    page.evaluate("me.b71Growth=true; actors[2].dummy=false; actors[2].hp=50")
    page.keyboard.press("ShiftLeft")
    cue(page,"b78Bloom")
    page.wait_for_function("me.b78Seeds.some(seed=>seed.b===actors[2])")
    ready(page)
    page.evaluate("actors[2].hp=50")
    assert page.evaluate("b100Team(me)")
    hp=page.evaluate("actors[1].hp")
    page.keyboard.press("KeyE")
    cue(page,"b108BloomE")
    assert page.evaluate("actors[2].wardT>0 && !me.b78Seeds.length")
    assert page.evaluate("qa.cues.find(f=>f.style==='b108BloomE').art.attack") is False
    assert page.evaluate("actors[1].hp")==hp
    prepare(page,"bloom",dist=105,charge=3)
    page.keyboard.press("KeyE")
    cue(page,"b108BloomE")
    assert page.evaluate("actors[1].hp<2000 && qa.cues.find(f=>f.style==='b108BloomE').art.attack")


def shade(page):
    prepare(page,"shade",dist=55,transcend=True)
    page.evaluate("""() => {
     window.cuts=[];
     const start=slash;
     slash=function(a,...args){
      start(a,...args);
      if(a===me)cuts.push(fx.at(-1));
     };
    }""")
    target_mouse(page)
    page.mouse.down()
    try:
        page.wait_for_function("new Set(cuts.map(f=>f.shadeStep)).size===3")
    finally:
        page.mouse.up()
    assert page.evaluate("actors[1].hp<2000 && shadeStacks(me,actors[1])>0")
    ready(page)
    page.keyboard.press("KeyE")
    cue(page,"b190ShadeExecuteStrong")


def weaver(page):
    prepare(page,"weaver",dist=110)
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("cable(me) && wireMarked(me,actors[1])")
    assert page.evaluate("wireContact(cable(me),actors[1])")
    assert page.evaluate("""() => !wireContact(cable(me),{...actors[1],y:actors[1].y-70})""")
    ready(page)
    hp=page.evaluate("actors[1].hp")
    page.keyboard.press("KeyE")
    cue(page,"b66WireCut")
    assert page.evaluate("!cable(me) && !wireMarked(me,actors[1])")
    assert page.evaluate("actors[1].hp")<hp
    assert page.evaluate("qa.cues.find(f=>f.style==='b66WireCut').art.width===30")


def forge(page):
    prepare(page,"forge",dist=135,mutation=True)
    page.keyboard.press("ShiftLeft")
    cue(page,"b275ForgeDeploy")
    page.wait_for_function("me.turret?.fireAt>0 && actors[1].hp<2000")
    ready(page)
    page.keyboard.press("KeyE")
    cue(page,"qaForgeShell")
    assert page.evaluate("!me.turret && qa.cues.find(f=>f.style==='qaForgeShell').art.detonate")
    ready(page)
    page.keyboard.press("KeyQ")
    cue(page,"qaForgeFrame")
    assert page.evaluate("b653Frame(me)&&me.turret?.overUntil>elapsed")


def switchback_terrain(page, directory):
    switchback(page,directory)
    prepare(page,"switchback",dist=115)
    page.mouse.click(*target_mouse(page))
    cue(page,"b286Mark")
    ready(page)
    result=page.evaluate("""() => {
     const a=me,b=actors[1];
     a.y=a.py=600;a.ground=false;
     a.angle=Math.atan2(b.y-a.y,b.x-a.x);syncFacing(a);
     const horizontal=Math.hypot(b.x-a.x,b.y-a.y);
     walls=[{x:a.x+45,y:606,w:30,h:145,hp:100,max:100,dead:0}];
     const blocked=!b287SwitchBotReady(a,b,horizontal);
     walls=[];
     const allowed=b287SwitchBotReady(a,b,horizontal);
     const used=b46Bot(a,b,horizontal);
     return {blocked,allowed,used,burst:a.b46Burst};
    }""")
    assert all(result.values()), result
    print("Switchback: cover rejected, elevated open route accepted by bot",flush=True)


FIGHTS = {42:halberd,43:fulcrum,44:bloom,6:shade,7:weaver,8:forge}


def gallery(page,url,hero,label,directory):
    page.goto(url)
    select_hero(page,hero)
    page.evaluate(OBSERVE)
    if directory:
        prepare(page,BATCH[hero],dist=100,charge=3,transcend=True)
        if hero in (7,8):
            page.keyboard.press("ShiftLeft")
            page.wait_for_function("me.cool[0]>0")
        else:
            page.keyboard.press("KeyQ")
            page.wait_for_function("me.ult<100")
            if hero==42:
                page.wait_for_function("fx.some(f=>f.style==='qaHalberd')")
        screenshot(page,directory,f"{BATCH[hero]}-effect-{label}",world=True)
    frame=page.evaluate(RENDER_POSES,{"hero":hero,"prepare":PREPARE,"columnCount":8})
    assert frame["limbs"] and all(row[1]<26 for row in frame["limbs"])
    if directory:
        (directory/f"{BATCH[hero]}-motion-{label}.png").write_bytes(b64decode(frame["data"]))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference",type=Path)
    parser.add_argument("--screenshots",type=Path)
    parser.add_argument("--browser",default="/usr/bin/chromium")
    args=parser.parse_args()
    directory=args.screenshots
    if directory:
        directory.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as playwright:
        browser=playwright.chromium.launch(executable_path=args.browser)
        runs=[(ROOT,"after")]
        if args.reference and directory:
            runs.insert(0,(args.reference,"before"))
        for root,label in runs:
            with serve(root) as url:
                page=browser.new_page(viewport={"width":1280,"height":800})
                page.set_default_timeout(7500)
                errors=[]
                page.on("pageerror",lambda error:errors.append(str(error)))
                for hero in BATCH:
                    if label=="after":
                        page.goto(url)
                        select_hero(page,hero)
                        page.evaluate(OBSERVE)
                        FIGHTS[hero](page)
                    gallery(page,url,hero,label,directory)
                    print(f"{label} {BATCH[hero]} combat/renderer",flush=True)
                if label=="after":
                    for hero,check in ((17,aurora),(39,lambda p:switchback_terrain(p,directory))):
                        page.goto(url)
                        select_hero(page,hero)
                        page.evaluate(OBSERVE)
                        check(page)
                    rows=page.evaluate(ARM_SWEEP,{"fixture":PREPARE,"heroes":HANDS})
                    covered={r["id"] for r in rows if r["count"]}
                    assert len(covered)>=15 and {"aurora","switchback","fulcrum"}<=covered,rows
                    print(f"B286 poses: {len(covered)} covered",flush=True)
                    touch(browser,url,directory)
                assert not errors,errors
                page.close()
        browser.close()


if __name__=="__main__":
    main()

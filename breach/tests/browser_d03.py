"""Opt-in Chromium checks. Use a new local output folder, never publish traces."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import traceback

from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero
from playwright.sync_api import sync_playwright

TOOLS = ROOT / "breach/tools"
sys.path.insert(0, str(TOOLS))
from ci_status import runtime_identity

VIEWS = {"pc": (1280,800,1), "360": (360,840,2), "cover": (915,412,2.625), "inner": (840,760,2)}
SEED = """window.reseed=()=>{let s=313; Math.random=()=>((s=Math.imul(s,1664525)+1013904223>>>0)/4294967296)};reseed();"""
SETUP = """({prepare,drop})=>{
 clearInput();elapsed=12;reseed();eval(prepare)({id:'glacier',dist:130});
 me.mobCD=0;me.arrivalAt=-100;
 platforms=[{x:0,y:750,w:W}];
 if(drop){me.y=me.py=650;platforms.push({x:300,y:650,w:380});}
}"""
ADVANCE = """n=>{
 const t=elapsed;
 for(let i=0;i<n;i++)tick(STEP);
 render(1,0);
 if(!running||paused||finished||!(elapsed>t)||!Number.isFinite(me.x+me.y))throw Error("halt");
 return {dx:+(me.x-465).toFixed(3),vy:+me.vy.toFixed(3),ground:me.ground,drop:me.drop>0,
  cooldown:me.cool.map(x=>x>0),ult:me.ult<100,cues:qa.cues.map(c=>c.style),ticks:n};
}"""
RELEASE = """()=>!keys.size&&!edges.size&&!firePointer&&!firing&&!fireQueued&&!keyboardHeld.size&&
 !movePointers.size&&!actionPointers.size&&!touchSkillEdges.size&&!qaSkillAim"""


def check(action, r):
    if action == "W":
        assert r["vy"] < -200 and not r["ground"] and "b258Vent" not in r["cues"], r
    elif action == "S":
        assert r["drop"] and not r["ground"] and r["vy"] > 0, r
    else:
        assert r["dx"] > 1, r
        if action == "Space":
            assert "b258Vent" in r["cues"] and r["ground"], r
        if action == "fire":
            assert "b258Launch" in r["cues"], r
        if action in ("Shift", "E"):
            assert r["cooldown"][int(action == "E")], r
        if action == "Q":
            assert r["ult"] and "b258Ult" in r["cues"], r


def inputs(page, mobile):
    page.evaluate(OBSERVE)
    page.evaluate("window.qaManualFrames=true")
    actions = {"fire":"#fire","E":"#touchSkill2"} if mobile else dict.fromkeys(
        ["W","S","Space","fire","Shift","E","Q"])
    if mobile:
        cdp = page.context.new_cdp_session(page)

        def finger(selector, i):
            b = page.locator(selector).bounding_box()
            return dict(x=b["x"]+b["width"]/2, y=b["y"]+b["height"]/2, id=i)

        def touch(kind, points):
            cdp.send("Input.dispatchTouchEvent", dict(type=kind, touchPoints=points))

    results = {}
    for action, selector in actions.items():
        page.evaluate(SETUP, dict(prepare=PREPARE, drop=action=="S"))
        move = action not in ("W","S")
        if mobile:
            d = finger('[data-hold="d"]',1)
            touch("touchStart",[d])
            touch("touchStart",[d,finger(selector,2)])
            assert page.evaluate("keys.has('d') && (firing || actionPointers.size>0)")
        else:
            page.mouse.move(0.73*page.viewport_size["width"],400)
            if move:
                page.keyboard.down("d")
            if action == "fire":
                page.mouse.down()
            else:
                page.keyboard.press(action)
        r = page.evaluate(ADVANCE, 40 if action=="Q" else 12)
        if mobile:
            touch("touchEnd",[])
            if action=="E":
                r=page.evaluate(ADVANCE,2)
                r["heldTicks"]=12
        else:
            if action == "fire":
                page.mouse.up()
            if move:
                page.keyboard.up("d")
        page.evaluate(ADVANCE,2)
        assert page.evaluate(RELEASE), action
        check(action,r)
        results[action]=r
    return results


def smoke(page, url, review, name, live):
    w,h,_=VIEWS[name]
    page.add_init_script(f"({FREEZE_LOOP})();"+SEED)
    assert page.goto(url).ok
    assert page.locator("#breachTitle").is_visible()
    page.locator("#btEnter").click()
    page.locator("#btBack").click()
    assert page.locator("#breachTitle").is_visible()
    select_hero(page,37)
    page.wait_for_function("elapsed>.12")
    page.wait_for_function("navigator.serviceWorker.controller!==null")
    page.wait_for_load_state("networkidle")
    page.context.set_offline(True)
    response=page.reload()
    page.wait_for_load_state("networkidle")
    assert response.ok and response.from_service_worker and page.locator("#btEnter").is_visible()
    # Cold boot and live reconnect are different tests. In the latter,
    # Chromium may report ERR_FAILED on the online event's network-only
    # buildCheck. Keep that failure, never retry it as a cold boot.
    if not live:
        page.goto("about:blank")
        page.context.set_offline(False)
    with page.expect_response(lambda r:r.url.startswith(url+"index.html?buildCheck=")) as online:
        if live:
            page.context.set_offline(False)
        else:
            assert page.goto(url).ok
    assert online.value.ok and b'<meta name="breach-build"' in online.value.body()
    assert page.evaluate("navigator.onLine")
    assert page.goto(review).ok
    assert page.locator("#reviewHero").input_value()=="37"
    button=page.locator("#reviewStart")
    button.click() if name=="pc" else button.tap()
    page.wait_for_function("mode==='practice' && running && me?.hero===37 && elapsed>.1")
    page.locator("#pause").click()
    page.wait_for_function("paused")
    page.locator("#resume").click()
    page.wait_for_function("t=>!paused && elapsed>t+.08",arg=page.evaluate("elapsed"))
    for x,y in [(h,w),(w,h)]:
        page.set_viewport_size(dict(width=x,height=y))
        page.wait_for_function("([x,y])=>innerWidth===x&&innerHeight===y&&vw===x&&vh===y&&cv.width>0",arg=[x,y])
    controls=inputs(page,name!="pc")
    # Practice is open-ended. Use the engine result transition, then actual UI buttons.
    page.evaluate("end()")
    page.locator("#lobby").click()
    page.locator("#btBack").click()
    assert page.locator("#breachTitle").is_visible() and page.evaluate(RELEASE)
    return dict(view=VIEWS[name],offline=True,onlineBuildCheck=True,resume=True,resize=True,resultReturn=True,inputs=controls)


def run(args):
    out=args.out.resolve()
    out.mkdir(parents=True,exist_ok=False)
    git=lambda *a:subprocess.check_output(["git","-C",str(ROOT),*a],text=True).strip()
    rows=[]
    report=dict(head=git("rev-parse","HEAD"),game=git("log","-1","--format=%H","--","breach/index.html"),
                runtime=runtime_identity(),seed=313,liveReconnect=args.live_reconnect,tests=rows)
    start=time.monotonic()
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        subprocess.run([sys.executable,str(TOOLS/"cfx/stage_candidate.py"),"--out",str(Path(tmp)/"breach"),
                        "--review","glacier,reaper,caliber,tecton"],check=True,stdout=subprocess.DEVNULL)
        with pw.chromium.launch(executable_path=shutil.which("chromium")) as browser, serve(ROOT) as url, serve(Path(tmp)) as review:
            report["chromium"]=browser.version
            for name in args.views:
                w,h,dpr=VIEWS[name]
                t=time.monotonic()
                pg=browser.new_page(viewport=dict(width=w,height=h),device_scale_factor=dpr,
                                    has_touch=name!="pc",is_mobile=name!="pc")
                pg.set_default_timeout(8500)
                errors=[]
                pg.on("pageerror",lambda e:errors.append("pageerror"))
                pg.on("crash",lambda *_:errors.append("crash"))
                pg.on("console",lambda m:errors.append("console") if m.type=="error" else None)
                pg.on("requestfailed",lambda r:errors.append("buildCheck failed")
                      if "index.html?buildCheck=" in r.url else None)
                if args.trace_on_failure:
                    pg.context.tracing.start(screenshots=False,snapshots=False,sources=False)
                row=dict(name=name,errors=errors,ok=False)
                rows.append(row)
                try:
                    row.update(smoke(pg,url,review,name,args.live_reconnect))
                    assert not errors,errors
                    row["ok"]=True
                except Exception as exc:
                    traceback.print_exc()
                    row["failure"]=type(exc).__name__
                finally:
                    if args.trace_on_failure:
                        pg.context.tracing.stop(path=None if row["ok"] else out/(name+".private.zip"))
                    pg.context.close()
                    row["seconds"]=round(time.monotonic()-t,2)
                    report["seconds"]=round(time.monotonic()-start,2)
                    (out/"smoke.json").write_text(json.dumps(report,indent=1)+"\n")
                    print(name,row["ok"],row["seconds"],flush=True)
    return int(any(not r["ok"] for r in rows))


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("out",type=Path)
    ap.add_argument("--views",nargs="+",choices=VIEWS,default=list(VIEWS))
    ap.add_argument("--live-reconnect",action="store_true",
                    help="restore connectivity in the offline tab instead of a fresh online boot")
    ap.add_argument("--trace-on-failure",action="store_true")
    sys.exit(run(ap.parse_args()))

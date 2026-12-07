"""Compare Switchback's live renderer at fixed simulation steps in B292 and B293."""

import argparse
from base64 import b64decode
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

VIEWPORT = {"width": 1280, "height": 800}
MODES = ("precision", "burst")
ACTIONS = ("idle", "stationary", "moving", "reverse", "vertical", "jump",
           "reload", "morph", "alt-shift", "e", "q", "aux")
FIXTURE = """({prepare,burst})=>{
 paused=true;elapsed=10;
 keys.clear();edges.clear();movePointers.clear();touchSkillEdges.clear();touchEdgeAim.clear();
 firing=false;fireQueued=false;mouse.active=true;
 eval(prepare)({id:'switchback',dist:200,transcend:true});
 platforms=[{x:0,y:750,w:W}];
 me.b46Burst=burst;me.walk=0;me.arrivalAt=-100;
 me.locomotion=makeLocomotion(me);
 // Only collect the actual legs drawn by drawActor, in paint order.
 if(!window.sampledLegs){
  const draw=drawWardrobeBoot;
  drawWardrobeBoot=function(a,p,j,far){
   if(a===me)sampledLegs.push({p,j,far});
   return draw.apply(this,arguments);
  };
 }
 window.sampledLegs=[];
}"""
FREEZE_LOOP = """() => {
 const nativeRAF = window.requestAnimationFrame.bind(window);
 window.requestAnimationFrame = callback => nativeRAF(time => {
  if (!window.qaManualFrames || callback !== window.frame) callback(time);
 });
}"""
STEP_CASE = """({action,frame,capture})=>{
 const dir=action==='reverse'&&frame>=14?-1:1;
 const vertical=action==='vertical'?-1.48+2.96*frame/35:0;
 const heading=dir===1?vertical:Math.PI-vertical;
 keys.clear();edges.clear();
 if(action==='moving'||action==='jump')keys.add('a');
 if(action==='reverse')keys.add(frame>=26?'a':'d');
 if(action==='jump'&&frame===5)edges.add('space');
 const key={reload:'r',morph:'shift','alt-shift':'shift',e:'e',q:'q',aux:'x'}[action];
 if(frame===5&&key){if(action==='reload'||action==='aux')me.ammo=2;
  if(action==='alt-shift')me.mutations[0]=2;edges.add(key);}
 firing=['stationary','moving','reverse'].includes(action)&&frame>=6;
 for(let i=0;i<4;i++){
  const x=me.x+Math.cos(heading)*155,y=me.y+bodyPose(me).sh+Math.sin(heading)*155;
  mouse.x=(x-camX)*scale;mouse.y=(y-camY)*scale;
  tick(STEP);
 }
 shake=0;sampledLegs.length=0;render(1,0);
 const p=b289LiveRig(me),ar=p.b162Arms;
 let data;
 if(capture){
  const w=Math.round(105*scale),h=Math.round(78*scale),c=document.createElement('canvas');
  c.width=w*3;c.height=h*3;
  const g=c.getContext('2d');g.imageSmoothingEnabled=false;
  g.drawImage(cv,Math.round(((me.x-camX)*scale-w/2)*dpr),Math.round(((me.y-camY)*scale-70*scale)*dpr),
   w*dpr,h*dpr,0,0,c.width,c.height);
  data=c.toDataURL().split(',')[1];
 }
 return {data,scale,legs:sampledLegs,hip:[p.body.hipX,p.body.hip],face:me.face,
  vx:me.vx,ground:me.ground,vy:me.vy,land:me.landPose,protect:me.protect,
  reload:me.reload,morph:!!b289MorphTime(me),angle:me.angle,
  upper:[p.ox,p.oy,p.angle,ar.rear.x,ar.rear.y,ar.front.x,ar.front.y],
  burst:me.b46Burst,cues:qa.cues.map(c=>c.style)};
}"""
FRAMES = {"idle": 2, "stationary": 58, "moving": 37, "reverse": 39,
          "vertical": 36, "jump": 49, "reload": 37, "morph": 21,
          "alt-shift": 21, "e": 31, "q": 25, "aux": 17}


def frame_images(data, scale):
    image = Image.open(BytesIO(b64decode(data))).convert("RGB")
    crop = round(54 * scale) * 3
    margin = (image.width - crop) // 2
    return image, image.crop((margin, round(38 * scale) * 3, margin + crop, image.height))


def paired(left, right):
    image = Image.new("RGB", (left.width + right.width, left.height + 24), "#152432")
    image.paste(left, (0, 24))
    image.paste(right, (left.width, 24))
    draw = ImageDraw.Draw(image)
    draw.text((8, 6), "B292", fill="white")
    draw.text((left.width + 8, 6), "B293", fill="white")
    return image


def sample(browser, url, out, label, reduced=False):
    frames, metrics = {}, {}
    with browser.new_context(viewport=VIEWPORT) as context:
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page, 39)
        page.evaluate(OBSERVE)
        page.evaluate("reduced=>{window.qaManualFrames=true;reduceMotion=reduced;visualDensity=reduced?2:0}", reduced)
        for mode in MODES:
            for action in ACTIONS:
                page.evaluate(FIXTURE, {"prepare": PREPARE, "burst": mode == "burst"})
                key = (mode, action)
                frames[key], metrics[key] = [], []
                for frame in range(FRAMES[action]):
                    capture = bool(out and (action in ("stationary", "moving", "reverse", "jump") or
                                            frame in (1, 10, FRAMES[action] - 1)))
                    row = page.evaluate(STEP_CASE, {"action": action, "frame": frame, "capture": capture})
                    data = row.pop("data", None)
                    if capture:
                        frames[key].append(frame_images(data, row["scale"]))
                    metrics[key].append(row)
                assert all(len(r["legs"]) == 2 and r["protect"] == 0 for r in metrics[key]), key
                assert all([v["far"] for v in r["legs"]] == [True, False] for r in metrics[key]), key
        assert not errors, errors
        print(label, "rendered frames", sum(map(len, metrics.values())), flush=True)
    return frames, metrics


def verify(metrics, *, before=False):
    for mode in MODES:
        def rows(action):
            return metrics[mode, action]
        def toes(row):
            return [leg["p"]["boot"]["f"] for leg in row["legs"]]
        expected = {"precision": "b289PrecisionShot", "burst": "b289BurstShot"}[mode]
        assert rows("stationary")[-1]["cues"].count(expected) >= 2, mode
        assert any(r["vx"] < -70 and r["face"] == 1 for r in rows("moving")), mode
        assert rows("reverse")[10]["face"] == 1 and rows("reverse")[-1]["face"] == -1, mode
        assert any(r["vx"] > 10 and r["face"] < 0 for r in rows("reverse")), mode
        assert any(r["reload"] > 0 for r in rows("reload")), mode
        assert any(r["morph"] for r in rows("morph")), mode
        assert any(not r["ground"] and r["vy"] < 0 for r in rows("jump")), mode
        assert any(not r["ground"] and r["vy"] > 0 for r in rows("jump")), mode
        assert any(r["land"] > 0 for r in rows("jump")), mode
        assert max(r["angle"] for r in rows("vertical")) > 1.3, mode
        assert min(r["angle"] for r in rows("vertical")) < -1.3, mode
        print(mode, "idle/left aim toes", toes(rows("idle")[-1]), toes(rows("reverse")[-1]), flush=True)
        if before:
            assert toes(rows("idle")[-1]) == [-1, 1], mode
        else:
            assert toes(rows("idle")[-1]) == [1, 1], mode
            assert toes(rows("reverse")[-1]) == [-1, -1], mode
            for action in ACTIONS:
                for row in rows(action):
                    assert len(set(toes(row))) == 1, (mode, action, row)
                    for leg in row["legs"]:
                        p, j = leg["p"], leg["j"]
                        assert row["hip"][1] < j["y"] < p["y"], (mode, action, row)
                        if row["ground"]:
                            assert p["boot"]["soleY"] <= .001, row


def match_and_portrait(browser, url, out, label):
    viewports = (("pc", 1280, 800, 1), ("fold7-cover", 360, 840, 3),
                 ("fold7-inner", 656, 728, 3))
    for form, width, height, density in viewports:
        mobile = form != "pc"
        with browser.new_context(viewport={"width": width, "height": height},
                                 has_touch=mobile, is_mobile=mobile,
                                 device_scale_factor=density) as context:
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(url)
            page.locator("#btEnter").click()
            page.locator("[data-hero='39']").click()
            if out:
                page.locator("#liveHeroPortrait").screenshot(path=out/f"{label}-{form}-selection.png")
            page.locator("#toDeployment").click()
            page.locator("[data-mode=ascension]").click()
            page.locator("#start").click()
            page.wait_for_function("""running&&mode==='ascension'&&me?.hero===39&&me.protect===0&&
              actors.filter(a=>!a.b71Neutral&&a.team===0).length===3&&
              actors.filter(a=>!a.b71Neutral&&a.team===1).length===3""")
            page.evaluate(OBSERVE)
            if mobile:
                page.evaluate("reduceMotion=true;visualDensity=2")
                page.locator("#fire").tap()
            else:
                point = page.evaluate("[(me.x+90-camX)*scale,(me.y-33-camY)*scale]")
                page.mouse.click(*point)
            page.wait_for_function("qa.cues.some(c=>c.style==='b289PrecisionShot')")
            if out:
                page.screenshot(path=out/f"{label}-{form}-3v3.png")
            if mobile:
                page.locator("#touchSkill1").tap()
                page.wait_for_function("me.b46Burst&&!b289MorphTime(me)")
                page.locator("#fire").tap()
                page.wait_for_function("qa.cues.some(c=>c.style==='b289BurstShot')")
            assert not errors, (form, errors)
    print(label, "selection and protection-free 3v3 PC/Fold7 cover/Fold7 inner", flush=True)


def save_comparisons(out, before, after):
    for mode in MODES:
        for action in ("idle", "stationary", "moving", "reverse", "jump"):
            a, b = before[mode, action], after[mode, action]
            for index, suffix in enumerate(("full", "legs")):
                pairs = [paired(old[index], new[index]) for old, new in zip(a, b, strict=True)]
                still = pairs[10 if action == "stationary" else -1]
                still.save(out / f"switchback-{mode}-{action}-{suffix}.png")
                if action != "idle":
                    pairs[0].save(out / f"switchback-{mode}-{action}-{suffix}.gif",
                                  save_all=True, append_images=pairs[1:], duration=33, loop=0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path)
    parser.add_argument("--screenshots", type=Path)
    parser.add_argument("--baseline-only", action="store_true")
    parser.add_argument("--reduced", action="store_true")
    parser.add_argument("--match-only", action="store_true")
    args = parser.parse_args()
    if args.screenshots:
        args.screenshots.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/chromium")
        if args.match_only:
            builds = [("b292", args.reference)] if args.reference else []
            for label, root in [*builds, ("b293", ROOT)]:
                with serve(root) as url:
                    match_and_portrait(browser, url, args.screenshots, label)
            browser.close()
            return
        before = None
        if args.reference:
            with serve(args.reference) as url:
                before, baseline = sample(browser, url, args.screenshots, "B292", args.reduced)
                verify(baseline, before=True)
                if args.baseline_only and args.screenshots:
                    for mode in MODES:
                        for index, suffix in enumerate(("full", "legs")):
                            before[mode, "idle"][-1][index].save(args.screenshots / f"b292-{mode}-{suffix}.png")
        if not args.baseline_only:
            with serve(ROOT) as url:
                after, metrics = sample(browser, url, args.screenshots, "B293", args.reduced)
                verify(metrics)
            if args.reference:
                for key, old in baseline.items():
                    for prior, current in zip(old, metrics[key], strict=True):
                        assert all(abs(x-y)<1e-6 for x,y in zip(prior["upper"], current["upper"])), key
                print("Rifle position and both hand contacts match B292", flush=True)
            if args.screenshots and before:
                save_comparisons(args.screenshots, before, after)
        browser.close()


if __name__ == "__main__":
    main()

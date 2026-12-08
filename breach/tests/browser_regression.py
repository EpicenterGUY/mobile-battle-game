"""Run with python breach/tests/browser_regression.py [--screenshots DIR]. Requires Playwright and Chromium."""

import argparse
from base64 import b64decode
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
BATCH = ("rampart", "caliber", "tecton")
EARLIER = ("meridian", "updraft", "lattice")
CUES = {
    "rampart": ("b254Strike", "b254Rush", "b254Link", "b254Ult"),
    "caliber": ("b255Launch", "b255Launch", "b255Launch", "b255Launch"),
    "tecton": ("b256Basic", "b256Drive", "b256Crush", "b256Ult"),
}

# Observe real cue and rig functions by forwarding every call to the game.
OBSERVE = """() => {
 window.qa = {cues:[], poses:[], painted:new Set()};
 const cue = b73Cue, arms = b170BeginArms, paint = drawFollowArt;
 drawFollowArt = function(effect) {
  const result=paint.apply(this,arguments);
  if(effect.owner===me?.id)qa.painted.add(effect.style);
  return result;
 };
 b73Cue = function(a, style, x, y, r, angle, life, art) {
  if (a === me) qa.cues.push({style,x,y,r,angle,art});
  return cue.apply(this,arguments);
 };
 b170BeginArms = function(a, rig, preview) {
  if (a === me && !preview && qa.poses.length < 180) {
   const ar = armPresentation(rig.b437r?.actor || a,rig);
   const def = rig.def, expected = def.front && rig.point(...def.front);
   qa.poses.push({
    aim:a.angle, ground:a.ground, x:a.x, y:a.y, cast:a.castKind,
    coordinates:[ar.rear.x,ar.rear.y,ar.front.x,ar.front.y],
    supportFree:ar.free, linked:!!expected&&!ar.free&&!rig.b473Reload,
    grip:expected ? Math.hypot(expected.x-ar.front.x,expected.y-ar.front.y) : null,
    ram:rig.b437?.kind==='ramStrike', piston:!!rig.b463Piston,
    recovery:!!rig.b463Recovery, reload:!!rig.b473Reload
   });
  }
  return arms.apply(this,arguments);
 };
}"""

PREPARE = """({id,side=1,dist=94,mutation=false,transcend=false,charge=0}) => {
 const hero = HERO.findIndex(h => h.id===id);
 const x=465, y=750;
 const player=make(hero,0,x,true), foe=make(0,1,x+side*dist), ally=make(0,0,x-82);
 actors=[player,foe,ally];
 me=player; shots=[]; fx=[]; walls=[]; heroFields=[]; hitStop=0;
 camX=clamp(me.x-vw/scale*.5,0,Math.max(0,W-vw/scale)); camY=verticalCamera(me.y);
 for (const a of actors) {
  resetIdentity(a);
  a.y=a.py=y; a.ground=true; a.protect=0; a.vx=a.vy=0;
 }
 me.mutations=[0,mutation?2:0]; me.transcend=transcend; me.ult=100;
 me.tenthCharge=charge; me.tenthUntil=elapsed+7;
 foe.dummy=ally.dummy=true; foe.hp=2000;
 me.angle=side===1?0:Math.PI;
 qa.cues.length=qa.poses.length=0;qa.painted.clear();
}"""


class StaticFiles(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def log_message(self, *_args):
        pass


def select_hero(page, hero):
    page.locator("#btEnter").click()
    page.locator(f"[data-hero='{hero}']").click()
    page.locator("#toDeployment").click()
    page.locator("[data-mode=practice]").click()
    page.locator("#b83Preset").select_option("base")
    page.locator("#start").click()
    page.wait_for_function("i => running && mode==='practice' && me?.hero===i", arg=hero)


def aim(page, side, distance):
    point = page.evaluate("""({side,distance}) => ({
        x:(me.x+side*distance-camX)*scale, y:(me.y+bodyPose(me).sh-camY)*scale
    })""", {"side": side, "distance": distance})
    page.mouse.move(point["x"], point["y"], steps=3)
    try:
        page.wait_for_function("(side) => Math.cos(me.angle)*side > .9", arg=side)
    except Exception:
        print(page.evaluate("""p=>({p, angle:me.angle, x:me.x, scale, camX, camY, mouse,
              top:document.elementFromPoint(p.x,p.y)?.outerHTML.slice(0,150)})""", point))
        raise


def prepare(page, hero, **options):
    page.evaluate(PREPARE, {"id": hero, **options})
    aim(page, options.get("side", 1), options.get("dist", 94))


def screenshot(page, directory, name, *, world=False):
    if not directory:
        return
    path = directory / f"{name}.png"
    if world:
        data = page.evaluate("() => {render(1,0); return cv.toDataURL().split(',')[1];}")
        path.write_bytes(b64decode(data))
    else:
        page.screenshot(path=str(path), full_page=True)


def batch_inputs(page, url, screenshots):
    for hero_index, hero in enumerate(BATCH, 33):
        page.goto(url)
        select_hero(page, hero_index)
        page.evaluate(OBSERVE)
        prepare(page, hero)
        page.keyboard.down("KeyD")
        page.wait_for_function("me.x > 480")
        page.keyboard.up("KeyD")
        aim(page, 1, 180)
        page.keyboard.down("KeyA")
        page.wait_for_function("me.vx < -30 && Math.cos(me.angle) > .75")
        page.keyboard.up("KeyA")
        page.keyboard.press("KeyW")
        page.wait_for_function("!me.ground && me.vy < 0")
        page.wait_for_function("me.ground")
        for index, key in enumerate((None, "ShiftLeft", "KeyE", "KeyQ")):
            side = -1 if index % 2 == 0 else 1
            prepare(page, hero, side=side, charge=3, transcend=index==3)
            if hero == "rampart" and index == 0:
                page.evaluate("rampartBarrier(me,36,5); qa.cues.length=0;")
            if key is None:
                page.mouse.down()
                page.wait_for_function("me.basicArt === true || me.attack > 0")
                page.mouse.up()
            else:
                page.keyboard.press(key)
            cue = CUES[hero][index]
            page.wait_for_function("style => qa.cues.some(f=>f.style===style)", arg=cue)
            if index == 3:
                # Record the actual paint pass even for short effects that expire between polls.
                page.wait_for_function("style => qa.painted.has(style)", arg=cue)
                screenshot(page, screenshots, hero + "-ultimate", world=True)
            page.wait_for_function("qa.poses.length >= 8")
            if hero == "caliber":
                # A launch cue and rendered poses do not guarantee projectile impact yet.
                # Keep a bounded real-hit requirement; never retry the attack or relax HP.
                page.wait_for_function("actors[1].hp < 2000", timeout=1500)
            snapshot = page.evaluate("""() => ({
              cues:qa.cues, poses:qa.poses, hp:actors[1].hp, ammo:me.ammo, ult:me.ult,
              linked:!!me.rampartLink, armor:me.auxArmorT
            })""")
            assert all(any(abs(v) > .01 for v in pose["coordinates"]) for pose in snapshot["poses"]), hero
            for pose in snapshot["poses"]:
                assert all(isinstance(v, (float,int)) and abs(v)<100 for v in pose["coordinates"]), (hero,pose)
                if pose["linked"]:
                    assert pose["grip"] < .25, (hero,pose)
            if hero == "rampart" and index == 0:
                assert any(p["ram"] for p in snapshot["poses"]), snapshot
                assert snapshot["hp"] < 2000 and any(f["r"]==128 for f in snapshot["cues"]), snapshot
            if hero == "rampart" and index == 2:
                assert snapshot["linked"] and any(f["r"]==195 for f in snapshot["cues"]), snapshot
            if hero == "caliber":
                assert snapshot["hp"] < 2000, (hero,index,snapshot)
                if index == 3:
                    launch = [f for f in snapshot["cues"] if f["style"]==cue]
                    assert len(launch)==1 and launch[0]["art"]["count"]==4, snapshot
            if hero == "tecton" and index == 2:
                assert snapshot["armor"] > 0 and any(f["art"]["full"] for f in snapshot["cues"] if f["style"]==cue), snapshot
            if hero == "tecton" and index == 3:
                assert any(p["piston"] and p["cast"]==2 for p in snapshot["poses"]), snapshot
                page.wait_for_function("qa.cues.some(f=>f.style==='b256Ult'&&f.art?.stage===2&&f.r===160)")
                assert page.evaluate("""() => {
                    const stages=qa.cues.filter(f=>f.style==='b256Ult');
                    return stages.length===2 && stages[0].r===160 &&
                        stages[0].x===stages[1].x && stages[0].y===stages[1].y;
                }""")
            assert index != 3 or snapshot["ult"] < 100, (hero,snapshot)
        if hero == "caliber":
            prepare(page, hero)
            page.evaluate("me.ammo=2")
            page.keyboard.press("ShiftLeft")
            page.wait_for_function("b56Ready(me,0) && me.actionLock<=0")
            ammo = page.evaluate("me.ammo")
            page.keyboard.press("ShiftLeft")
            page.wait_for_function("qa.cues.some(f=>f.style==='b255Ammo')")
            assert page.evaluate("me.ammo") > ammo
            page.wait_for_function("me.actionLock<=0")
            page.keyboard.press("KeyR")
            page.wait_for_function("qa.poses.some(p=>p.reload)")
        else:
            prepare(page, hero, mutation=True, charge=3)
            page.keyboard.press("KeyE")
            expected = "b254Ward" if hero == "rampart" else "b256Aid"
            page.wait_for_function("style => qa.cues.some(f=>f.style===style)", arg=expected)
            assert page.evaluate("actors[2].wardT>0 && !actors[1].wardT && actors[1].hp===2000")
            prepare(page, hero, dist=223, transcend=hero=="tecton")
            page.keyboard.press("KeyQ")
            if hero == "tecton":
                page.wait_for_function("qa.cues.some(f=>f.style==='b256Ult'&&f.art?.stage===2)")
            else:
                page.wait_for_function("qa.cues.some(f=>f.style==='b254Ult')")
            assert page.evaluate("actors[1].hp===2000")
        print(f"{hero}: roster, movement/jump, both aim sides, basic, SHIFT, E, Q, rendered grip and a variant", flush=True)


def earlier_interactions(page, url, screenshots):
    for hero_index, hero in enumerate(EARLIER, 30):
        page.goto(url)
        select_hero(page, hero_index)
        page.evaluate(OBSERVE)
        prepare(page, hero, dist=170)
        if hero == "meridian":
            page.evaluate("platforms=[{x:0,y:750,w:W}];me.qaCastPoint={x:actors[1].x,y:actors[1].y-28}")
            page.keyboard.press("KeyE")
            page.wait_for_function("heroFields.some(f=>f.type==='b291Deck'&&f.r===100)")
            page.wait_for_function("qa.cues.some(f=>f.style==='b291DeckImpact') && actors[1].hp<2000")
            assert page.evaluate("qa.poses.some(p=>p.linked && p.grip<.25)")
        elif hero == "updraft":
            baseline = page.evaluate("me.y")
            page.keyboard.press("KeyE")
            page.wait_for_function("me.b163Winds?.e")
            # Put the actor inside its actual field and a platform above the launch point.
            page.evaluate("""() => {
             const field=me.b163Winds.e;
             me.x=me.px=field.x; me.y=me.py=750; me.ground=true;
             platforms=[{x:0,y:750,w:W},{x:me.x-70,y:585,w:140}];
            }""")
            page.wait_for_function("me.ground && b163Sources(me).length===1")
            page.keyboard.press("KeyW")
            page.wait_for_function("(y) => me.y < y-165 && me.b163Winds.e.used.get(me)===me.lifeStart", arg=baseline)
            assert page.evaluate("qa.poses.some(p=>p.supportFree && !p.ground)")
            page.wait_for_function("me.ground && me.y===585")
            assert page.evaluate("b163Sources(me).length===0 && b163JumpBoost(me)===1")
        else:
            page.keyboard.press("ShiftLeft")
            page.wait_for_function("me.lattice && qa.cues.some(f=>f.style==='b253Deploy')")
            page.wait_for_function("me.actionLock<=0")
            assert page.evaluate("b77bLatticePlan(me,{x:me.x,y:me.y-28},me.lattice)")
            page.keyboard.press("KeyE")
            page.wait_for_function("fx.some(f=>f.style==='b77bGrid'&&f.b77bWidth===46) && !me.lattice")
            assert page.evaluate("actors[1].hp<2000")
            screenshot(page, screenshots, "lattice-corridor", world=True)
        print(f"{hero}: targeted live browser regression", flush=True)


def roster_render(page):
    # Check actual leg and weapon paint on fast grounded turns and airborne attacks.
    result = page.evaluate("""() => {
     const prior=me, paint=drawSilhouetteLeg;
     paused=true; shots=[]; fx=[]; walls=[];
     const rendered=[], legs=[];
     drawSilhouetteLeg=function(a,x,y,j,p,c,far){
      if(a===me)legs.push({points:[x,y,j.x,j.y,p.x,p.y],sole:p.boot.soleY,far,
                           length:Math.hypot(j.x-x,j.y-y)+Math.hypot(p.x-j.x,p.y-j.y)});
      return paint.apply(this,arguments);
     };
     try {
      for (let hero=0;hero<60;hero++) {
       const player=make(hero,0,450,true), target=make(0,1,540);
       me=player; actors=[player,target]; resetIdentity(player); resetIdentity(target);
       me.protect=target.protect=0; me.ground=true; target.dummy=true;
       me.mutations=[0,0]; me.ult=100;me.walk=.7;me.locomotion=makeLocomotion(me);
       qa.poses.length=0;
       const renderPose=()=>{
        legs.length=0;ctx.save();ctx.translate(-390,-610);drawActor(me,1);ctx.restore();
        if(legs.length!==2||!legs[0].far||legs[1].far||legs.some(z=>!z.points.every(Number.isFinite)||z.length>45))
         throw Error('leg rig '+HERO[hero].id+' '+JSON.stringify(legs));
        if(me.ground&&legs.some(z=>z.sole>.01))throw Error('below floor '+HERO[hero].id);
       };
       me.angle=.12;syncFacing(me);renderPose();
       me.vx=145;me.gait=.64;me.moveFace=1;
       for(const angle of [-1.4,Math.PI,1.4,Math.PI,0]){
        me.angle=angle;syncFacing(me);updateLocomotion(me,STEP,1,true,me.vx,0);
        me.walk+=.26;renderPose();
       }
       me.vx=-140;me.moveFace=-1;me.angle=-.45;syncFacing(me);renderPose();
       me.ground=false;me.vy=-260;basic(me);renderPose();
       me.vy=280;renderPose();
       if(qa.poses.length!==9 || qa.poses.some(p=>!p.coordinates.every(Number.isFinite)))
        throw Error('weapon rig '+HERO[hero].id);
       rendered.push(HERO[hero].id); fx=[]; shots=[];
      }
     } finally {me=prior;drawSilhouetteLeg=paint;}
     return rendered;
    }""")
    assert len(result)==60 and len(set(result))==60, result
    print("Earlier 60: real Canvas standing, forward/reverse, left/right turns, ground contact and airborne basic", flush=True)


def labs_and_cache(page, url, screenshots):
    page.goto(url)
    build = page.locator('meta[name="breach-build"]').get_attribute("content")
    page.goto(url + "fx-lab.html")
    hrefs = page.locator("li a").evaluate_all("(nodes)=>nodes.map(a=>a.href)")
    b284_lab = url + "fx-b284.html"
    assert set(hrefs) >= {url + f"fx-b{i}.html" for i in range(273,295)}
    assert len(hrefs)==len(set(hrefs))
    for href in hrefs:
        response = page.goto(href)
        assert response and response.ok, href
        if href.endswith("/fx-b294.html"):
            assert page.locator("li a[href^='./ultimate-lab.html']").count() == 4
        elif href.endswith("/ultimate-lab.html"):
            page.locator("#controls:not([disabled])").wait_for()
        elif href.endswith("/fx-b293.html"):
            page.frame_locator("iframe").locator("canvas").first.wait_for(state="visible")
        else:
            page.wait_for_function("document.querySelectorAll('canvas').length>0")
    page.goto(b284_lab)
    page.wait_for_function("document.querySelectorAll('canvas').length===31")
    pixel_script = """() => [...document.querySelectorAll('canvas')].map(c => {
      const a=c.getContext('2d').getImageData(0,0,c.width,c.height).data;
      return a.some((v,i)=>i%4===3 && v>0);
    })"""
    assert all(page.evaluate(pixel_script)), "unpainted effect"
    page.locator("#team").select_option("1")
    page.locator("#density").select_option("low")
    page.locator("#phase").press("End")
    assert all(page.evaluate(pixel_script)), "unpainted compact effect"
    page.locator("#play").click()
    page.wait_for_function("document.querySelector('#phase').value!=='100'")
    page.locator("#play").click()
    page.locator("#team").select_option("0")
    page.locator("#density").select_option("normal")
    page.locator("#phase").press("Home")
    for _ in range(4):
        page.locator("#phase").press("PageUp")
    screenshot(page, screenshots, "b284-effects")
    page.goto(url + "fx-b285.html")
    page.wait_for_function("document.querySelectorAll('canvas').length===34")
    assert all(page.evaluate(pixel_script)), "unpainted B285 effect"
    page.locator("#team").select_option("1")
    page.locator("#density").select_option("low")
    page.locator("#phase").press("End")
    assert all(page.evaluate(pixel_script)), "unpainted compact B285 effect"
    screenshot(page, screenshots, "b285-effects")
    page.goto(url + "fx-b286.html")
    page.wait_for_function("document.querySelectorAll('canvas').length===18")
    assert all(page.evaluate(pixel_script)), "unpainted B286 effect"
    page.locator("#team").select_option("1")
    page.locator("#density").select_option("low")
    assert all(page.evaluate(pixel_script)), "unpainted compact B286 effect"
    screenshot(page, screenshots, "b286-effects")
    page.goto(url + "fx-b287.html")
    page.wait_for_function("document.querySelectorAll('canvas').length===19")
    assert all(page.evaluate(pixel_script)), "unpainted B287 effect"
    page.locator("#team").select_option("1")
    page.locator("#density").select_option("low")
    assert all(page.evaluate(pixel_script)), "unpainted compact B287 effect"
    screenshot(page, screenshots, "b287-effects")
    page.goto(url + "fx-b288.html")
    page.wait_for_function("document.querySelectorAll('canvas').length===29")
    assert all(page.evaluate(pixel_script)), "unpainted B288 effect"
    page.locator("#team").select_option("1")
    page.locator("#density").select_option("low")
    assert all(page.evaluate(pixel_script)), "unpainted compact B288 effect"
    page.locator("#revision").select_option("before")
    assert all(page.evaluate(pixel_script)), "unpainted comparison"
    page.locator("#revision").select_option("after")
    screenshot(page, screenshots, "b288-effects")
    page.goto(url + "fx-b289.html")
    page.wait_for_function("document.querySelectorAll('canvas').length===15")
    assert all(page.evaluate(pixel_script)), "unpainted B289 effect"
    page.locator("#team").select_option("1")
    page.locator("#density").select_option("low")
    page.locator("#zoom").select_option("compact")
    assert all(page.evaluate(pixel_script)), "unpainted compact B289 effect"
    screenshot(page, screenshots, "b289-effects")
    page.goto(url + "fx-b290.html")
    page.wait_for_function("document.querySelectorAll('canvas').length===15")
    assert all(page.evaluate(pixel_script)), "unpainted B290 effect"
    page.locator("#team").select_option("1")
    page.locator("#density").select_option("low")
    page.locator("#zoom").select_option("compact")
    assert all(page.evaluate(pixel_script)), "unpainted compact B290 effect"
    screenshot(page, screenshots, "b290-effects")
    page.goto(url + "fx-b291.html")
    page.wait_for_function("document.querySelectorAll('canvas').length===16")
    assert all(page.evaluate(pixel_script)), "unpainted B291 effect"
    page.locator("#team").select_option("1")
    page.locator("#density").select_option("low")
    page.locator("#zoom").select_option("compact")
    assert all(page.evaluate(pixel_script)), "unpainted compact B291 effect"
    screenshot(page, screenshots, "b291-effects")
    page.goto(url + "fx-b292.html")
    page.wait_for_function("document.querySelectorAll('canvas').length===17")
    assert all(page.evaluate(pixel_script)), "unpainted B292 effect"
    page.locator("#team").select_option("1")
    page.locator("#density").select_option("low")
    page.locator("#zoom").select_option("compact")
    assert all(page.evaluate(pixel_script)), "unpainted compact B292 effect"
    screenshot(page, screenshots, "b292-effects")
    page.goto(url + "fx-b293.html")
    assert page.locator("#samples canvas").count() == 32
    assert all(page.evaluate(pixel_script)), "unpainted B293 effects"
    page.locator("#team").select_option("1")
    page.locator("#density").select_option("low")
    assert all(page.evaluate(pixel_script)), "unpainted compact B293 effects"
    lab = page.frame_locator('iframe[title="스위치백 전투 이펙트"]')
    assert lab.locator("canvas").count() == 15
    assert all(lab.locator("html").evaluate(pixel_script)), "unpainted B293 effect"
    lab.locator("#density").select_option("low")
    lab.locator("#zoom").select_option("compact")
    assert all(lab.locator("html").evaluate(pixel_script)), "unpainted compact B293 effect"
    screenshot(page, screenshots, "b293-effects")
    page.goto(url)
    page.wait_for_function("navigator.serviceWorker.controller")
    page.wait_for_function("""async build => (await caches.keys()).some(k => k.endsWith('-'+build.toLowerCase())) &&
        !!(await caches.match(new URL('b284-fx.js',location.href))) &&
        !!(await caches.match(new URL('b285-fx.js',location.href))) &&
        !!(await caches.match(new URL('b286-fx.js',location.href))) &&
        !!(await caches.match(new URL('b287-fx.js',location.href))) &&
        !!(await caches.match(new URL('b288-fx.js',location.href))) &&
        !!(await caches.match(new URL('fx-b288.html',location.href))) &&
        !!(await caches.match(new URL('b289-switchback.js',location.href))) &&
        !!(await caches.match(new URL('b289-fx.js',location.href))) &&
        !!(await caches.match(new URL('fx-b289.html',location.href))) &&
        !!(await caches.match(new URL('b290-fx.js',location.href))) &&
        !!(await caches.match(new URL('fx-b290.html',location.href))) &&
        !!(await caches.match(new URL('b291-fx.js',location.href))) &&
        !!(await caches.match(new URL('fx-b291.html',location.href))) &&
        !!(await caches.match(new URL('b292-fx.js',location.href))) &&
        !!(await caches.match(new URL('fx-b292.html',location.href))) &&
        !!(await caches.match(new URL('fx-b293.html',location.href))) &&
        !!(await caches.match(new URL('b293-fx.js',location.href))) &&
        !!(await caches.match(new URL('b294-fx.js',location.href))) &&
        !!(await caches.match(new URL('fx-b294.html',location.href))) &&
        !!(await caches.match(new URL('ultimate-lab.html',location.href))) &&
        !!(await caches.match(new URL('ultimate-lab.js',location.href)))""", arg=build)
    page.context.set_offline(True)
    try:
        page.reload()
        page.wait_for_function("build => BREACH_BUILD===build && typeof drawB284Effect==='function' && typeof drawB285Effect==='function' && typeof drawB286Effect==='function' && typeof drawB287Effect==='function' && typeof drawB288Effect==='function' && typeof drawB289Effect==='function' && typeof drawB290Effect==='function' && typeof drawB291Effect==='function' && typeof drawB292Effect==='function' && typeof b289RiflePose==='function'", arg=build)
        page.goto(url + "fx-b293.html")
        offline_lab = page.frame_locator('iframe[title="스위치백 전투 이펙트"]')
        offline_lab.locator("canvas").first.wait_for(state="visible")
        assert offline_lab.locator("canvas").count() == 15
        page.goto(url + "ultimate-lab.html")
        page.locator("#controls:not([disabled])").wait_for()
        assert page.locator("#stage canvas").count() == 2
    finally:
        page.context.set_offline(False)
    print("FX labs B273–B294, B284–B293 pixels and controls, service worker and offline load", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--browser", default="/usr/bin/chromium")
    parser.add_argument("--screenshots", type=Path)
    args = parser.parse_args()
    if args.screenshots:
        args.screenshots.mkdir(parents=True, exist_ok=True)
    with ThreadingHTTPServer(("127.0.0.1", 0), StaticFiles) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch(executable_path=args.browser)
                page = browser.new_page(viewport={"width":1280,"height":800})
                page.set_default_timeout(6500)
                errors = []
                def report_page_error(error):
                    errors.append(str(error))
                    print(f"Browser error: {error}", flush=True)

                page.on("pageerror", report_page_error)
                url = f"http://127.0.0.1:{server.server_port}/breach/"
                batch_inputs(page, url, args.screenshots)
                earlier_interactions(page, url, args.screenshots)
                roster_render(page)
                labs_and_cache(page, url, args.screenshots)
                assert not errors, errors
                browser.close()
        finally:
            server.shutdown()


if __name__ == "__main__":
    main()

"""Check B288 pose continuity, guardian routing and combat in Chromium."""

import argparse
from base64 import b64decode
from io import BytesIO
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b286 import ARM_SWEEP, HANDS, aurora, colossus, cue, ready, target_mouse, touch, trigon
from browser_b287 import bloom, switchback_terrain
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, aim, prepare, screenshot, select_hero

POSES = """() => {
 window.b288Frames=[];
 const renderArms=b170BeginArms, actorDraw=drawActor;
 b170BeginArms=function(a,p,preview){
  if(a===me&&!preview){
   const ar=armPresentation(p.b437r?.actor||a,p);
   const legs=[0,1].map(i=>b66d1gLegPose(a,p,i));
   b288Frames.push({feet:legs.flatMap(l=>[l.p.x,l.p.boot.soleY,l.j.x,l.j.y]),
    hip:[legs[0].ax,legs[0].hip], sh:[ar.ax,ar.ay],
    hand:[ar.front.x-ar.ax,ar.front.y-ar.ay],
    main:[ar.rear.x,ar.rear.y], active:a.flash>0, reload:a.reload>0,
    face:a.face,vx:a.vx,ground:a.ground,land:a.landPose,
    burst:!!a.b46Burst});
  }
  return renderArms.apply(this,arguments);
 };
 drawActor=function(a,...args){
  actorDraw(a,...args);
  if(a!==me||!b288Frames.length)return;
  const wrist=B169_WRISTS.get(a)?.find(w=>w.support);
  if(wrist)b288Frames.at(-1).elbow=[wrist.ex,wrist.ey];
 };
}"""

GUARDIAN_ARENA = """() => {
 platforms=[{x:0,y:750,w:W},{x:535,y:640,w:175},{x:545,y:515,w:280}];
 walls=[{x:535,y:665,w:88,h:85,hp:100,max:100,dead:0}];
 actors[1].x=actors[1].px=950;
 actors[2].x=actors[2].px=310;
}"""


def animation(page, directory, name, point):
    if not directory:
        return
    from PIL import Image
    # Sample a short run of live Canvas frames without pausing the engine.
    images = page.evaluate("""async ([cx,cy]) => {
     const box=document.createElement('canvas'),out=[];
     box.width=290;box.height=225;
     const draw=box.getContext('2d'), bounds=cv.getBoundingClientRect();
     const rx=cv.width/bounds.width,ry=cv.height/bounds.height;
     for(let i=0;i<18;i++){
      await new Promise(done=>setTimeout(done,40));
      draw.drawImage(cv,(cx-145)*rx,(cy-132)*ry,290*rx,225*ry,0,0,290,225);
      out.push(box.toDataURL().split(',')[1]);
     }
     return out;
    }""", point)
    frames = [Image.open(BytesIO(b64decode(data))).convert("RGB") for data in images]
    frames[0].save(directory/f"{name}.gif",save_all=True,append_images=frames[1:],duration=40,loop=0)


def elevated_point(page, side):
    point=page.evaluate("""side=>{
      const x=(me.x-camX)*scale,y=(me.y+bodyPose(me).sh-camY)*scale;
      for(const [dx,dy] of [[60,95],[75,95],[40,86],[45,110],[55,140],[25,90],[90,122]]){
       const px=x+side*dx,py=y-dy;
       if(document.elementFromPoint(px,py)===cv)return [px,py];
      }
      return null;
    }""",side)
    assert point,"No elevated point on the game canvas"
    return point


def pose_check(page, hero, directory, label):
    prepare(page,hero,dist=145)
    page.evaluate("platforms=[{x:0,y:750,w:W}]")
    page.evaluate(POSES)
    position=page.evaluate("[(me.x-camX)*scale,(me.y-camY)*scale]")
    page.mouse.move(*elevated_point(page,1))
    page.wait_for_function("Math.sin(me.angle)<-.6")
    page.mouse.down()
    try:
        animation(page,directory,f"{hero}-stationary-{label}",position)
        page.wait_for_timeout(650)
    finally:
        page.mouse.up()
    frames=page.evaluate("b288Frames.filter(f=>f.ground && Math.abs(f.vx)<5)")
    assert len(frames)>=15 and any(f["active"] for f in frames),frames[-10:]
    jump=max(abs(b-a) for first,second in zip(frames,frames[1:]) for a,b in zip(first["feet"]+first["hip"],second["feet"]+second["hip"]))
    reach=max((f["hand"][0]**2+f["hand"][1]**2)**.5 for f in frames)
    print(f"{label} {hero}: stationary max lower jump {jump:.2f}, support reach {reach:.2f}",flush=True)
    if label=="after":
        if hero=="trigon":
            assert jump<1.1,jump
            assert max(f["main"][1] for f in frames)-min(f["main"][1] for f in frames)>1,frames
        else:
            assert reach<=20.1,reach
    page.evaluate("b288Frames.length=0")
    page.keyboard.down("KeyD")
    page.mouse.down()
    try:
        page.wait_for_function("b288Frames.some(f=>f.active && f.vx>75)")
        page.mouse.move(*elevated_point(page,-1))
        page.wait_for_function("b288Frames.some(f=>f.face===-1 && f.vx>75)")
        page.keyboard.press("KeyW")
        page.wait_for_function("b288Frames.some(f=>!f.ground && f.active)")
    finally:
        page.keyboard.up("KeyD")
        page.mouse.up()
    page.wait_for_function("me.ground")
    assert page.evaluate("""() => {
     const walking=b288Frames.filter(f=>f.ground&&f.vx>75).map(f=>f.feet[0]);
     return walking.length>3&&Math.max(...walking)-Math.min(...walking)>1;
    }""")
    page.evaluate("b288Frames.length=0; me.shot=0")
    page.mouse.click(*elevated_point(page,-1))
    page.wait_for_function("b288Frames.some(f=>f.active && f.ground)")
    if hero=="switchback":
        page.evaluate("me.ammo=2")
        page.keyboard.press("KeyR")
        page.wait_for_function("b288Frames.some(f=>f.reload)")
        page.wait_for_function("me.reload<=0")
        ready(page)
        page.keyboard.press("ShiftLeft")
        cue(page,"b286Step")
        page.wait_for_function("me.b46Burst && me.dash<=0")
        page.mouse.click(*elevated_point(page,-1))
        page.wait_for_function("b288Frames.some(f=>f.burst&&f.active)")
        if label=="after":
            assert page.evaluate("""() => b288Frames.some(f=>f.elbow && f.burst) && b288Frames.filter(f=>f.elbow).every(f=>{
              const [x,y]=f.elbow, [sx,sy]=f.sh,[hx,hy]=f.hand;
              return Math.hypot(x-sx,y-sy)<13 && Math.hypot(x-sx-hx,y-sy-hy)<13;
            })""")

    assert page.evaluate("b288Frames.every(f=>[...f.feet,...f.main,...f.hand].every(Number.isFinite))")


def guardian(page,directory,label):
    prepare(page,"ballast")
    page.evaluate(GUARDIAN_ARENA)
    page.keyboard.press("KeyZ")
    cue(page,"b266Summon")
    # Isolate the B287 route choice while preserving the real arena simulation.
    page.evaluate("""() => {
      const upper=platforms[2]; me.x=me.px=795; me.y=me.py=upper.y;
      me.vx=me.vy=0; me.ground=true;
    }""")
    if label=="before":
        page.wait_for_timeout(1700)
        assert page.evaluate("b651Companion(me)?.surface===platforms[0] && !b651Companion(me)?.b269Air")
        screenshot(page,directory,"ballast-stalled-before",world=True)
        print("before ballast: guardian stalls at the blocked direct hop",flush=True)
        return
    page.wait_for_function("b651Companion(me)?.b269Air?.p===platforms[1]")
    screenshot(page,directory,"ballast-hop-after",world=True)
    page.wait_for_function("b651Companion(me)?.surface===platforms[2]")
    screenshot(page,directory,"ballast-upper-after",world=True)
    # Force a descent goal below the overhanging source ledge.
    page.evaluate("walls=[]; me.x=me.px=775; me.y=me.py=750; me.ground=true")
    page.wait_for_function("b651Companion(me)?.surface===platforms[0]")
    print("after ballast: 2-hop ascent around the wall and descent under the ledge",flush=True)
    prepare(page,"ballast",dist=145)
    page.evaluate("platforms=[{x:0,y:750,w:W},{x:373,y:630,w:230}]; actors[1].x=actors[1].px=920")
    page.keyboard.press("KeyZ")
    cue(page,"b266Summon")
    page.keyboard.press("KeyW")
    page.wait_for_function("!me.ground && me.vy<0")
    page.wait_for_function("me.ground && me.y===630 && b651Companion(me)?.surface===platforms[1]")
    page.keyboard.press("KeyS")
    page.wait_for_function("me.ground && me.y===750 && b651Companion(me)?.surface===platforms[0]")
    print("after ballast: owner jump and drop inputs followed by guardian",flush=True)
    page.wait_for_function("b54CD(me,4)<=0 && b266CanMount(me,b651Companion(me))")
    page.keyboard.press("KeyZ")
    page.wait_for_function("b266Mounted(me)")
    page.wait_for_function("b54CD(me,4)<=0")
    page.keyboard.press("KeyZ")
    page.wait_for_function("!b266Mounted(me) && b651Companion(me)?.surface===platforms[0]")


def ballast_combat(page, directory):
    prepare(page,"ballast",dist=62,charge=3,transcend=True)
    page.mouse.click(*target_mouse(page))
    cue(page,"b266Basic")
    assert page.evaluate("actors[1].hp<2000")
    ready(page)
    page.keyboard.press("KeyZ")
    cue(page,"b266Summon")
    cue(page,"b266BeastHit")
    assert page.evaluate("b651Companion(me)?.hits===1")
    assert page.evaluate("""() => {
      const pet=b651Companion(me), hp=pet.hp;
      return b651DamageCompanion(actors[1],pet,10)===10 && pet.hp===hp-10;
    }""")
    cue(page,"b288BeastDamage")
    screenshot(page,directory,"ballast-guardian-hit",world=True)
    page.keyboard.press("KeyE")
    page.wait_for_function("me.castKind===1 && me.castTime>0")
    ready(page)
    page.keyboard.press("KeyQ")
    cue(page,"b266Ult")
    page.wait_for_function("heroFields.some(f=>f.type==='qaBallastEcho')")


def colossus_combat(page,directory,label):
    prepare(page,"colossus",dist=82,charge=3)
    page.mouse.click(*target_mouse(page))
    cue(page,"b261Punch")
    assert page.evaluate("actors[1].hp<2000 && qa.cues.find(f=>f.style==='b261Punch').r===103")
    if label=="after":
        cue(page,"b288FistHit")
    screenshot(page,directory,f"colossus-punch-{label}",world=True)
    prepare(page,"colossus",dist=104,charge=3)
    page.keyboard.press("ShiftLeft")
    cue(page,"b261Drive")
    assert page.evaluate("actors[1].hp<2000 && qa.cues.find(f=>f.style==='b261Drive').r===120")
    screenshot(page,directory,f"colossus-slam-{label}",world=True)
    if label=="after":
        colossus(page)


def breaknot(page,directory):
    prepare(page,"breaknot",dist=59,transcend=True)
    page.evaluate("platforms=[{x:0,y:750,w:W}]")
    page.mouse.move(*target_mouse(page))
    page.mouse.down()
    try:
        page.wait_for_function("fx.some(f=>f.style==='b55Upper')")
        assert page.evaluate("actors[1].hp<1955 && b57Nodes(me).length<=3")
        assert page.evaluate("fx.find(f=>f.style==='b55Upper').art.arc===.88")
        screenshot(page,directory,"breaknot-uppercut",world=True)
    finally:
        page.mouse.up()
    prepare(page,"breaknot",dist=86,transcend=True,charge=3)
    page.evaluate("me.mutations[0]=2")
    page.keyboard.press("ShiftLeft")
    cue(page,"b267Ram")
    page.wait_for_function("b57Nodes(me).length>0")
    ready(page)
    page.keyboard.press("KeyQ")
    page.wait_for_function("fx.some(f=>f.style==='b57Fracture')")
    assert page.evaluate("b57Nodes(me).length===0")
    prepare(page,"breaknot",dist=95,charge=3)
    page.evaluate("platforms=[{x:0,y:750,w:W}]")
    page.keyboard.press("KeyE")
    page.wait_for_function("me.b52Leap")
    page.wait_for_function("!me.b52Leap && me.ground && b57Nodes(me).length>0")


def splinter(page,directory):
    prepare(page,"splinter",dist=95,transcend=True,charge=2)
    page.mouse.click(*target_mouse(page))
    cue(page,"b268Hit")
    assert page.evaluate("actors[1].hp<2000")
    assert page.evaluate("""() => {
      const rig=b162CommonRig(me,combatArtPose(me)), ar=armPresentation(me,rig);
      const expected=rig.point(...rig.def.rear);
      return !ar.b286Free && Math.hypot(expected.x-ar.rear.x,expected.y-ar.rear.y)<.26;
    }""")
    ready(page)
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("qa.cues.some(f=>f.style==='b268Hit'&&f.art.k==='focus')")
    page.wait_for_function("b56Ready(me,0)")
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("qa.cues.some(f=>f.style==='b268Launch'&&f.art.k==='kick')")
    prepare(page,"splinter",dist=110,charge=3,side=-1)
    page.keyboard.press("KeyE")
    page.wait_for_function("qa.cues.some(f=>f.style==='b268Blast'&&f.r===90)")
    prepare(page,"splinter",dist=110,transcend=True,charge=3,side=-1)
    page.keyboard.press("KeyQ")
    page.wait_for_function("qa.cues.some(f=>f.style==='b268Echo'&&f.art.stage===2)")
    assert page.evaluate("qa.cues.filter(f=>f.style==='b268Echo').map(f=>f.r).join()==='115,145'")
    screenshot(page,directory,"splinter-echo",world=True)


def mirage(page,directory):
    prepare(page,"mirage",dist=138,side=-1,transcend=True)
    page.mouse.click(*target_mouse(page))
    page.wait_for_function("actors[1].hp<2000")
    assert page.evaluate("""() => {
      const rig=b162CommonRig(me,combatArtPose(me)), ar=armPresentation(me,rig);
      const grip=rig.point(...rig.def.rear);
      return ar.free && Math.hypot(ar.front.x-ar.ax,ar.front.y-ar.ay)<21.3 &&
       Math.hypot(grip.x-ar.rear.x,grip.y-ar.rear.y)<.26;
    }""")
    ready(page)
    page.keyboard.press("ShiftLeft")
    cue(page,"b276MirageDeploy")
    page.wait_for_function("mirageDouble(me)?.b193ShotAt>0")
    screenshot(page,directory,"mirage-double",world=True)
    ready(page)
    page.keyboard.press("KeyE")
    page.wait_for_function("fx.some(f=>f.b194MirageSwap)")
    assert page.evaluate("Math.abs(me.x-465)>65 && Math.abs(mirageDouble(me).x-465)<5")
    ready(page)
    page.keyboard.press("KeyQ")
    page.wait_for_function("heroFields.filter(f=>f.type==='miragePhantom').length===2")


def ignis(page,directory):
    prepare(page,"ignis",dist=101,transcend=True)
    page.mouse.click(*target_mouse(page))
    page.wait_for_function("actors[1].burns.some(b=>b.a===me)")
    ready(page)
    page.evaluate("""() => {
      me.heat=90;
      const second=make(0,1,actors[1].x+70);
      second.y=second.py=750;second.hp=2000;second.dummy=true;second.ground=true;second.protect=0;
      actors.push(second);
    }""")
    page.keyboard.press("KeyE")
    cue(page,"b234HeatSpread")
    assert page.evaluate("b67hHeat(me)>0 && actors[3].burns.some(b=>b.a===me)")
    screenshot(page,directory,"ignis-heat-spread",world=True)
    ready(page)
    page.keyboard.press("KeyQ")
    page.wait_for_function("heroFields.filter(f=>f.type==='ignisFurnace').length===4")


def chronos(page,directory):
    prepare(page,"chronos",dist=128,transcend=True)
    page.mouse.click(*target_mouse(page))
    page.wait_for_function("actors[1].hp<2000")
    aim(page,-1,140)
    page.evaluate("me.ammo=2")
    page.keyboard.press("KeyR")
    page.wait_for_function("me.reload>0 && qa.poses.some(p=>p.reload)")
    page.wait_for_function("me.reload<=0")
    page.evaluate("me.history=[{at:elapsed-1,x:me.x-62,y:me.y,hp:me.hp}]")
    assert page.evaluate("!!rewindPoint(me)")
    page.keyboard.press("KeyE")
    page.wait_for_function("fx.some(f=>f.style==='b198TimeArrive')")
    screenshot(page,directory,"chronos-arrival",world=True)
    prepare(page,"chronos",dist=120)
    page.keyboard.press("KeyE")
    cue(page,"b288ChronosFail")
    assert page.evaluate("fx.some(f=>f.style==='b198TimeLeave') && !fx.some(f=>f.style==='b198TimeArrive')")
    prepare(page,"chronos",dist=120,transcend=True)
    page.keyboard.press("KeyQ")
    page.wait_for_function("heroFields.filter(f=>f.type==='timeDebtWave').length===3")


def mobile_effects(browser,url,directory):
    for variant,width,height,hero in (("cover",360,840,41),("inner",656,728,40)):
        context=browser.new_context(viewport={"width":width,"height":height},device_scale_factor=3,
                                    is_mobile=True,has_touch=True)
        page=context.new_page()
        page.goto(url)
        select_hero(page,hero)
        page.evaluate(OBSERVE)
        page.evaluate(PREPARE,{"id":"trigon" if hero==41 else "colossus","dist":99,"charge":3})
        page.evaluate("reduceMotion=true")
        page.locator("#touchSkill1").tap()
        cue(page,"b286PrismDeploy" if hero==41 else "b261Drive")
        if hero==41:
            ready(page)
            page.locator("#touchSkill2").tap()
            page.wait_for_function("fx.some(f=>f.b66PrismRadius===30)")
        else:
            cue(page,"b288FistHit")
        assert page.evaluate("visualDensity===2 && document.documentElement.scrollWidth<=innerWidth")
        screenshot(page,directory,f"fold7-{variant}-combat-low",world=True)
        context.close()
    print("Fold7 cover and inner: low-density live Trigon and Colossus effects",flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference",type=Path)
    parser.add_argument("--screenshots",type=Path)
    parser.add_argument("--reference-only",action="store_true")
    args=parser.parse_args()
    directory=args.screenshots
    if directory:
        directory.mkdir(parents=True,exist_ok=True)
    runs=[] if args.reference_only else [(ROOT,"after")]
    if args.reference:
        runs.insert(0,(args.reference,"before"))
    with sync_playwright() as playwright:
        browser=playwright.chromium.launch(executable_path="/usr/bin/chromium")
        for root,label in runs:
            with serve(root) as url:
                page=browser.new_page(viewport={"width":1280,"height":800})
                page.set_default_timeout(6500)
                errors=[]
                page.on("pageerror",lambda error:errors.append(str(error)))
                for hero,name in ((41,"trigon"),(39,"switchback"),(45,"ballast"),(40,"colossus")):
                    page.goto(url)
                    select_hero(page,hero)
                    page.evaluate(OBSERVE)
                    if hero in (39,41):
                        pose_check(page,name,directory,label)
                        if label=="after":
                            (trigon(page) if hero==41 else switchback_terrain(page,directory))
                            screenshot(page,directory,f"{name}-combat",world=True)
                    elif hero==45:
                        guardian(page,directory,label)
                        if label=="after":
                            ballast_combat(page,directory)
                    else:
                        colossus_combat(page,directory,label)
                if label=="after":
                    for hero,test in ((46,breaknot),(47,splinter),(9,mirage),(10,ignis),(11,chronos)):
                        page.goto(url)
                        select_hero(page,hero)
                        page.evaluate(OBSERVE)
                        test(page,directory)
                        print(f"{hero}: live action and render samples",flush=True)
                    for hero,test in ((44,bloom),(17,aurora)):
                        page.goto(url)
                        select_hero(page,hero)
                        page.evaluate(OBSERVE)
                        test(page)
                    rows=page.evaluate(ARM_SWEEP,{"fixture":PREPARE,"heroes":HANDS})
                    assert len([r for r in rows if r["count"]])>=15,rows
                    touch(browser,url,directory)
                    mobile_effects(browser,url,directory)
                assert not errors,errors
                page.close()
        browser.close()


if __name__=="__main__":
    main()

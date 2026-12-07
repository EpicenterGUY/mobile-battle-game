"""Verify B289 Switchback's authored rig and protocol with the live game engine."""

import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b286 import ARM_SWEEP, HANDS, aurora, cue, ready, target_mouse
from browser_b287 import bloom
from browser_b288 import animation, ballast_combat, colossus_combat, guardian, pose_check, mobile_effects
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, aim, prepare, screenshot, select_hero

RIG_SWEEP = """() => {
 const a=me, saved=ctx, can=document.createElement('canvas'), rows=[];
 can.width=210;can.height=175;ctx=can.getContext('2d');
 let longest=0,headTurn=0;
 try{
  for(const burst of [false,true]){
   a.b46Burst=burst;
   for(const [vx,ground,vy] of [[0,true,0],[210,true,0],[-210,true,0],[0,false,-420],[0,false,530]]){
    a.vx=vx;a.ground=ground;a.vy=vy;a.readyPose=1;a.walk=1.05;
    for(let i=0;i<48;i++){
     a.angle=i*Math.PI/24;
     const p=b289LiveRig(a), ar=p.b162Arms,front=p.point(...p.def.front),rear=p.point(...p.def.rear);
     if(ar.free||Math.hypot(ar.front.x-front.x,ar.front.y-front.y)>.001||
      Math.hypot(ar.rear.x-rear.x,ar.rear.y-rear.y)>.001)throw Error('contact '+a.angle);
     ctx.save();ctx.translate(90-a.x,139-a.y);drawActor(a,1);ctx.restore();
     const elbows=B169_WRISTS.get(a);
     if(elbows.length!==2)throw Error('limbs '+elbows.length);
     const hand=elbows.find(e=>e.support),main=elbows.find(e=>!e.support);
     longest=Math.max(longest,Math.hypot(hand.x-ar.ax,hand.y-ar.ay),Math.hypot(main.x-p.body.lean-p.b437r.yaw*1.6,main.y-p.sh-1.6));
     for(const e of elbows){
      const ax=e.support?ar.ax:p.body.lean+p.b437r.yaw*1.6,ay=e.support?ar.ay:p.sh+1.6;
      const length=Math.max(Math.hypot(e.ex-ax,e.ey-ay),Math.hypot(e.ex-e.x,e.ey-e.y));
      if(!Number.isFinite(length)||length>13.5)throw Error('forearm '+length+' at '+a.angle);
     }
     headTurn=Math.max(headTurn,Math.abs(p.b437r.depth));
    }
    rows.push([burst,vx,ground,vy]);
   }
  }
 } finally{ctx=saved;}
 return {longest,headTurn,rows:rows.length};
}"""


def start_case(page,url,hero):
    page.goto(url)
    select_hero(page,hero)
    page.evaluate(OBSERVE)


def reference_pose(page,directory):
    prepare(page,"switchback",dist=150)
    page.evaluate("platforms=[{x:0,y:750,w:W}]")
    point=page.evaluate("[(me.x-camX)*scale,(me.y-camY)*scale]")
    page.mouse.move(*target_mouse(page))
    page.mouse.down()
    try:
        cue(page,"b286Mark")
        assert page.evaluate("qa.poses.some(p=>p.supportFree && p.grip===null)")
        animation(page,directory,"switchback-stationary-before",point)
    finally:
        page.mouse.up()


def movement(page, directory):
    prepare(page,"switchback",dist=140)
    page.evaluate("platforms=[{x:0,y:750,w:W}]")
    point=page.evaluate("[(me.x-camX)*scale,(me.y-camY)*scale]")
    aim(page,-1,140)
    page.keyboard.down("KeyD")
    page.mouse.down()
    try:
        page.wait_for_function("me.vx>80 && me.face<0 && me.b122cVisualShot")
        page.keyboard.press("KeyW")
        page.wait_for_function("!me.ground && me.vy<0")
        aim(page,1,140)
        animation(page,directory,"switchback-moving-after",point)
    finally:
        page.keyboard.up("KeyD")
        page.mouse.up()
    page.wait_for_function("me.ground")
    assert page.evaluate("qa.poses.some(p=>!p.ground) && qa.poses.every(p=>p.coordinates.every(Number.isFinite) && p.grip<.3)")


def switchback(page,directory):
    prepare(page,"switchback",dist=150)
    page.evaluate("platforms=[{x:0,y:750,w:W}]")
    anchor=page.evaluate("[(me.x-camX)*scale,(me.y-camY)*scale]")
    page.mouse.move(*target_mouse(page))
    page.mouse.down()
    try:
        cue(page,"b289PrecisionHit")
        animation(page,directory,"switchback-stationary-after",anchor)
    finally:
        page.mouse.up()
    assert page.evaluate("""() => {
     const shot=me.b122cVisualShot, muzzle=qa.cues.find(f=>f.style==='b289PrecisionShot');
     return !!shot&&!!muzzle&&actors[1].hp<2000&&!me.tenthCharge&&!me.b286Cross;
    }""")
    screenshot(page,directory,"precision",world=True)
    ready(page)
    page.keyboard.press("ShiftLeft")
    cue(page,"b289Morph")
    page.wait_for_function("b289ModeBlend(me)>0 && b289ModeBlend(me)<1")
    screenshot(page,directory,"morph",world=True)
    page.wait_for_function("!b289MorphTime(me) && me.b46Burst && b289RifleLength(me)===25")
    ready(page)
    page.wait_for_function("me.shot<=0")
    page.mouse.click(*target_mouse(page))
    cue(page,"b289BurstShot")
    cue(page,"b289ScatterHit")
    screenshot(page,directory,"burst",world=True)
    page.evaluate("me.ammo=2")
    page.keyboard.press("KeyR")
    page.wait_for_function("me.reload>0 && me.reload<1.1")
    screenshot(page,directory,"reload",world=True)

    prepare(page,"switchback",dist=180,transcend=True)
    page.evaluate("platforms=[{x:0,y:750,w:W}]; me.cool=[2,7]")
    target_mouse(page)
    page.keyboard.press("KeyQ")
    cue(page,"b289Protocol")
    assert page.evaluate("me.cool[0]===0 && me.cool[1]===0 && b289Protocol(me).until-elapsed>7.3")
    assert page.evaluate("!shots.length")
    screenshot(page,directory,"protocol",world=True)
    ready(page)
    page.keyboard.press("KeyE")
    page.wait_for_function("me.b289Gate && me.b289Gate.arm>elapsed")
    screenshot(page,directory,"gate",world=True)
    cue(page,"b289Intercept")
    assert page.evaluate("b289Protocol(me).used[0] && actors[1].hp<2000")
    ready(page)
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("me.b46Burst && me.cool[1]===0 && !b289MorphTime(me)")
    ready(page)
    target_mouse(page)
    page.keyboard.press("KeyE")
    cue(page,"b289Sweep")
    assert page.evaluate("b289Protocol(me).used.every(Boolean) && qa.cues.find(f=>f.style==='b289Sweep').r===210")
    screenshot(page,directory,"sweep",world=True)
    ready(page)
    page.wait_for_function("me.cool[0]<=0")
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("!me.b46Burst && !b289MorphTime(me)")
    assert page.evaluate("me.cool[1]>0")

    prepare(page,"switchback",dist=185)
    page.evaluate("walls=[{x:540,y:661,w:20,h:89,hp:100,max:100,dead:0}]; me.mutations[1]=1")
    target_mouse(page)
    page.keyboard.press("KeyE")
    page.wait_for_function("me.b289Gate && me.b289Gate.length<90")
    page.wait_for_function("!me.b289Gate")
    assert page.evaluate("actors[1].hp===2000 && !qa.cues.some(f=>f.style==='b289Intercept')")
    prepare(page,"switchback",dist=125,mutation=True)
    page.evaluate("me.mutations[0]=2; me.ammo=2")
    page.keyboard.press("ShiftLeft")
    cue(page,"b289Morph")
    assert page.evaluate("me.b46Burst && me.auxArmorT>0 && Math.abs(me.vx)<2")
    ready(page)
    page.keyboard.press("KeyE")
    cue(page,"b289Sweep")
    assert page.evaluate("qa.cues.find(f=>f.style==='b289Sweep').r===176 && me.vx<0")
    ready(page)
    page.keyboard.press("Space")
    cue(page,"b289Service")
    assert page.evaluate("me.ammo===5")

    prepare(page,"switchback",dist=180)
    page.evaluate("me.mutations[0]=1")
    page.keyboard.press("ShiftLeft")
    cue(page,"b289Morph")
    assert page.evaluate("Math.abs(me.b289Morph.end-me.b289Morph.start-.24)<.001")
    ready(page)
    page.keyboard.press("KeyQ")
    cue(page,"b289Protocol")
    assert page.evaluate("b289Protocol(me).until-elapsed>5.3 && b289Protocol(me).until-elapsed<=6")

    prepare(page,"switchback",dist=150)
    r=page.evaluate(RIG_SWEEP)
    assert r["rows"]==10 and r["headTurn"]>.95 and r["longest"]<25,r
    print("Switchback authored rig",r,flush=True)
    prepare(page,"switchback",dist=125)
    page.evaluate("""() => {
     platforms=[{x:0,y:750,w:W}];me.ult=0;
     const a=me,b=actors[1];a.angle=0;
     walls=[{x:530,y:675,w:20,h:75,hp:100}];
     if(b289Bot(a,b,125)||a.b46Burst)throw Error('bot behind cover');
     walls=[];
     if(!b289Bot(a,b,125)||!a.b46Burst)throw Error('bot close');
    }""")
    movement(page,directory)
    print("Switchback basic, morph, skills, aux, cover and AI checks passed",flush=True)


def touch_switchback(browser,url,directory):
    for variant,width,height in (("cover",360,840),("inner",656,728)):
        context=browser.new_context(viewport={"width":width,"height":height},device_scale_factor=3,
                                    is_mobile=True,has_touch=True)
        page=context.new_page()
        page.set_default_timeout(6500)
        start_case(page,url,39)
        page.evaluate(PREPARE,{"id":"switchback","dist":140})
        page.evaluate("reduceMotion=true")
        page.locator("#fire").tap()
        cue(page,"b289PrecisionShot")
        ready(page)
        page.locator("#touchSkill1").tap()
        cue(page,"b289Morph")
        ready(page)
        page.locator("#touchSkill2").tap()
        cue(page,"b289Sweep")
        assert page.evaluate("me.b46Burst && visualDensity===2 && document.documentElement.scrollWidth<=innerWidth")
        screenshot(page,directory,f"fold7-{variant}-switchback-low")
        context.close()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference",type=Path)
    parser.add_argument("--screenshots",type=Path)
    parser.add_argument("--switch-only",action="store_true")
    args=parser.parse_args()
    directory=args.screenshots
    if directory:
        directory.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as playwright:
        browser=playwright.chromium.launch(executable_path="/usr/bin/chromium")
        page=browser.new_page(viewport={"width":1280,"height":800})
        page.set_default_timeout(6500)
        errors=[]
        page.on("pageerror",lambda error:errors.append(str(error)))
        if args.reference:
            with serve(args.reference) as baseline:
                start_case(page,baseline,39)
                reference_pose(page,directory)
        with serve(ROOT) as url:
            start_case(page,url,39)
            switchback(page,directory)
            touch_switchback(browser,url,directory)
            if not args.switch_only:
                for hero,test in ((41,lambda p:pose_check(p,"trigon",directory,"after")),
                    (40,lambda p:colossus_combat(p,directory,"after")),
                    (45,lambda p:(guardian(p,directory,"after"),ballast_combat(p,directory))),
                    (44,bloom),(17,aurora)):
                    start_case(page,url,hero)
                    test(page)
                rows=page.evaluate(ARM_SWEEP,{"fixture":PREPARE,"heroes":[h for h in HANDS if h!=39]})
                assert len([r for r in rows if r["count"]])>=14,rows
                mobile_effects(browser,url,directory)
                print("B288 feedback regressions, Bloom E and shared one-handed profiles passed",flush=True)
        assert not errors,errors
        browser.close()


if __name__=="__main__":
    main()

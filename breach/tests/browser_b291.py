"""Live B291 combat and matched Trigon captures in Chromium."""
import argparse
from base64 import b64decode
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from browser_b286 import aurora, cue, ready, target_mouse
from browser_b288 import elevated_point
from browser_b290 import POSE, capture, save_capture, start, trigon_pose
from browser_quality import RENDER_POSES, serve
from browser_regression import PREPARE, ROOT, aim, prepare, screenshot

HELD = {15: "arclight", 16: "talon", 17: "aurora", 30: "meridian", 43: "fulcrum",
        51: "parallax", 52: "morrow", 53: "cairn", 39: "switchback"}


def flat(page):
    page.evaluate("platforms=[{x:0,y:750,w:W}] ; me.arrivalAt=-10")


def sheets(out, names, prefix):
    for suffix in ("full", "legs", "selection"):
        images = [Image.open(out/f"{stem}-{suffix}-{build}.png").convert("RGB") for stem,build in names]
        w,h=images[0].size
        board=Image.new("RGB",(w*len(names),h+24),"#14232f")
        captions=ImageDraw.Draw(board)
        for i,((stem,build),im) in enumerate(zip(names,images)):
            board.paste(im,(i*w,24));captions.text((i*w+8,5),f"{build.upper()} · {stem.title()}",fill="white")
        board.save(out/f"{prefix}-{suffix}.png")


def compare_trigon(browser, roots, out):
    options=[(label,root) for label,root in roots if root]
    sequences={}
    for label,root in options:
        with serve(root) as url:
            page=browser.new_page(viewport={"width":1280,"height":800})
            page.set_default_timeout(8500)
            errors=[]
            page.on("pageerror",lambda error:errors.append(str(error)))
            sequences[label]=trigon_pose(page,url,out,label)
            if label=="b291":
                prepare(page,"trigon",dist=145)
                flat(page)
                pose=page.evaluate("""() => {
                  legs.length=0;render(1,0);
                  return legs.at(-1).measure.map(l=>[l.ax,l.hip,l.j.x,l.p.x,l.p.boot.f]);
                }""")
                assert pose[0][:2]==pose[1][:2] and 8<pose[0][2]-pose[1][2]<10,pose
                assert 16<pose[0][3]-pose[1][3]<19 and pose[0][4]==pose[1][4]==1,pose
                # Actual render under a steep downward cursor aim.
                x,y=page.evaluate("[(me.x-camX)*scale+45,(me.y+bodyPose(me).sh-camY)*scale+72]")
                page.mouse.move(x,y)
                page.wait_for_function("Math.sin(me.angle)>.55")
                page.mouse.click(x,y)
                page.wait_for_function("legs.some(f=>f.fire&&f.ground)")
                for hero,name in ((14,"orbit"),(17,"aurora")):
                    start(page,url,hero)
                    if out:
                        page.goto(url)
                        page.locator("#btEnter").click()
                        page.locator(f"[data-hero='{hero}']").click()
                        page.locator("#liveHeroPortrait").screenshot(path=out/f"{name}-selection-b291.png")
                        start(page,url,hero)
                    prepare(page,name,dist=148);flat(page)
                    save_capture(page,out,f"{name}-full-b291",132,148,119,4)
                    save_capture(page,out,f"{name}-legs-b291",60,38,32,7)
            assert not errors,errors
            page.close()
    if not out:
        return
    names=[("trigon",build) for build,_ in options]
    sheets(out,names,"trigon-three-builds")
    sheets(out,names[-1:]+[("orbit","b291"),("aurora","b291")],"trigon-reference-heroes")
    for group,name in enumerate(("stationary","air-turn")):
        frames=[]
        for images in zip(*(sequences[build][group] for build,_ in options)):
            w,h=images[0].size
            board=Image.new("RGB",(w*len(images),h+24),"#14232f")
            draw=ImageDraw.Draw(board)
            for i,(im,(build,_)) in enumerate(zip(images,options)):
                board.paste(im,(i*w,24));draw.text((i*w+8,5),build.upper(),fill="white")
            frames.append(board)
        frames[0].save(out/f"trigon-{name}-three-builds.gif",save_all=True,append_images=frames[1:],duration=45,loop=0)


def fulcrum(page,url,out):
    start(page,url,43)
    prepare(page,"fulcrum",dist=132);flat(page)
    opening=page.evaluate("me.ammo")
    page.mouse.click(*target_mouse(page))
    cue(page,"b291RevolverHit")
    assert page.evaluate("qa.cues.find(f=>f.style==='b291RevolverShot').art.index") == 0
    ready(page)
    page.keyboard.press("ShiftLeft")
    cue(page,"b291Cylinder")
    assert page.evaluate("me.ammo")==opening-2
    assert page.evaluate("b291RoundIndex(me)===2 && !b56Ready(me,0) && !tenthCharge(me)")
    page.wait_for_function("me.shot<=0")
    page.mouse.click(*target_mouse(page))
    page.wait_for_function("qa.cues.some(f=>f.style==='b291RevolverHit'&&f.art.index===2)&&actors[1].slow>0")
    save_capture(page,out,"fulcrum-brake-round")
    ready(page)
    page.keyboard.press("KeyE")
    cue(page,"b291DuelStep")
    page.wait_for_function("me.vx<-180")
    ready(page)
    page.keyboard.press("Space")
    cue(page,"b264Ammo")
    prepare(page,"fulcrum",dist=155);flat(page)
    page.keyboard.press("ShiftLeft")
    cue(page,"b291Cylinder")
    ready(page)
    page.evaluate("walls=[{id:2,x:me.x+65,y:655,w:18,h:95,hp:95,max:95,dead:0}]")
    page.mouse.click(*target_mouse(page))
    page.wait_for_function("walls[0].hp<55 && actors[1].hp===2000")
    prepare(page,"fulcrum",dist=188,transcend=True);flat(page)
    page.keyboard.press("KeyQ")
    cue(page,"b291CounterReady")
    assert page.evaluate("b291Duel(me).until-elapsed>1.3")
    screenshot(page,out,"fulcrum-duel-ready")
    ammo=page.evaluate("me.ammo")
    page.evaluate("fire(actors[1],Math.PI,30,1400,.65,'#fff')")
    cue(page,"b291CounterHit")
    assert page.evaluate("me.ammo")==ammo-1
    page.wait_for_function("actors[1].hp<2000")
    assert page.evaluate("!b291Duel(me)")
    prepare(page,"fulcrum",dist=170);flat(page)
    page.keyboard.press("KeyQ")
    cue(page,"b291CounterReady")
    ammo=page.evaluate("me.ammo")
    hp=page.evaluate("me.hp")
    page.evaluate("actors.splice(2,1);actors[1].x=actors[1].px=me.x-155;fire(actors[1],0,35,1400,.55,'#fff')")
    page.wait_for_function("hp=>me.hp<hp",arg=hp)
    assert page.evaluate("me.ammo")==ammo
    assert page.evaluate("!qa.cues.some(f=>f.style==='b291CounterHit')")
    prepare(page,"fulcrum",dist=180);flat(page)
    page.evaluate("me.mutations=[2,2];me.ammo=2")
    page.keyboard.press("ShiftLeft")
    cue(page,"b291Cylinder")
    page.wait_for_function("me.reload<=0 && me.ammo===b111Ammo(me)")
    ready(page)
    page.keyboard.press("KeyE")
    page.wait_for_function("me.vx>180")
    prepare(page,"fulcrum",dist=175);flat(page)
    page.evaluate("fire(actors[1],Math.PI,20,800,.65,'#fff')")
    assert page.evaluate("b291FulcrumBot(me,actors[1],175)")
    cue(page,"b291CounterHit")
    # B312f intended delta (owner option 1): S works from 1 round and spends that round; 0 rounds and reload refuse.
    prepare(page,"fulcrum",dist=180);flat(page)
    page.evaluate("me.ammo=1;qa.cues.length=0")
    page.keyboard.press("ShiftLeft")
    cue(page,"b291Cylinder")
    assert page.evaluate("me.ammo")==0
    prepare(page,"fulcrum",dist=180);flat(page)
    page.evaluate("me.ammo=0;qa.cues.length=0")
    assert page.evaluate("b291SkillReason(me,0)")=="탄약 필요"
    page.keyboard.press("ShiftLeft")
    page.wait_for_timeout(250)
    assert page.evaluate("me.ammo===0 && me.cool[0]<=0 && !qa.cues.some(f=>f.style==='b291Cylinder')")
    prepare(page,"fulcrum",dist=180);flat(page)
    page.evaluate("me.ammo=3;reload(me);qa.cues.length=0")
    assert page.evaluate("b291SkillReason(me,0)")=="장전 중"
    page.keyboard.press("ShiftLeft")
    page.wait_for_timeout(250)
    assert page.evaluate("me.cool[0]<=0 && !qa.cues.some(f=>f.style==='b291Cylinder')")
    # Bot S use is unchanged: the bot still needs more than one round before it skips to the brake round.
    prepare(page,"fulcrum",dist=175);flat(page)
    assert page.evaluate("me.ammo=1;me.cool[0]=0;me.cool[1]=9;me.ult=0;b291FulcrumBot(me,actors[1],175);me.cool[0]<=0")
    print("Fulcrum cylinder, wall damage, slow, reload, two movements, duel guard/flank and bot",flush=True)


def meridian(page,url,out):
    start(page,url,30)
    prepare(page,"meridian",dist=120)
    page.evaluate("platforms=[{x:0,y:750,w:W},{x:370,y:585,w:410},{x:370,y:420,w:410}]")
    page.mouse.move(*elevated_point(page,1))
    page.keyboard.press("ShiftLeft")
    cue(page,"b291CoilVault")
    page.wait_for_function("me.ground&&me.y===585")
    save_capture(page,out,"meridian-upper")
    ready(page)
    page.evaluate("me.cool[0]=0;me.angle=.75; skill(me,0)")
    page.wait_for_function("me.ground&&me.y===750")
    prepare(page,"meridian",dist=138);flat(page)
    page.evaluate("me.qaCastPoint={x:actors[1].x,y:actors[1].y-28}")
    page.keyboard.press("KeyE")
    page.wait_for_function("heroFields.some(f=>f.type==='b291Deck'&&f.r===100)")
    screenshot(page,out,"meridian-deck-warning")
    cue(page,"b291DeckImpact")
    assert page.evaluate("actors[1].hp<2000&&!shots.length&&!tenthCharge(me)")
    prepare(page,"meridian",dist=133,transcend=True)
    page.evaluate("""() => {
       platforms=[{x:0,y:750,w:W},{x:550,y:585,w:340},{x:550,y:420,w:340},{x:550,y:255,w:340}];
       me.qaCastPoint={x:600,y:722};
    }""")
    page.keyboard.press("KeyQ")
    page.wait_for_function("heroFields.filter(f=>f.type==='b291Deck').length===4")
    screenshot(page,out,"meridian-stacked-warning")
    page.wait_for_function("qa.cues.filter(f=>f.style==='b291DeckImpact').length===4")
    assert page.evaluate("""() => {
      const f=qa.cues.filter(f=>f.style==='b291DeckImpact');
      return f.map(z=>z.y).join() === '722,557,392,227'&&me.b94UltStats.hitCasts===1;
    }""")
    prepare(page,"meridian",dist=110);flat(page)
    page.evaluate("me.ult=0;me.mutations[1]=2")
    assert page.evaluate("b291MeridianBot(me,actors[1],110)")
    cue(page,"b291DeckImpact")
    assert page.evaluate("qa.cues.find(f=>f.style==='b291DeckImpact').r===82")
    print("Meridian actual deck up/down, bounded field, four-tier Q, stats and bot aiming",flush=True)


def switchback_hud(page,url,_):
    start(page,url,39)
    prepare(page,"switchback",charge=3)
    assert page.evaluate("tenthCharge(me)===3 && !currentStatus(me).some(s=>s.includes('전술 충전'))")
    assert page.evaluate("currentStatus(me).some(s=>s.includes('정밀'))")
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("me.b46Burst && currentStatus(me).some(s=>s.includes('기동 제압'))")
    print("Switchback HUD hides retired charge even when shared charge is populated",flush=True)


def parallax(page,url,out):
    start(page,url,51)
    prepare(page,"parallax",dist=198);flat(page)
    screenshot(page,out,"parallax-entry")
    target_mouse(page)
    page.keyboard.press("ShiftLeft")
    cue(page,"b291LensLaunch")
    page.wait_for_function("b56Ready(me,0)")
    ammo=page.evaluate("me.ammo")
    page.keyboard.press("ShiftLeft")
    cue(page,"b73Rail")
    assert page.evaluate("me.ammo")==ammo-1
    prepare(page,"parallax",dist=630);flat(page)
    target_mouse(page)
    page.keyboard.press("KeyE")
    page.wait_for_function("qa.cues.some(f=>f.style==='b291LensHit'&&f.art.range)")
    save_capture(page,out,"parallax-distance")
    ready(page)
    page.evaluate("me.transcend=true")
    page.keyboard.press("KeyQ")
    page.wait_for_function("qa.cues.some(f=>f.style==='b291LensLaunch'&&f.art.ult)")
    assert page.evaluate("actors[1].hp<2000")
    print("Parallax lens, hit-gated recast, flight-distance bonus and ultimate",flush=True)


def morrow(page,url,out):
    start(page,url,52)
    prepare(page,"morrow",dist=102,transcend=True,charge=3);flat(page)
    page.evaluate("""() => {
      const b=actors[2];b.x=b.px=me.x+65;b.hp=25;
      b66s2Apply(actors[1],b,'root',2);
      me.qaCastPoint={x:b.x,y:b.y-28};
    }""")
    page.keyboard.press("ShiftLeft")
    cue(page,"b307MorrowTag")  # B307: S1 is a travelling rescue flare that tags the patient.
    assert page.evaluate("actors[2].hp>25&&b307MorrowTagged(me)?.target===actors[2]")
    page.wait_for_function("b56Ready(me,0)")
    page.keyboard.press("ShiftLeft")
    cue(page,"b73Morrow")
    assert page.evaluate("b66s2Left(actors[2],'root')===0 && actors[2].wardT>0")
    ready(page)
    page.evaluate("actors[2].hp=20")
    page.keyboard.press("KeyQ")
    cue(page,"b307MorrowSave")  # B307: Q follow-up rescue uses Morrow's rescue cue.
    save_capture(page,out,"morrow-rescue")
    assert page.evaluate("actors[2].hp>20&&actors[2].wardT>0")
    ready(page)
    page.evaluate("me.mutations[1]=2")
    page.keyboard.press("KeyE")
    page.wait_for_function("me.castKind===1&&me.castTime>0")
    print("Morrow triage, ailment cleanse, protection and delayed rescue",flush=True)


def cairn(page,url,out):
    start(page,url,53)
    prepare(page,"cairn",dist=110,transcend=True,charge=3);flat(page)
    page.mouse.click(*target_mouse(page))
    page.wait_for_function("actors[1].hp<2000")
    ready(page)
    page.evaluate("me.qaCastPoint={x:me.x+100,y:me.y-28}")
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("me.stake?.until>elapsed")
    screenshot(page,out,"cairn-stake")
    ready(page)
    page.keyboard.press("KeyE")
    page.wait_for_function("me.castKind===1&&me.castTime>0")
    ready(page)
    page.keyboard.press("KeyQ")
    page.wait_for_function("!me.stake && heroFields.filter(f=>f.type==='b66h2Seismic').length===3")
    # B309 stage 3: Cairn Q impact art is the strata-fissure crack front (same inner 75 / stage data).
    page.wait_for_function("qa.cues.some(f=>(f.style==='b291StakeQuake'||f.style==='b309CairnQuake')&&f.art.inner===75)")
    save_capture(page,out,"cairn-outer-quake")
    print("Cairn basic strike, physical stake site, E, Q consumption and outer ring",flush=True)


def arclight(page,url,out):
    start(page,url,15)
    samples=[]
    for hold in (80,790):
        prepare(page,"arclight",dist=430);flat(page)
        page.evaluate("""() => {
          qa.launches=[];const before=b437qaRemember;
          if(!window.b291ShotWatch){b437qaRemember=function(a,s,...rest){
            if(a===me)qa.launches.push({range:Math.hypot(s.vx,s.vy)*s.life,x:s.x,y:s.y});return before.call(this,a,s,...rest);
          };window.b291ShotWatch=true;}
        }""")
        point=target_mouse(page)
        page.mouse.move(*point)
        page.mouse.down()
        page.wait_for_function("me.b207DrawAt!=null")
        page.wait_for_timeout(hold)
        if hold==790:
            screenshot(page,out,"arclight-bow-drawn")
        page.mouse.up()
        page.wait_for_function("qa.launches.length===1")
        samples.append(page.evaluate("qa.launches[0].range"))
        assert page.evaluate("me.ammo===b111Ammo(me)-1")
    assert samples[1]>samples[0]*1.6,samples
    ready(page)
    for key,k in (("ShiftLeft",0),("KeyE",1),("KeyQ",2)):
        page.wait_for_function("me.actionLock<=0")
        tgt=target_mouse(page)
        page.keyboard.press(key)
        page.wait_for_function("k=>me.castKind===k&&me.castTime>0",arg=k)
    print(f"Arclight hand draw, ammo and two flight envelopes {samples}",flush=True)


def talon(page,url,out):
    start(page,url,16)
    prepare(page,"talon",dist=63);flat(page)
    page.evaluate("""() => {
      const draw=b278TalonRange; qa.talon=[];
      b278TalonRange=function(f){if(f.owner===me.id&&!qa.talon.some(z=>z.step===f.step)){
       qa.talon.push({step:f.step,life:f.max,len:Math.hypot(f.x2-f.x,f.y2-f.y)});
      }return draw(f);};
    }""")
    page.mouse.click(*target_mouse(page))
    page.wait_for_function("qa.talon.some(f=>f.step===1)")
    save_capture(page,out,"talon-first")
    page.wait_for_function("qa.talon.some(f=>f.step===2)")
    save_capture(page,out,"talon-second")
    assert page.evaluate("actors[1].hp<2000 && shots.length===0 && qa.talon.every(f=>f.life<.16)")
    ready(page)
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("lanceTrail(me)?.points.length>=2")
    page.wait_for_function("lanceTrail(me) && !lanceTrail(me).active")
    ready(page)
    page.keyboard.press("KeyE")
    page.wait_for_function("me.castKind===1&&me.castTime>0")
    ready(page)
    page.keyboard.press("KeyQ")
    page.wait_for_function("lanceTrail(me)?.ult")
    print("Talon two actual contact phases, no projectile, short cue, dash, echo and ult",flush=True)


def aurora_review(page,url,out):
    start(page,url,17)
    aurora(page)
    screenshot(page,out,"aurora-transcend")
    print("Aurora deployed prism, width-40 healing beam and ward, four real field pulses",flush=True)


def regular_motion(page,url,out):
    heroes=(51,52,53,15,16,17)
    for hero in heroes:
        name=HELD[hero]
        start(page,url,hero)
        prepare(page,name,dist=125);flat(page)
        page.keyboard.down("KeyD")
        try:
            page.wait_for_function("me.vx>75")
            aim(page,-1,145)
            page.keyboard.press("KeyW")
            page.wait_for_function("!me.ground&&me.vy<-160")
        finally:
            page.keyboard.up("KeyD")
        page.wait_for_function("me.ground")
        result=page.evaluate(RENDER_POSES,{"prepare":PREPARE,"hero":hero,"columnCount":8})
        if out:
            (out/f"{name}-pose-matrix.png").write_bytes(b64decode(result["data"]))
        assert all(row[1]<28 for row in result["limbs"]),name
    print("Six subjects' live walk/back-aim/jump and actual render matrices",flush=True)


def mobile(browser,url,out):
    for label,width,height in (("cover",360,840),("inner",656,728)):
        context=browser.new_context(viewport={"width":width,"height":height},device_scale_factor=3,
                                    is_mobile=True,has_touch=True)
        p=context.new_page()
        p.set_default_timeout(8500)
        errors=[]
        p.on("pageerror",lambda e:errors.append(str(e)))
        for hero,name in {**HELD,41:"trigon",45:"ballast"}.items():
            start(p,url,hero)
            p.evaluate(PREPARE,{"id":name,"dist":112,"charge":3})
            p.evaluate("platforms=[{x:0,y:750,w:W}]")
            assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
            p.locator("#touchSkill1").tap()
            p.wait_for_function("qa.poses.some(f=>f.cast===0)")
            ready(p)
            p.evaluate("reduceMotion=true;qa.poses.length=0")
            p.locator("#touchSkill2").tap()
            p.wait_for_function("visualDensity===2&&qa.poses.some(f=>f.cast===1)")
            screenshot(p,out,f"fold7-{label}-{name}-low")
        assert not errors,errors
        context.close()
        print(f"Fold7 {label}, all eleven, normal/low and touch SHIFT/E",flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--b289",type=Path)
    parser.add_argument("--b290",type=Path)
    parser.add_argument("--screenshots",type=Path)
    parser.add_argument("--mode",choices=("trigon","focus","regular","mobile"))
    args=parser.parse_args()
    out=args.screenshots
    if out:
        out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path="/usr/bin/chromium")
        if args.mode in (None,"trigon"):
            compare_trigon(browser,[("b289",args.b289),("b290",args.b290),("b291",ROOT)],out)
        if args.mode in (None,"focus"):
            with serve(ROOT) as url:
                p=browser.new_page(viewport={"width":1280,"height":800})
                p.set_default_timeout(8500)
                errors=[]
                p.on("pageerror",lambda error:errors.append(str(error)))
                for test in (switchback_hud,fulcrum,meridian):
                    test(p,url,out)
                assert not errors,errors
                p.close()
        if args.mode in (None,"regular","mobile"):
            with serve(ROOT) as url:
                if args.mode in (None,"regular"):
                    p=browser.new_page(viewport={"width":1280,"height":800})
                    p.set_default_timeout(8500)
                    errors=[]
                    p.on("pageerror",lambda error:errors.append(str(error)))
                    for test in (parallax,morrow,cairn,arclight,talon,aurora_review):
                        test(p,url,out)
                    regular_motion(p,url,out)
                    assert not errors,errors
                    p.close()
                if args.mode in (None,"mobile"):
                    mobile(browser,url,out)
        browser.close()


if __name__=="__main__":
    main()

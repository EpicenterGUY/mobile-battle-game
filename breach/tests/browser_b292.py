"""B292 training combat, torso/weapon checks and matched B291 captures."""
import argparse
from base64 import b64decode
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from browser_b286 import cue, ready, target_mouse
from browser_b288 import animation
from browser_b290 import start
from browser_b291 import flat
from browser_quality import RENDER_POSES, serve
from browser_regression import PREPARE, ROOT, aim, prepare, screenshot

HEROES={54:"banneret",55:"intercept",56:"escrow",18:"reaper",19:"vector",20:"nexus"}


def begin(page,url,h,**options):
    start(page,url,h)
    prepare(page,HEROES[h],**options)
    flat(page)


def banneret(page,url,out):
    begin(page,url,54,dist=108,transcend=True)
    aim(page,1,110)
    page.keyboard.press("ShiftLeft")
    cue(page,"b292BannerPlant")
    page.wait_for_function("!!b66nShield(me)")
    initial=page.evaluate("b66nShield(me).x")
    ready(page)
    page.keyboard.down("KeyA")
    try:
        page.wait_for_function("me.x<445")
    finally:
        page.keyboard.up("KeyA")
    assert page.evaluate("x=>b66nShield(me).x===x",initial)
    page.evaluate("actors[1].angle=Math.PI;fire(actors[1],Math.PI,30,950,.55,'#fff')")
    cue(page,"b292BannerBlock")
    assert page.evaluate("b66nShield(me).hp<100&&me.nPressure>0")
    screenshot(page,out,"banneret-anchored",world=True)
    page.evaluate("actors[1].x=actors[1].px=715")
    aim(page,1,125)
    page.keyboard.press("KeyE")
    cue(page,"b292BannerFold")
    state=page.evaluate("({shield:!!b66nShield(me),vx:me.vx,dash:me.dash,face:me.face})")
    assert not state["shield"] and state["face"]==1,state
    ready(page)
    page.keyboard.press("KeyQ")
    page.wait_for_function("heroFields.filter(f=>f.type==='nBannerFault').length===4")
    cue(page,"b292BannerFault")
    screenshot(page,out,"banneret-advance",world=True)
    prepare(page,"banneret",dist=88);flat(page)
    page.mouse.click(*target_mouse(page))
    cue(page,"b292BannerHammer")
    assert page.evaluate("actors[1].hp<2000&&!shots.some(s=>s.a===me)")
    prepare(page,"banneret",dist=125);flat(page)
    page.evaluate("me.mutations[0]=2")
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("b292HandShield(me)")
    assert page.evaluate("b292ShieldEdge(me,me.nShield).x===me.x+me.face*38")
    print("Banneret actual hammer, fixed block, fold ram, mobile variant and four ground waves",flush=True)


def intercept(page,url,out):
    begin(page,url,55,dist=265,transcend=True)
    page.keyboard.press("KeyQ")
    page.wait_for_function("me.nIntercept?.width===74")
    assert page.evaluate("!shots.length")
    source=page.evaluate("me.nIntercept.x")
    ready(page)
    page.keyboard.down("KeyA")
    try:
        page.wait_for_function("me.x<430")
    finally:
        page.keyboard.up("KeyA")
    assert page.evaluate("x=>me.nIntercept.x===x",source)
    page.evaluate("actors[1].angle=Math.PI;fire(actors[1],Math.PI,30,950,.55,'#fff')")
    cue(page,"b292ScreenCatch")
    assert page.evaluate("me.nIntercept.blocked===1&&b292InterceptArmed(me)&&actors[1].hp===2000")
    screenshot(page,out,"intercept-fixed",world=True)
    target_mouse(page)
    page.keyboard.press("KeyE")
    cue(page,"b292ScreenReply")
    page.wait_for_function("actors[1].hp<2000")
    assert page.evaluate("!b292InterceptArmed(me)")
    prepare(page,"intercept",dist=215);flat(page)
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("me.nIntercept?.reach===170")
    bypass=page.evaluate("""() => {
      const s={x:me.x+190,y:me.y-28,vx:-100,vy:0},p=b292Screen(me,me.nIntercept);
      const result=(source,x,y)=>b292ScreenHit(source,x,y,p,me.nIntercept);
      return result({...s,pierce:1},me.x,me.y-28)===Infinity&&
             result({...s,y:me.y-96},me.x,me.y-96)===Infinity&&
             result({...s,vx:100},me.x,me.y-28)===Infinity;
    }""")
    assert bypass
    cue(page,"b292ScreenMiss")
    prepare(page,"intercept",dist=210);flat(page)
    page.evaluate("actors[1].angle=Math.PI;fire(actors[1],Math.PI,20,800,.6,'#fff'); me.ult=0")
    assert page.evaluate("b66nBot(me,actors[1],210)")
    cue(page,"b292ScreenCatch")
    print("Intercept fixed Q without attack, real cancellation/reply, bypass and timed AI",flush=True)


def escrow(page,url,out):
    begin(page,url,56,transcend=True)
    page.evaluate("""me.qaCastPoint={x:actors[2].x,y:722};actors[2].hp=maxHP(actors[2])*.50""")
    assert page.evaluate("skill(me,0)")
    page.wait_for_function("b126ContractOwned(me,actors[2].nContract)")
    page.evaluate("hit(actors[1],actors[2],62)")
    assert page.evaluate("b66nDebtTotal(actors[2])>8")
    screenshot(page,out,"escrow-contract",world=True)
    ready(page)
    page.evaluate("me.mutations[1]=2")
    assert page.evaluate("skill(me,1)")
    cue(page,"b292DebtHeal")
    assert page.evaluate("b66nDebtTotal(actors[2])>8")
    ready(page)
    page.evaluate("""me.cool[1]=0;me.mutations[1]=0;
      const b=make(1,0,410); b.y=750;b.ground=true;b.dummy=true;b.protect=0;actors.push(b);
      b66nContract(me,b,40,.3,4);hit(actors[1],b,42);""")
    assert page.evaluate("skill(me,2)")
    page.wait_for_function("qa.cues.filter(f=>f.style==='b292DebtClear').length===2")
    assert page.evaluate("actors.slice(2).every(b=>b66nDebtTotal(b)===0&&b.nContract)")
    screenshot(page,out,"escrow-ledger",world=True)
    page.evaluate("hit(actors[1],actors[2],24);actors[2].nContract.until=elapsed+.12")
    cue(page,"b292DebtDue")
    assert page.evaluate("!actors[2].nContract")
    prepare(page,"escrow",dist=110);flat(page)
    page.evaluate("actors.pop()")
    assert page.evaluate("skill(me,0)")
    page.wait_for_function("me.nContract?.owner===me")
    page.evaluate("hit(actors[1],me,48)")
    ready(page)
    assert page.evaluate("skill(me,1)")
    cue(page,"b292DebtClear")
    assert page.evaluate("b66nDebtTotal(me)===0")
    prepare(page,"escrow",dist=95);flat(page)
    assert page.evaluate("""() => {
      const foe=actors[1],patient=actors[2],point={x:patient.x,y:722};
      b66nContract(me,patient);hit(foe,patient,38);
      const debt=b66nDebtTotal(patient);
      walls=[{x:patient.x+30,y:663,w:12,h:87,hp:100,max:100}];
      const blocked=!b66nPatient(me,point,135,true);
      patient.x=patient.px=me.x-250;
      const outOfRange=!b66nPatient(me,{x:me.x+120,y:722},135,true);
      walls=[];
      defeatActor(me,foe);hit(foe,patient,17);
      const noNewDebt=Math.abs(b66nDebtTotal(patient)-debt)<.001;
      defeatActor(patient,foe);
      return debt>0&&blocked&&outOfRange&&noNewDebt&&!patient.nContract;
    }""")
    print("Escrow alternate heals, group ledger, expiry, solo, cover, distance and loss of either actor",flush=True)


def reaper(page,url,out):
    begin(page,url,18,dist=117,transcend=True)
    page.mouse.click(*target_mouse(page))
    cue(page,"b213ReapTip")
    assert page.evaluate("souls(me)>0&&actors[1].hp<2000&&!shots.length")
    screenshot(page,out,"reaper-tip",world=True)
    ready(page)
    page.keyboard.press("KeyE")
    cue(page,"b213ReapReturn")
    assert page.evaluate("souls(me)===0")
    ready(page)
    page.keyboard.press("KeyQ")
    cue(page,"b66Harvest3")
    screenshot(page,out,"reaper-harvest",world=True)
    prepare(page,"reaper",dist=66);flat(page)
    page.mouse.click(*target_mouse(page))
    cue(page,"b213ReapInner")
    assert page.evaluate("souls(me)===0&&actors[1].hp<2000")
    print("Reaper close and blade-tip contact, soul spend and transcend retained",flush=True)


def vector(page,url,out):
    begin(page,url,19,dist=146,transcend=True)
    page.keyboard.press("ShiftLeft")
    cue(page,"b292VectorReady")
    assert page.evaluate("me.b292Pair.rounds===2&&!shots.length")
    ready(page)
    page.mouse.move(*target_mouse(page))
    page.evaluate("""() => {
      const original=fire, player=me, link=player.b292Pair;
      window.vectorReceipts=[];
      window.stopVectorReceipts=()=>{fire=original;};
      fire=function(...args){
       const result=original.apply(this,args);
       const shot=shots.at(-1);
       if(shot?.a===player&&shot.b292Pair===link&&!window.vectorReceipts.some(t=>t.h===shot.vectorHand))
        window.vectorReceipts.push({h:shot.vectorHand,x:shot.launchX,y:shot.launchY});
       return result;
      };
    }""")
    page.mouse.down()
    try:
        page.wait_for_function("vectorReceipts.length>=2 || elapsed>=me.b292Pair.until")
        observed=page.evaluate("vectorReceipts")
    finally:
        page.mouse.up()
        page.evaluate("stopVectorReceipts()")
    assert [p["h"] for p in observed]==[0,1] and abs(observed[0]["y"]-observed[1]["y"])>.25,observed
    cue(page,"b292VectorPair")
    assert page.evaluate("me.b292Pair.done&&actors[1].slow>0")
    screenshot(page,out,"vector-pair",world=True)
    ready(page)
    page.keyboard.press("KeyE")
    page.wait_for_function("me.dash>0 && me.vx<0 && me.ammo>18")
    ready(page)
    page.evaluate("me.rhythm=2;me.rhythmUntil=elapsed+5")
    page.keyboard.press("KeyQ")
    page.wait_for_function("me.vectorOverUntil-elapsed>4.5")
    assert page.evaluate("me.ammo===b111Ammo(me)&&rhythm(me)===2")
    print("Vector same-target pair at both actual muzzles, retreat/refill and sustained Q",flush=True)


def nexus(page,url,out):
    begin(page,url,20,dist=160,transcend=True)
    page.evaluate("me.qaCastPoint={x:500,y:620}")
    assert page.evaluate("skill(me,0)")
    cue(page,"b66NexusDeploy")
    ready(page)
    page.evaluate("""walls=[{x:540,y:575,w:24,h:88,hp:100,max:100,dead:0}];
       me.x=me.px=645;me.y=me.py=574;me.qaCastPoint={x:620,y:540};actors[2].x=616;actors[2].y=574;actors[2].hp=50;
       platforms.push({x:580,y:574,w:160});""")
    assert page.evaluate("skill(me,1)")
    page.wait_for_function("droneOf(me)?.b292Route?.length>=2")
    screenshot(page,out,"nexus-route",world=True)
    cue(page,"b66NexusAidE")
    assert page.evaluate("const f=droneOf(me);!f.destination&&f.medical&&f.x>564&&f.y<575&&actors[2].hp>50")
    screenshot(page,out,"nexus-arrival",world=True)
    ready(page)
    page.keyboard.press("KeyQ")
    cue(page,"b66NexusAidQ")
    assert page.evaluate("heroFields.some(f=>f.type==='nexusAfter')")
    assert page.evaluate("""() => {
      walls=[{x:540,y:AIR_TOP,w:24,h:750-AIR_TOP,hp:100,max:100}];
      return b292DroneRoute({x:500,y:610},{x:620,y:540})===null;
    }""")
    print("Nexus real cross-layer waypoint flight, medical arrival and transcend, sealed path rejection",flush=True)


def map_regression(page,url,out):
    start(page,url,30)
    prepare(page,"meridian",dist=140,transcend=True)
    page.evaluate("""arena='yard';mapInit();me.x=me.px=890;me.qaCastPoint={x:1000,y:722};
       actors[1].x=actors[1].px=1000;""")
    assert page.evaluate("skill(me,2)")
    assert page.evaluate("""() => {
      const decks=heroFields.filter(f=>f.type==='b291Deck');
      return decks.length===4&&decks.every(f=>siteClear(f.x,f.y+28));
    }""")
    screenshot(page,out,"meridian-yard-decks",world=True)
    page.wait_for_function("qa.cues.filter(f=>f.style==='b291DeckImpact').length===4")
    assert page.evaluate("""() => {
      me.qaCastPoint={x:me.x,y:100};me.y=240;
      const unsupported=b291MeridianSites({x:36,y:100},Infinity,210).length===0;
      arena='foundry';mapInit();me.y=me.py=750;me.x=me.px=827;me.qaCastPoint={x:905,y:722};
      walls.push({x:860,y:640,w:20,h:110,hp:100,max:100,dead:0});
      const p=b291MeridianTarget(me,1);
      return unsupported&&(!p||p.x<860);
    }""")
    print("Meridian Transit Yard four actual floors, unsupported location and Foundry cover",flush=True)


def movement(page,url,out):
    for h,name in HEROES.items():
        begin(page,url,h,dist=130)
        page.keyboard.down("KeyD")
        try:
            page.wait_for_function("me.vx>75")
            aim(page,-1,130)
            page.keyboard.press("KeyW")
            page.wait_for_function("!me.ground && me.vy<-160")
        finally:
            page.keyboard.up("KeyD")
        page.wait_for_function("me.ground")
        data=page.evaluate(RENDER_POSES,{"prepare":PREPARE,"hero":h,"columnCount":8})
        assert all(row[1]<28 for row in data["limbs"]),name
        if out:
            (out/f"{name}-pose.png").write_bytes(b64decode(data["data"]))
    print("Six rendered pose matrices, live run/back-aim/jump/land",flush=True)


def mobile(browser,url,out):
    for label,w,h in (("cover",360,840),("inner",656,728)):
        ctx=browser.new_context(viewport={"width":w,"height":h},is_mobile=True,has_touch=True,device_scale_factor=3)
        page=ctx.new_page()
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.set_default_timeout(8500)
        for hero,name in HEROES.items():
            start(page,url,hero)
            page.evaluate(PREPARE,{"id":name,"dist":114})
            flat(page)
            page.locator("#touchSkill1").tap()
            page.wait_for_function("qa.poses.some(p=>p.cast===0)")
            screenshot(page,out,f"{name}-{label}-normal")
            if hero==19:page.evaluate("me.b292Pair=null")
            ready(page)
            page.evaluate("reduceMotion=true;qa.poses.length=0")
            page.locator("#touchSkill2").tap()
            page.wait_for_function("visualDensity===2&&qa.poses.some(p=>p.cast===1)")
            screenshot(page,out,f"{name}-{label}-low")
        assert not errors,errors
        ctx.close()
        print(f"Fold7 {label}: six, normal/low and touch SHIFT/E",flush=True)


def matched(browser,roots,out):
    for label,root in roots:
        with serve(root) as url:
            page=browser.new_page(viewport={"width":1280,"height":800})
            for h,name in HEROES.items():
                page.goto(url)
                page.locator("#btEnter").click()
                page.locator(f"[data-hero='{h}']").click()
                page.locator("#liveHeroPortrait").screenshot(path=out/f"{name}-selection-{label}.png")
                start(page,url,h)
                prepare(page,name,dist=118,transcend=True);flat(page)
                if h==56:
                    page.evaluate("me.qaCastPoint={x:actors[2].x,y:722}; skill(me,0); hit(actors[1],actors[2],55)")
                else:
                    page.keyboard.press("ShiftLeft")
                page.wait_for_function("me.castKind===0")
                screenshot(page,out,f"{name}-shift-{label}",world=True)
                ready(page)
                if h==56:page.evaluate("skill(me,2)")
                else:page.keyboard.press("KeyQ")
                page.wait_for_function("me.castKind===2")
                screenshot(page,out,f"{name}-q-{label}",world=True)
                if h==19:
                    ready(page)
                    anchor=page.evaluate("[(me.x-camX)*scale,(me.y-camY)*scale]")
                    page.mouse.move(*target_mouse(page))
                    page.mouse.down()
                    try:
                        animation(page,out,f"vector-alternating-{label}",anchor)
                    finally:
                        page.mouse.up()
            page.close()
    if out and len(roots)==2:
        board=Image.new("RGB",(1040,170*len(HEROES)),"#182633")
        draw=ImageDraw.Draw(board)
        for i, name in enumerate(HEROES.values()):
            for j, (label,_) in enumerate(roots):
                for k,key in enumerate(("shift","q")):
                    with Image.open(out/f"{name}-{key}-{label}.png") as im:
                        im.thumbnail((256,143))
                        x=(j*2+k)*260
                        draw.text((x+4,i*170+4),f"{name.title()} {label.upper()} {key.upper()}",fill="white")
                        board.paste(im,(x,i*170+23))
        board.save(out/"b291-b292-comparison.png")


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--reference",type=Path)
    parser.add_argument("--screenshots",type=Path)
    parser.add_argument("--mode",choices=("combat","movement","mobile","matched","prior"))
    parser.add_argument("--hero",choices=tuple(HEROES.values()))
    args=parser.parse_args()
    out=args.screenshots
    if out:out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path="/usr/bin/chromium")
        with serve(ROOT) as url:
            page=browser.new_page(viewport={"width":1280,"height":800})
            page.set_default_timeout(8500)
            errors=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            if args.mode in (None,"combat"):
                for case in (banneret,intercept,escrow,reaper,vector,nexus):
                    if not args.hero or args.hero==case.__name__:case(page,url,out)
            if args.mode in (None,"movement"):movement(page,url,out)
            if args.mode in (None,"prior"):map_regression(page,url,out)
            if args.mode in (None,"mobile"):mobile(browser,url,out)
            assert not errors,errors
            page.close()
        if args.mode in (None,"matched") and out:
            matched(browser,[("b291",args.reference),("b292",ROOT)] if args.reference else [("b292",ROOT)],out)
        browser.close()


if __name__=="__main__":
    main()

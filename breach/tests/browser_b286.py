"""Run B286 PC and touch combat, and sample one-handed motion from the real renderer."""

import argparse
from base64 import b64decode
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_quality import RENDER_POSES, evidence, live_cases, serve
from browser_regression import OBSERVE, PREPARE, ROOT, prepare, screenshot, select_hero

BATCH = {39:"switchback",40:"colossus",41:"trigon",3:"aegis",4:"volt",5:"polaris",17:"aurora"}
HANDS = [2,5,9,11,14,17,20,23,25,26,29,31,36,39,41,43,47]

# Capture arm lengths and socket error after all hero-specific and common pose corrections.
ARM_SWEEP = """({fixture,heroes})=>{
 const setup=eval(fixture), calls=b170BeginArms, saved=ctx;
 const canvas=document.createElement('canvas');canvas.width=320;canvas.height=250;
 ctx=canvas.getContext('2d');paused=true;
 let active=null, row;
 const rows=[];
 b170BeginArms=function(a,p,preview){
  const ar=armPresentation(p.b437r?.actor||a,p);
  if(a===active&&ar.b286Free){
   const rear=p.point(...p.def.rear),back=Math.hypot(ar.front.x-ar.ax,ar.front.y-ar.ay);
   if(!Number.isFinite(back)||back>21.201)throw Error('free arm overreach '+a.hero+' '+back);
   const distance=Math.hypot(rear.x-ar.rear.x,rear.y-ar.rear.y);
   if(!p.b75e&&a.hero!==2&&distance>.26)throw Error('weapon socket '+a.hero+' '+distance);
   row.count++;row.reach=Math.max(back,row.reach);
  }
  return calls.apply(this,arguments);
 };
 try{
  for(const hero of heroes){
   row={id:HERO[hero].id,count:0,reach:0};
   for(const action of ['ground','run','retreat','air','basic','cast'])for(const side of [-1,1]){
    setup({id:row.id,charge:3});
    const a=me;active=a;
    a.angle=side===1?-.8:Math.PI+.8;syncFacing(a);
    a.vx=action==='run'?side*210:action==='retreat'?-side*210:0;
    a.moveFace=Math.sign(a.vx)||side;a.walk=.9;
    a.ground=action!=='air';a.vy=a.ground?0:-360;
    if(action==='basic')basic(a);
    if(action==='cast')skill(a,1);
    for(let i=1;i<=8;i++){
     const phase=i/9;
     if(i===5){a.angle+=Math.PI;syncFacing(a);}
     if(a.castTime>0)a.castTime=a.castDur*(1-phase);
     if(a.attack>0)a.attack=a.attackDur*(1-phase);
     b437rUpdate(a,.033);
     ctx.save();ctx.translate(121-a.x,173-a.y);drawActor(a,1);ctx.restore();
    }
   }
   rows.push(row);
  }
 }finally{ctx=saved;b170BeginArms=calls;paused=false;}
 return rows;
}"""


def target_mouse(page):
    point = page.evaluate("""() => {
     const a=me, b=actors[1], x=a.x, y=a.y+bodyPose(a).sh;
     for(const fraction of [1,.80,.67,.54,.42,1.15]){
      const sx=(x+(b.x-x)*fraction-camX)*scale, sy=(y+(b.y-28-y)*fraction-camY)*scale;
      if(document.elementFromPoint(sx,sy)===cv)return [sx,sy];
     }
     return null;
    }""")
    assert point, "target ray is behind browser UI"
    page.mouse.move(*point)
    return point


def ready(page):
    page.wait_for_function("me.actionLock<=0 && me.dash<=0")


def cue(page, style):
    page.wait_for_function("k=>qa.cues.some(f=>f.style===k)",arg=style)


def switchback(page, directory):
    prepare(page, "switchback", dist=91)
    page.mouse.click(*target_mouse(page))
    cue(page,"b286Mark")
    assert page.evaluate("b286CrossMark(me)?.target===actors[1] && !b286CrossMark(me).burst")
    step_from = page.evaluate("me.x")
    ready(page)
    page.keyboard.press("ShiftLeft")
    cue(page,"b286Step")
    page.wait_for_function("me.b46Burst && me.dash<=0")
    assert page.evaluate("me.x") < step_from-35
    assert page.evaluate("!b56Ready(me,0) && !shots.some(s=>s.b260Kind==='switch')")
    page.wait_for_function("me.shot<=0")
    page.mouse.click(*target_mouse(page))
    page.wait_for_function("me.shot>0")
    page.wait_for_function("!shots.some(s=>s.a===me)")
    assert page.evaluate("!!b286CrossMark(me) && qa.cues.every(f=>f.style!=='b286Cross')")
    page.wait_for_function("me.shot<=0")
    page.evaluate("platforms=[{x:0,y:750,w:W}]")
    page.keyboard.down("KeyD")
    page.keyboard.press("KeyW")
    page.wait_for_function("""() => {
     const mark=b286CrossMark(me), foe=actors[1];
     const angle=Math.atan2(foe.y-28-(me.y+bodyPose(me).sh),foe.x-me.x);
     return mark && !me.ground && Math.abs(b437rDelta(angle,mark.angle))>.76;
    }""")
    page.keyboard.up("KeyD")
    page.mouse.click(*target_mouse(page))
    cue(page,"b286Cross")
    assert page.evaluate("!b286CrossMark(me) && me.auxSpeedT>0 && qa.cues.filter(f=>f.style==='b286Cross').length===1")
    screenshot(page,directory,"switchback-cross-after",world=True)
    prepare(page,"switchback",dist=110,transcend=True)
    page.evaluate("me.b46Burst=true")
    page.keyboard.press("KeyQ")
    cue(page,"b286Salvo")
    assert page.evaluate("me.b46Burst && qa.cues.find(f=>f.style==='b286Salvo').art.count===5")
    prepare(page,"switchback",dist=130)
    page.evaluate("me.mutations[0]=2")
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("actors[1].hp<2000")
    assert page.evaluate("!me.b46Burst && !me.dash && !b286CrossMark(me)")
    print("switchback: actual crossfire, collinear rejection, SHIFT alternative and five-shot Q",flush=True)


def colossus(page):
    prepare(page,"colossus",dist=95,charge=3,transcend=True)
    page.keyboard.press("KeyQ")
    cue(page,"b261Ult")
    page.wait_for_function("heroFields.some(f=>f.type==='qaColossusEcho')")
    page.evaluate("actors[1].x=actors[1].px=me.x+28; actors[1].vx=actors[1].vy=0; actors[1].y=actors[1].py=750")
    hp = page.evaluate("actors[1].hp")
    cue(page,"b261Echo")
    assert page.evaluate("actors[1].hp") == hp
    assert page.evaluate("qa.cues.find(f=>f.style==='b261Echo').art.inner===80")
    prepare(page,"colossus",dist=95,charge=3,mutation=True)
    page.keyboard.press("KeyE")
    cue(page,"b261Ward")
    assert page.evaluate("actors[2].wardT>0 && actors[1].hp===2000")


def trigon(page):
    prepare(page,"trigon",dist=120,charge=3)
    page.keyboard.press("ShiftLeft")
    cue(page,"b286PrismDeploy")
    ready(page)
    assert page.evaluate("b46Prisms(me).length===1")
    hp = page.evaluate("actors[1].hp")
    page.keyboard.press("KeyE")
    page.wait_for_function("fx.some(f=>f.b66PrismRadius===30)")
    assert page.evaluate("actors[1].hp") < hp
    ready(page)
    page.keyboard.press("KeyQ")
    cue(page,"b286PrismNode")
    assert page.evaluate("b46Prisms(me).length===0 && me.ult<100")


def second_pass(page, hero):
    prepare(page,BATCH[hero],dist=106)
    if hero==3:
        page.evaluate("me.mutations[0]=2")
        page.keyboard.press("ShiftLeft")
        cue(page,"b227GuardStart")
        page.evaluate("fire(actors[1],Math.PI,50,1350,.45,HERO[0].color)")
        page.wait_for_function("me.charge>0")
        ready(page)
        page.keyboard.press("KeyE")
        cue(page,"b184Counter")
        assert page.evaluate("me.charge===0")
    elif hero==4:
        page.evaluate("me.mutations[1]=2")
        page.keyboard.press("KeyE")
        page.wait_for_function("voltCells(me)===3")
        ready(page)
        page.keyboard.press("ShiftLeft")
        cue(page,"b228VoltSpend")
        page.wait_for_function("actors[1].hp<2000")
        assert page.evaluate("voltCells(me)===0")
    else:
        sign=page.evaluate("me.polarity")
        page.mouse.click(*target_mouse(page))
        page.wait_for_function("actors[1].hp<2000 && me.b122cVisualShot")
        ready(page)
        page.keyboard.press("ShiftLeft")
        page.wait_for_function("magNode(me)")
        ready(page)
        page.keyboard.press("KeyE")
        page.wait_for_function("(s)=>me.polarity===-s && !magNode(me)",arg=sign)


def aurora(page):
    prepare(page,"aurora",dist=140,transcend=True)
    page.evaluate("actors[2].x=actors[2].px=me.x+65; actors[2].hp=50")
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("auroraPrism(me)")
    ready(page)
    hp=page.evaluate("actors[2].hp")
    page.keyboard.press("KeyE")
    page.wait_for_function("fx.some(f=>f.b212PrismBeam==='ray' && f.b239Width===40)")
    assert page.evaluate("actors[2].hp")>hp
    assert page.evaluate("actors[2].wardT>0")
    ready(page)
    page.keyboard.press("KeyQ")
    page.wait_for_function("heroFields.filter(f=>f.owner===me&&f.type==='prismRay').length===4")


def motion_sheet(page, hero, label, directory):
    frame=page.evaluate(RENDER_POSES,{"hero":hero,"prepare":PREPARE,"columnCount":8})
    assert frame["limbs"] and all(row[1] < 25.1 for row in frame["limbs"]), (hero,frame["limbs"])
    if directory:
        (directory / f"{BATCH[hero]}-motion-{label}.png").write_bytes(b64decode(frame["data"]))


def capture_ult(page, hero, url, label, directory):
    if not directory:
        return
    page.goto(url)
    select_hero(page,hero)
    page.evaluate(OBSERVE)
    prepare(page,BATCH[hero],dist=135,transcend=True,charge=3)
    page.keyboard.press("KeyQ")
    page.wait_for_function("me.ult<100")
    if hero==41:
        page.wait_for_function("heroFields.some(f=>f.type==='qaTrigon')")
    elif hero==40:
        cue(page,"b261Ult")
    screenshot(page,directory,f"{BATCH[hero]}-effect-{label}",world=True)


def touch(browser, url, directory):
    for variant,width,height in (("cover",360,840),("inner",656,728)):
        context=browser.new_context(viewport={"width":width,"height":height},device_scale_factor=3,is_mobile=True,has_touch=True)
        page=context.new_page()
        page.goto(url)
        select_hero(page,39)
        page.evaluate(OBSERVE)
        page.evaluate(PREPARE,{"id":"switchback","dist":93,"charge":2})
        page.locator("#fire").tap()
        cue(page,"b286Mark")
        ready(page)
        page.locator("#touchSkill1").tap()
        cue(page,"b286Step")
        assert page.evaluate("me.b46Burst && document.documentElement.scrollWidth<=innerWidth")
        screenshot(page,directory,f"fold7-{variant}")
        context.close()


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
        if args.reference:
            runs.insert(0,(args.reference,"before"))
        for root,label in runs:
            with serve(root) as url:
                page=browser.new_page(viewport={"width":1280,"height":800})
                page.set_default_timeout(7500)
                errors=[]
                page.on("pageerror",lambda e:errors.append(str(e)))
                for hero in BATCH:
                    page.goto(url)
                    select_hero(page,hero)
                    page.evaluate(OBSERVE)
                    if label=="after":
                        if hero==39:
                            switchback(page,directory)
                        elif hero==40:
                            colossus(page)
                        elif hero==41:
                            trigon(page)
                        elif hero in (3,4,5):
                            second_pass(page,hero)
                        else:
                            aurora(page)
                    motion_sheet(page,hero,label,directory)
                    if hero in (39,40,41):
                        capture_ult(page,hero,url,label,directory)
                    print(f"{label} {BATCH[hero]} combat and render samples",flush=True)
                if label=="after":
                    rows=page.evaluate(ARM_SWEEP,{"fixture":PREPARE,"heroes":HANDS})
                    affected=[r["id"] for r in rows if r["count"]>0]
                    assert set(affected)>={"aurora","switchback","trigon","suture","cantor","nexus","vesper","relaya","orbit"},rows
                    print("Common path rendered:",", ".join(affected),flush=True)
                    for hero in (2,38):
                        page.goto(url)
                        select_hero(page,hero)
                        page.evaluate(OBSERVE)
                        live_cases(page,hero)
                        if hero==38:
                            evidence(page,hero,"after",None)
                    touch(browser,url,directory)
                assert not errors,errors
                page.close()
        browser.close()


if __name__=="__main__":
    main()

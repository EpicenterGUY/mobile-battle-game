"""B290 live pose, mounted jumping and combat captures. Use --reference for B289."""
import argparse
import json
from base64 import b64decode
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from browser_b286 import cue, ready, target_mouse, trigon
from browser_b288 import elevated_point
from browser_quality import RENDER_POSES, serve
from browser_regression import OBSERVE, PREPARE, ROOT, aim, prepare, screenshot

HEROES = {41: "trigon", 45: "ballast", 48: "vitalis", 49: "pendulum",
          50: "rivet", 12: "vantage", 13: "graven", 14: "orbit"}
POSE = """() => {
 window.legs=[];
 const original=b170BeginArms;
 b170BeginArms=function(a,rig,preview){
  if(a===me&&!preview){
   const measure=[0,1].map(i=>a.hero===45&&b266Mounted(a)?b266RideLeg(a,rig,i):b66d1gLegPose(a,rig,i));
   legs.push({measure,face:a.face,ground:a.ground,vx:a.vx,vy:a.vy,x:a.x,y:a.y,
     timeMs:performance.now(),land:a.landPose,cast:a.castKind,casting:a.castTime>0,fire:a.flash>0,angle:a.angle});
   if(legs.length>1000)legs.shift();
  }
  return original.apply(this,arguments);
 };
}"""
CAPTURE = """({width,height,vertical,zoom,manual})=>{
 if(manual){shake=0;render(1,0);}
 const x=(me.x-camX)*scale*dpr;
 const y=(me.y-camY)*scale*dpr;
 const c=document.createElement('canvas');c.width=width*zoom;c.height=height*zoom;
 const g=c.getContext('2d');g.imageSmoothingEnabled=false;
 g.drawImage(cv,Math.round(x-width*dpr/2),Math.round(y-vertical*dpr),
  width*dpr,height*dpr,0,0,c.width,c.height);
 return c.toDataURL().split(',')[1];
}"""

JUMPS = """({fixture,mounted})=>{
 const setup=eval(fixture), rows=[], originalMode=mode, originalArena=arena;
 const place=(x,y)=>{
  me.x=me.px=x;me.y=me.py=y;me.vx=me.vy=0;me.ground=true;me.drop=0;
 };
 const mount=()=>{
  if(!mounted)return null;
  const pet=b651Summon(me,'beast',{x:me.x,y:me.y-22},12);
  pet.surface=b269OwnerSurface(me);
  if(!b266CanMount(me,pet)||!b651Enter(me,'ballastBeast',12))throw Error('mount fixture');
  return pet;
 };
 const jump=(movement,pet)=>{
  const x=me.x,y=me.y;
  let peak=y,speed=0,t=0;
  for(let j=0;j<180;j++){
   physics(me,STEP,movement,j===0,false);t+=STEP;
   if(pet){
    b266RideTick(me,pet,STEP);
    if(pet.x!==me.x||pet.y!==me.y-22)throw Error('mount seat');
   }
   peak=Math.min(peak,me.y);
   if(j===0)speed=-(me.vy-gravity*STEP);
   if(me.ground)return {speed,height:y-peak,time:t,distance:me.x-x,y:me.y};
  }
  throw Error('no landing');
 };
 paused=true;
 setup({id:'ballast'});
 platforms=[{x:0,y:750,w:W}];walls=[];place(400,750);
 const flat=jump(1,mount());
 for(const key of ['yard','foundry','spire','vault','ascension']){
  mode=key==='ascension'?'ascension':'practice';arena=key;
  mapInit();
  const heights=[...new Set(platforms.map(p=>p.y))].sort((a,b)=>b-a);
  for(let i=1;i<heights.length;i++){
   let success=null;
   const source=platforms.filter(p=>p.y===heights[i-1]);
   const dest=platforms.filter(p=>p.y===heights[i]);
   for(const from of source){
    for(const to of dest){
     const left=Math.max(from.x+38,to.x+26),right=Math.min(from.x+from.w-38,to.x+to.w-26);
     if(right<=left)continue;
     for(const frac of [.5,.25,.75]){
      setup({id:'ballast'}); // keep proper match physics, then restore actual map cover removed by the fixture
      mapInit();
      const x=lerp(left,right,frac);
      if(!siteClear(x,from.y)||!siteClear(x,to.y))continue;
      place(x,from.y);
      const result=jump(0,mount());
      if(result.y===to.y){success={delta:from.y-to.y,x};break;}
     }
     if(success)break;
    }
    if(success)break;
   }
   rows.push({map:key,from:heights[i-1],to:heights[i],success});
  }
 }
 mode=originalMode;arena=originalArena;mapInit();
 return {flat,rows};
}"""

PENDULUM = [
    ("basic", None, "b270Basic", 93, (0, 0), False),
    ("pull", "ShiftLeft", "b270Pull", 122, (0, 0), False),
    ("spin", "ShiftLeft", "b270Spin", 88, (2, 0), False),
    ("lift", "KeyE", "b270Lift", 122, (0, 0), False),
    ("push", "KeyE", "b270Push", 98, (0, 2), False),
    ("ultimate", "KeyQ", "b270Ult", 116, (0, 0), False),
    ("echo", "KeyQ", "b270Echo", 150, (0, 0), False),
    ("transcend", "KeyQ", "b270Echo", 132, (0, 0), True),
    ("auxiliary", "Space", "b270Speed", 115, (0, 0), False),
]


def start(page, url, hero, directory=None, label=None):
    page.goto(url)
    page.locator("#btEnter").click()
    page.locator(f"[data-hero='{hero}']").click()
    if directory and label:
        page.locator("#liveHeroPortrait").screenshot(path=directory/f"{HEROES[hero]}-selection-{label}.png")
    page.locator("#toDeployment").click()
    page.locator("[data-mode=practice]").click()
    page.locator("#b83Preset").select_option("base")
    page.locator("#start").click()
    page.wait_for_function("i=>running&&mode==='practice'&&me.hero===i",arg=hero)
    page.evaluate(OBSERVE)
    page.evaluate("""() => {
      const original=followArt;
      followArt=function(a,style,x,y,r,angle,art){
       if(a===me)qa.cues.push({style,x,y,r,angle,art});
       return original.apply(this,arguments);
      };
    }""")


def capture(page,width,height,vertical,zoom=1):
    image=page.evaluate(CAPTURE,dict(width=width,height=height,vertical=vertical,zoom=zoom,manual=True))
    return Image.open(BytesIO(b64decode(image))).convert("RGB")


def save_capture(page,directory,name,width=560,height=330,vertical=245,zoom=1):
    if directory:
        capture(page,width,height,vertical,zoom).save(directory/f"{name}.png")


def save_gif(frames,directory,name):
    if directory:
        frames[0].save(directory/f"{name}.gif",save_all=True,append_images=frames[1:],duration=45,loop=0)


def sample_burst(page,directory,name,steps):
    result=[]
    for _ in range(steps):
        page.wait_for_timeout(32)
        if directory:
            result.append(capture(page,124,140,114,3))
    if result:
        save_gif(result,directory,name)
    return result


def trigon_pose(page,url,directory,label):
    start(page,url,41,directory,label)
    screenshot(page,directory,f"trigon-lab-{label}")
    prepare(page,"trigon",dist=148)
    page.evaluate("platforms=[{x:0,y:750,w:W}];me.arrivalAt=-10")
    page.evaluate(POSE)
    save_capture(page,directory,f"trigon-full-{label}",132,148,119,4)
    save_capture(page,directory,f"trigon-legs-{label}",60,38,32,7)
    idle=page.evaluate("legs.at(-1).measure")
    gap=lambda a: abs(a[0]["p"]["x"]-a[1]["p"]["x"])
    knee_gap=abs(idle[0]["j"]["x"]-idle[1]["j"]["x"])
    print(f"{label} Trigon idle: ankles {gap(idle):.2f}, knees {knee_gap:.2f}, hip sockets {abs(idle[0]['ax']-idle[1]['ax']):.2f}",flush=True)
    if label=="after":
        # B291 superseded the B290 idle stance on purpose: Trigon legs start under the shared projected pelvis
        # (REWORK_HANDOFF B291: ankles 17.6 vs reference heroes 17.5, knees 8.8 vs ~8.7). Contract = reference +-1.
        assert 16.5<=gap(idle)<=18.5 and 7.7<=knee_gap<=9.7, (gap(idle), knee_gap)
        assert idle[0]["p"]["boot"]["f"]==idle[1]["p"]["boot"]["f"]==1
    page.mouse.move(*elevated_point(page,1))
    page.wait_for_function("Math.sin(me.angle)<-.6")
    page.evaluate("legs.length=0")
    page.mouse.down()
    try:
        burst=sample_burst(page,directory,f"trigon-stationary-{label}",25)
        page.wait_for_function("legs.filter(f=>f.fire).length>=3")
    finally:
        page.mouse.up()
    poses=page.evaluate("legs.filter(f=>f.ground&&Math.abs(f.vx)<2)")
    assert any(f["fire"] for f in poses)
    def lower(f):
        return [v for leg in f["measure"] for v in (leg["ax"],leg["hip"],leg["p"]["x"],leg["p"]["boot"]["soleY"],leg["j"]["x"],leg["j"]["y"])]
    drift=max(abs(x-y) for f,g in zip(poses,poses[1:]) for x,y in zip(lower(f),lower(g)))
    assert drift<.05,drift
    print(f"{label} Trigon elevated stationary fire lower drift {drift:.3f}",flush=True)

    page.evaluate("legs.length=0")
    page.keyboard.down("KeyD")
    page.mouse.down()
    try:
        page.wait_for_function("legs.some(f=>f.fire&&f.vx>75)")
        move=[capture(page,124,140,114,3)] if directory else []
        page.mouse.move(*elevated_point(page,-1))
        page.wait_for_function("legs.some(f=>f.face===-1&&f.vx>75)")
        page.keyboard.press("KeyW")
        page.wait_for_function("legs.some(f=>!f.ground&&f.vy<-200)")
        move+=sample_burst(page,directory,f"trigon-air-turn-{label}",19)
    finally:
        page.mouse.up()
        page.keyboard.up("KeyD")
    page.wait_for_function("legs.some(f=>!f.ground&&f.vy>180) && me.ground && legs.some(f=>f.land>0)")
    poses=page.evaluate("legs")
    if label=="after":
        # B294 made ground travel a crossing gait (feet pass each other; crossings >= 4 is that contract), so the
        # B290 "never closer than 4 px" rule now applies to the airborne and landing frames it was written for.
        airborne=[f for f in poses if not f["ground"] or f["land"]>0]
        if directory:
            # Persist the original RAF series before the gate, including a failing sample.
            samples = [dict(frame=i, ms=f["timeMs"], grounded=f["ground"], land=f["land"],
                            vx=f["vx"], vy=f["vy"], face=f["face"], gap=gap(f["measure"]))
                       for i,f in enumerate(poses) if not f["ground"] or f["land"]>0]
            (directory/"trigon-gap.json").write_text(json.dumps(dict(
                chromium=page.context.browser.version, viewport=page.viewport_size,
                minExclusive=4, samples=samples), indent=1))
        assert airborne and min(gap(f["measure"]) for f in airborne)>4.0, min(gap(f["measure"]) for f in airborne)
        assert all(max(l["p"]["boot"]["soleY"] for l in f["measure"])<=.001 for f in poses if f["ground"])
        assert any(f["measure"][0]["p"]["boot"]["f"]==f["measure"][1]["p"]["boot"]["f"]==-1 for f in poses)
    trigon(page)
    for key,k in (("ShiftLeft",0),("KeyE",1)):
        prepare(page,"trigon",dist=115)
        page.evaluate("me.mutations=[2,2];legs.length=0")
        page.keyboard.press(key)
        page.wait_for_function("k=>legs.some(f=>f.casting&&f.cast===k)",arg=k)
    prepare(page,"trigon",dist=112,transcend=True,charge=3)
    page.evaluate("platforms=[{x:0,y:750,w:W}];me.mutations=[1,1];legs.length=0")
    page.keyboard.press("ShiftLeft")
    cue(page,"b286PrismDeploy")
    ready(page)
    page.keyboard.press("KeyE")
    page.wait_for_function("legs.some(f=>f.casting&&f.cast===1)")
    ready(page)
    page.keyboard.press("KeyQ")
    cue(page,"b286PrismNode")
    ready(page)
    page.keyboard.press("Space")
    page.wait_for_function("me.mobCD>0")
    if move:
        save_gif(move,directory,f"trigon-air-turn-{label}")
    return burst, move


def pendulum(page,url,directory,label):
    start(page,url,49,directory,label)
    if label=="after":
        page.evaluate("""() => {
          const wind=b290PendulumWind;
          window.onWind=null;
          b290PendulumWind=function(a,style,...args){
            if(a===me){
              qa.wind={style,hp:actors[1].hp};
              if(window.onWind)onWind();
            }
            return wind.call(this,a,style,...args);
          };
        }""")
    names=[]
    for name,key,style,distance,variants,asc in PENDULUM:
        prepare(page,"pendulum",dist=distance,charge=3,transcend=asc)
        page.evaluate("platforms=[{x:0,y:750,w:W}]; me.mutations="+str(list(variants)))
        if name=="lift" and label=="after":
            # Start the target's jump as the actual windup begins. Browser input
            # delivery can otherwise let the target land before the strike.
            page.evaluate("""onWind=()=>{
              const target=actors[1];target.y=target.py=699;target.vy=-160;target.ground=false;
              onWind=null;
            }""")
        elif name=="lift":
            page.evaluate("actors[1].y=actors[1].py=699; actors[1].vy=-160; actors[1].ground=false")
        point=target_mouse(page)
        if key:
            page.keyboard.press(key)
        else:
            page.mouse.click(*point)
        if asc:
            page.wait_for_function("qa.cues.some(f=>f.style==='b270Echo'&&f.art.stage===2)")
        else:
            cue(page,style)
        if name not in {"auxiliary","echo","transcend"}:
            assert page.evaluate("actors[1].hp<2000"), name
            if label=="after":
                assert page.evaluate("style=>qa.wind.style===style&&qa.wind.hp===2000",arg=style),name
        if name=="lift":
            cue(page,"b270AirHit")
        save_capture(page,directory,f"pendulum-{name}-{label}")
        names.append(name)
    prepare(page,"pendulum",dist=100)
    page.evaluate("platforms=[{x:0,y:750,w:W}]")
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("b56Ready(me,0)")
    aim(page,-1,120)
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("fx.some(f=>f.style==='b73bReverse')")
    save_capture(page,directory,f"pendulum-reverse-{label}")
    names.append("reverse")
    if label=="after":
        prepare(page,"pendulum",dist=118)
        page.evaluate("platforms=[{x:0,y:750,w:W}]")
        page.evaluate("onWind=()=>{actors[1].x=actors[1].px=me.x-145;onWind=null}")
        page.mouse.click(*target_mouse(page))
        cue(page,"b270Basic")
        assert page.evaluate("actors[1].hp===2000")
        prepare(page,"pendulum",dist=90)
        page.evaluate("onWind=()=>{me.knock=.16;onWind=null}")
        page.mouse.click(*target_mouse(page))
        page.wait_for_timeout(310)
        assert page.evaluate("!b290PendulumAction(me)&&!qa.cues.some(f=>f.style==='b270Basic')&&actors[1].hp===2000")
        prepare(page,"pendulum",dist=115,charge=2)
        page.evaluate("platforms=[{x:0,y:750,w:W}];me.ult=0")
        assert page.evaluate("b53Bot(me,actors[1],115)")
        cue(page,"b270Lift")
    print(f"{label} Pendulum: {', '.join(names)}",flush=True)
    return names


def ballast(page,url,directory,label):
    start(page,url,45,directory,label)
    foot=page.evaluate(JUMPS,dict(fixture=PREPARE,mounted=False))
    ride=page.evaluate(JUMPS,dict(fixture=PREPARE,mounted=True))
    summary={kind:{**test["flat"],"reached":sum(row["success"] is not None for row in test["rows"]),
                   "gaps":len(test["rows"])} for kind,test in (("foot",foot),("mounted",ride))}
    print(f"{label} Ballast: {summary}",flush=True)
    if label=="after":
        assert summary["mounted"]["height"]>165 and summary["mounted"]["height"]<summary["foot"]["height"]
        assert summary["mounted"]["reached"]==summary["foot"]["reached"]==summary["foot"]["gaps"],summary
    start(page,url,45)
    page.evaluate("""() => {
      actors=[me]; me.x=me.px=400; me.y=me.py=750; me.ground=true; me.vx=me.vy=0;
      camX=0; me.level=10; me.protect=0;
    }""")
    page.keyboard.press("KeyZ")
    cue(page,"b266Summon")
    page.wait_for_function("b54CD(me,4)<=0&&b266CanMount(me,b651Companion(me))")
    page.keyboard.press("KeyZ")
    page.wait_for_function("b266Mounted(me)")
    page.keyboard.press("KeyW")
    page.wait_for_function("!me.ground&&me.vy<0")
    sample_burst(page,directory,f"ballast-mounted-jump-{label}",24)
    page.wait_for_function("me.ground")
    assert page.evaluate("me.y")== (585 if label=="after" else 750)
    screenshot(page,directory,f"ballast-platform-{label}")
    if label=="after":
        page.keyboard.press("KeyS")
        page.wait_for_function("!me.ground&&me.vy>0")
        page.wait_for_function("me.y===750&&me.ground&&b651Companion(me)?.surface?.y===750")
        for key,k in (("ShiftLeft",0),("KeyE",1),("KeyQ",2)):
            ready(page)
            if k==2: page.evaluate("me.ult=100; me.ultLock=0")
            page.keyboard.press(key)
            page.wait_for_function("k=>b266Mounted(me)&&me.castKind===k&&me.castTime>0",arg=k)
        ready(page)
        page.mouse.click(*elevated_point(page,1))
        cue(page,"b266Basic")


def vitalis(page,url,out):
    start(page,url,48,out,"after")
    prepare(page,"vitalis",dist=125)
    page.evaluate("""platforms=[{x:0,y:750,w:W}];
      const p=actors[2];p.x=p.px=me.x+98;p.hp=maxHP(p)*.35;
      me.qaCastPoint={x:p.x,y:p.y-28};
    """)
    heal=page.evaluate("actors[2].hp")
    page.keyboard.press("ShiftLeft")
    cue(page,"b269Triage")
    assert page.evaluate("hp=>actors[2].hp>hp&&tenthCharge(me)>0",arg=heal)
    page.wait_for_function("b56Ready(me,0)")
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("fx.some(f=>f.style==='b59Seal')&&actors[2].wardT>0")
    save_capture(page,out,"vitalis-seal-after")
    ready(page)
    page.evaluate("actors[2].hp*=.75; me.qaCastPoint={x:me.x+160,y:me.y-28}")
    hp=page.evaluate("actors[2].hp")
    page.keyboard.press("KeyE")
    cue(page,"b290VitalisLane")
    assert page.evaluate("hp=>actors[2].hp>hp&&tenthCharge(me)===0",arg=hp)
    save_capture(page,out,"vitalis-lane-after")
    ready(page)
    page.evaluate("me.transcend=true")
    page.keyboard.press("KeyQ")
    cue(page,"b269Ult")
    cue(page,"b269Echo")
    prepare(page,"vitalis",dist=130)
    page.evaluate("""platforms=[{x:0,y:750,w:W}];me.mutations=[2,2];me.qaCastPoint={x:me.x+130,y:me.y-28}""")
    page.keyboard.press("ShiftLeft")
    cue(page,"b269Bind")
    assert page.evaluate("actors[1].hp<2000")
    ready(page)
    page.keyboard.press("KeyE")
    cue(page,"b269WardZone")
    ready(page)
    page.mouse.click(*target_mouse(page))
    page.wait_for_function("me.b122cVisualShot")
    print("Vitalis: wound → triage → seal, lane, bind, ward and transcendent echo",flush=True)


def rivet(page,url,out):
    start(page,url,50,out,"after")
    prepare(page,"rivet",dist=155)
    page.evaluate("platforms=[{x:0,y:750,w:W}]")
    page.keyboard.press("KeyE")
    cue(page,"b271RivetLock")
    assert page.evaluate("actors[1].hp<2000")
    save_capture(page,out,"rivet-hook-after")
    prepare(page,"rivet",dist=155)
    page.evaluate("platforms=[{x:0,y:750,w:W}];walls=[{x:me.x+75,y:660,w:20,h:90,hp:100,max:100}]")
    page.keyboard.press("KeyE")
    cue(page,"b271RivetHook")
    assert page.evaluate("actors[1].hp===2000&&qa.cues.find(f=>f.style==='b271RivetHook').r<77")
    save_capture(page,out,"rivet-blocked-after")
    prepare(page,"rivet",dist=180)
    page.evaluate("platforms=[{x:0,y:750,w:W}]")
    page.keyboard.press("ShiftLeft")
    cue(page,"b271RivetRush")
    page.wait_for_function("b56Ready(me,0)")
    before=page.evaluate("me.x")
    page.keyboard.press("ShiftLeft")
    cue(page,"b73Rivet")
    page.wait_for_function("x=>me.x<x-20",arg=before)
    prepare(page,"rivet",dist=77,transcend=True,charge=3)
    page.evaluate("platforms=[{x:0,y:750,w:W}];me.mutations=[2,2]")
    page.mouse.click(*target_mouse(page))
    cue(page,"b271RivetBasic")
    ready(page)
    page.keyboard.press("ShiftLeft")
    cue(page,"b271RivetFixed")
    ready(page)
    page.keyboard.press("KeyE")
    cue(page,"b271RivetCut")
    ready(page)
    page.keyboard.press("KeyQ")
    cue(page,"b66ChainInHit")
    cue(page,"b66ChainOutHit")
    print("Rivet: hook damage, wall stop, dash and return, cuts and both ultimate links",flush=True)


def vantage(page,url,out):
    start(page,url,12,out,"after")
    prepare(page,"vantage",dist=246)
    page.evaluate("platforms=[{x:0,y:750,w:W}]")
    page.wait_for_function("me.focus>.72")
    page.keyboard.press("KeyE")
    page.wait_for_function("vantageMarked(me,actors[1])")
    ready(page)
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("!vantageMarked(me,actors[1]) && me.focus<.4")
    cue(page,"b201VantageLaunch")
    assert page.evaluate("""() => {
      const shot=me.b122cVisualShot,launch=qa.cues.filter(f=>f.style==='b201VantageLaunch').at(-1);
      return !shot.blocked&&Math.hypot(shot.x-launch.x,shot.y-launch.y)<.1;
    }""")
    save_capture(page,out,"vantage-focus-after")
    prepare(page,"vantage",dist=246,transcend=True)
    page.evaluate("platforms=[{x:0,y:750,w:W}];me.ammo=2")
    page.keyboard.press("KeyR")
    page.wait_for_function("qa.poses.some(p=>p.reload)")
    page.wait_for_function("me.reload<=0")
    page.mouse.click(*target_mouse(page))
    cue(page,"b201VantageImpact")
    ready(page)
    page.keyboard.press("KeyQ")
    page.wait_for_function("heroFields.some(f=>f.type==='vantageEcho')")
    print("Vantage: stand to focus, mark and consume, exact launch cue origin, reload, basic and transcendent shot",flush=True)


def graven(page,url,out):
    start(page,url,13,out,"after")
    prepare(page,"graven",dist=76)
    page.evaluate("platforms=[{x:0,y:750,w:W}]")
    page.mouse.move(*target_mouse(page))
    page.mouse.down()
    try:
        cue(page,"b235GravenFirst")
        save_capture(page,out,"graven-first-after")
        cue(page,"b235GravenSecond")
        save_capture(page,out,"graven-second-after")
    finally:
        page.mouse.up()
    prepare(page,"graven",dist=88)
    page.evaluate("platforms=[{x:0,y:750,w:W}];actors[2].x=actors[2].px=me.x-42")
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("!!gravenFissure(me)")
    ready(page)
    page.keyboard.press("KeyE")
    page.wait_for_function("actors[2].wardT>0")
    ready(page)
    page.evaluate("me.transcend=true")
    page.keyboard.press("KeyQ")
    page.wait_for_function("heroFields.filter(f=>f.type==='gravenGravity').length===3")
    assert page.evaluate("!gravenFissure(me)")
    print("Graven: separate downward/side hits, ground fault, ally ward, pull/collapse/aftershock",flush=True)


def orbit(page,url,out):
    start(page,url,14,out,"after")
    prepare(page,"orbit",dist=120)
    page.evaluate("platforms=[{x:0,y:750,w:W}];me.qaCastPoint={x:me.x+222,y:me.y-28}")
    page.mouse.click(*target_mouse(page))
    cue(page,"b203OrbitLaunch")
    ready(page)
    page.keyboard.press("ShiftLeft")
    cue(page,"b203OrbitImpact")
    page.wait_for_function("me.orb&&!me.orb.flight")
    ready(page)
    page.keyboard.press("KeyE")
    page.wait_for_function("me.orb?.flight?.recall")
    save_capture(page,out,"orbit-recall-after")
    page.wait_for_function("!me.orb")
    prepare(page,"orbit",dist=128,transcend=True)
    page.evaluate("""platforms=[{x:0,y:750,w:W}];me.mutations=[1,2];
      me.qaCastPoint={x:me.x+120,y:me.y-28}
    """)
    page.keyboard.press("ShiftLeft")
    page.wait_for_function("me.orb&&!me.orb.flight")
    ready(page)
    page.keyboard.press("KeyE")
    cue(page,"b203OrbitFixed")
    assert page.evaluate("me.orb&&!me.orb.flight")
    ready(page)
    page.keyboard.press("KeyQ")
    page.wait_for_function("heroFields.filter(f=>f.type==='orbitGravity').length===4")
    print("Orbit: launch, real swept impact, recall, fixed resonance, four transcendent pulses",flush=True)


def batch_motion(page,url,out):
    for hero,name in HEROES.items():
        if name in {"ballast","trigon"}:
            continue
        start(page,url,hero)
        prepare(page,name,dist=130)
        page.evaluate("platforms=[{x:0,y:750,w:W}];me.arrivalAt=-10")
        page.keyboard.down("KeyD")
        try:
            page.wait_for_function("me.vx>65")
            aim(page,-1,145)
            page.keyboard.press("KeyW")
            page.wait_for_function("!me.ground&&me.vy<-180")
            if name=="orbit":
                sample_burst(page,out,"orbit-air-turn-after",23)
        finally:
            page.keyboard.up("KeyD")
        page.wait_for_function("me.ground")
        result=page.evaluate(RENDER_POSES,{"prepare":PREPARE,"hero":hero,"columnCount":8})
        if out:
            (out/f"{name}-pose-matrix.png").write_bytes(b64decode(result["data"]))
        assert not any(row[1]>28 for row in result["limbs"]),name
    print("Six PC subjects: live movement/air turn and 32 canvas pose samples each",flush=True)


def mobile(browser,url,out):
    for variant,width,height in (("cover",360,840),("inner",656,728)):
        context=browser.new_context(viewport={"width":width,"height":height},device_scale_factor=3,
                                    is_mobile=True,has_touch=True)
        page=context.new_page()
        page.set_default_timeout(8500)
        for hero,name in HEROES.items():
            start(page,url,hero)
            page.evaluate(PREPARE,{"id":name,"dist":100,"charge":3})
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
            page.locator("#touchSkill1").tap()
            page.wait_for_function("qa.poses.some(p=>p.cast===0)")
            if variant=="cover":
                screenshot(page,out,f"fold7-{variant}-{name}-normal")
            ready(page)
            page.evaluate("reduceMotion=true;me.mutations[1]=2;qa.poses.length=0")
            page.locator("#touchSkill2").tap()
            page.wait_for_function("visualDensity===2&&qa.poses.some(p=>p.cast===1)")
            screenshot(page,out,f"fold7-{variant}-{name}-low")
        context.close()
        print(f"Fold7 {variant}: all eight, touch SHIFT/E, normal and low",flush=True)


def contact_sheet(directory,names):
    if not directory or not (directory/"pendulum-basic-before.png").exists():
        return
    entries=[(name,side) for name in names for side in ("before","after")]
    sheet=Image.new("RGB",(1120, len(names)*354),"#10202b")
    draw=ImageDraw.Draw(sheet)
    for i,(name,side) in enumerate(entries):
        y=(i//2)*354; x=(i%2)*560
        draw.text((x+12,y+7),f"{name.upper()} | {'B289' if side=='before' else 'B290'}",fill="white")
        with Image.open(directory/f"pendulum-{name}-{side}.png") as image:
            sheet.paste(image,(x,y+24))
    sheet.save(directory/"pendulum-comparison.png")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference",type=Path)
    parser.add_argument("--screenshots",type=Path)
    parser.add_argument("--hero",choices=("trigon","ballast","pendulum","batch","mobile"))
    args=parser.parse_args()
    out=args.screenshots
    if out:
        out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path="/usr/bin/chromium")
        before=[]
        for label,root in (("before",args.reference),("after",ROOT)):
            if not root:
                continue
            with serve(root) as url:
                page=browser.new_page(viewport={"width":1280,"height":800})
                page.set_default_timeout(8500)
                errors=[]
                page.on("pageerror",lambda e:errors.append(str(e)))
                if args.hero in (None,"trigon"):
                    animations=trigon_pose(page,url,out,label)
                    if label=="before": before=animations
                    if label=="after" and before and out:
                        for suffix,old,new in zip(("stationary","air-turn"),before,animations):
                            frames=[]
                            for left,right in zip(old,new):
                                frame=Image.new("RGB",(left.width+right.width,left.height+22),"#10202b")
                                draw=ImageDraw.Draw(frame)
                                draw.text((8,4),"B289",fill="white")
                                draw.text((left.width+8,4),"B290",fill="white")
                                frame.paste(left,(0,22));frame.paste(right,(left.width,22));frames.append(frame)
                            save_gif(frames,out,f"trigon-{suffix}-comparison")
                if args.hero in (None,"pendulum"):
                    names=pendulum(page,url,out,label)
                    if label=="after": contact_sheet(out,names)
                if args.hero in (None,"ballast"):
                    ballast(page,url,out,label)
                if label=="after" and args.hero in (None,"batch"):
                    for check in (vitalis,rivet,vantage,graven,orbit):
                        check(page,url,out)
                    batch_motion(page,url,out)
                if label=="after" and args.hero in (None,"mobile"):
                    mobile(browser,url,out)
                assert not errors,errors
                page.close()
        browser.close()


if __name__=="__main__":
    main()

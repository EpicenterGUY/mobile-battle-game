"""Run B285 live quality, touch and renderer tests. Use --reference for matching B284 captures."""

import argparse
from base64 import b64decode
from contextlib import contextmanager
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright

from browser_regression import OBSERVE, PREPARE, ROOT, StaticFiles, prepare, screenshot, select_hero

HEROES = {0: "rupture", 1: "tempest", 2: "seraph", 36: "suture", 37: "glacier", 38: "inertia"}

# Draw each sampled game pose on Canvas with the original renderer and measure the
# joints it actually drew. Phases are sampled explicitly to make captures repeatable.
RENDER_POSES = """({prepare,hero,columnCount})=>{
 const fixture=eval(prepare), id=HERO[hero].id, actual=b162PaintArm;
 const group=[[1,0],[-1,0],[1,-1.1],[-1,1.1]];
 const columns=['idle','run','back','jump','basic','shift','e','ult'];
 if(columnCount===9)columns.push('mounted');
 paused=true;
 const canvas=document.createElement('canvas');canvas.width=columns.length*180;canvas.height=4*176;
 const saved=ctx, c=canvas.getContext('2d'), limbs=[], handChecks=[], transitions=[];
 ctx=c;
 let frame='', last=null;
 b162PaintArm=function(a,x,y,h,...rest){
  const value=actual.apply(this,[a,x,y,h,...rest]);
  if(a===me){
   const j=B169_WRISTS.get(a).at(-1);
   limbs.push([frame,Math.hypot(x-h.x,y-h.y),Math.hypot(x-j.ex,y-j.ey),Math.hypot(h.x-j.ex,h.y-j.ey)]);
  }
  return value;
 };
 const drawing=b170BeginArms;
 b170BeginArms=function(a,rig,preview){
  if(a===me&&hero===38){
   const arms=armPresentation(rig.b437r?.actor||a,rig);
   handChecks.push([frame,b160GripError(a,rig,arms),!!rig.b652r]);
  }
  return drawing.apply(this,arguments);
 };
 const setup=(key,side,pitch)=>{
  fixture({id,charge:3});
  const a=me;
  a.angle=side===1?pitch:Math.PI-pitch;syncFacing(a);
  if(key==='run'||key==='back'){a.vx=(key==='run'?1:-1)*side*230;a.moveFace=Math.sign(a.vx);a.walk=1.45;}
  if(key==='jump'){a.ground=false;a.vy=-280;}
  if(key==='mounted'){
   if(!b652Toggle(a))throw Error('mounted fixture');
   a.actionLock=0;a.vx=-side*360;a.moveFace=-side;
  }
  if(key==='basic'||key==='mounted')basic(a);
  if(['shift','e','ult'].includes(key))skill(a,['shift','e','ult'].indexOf(key));
  return a;
 };
 const phase=(a,q)=>{
  if(a.castTime>0&&a.castDur>0)a.castTime=a.castDur*(1-q);
  if(a.attack>0&&a.attackDur>0)a.attack=a.attackDur*(1-q);
  if(a.basicArt)a.basicArtT=BASIC_STYLE[a.hero][0]*(1-q);
  if(a.b76a2?.hero===38){
   a.b76a2.start=elapsed-q*.35;a.b76a2.end=a.b76a2.start+.35;
  }
  b437rUpdate(a,.03);
 };
 const sample=(a,x,y)=>{c.save();c.translate(x,y);c.scale(1.72,1.72);c.translate(-a.x,-a.y);drawActor(a,1);c.restore();};
 try{
  c.fillStyle='#152432';c.fillRect(0,0,canvas.width,canvas.height);c.font='bold 15px system-ui';
  for(let row=0;row<4;row++)for(let col=0;col<columns.length;col++){
   const key=columns[col],[side,pitch]=group[row],x=col*180,y=row*176;
   frame=[key,side,pitch].join('/');
   const a=setup(key,side,pitch);
   for(let i=0;i<7;i++)phase(a,.48);
   c.save();c.beginPath();c.rect(x,y,180,176);c.clip();
   c.fillStyle=col%2?'#223848':'#1b2e3e';c.fillRect(x+1,y+1,178,174);
   c.fillStyle='#edf6ec';c.fillText(key+' '+(side===1?'→':'←'),x+10,y+20);
   sample(a,x+90,y+153);c.restore();
  }
  if(hero===38){
   const scratch=document.createElement('canvas').getContext('2d');
   ctx=scratch;
   for(const key of ['basic','shift','e','ult','mounted'])for(const dir of [-1,1])for(const pitch of [-1.3,0,1.3]){
    const a=setup(key,dir,pitch);
    for(let i=1;i<17;i++){
     a.angle=i<8?dir===1?pitch:Math.PI-pitch:dir===1?Math.PI+pitch:-pitch;
     syncFacing(a);frame=[key,dir,pitch,i].join('/');
     phase(a,i/18);sample(a,100,100);
    }
   }
   for(const side of [-1,1]){
    last=null;
    for(let i=0;i<=30;i++){
     const j=b161Elbow(0,0,{x:i*.1,y:0},side);
     if(last)transitions.push(Math.hypot(last.x-j.x,last.y-j.y));
     last=j;
    }
   }
  }
 }finally{ctx=saved;b162PaintArm=actual;b170BeginArms=drawing;paused=false;}
 return {id,data:canvas.toDataURL().split(',')[1],limbs,handChecks,transitions};
}"""


@contextmanager
def serve(root):
    class SourceFiles(StaticFiles):
        def __init__(self, *args, **kwargs):
            # Give the same HTTP surface to the baseline checkout.
            SimpleHTTPRequestHandler.__init__(self, *args, directory=root, **kwargs)

    with ThreadingHTTPServer(("127.0.0.1", 0), SourceFiles) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            yield f"http://127.0.0.1:{server.server_port}/breach/"
        finally:
            server.shutdown()


def evidence(page, hero, label, directory):
    result = page.evaluate(RENDER_POSES, {"hero": hero, "prepare": PREPARE, "columnCount": 9 if hero == 38 else 8})
    id = HEROES[hero]
    if directory:
        (directory / f"{id}-{label}.png").write_bytes(b64decode(result["data"]))
    if hero == 38:
        reach = max(row[1] for row in result["limbs"])
        step = max(result["transitions"])
        print(f"{label} inertia: rendered shoulder reach {reach:.3f}, folded elbow step {step:.3f}", flush=True)
        if label == "after":
            assert result["limbs"] and reach <= 23.41, max(result["limbs"], key=lambda row: row[1])
            assert max(max(row[2:]) for row in result["limbs"]) <= 13.01
            assert step < .25
            assert any(mounted for _, _, mounted in result["handChecks"])
            assert all(gap<.01 for _, gap, _ in result["handChecks"]), result["handChecks"]
    elif label == "after":
        assert result["limbs"] and all(row[1] <= 24.21 for row in result["limbs"]), id


def capture_effect(page, hero, label, directory):
    if not directory:
        return
    prepare(page, HEROES[hero], charge=3, transcend=True, dist=130)
    page.keyboard.press("KeyQ")
    pattern = {0:"b224",1:"b182",2:"b183Sanctum",36:"b257Ult",37:"b258Ult",38:"b259Zero"}[hero]
    # Some warning-based ultimates have no B254-style immediate followArt cue.
    page.wait_for_function("me.ult<100")
    if hero in (2, 36, 37, 38):
        page.wait_for_function("prefix=>qa.cues.some(f=>f.style.startsWith(prefix))", arg=pattern)
        picture = page.evaluate("""prefix=>{
         const picked=fx.filter(f=>f.style?.startsWith(prefix)).at(-1);
         if(!picked)return null;
         const original=fx;
         try {
          fx=[{...picked,life:picked.max*.55}];render(1,0);
          return cv.toDataURL().split(',')[1];
         }finally{fx=original;}
        }""", pattern)
        if picture:
            (directory / f"{HEROES[hero]}-fx-{label}.png").write_bytes(b64decode(picture))
    else:
        screenshot(page, directory, f"{HEROES[hero]}-fx-{label}", world=True)


def live_cases(page, hero):
    id = HEROES[hero]
    prepare(page,id,dist=95)
    page.keyboard.down("KeyD")
    page.wait_for_function("me.x>480")
    page.keyboard.up("KeyD")
    page.keyboard.press("KeyW")
    page.wait_for_function("!me.ground&&me.vy<0")
    page.wait_for_function("me.ground")
    for k, key in enumerate(("ShiftLeft","KeyE","KeyQ")):
        prepare(page,id,side=-1 if k==1 else 1,charge=3,transcend=k==2)
        if k<2:
            page.evaluate("k=>me.mutations[k]=2", k)
        page.keyboard.press(key)
        page.wait_for_function("(k)=>k===2?me.ult<100:me.cool[k]>0",arg=k)
    prepare(page,id,dist=94)
    page.mouse.down()
    page.wait_for_function("me.shot>0 || me.attack>0")
    page.mouse.up()
    if hero == 36:
        prepare(page,id,dist=105,charge=3)
        page.evaluate("actors[2].x=actors[2].px=me.x+92; actors[2].hp=50")
        page.keyboard.press("ShiftLeft")
        page.wait_for_function("b77bPatient(me)===actors[2]&&actors[2].hp>50")
        initial = page.evaluate("actors[2].hp")
        page.wait_for_function("me.actionLock<=0")
        page.keyboard.press("KeyE")
        page.wait_for_function("qa.cues.some(f=>f.style==='b257Remote')&&!b77bPatient(me)")
        assert page.evaluate("actors[2].hp")>initial
        assert page.evaluate("actors[2].wardT>0 && !actors[1].wardT")
    elif hero == 37:
        prepare(page,id,charge=3,transcend=True)
        page.keyboard.press("KeyQ")
        page.wait_for_function("qa.cues.filter(f=>f.style==='b258Ult').length===4")
        assert page.evaluate("qa.cues.filter(f=>f.style==='b258Ult').map(f=>f.r)") == [160,115,75,75]
        assert page.evaluate("actors[1].hp<2000")
    elif hero == 38:
        prepare(page,id,charge=3,transcend=True)
        page.keyboard.press("KeyZ")
        page.wait_for_function("b652Mounted(me)")
        page.wait_for_function("me.actionLock<=0")
        page.mouse.click(*page.evaluate("[(me.x+94-camX)*scale,(me.y-40-camY)*scale]"))
        page.wait_for_function("qa.cues.some(f=>f.style==='b259Basic'&&f.art.mounted)")
        page.wait_for_function("me.actionLock<=0")
        page.keyboard.press("KeyQ")
        page.wait_for_function("qa.cues.filter(f=>f.style==='b259Echo').length===2")
        assert page.evaluate("""() => {
          const hits=qa.cues.filter(f=>f.style==='b259Echo');
          return !b652Mounted(me) && hits.every(f=>f.r===150) &&
            Math.abs(Math.cos(hits[1].angle-hits[0].angle)+1)<.00001;
        }""")
    elif hero == 2:
        prepare(page,id,charge=3,transcend=True)
        page.mouse.down()
        page.wait_for_function("me.b122cVisualShot && me.flash>0")
        page.mouse.up()
        posture = page.evaluate("""() => {
         const rig=b141RenderRig(me,b473ReloadRig(me,b437rPose(me,b435ActorPose(me,b77cPose(me,combatArtPose(me)),null),null)));
         const arms=armPresentation(me,rig), sole=b200Sole(me,rig.b1835Lower,0);
         const stock=rig.def.front&&rig.point(...rig.def.front);
         return {plant:rig.b1835Lower.b200Plant.w,sole:sole.y,
            grip:stock&&Math.hypot(arms.front.x-stock.x,arms.front.y-stock.y)};
        }""")
        assert posture["plant"]>.95 and abs(posture["sole"]+1)<.05 and posture["grip"]<.25, posture
    print(f"{id}: live PC controls, mutation and Q paths", flush=True)


def touch_cases(browser,url,directory):
    for name,width,height in (("cover",360,840),("inner",656,728)):
        context=browser.new_context(viewport={"width":width,"height":height},device_scale_factor=3,is_mobile=True,has_touch=True)
        page=context.new_page()
        page.goto(url)
        select_hero(page,38)
        page.evaluate(OBSERVE)
        page.evaluate(PREPARE,{"id":"inertia","dist":90,"charge":2})
        fire=page.locator("#fire")
        assert fire.is_visible()
        fire.tap()
        page.wait_for_function("qa.cues.some(f=>f.style==='b259Basic')")
        page.wait_for_function("me.actionLock<=0")
        page.locator("#touchSkill2").tap()
        page.wait_for_function("qa.cues.some(f=>f.style==='b259Reverse')")
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        screenshot(page,directory,f"fold7-{name}")
        context.close()
        print(f"Fold7 {name} {width}x{height}: touch basic and E", flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--browser",default="/usr/bin/chromium")
    parser.add_argument("--reference",type=Path)
    parser.add_argument("--screenshots",type=Path)
    args=parser.parse_args()
    if args.screenshots:
        args.screenshots.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as playwright:
        browser=playwright.chromium.launch(executable_path=args.browser)
        sources=[(ROOT,"after")]
        if args.reference:
            sources.insert(0,(args.reference,"before"))
        for root,label in sources:
            with serve(root) as url:
                page=browser.new_page(viewport={"width":1280,"height":800})
                errors=[]
                page.on("pageerror",lambda error: errors.append(str(error)))
                for hero in HEROES:
                    page.goto(url)
                    select_hero(page,hero)
                    page.evaluate(OBSERVE)
                    if label=="after":
                        live_cases(page,hero)
                    capture_effect(page,hero,label,args.screenshots)
                    evidence(page,hero,label,args.screenshots)
                assert not errors,errors
                page.close()
                if label=="after":
                    touch_cases(browser,url,args.screenshots)
        browser.close()


if __name__=="__main__":
    main()

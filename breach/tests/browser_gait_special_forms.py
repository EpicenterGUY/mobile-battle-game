"""B296 vs isolated gait candidate: fixed-step actual Canvas special-form evidence.

Fixtures set existing form states; this is not a skill activation or device test.
Compare physical trajectories exactly; screenshots are evidence, not automatic art approval.
"""
import argparse
import json
from pathlib import Path
from base64 import b64decode
from io import BytesIO
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, screenshot, select_hero

CASES = (("forge","forgeFrame"), ("inertia","inertiaBike"),
         ("ballast","ballastBeast"), ("popo","beast"),
         ("switchback","precision"), ("switchback","burst"))
PROBE = """({prepare,id,form,side,low})=>{
 elapsed=20;paused=true;clearInput();reduceMotion=low;visualDensity=low?2:0;
 eval(prepare)({id,dist:960});
 platforms=[{x:0,y:750,w:W}];walls=[];actors=[me];
 const a=me; a.x=a.px=W*.5;a.arrivalAt=-100;a.walk=0;
 a.angle=side===1?0:Math.PI;syncFacing(a);a.moveFace=side;
 a.locomotion=makeLocomotion(a);
 let pet=null;
 if(form==='ballastBeast'){
  pet=b651Summon(a,'beast',{x:a.x,y:a.y-22},12);
  if(!pet)throw Error('summon fixture');
  Object.assign(pet,{surface:platforms[0],face:side,walk:0,next:elapsed+.55,pending:null,hits:0,manualUntil:0});
  if(!b266CanMount(a,pet))throw Error('mount eligibility');
 }
 if(['forgeFrame','inertiaBike','ballastBeast'].includes(form)){
  if(!b651Enter(a,form,12))throw Error('form fixture '+form);
 }else if(form==='beast'){b132State(a).until=elapsed+10;b132State(a).n=3;}
 else a.b46Burst=form==='burst';
 const active=()=>form==='beast'?b133Beast(a):id==='switchback'?(!!a.b46Burst===(form==='burst')):b651Mode(a)?.id===form;
 if(!active())throw Error('inactive form');
 const saved=ctx,canvas=document.createElement('canvas');canvas.width=260;canvas.height=210;
 const scratch=canvas.getContext('2d'),rows=[],frames=[];
 let air=false,landed=false;
 // 3.8 seconds: stable idle, forward, retreat, abrupt turn, moving jump/landing, settle.
 const phases=[['idle',0,side,48],['forward',side,side,60],['retreat',-side,side,72],
  ['reverse',side,-side,60],['jump',side,-side,156],['settle',0,-side,60]];
 for(const [name,m,f,steps] of phases){
  a.angle=f===1?0:Math.PI;syncFacing(a);
  for(let j=0;j<steps;j++){
   elapsed+=STEP;physics(a,STEP,m,name==='jump'&&j===0,false);
   b651Update(a,STEP);b437rUpdate(a,STEP);
   if(!active())throw Error('form lost '+form+' '+name);
   if(pet&&(pet.x!==a.x||pet.y!==a.y-22))throw Error('mount detached');
   if(name==='jump'&&!a.ground)air=true;
   if(name==='jump'&&air&&a.ground)landed=true;
   if(j%6!==5)continue;
   const row={phase:name,step:j,x:a.x,y:a.y,vx:a.vx,vy:a.vy,ground:a.ground,
    face:a.face,walk:a.walk,form,pet:pet?[pet.x,pet.y]:null};
   if([a.x,a.y,a.vx,a.vy,a.walk].some(v=>!Number.isFinite(v)))throw Error('nonfinite physics');
   rows.push(row);
   ctx=scratch;scratch.clearRect(0,0,260,210);scratch.save();
   try{scratch.translate(130-a.x,155-a.y);drawActor(a,1);}
   finally{scratch.restore();ctx=saved;}
   frames.push(canvas.toDataURL('image/png').split(',')[1]);
  }
 }
 if(!air||!landed||!a.ground)throw Error('jump/landing coverage '+form);
 if(form==='beast')b132State(a).until=0;
 else if(id!=='switchback'&&!b651Exit(a,'test'))throw Error('form exit');
 else if(id==='switchback')a.b46Burst=!a.b46Burst;
 if(active())throw Error('form remained after exit');
 return {rows,frames};
}"""

def capture(browser, root):
    results={}
    with serve(root) as url, browser.new_context(viewport={"width":1280,"height":800}) as context:
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda error:errors.append(str(error)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page,39)
        page.evaluate(OBSERVE)
        page.evaluate("window.qaManualFrames=true")
        roster=page.evaluate("HERO.map(h=>h.id)")
        for hero,form in CASES:
            assert hero in roster, (hero,roster)
            for side in (-1,1):
                for low in (False,True):
                    key=(hero,form,side,low)
                    results[key]=page.evaluate(PROBE,dict(prepare=PREPARE,id=hero,form=form,side=side,low=low))
                    assert not errors,errors
            print("Captured",hero,form,flush=True)
    return results

def image(encoded):
    im=Image.open(BytesIO(b64decode(encoded))).convert("RGBA")
    assert im.getbbox(), "empty render"
    bg=Image.new("RGBA",im.size,"#1b2938")
    bg.alpha_composite(im)
    return bg.convert("RGB")

def capture_activation(browser, out):
    cases = (
        ("forge", 8, "KeyQ", "b653Frame(me)"),
        ("inertia", 38, "KeyZ", "b652Mounted(me)"),
        ("popo", 64, "KeyQ", "b133Beast(me)"),
        ("switchback", 39, "ShiftLeft", "me.b46Burst && !b289MorphTime(me)"),
    )
    with serve(ROOT) as url:
        for hero, index, key, active in cases:
            with browser.new_context(viewport={"width":1280,"height":800}) as context:
                page=context.new_page()
                errors=[]
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(url)
                select_hero(page,index)
                page.evaluate(OBSERVE)
                page.evaluate(PREPARE,{"id":hero,"dist":210})
                # Supply prerequisites while leaving form activation and motion to user input.
                page.evaluate("""() => {
                  elapsed=40;me.level=10;me.ult=100;me.ultLock=0;
                  if(me.hero===64)b132State(me).n=1;
                  clearInput();platforms=[{x:0,y:750,w:W}];
                }""")
                page.keyboard.press(key)
                page.wait_for_function(active,timeout=3000)
                screenshot(page,out,f"{hero}-activated",world=True)
                page.keyboard.down("KeyD")
                try:
                    page.wait_for_function("me.vx>80",timeout=1800)
                    screenshot(page,out,f"{hero}-moving",world=True)
                    page.keyboard.press("KeyW")
                    page.wait_for_function("!me.ground && me.vy<0",timeout=1800)
                    screenshot(page,out,f"{hero}-rising",world=True)
                    page.wait_for_function("me.ground",timeout=2200)
                finally:
                    page.keyboard.up("KeyD")
                assert page.evaluate(active),hero
                screenshot(page,out,f"{hero}-landed",world=True)
                assert not errors,errors
                print(hero,"actual form activation, movement, jump and landing",flush=True)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    mode=p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--reference",type=Path)
    mode.add_argument("--activation",action="store_true",help="actual inputs and full-world rendering")
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path="/usr/bin/chromium")
        try:
            if args.activation:
                capture_activation(browser,args.out)
                return
            base=capture(browser,args.reference)
            trial=capture(browser,ROOT)
        finally:
            browser.close()
    assert base.keys()==trial.keys() and len(trial)==24
    report=[]
    for key,new in trial.items():
        old=base[key]
        assert old["rows"]==new["rows"], ("physical trajectory changed",key)
        hero,form,side,low=key
        name=f"{hero}-{form}-{side}-{'low' if low else 'normal'}"
        changed=0;boards=[]
        for i,(a,b,row) in enumerate(zip(old["frames"],new["frames"],new["rows"],strict=True)):
            left,right=image(a),image(b)
            changed+=left.tobytes()!=right.tobytes()
            board=Image.new("RGB",(520,234),"#182533")
            board.paste(left,(0,24));board.paste(right,(260,24))
            d=ImageDraw.Draw(board)
            d.text((6,5),f"B296 | {row['phase']} {i}",fill="white")
            d.text((266,5),f"Trial | {row['phase']} {i}",fill="white")
            boards.append(board)
        assert len(boards)==76,(name,len(boards))
        boards[0].save(args.out/f"{name}.gif",save_all=True,append_images=boards[1:],duration=50,loop=0)
        for phase in ("idle","forward","retreat","reverse","jump","settle"):
            idx=[i for i,row in enumerate(new["rows"]) if row["phase"]==phase]
            boards[idx[len(idx)//2]].save(args.out/f"{name}-{phase}.png")
        report.append({"case":name,"frames":len(boards),"changed_canvas_frames":changed,
                       "physical_trajectory_equal":True,"form_and_landing":True})
    (args.out/"comparison.json").write_text(json.dumps(report,indent=2)+"\n")
    print("24 matched form/side/quality cases, 1824 paired frames; visual approval remains separate",flush=True)

if __name__=="__main__":
    main()

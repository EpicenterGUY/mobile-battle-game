"""Capture full strides through the live game renderer on matching B293/B294 surfaces."""

import argparse
import json
import math
from base64 import b64decode
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

HEROES = {"switchback": 39, "switchback-burst": 39, "trigon": 41,
          "orbit": 14, "aurora": 17, "vantage": 12}
TARGETS = ("switchback", "switchback-burst", "trigon")
DIRECTIONS = ("right", "left", "back-right", "back-left")
VIEW = {"width": 1280, "height": 800}

CAPTURE = """({prepare,name,scenario,images,low})=>{
 const id=name==='switchback-burst'?'switchback':name;
 eval(prepare)({id,dist:960,transcend:true});
 elapsed=12;paused=true;reduceMotion=low;clearInput();mouse.active=true;
 platforms=[{x:0,y:750,w:W},{x:250,y:580,w:460}];
 const a=me;actors=[a];a.x=a.px=1550;a.arrivalAt=-100;
 a.b46Burst=name==='switchback-burst';a.walk=0;
 const matched=scenario!=='live'&&scenario!=='drop';
 const dir=scenario.endsWith('left')?-1:1, facing=(scenario.startsWith('back')?-1:1)*dir;
 a.angle=facing===1?0:Math.PI;syncFacing(a);a.moveFace=dir;a.locomotion=makeLocomotion(a);
 if(matched){a.vx=dir*220;a.gait=1;a.retreatPose=facing!==dir?1:0;}
 if(scenario==='drop'){a.x=a.px=475;a.y=a.py=580;}
 const frames=[],footprints=[],upper=[],drawLeg=drawSilhouetteLeg,begin= b170BeginArms;
 const oldFire=fire,receipts=[];
 drawSilhouetteLeg=function(actor,x,y,k,p,color,far){
  if(actor===a)footprints.push({x,y,kx:k.x,ky:k.y,fx:p.x,fy:p.y,sole:p.boot.soleY,foot:p.boot.f,far});
  return drawLeg.apply(this,arguments);
 };
 b170BeginArms=function(actor,rig,preview){
  if(actor===a){
   const ar=armPresentation(actor,rig);
   upper.push([rig.ox,rig.oy,rig.angle,ar.rear.x,ar.rear.y,ar.front.x,ar.front.y]);
  }
  return begin.apply(this,arguments);
 };
 fire=function(actor,...rest){
  const value=oldFire.call(this,actor,...rest);
  const s=shots.at(-1);
  if(s?.a===a)receipts.push({x:s.launchX,y:s.launchY});
  return value;
 };
 const c=document.createElement('canvas'),g=c.getContext('2d');c.width=164;c.height=99;
 const crop=()=>{
  g.fillStyle='#182837';g.fillRect(0,0,c.width,c.height);
  g.drawImage(cv,Math.round(((a.x-camX)*scale-c.width/2)*dpr),
    Math.round(((a.y-camY)*scale-c.height+18)*dpr),c.width*dpr,c.height*dpr,
    0,0,c.width,c.height);
  return c.toDataURL().split(',')[1];
 };
 try{
  for(let f=0;f<(matched?86:scenario==='drop'?70:215);f++){
   const heading=facing===1?0:Math.PI;
   let angle=heading;
   keys.clear();edges.clear();
   if(scenario==='live'){
    if(f>=7&&f<73)keys.add('d');
    if(f>=73&&f<149)keys.add('a');
    if(f>=159)keys.add('d');
    angle=f<84?0:Math.PI;
    if(f>=24&&f<57)angle=Math.sin((f-24)*.17)*1.48;
    firing=f>=20&&f<105;
    if(f===108&&a.hero===39){a.ammo=2;edges.add('r');}
    if(f===140&&a.hero===39)edges.add('shift');
    if(f===173)edges.add('space');
    if(f===183&&a.hero!==39)edges.add('shift');
   }
   if(scenario==='drop'){if(f===8)keys.add('s');if(f>=13)keys.add('d');}
   for(let i=0;i<4;i++){
    if(matched){
     const style=b651Motion(a),m=dir*220/(b66m1Speed(HERO[a.hero],style)*style.speed);
     elapsed+=STEP;physics(a,STEP,m,false,false);
    }else{
     mouse.x=(a.x+Math.cos(angle)*155-camX)*scale;
     mouse.y=(a.y+bodyPose(a).sh+Math.sin(angle)*155-camY)*scale;
     tick(STEP);
    }
   }
   b437rUpdate(a,STEP*4);
   if(!images){
    drawActor(a,1);
   }else{
    camX=a.x-vw/scale*.5;camY=a.y-vh/scale*.69;shake=0;render(1,0);
   }
   const legs=footprints.splice(0), pose=upper.splice(0).at(-1);
   frames.push({legs,pose,walk:a.walk,x:a.x,y:a.y,vx:a.vx,vy:a.vy,ground:a.ground,
    face:a.face,angle:a.angle,load:a.reload,morph:a.hero===39&&!!b289MorphTime(a),
    burst:a.b46Burst,cast:a.castTime>0?a.castKind:-1,shots:receipts.length,
    image:images?crop():null});
  }
 }finally{
  drawSilhouetteLeg=drawLeg;b170BeginArms=begin;fire=oldFire;firing=false;clearInput();
 }
 return frames;
}"""


def sequence(page, name, scenario, capture=False, low=False):
    return page.evaluate(CAPTURE, {"prepare": PREPARE, "name": name, "scenario": scenario,
                                   "images": capture, "low": low})


def cycles(rows):
    return sum((right["walk"] - left["walk"]) % math.tau
               for left, right in zip(rows, rows[1:])) / math.tau


def gait_metrics(rows, travelled=1):
    assert all(len(r["legs"]) == 2 for r in rows), "actual render must paint both legs"
    order = [r["legs"][1]["fx"] - r["legs"][0]["fx"] for r in rows]
    side = [1 if x > 1.5 else -1 if x < -1.5 else 0 for x in order]
    side = [x for x in side if x]
    contact = [[r["legs"][i]["sole"] for r in rows] for i in (0, 1)]
    drift = []
    for before, after in zip(rows, rows[1:]):
        for i in (0, 1):
            old, new = before["legs"][i], after["legs"][i]
            if max(abs(old["sole"]), abs(new["sole"])) < .02:
                drift.append(travelled*(after["x"]+new["fx"]-before["x"]-old["fx"]))
    return {"cycles": round(cycles(rows), 2),
            "crossings": sum(x != y for x, y in zip(side, side[1:])),
            "order": [round(min(order), 2), round(max(order), 2)],
            "swing": [-round(min(x), 2) for x in contact],
            "contact": [sum(abs(y)<.02 for y in x) for x in contact],
            "plant_drift": round(sum(abs(x) for x in drift)/max(1,len(drift)), 2)}


def check_geometry(rows, name):
    for row in rows:
        legs = row["legs"]
        assert len(legs) == 2 and [l["far"] for l in legs] == [True, False], (name, row)
        assert legs[0]["x"] == legs[1]["x"] and legs[0]["y"] == legs[1]["y"], (name, legs)
        for l in legs:
            assert l["y"] < l["ky"] < l["fy"], (name, l)
            assert math.hypot(l["fx"]-l["x"], l["fy"]-l["y"]) < 28, (name,l)
            if row["ground"]:
                assert l["sole"] <= 0.01, (name, l)
        if row["ground"] and abs(row["vx"]) > 120:
            assert any(abs(leg["sole"]) < .03 for leg in legs), (name, row)


def screen_roster(page):
    # Check actual paint across a full phase grid. This is a candidate screen,
    # separate from the driven footage and contact checks above.
    return page.evaluate("""prepare=>{
     const setup=eval(prepare),paint=drawSilhouetteLeg,scratch=document.createElement('canvas').getContext('2d');
     const savedCtx=ctx;
     let feet=[];
     ctx=scratch;
     drawSilhouetteLeg=function(a,x,y,k,p,c,far){
      if(a===me)feet.push(p.x);
      return paint.apply(this,arguments);
     };
     try{
      return HERO.map(h=>{
       const order=[];
       for(const face of [1,-1]){
        setup({id:h.id});actors=[me];
        me.angle=face===1?0:Math.PI;syncFacing(me);
        me.vx=220;me.moveFace=1;me.gait=1;me.retreatPose=face===1?0:1;
        me.readyPose=1;me.locomotion=makeLocomotion(me);me.arrivalAt=-100;
        const samples=[];
        for(let i=0;i<24;i++){
         me.walk=i*TAU/24;feet=[];
         b437rUpdate(me,STEP);drawActor(me,1);
         if(feet.length===2)samples.push(feet[1]-feet[0]);
        }
        order.push(samples.length===24?{
         min:Math.min(...samples),max:Math.max(...samples)
        }:null);
       }
       return {hero:h.id,forward:order[0],backward:order[1]};
      });
     }finally{ctx=savedCtx;drawSilhouetteLeg=paint;}
    }""", PREPARE)


def run(browser, root, label, out):
    captures, log = {}, {}
    baseline = label == "B293"
    with serve(root) as url, browser.new_context(viewport=VIEW) as context:
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page, 39)
        page.evaluate(OBSERVE)
        page.evaluate("window.qaManualFrames=true")
        for name in HEROES:
            log[name] = {}
            directions = DIRECTIONS if name in TARGETS else ("right", "back-right")
            for scenario in (*directions, "live", *(("drop",) if name in TARGETS else ())):
                images = bool(out and scenario in ("right", "back-right", "live"))
                rows = sequence(page, name, scenario, images)
                if scenario in DIRECTIONS:
                    assert all(abs(abs(r["vx"])-220)<.01 for r in rows), (name, scenario)
                    metrics = gait_metrics(rows, -1 if scenario.endswith("left") else 1)
                    assert metrics["cycles"] >= 2 and min(metrics["contact"])>8, (name, scenario, metrics)
                    if name in TARGETS:
                        check_geometry(rows, name)
                        for row in rows:
                            for l in row["legs"]:
                                turn=(l["kx"]-l["x"])*(l["fy"]-l["y"])-(l["ky"]-l["y"])*(l["fx"]-l["x"])
                                assert turn*l["foot"] >= -.01, (name, scenario, l)
                        assert (metrics["crossings"] == 0 if baseline else metrics["crossings"] >= 4), (
                            name, scenario, metrics)
                    log[name][scenario] = metrics
                if scenario=="live":
                    for key, part in (("native-right", rows[17:73]),("native-left", rows[87:149])):
                        metrics = gait_metrics(part, -1 if key.endswith("left") else 1)
                        metrics["speed"] = round(sum(abs(r["vx"]) for r in part)/len(part), 1)
                        log[name][key] = metrics
                        if name in TARGETS and not baseline:
                            assert metrics["cycles"] >= 2 and metrics["crossings"] >= 4, (name, key, metrics)
                if scenario=="live" and name in TARGETS:
                    assert rows[0]["vx"]==0 and max(r["vx"] for r in rows)>175
                    assert min(r["vx"] for r in rows)<-135 and rows[-1]["shots"]>=2
                    assert any(r["angle"]>1.35 for r in rows[24:57]) and min(r["angle"] for r in rows[24:57])< -1.35
                    assert any(not r["ground"] and r["vy"] < -100 for r in rows)
                    assert any(not r["ground"] and r["vy"] > 100 for r in rows)
                    assert rows[-1]["ground"] and rows[-1]["vx"]>100
                    if name.startswith("switchback"):
                        assert any(r["load"]>0 for r in rows) and any(r["morph"] for r in rows)
                    else:
                        assert any(r["cast"]==0 for r in rows)
                    check_geometry(rows, name)
                if scenario=="drop":
                    assert any(not r["ground"] and r["vy"]>100 for r in rows)
                    assert rows[-1]["ground"] and rows[-1]["vx"]>100
                captures[name, scenario] = rows
            if name in TARGETS:
                rows=sequence(page,name,"back-right",low=True)
                metrics=gait_metrics(rows)
                check_geometry(rows,name)
                assert (metrics["crossings"]==0 if baseline else metrics["crossings"]>=4), (name,metrics)
                log[name]["low-back-right"]=metrics
            print(label, name, json.dumps(log[name]), flush=True)
        if not baseline:
            log["roster-screen"] = screen_roster(page)
            assert len(log["roster-screen"])==70
        assert not errors, errors
    return captures, log


def prepare_strip(rows, labels, suffix, index):
    tiles = []
    for r, label in zip(rows, labels, strict=True):
        im = Image.open(BytesIO(b64decode(r[index]["image"]))).convert("RGB")
        if suffix == "legs":
            im = im.crop((43,39,121,89))
        zoom=4 if suffix=="legs" else 2
        im = im.resize((im.width*zoom,im.height*zoom), Image.Resampling.NEAREST)
        tiles.append((im, label))
    w,h=tiles[0][0].size
    board=Image.new("RGB",(w*min(3,len(tiles)),(h+21)*math.ceil(len(tiles)/3)),"#172938")
    ink=ImageDraw.Draw(board)
    for i,(im,label) in enumerate(tiles):
        x=(i%3)*w;y=(i//3)*(h+21)
        board.paste(im,(x,y+21));ink.text((x+5,y+3),label,fill="#f3f7ff")
    return board


def save_images(out, old, new):
    for case in ("right","back-right","live"):
        names=list(TARGETS) if case!="right" else list(HEROES)
        for name in names:
            if not old[name,case][0]["image"]:
                continue
            rows=[old[name,case],new[name,case]]
            for suffix in ("full","legs"):
                frames=[prepare_strip(rows,[f"B293 {name}",f"B294 {name}"],suffix,i)
                        for i in range(len(rows[0]))]
                frames[10].save(out/f"{name}-{case}-{suffix}.png")
                if name in TARGETS:
                    frames[0].save(out/f"{name}-{case}-{suffix}.gif",save_all=True,
                                   append_images=frames[1:],duration=33,loop=0)
        order=["switchback","trigon","orbit","aurora","vantage"]
        tag = {"right":"220-right","back-right":"220-back","live":"game-speed"}[case]
        for suffix in ("full","legs"):
            rows=[new[name,case] for name in order]
            frames=[prepare_strip(rows,order,suffix,i) for i in range(len(rows[0]))]
            frames[10].save(out/f"five-operatives-{tag}-{suffix}.png")
            frames[0].save(out/f"five-operatives-{tag}-{suffix}.gif",save_all=True,
                           append_images=frames[1:],duration=33,loop=0)


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--reference",type=Path,required=True)
    cli.add_argument("--out",type=Path)
    args=cli.parse_args()
    if args.out:
        args.out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as playwright:
        browser=playwright.chromium.launch(executable_path="/usr/bin/chromium")
        old, old_log=run(browser,args.reference,"B293",args.out)
        new, new_log=run(browser,ROOT,"B294",args.out)
        for name in TARGETS:
            for case in DIRECTIONS:
                for b293,b294 in zip(old[name,case],new[name,case],strict=True):
                    assert all(abs(x-y)<1e-6 for x,y in zip(b293["pose"],b294["pose"],strict=True)), (name,case)
        for name in ("orbit","aurora","vantage"):
            for case in ("right","back-right"):
                assert all(x["legs"]==y["legs"] for x,y in zip(old[name,case],new[name,case],strict=True)), (name,case)
        browser.close()
    if args.out:
        save_images(args.out,old,new)
        (args.out/"gait-metrics.json").write_text(json.dumps({"B293":old_log,"B294":new_log},indent=2))
    print("Matched actual upper rigs and unchanged comparison characters",flush=True)


if __name__=="__main__":
    main()

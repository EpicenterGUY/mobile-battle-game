"""Render actual actor motion sequences for human review, not automatic visual approval."""
import argparse
import base64
import io
import json
import math
from collections import Counter
from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

HEROES=("reaper","orbit","aurora","rampart","caliber","tecton","quiver","glyph")
ACTIONS=("basic","shift","e","q")
FRAMES=(0,4,10,18,30,48,72,100,144)
SIZE=(300,240)
RUN="""({prepare,id,side,action,frames})=>{
 const origRandom=Math.random;let state=2026;
 Math.random=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state/4294967296;};
 try{
  elapsed=35;paused=true;clearInput();
  eval(prepare)({id,side,dist:120,charge:3});
  const a=me,b=actors[1];
  platforms=[{x:0,y:750,w:W}];
  a.level=10;a.ultLock=0;a.arrivalAt=-100;
  a.angle=side===1?0:Math.PI;syncFacing(a);
  a.qaCastPoint={x:b.x,y:b.y-28};
  for(const t of actors)t.locomotion=makeLocomotion(t);
  // Popo's Q requires starlight as well as the ultimate meter.
  // Prove the empty-resource gate, then seed one legal resource for the capture.
  let fixture='base';
  if(id==='popo'&&action==='q'){
   const z=b132State(a);
   if(z.n!==0||b133Beast(a)||b133QInput(a))throw Error('Popo empty-resource gate');
   const meter=a.ult;
   if(skill(a,2)||a.ult!==meter||b133Beast(a))throw Error('Popo empty-resource cast accepted');
   z.n=1;fixture='popo-one-starlight';
   if(!b133QInput(a))throw Error('Popo legal-resource gate');
  }
  const canvas=document.createElement('canvas');canvas.width=300;canvas.height=240;
  const scratch=canvas.getContext('2d'),rows=[];
  const paint=(frame)=>{
   scratch.setTransform(1,0,0,1,0,0);
   scratch.fillStyle='#182635';scratch.fillRect(0,0,300,240);
   scratch.strokeStyle='#64748b';scratch.beginPath();scratch.moveTo(0,205);scratch.lineTo(300,205);scratch.stroke();
   const saved=ctx;qa.poses.length=0;ctx=scratch;ctx.save();
   try{ctx.translate(150,205);ctx.scale(2,2);ctx.translate(-a.x,-a.y);drawActor(a,1);}
   finally{ctx.restore();ctx=saved;}
   rows.push({frame,seconds:frame<0?null:frame*STEP,image:canvas.toDataURL().split(',')[1],
      actor:{x:a.x,y:a.y,angle:a.angle,face:a.face,ground:a.ground,cast:a.castKind,attack:a.attack,castTime:a.castTime},
      poses:qa.poses.map(p=>({coordinates:p.coordinates,linked:p.linked,grip:p.grip,supportFree:p.supportFree,reload:p.reload}))});
  };
  paint(-1);
  const accepted=!!(action==='basic'?basic(a):skill(a,{shift:0,e:1,q:2}[action]));
  if(fixture==='popo-one-starlight'&&(!accepted||!b133Beast(a)||b132State(a).n!==0))throw Error('Popo transform outcome');
  if(accepted)for(let n=0;n<=frames.at(-1);n++){
    if(n){clearInput();tick(STEP);}
    if(frames.includes(n))paint(n);
  }
  return {build:BREACH_BUILD,id,side,action,fixture,accepted,step:STEP,rows};
 }finally{Math.random=origRandom;}
}"""


def classify(row):
    if not row["poses"]:
        return "no-observed-arm"
    for p in row["poses"]:
        if len(p["coordinates"])!=4 or any(type(v) not in (int,float) or not math.isfinite(v) for v in p["coordinates"]):
            return "invalid-arm-coordinate"
        if p["linked"] and (type(p["grip"]) not in (int,float) or not math.isfinite(p["grip"]) or p["grip"]<0):
            return "invalid-linked-grip"
    if any(p["linked"] and p["grip"]>=0.25 for p in row["poses"]):
        return "linked-grip-review"
    return "observed-not-approved"


def classification_self_test():
    pose={"coordinates":[1,2,3,4],"linked":True,"grip":0.1}
    assert classify({"poses":[pose]})=="observed-not-approved"
    assert classify({"poses":[{**pose,"grip":0.25}]})=="linked-grip-review"
    assert classify({"poses":[{**pose,"linked":False,"grip":None}]})=="observed-not-approved"
    assert classify({"poses":[{**pose,"grip":None}]})=="invalid-linked-grip"
    assert classify({"poses":[]})=="no-observed-arm"


def save_case(data,out):
    images=[]
    for row in data["rows"]:
        image=Image.open(io.BytesIO(base64.b64decode(row.pop("image")))).convert("RGB")
        if image.size!=SIZE:
            raise ValueError("unexpected frame dimensions")
        row["status"]=classify(row)
        images.append(image)
    columns=5
    sheet=Image.new("RGB",(columns*300,((len(images)+columns-1)//columns)*268),"#101b26")
    draw=ImageDraw.Draw(sheet)
    for i,(image,row) in enumerate(zip(images,data["rows"])):
        x=i%columns*300;y=i//columns*268
        sheet.paste(image,(x,y+28))
        time="before" if row["frame"]<0 else f'{row["seconds"]:.3f}s'
        draw.text((x+5,y+7),f'{data["id"]} {data["action"]} {data["side"]:+d} {time}',fill="white")
    name=f'{data["id"]}-{data["action"]}-{data["side"]:+d}.png'
    sheet.save(out/name)
    data["sheet"]=name
    return data


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--hero",action="append")
    p.add_argument("--late",action="store_true",help="display slots 51–70")
    p.add_argument("--all",action="store_true")
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    classification_self_test()
    if sum((bool(a.hero),a.late,a.all))>1:
        p.error("choose one roster selection")
    order=json.loads((ROOT/"breach/standards/roster-order.json").read_text(encoding="utf-8"))["order"]
    roster=[hero for _,hero in order]
    ids=roster if a.all else roster[50:70] if a.late else a.hero or HEROES
    if len(roster)!=70 or len(set(roster))!=70 or len(set(ids))!=len(ids) or not set(ids)<=set(roster):
        p.error("invalid roster selection")
    a.out.mkdir(parents=True,exist_ok=True)
    cases=[]
    with serve(ROOT) as url,sync_playwright() as pw,pw.chromium.launch(executable_path="/usr/bin/chromium") as browser:
        for hero in ids:
            with browser.new_context(viewport={"width":1280,"height":800},service_workers="block") as context:
                page=context.new_page();errors=[]
                page.on("pageerror",lambda e:errors.append(str(e)))
                page.add_init_script(FREEZE_LOOP);page.goto(url)
                select_hero(page,roster.index(hero))
                page.evaluate(OBSERVE);page.evaluate("window.qaManualFrames=true")
                for side in (1,-1):
                    for action in ACTIONS:
                        data=page.evaluate(RUN,dict(prepare=PREPARE,id=hero,side=side,action=action,frames=FRAMES))
                        if errors:raise RuntimeError(str(errors))
                        expected=1+len(FRAMES) if data["accepted"] else 1
                        if len(data["rows"])!=expected:raise ValueError("frame coverage mismatch")
                        cases.append(save_case(data,a.out))
    counts=Counter(row["status"] for c in cases for row in c["rows"])
    review_queue=[]
    for hero in ids:
        own=[c for c in cases if c["id"]==hero]
        flags=[{"side":c["side"],"action":c["action"],"sheet":c["sheet"],
                "frames":[r["frame"] for r in c["rows"] if r["status"]!="observed-not-approved"],
                "accepted":c["accepted"]} for c in own
               if not c["accepted"] or any(r["status"]!="observed-not-approved" for r in c["rows"])]
        if flags:review_queue.append({"hero":hero,"cases":flags})
    report={"review_queue":review_queue,"builds":sorted(set(c["build"] for c in cases)),"heroes":list(ids),"cases":len(cases),
            "accepted":sum(c["accepted"] for c in cases),"rejected":[[c["id"],c["side"],c["action"]] for c in cases if not c["accepted"]],
            "frames":sum(len(c["rows"]) for c in cases),"status_counts":dict(counts),"rows":cases,
            "limits":"Actor-local renderer crop, fixed direction and base loadout at level 10; nine post-action sample times through 144 ticks. No FX or world displacement assessment; rejected casts need tailored fixtures. Linked support contact >=0.25px is a review flag, not automatic failure. Human review required for naturalness."}
    (a.out/"report.json").write_text(json.dumps(report,ensure_ascii=False,allow_nan=False,indent=2),encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k!="rows"},ensure_ascii=False))
    if not report["accepted"] or any(k.startswith("invalid") for k in counts):
        raise RuntimeError("no accepted action or invalid observed geometry")


if __name__=="__main__":
    main()

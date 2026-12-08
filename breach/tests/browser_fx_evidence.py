"""Collect real combat FX frames and cast evidence, without assigning quality grades."""
import argparse
import base64
import io
import json
from collections import Counter
from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import ROOT, OBSERVE, PREPARE, select_hero

DEFAULT=("rupture","seraph","rivet","morrow","monolith","popo","quiver","glyph")
ACTIONS=("shift","e","q")
FRAMES=(0,12,29,48,72,120,180,240)
SIZE=(640,400)
RUN="""({prepare,id,side,action,frames})=>{
 const random=Math.random;let seed=2026;
 Math.random=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;};
 try{
  elapsed=35;paused=true;clearInput();
  eval(prepare)({id,side,dist:120,charge:3});
  const a=me,b=actors[1],ally=actors[2];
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
  const camera={x:clamp((a.x+b.x)/2-vw/scale*.5,0,Math.max(0,W-vw/scale)),y:a.y-vh/scale*.73};
  const rows=[],kinds=new Set(),styles=new Set(),types=new Set();
  const hp0=b.hp,ally0=ally.hp;
  const observe=()=>{
   for(const f of fx){
    if(typeof f.kind==='string')kinds.add(f.kind);
    if(typeof f.style==='string')styles.add(f.style);
    if(typeof f.type==='string')types.add(f.type);
   }
  };
  const paint=frame=>{
   camX=camera.x;camY=camera.y;shake=0;
   render(1,0);
   const pic=document.createElement('canvas');pic.width=640;pic.height=400;
   pic.getContext('2d').drawImage(cv,0,0,640,400);
   rows.push({frame,seconds:frame<0?null:frame*STEP,image:pic.toDataURL().split(',')[1],
     caster:[a.x,a.y,a.hp],target:[b.x,b.y,b.hp],ally:[ally.x,ally.y,ally.hp],
     projectiles:shots.length,fields:heroFields.length,active_fx:fx.length,
     ult:a.ult,cool:[...a.cool]});
  };
  paint(-1);
  const accepted=!!skill(a,{shift:0,e:1,q:2}[action]);
  if(fixture==='popo-one-starlight'&&(!accepted||!b133Beast(a)||b132State(a).n!==0))throw Error('Popo transform outcome');
  observe();
  if(accepted)for(let n=0;n<=frames.at(-1);n++){
   if(n){clearInput();tick(STEP);}
   observe();
   if(frames.includes(n))paint(n);
  }
  return {build:BREACH_BUILD,id,side,action,fixture,accepted,step:STEP,rows,
   fx_kinds:[...kinds].sort(),fx_styles:[...styles].sort(),fx_types:[...types].sort(),
   cues:[...new Set(qa.cues.map(c=>c.style).filter(x=>typeof x==='string'))].sort(),
   target_hp_delta:b.hp-hp0,ally_hp_delta:ally.hp-ally0};
 }finally{Math.random=random;}
}"""


def save_case(case,out):
    expected=[-1,*FRAMES] if case["accepted"] else [-1]
    if [r["frame"] for r in case["rows"]]!=expected:
        raise ValueError("unexpected sample coverage")
    columns=3
    sheet=Image.new("RGB",(columns*SIZE[0],((len(expected)+columns-1)//columns)*430),"#101b26")
    draw=ImageDraw.Draw(sheet)
    for i,row in enumerate(case["rows"]):
        image=Image.open(io.BytesIO(base64.b64decode(row.pop("image")))).convert("RGB")
        if image.size!=SIZE:
            raise ValueError("unexpected image dimensions")
        x=i%columns*SIZE[0];y=i//columns*430
        sheet.paste(image,(x,y+30))
        label="before" if row["frame"]<0 else f'{row["seconds"]:.3f}s'
        draw.text((x+8,y+8),f'{case["id"]} {case["action"]} {case["side"]:+d} {label}',fill="white")
    name=f'{case["id"]}-{case["action"]}-{case["side"]:+d}.png'
    sheet.save(out/name)
    case["sheet"]=name
    return case


def summarize(cases):
    keys=[(c["id"],c["action"],c["side"]) for c in cases]
    if len(keys)!=len(set(keys)):
        raise ValueError("duplicate cases")
    return {"cases":len(cases),"accepted":sum(c["accepted"] for c in cases),
        "frames":sum(len(c["rows"]) for c in cases),
        "rejected":[list(k) for k,c in zip(keys,cases) if not c["accepted"]],
        "cue_observation_counts":dict(Counter("cue-observed" if c["cues"] else "no-observed-cue" for c in cases if c["accepted"])),
        "limits":"PC, base form at level 10, fixed flat fixture and camera, sample window only. Rejected casts need tailored fixtures. Counts include all observed scene FX, not ownership-isolated effects, and are not a measure of visual quality. HP deltas are net changes, not damage attribution. No audio, human PvP or visual approval."}


def self_test():
    c={"id":"a","action":"e","side":1,"accepted":True,"rows":[{},{}],"cues":[]}
    r=summarize([c,{**c,"side":-1,"accepted":False,"rows":[{}]}])
    assert r["accepted"]==1 and r["frames"]==3 and r["rejected"]==[["a","e",-1]]
    assert r["cue_observation_counts"]=={"no-observed-cue":1}
    try:summarize([c,c])
    except ValueError:pass
    else:raise AssertionError("duplicate accepted")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--hero",action="append")
    p.add_argument("--late",action="store_true")
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args();self_test()
    if a.hero and a.late:p.error("choose explicit heroes or late roster")
    order=json.loads((ROOT/"breach/standards/roster-order.json").read_text(encoding="utf-8"))["order"]
    roster=[h for _,h in order]
    ids=roster[50:70] if a.late else a.hero or DEFAULT
    if len(roster)!=70 or len(set(roster))!=70 or len(ids)!=len(set(ids)) or not set(ids)<=set(roster):
        p.error("invalid roster selection")
    a.out.mkdir(parents=True,exist_ok=True)
    cases=[]
    with serve(ROOT) as url,sync_playwright() as pw,pw.chromium.launch(executable_path="/usr/bin/chromium") as browser:
        for hero in ids:
            with browser.new_context(viewport={"width":1280,"height":800},service_workers="block") as context:
                page=context.new_page();errors=[]
                page.on("pageerror",lambda e:errors.append(str(e)))
                page.add_init_script(FREEZE_LOOP);page.goto(url)
                select_hero(page,roster.index(hero));page.evaluate(OBSERVE)
                page.evaluate("window.qaManualFrames=true")
                for side in (1,-1):
                    for action in ACTIONS:
                        c=page.evaluate(RUN,dict(prepare=PREPARE,id=hero,side=side,action=action,frames=FRAMES))
                        if errors:raise RuntimeError(str(errors))
                        cases.append(save_case(c,a.out))
    report={"builds":sorted(set(c["build"] for c in cases)),"heroes":list(ids),**summarize(cases),"rows":cases}
    (a.out/"report.json").write_text(json.dumps(report,ensure_ascii=False,allow_nan=False,indent=2),encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k!="rows"},ensure_ascii=False))
    if not report["accepted"]:raise RuntimeError("no accepted cast")


if __name__=="__main__":
    main()

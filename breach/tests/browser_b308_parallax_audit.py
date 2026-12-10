"""B308: Parallax skill audit on the live renderer (no runtime change).

Answers three questions with painted frames and the real simulation:
  1. Is the observed target marked on screen (owner view and enemy view)?
  2. How does the crossing reward read at 0 deg, the minimum valid angle and a wide angle?
  3. How do the three E variants differ at launch, impact and on the observation window?

  python breach/tests/browser_b308_parallax_audit.py --out /tmp/b308-audit [--width 360]
"""
import argparse
from base64 import b64decode
from io import BytesIO
import json
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

PROBE = """({prepare,side,low})=>{
 const setup=eval(prepare),out={observe:[],cross:[],e:[]};
 const ok=(v,label)=>{if(!v)throw Error(label);};
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750||platforms.some(p=>p.y===y&&x>p.x&&x<p.x+p.w),vx:0,vy:0,knock:0});
 const reset=(variants=[0,0],extra=[])=>{
  elapsed=35;clearInput();setup({id:'parallax',side,dist:80,transcend:true});
  platforms=[{x:0,y:750,w:W},...extra];walls=[];reduceMotion=low;visualDensity=low?2:0;
  const [a,b,c]=actors;a.level=10;a.ultLock=0;a.arrivalAt=-100;a.mutations=variants;
  b.dummy=true;b.hp=2000;b.protect=0;c.hp=maxHP(c);place(c,a.x-side*400);
  return [a,b];
 };
 const aimAt=(a,t)=>Math.atan2(t.y-28-(a.y-28),t.x-a.x);
 const tickAt=(a,ang)=>{clearInput();mouse.active=true;mouse.x=(a.x+Math.cos(ang)*150-camX)*scale;mouse.y=(a.y-28+Math.sin(ang)*150-camY)*scale;tick(STEP);};
 const cast=(a,k,dir)=>{a.angle=dir;syncFacing(a);ok(skill(a,k),'skill '+k);};
 const tile=document.createElement('canvas'),tc=tile.getContext('2d');
 // Frame the shooter and the target together in world units, same framing at every viewport.
 const frame=(a,b,view,label)=>{
  // Never wider than the viewport; impact frames keep the target fully in view.
  const ww=Math.min(Math.abs(a.x-b.x)+180,vw/scale*.98),hit=/impact|claims/.test(label);
  const mx=hit?b.x-Math.sign(b.x-a.x)*(ww/2-90):(a.x+b.x)/2,my=Math.max(a.y,b.y);
  camX=mx-vw*.5/scale;camY=my-vh*.62/scale;shake=0;
  const keep=me;me=view;try{render(1,STEP);}finally{me=keep;}
  const k=cv.width/vw*scale,wh=190+Math.abs(a.y-b.y);
  tile.width=Math.round(ww*2);tile.height=Math.round(wh*2);
  tc.imageSmoothingEnabled=false;tc.fillStyle='#182638';tc.fillRect(0,0,tile.width,tile.height);
  tc.drawImage(cv,cv.width*.5-ww/2*k,cv.height*.62-(wh-40)*k,ww*k,wh*k,0,0,tile.width,tile.height);
  return {label,image:tile.toDataURL().split(',')[1]};
 };
 // Everything owned by Parallax that is alive and drawn near the target: candidate target-side marks.
 const marks=(a,b)=>fx.filter(f=>f.owner===a.id&&f.life>0&&Math.hypot((f.x??0)-b.x,(f.y??0)-(b.y-28))<60).map(f=>({style:f.style||f.kind,life:+f.life.toFixed(3)}));
 // 1. Observation hit and the recast window, owner and enemy view.
 {
  const [a,b]=reset();place(b,a.x+side*300);
  cast(a,0,aimAt(a,b));
  let hitAt=null;const log=[];
  for(let i=0;i<240;i++){
   tickAt(a,aimAt(a,b));
   const w=a.b56Window,t=w?.gunToken,live=!!(w&&w.kind==='parallaxSecond'&&w.until>elapsed);
   if(t?.parallax&&hitAt===null)hitAt=i;
   const at=hitAt===null?null:i-hitAt;
   if([0,12,60,150].includes(at)){
    log.push({t:+(at*STEP).toFixed(3),window:live,left:live?+(w.until-elapsed).toFixed(2):0,ready:b56Ready(a,0),
     marks:marks(a,b),status:currentStatus(a)});
    out.observe.push(frame(a,b,a,`owner +${(at*STEP).toFixed(2)}s`),frame(a,b,b,`enemy +${(at*STEP).toFixed(2)}s`));
   }
   if(at!==null&&at>150)break;
  }
  ok(hitAt!==null,'observation hit');
  out.observeLog=log;out.windowLength=B56_RULES[51].window;
 }
 // 2. Recast from the same perch, the minimum valid crossing and a wide crossing.
 for(const [kind,rise,dist] of [['same 0deg',0,300],['min ~8deg',45,300],['wide ~27deg',125,240],['tier2 ~40deg',200,240]]){
  const [a,b]=reset([0,0],[]);place(b,a.x+side*dist);
  cast(a,0,aimAt(a,b));
  for(let i=0;i<40;i++)tickAt(a,aimAt(a,b));
  ok(a.b56Window?.gunToken?.parallax?.target===b,'observed '+kind);
  if(rise){platforms.push({x:a.x-30,y:750-rise,w:60});place(a,a.x,750-rise);}
  const charge=tenthCharge(a),hp=b.hp,dir=aimAt(a,b);
  cast(a,0,dir);
  const shot=shots.at(-1),obs=shot.b307Parallax;ok(obs,'recast carries observation '+kind);
  const turn=Math.abs(Math.atan2(Math.sin(Math.atan2(shot.vy,shot.vx)-shot.b307Parallax.angle),Math.cos(Math.atan2(shot.vy,shot.vx)-shot.b307Parallax.angle)));
  let crossAt=null,cueLife=null,cueR=null;const shotsAt=[];
  for(let i=0;i<48;i++){
   simulateShots(STEP);tick(STEP);
   const c=fx.find(f=>f.owner===a.id&&f.style==='b307ParallaxCross'&&f.life>0);
   if(c&&crossAt===null){crossAt=i;cueLife=c.max??c.life;cueR=c.r;}
   if(crossAt!==null&&[0,6,14,26].includes(i-crossAt)||crossAt===null&&[2,8].includes(i))shotsAt.push(frame(a,b,a,`${kind} +${((i-(crossAt??0))*STEP).toFixed(2)}s`));
  }
  out.cross.push({kind,turnDeg:+(turn*180/Math.PI).toFixed(1),moved:Math.hypot(shot.launchX-obs.x,shot.launchY-obs.y).toFixed(0),
   charge:[charge,tenthCharge(a)],damage:hp-b.hp,cue:crossAt!==null,cueLife,cueR,frames:shotsAt});
 }
 // 3. E variants with two range charges, real launch and impact at 520.
 for(const v of [0,1,2]){
  const [a,b]=reset([0,v]);place(b,a.x+side*520);
  tenthGain(a);tenthGain(a);
  // Open an observation window first so the variant's window rule is visible.
  cast(a,0,aimAt(a,b));for(let i=0;i<40;i++)tickAt(a,aimAt(a,b));
  const before=b.hp,winBefore=!!(a.b56Window?.kind==='parallaxSecond'&&a.b56Window.until>elapsed),untilBefore=a.b56Window?.until,charge=tenthCharge(a);
  a.cool[1]=0;cast(a,1,aimAt(a,b));
  const shot=shots.at(-1),frames=[frame(a,b,a,`E v${v} launch`)];
  let impact=null;
  for(let i=0;i<40;i++){simulateShots(STEP);tick(STEP);if(impact===null&&b.hp<before){impact=i;frames.push(frame(a,b,a,`E v${v} impact`),frame(a,b,b,`E v${v} impact (enemy)`));}}
  const w=a.b56Window;
  out.e.push({variant:['range','heavy','stride'][v],charge,damage:before-b.hp,
   pierce:shot.pierce??null,speedBuff:+(a.auxSpeedT||0).toFixed(2),
   windowBefore:winBefore,windowAfter:!!(w?.kind==='parallaxSecond'&&w.until>elapsed),untilChanged:w?.until!==untilBefore,
   cues:[...new Set(fx.filter(f=>f.owner===a.id).map(f=>f.style).filter(Boolean))],frames});
 }

 // 4. B308 counterplay and E roles (also run on the baseline: it shows what the old rule did).
 out.extra=[];
 const obsReady=(a,b)=>{cast(a,0,aimAt(a,b));for(let i=0;i<40;i++)tickAt(a,aimAt(a,b));return a.b56Window?.gunToken?.parallax;};
 {
  // Cover between the first observation point and the target breaks the observation.
  const [a,b]=reset();place(b,a.x+side*300);const p=obsReady(a,b);
  walls=[{x:a.x+side*150-5,y:620,w:10,h:130,hp:500,team:b.team,id:91}];
  const frames=[];let broke=null;
  for(let i=0;i<40;i++){tickAt(a,aimAt(a,b));if(p?.broken&&broke===null)broke=i;if([2,(broke??99)+2,30].includes(i))frames.push(frame(a,b,b,'cover +'+(i*STEP).toFixed(2)+'s (enemy view)'));}
  const charge=tenthCharge(a);walls=[];
  if(b56Ready(a,0)){platforms.push({x:a.x-30,y:625,w:60});place(a,a.x,625);cast(a,0,aimAt(a,b));for(let i=0;i<30;i++){simulateShots(STEP);tick(STEP);}}
  out.extra.push({kind:'cover-break',broken:!!p?.broken,brokeAfter:broke===null?null:+(broke*STEP).toFixed(3),recastCharge:[charge,tenthCharge(a)],frames});
 }
 {
  // Heavy E against an observed target behind one cover piece.
  for(const v of [1,0]){
   const [a,b]=reset([0,v]);place(b,a.x+side*300);obsReady(a,b);
   walls=[{x:a.x+side*150-5,y:620,w:10,h:130,hp:500,team:b.team,id:92}];
   const before=b.hp;a.cool[1]=0;cast(a,1,aimAt(a,b));const frames=[frame(a,b,a,`E v${v} at cover`)];
   for(let i=0;i<30;i++){simulateShots(STEP);tick(STEP);if(i===3)frames.push(frame(a,b,a,`E v${v} +${(i*STEP).toFixed(2)}s`));}
   out.extra.push({kind:'cover-E v'+v,damage:before-b.hp,wallHP:walls[0]?.hp,breachCue:!!fx.find(f=>f.owner===a.id&&f.style==='b308ParallaxBreach'),frames});
  }
 }
 {
  // Range E claims a crossing on the observed target from a new perch.
  const [a,b]=reset([0,0]);place(b,a.x+side*240);obsReady(a,b);
  platforms.push({x:a.x-30,y:625,w:60});place(a,a.x,625);
  const charge=tenthCharge(a);a.cool[1]=0;cast(a,1,aimAt(a,b));const spent=tenthCharge(a),frames=[];let cue=null;
  for(let i=0;i<30;i++){simulateShots(STEP);tick(STEP);const c=fx.find(f=>f.owner===a.id&&f.style==='b307ParallaxCross'&&f.life>0);if(c&&!cue){cue=c;frames.push(frame(a,b,a,'range E claims crossing'),frame(a,b,b,'range E claims crossing (enemy)'));}}
  out.extra.push({kind:'range-E-claim',charge:[charge,spent,tenthCharge(a)],cue:!!cue,tier:cue?.art?.tier??null,frames});
 }
 {
  // Triangulate (tier 2), then a short-range E (under 450) on the same target.
  for(const tri of [false,true]){
   const [a,b]=reset([0,0]);place(b,a.x+side*240);obsReady(a,b);
   if(tri){platforms.push({x:a.x-30,y:550,w:60});place(a,a.x,550);cast(a,0,aimAt(a,b));for(let i=0;i<30;i++){simulateShots(STEP);tick(STEP);}platforms.pop();place(a,a.x,750);for(let i=0;i<40;i++)tickAt(a,aimAt(a,b));}
   else a.b56Window=null;
   const triState=!!b.b308Tri,before=b.hp,frames=[frame(a,b,b,(tri?'triangulated':'plain')+' target mark (enemy)')];
   a.cool[1]=0;cast(a,1,aimAt(a,b));
   for(let i=0;i<30;i++){simulateShots(STEP);tick(STEP);if(i===4)frames.push(frame(a,b,a,(tri?'triangulated':'plain')+' short E impact'));}
   out.extra.push({kind:'short-E '+(tri?'triangulated':'plain'),triBefore:triState,damage:before-b.hp,frames});
  }
 }
 return out;
}"""


def sheet(path, frames, title):
    tiles = [(f['label'], Image.open(BytesIO(b64decode(f['image']))).convert('RGB')) for f in frames]
    width = max(t.width for _, t in tiles)
    canvas = Image.new('RGB', (width * 2, 24 + ((len(tiles) + 1) // 2) * (max(t.height for _, t in tiles) + 18)), '#10161f')
    draw = ImageDraw.Draw(canvas)
    draw.text((6, 6), title, fill='#ffd27a')
    h = max(t.height for _, t in tiles) + 18
    for i, (label, tile) in enumerate(tiles):
        x, y = (i % 2) * width, 24 + (i // 2) * h
        canvas.paste(tile, (x, y + 16))
        draw.text((x + 4, y + 2), label, fill='white')
    canvas.save(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--width', type=int, default=1280, choices=(1280, 360, 656))
    parser.add_argument('--side', type=int, default=1, choices=(1, -1))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    height = {1280: 800, 360: 840, 656: 728}[args.width]
    mobile = args.width != 1280
    with sync_playwright() as playwright, playwright.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(args.root) as url, browser.new_context(viewport={'width': args.width, 'height': height},
                                                      is_mobile=mobile, has_touch=mobile) as context:
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, 51)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            result = page.evaluate(PROBE, dict(prepare=PREPARE, side=args.side, low=mobile))
            assert not errors, errors
    tag = f'{args.width}{args.side:+d}'
    sheet(args.out / f'observe-{tag}.png', result['observe'], f'Parallax observation window, owner vs enemy view ({tag})')
    sheet(args.out / f'cross-{tag}.png', [f for c in result['cross'] for f in c['frames']], f'Parallax recast crossing ({tag})')
    sheet(args.out / f'e-variants-{tag}.png', [f for e in result['e'] for f in e['frames']], f'Parallax E variants ({tag})')
    sheet(args.out / f'counterplay-{tag}.png', [f for e in result['extra'] for f in e['frames']], f'Parallax cover break, heavy breach, range claim, triangulation ({tag})')
    for e in result['extra']:
        e.pop('frames')
    for c in result['cross']:
        c.pop('frames')
    for e in result['e']:
        e.pop('frames')
    result.pop('observe')
    (args.out / f'audit-{tag}.json').write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()

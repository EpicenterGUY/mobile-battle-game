"""Tecton C-FX same-condition frame capture (presentation check only).

usage: python3 breach/tools/cfx/capture_frames.py <root> <tag> [low] [ticks e.g. 1,5,15] [skills e.g. -1,0,1,2] --out <dir>
  <root>  a checkout whose breach/index.html is served (use a `git worktree` for the BEFORE commit, the working tree for AFTER)
  skills  -1 basic, 0 SHIFT(S), 1 E (3 charges), 2 Q (3 charges)
env: VW/VH/DPR set the viewport (Fold cover 915x412 @2.625; default 1280x800 @2). Writes <out>/<tag>.png and <tag>.pkl.
Two passive dummies stand at +70 and +118 px; damage is printed so before/after can be compared (must be identical).
"""
import sys,json,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tests'))
from io import BytesIO
from base64 import b64decode
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, select_hero
OUT=sys.argv[sys.argv.index('--out')+1] if '--out' in sys.argv else '.'
if '--out' in sys.argv:
    i=sys.argv.index('--out'); del sys.argv[i:i+2]
root,tag=sys.argv[1],sys.argv[2]; low=len(sys.argv)>3 and sys.argv[3]=='low'
TICKS=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else [1,3,5,8,11,15,20,26,34,44,56,70]
KS=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [-1,0,1,2]
JS="""({prepare,k,ticks,low})=>{
 eval(prepare)({id:'tecton',dist:80});elapsed=12;paused=true;clearInput();mouse.active=true;platforms=[{x:0,y:750,w:W}];
 reduceMotion=!!low;visualDensity=low?2:visualDensity;
 const a=me;a.arrivalAt=-100;let foes=actors.filter(x=>x!==a&&x.team!==a.team);
 while(foes.length<2){const e=make(0,foes[0].team,a.x+500);resetIdentity(e);e.y=e.py=750;e.ground=true;actors.push(e);foes=actors.filter(x=>x!==a&&x.team!==a.team);}
 for(const b of actors)if(b!==a){b.dummy=true;b.hp=2000;}
 for(const b of foes.slice(2))b.x=b.px=a.x+1400;
 const place=()=>{foes[0].x=foes[0].px=a.x+70;foes[1].x=foes[1].px=a.x+118;for(const b of foes.slice(0,2)){b.y=b.py=750;b.vx=b.vy=0;b.protect=0;}};
 place();a.face=1;a.angle=0;syncFacing(a);
 if(k===2||k===1){for(let i=0;i<3;i++)tenthGain(a);}
 const c=document.createElement('canvas'),g=c.getContext('2d');c.width=340*dpr;c.height=210*dpr;
 const shot=()=>{camX=a.x-vw/scale*.5+60;camY=a.y-vh/scale*.62;shake=0;render(1,0);g.fillStyle='#14202b';g.fillRect(0,0,c.width,c.height);g.drawImage(cv,Math.round(((a.x-camX)*scale-110)*dpr),Math.round(((a.y-camY)*scale-150)*dpr),340*dpr,210*dpr,0,0,c.width,c.height);return c.toDataURL().split(',')[1];};
 const out=[];const hp0=foes.slice(0,2).map(b=>b.hp);
 mouse.x=(a.x+150-camX)*scale;mouse.y=(a.y-28-camY)*scale;
 try{
  if(k<0){firing=true;}else{a.cool[k]=0;a.castTime=0;skill(a,k);}
  for(let t=0;t<=ticks.at(-1);t++){place();tick(STEP);if(t===2)firing=false;if(ticks.includes(t))out.push({t,img:shot()});}
 }finally{firing=false;}
 return {frames:out,dmg:foes.slice(0,2).map((b,i)=>+(hp0[i]-b.hp).toFixed(1))};
}"""
rows=[]
with sync_playwright() as p, serve(root) as url:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':int(__import__('os').environ.get('VW','1280')),'height':int(__import__('os').environ.get('VH','800'))},device_scale_factor=float(__import__('os').environ.get('DPR','2'))); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:150])); pg.add_init_script(FREEZE_LOOP); pg.goto(url); select_hero(pg,39); pg.evaluate(OBSERVE); pg.evaluate("window.qaManualFrames=true")
    for k,name in [x for x in ((-1,'B'),(0,'S'),(1,'E3'),(2,'Q3')) if x[0] in KS]:
        r=pg.evaluate(JS,{'prepare':PREPARE,'k':k,'ticks':TICKS,'low':low})
        rows.append((name,r)); print(tag,name,'damage',r['dmg'])
    print('errors',errs[:2]); b.close()
W,H=680,420
sh=Image.new('RGB',(W*len(TICKS),(H+16)*len(rows)),'#0c1218'); d=ImageDraw.Draw(sh)
y=0
for name,r in rows:
    for i,f in enumerate(r['frames']):
        sh.paste(Image.open(BytesIO(b64decode(f['img']))).convert('RGB'),(i*W,y+16)); d.text((i*W+4,y+2),f"{tag} {name} t{f['t']} (2x)",fill='white')
    y+=H+16
sh.save(f'{OUT}/{tag}.png'); print(sh.size)
import os,pickle
pickle.dump([(n,[(f['t'],f['img']) for f in r['frames']]) for n,r in rows],open(f'{OUT}/{tag}.pkl','wb'))

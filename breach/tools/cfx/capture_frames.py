"""Tecton C-FX same-condition frame capture (presentation check only).

usage: python3 breach/tools/cfx/capture_frames.py <root> <tag> [normal|low|density] [ticks e.g. 1,5,15] [skills e.g. -1,0,1,2] --out <dir>
  <root>  a checkout whose breach/index.html is served (use a `git worktree` for the BEFORE commit, the working tree for AFTER)
  skills  -1 basic, 0 SHIFT(S), 1 E (3 charges), 2 Q (3 charges)
env: VW/VH/DPR set the viewport (Fold cover 915x412 @2.625; default 1280x800 @2). Writes <out>/<tag>.png and <tag>.pkl.
--timeline: -1 = before input, 0 = immediately after skill(), 1 = after one 1/120 s step. Also writes pose and combat samples.
--native: also use --timeline. Capture the uncropped game canvas at its actual pixel dimensions.
--movie: use JPEG for consecutive crops, with 120 source frames per second. TOUCH=1 enables mobile emulation.
low enables reduced motion, density forces low FX quality alone. Long sequences (>18) skip the contact sheet.
Two passive dummies stand at +70 and +118 px; damage is printed so before/after can be compared (must be identical).
"""
import sys,json,os,shutil,pickle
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
native='--native' in sys.argv
movie='--movie' in sys.argv
if native: sys.argv.remove('--native')
if movie: sys.argv.remove('--movie')
timeline='--timeline' in sys.argv
if timeline: sys.argv.remove('--timeline')
if (native or movie) and (not timeline or (native and movie)):
    sys.exit('Use --timeline and choose either --native or --movie.')
root,tag=sys.argv[1],sys.argv[2]; low=len(sys.argv)>3 and sys.argv[3]=='low'
TICKS=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else [1,3,5,8,11,15,20,26,34,44,56,70]
KS=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [-1,0,1,2]
JS="""({prepare,k,ticks,low,timeline,densityOnly,native,movie})=>{
 if(timeline)Math.random=()=>.37;
 eval(prepare)({id:'tecton',dist:80});elapsed=12;paused=true;clearInput();mouse.active=true;platforms=[{x:0,y:750,w:W}];
 reduceMotion=!!low;
 if(densityOnly)b124zPerf.level=2;
 visualDensity=low||densityOnly?2:visualDensity;

 const a=me;a.arrivalAt=-100;let foes=actors.filter(x=>x!==a&&x.team!==a.team);
 while(foes.length<2){const e=make(0,foes[0].team,a.x+500);resetIdentity(e);e.y=e.py=750;e.ground=true;actors.push(e);foes=actors.filter(x=>x!==a&&x.team!==a.team);}
 for(const b of actors)if(b!==a){b.dummy=true;b.hp=2000;}
 for(const b of foes.slice(2))b.x=b.px=a.x+1400;
 const place=()=>{foes[0].x=foes[0].px=a.x+70;foes[1].x=foes[1].px=a.x+118;for(const b of foes.slice(0,2)){b.y=b.py=750;b.vx=b.vy=0;b.protect=0;}};
 place();a.face=1;a.angle=0;syncFacing(a);
 if(k===2||k===1){for(let i=0;i<3;i++)tenthGain(a);}
 const c=document.createElement('canvas'),g=c.getContext('2d');c.width=340*dpr;c.height=210*dpr;
 let rig=null;
 const begin=b170BeginArms;
 if(timeline)b170BeginArms=function(actor,p){if(actor===a)rig=p;return begin.apply(this,arguments);};
 let lastTick=0;
 const shot=t=>{camX=a.x-vw/scale*.5+60;camY=a.y-vh/scale*.62;shake=0;
  if(timeline)paused=false;
  try{render(1,timeline?Math.max(0,t-lastTick)*STEP:0);}finally{paused=true;}
  if(timeline)lastTick=Math.max(0,t);
  if(native)return cv.toDataURL().split(',')[1];
  g.fillStyle='#14202b';g.fillRect(0,0,c.width,c.height);if(timeline){
  const w=440*scale*dpr,h=222*scale*dpr;
  if(c.width!==Math.round(w)||c.height!==Math.round(h)){c.width=Math.round(w);c.height=Math.round(h);}
  g.drawImage(cv,Math.round((a.x-camX-190)*scale*dpr),Math.round((a.y-camY-165)*scale*dpr),c.width,c.height,0,0,c.width,c.height);
 }else g.drawImage(cv,Math.round(((a.x-camX)*scale-110)*dpr),Math.round(((a.y-camY)*scale-150)*dpr),340*dpr,210*dpr,0,0,c.width,c.height);return (movie?c.toDataURL('image/jpeg',.96):c.toDataURL()).split(',')[1];};
 const out=[];const hp0=foes.slice(0,2).map(b=>b.hp);
 mouse.x=(a.x+150-camX)*scale;mouse.y=(a.y-28-camY)*scale;
 const sample=t=>{
  if(!ticks.includes(t))return;
  const img=shot(t);
  if(!timeline){out.push({t,img});return;}
  const p=rig,tip=p.point(p.def.tip),edge=p.point(p.def.tip,7);
  const arms=armPresentation(a,p),grip=['rear','front'].map(key=>{
   const g=p.point(...p.def[key]);return Math.hypot(g.x-arms[key].x,g.y-arms[key].y);
  });
  const cues=fx.filter(f=>f.owner===a.id||f.damageTarget!==undefined).map(f=>[f.kind,f.style,f.k,f.r,f.text]);
  out.push({t,img,cues,edge:[edge.x,edge.y],grip,sh:p.sh,lean:p.body.lean,def:p.def,tip:[tip.x,tip.y],pitch:Math.atan2(p.uy,p.ux*p.flip),rear:p.rear,front:p.front,
   track:p.b655b,elapsed,density:visualDensity,reduced:reduceMotion,cast:a.castTime,hp:foes.slice(0,2).map(b=>b.hp),charge:tenthCharge(a),pos:[a.x,a.y],ult:a.ult,attack:a.attack,slow:foes[0].slow,cool:[...a.cool],ammo:a.ammo});
 };
 try{
  if(timeline)sample(-1);
  if(k<0){firing=true;}else{a.cool[k]=0;a.castTime=0;skill(a,k);}
  if(timeline)sample(0);
  for(let t=timeline?1:0;t<=ticks.at(-1);t++){place();tick(STEP);if(t===(timeline?3:2))firing=false;sample(t);}
 }finally{b170BeginArms=begin;firing=false;}
 return {frames:out,dmg:foes.slice(0,2).map((b,i)=>+(hp0[i]-b.hp).toFixed(1))};
}"""
rows=[]
with sync_playwright() as p, serve(root) as url:
    b=p.chromium.launch(executable_path=os.getenv('CHROMIUM') or shutil.which('chromium') or '/opt/pw-browsers/chromium',args=['--no-sandbox'])
    touch=os.getenv('TOUCH')=='1'
    pg=b.new_page(is_mobile=touch,has_touch=touch,viewport={'width':int(__import__('os').environ.get('VW','1280')),'height':int(__import__('os').environ.get('VH','800'))},device_scale_factor=float(__import__('os').environ.get('DPR','2'))); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:150])); pg.add_init_script(FREEZE_LOOP); pg.goto(url); select_hero(pg,39); pg.evaluate(OBSERVE); pg.evaluate("window.qaManualFrames=true")
    for k,name in [x for x in ((-1,'B'),(0,'S'),(1,'E3'),(2,'Q3')) if x[0] in KS]:
        r=pg.evaluate(JS,{'prepare':PREPARE,'k':k,'ticks':TICKS,'low':low,'timeline':timeline,'native':native,'movie':movie,'densityOnly':sys.argv[3:4]==['density']})
        rows.append((name,r)); print(tag,name,'damage',r['dmg'])
    print('errors',errs[:2]); b.close()
if timeline:
    with open(f'{OUT}/{tag}.json','w') as log:
        json.dump({n:[{k:v for k,v in f.items() if k!='img'} for f in r['frames']] for n,r in rows},log)
with open(f'{OUT}/{tag}.pkl','wb') as out:
    pickle.dump([(n,[(f['t'],f['img']) for f in r['frames']]) for n,r in rows],out)
if errs: sys.exit('page errors')
if native or movie or len(TICKS)>18: sys.exit(0)
W,H=Image.open(BytesIO(b64decode(rows[0][1]['frames'][0]['img']))).size
sh=Image.new('RGB',(W*len(TICKS),(H+16)*len(rows)),'#0c1218'); d=ImageDraw.Draw(sh)
y=0
for name,r in rows:
    for i,f in enumerate(r['frames']):
        sh.paste(Image.open(BytesIO(b64decode(f['img']))).convert('RGB'),(i*W,y+16)); d.text((i*W+4,y+2),f"{tag} {name} t{f['t']}",fill='white')
    y+=H+16
sh.save(f'{OUT}/{tag}.png'); print(sh.size)

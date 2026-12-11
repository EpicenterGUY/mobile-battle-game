"""B312 motion survey: does each hero's basic attack / S / E / Q effect change SHAPE over time, or only fade? (diagnostic)

Owner feedback (B312): "apart from the reworked heroes, effects are static overall". Real engine, same practice scene as
browser_b309_flatness_survey.py (caster, enemy dummy 150 px ahead, 50% ally 90 px behind), 1280x800, normal quality.
Per cast (B = basic attack held 0.2 s, S, E, Q) it samples ticks 2, 6, ..., 66 (every 1/30 s for 0.55 s) and paints
twice per sample: once without effects/projectiles (base) and once with them (damage numbers and team contact edges
removed, persistent fields and characters identical in both), so the difference is the effect layer only. The
difference is downsampled to a 160x100 grid.

  shape  - mean (1 - cosine similarity) between consecutive effect grids. A pure alpha fade scales the grid and keeps
           the cosine at 1, so fade-only effects score ~0 however they fade; moving, unfolding, rotating, flying or
           breaking effects score high.
  iou    - mean (1 - IoU) of the self-normalised masks (cells >= 25% of that frame's peak) between consecutive samples.
  shift  - mean centroid travel per sample (grid cells, 1 cell = 8 screen px).
  fade   - True when the effect is visible in >= 3 samples, shape < 0.06 and iou < 0.25 (it only fades).

B312c split of SHAPE change from POSITION shake (owner: "too much shaking"). With --every 2 the layer is also sampled
every 2 ticks (1/60 s, one display frame); shape/iou/shift above still use the 1/30 s samples so values stay comparable.
  form   - shape change after aligning the two grids on their centroids (translation removed): pure shape change.
  jitter - position SHAKE: mean distance (screen px) between the layer centroid and its 5-frame moving average (+-2
           frames, 1/60 s each). Smooth one-way motion, even when it decelerates, follows its own average and scores
           low; 1-2 frame back-and-forth shake does not and scores high.
  accel  - mean |second difference| of the centroid between frames (px): counts any change of speed, smooth or not.
  shake  - back-and-forth only: for consecutive frame velocities pointing against each other, the smaller of the two
           speeds (px/frame), averaged over frames. One-way motion of any speed scores 0. This is the shake gate
           (layer level; repeats of the same effect overlap here).
  ishake - the same back-and-forth measure per EFFECT INSTANCE: each effect the cast created (up to 8) is painted alone
           every frame and its own centroid tracked, so overlapping repeats (a new swing starting while the last one
           settles) do not count as shake.
  vshake - ishake counting only VISIBLE reversals (both frame speeds >= 2 px; below that the 8 px grid's sub-cell
           sampling noise dominates). Gate: candidate vshake <= public B311 vshake + 0.15 px/frame per cast.
  --full   (B312d) the per-instance centroid is taken from the full-resolution canvas instead of the 160x100 grid. On the grid
           a thin line moving through the 8 px cells aliases into 2-6 px back-and-forth centroid steps (e.g. Vector S: grid
           track 627 -> 624 -> 627 while the full-resolution track of the same frames rises 623.5 -> 629.3 -> 632.8), so the
           grid counted motion itself as shake. Compare reference and candidate with the same setting.
  imove  - mean one-way speed of those instances (px/frame): motion that is alive but not shaking scores imove > 0 with
           ishake ~ 0.
  --cap '{"hit":0}' overrides fields of the runtime motion caps (B312M_CAP and B312M_LOW) for diagnosis only.
  rev    - centroid direction reversals (consecutive frame velocities pointing against each other, both > 2 px/frame).
  turn   - mean |second difference| of the layer's principal-axis angle in degrees (only when the layer is elongated),
           i.e. rotation wobble.

  python breach/tests/browser_b312_motion_survey.py --out <dir> [--root <checkout>] [--only 1,2,3 display numbers]
"""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

SURVEY = """({prepare,id,every,full})=>{
 const setup=eval(prepare),slug=HERO[id].id,out={id,slug,ko:HERO[id].ko,casts:{}};
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 const aimAt=(a,p)=>{mouse.active=true;mouse.x=(p.x-camX)*scale;mouse.y=(p.y-camY)*scale;};
 const reset=()=>{elapsed=35;clearInput();setup({id:slug,side:1,dist:150,transcend:false});platforms=[{x:0,y:750,w:W}];walls=[];
  reduceMotion=false;
  const [a,b,c]=actors;a.level=5;a.ultLock=0;a.arrivalAt=-100;a.mutations=[0,0];a.cool=[0,0,0,0,0];a.ult=100;
  place(a,W*.45);place(b,a.x+150);b.dummy=true;b.protect=0;b.hp=2000;place(c,a.x-90);c.dummy=true;c.protect=0;c.hp=maxHP(c)*.5;
  for(const x of actors)x.locomotion=makeLocomotion(x);return [a,b,c];};
 const GW=160,GH=100,small=document.createElement('canvas');small.width=GW;small.height=GH;const sc=small.getContext('2d',{willReadFrequently:true});
 const grab=()=>{sc.clearRect(0,0,GW,GH);sc.drawImage(cv,0,0,GW,GH);return sc.getImageData(0,0,GW,GH).data;};
 const FW=cv.width,FH=cv.height,fsc=1280/FW,grabFull=()=>cv.getContext('2d').getImageData(0,0,FW,FH).data;
 const keep=f=>!(f.damageTarget!==undefined||['text','float','hitText','dmg','b88Contact'].includes(f.kind));
 const paint=(a,withFx,only,hi)=>{const saved=me,run=running,F=fx,S=shots;me=a;running=false;fx=only?F.filter(f=>f===only):withFx?F.filter(keep):[];shots=withFx&&!only?S:[];
  try{camX=a.x+60-vw*.5/scale;camY=a.y-50-vh*.6/scale;shake=0;render(1,STEP);}finally{fx=F;shots=S;me=saved;running=run;}return hi?grabFull():grab();};
 const layer=a=>{const b=paint(a,false),f=paint(a,true),v=new Float32Array(GW*GH);for(let i=0;i<GW*GH;i++){const j=i*4;v[i]=Math.abs(f[j]-b[j])+Math.abs(f[j+1]-b[j+1])+Math.abs(f[j+2]-b[j+2]);}return v;};
 const kinds=new Set();
 for(const cast of ['B','S','E','Q']){
  const [a,b]=reset(),p={x:b.x,y:b.y-28};for(let i=0;i<6;i++){clearInput();aimAt(a,p);tick(STEP);}
  if(a.hero===64)b132State(a).n=3;
  const before=new Set(fx),k='SEQ'.indexOf(cast);let ok=true;kinds.clear();
  a.qaCastPoint=p;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);syncFacing(a);
  if(k>=0){a.cool[k]=0;if(k===2){a.ult=100;a.tenthCharge=3;a.tenthUntil=elapsed+8;}ok=!!skill(a,k);}
  const grids=[],energy=[],fine=[],fineE=[],inst=new Map();
  for(let i=0;i<=66;i++){clearInput();aimAt(a,p);if(cast==='B'){firing=i<24;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);}tick(STEP);firing=false;if(i>=1)a.qaCastPoint=null;
   for(const f of fx)if(!before.has(f)&&keep(f))kinds.add(f.style||(f.kind==='b134'?'b134:'+f.type:f.kind));
   if(i>=2&&(i-2)%every===0){const base=paint(a,false),baseHi=full?paint(a,false,null,true):null;
    for(const f of fx)if(!before.has(f)&&keep(f)&&!inst.has(f)&&inst.size<8&&f.kind!=='spark')inst.set(f,[]);
    for(const [f,tr] of inst){if(!fx.includes(f)){tr.push(null);continue;}
     if(full){const g=paint(a,true,f,true);let s=0,sx=0,sy=0;for(let j=0;j<FW*FH;j++){const q=j*4,d=Math.abs(g[q]-baseHi[q])+Math.abs(g[q+1]-baseHi[q+1])+Math.abs(g[q+2]-baseHi[q+2]);if(!d)continue;s+=d;sx+=d*(j%FW);sy+=d*Math.floor(j/FW);}tr.push(s>400*64/(fsc*fsc)?[sx/s*fsc,sy/s*fsc]:null);continue;}
     const g=paint(a,true,f);let s=0,sx=0,sy=0;for(let j=0;j<GW*GH;j++){const q=j*4,d=Math.abs(g[q]-base[q])+Math.abs(g[q+1]-base[q+1])+Math.abs(g[q+2]-base[q+2]);s+=d;sx+=d*(j%GW);sy+=d*Math.floor(j/GW);}tr.push(s>400?[sx/s*8,sy/s*8]:null);}
    const v=layer(a);let e=0;for(const x of v)e+=x;fine.push(v);fineE.push(e);if((i-2)%4===0){grids.push(v);energy.push(e);}}}
  a.qaCastPoint=null;
  const peak=Math.max(...energy),on=energy.map(e=>peak>1500&&e>=peak*.08);
  let shape=0,iou=0,shift=0,n=0;const cen=v=>{let sx=0,sy=0,s=0;for(let i=0;i<v.length;i++){sx+=v[i]*(i%GW);sy+=v[i]*Math.floor(i/GW);s+=v[i];}return [sx/s,sy/s];};
  const mask=v=>{let m=0;for(const x of v)m=Math.max(m,x);return v.map(x=>x>=m*.25?1:0);};
  for(let t=0;t+1<grids.length;t++){if(!on[t]||!on[t+1])continue;const A=grids[t],B=grids[t+1];let d=0,na=0,nb=0;for(let i=0;i<A.length;i++){d+=A[i]*B[i];na+=A[i]*A[i];nb+=B[i]*B[i];}
   shape+=1-d/Math.sqrt(na*nb);const ma=mask(A),mb=mask(B);let I=0,U=0;for(let i=0;i<ma.length;i++){I+=ma[i]&mb[i];U+=ma[i]|mb[i];}iou+=1-I/Math.max(1,U);
   const [x0,y0]=cen(A),[x1,y1]=cen(B);shift+=Math.hypot(x1-x0,y1-y0);n++;}
  const vis=on.filter(Boolean).length;
  let ish=0,vsh=0,imv=0,ni=0;for(const tr of inst.values())for(let t=1;t+1<tr.length;t++){const p0=tr[t-1],p1=tr[t],p2=tr[t+1];if(!p0||!p1||!p2)continue;
   const ux=p1[0]-p0[0],uy=p1[1]-p0[1],wx=p2[0]-p1[0],wy=p2[1]-p1[1];ni++;imv+=Math.hypot(ux,uy);if(ux*wx+uy*wy<0){const m=Math.min(Math.hypot(ux,uy),Math.hypot(wx,wy));ish+=m;if(m>=2)vsh+=m;}}
  const mom=v=>{let s=0,sx=0,sy=0;for(let i=0;i<v.length;i++){s+=v[i];sx+=v[i]*(i%GW);sy+=v[i]*Math.floor(i/GW);}const x=sx/s,y=sy/s;let a=0,b=0,c=0;
   for(let i=0;i<v.length;i++){const dx=i%GW-x,dy=Math.floor(i/GW)-y;a+=v[i]*dx*dx;b+=v[i]*dx*dy;c+=v[i]*dy*dy;}a/=s;b/=s;c/=s;
   const tr=a+c,det=a*c-b*b,l1=tr/2+Math.sqrt(Math.max(0,tr*tr/4-det)),l2=tr/2-Math.sqrt(Math.max(0,tr*tr/4-det));return {x,y,th:.5*Math.atan2(2*b,a-c),el:l2>0?l1/l2:99};};
  const shiftBy=(v,ox,oy)=>{const o=new Float32Array(v.length);for(let y=0;y<GH;y++)for(let x=0;x<GW;x++){const X=x+ox,Y=y+oy;if(X>=0&&X<GW&&Y>=0&&Y<GH)o[Y*GW+X]=v[y*GW+x];}return o;};
  const fpeak=Math.max(...fineE),fon=fineE.map(e=>fpeak>1500&&e>=fpeak*.08),M=fine.map((v,i)=>fon[i]?mom(v):null);
  let form=0,nf=0,jit=0,nh=0,acc=0,nj=0,rev=0,turn=0,nt=0;
  for(let t=2;t+2<M.length;t++){const W5=M.slice(t-2,t+3);if(W5.some(m=>!m))continue;const mx=W5.reduce((s,m)=>s+m.x,0)/5,my=W5.reduce((s,m)=>s+m.y,0)/5;jit+=Math.hypot(M[t].x-mx,M[t].y-my)*8;nh++;}
  for(let t=0;t+1<grids.length;t++){if(!on[t]||!on[t+1])continue;const A=grids[t],B0=grids[t+1],ma=mom(A),mb=mom(B0),B=shiftBy(B0,Math.round(ma.x-mb.x),Math.round(ma.y-mb.y));
   let d=0,na=0,nb=0;for(let i=0;i<A.length;i++){d+=A[i]*B[i];na+=A[i]*A[i];nb+=B[i]*B[i];}if(na>0&&nb>0){form+=1-d/Math.sqrt(na*nb);nf++;}}
  let shake=0;for(let t=1;t+1<M.length;t++){const p0=M[t-1],p1=M[t],p2=M[t+1];if(!p0||!p1||!p2)continue;
   {const ux=p1.x-p0.x,uy=p1.y-p0.y,wx=p2.x-p1.x,wy=p2.y-p1.y;if(ux*wx+uy*wy<0)shake+=Math.min(Math.hypot(ux,uy),Math.hypot(wx,wy))*8;}
   const vx0=p1.x-p0.x,vy0=p1.y-p0.y,vx1=p2.x-p1.x,vy1=p2.y-p1.y;acc+=Math.hypot(vx1-vx0,vy1-vy0)*8;nj++;
   if(vx0*vx1+vy0*vy1<0&&Math.hypot(vx0,vy0)>.25&&Math.hypot(vx1,vy1)>.25)rev++;
   if(p0.el>1.6&&p1.el>1.6&&p2.el>1.6){const w=x=>{while(x>Math.PI/2)x-=Math.PI;while(x<-Math.PI/2)x+=Math.PI;return x;};turn+=Math.abs(w(w(p2.th-p1.th)-w(p1.th-p0.th)))*180/Math.PI;nt++;}}
  out.casts[cast]={ok,visible:vis,shape:n?+(shape/n).toFixed(3):null,iou:n?+(iou/n).toFixed(3):null,shift:n?+(shift/n).toFixed(2):null,
   form:nf?+(form/nf).toFixed(3):null,jitter:nh?+(jit/nh).toFixed(2):null,accel:nj?+(acc/nj).toFixed(2):null,shake:nj?+(shake/nj).toFixed(2):null,ishake:ni?+(ish/ni).toFixed(2):null,vshake:ni?+(vsh/ni).toFixed(2):null,imove:ni?+(imv/ni).toFixed(2):null,instances:inst.size,itracks:[...inst].slice(0,4).map(([f,tr])=>({style:f.style||(f.kind==='b134'?'b134:'+f.type:f.kind),track:tr.map(p=>p&&[+p[0].toFixed(1),+p[1].toFixed(1)])})),track:M.map(m=>m&&[+(m.x*8).toFixed(1),+(m.y*8).toFixed(1)]),rev,turn:nt?+(turn/nt).toFixed(2):null,frames:fon.filter(Boolean).length,
   energy:energy.map(e=>Math.round(e/1000)),styles:[...kinds].sort()};}
 return out;}"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--only', help='comma-separated display numbers (1-70)')
    parser.add_argument('--plan', help='JSON {heroId:{key:plan}} merged into B312M_PLAN (diagnosis only)')
    parser.add_argument('--cap', help='JSON merged into B312M_CAP / B312M_LOW (diagnosis only)')
    parser.add_argument('--every', type=int, default=4, choices=(1, 2, 4), help='fine sampling step in ticks for jitter (2 = one 60 Hz frame)')
    parser.add_argument('--full', action='store_true', help='B312d: per-instance centroids (ishake/vshake/imove/itracks) at full canvas resolution instead of the 8 px grid')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    ids = [int(x) - 1 for x in args.only.split(',')] if args.only else list(range(70))
    rows = []
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(args.root) as url, browser.new_context(viewport={'width': 1280, 'height': 800}) as context:
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, 0)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            if args.cap:
                page.evaluate("c=>{if(typeof B312M_CAP!=='undefined'){Object.assign(B312M_CAP,c);Object.assign(B312M_LOW,c);}}", json.loads(args.cap))
            if args.plan:
                page.evaluate("p=>{for(const [h,v] of Object.entries(p))Object.assign(B312M_PLAN[h]||(B312M_PLAN[h]={}),v);}", json.loads(args.plan))
            for i in ids:
                r = page.evaluate(SURVEY, dict(prepare=PREPARE, id=i, every=args.every, full=args.full))
                for v in r['casts'].values():
                    v['fade'] = bool(v['visible'] >= 3 and v['shape'] is not None and v['shape'] < .06 and v['iou'] < .25)
                rows.append(r)
                print('MOTION', i + 1, r['slug'], *(f"{c}:vis={v['visible']},shape={v['shape']},form={v['form']},shake={v['shake']},ishake={v['ishake']},vshake={v['vshake']},imove={v['imove']},jit={v['jitter']},turn={v['turn']},fade={v['fade']}"
                                                   for c, v in r['casts'].items()), flush=True)
            assert not errors, errors
    name = ('motion-survey-1280' + ('-cap' if args.cap or args.plan else '') + (f'-e{args.every}' if args.every != 4 else '') + ('-full' if args.full else '') + ('' if not args.only else '-' + args.only.replace(',', '-')) + '.json')
    (args.out / name).write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()

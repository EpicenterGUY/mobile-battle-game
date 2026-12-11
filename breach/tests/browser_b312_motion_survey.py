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

  python breach/tests/browser_b312_motion_survey.py --out <dir> [--root <checkout>] [--only 1,2,3 display numbers]
"""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

SURVEY = """({prepare,id})=>{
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
 const keep=f=>!(f.damageTarget!==undefined||['text','float','hitText','dmg','b88Contact'].includes(f.kind));
 const paint=(a,withFx)=>{const saved=me,run=running,F=fx,S=shots;me=a;running=false;fx=withFx?F.filter(keep):[];shots=withFx?S:[];
  try{camX=a.x+60-vw*.5/scale;camY=a.y-50-vh*.6/scale;shake=0;render(1,STEP);}finally{fx=F;shots=S;me=saved;running=run;}return grab();};
 const layer=a=>{const b=paint(a,false),f=paint(a,true),v=new Float32Array(GW*GH);for(let i=0;i<GW*GH;i++){const j=i*4;v[i]=Math.abs(f[j]-b[j])+Math.abs(f[j+1]-b[j+1])+Math.abs(f[j+2]-b[j+2]);}return v;};
 const kinds=new Set();
 for(const cast of ['B','S','E','Q']){
  const [a,b]=reset(),p={x:b.x,y:b.y-28};for(let i=0;i<6;i++){clearInput();aimAt(a,p);tick(STEP);}
  if(a.hero===64)b132State(a).n=3;
  const before=new Set(fx),k='SEQ'.indexOf(cast);let ok=true;kinds.clear();
  a.qaCastPoint=p;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);syncFacing(a);
  if(k>=0){a.cool[k]=0;if(k===2){a.ult=100;a.tenthCharge=3;a.tenthUntil=elapsed+8;}ok=!!skill(a,k);}
  const grids=[],energy=[];
  for(let i=0;i<=66;i++){clearInput();aimAt(a,p);if(cast==='B'){firing=i<24;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);}tick(STEP);firing=false;if(i>=1)a.qaCastPoint=null;
   for(const f of fx)if(!before.has(f)&&keep(f))kinds.add(f.style||(f.kind==='b134'?'b134:'+f.type:f.kind));
   if(i>=2&&(i-2)%4===0){const v=layer(a);let e=0;for(const x of v)e+=x;grids.push(v);energy.push(e);}}
  a.qaCastPoint=null;
  const peak=Math.max(...energy),on=energy.map(e=>peak>1500&&e>=peak*.08);
  let shape=0,iou=0,shift=0,n=0;const cen=v=>{let sx=0,sy=0,s=0;for(let i=0;i<v.length;i++){sx+=v[i]*(i%GW);sy+=v[i]*Math.floor(i/GW);s+=v[i];}return [sx/s,sy/s];};
  const mask=v=>{let m=0;for(const x of v)m=Math.max(m,x);return v.map(x=>x>=m*.25?1:0);};
  for(let t=0;t+1<grids.length;t++){if(!on[t]||!on[t+1])continue;const A=grids[t],B=grids[t+1];let d=0,na=0,nb=0;for(let i=0;i<A.length;i++){d+=A[i]*B[i];na+=A[i]*A[i];nb+=B[i]*B[i];}
   shape+=1-d/Math.sqrt(na*nb);const ma=mask(A),mb=mask(B);let I=0,U=0;for(let i=0;i<ma.length;i++){I+=ma[i]&mb[i];U+=ma[i]|mb[i];}iou+=1-I/Math.max(1,U);
   const [x0,y0]=cen(A),[x1,y1]=cen(B);shift+=Math.hypot(x1-x0,y1-y0);n++;}
  const vis=on.filter(Boolean).length;
  out.casts[cast]={ok,visible:vis,shape:n?+(shape/n).toFixed(3):null,iou:n?+(iou/n).toFixed(3):null,shift:n?+(shift/n).toFixed(2):null,
   energy:energy.map(e=>Math.round(e/1000)),styles:[...kinds].sort()};}
 return out;}"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--only', help='comma-separated display numbers (1-70)')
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
            for i in ids:
                r = page.evaluate(SURVEY, dict(prepare=PREPARE, id=i))
                for v in r['casts'].values():
                    v['fade'] = bool(v['visible'] >= 3 and v['shape'] is not None and v['shape'] < .06 and v['iou'] < .25)
                rows.append(r)
                print('MOTION', i + 1, r['slug'], *(f"{c}:vis={v['visible']},shape={v['shape']},iou={v['iou']},shift={v['shift']},fade={v['fade']}"
                                                   for c, v in r['casts'].items()), flush=True)
            assert not errors, errors
    name = 'motion-survey-1280.json' if not args.only else f"motion-survey-1280-{args.only.replace(',', '-')}.json"
    (args.out / name).write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()

"""B309 P3 ring-language audit (diagnostic, no runtime change, not an approval).

For each audited cast the real engine runs the same scene (caster, dummy enemy 300 px away,
injured ally behind) and the real renderer paints chosen moments, both facing sides, from the
ally view (me = caster) and the enemy view (me = target). 1280 is desktop normal quality;
360/656 are mobile touch with low quality + reduced motion (the B307/B308 convention).

Each painted moment also measures the circle vocabulary: "turns" = total swept angle, in full
turns, of canvas arcs/ellipses with radius >= 10 world px (so 4 quarter arcs of a broken ring = 1),
and "full" = arcs sweeping at least 0.9 turn. The count is attributed to the FX source that produced it by
re-rendering the same frame with only one source group present (fx style/kind, b134 type,
hero field type) and subtracting the character-only render. Counts are an indicator of the
shared circle vocabulary; the frames are the evidence.

  python breach/tests/browser_b309_ring_audit.py --width 1280 --out /tmp/b309
  python breach/tests/browser_b309_ring_audit.py --width 360 --only 65 --out /tmp/b309
  python breach/tests/browser_b309_ring_audit.py --survey --out /tmp/b309   (all 70: shared pulse ring use)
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

# Runtime ID -> casts ('B' basic held, 'S', 'E', 'Q'). Display numbers are runtime + 1.
CASTS = {65: 'BSEQ', 53: 'SEQ', 57: 'E', 60: 'EQ', 61: 'SE', 62: 'SE', 64: 'EQ', 69: 'EQ'}
TICKS = (6, 18, 36, 60)
Q_TICKS = (6, 30, 60, 100)
SUPPORT_S1_ALLY = {52, 56}

PROBE = """({prepare,id,cast,side,low,ticks,attribute})=>{
 const setup=eval(prepare),slug=HERO[id].id,k='SEQ'.indexOf(cast),out={id,slug,cast,frames:[],rings:[]};
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 const aimAt=(a,p)=>{mouse.active=true;mouse.x=(p.x-camX)*scale;mouse.y=(p.y-camY)*scale;};
 const reset=()=>{elapsed=35;clearInput();setup({id:slug,side,dist:300,transcend:false});
  platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
  const [a,b,c]=actors;a.level=5;a.ultLock=0;a.arrivalAt=-100;a.mutations=[0,0];a.cool=[0,0,0,0,0];a.ult=100;
  place(a,W*.45);place(b,a.x+side*300);b.dummy=true;b.protect=0;b.hp=2000;
  place(c,a.x-side*90);c.dummy=true;c.protect=0;c.hp=maxHP(c)*.5;
  for(const x of actors)x.locomotion=makeLocomotion(x);return [a,b,c];};
 // Ring counter: full-circle arcs and ellipses stroked or filled while rendering.
 let rings=0,full=0;const P=CanvasRenderingContext2D.prototype,arc=P.arc,ell=P.ellipse;
 const add=(r,s,e)=>{if(r<10)return;const w=Math.min(TAU,Math.abs(e-s));rings+=w/TAU;if(w>=TAU*.9)full++;};
 P.arc=function(x,y,r,s,e){add(r,s,e);return arc.apply(this,arguments);};
 P.ellipse=function(x,y,rx,ry,rot,s,e){add(Math.max(rx,ry),s,e);return ell.apply(this,arguments);};
 const key=f=>(f.style||f.kind)+(f.kind==='b134'&&f.type?':'+f.type:'');
 const tile=document.createElement('canvas'),tc=tile.getContext('2d');
 const paint=(cx,cy,view)=>{const saved=me,run=running;me=view;running=false;rings=0;full=0;
  try{camX=cx-vw*.5/scale;camY=cy-vh*.6/scale;shake=0;render(1,STEP);}finally{me=saved;running=run;}return +rings.toFixed(2);};
 const crop=(label)=>{const ww=520,wh=250,ow=364,oh=175,s=cv.width/vw*scale;tile.width=ow;tile.height=oh;tc.imageSmoothingEnabled=false;
  tc.fillStyle='#182638';tc.fillRect(0,0,ow,oh);tc.drawImage(cv,cv.width*.5-ww/2*s,cv.height*.6-wh/2*s,ww*s,wh*s,0,0,ow,oh);
  return {label,image:tile.toDataURL().split(',')[1]};};
 try{
  for(const view of ['ally','enemy']){
   const [a,b,c]=reset(),target=k===0&&HERO[id].role==='support'&&false?c:b,p={x:target.x,y:target.y-28},cx=a.x+side*120,cy=a.y-50;
   for(let i=0;i<6;i++){clearInput();aimAt(a,p);tick(STEP);}
   let idle=0;if(attribute&&view==='ally'){const F=fx,H=heroFields;fx=[];heroFields=[];idle=paint(cx,cy,a);fx=F;heroFields=H;}
   if(cast==='B'){out.ok=true;}
   else{a.qaCastPoint=p;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);syncFacing(a);a.cool[k]=0;if(k===2){a.ult=100;a.tenthCharge=3;a.tenthUntil=elapsed+8;
     if(id===60)Object.assign(b75bState(a),{runes:3,lastRune:1});if(id===61)for(let i=0;i<3;i++)b75bBlood(a);
     if(id===62)b75bState(a).stars=[{x:p.x-80,y:722,until:elapsed+7},{x:p.x+80,y:722,until:elapsed+7}];if(id===64)b132State(a).n=3;}
    out.ok=!!skill(a,k);}
   const hp0=b.hp;
   for(let i=0;i<=Math.max(...ticks);i++){clearInput();aimAt(a,p);if(cast==='B')firing=i<60;tick(STEP);firing=false;if(i>=1)a.qaCastPoint=null;
    if(!ticks.includes(i))continue;
    const viewer=view==='ally'?a:b,total=paint(cx,cy,viewer),frame=crop(view+' t'+i);frame.rings=total;frame.full=full;out.frames.push(frame);
    if(attribute&&view==='ally'){
     const F=fx,H=heroFields,S=shots;fx=[];heroFields=[];shots=[];const base=paint(cx,cy,viewer);
     const groups=new Map();for(const f of F)if(f.life>0){const g=key(f);if(!groups.has(g))groups.set(g,{fx:[],fields:[]});groups.get(g).fx.push(f);}
     for(const f of H){const g='field:'+f.type;if(!groups.has(g))groups.set(g,{fx:[],fields:[]});groups.get(g).fields.push(f);}
     const by={},layers=[];if(base-idle>=.25){by['actor state']=+(base-idle).toFixed(2);layers.push({...crop('actor state (no FX) '+by['actor state']),group:'actor state'});}
     for(const [g,v] of groups){fx=v.fx;heroFields=v.fields;const n=+(paint(cx,cy,viewer)-base).toFixed(2);if(n>=.25){by[g]=n;layers.push({...crop(g+' '+n),group:g});}}
     fx=F;heroFields=H;shots=S;paint(cx,cy,viewer);
     out.rings.push({t:i,total,base,idle,by,layers});}
   }
   out['enemy_'+view]=+(hp0-b.hp).toFixed(1);a.qaCastPoint=null;
  }
 }finally{P.arc=arc;P.ellipse=ell;}
 return out;}"""


SURVEY = """({prepare,id})=>{
 const setup=eval(prepare),slug=HERO[id].id,out={id,slug,ko:HERO[id].ko,casts:{}};
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 const aimAt=(a,p)=>{mouse.active=true;mouse.x=(p.x-camX)*scale;mouse.y=(p.y-camY)*scale;};
 const reset=()=>{elapsed=35;clearInput();setup({id:slug,side:1,dist:300,transcend:false});platforms=[{x:0,y:750,w:W}];walls=[];
  const [a,b,c]=actors;a.level=5;a.ultLock=0;a.arrivalAt=-100;a.mutations=[0,0];a.cool=[0,0,0,0,0];a.ult=100;
  place(a,W*.45);place(b,a.x+300);b.dummy=true;b.protect=0;b.hp=2000;place(c,a.x-90);c.dummy=true;c.protect=0;c.hp=maxHP(c)*.5;
  for(const x of actors)x.locomotion=makeLocomotion(x);return [a,b,c];};
 const R=ring,PA=pulseAt;let log=null,inPulse=0;
 ring=function(){if(log)log.ring++;return R.apply(this,arguments);};
 pulseAt=function(){if(log)log.pulse++;return PA.apply(this,arguments);};
 const watch=(name,run)=>{log={ring:0,pulse:0,full:0};const seen=new Set();run(()=>{for(const f of fx)if(f.kind==='b88Contact'&&f.arc>=Math.PI-.01&&!seen.has(f)){seen.add(f);log.full++;}});out.casts[name]=log;log=null;};
 try{for(const k of [0,1,2]){const [a,b]=reset(),p={x:b.x,y:b.y-28};for(let i=0;i<6;i++){clearInput();aimAt(a,p);tick(STEP);}
  watch('SEQ'[k],step=>{a.qaCastPoint=p;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);syncFacing(a);a.cool[k]=0;if(k===2)a.ult=100;skill(a,k);step();
   for(let i=0;i<=200;i++){clearInput();aimAt(a,p);tick(STEP);if(i>=1)a.qaCastPoint=null;step();}a.qaCastPoint=null;});}
 }finally{ring=R;pulseAt=PA;}
 return out;}"""


def survey(page, args):
    rows = [page.evaluate(SURVEY, dict(prepare=PREPARE, id=i)) for i in range(70)]
    users = [(r['id'] + 1, r['ko'], c, v) for r in rows for c, v in r['casts'].items() if v['ring'] or v['full']]
    for u in users:
        print('PULSE', *u, flush=True)
    print('PULSE heroes', len({u[0] for u in users}), 'casts', len(users), flush=True)
    (args.out / 'ring-pulse-survey.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding='utf-8')


def load(b64):
    return Image.open(BytesIO(b64decode(b64))).convert('RGB')


def grid(path, title, rows):
    tw, th = rows[0][1][0][1].size
    cols = max(len(r[1]) for r in rows)
    img = Image.new('RGB', (cols * (tw + 4) + 4, 22 + len(rows) * (th + 32)), '#10161f')
    d = ImageDraw.Draw(img)
    d.text((4, 4), title, fill='#ffd27a')
    y = 22
    for label, row in rows:
        d.text((4, y), label, fill='#9fe3ff')
        for i, (cap, t) in enumerate(row):
            x = 4 + i * (tw + 4)
            d.text((x + 2, y + 14), cap, fill='white')
            img.paste(t.resize((tw, th)), (x, y + 28))
        y += th + 32
    img.save(path, quality=74)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--width', type=int, default=1280, choices=(1280, 360, 656))
    parser.add_argument('--only', help='comma-separated runtime IDs')
    parser.add_argument('--survey', action='store_true', help='all 70 heroes: casts that emit the shared pulse ring/boundary')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    ids = [int(x) for x in args.only.split(',')] if args.only else list(CASTS)
    size = {1280: 800, 360: 840, 656: 728}[args.width]
    mobile = args.width != 1280
    report = {}
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(args.root) as url, browser.new_context(viewport={'width': args.width, 'height': size},
                                                        is_mobile=mobile, has_touch=mobile) as context:
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, 0)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            reps = []
            if args.survey:
                survey(page, args)
                return
            for hid in ids:
                rows, attr_rows = [], []
                for cast in CASTS[hid]:
                    ticks = list(Q_TICKS if cast == 'Q' else TICKS)
                    for side in (1, -1):
                        r = page.evaluate(PROBE, dict(prepare=PREPARE, id=hid, cast=cast, side=side, low=mobile,
                                                      ticks=ticks, attribute=side == 1))
                        frames = r.pop('frames')
                        n = len(ticks)
                        if side == 1:
                            f = frames[1]
                            reps.append((f"{hid + 1} {r['slug']} {cast} t{ticks[1]} turns {f['rings']}", load(f['image'])))
                        for v, view in enumerate(('ally', 'enemy')):
                            rows.append((f'{cast} side {side:+d} {view}',
                                         [(f"{f['label']} turns {f['rings']} full {f['full']}", load(f['image'])) for f in frames[v * n:(v + 1) * n]]))
                        for z in r['rings']:
                            layers = z.pop('layers')
                            if layers:
                                attr_rows.append((f"{cast} t{z['t']} turns {z['total']} (idle characters/HUD {z['idle']})",
                                                  [(l['label'], load(l['image'])) for l in layers]))
                        report[f'{hid}-{cast}{side:+d}'] = r
                        print('RING', args.width, hid, r['slug'], cast, side, 'ok', r['ok'],
                              json.dumps([[z['t'], round(z['total'] - z['idle'], 2), z['by']] for z in r['rings']], separators=(',', ':')), flush=True)
                slug = report[f'{hid}-{CASTS[hid][0]}+1']['slug']
                mode = 'mobile low' if mobile else 'desktop normal'
                grid(args.out / f'ring-{hid + 1:02d}-{slug}-{args.width}.jpg',
                     f'{hid + 1} {slug} @{args.width} ({mode}) - rows: cast/side/view, columns: ticks (1/120 s); turns = circle arc swept (all arcs r>=10), full = arcs >= 0.9 turn', rows)
                if attr_rows:
                    grid(args.out / f'ring-{hid + 1:02d}-{slug}-{args.width}-sources.jpg',
                         f'{hid + 1} {slug} @{args.width} side +1 ally view - each tile: one FX source alone, label = source + circle turns it adds', attr_rows)
            if len(ids) == len(CASTS):
                rows = [(f'row {i // 5 + 1}', reps[i:i + 5]) for i in range(0, len(reps), 5)]
                grid(args.out / f'ring-compare-{args.width}.jpg',
                     f'Ring language across the audited casts @{args.width} ({"mobile low" if mobile else "desktop normal"}), side +1 ally view, 2nd sampled tick', rows)
            assert not errors, errors
    (args.out / f'ring-audit-{args.width}.json').write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()

"""Moving-fire invariance: compares projectile launch position/velocity and target hp against a reference checkout.

usage: python3 breach/tools/cfx/move_fire_check.py <hero ids e.g. tecton,caliber> --ref <ref checkout root> [--cur <root>]
Prints SAME / DIFF per hero. Used to prove FX-only changes do not touch gameplay.
"""
import sys,json,os,shutil
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tests'))
from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, select_hero
JS="""({prepare,id})=>{
 eval(prepare)({id,dist:260});
 elapsed=12;paused=true;clearInput();mouse.active=true;
 platforms=[{x:0,y:750,w:W}];
 const a=me,t=actors.find(x=>x!==a&&x.team!==a.team);a.arrivalAt=-100;
 const rec=[],oldFire=fire;let hp=[];
 fire=function(actor,...r){const v=oldFire.call(this,actor,...r);const s=shots.at(-1);if(actor===a&&s&&s.a===a)rec.push([+s.launchX.toFixed(3),+s.launchY.toFixed(3),+(s.vx||0).toFixed(2),+(s.vy||0).toFixed(2)]);return v;};
 try{for(let f=0;f<360;f++){keys.clear();edges.clear();
  if(f<150)keys.add('d');else if(f<300)keys.add('a');
  firing=f>=10&&f<330;
  mouse.x=(t.x-camX)*scale;mouse.y=(t.y-28-camY)*scale;
  tick(STEP);
  if(f%30===0)hp.push([+t.hp.toFixed(2),+a.x.toFixed(2),a.ammo,+a.walk.toFixed(3)]);}}
 finally{fire=oldFire;firing=false;clearInput();}
 return {rec,hp,final:[+t.hp.toFixed(3),+a.x.toFixed(3),a.ammo]};
}"""
import argparse
ap=argparse.ArgumentParser();ap.add_argument('ids');ap.add_argument('--ref',required=True);ap.add_argument('--cur',default=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..')))
A=ap.parse_args()
ids=A.ids.split(',')
out={}
for lab,root in (('ref',A.ref),('cur',A.cur)):
    with sync_playwright() as p, serve(root) as url:
        b=p.chromium.launch(executable_path=os.getenv('CHROMIUM') or shutil.which('chromium') or '/opt/pw-browsers/chromium',args=['--no-sandbox'])
        pg=b.new_page(viewport={'width':1280,'height':800}); pg.add_init_script(FREEZE_LOOP); pg.goto(url); select_hero(pg,39); pg.evaluate(OBSERVE); pg.evaluate("window.qaManualFrames=true")
        for h in ids:
            try: out[(lab,h)]=pg.evaluate(JS,{'prepare':PREPARE,'id':h})
            except Exception as e: out[(lab,h)]={'err':str(e)[:100]}
        b.close()
same=0
for h in ids:
    a,c=out[('ref',h)],out[('cur',h)]
    if 'err' in a or 'err' in c: print(h,'ERR',a.get('err'),c.get('err')); continue
    d=max([abs(x-y) for r1,r2 in zip(a['rec'],c['rec']) for x,y in zip(r1[:2],r2[:2])] or [0])
    dv=max([abs(x-y) for r1,r2 in zip(a['rec'],c['rec']) for x,y in zip(r1[2:],r2[2:])] or [0])
    print('   ',h,'pos',round(d,3),'vel',round(dv,2), a['rec'][:2], c['rec'][:2])
    ok=a['final']==c['final'] and len(a['rec'])==len(c['rec']) and [x[:3] for x in a['hp']]==[x[:3] for x in c['hp']]
    same+=ok
    print(f"{h:11s} shots {len(a['rec'])}/{len(c['rec'])} final {a['final']} / {c['final']} launch maxΔ {d:.3f} {'SAME' if ok else 'DIFF'}")
print('same',same,'of',len(ids))

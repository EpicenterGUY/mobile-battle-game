"""120 Hz game ticks, two ticks per rendered sample. No changes to the checkout."""
import argparse,base64,json,sys,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'tests'))
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import PREPARE,OBSERVE,select_hero,ROOT
PROBE="""({prepare,id,film,diagnose=false,inverse=false,limit=750,slowEnd=60})=>{
 elapsed=12;paused=true;clearInput();Math.random=()=>.37;
 eval(prepare)({id,dist:940});mouse.active=true;
 const a=me;actors=[a];platforms=[{x:0,y:750,w:W}];
 a.x=a.px=inverse?1800:720;a.walk=a.walkVis=0;a.gait=0;a.arrivalAt=-100;a.locomotion=makeLocomotion(a);
 const c=document.createElement('canvas'),g=c.getContext('2d');c.width=480;c.height=300;
 const frames=[],legs=[],plant=[],phase=[],oldLeg=drawSilhouetteLeg,begin=b170BeginArms,phys=physics,sole=c3HeavySole;
 let f=0,top=null,wall=null;
 physics=function(actor,dt,m,...rest){return phys(actor,dt,actor===a&&f<slowEnd?m*.35:m,...rest)};
 c3HeavySole=function(actor,rig,i,p){
   const t=sole(...arguments);
   if(actor.hero===a.hero){
    const z=C3_HEAVY.get(a.hero);
    if(t!==p&&z){
     const D=TAU/(.035*C3_CADENCE*(C3_STYLE_CADENCE.get(a.hero)||1)*GAIT[a.hero][5]*lerp(1,1.18,actor.retreatPose||0));
     const u=(((actor.walkVis+i*Math.PI)%TAU)+TAU)%TAU/TAU;
     const s1=Math.min(.32,2*Math.min(z.reach,D*.15)/D),s2=Math.max(.53,s1+(1-s1)*z.drag);
     const full=Math.abs(actor.vx)>=118;
     plant[i]=full&&u<s1;
     phase[i]=u<s1?(full?'fixed':'blend'):u<s2?(full?'drag':'blendDrag'):'swing';
    }
   }
   return t;
 };
 drawSilhouetteLeg=function(actor,x,y,k,p,color,far){
  if(actor===a)legs[+far]=[p.x,p.y,p.boot.soleY,k.x,k.y,x,y,!!plant[+far]];
  if(actor===a&&diagnose){
   // Match drawWardrobeBootB93Core's lower edge. Use the same material
   // endpoint on both frames for slip, never jump from heel to toe.
   const q=p.boot,c=Math.cos(q.angle),s=Math.sin(q.angle);
   const edge=d=>[actor.x+p.x+d*c-q.height*s,actor.y+p.y+d*s+q.height*c];
   legs[+far].push(phase[+far]||'ordinary',edge(-q.f*q.heel),edge(q.f*(q.length-.25)));
  }
  return oldLeg(...arguments);
 };
 b170BeginArms=function(actor,r,preview){
  if(actor===a){
   const t=r.point(r.def.tip);
   top=[r.body.lean,r.body.sh,r.ox,r.oy,t.x,t.y,r.angle];
  }
  return begin(...arguments);
 };
 try{
  for(f=0;f<limit;f++){
   if(f===674){wall=a.x+98;walls.push({x:wall,y:670,w:16,h:80,hp:500,max:500});}
   for(let n=0;n<2;n++){
    keys.clear();edges.clear();
    if(f<240||f>=410)keys.add(inverse?'a':'d');else if(f<380)keys.add(inverse?'d':'a');
    if(f===416&&!n)edges.add('space');
    if(f===566&&!n)edges.add('r');
    firing=f>=510&&f<562;
    mouse.x=(a.x+320-camX)*scale;mouse.y=(a.y+bodyPose(a).sh-camY)*scale;
    tick(STEP);
   }
   b437rUpdate(a,2*STEP);legs.length=plant.length=phase.length=0;top=null;
   ctx.save();ctx.setTransform(3,0,0,3,0,0);ctx.fillStyle='#152437';ctx.fillRect(0,0,160,100);
   const fy=82+Math.max(-20,a.y-750);
   ctx.translate(77-a.x,fy-a.y);
   ctx.fillStyle='#355269';ctx.fillRect(a.x-80,750,168,1);
   for(let x=Math.floor((a.x-80)/20)*20;x<a.x+90;x+=20)ctx.fillRect(x,751,.6,5);
   if(wall)ctx.fillRect(wall,670,16,80);
   drawActor(a,1);ctx.restore();
   const arms=B169_WRISTS.get(a).map(k=>[k.x,k.y,k.ex,k.ey,k.support]);
   const row={f,x:a.x,y:a.y,v:a.vx,vy:a.vy,ground:a.ground,angle:a.angle,walk:a.walk,vis:a.walkVis,
    attack:a.attack,ammo:a.ammo,reload:a.reload,legs:legs.slice(),top,arms,wall,
    shots:shots.filter(s=>s.a===a).map(s=>[s.x,s.y,s.vx,s.vy])};
   if(film===true||film&&film.includes(f)){
    g.drawImage(cv,0,0,480,300,0,0,480,300);
    row.image=c.toDataURL('image/jpeg',.92).split(',')[1];
   }
   frames.push(row);
  }
 }finally{physics=phys;c3HeavySole=sole;drawSilhouetteLeg=oldLeg;b170BeginArms=begin;firing=false;clearInput();}
 return {id,ammo:HERO[a.hero].ammo,frames};
}"""
def trial(browser,root,id_,film):
    with serve(root) as url:
        pg=browser.new_page(viewport={'width':1280,'height':800})
        pg.add_init_script(FREEZE_LOOP)
        pg.goto(url)
        select_hero(pg,37)
        pg.evaluate(OBSERVE)
        pg.evaluate('window.qaManualFrames=true')
        data=pg.evaluate(PROBE,dict(prepare=PREPARE,id=id_,film=film))
        pg.close()
        return data
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('ref',type=Path)
    ap.add_argument('out',type=Path)
    args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw,pw.chromium.launch(executable_path=shutil.which('chromium')) as browser:
        for hero in ('reaper','caliber','tecton'):
            old=trial(browser,args.ref.resolve(),hero,False)
            new=trial(browser,ROOT,hero,True)
            frames=new['frames']
            for f in frames:
                (args.out/f"{hero}-{f['f']:04}.jpg").write_bytes(base64.b64decode(f.pop('image')))
            for tag,d in [('old',old),('new',new)]:
                (args.out/f'{hero}-{tag}.json').write_text(json.dumps(d))
            print(hero,old==new,frames[120],flush=True)
            print('land, load, wall',sum(not f['ground'] for f in frames),sum(f['reload']>0 for f in frames),frames[-1]['wall']-frames[-1]['x'],flush=True)

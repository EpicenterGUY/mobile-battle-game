"""B313 independent Monolith review. Record actual arm strokes, same-scale poses and native team views."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from PIL import Image,ImageDraw
import browser_b309_lens_compare as lens

PROBE="""({prepare,kind,low})=>{
 const setup=eval(prepare),crowd=kind==='team',turn=kind==='turn',body=kind==='body';
 elapsed=35;clearInput();setup({id:'monolith',dist:420});
 platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
 const a=me,cx=2000;
 actors=crowd?[a,make(59,0,cx-96),make(59,1,cx+96),make(59,1,cx+205)]:[a,actors[1]];
 const coords=crowd?[-205,-96,96,205]:[-206,206];
 for(const [i,e] of actors.entries()){
  const x=cx+coords[i];
  Object.assign(e,{x,px:x,y:750,py:750,ground:true,angle:x<cx?0:Math.PI,face:x<cx?1:-1,
   level:5,ammo:4,knock:0,protect:0,dummy:i>0,ultLock:0,arrivalAt:-100,mutations:[0,0],cool:[0,0,0,0,0],
   ult:100,mlStable:0,vx:0,vy:0,mobCD:0});
  e.locomotion=makeLocomotion(e);
 }
 actors[1].hp=crowd?maxHP(actors[1]):2000;
 const tile=document.createElement('canvas'),tc=tile.getContext('2d');
 const arm=b162PaintArm,flash=b437qaFlash,grip=b123cGripHand;
 let row=null;
 b162PaintArm=function(e,x,y,h,preferred,c,w){
  const v=arm.apply(this,arguments);
  if(row&&e===a){
   const j=B169_WRISTS.get(e).at(-1);
   row.arms.push([x,y,j.ex,j.ey,j.x,j.y,j.support]);
  }return v;
 };
 b123cGripHand=function(e,r,h,ink,support){
  if(row&&e===a){
   const p=r.point(...(support?r.def.front:r.def.rear));
   row.hands.push([h.x,h.y,p.x,p.y,support]);
  }
  return grip.apply(this,arguments);
 };
 b437qaFlash=function(e,r,ink,x,y){
  if(row&&e===a){
   const v=r.point(r.def.tip),s=r.point(-12,0),b=r.body;
   row.tip=[x+v.x,y+v.y];row.angle=r.angle;
   row.stock=[s.x,s.y];row.body=[b.headX,b.head,b.lean,b.sh,b.hipX,b.hip];
  }
  return flash.apply(this,arguments);
 };
 const result={frames:[],track:[],shots:[]};
 const png=c=>c.toDataURL('image/png').split(',')[1];
 function point(e,angle){
  e.angle=angle;syncFacing(e);
  if(e===a){clearInput();mouse.active=true;mouse.x=(e.x+400*Math.cos(angle)-camX)*scale;
   mouse.y=(e.y-36+400*Math.sin(angle)-camY)*scale;}
 }
 function capture(t,full,save=true){
  row={t,arms:[],hands:[],n:a.mlStable,loaded:b293MonolithBase(a)?.loaded??null};
  if(full){
   tile.width=570;tile.height=414;
   tc.fillStyle='#172732';tc.fillRect(0,0,570,414);
   tc.fillStyle='#455966';tc.fillRect(0,351,570,3);
   tc.setTransform(3,0,0,3,285-a.x*3,351-a.y*3);
   const orig=ctx;ctx=tc;
   try{drawActor(a,1);}finally{ctx=orig;}
  }else{
   camX=cx-vw*.5/scale;camY=690-vh*.5/scale;shake=0;
   render(1,STEP);
   tile.width=cv.width;tile.height=Math.min(290,cv.height);
   tc.drawImage(cv,0,-Math.round(cv.height/2)+145);
  }
  if(save)row.png=png(tile);
  result.frames.push(row);row=null;
 }
 try{
  for(let i=0;i<8;i++){point(a,0);tick(STEP);}
  if(body){
   a.readyPose=1;
   for(const deg of [0,-45,-80,-89,-91,-100,-135,180,152,28]){
    point(a,deg*Math.PI/180);a.face=deg< -90||deg>90?-1:1;
    B437R_TURNS.delete(a);B170_ELBOW.delete(a);b437rUpdate(a,.04);capture(deg,true);
   }
   return result;
  }
  const group=crowd?actors:[a];
  for(const e of group){
   point(e,e.x<cx?0:Math.PI);e.mlStable=0;
   if(!skill(e,1))throw Error('no base');
  }
  const ticks=crowd?[2,14,44,70,97,114,131,134,137,139,143,150,162,181]:
   turn?[0,20,48,84,119,132,137,142,147,151,155,159,163,167,171,175,180,190]:
   [0,9,19,29,39,55,72,96,115,122,132,135,142,144,151,171,186,198,210,225];
  for(let t=0;t<=ticks.at(-1);t++){
   for(const [i,e] of group.entries()){
    const dir=e.x<cx?0:Math.PI;point(e,turn&&t>=91?Math.PI:dir);
    const q=crowd?i===0||i===3:turn;
    const start=q?76:crowd?105:116;
    if(t===start&&!skill(e,q?2:0))throw Error('no cast '+i);
   }
   if(!turn&&!crowd&&t===181)a.vx=275;
   tick(STEP);
   result.track.push(actors.map(e=>[e.x,e.y,e.hp,e.ammo,e.mlStable,e.mlBrace,e.mlBase?.loaded??null,e.ult,e.mobCD,...e.cool]));
   result.shots.push(shots.map(s=>[actors.indexOf(s.a),s.x,s.y,s.vx,s.vy,s.n,s.wallPierce,s.pierce]));
   if(t>=124&&t<=183&&turn||ticks.includes(t)){
    capture(t,false,ticks.includes(t));
    if(turn&&low&&vw===360&&t>=124&&t<=183)result.frames.at(-1).motion=png(tile);
   }
   if(turn&&ticks.includes(t)){const prev=result.frames.at(-1);capture(t,true);prev.pose=result.frames.pop().png;}
  }
  return result;
 }finally{b162PaintArm=arm;b437qaFlash=flash;b123cGripHand=grip;}
}"""


def run(browser,root,width,kind):
    with lens.serve(root) as url,browser.new_context(viewport={'width':width,'height':{1280:800,360:840,656:728}[width]},device_scale_factor=1,is_mobile=width!=1280,has_touch=width!=1280) as context:
        page=context.new_page()
        errors=[]
        page.on('pageerror',lambda err:errors.append(str(err)))
        page.add_init_script(lens.FREEZE_LOOP)
        page.goto(url)
        lens.select_hero(page,0)
        page.evaluate(lens.OBSERVE)
        page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
        data=page.evaluate(PROBE,dict(prepare=lens.PREPARE,low=width!=1280,kind=kind))
        assert not errors,errors
        return data


def metrics(data):
    frames=data['frames']
    assert all(f.get('tip') and len(f['hands'])==2 and len(f['arms'])==2 for f in frames)
    grip=max(math.dist(h[:2],h[2:4]) for f in frames for h in f['hands'])
    steps=[math.dist(f['tip'],g['tip']) for f,g in zip(frames,frames[1:]) if g['t']==f['t']+1]
    lengths={}
    for support in [False,True]:
        arms=[a for f in frames for a in f['arms'] if a[-1]==support]
        for key,i in [('upper',0),('lower',2),('span',-1)]:
            d=[math.dist(a[i:i+2],a[i+2:i+4]) if i>=0 else math.dist(a[:2],a[4:6]) for a in arms]
            lengths[('support' if support else 'main')+'_'+key]=[min(d),max(d)]
    return dict(grip=grip,maxStep=max(steps,default=None),lengths=lengths)


def sheet(path,items,cols):
    w,h=items[0][1].size
    out=Image.new('RGB',((w+2)*cols,(h+22)*math.ceil(len(items)/cols)),'#101820')
    text=ImageDraw.Draw(out)
    for j,(label,tile) in enumerate(items):
        x=(j%cols)*(w+2);y=(j//cols)*(h+22)
        text.text((x+6,y+3),label,fill='#a7e5f6' if 'AFTER' in label else '#ffd59d')
        out.paste(tile,(x,y+20))
    out.save(path)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--root',type=Path,default=lens.ROOT)
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--reference',type=Path)
    args=ap.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    report={}
    with lens.sync_playwright() as pw,pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        for width in [360,656,1280]:
            for kind in (['team','meter','turn'] if width!=1280 else ['body','turn','team']):
                key=f'{kind}-{width}'
                data=run(browser,args.root,width,kind)
                (args.out/(key+'.json')).write_text(json.dumps(data))
                after=metrics(data)
                assert after['grip']<.001 and (after['maxStep'] or 0)<18,key
                if kind=='team':assert {s[0] for s in data['shots'][133]}=={0,1,2,3}
                print(key,after,flush=True)
                old=json.loads((args.reference/(key+'.json')).read_text()) if args.reference else None
                if old:
                    assert data['track']==old['track'] and data['shots']==old['shots'],key
                    for f,g in zip(old['frames'],data['frames'],strict=True):
                        for attr in ('tip','hands','angle','body','stock','t','n','loaded'):
                            assert f[attr]==g[attr],(key,attr)
                def digest(src):
                    return hashlib.sha256(json.dumps([src['track'],src['shots']]).encode()).hexdigest()
                report[key]=dict(before=metrics(old) if old else None,after=after,ticks=len(data['track']),
                    beforeState=digest(old) if old else None,afterState=digest(data),
                    frames=[{k:v for k,v in f.items() if k not in ('png','pose','motion')}for f in data['frames']])
                if kind=='turn' and width==360:
                    motion=[lens.load(f['motion']) for f in data['frames'] if 'motion' in f]
                    assert len(motion)==60
                    motion[0].save(args.out/'braced.webp',save_all=True,append_images=motion[1:],lossless=True,duration=50,loop=0)
                for field in (['png','pose'] if kind=='turn' else ['png']):
                    peers=[('BEFORE',old),('AFTER',data)] if old else [(key,data)]
                    items=[]
                    for i,f in enumerate(data['frames']):
                        if field not in f:continue
                        for label,src in peers:
                            im=lens.load(src['frames'][i][field])
                            if field=='png' and kind=='meter':im=im.crop((0,68,206,238))
                            items.append((f"{label}   {f['t']}",im))
                    sheet(args.out/(key+'-'+field+'.png'),items,2 if width>=656 or field=='pose' else 4)


    (args.out/'review.json').write_text(json.dumps(report,indent=1))


if __name__=='__main__':main()

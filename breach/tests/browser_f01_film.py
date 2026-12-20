"""Switchback at native 1280x800 DPR 1, real rendered crops, tick and arm coordinates."""
import base64
import json
import math
import sys
from pathlib import Path

from browser_f01 import FREEZE_LOOP, PREPARE, OBSERVE, select_hero, serve, sync_playwright

SCENE="""({prepare,side,move,red,warm})=>{
 elapsed=35;clearInput();reduceMotion=red;Math.random=()=>.37;
 eval(prepare)({id:'switchback',side,dist:940});
 const a=me;actors=[a];platforms=[{x:0,y:750,w:W}];walls=[];
 a.x=a.px=W*.45;a.arrivalAt=-100;a.level=5;a.walk=a.walkVis=a.gait=0;
 a.locomotion=makeLocomotion(a);camX=a.x-vw/scale*.5;camY=verticalCamera(a.y);
 const begin=b170BeginArms,oldFire=fire,frames=[],shoot=[];
 const tile=document.createElement('canvas'),tc=tile.getContext('2d');tile.width=224;tile.height=166;
 let top,t;
 b170BeginArms=function(actor,r,...rest){
  if(actor===a){const m=r.point(r.def.tip);top={tip:[m.x,m.y],center:[r.body.lean,r.body.sh],axis:r.angle};}
  return begin(actor,r,...rest)
 };
 fire=function(owner,...args){if(owner===a)shoot.push(t);return oldFire.call(this,owner,...args)};
 try{
  for(t=-warm;t<176;t++){
   keys.clear();edges.clear();if(move)keys.add(side>0?'d':'a');
   mouse.active=true;mouse.x=(a.x+side*320-camX)*scale;mouse.y=(a.y+bodyPose(a).sh-camY)*scale;
   firing=t>=0;tick(STEP);firing=false;top=null;
   render(1,STEP);if(t<0)continue;
   const arms=B169_WRISTS.get(a);
   if(!top||arms.length!==2)throw Error('incomplete rig');
   const row={...top,t,x:a.x,y:a.y,arms:arms.map(w=>[w.x,w.y,w.ex,w.ey,+w.support])};
   tc.drawImage(cv,Math.round(vw/2-112),Math.round((a.y-camY)*scale)-138,224,166,0,0,224,166);
   row.image=tile.toDataURL('image/png').split(',')[1];frames.push(row)
  }
 }finally{b170BeginArms=begin;fire=oldFire}
 return {frames,shoot,scale,dpr}
}"""


def grab(root, out, warm):
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as br, serve(root.resolve()) as url:
        pg=br.new_page(viewport={'width':1280,'height':800},device_scale_factor=1)
        pg.add_init_script(f"({FREEZE_LOOP})();Math.random=()=>.37")
        pg.goto(url)
        select_hero(pg,39)
        pg.evaluate(OBSERVE)
        pg.evaluate('window.qaManualFrames=true')
        for side in (1,-1):
            for move in (1,0):
                for red in (1,0):
                    key=f'{side}_{move}_{red}'
                    data=pg.evaluate(SCENE,dict(prepare=PREPARE,side=side,move=move,red=red,warm=warm))
                    frames=data['frames']
                    print(key,data['scale'],data['shoot'],round(math.dist(frames[9]['tip'],frames[10]['tip']),4),flush=True)
                    assert data['shoot'][0]==0 and len(data['shoot'])>=2 and data['dpr']==1
                    path=out/key
                    path.mkdir(parents=True,exist_ok=True)
                    for row in frames:
                        (path/str(row['t'])).write_bytes(base64.b64decode(row.pop('image')))
                    (path/'track.json').write_text(json.dumps(data))


if __name__=='__main__':
    grab(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]))

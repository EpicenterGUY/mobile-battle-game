"""Capture Monolith and both Quiver forms through reload, aerial fire and sharp aim reversals."""
import argparse
from base64 import b64decode
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero
from browser_b293 import FREEZE_LOOP

SEQUENCE = """({prepare,hero,form,side})=>{
 const setup=eval(prepare),can=document.createElement('canvas'),frames=[],state=[];
 can.width=300;can.height=210;const target=can.getContext('2d');
 const heading=(side,pitch)=>side>0?pitch:Math.PI-pitch;
 const get=()=> qa.poses.at(-1);
 const renderPose=(a,n)=>{
  qa.poses.length=0;
  target.fillStyle='#192b39';target.fillRect(0,0,300,210);
  target.fillStyle='#596c78';target.fillRect(0,181,300,1);
  target.save();target.translate(150,181);target.scale(1.75,1.75);target.translate(-a.x,-a.y);
  const saved=ctx;ctx=target;
  try{drawActor(a,1);}finally{ctx=saved;target.restore();}
  const p=get();
  if(!p||!p.coordinates.every(Number.isFinite)||p.linked&&p.grip>.25)throw Error('grip at '+n);
  return can.toDataURL().split(',')[1];
 };
 for(const action of ['reload','airfire']){
  elapsed=30;clearInput();setup({id:hero,dist:280,transcend:true});const a=me;
  a.locomotion=makeLocomotion(a);platforms=[{x:0,y:750,w:W}];a.arrivalAt=-100;
  a.angle=heading(side,0);syncFacing(a);
  if(hero==='quiver')b132State(a).form=form;
  if(action==='reload'){
   a.ammo=Math.max(1,b111Ammo(a)-2);
   reload(a);if(a.reload<=0)throw Error('reload start');
  }else{
   a.shot=0;edges.add('space');
  }
  const events=[],images=[];
  for(let n=0;n<190;n++){
   const dir=n<30?side:n<79?-side:side;
   const pitch=n<19?0:n<96?(n<60?-.94:1.07):0;
   const angle=heading(dir,pitch);
   mouse.active=true;mouse.x=(a.x+Math.cos(angle)*145-camX)*scale;
   mouse.y=(a.y+bodyPose(a).sh+Math.sin(angle)*145-camY)*scale;
   if(action==='airfire'&&n===1)keys.clear();
   firing=action==='airfire'&&n>=17&&n<90;
   tick(STEP);
   if([0,18,29,31,49,67,79,95,130,189].includes(n)){
    images.push(renderPose(a,n));
    events.push([n,a.ground,a.reload>0,a.face,Math.round(a.angle*100)]);
   }
  }
  if(action==='airfire'&&(!events.some(e=>!e[1])||!events.at(-1)[1]))throw Error('real jump and landing');
  frames.push(...images);state.push(events);
 }
 return {frames,state};
}"""

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    out=args.out
    out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        for index,hero,forms in [(59,'monolith',(0,)),(68,'quiver',(0,1))]:
            for form in forms:
                for side in (1,-1):
                    sheets=[]
                    motions=[]
                    for root in (args.reference,ROOT):
                        with serve(root) as url,browser.new_context(viewport={'width':1280,'height':800}) as ctx:
                            page=ctx.new_page()
                            page.add_init_script(FREEZE_LOOP);page.goto(url);select_hero(page,index)
                            page.evaluate(OBSERVE);page.evaluate("window.qaManualFrames=true")
                            data=page.evaluate(SEQUENCE,dict(prepare=PREPARE,hero=hero,form=form,side=side))
                            sheets.append(data['frames']);motions.append(data['state'])
                    assert motions[0]==motions[1], (hero,form,side)
                    for phase,indices in [('reload',(0,2,3,4,8)),('airfire',(10,11,13,14,19))]:
                        im=Image.new('RGB',(1500,460),'#172631');draw=ImageDraw.Draw(im)
                        for row,images in enumerate(sheets):
                            for col,i in enumerate(indices):
                                frame=Image.open(BytesIO(b64decode(images[i]))).convert('RGB')
                                x=col*300;y=row*230
                                im.paste(frame,(x,y+20));draw.text((x+4,y+4),f'{"before" if row==0 else "after"} {phase} {i%10}',fill='white')
                        im.save(out/f'{hero}-{form}-{side:+}-{phase}.png')
                    print(hero,form,side,'20 matched instants in each build, reload, reversing aim, fire and landing',flush=True)


if __name__=='__main__':
    main()

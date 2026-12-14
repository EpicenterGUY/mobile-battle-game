"""Canvas 1:1 crops and local overlay occlusion in a real S hit / recast / Q sequence."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
import browser_b306 as scene
from browser_b309_lens_compare import load

PROBE = """({prepare,side,low})=>{
 const setup=eval(prepare),rows=[];
 elapsed=35;paused=true;clearInput();
 setup({id:'caliber',side,dist:135,charge:2,transcend:true});
 const [a,b]=actors;
 a.level=10;a.ammo=4;a.ultLock=0;reduceMotion=low;
 platforms=[{x:0,y:750,w:W}];
 for(const t of actors)t.locomotion=makeLocomotion(t);
 function point(){
  a.angle=side===1?0:Math.PI;aim={x:side,y:0};syncFacing(a);
 }
 const head=drawWardrobeHead,grip=b123cGripHand,art=drawFollowArt,cast=b437bqaDrawCast;
 let box,row;
 drawWardrobeHead=function(e,x,y){
  if(e===a){
   const m=ctx.getTransform(),p=m.transformPoint({x,y}),r=Math.max(2,Math.floor(5*Math.hypot(m.a,m.b)));
   box=[Math.round(p.x)-r,Math.round(p.y)-r,2*r,2*r];
  }
  return head.apply(this,arguments);
 };
 b123cGripHand=function(e,rig,h,ink,support){
  if(e===a)row[support?'support':'main']=[h.x,h.y];
  return grip.apply(this,arguments);
 };
 function measure(f,draw){
  if(!box||f.owner!==a.id)return draw(f);
  const old=ctx.getImageData(...box).data;
  draw(f);
  const after=ctx.getImageData(...box).data;
  let changed=0;
  for(let j=0;j<old.length;j+=4)
   if(old[j]!==after[j]||old[j+1]!==after[j+1]||old[j+2]!==after[j+2])changed++;
  if(changed)row.overlays.push([f.style||f.kind,changed]);
 }
 drawFollowArt=f=>measure(f,art);
 b437bqaDrawCast=f=>measure(f,cast);
 function frame(label){
  row={label,n:tenthCharge(a),locked:!!b306Chamber(a),ammo:a.ammo,overlays:[]};box=null;
  camX=a.x-vw/scale*.5;camY=a.y-vh/scale*.56;shake=0;
  render(1,0);
  if(!box||!row.main||!row.support)throw Error('Missing real head or hand '+label);
  row.box=box;
  row.viewport=[vw,vh,cv.width,cv.height];
  const tile=document.createElement('canvas');
  tile.width=176;tile.height=134;
  const x=Math.round((a.x-camX)*scale*cv.width/vw),y=Math.round((a.y-camY)*scale*cv.height/vh);
  tile.getContext('2d').drawImage(cv,88-x,118-y);
  row.png=tile.toDataURL().split(',')[1];
  if(label==='lock 12')row.full=cv.toDataURL().split(',')[1];
  rows.push(row);
 }
 function run(n){for(let i=0;i<n;i++){clearInput();tick(STEP);}}
 try{
  point();frame('start');
  if(!skill(a,0))throw Error('S');
  run(3);frame('S');run(35);frame('S hit');
  if(!skill(a,0)||!b306Chamber(a))throw Error('cycle');
  for(let i=0;i<45;i++){
   if([0,4,8,12,16,20,30,44].includes(i))frame('lock '+i);
   run(1);
  }
  point();
  if(!skill(a,2)||b306Chamber(a))throw Error('Q');
  run(4);frame('Q');run(11);frame('Q hit');run(14);frame('return');
  for(const n of [0,1,2,3]){
   a.tenthCharge=n;a.tenthUntil=elapsed+7;
   frame('meter '+n);
  }
 }finally{drawWardrobeHead=head;b123cGripHand=grip;drawFollowArt=art;b437bqaDrawCast=cast;}
 return rows;
}"""


def capture(browser,root,size):
    old=scene.PROBE
    try:
        scene.PROBE=PROBE
        return scene.run(browser,root,size,True)
    finally:
        scene.PROBE=old


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--reference',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw,pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        for size in scene.VIEWPORTS:
            w=size[0]
            pair=[capture(browser,root,size) for root in (args.reference,scene.ROOT)]
            sheet=Image.new('RGB',(6*180,6*160),'#101821')
            draw=ImageDraw.Draw(sheet)
            for i,rows in enumerate(pair):
                for j,r in enumerate(rows):
                    x=(j%6)*180
                    y=(j//6*2+i)*160
                    draw.text((x+4,y+2),('BEFORE' if not i else 'AFTER')+'  '+r['label'],fill='#ffd59d' if not i else '#8debee')
                    sheet.paste(load(r.pop('png')),(x+2,y+20))
                    if 'full' in r:
                        load(r.pop('full')).save(args.out/f'canvas-{w}-{i}.png')
            sheet.save(args.out/f'native-{w}.png')
            (args.out/f'face-{w}.json').write_text(json.dumps(pair,indent=1)+'\n')
            for old,new in zip(*pair,strict=True):
                for key in ('label','n','locked','ammo','main','support','box','viewport'):
                    assert old[key]==new[key],(w,key,old,new)
            print(w,[sum(bool(r['overlays']) for r in group[:14]) for group in pair],flush=True)
            assert not any(r['overlays'] for r in pair[1][:14]),w


if __name__=='__main__':
    main()

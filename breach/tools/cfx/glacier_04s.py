"""04S paired fixed-tick probes. Measure game state independently of render samples."""
import argparse
import json
from pathlib import Path
import glacier_d03 as d

lens=d.lens


def page(browser,url,hero=37,dpr=3):
    pg=browser.new_page(viewport={'width':360,'height':840},device_scale_factor=dpr,is_mobile=True,has_touch=True)
    pg.add_init_script(f"({lens.FREEZE_LOOP})(); Math.random=()=>.37")
    pg.goto(url)
    lens.select_hero(pg,hero)
    pg.evaluate(lens.OBSERVE)
    pg.evaluate('window.qaManualFrames=true')
    return pg


def shots(browser,url):
    out={}
    for selected,dpr in [(37,3),(37,1),(0,1),(0,3)]:
        pg=page(browser,url,selected,dpr)
        base=d.g.probe()
        # Hold all remaining inputs fixed while crossing one switch at a time.
        for name,red,density,sampled,paused in [
            ('normal',0,0,0,0),('reduced',1,0,0,0),('low',0,2,0,0),
            ('both',1,2,0,0),('sparse',1,2,1,0),('legacy',1,2,1,1)]:
            if dpr==3 and name!='normal': continue
            js=base.replace('reduceMotion=low;visualDensity=low?2:0;',f'reduceMotion=!!{red};visualDensity={density};')
            if sampled:
                js=js.replace('const boxes=[]','if(!ticks.includes(i))continue; const boxes=[]')
            if paused:js=js.replace('me=view;running=true;paused=false','me=view;running=false;paused=true')
            js=js.replace('frame.image=(vw===1280?tile:cv).toDataURL(\'image/jpeg\',.96).split(\',\')[1];','')
            js=js.replace('}tick(STEP);firing=false;', '''}
              tick(STEP);firing=false;
              (out.path??=[]).push([i,b.hp,b.x,b.y,a.angle,shots.filter(s=>s.a===a).map(s=>[s.x,s.y,s.vx,s.vy])]);''')
            for cast,ticks in [('B',d.B),('S',d.S)]:
                r=pg.evaluate(js,dict(prepare=lens.PREPARE,id=37,cast=cast,side=1,dist=215,
                             ticks=[t for t in ticks if t<=24]+[24],low=False,attribute=False))
                t=next(i for i,row in enumerate(r['path']) if row[1]<2000)
                hit=next(i for i,row in enumerate(r['track']) if any(isinstance(v,list) and v[0]=='b258Hit' for v in row))
                out[f'{selected}-{dpr}-{name}-{cast}']=dict(hpTick=t,fxTick=hit,path=r['path'][:t+1])
        pg.close()
    return out


VENT="""({prepare,side,mode})=>{
 elapsed=35;clearInput();eval(prepare)({id:'glacier',side,dist:78});
 const [a,b,c]=actors;a.level=5;a.arrivalAt=-100;a.mobCD=0;
 platforms=[{x:0,y:750,w:W}];a.x=a.px=W*.45;b.x=b.px=a.x+78*side;c.x=c.px=a.x-180*side;
 a.angle=side===1?0:Math.PI;syncFacing(a);
 const step=()=>{
  clearInput();mouse.active=true;mouse.x=(b.x-camX)*scale;mouse.y=(b.y-28-camY)*scale;
  if(mode==='move')keys.add(side===1?'d':'a');
  tick(STEP);
 };
 for(let j=0;j<8;j++)step();
 if(mode==='air'){a.y=a.py=697;a.ground=false;a.vy=-160}
 if(mode==='busy')a.knock=.15;
 if(mode==='guard')b.protect=1;
 if(mode==='casting')skill(a,1);
 if(mode==='blocked')a.mobCD=1;
 const arm=b162PaintArm,start=b170BeginArms,frames=[],state=[];
 let joints,staff;
 b170BeginArms=function(actor,r){
  if(actor===a){const g=r.b75e;staff=[g.hand.x,g.hand.y,g.focus.x,g.focus.y,g.off.x,g.off.y]}
  return start(...arguments);
 };
 b162PaintArm=function(actor,x,y,h){
  const ret=arm(...arguments);
  if(actor===a){
   const j=B169_WRISTS.get(a).at(-1);
   joints.push([x,y,j.ex,j.ey,j.x,j.y,+j.support]);
  }
  return ret;
 };
 let accepted;
 try{
  for(let i=-1;i<51;i++){
   if(i===0)accepted=!!mobility(a);
   if(i===7&&mode==='hit')a.knock=.1;
   if(i===7&&mode==='death')a.hp=0;
   if(i===13&&mode==='overlap')basic(a);
   if(i>=0)step();
   joints=[];staff=null;
   b437rUpdate(a,STEP);ctx.save();ctx.translate(190-a.x,220-a.y);drawActor(a,1);ctx.restore();
   const v=typeof B321_FROST!=='undefined'&&B321_FROST.get(b);
   frames.push({i,staff,joints,mark:!!(v&&v.vent>elapsed&&b.slow>0),vent:fx.some(f=>f.style==='b258Vent')});
   state.push([a.x,a.y,a.hp,a.vx,a.vy,a.ground,a.attack,a.castTime,a.cool.slice(),a.actionLock,a.mobCD,
    a.ammo,tenthCharge(a),a.ult,b.x,b.y,b.hp,b.slow,shots.map(s=>[s.x,s.y,s.vx,s.vy])]);
  }
 }finally{b162PaintArm=arm;b170BeginArms=start;clearInput()}
 return {accepted,frames,state};
}"""


def vent(browser,url):
    pg=page(browser,url)
    out={}
    for side in (-1,1):
        for mode in ('stand','move','air','guard','busy','blocked','casting','hit','overlap','death'):
            out[f'{side}/{mode}']=pg.evaluate(VENT,dict(prepare=lens.PREPARE,side=side,mode=mode))
    pg.close()
    return out


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('--vent',action='store_true')
    args=parser.parse_args()
    with lens.sync_playwright() as pw,pw.chromium.launch(executable_path='/usr/bin/chromium') as browser,lens.serve(args.root.resolve()) as url:
        data=(vent if args.vent else shots)(browser,url)
        args.out.write_text(json.dumps(data,separators=(',',':'))+'\n')
        print({k:r.get('hpTick',r.get('accepted')) for k,r in data.items()})

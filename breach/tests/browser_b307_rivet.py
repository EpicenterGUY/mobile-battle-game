"""B307 Rivet E: verify first contact on a steep line and cover in the live game."""
import argparse
from base64 import b64decode
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

from browser_b307_transitions import ROOT, VIEWPORTS, capture

PROBE = """({prepare,side,low,current})=>{
 const setup=eval(prepare),out={};
 const ok=(v,msg)=>{if(!v)throw Error(msg);};
 for(const scenario of ['mixed','cover','protected']){
  elapsed=35;clearInput();setup({id:'rivet',side,dist:80,charge:2});
  platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
  const [a,standing,ally]=actors;
  const crouched=make(0,1,a.x+side*8);
  resetIdentity(crouched);actors.push(crouched);
  const place=(b,y,crouch)=>Object.assign(b,{x:a.x+side*8,px:a.x+side*8,y,py:y,
      crouch,ground:false,vx:0,vy:0,protect:0,hp:2000,dummy:true});
  place(standing,656,false);place(crouched,650,true);
  a.level=10;a.angle=Math.atan2(-1,side*.08);a.ultLock=0;
  aim={x:side*.08,y:-1};syncFacing(a);
  if(scenario==='cover')walls=[{id:13001,x:a.x-45,y:676,w:90,h:12,hp:1000,max:1000}];
  if(scenario==='protected')crouched.protect=2;
  const target=b66h1bHookTarget(a,195);
  const expected=scenario==='cover'?null:scenario==='mixed'&&current?crouched:standing;
  ok((target||null)===expected,'first target '+scenario+' '+JSON.stringify({current,actual:target?.id,expected:expected?.id}));
  ok(skill(a,1),'Rivet E accepted');
  const chain=B643W_CHAIN.get(a),lock=fx.find(f=>f.style==='b271RivetLock'&&f.owner===a.id);
  ok(chain?.kind==='hook','actual E creates hook');
  const cue=fx.find(f=>f.style==='b271RivetHook'&&f.owner===a.id);
  ok(!!cue,'hook outcome cue exists');
  if(current)ok(cue.art?.latched===!!expected,'hook cue distinguishes actual actor latch from miss');
  if(expected){
   ok(expected.hp<2000&&(expected===standing?crouched:standing).hp===2000,'only selected enemy damaged');
   ok(chain.hooked?.actor===expected&&!!lock,'actual target has chain and lock');
   const y=expected.y-(current&&expected.crouch?20:28);
   ok(Math.abs(chain.target.y-y)<1e-8&&Math.abs(lock.y-y)<1e-8,'contact and lock use target point');
  }else{
   ok(standing.hp===2000&&crouched.hp===2000&&!lock&&!chain.hooked,'cover prevents latch and damage');
   ok(clearLine(a.x,a.y-28,chain.target.x,chain.target.y),'miss ends before cover');
  }
  elapsed+=.10;camX=a.x-vw/scale*.50;camY=a.y-vh/scale*.71;shake=0;render(1,0);
  out[scenario]={selected:expected===crouched?'crouched':expected===standing?'standing':null,
    standingDamage:2000-standing.hp,crouchedDamage:2000-crouched.hp,
    chain:chain.target,lock:lock?{x:lock.x,y:lock.y}:null,image:cv.toDataURL().split(',')[1]};
 }
  // Six actors, including two allies between Rivet and the enemy line.
  // A narrow wall covers the first enemy's attachment point but not its nearest hitbox edge.
  for(const scenario of ['team-open','team-edge']){
   elapsed=38;clearInput();setup({id:'rivet',side,dist:100,charge:2});
   platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
   const [a,near,ally]=actors;
   const add=(team,dx,y)=>{
    const b=make(0,team,a.x+side*dx);resetIdentity(b);actors.push(b);
    return Object.assign(b,{x:a.x+side*dx,px:a.x+side*dx,y,py:y,crouch:false,ground:y===750,vx:0,vy:0,protect:0,hp:2000,dummy:true});
   };
   const next=add(near.team,140,730),far=add(near.team,165,750),ally2=add(a.team,75,730);
   Object.assign(near,{x:a.x+side*100,px:a.x+side*100,y:750,py:750,crouch:false,ground:true,hp:2000,protect:0});
   Object.assign(ally,{x:a.x+side*45,px:a.x+side*45,y:750,py:750,hp:2000,protect:0});
   a.angle=side===1?0:Math.PI;a.level=10;a.ultLock=0;aim={x:side,y:0};syncFacing(a);
   if(scenario==='team-edge'){
    walls=[{id:13002,x:a.x+side*95-2,y:716,w:4,h:12,hp:1000,max:1000}];
    ok(bodyContact(a.x,a.y-28,near,195,a.angle),'edge of near enemy remains exposed');
    ok(!clearLine(a.x,a.y-28,near.x,near.y-28),'near attachment is obstructed');
    ok(clearLine(a.x,a.y-28,next.x,next.y-28),'second attachment remains open');
   }
   const expected=scenario==='team-edge'&&current?next:near;
   ok(actors.length===6&&actors.filter(b=>b.team===a.team).length===3,'three actors on each team');
   ok(b66h1bHookTarget(a,195)===expected,'six actor first valid target '+scenario);
   ok(skill(a,1),'six actor actual E');
   const chain=B643W_CHAIN.get(a),lock=fx.find(f=>f.owner===a.id&&f.style==='b271RivetLock');
   ok(chain?.hooked?.actor===expected&&!!lock,'chain and lock identify selected opponent');
   ok([near,next,far,ally,ally2].every(b=>b===expected?b.hp<2000:b.hp===2000),'exactly one enemy takes hook damage; allies unharmed');
   if(current)ok(clearLine(a.x,a.y-28,chain.target.x,chain.target.y),'hook attachment is physically visible');
   elapsed+=.10;camX=a.x-vw/scale*.50;camY=a.y-vh/scale*.71;shake=0;render(1,0);
   out[scenario]={selected:expected===near?'near':'next',damage:[near,next,far,ally,ally2].map(b=>2000-b.hp),
    chain:chain.target,lock:{x:lock.x,y:lock.y},image:cv.toDataURL().split(',')[1]};
  }
  // Once the active attachment is lost it must never jump or relatch.
  if(current)for(const scenario of ['range','cover','life']){
   elapsed=39;clearInput();setup({id:'rivet',side,dist:100,charge:2});
   platforms=[{x:0,y:750,w:W}];walls=[];
   const [a,b]=actors;
   const place=dx=>Object.assign(b,{x:a.x+side*dx,px:a.x+side*dx,y:750,py:750,
      ground:true,crouch:false,vx:0,vy:0,knock:0,protect:0,dummy:true,hp:2000});
   place(100);a.level=10;a.angle=side===1?0:Math.PI;aim={x:side,y:0};syncFacing(a);
   ok(skill(a,1),'release fixture E');
   const z=B643W_CHAIN.get(a);
   ok(z?.hooked?.actor===b,'initial attachment');
   for(let i=0;i<7;i++)tick(STEP);
   place(120);tick(STEP);
   const last={...z.target};
   ok(z.hooked?.actor===b&&Math.hypot(last.x-b.x,last.y-(b.y-(b.crouch?20:28)))<1e-6,'tracks moved target on simulation step');
   if(scenario==='range')place(350);
   else if(scenario==='cover')walls=[{id:13003,x:a.x+side*60-3,y:700,w:6,h:50,hp:1000,max:1000}];
   else b.lifeStart+=1;
   tick(STEP);
   ok(z.releaseAt!=null&&!z.hooked&&!z.contact,'one-way release '+scenario);
   ok(z.target.x===last.x&&z.target.y===last.y,'release keeps last valid endpoint');
   const releasedAt=z.releaseAt;
   walls=[];place(80);tick(STEP);tick(STEP);
   b643wContact(a,new Set([b.id]));
   ok(!z.hooked&&!z.contact&&z.releaseAt===releasedAt&&z.target.x===last.x&&z.target.y===last.y,'return or delayed contact cannot relatch');
   const captureRelease=(phase)=>{
    camX=a.x-vw/scale*.50;camY=a.y-vh/scale*.71;shake=0;render(1,0);
    out['release-'+scenario+phase]={selected:'released',chain:{...z.target},releaseAt:releasedAt,
       releaseScale:z.releaseScale,time:elapsed-z.at,image:cv.toDataURL().split(',')[1]};
   };
   captureRelease('');
   for(let i=0;i<4;i++)tick(STEP);
   ok(!z.hooked&&!z.contact&&z.target.x===last.x&&z.target.y===last.y,'mid-retraction endpoint remains fixed');
   captureRelease('-retract');
   while(elapsed-z.at<z.life)tick(STEP);
   b643wContact(a,new Set([b.id]));
   ok(!z.hooked&&!z.contact&&z.releaseAt===releasedAt,'expired hook ignores delayed contact');
   captureRelease('-expired');
  }
  elapsed=40;clearInput();setup({id:'rivet',side,dist:280});
  platforms=[{x:0,y:750,w:W}];walls=[];
  const a=me,origin={x:a.x-side*72,y:a.y-28};
  a.angle=side===1?0:Math.PI;a.dash=0;a.actionLock=0;
  ok(b63Recast(a,{kind:'rivetRecall',slot:0,origin}),'recall accepted');
  const recall=fx.find(f=>f.style==='b73Rivet'&&f.owner===a.id);
  ok(!!recall&&a.vx*side<0&&Math.cos(recall.angle)*side<0,'return cue and velocity point to origin');
  if(current)ok(Math.abs(recall.r-72)<1e-8,'return cue does not overshoot nearby origin');
  elapsed+=.10;camX=a.x-vw/scale*.50;camY=a.y-vh/scale*.71;shake=0;render(1,0);
  out.recall={selected:'origin',range:recall.r,angle:recall.angle,image:cv.toDataURL().split(',')[1]};
 return out;
}"""


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=ROOT)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--baseline',action='store_true')
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as p, p.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        for viewport in VIEWPORTS:
            for side in (1,-1):
                result=capture(browser,args.root,viewport,side,not args.baseline,probe=PROBE)
                key=f'{viewport[0]}-{side:+d}'
                for name,row in result.items():
                    (args.out/f'{key}-{name}.png').write_bytes(b64decode(row.pop('image')))
                (args.out/f'{key}.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
                print(key,{name:row['selected'] for name,row in result.items()},flush=True)


if __name__=='__main__':
    main()

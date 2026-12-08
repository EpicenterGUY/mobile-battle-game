"""Isolated Quiver Q/precision E runtime candidate checks, plus non-target combat comparisons."""
import argparse, json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_b293 import FREEZE_LOOP
from browser_b300 import COMBAT
from browser_quality import serve
from browser_regression import PREPARE, OBSERVE, ROOT, select_hero

CASES = """prepare=>{
 const fixture=eval(prepare), result=[];
 const assert=(v,msg)=>{if(!v)throw Error(msg)};
 // Inspect scheduled tone parameters without depending on browser autoplay.
 const signatures=[];
 for(const [kind,stage] of [['outbound',0],['return',0],['precision',0],['volley',0],['volley',1],['volley',2]]){
  const calls=[];bQImpactSound(kind,40,false,stage,(...args)=>calls.push(args));
  assert(calls.length===2&&calls.every(a=>a[0]>0&&a[1]>0&&a[2]>0&&a[3]>0&&a[3]<=.36),'bounded two-voice sound');
  signatures.push(JSON.stringify(calls));
 }
 assert(new Set(signatures).size===6,'distinct impact sound signatures');
 const soundEvents=[], feedbackEvents=[];
 const originalImpact=bQImpactSound,originalFeedback=bQFeedback;
 bQImpactSound=(kind,n,received,stage)=>{soundEvents.push({kind,received,stage});originalImpact(kind,n,received,stage);};
 bQFeedback=(actor,kind)=>{if(actor===me)feedbackEvents.push(kind);originalFeedback(actor,kind);};
 function setup(form=0,ammo=4,dist=120){
  soundEvents.length=feedbackEvents.length=0;lastImpactSound=lastReceivedSound=-10;
  elapsed=35;paused=true;clearInput();fixture({id:'quiver',dist});
  platforms=[{x:0,y:750,w:W}];me.arrivalAt=-100;me.ammo=ammo;
  me.angle=0;syncFacing(me);b132State(me).form=form;me.ult=100;
 }
 function muzzleCue(s,type){
  const cues=fx.filter(f=>f.kind==='b134'&&f.hero===68&&f.type===type);
  assert(cues.length===1,'exactly one launch cue: '+type);
  const f=cues[0];assert(Math.hypot(f.x-s.launchX,f.y-s.launchY)<1e-6,'muzzle origin: '+type);
  assert(Math.abs(Math.sin(f.angle-Math.atan2(s.vy,s.vx)))<1e-6&&Math.cos(f.angle-Math.atan2(s.vy,s.vx))>.999,'muzzle direction: '+type);
  assert(!fx.some(f=>f.kind==='b134'&&f.hero===68&&(f.type==='ult'||f.type==='e')),'no obsolete cast fan');return f;
 }
 function impacts(type){return fx.filter(f=>f.kind==='b134'&&f.hero===68&&f.type===type);}
 function advance(n,hook){
  for(let i=0;i<n;i++){elapsed+=1/120;if(hook)hook(i);simulateShots(1/120);}
 }
 for(const form of [0,1])for(const ammo of [1,2,4]){
  setup(form,ammo);const target=actors[1],hp=target.hp;
  assert(skill(me,2),'Q rejected');const s=shots.find(s=>s.bQReturnPhase===0);
  assert(s&&me.ammo===0&&s.n===ammo*10.5,'outbound Q ammo/damage');
  assert(muzzleCue(s,'quiverQLaunch').stage===ammo,'charge reflects ammunition, not projectile count');render(1,0);
  advance(40);assert(target.hp<hp,'outbound contact');const after=target.hp;
  assert(impacts('quiverOutboundHit').length===1&&!impacts('quiverReturnHit').length,'outbound cue once');render(1,0);
  advance(3);assert(s.bQReturnPhase===1&&s.vx<0&&s.n===ammo*12.5,'reverse phase');
  const anchor=impacts('quiverReturnPoint');
  assert(anchor.length===1&&anchor[0].x===me.x&&anchor[0].y===me.y-28,'return point at the sampled owner position');
  render(1,0);advance(55);assert(target.hp<after,'return contact');
  assert(impacts('quiverReturnHit').length===1,'return cue once');render(1,0);
  assert(!shots.includes(s),'return ends');
  assert(soundEvents.map(e=>e.kind).join(',')==='outbound,return','one local impact sound per pass');
  assert(feedbackEvents.join(',')==='turn','one return transition cue');
  result.push({form,ammo,outbound:hp-after,return:after-target.hp});
 }
 setup(0,4,900);assert(skill(me,2),'aim change Q');const moving=shots.at(-1);
 advance(38);me.y=me.py=640;advance(5);
 assert(moving.bQReturnPhase===1&&moving.vy<0,'return samples relocated owner');
 const vx=moving.vx,vy=moving.vy;me.y=700;advance(3);assert(moving.vx===vx&&moving.vy===vy,'no homing after turn');
 setup(0,4);walls=[{id:999,x:me.x+80,y:630,w:12,h:120,hp:2000,max:2000}];
 assert(skill(me,2),'wall Q');const hp=actors[1].hp;advance(90);
 assert(actors[1].hp===hp&&!shots.length,'wall blocks Q');assert(!impacts('quiverOutboundHit').length&&!impacts('quiverReturnHit').length,'wall is not a confirmed actor hit');assert(!soundEvents.length,'wall is not a confirmed impact sound');
 setup(0,4,900);assert(skill(me,2),'death Q');me.hp=0;advance(90);assert(!shots.length,'death cancels turnaround');
 setup(0,4,120);assert(skill(me,1),'precision E');assert(me.ammo===3,'E cost');
 muzzleCue(shots.at(-1),'quiverPrecisionLaunch');render(1,0);
 advance(25);assert(me.ammo===4,'E actual hit refunds once');
 assert(fx.filter(f=>f.kind==='b134'&&f.type==='quiverRecover').length===1,'one recovery cue');
 assert(impacts('quiverPrecisionHit').length===1,'precision impact once');assert(soundEvents.map(e=>e.kind).join(',')==='precision'&&feedbackEvents.join(',')==='recover','precision hit and recovery audio');render(1,0);
 setup(0,4,900);actors[1].y=actors[1].py=490;assert(skill(me,1),'miss E');advance(100);assert(me.ammo===3,'miss cannot refund');assert(!impacts('quiverPrecisionHit').length,'miss has no confirmed cue');assert(!soundEvents.length&&!feedbackEvents.length,'miss has no confirmed audio');
 setup(0,4,120);actors[1].protect=10;assert(skill(me,1),'protected E');advance(100);assert(me.ammo===3,'protected cannot refund');assert(!impacts('quiverPrecisionHit').length,'protected has no confirmed cue');assert(!soundEvents.length&&!feedbackEvents.length,'protection has no confirmed audio');
 // Multiple enemy contacts must not mint extra ammunition.
 setup(0,2,120);const first=actors[1],second=make(0,1,me.x+240);
 resetIdentity(second);second.y=second.py=750;second.ground=true;second.protect=0;
 second.vx=second.vy=0;second.dummy=true;second.hp=2000;actors.push(second);
 assert(skill(me,1),'multi-target precision E');assert(me.ammo===1,'multi-target initial cost');
 advance(100);assert(first.hp<2000&&second.hp<2000,'precision E actually pierces two foes');
 assert(me.ammo===2,'precision E can refund only once');assert(impacts('quiverPrecisionHit').length===2,'one precision impact per damaged target');
 // The return phase must not turn repeatedly or hit the same foe on consecutive frames.
 setup(1,4,120);const foe=actors[1];assert(skill(me,2),'Q phase uniqueness');
 const round=shots.find(s=>s.bQReturnPhase===0);let hpSteps=0,lastHP=foe.hp;
 advance(100,()=>{if(foe.hp<lastHP)hpSteps++;lastHP=foe.hp;});
 assert(hpSteps===2&&!shots.includes(round),'one contact per pass; no extra rebound');
 // Actual burst damage and per-round confirmed cues.
 setup(1,4,120);assert(skill(me,1),'burst hit setup');
 for(let i=0;i<70;i++){elapsed+=1/120;b132Tick(me);simulateShots(1/120);}
 const hitCues=impacts('quiverVolleyHit');assert(hitCues.map(f=>f.stage).join(',')==='0,1,2','one impact for each damaging volley round');assert(soundEvents.map(e=>e.kind+e.stage).join(',')==='volley0,volley1,volley2','distinct audio on each volley beat');render(1,0);
 // Burst reserves once, reads each new aim, and prevents action overlap.
 setup(1,4,900);assert(skill(me,1),'burst E rejected');
 assert(me.ammo===1&&shots.length===1&&bQVolleyActive(me),'burst reservation');
 assert(!skill(me,0)&&!skill(me,2)&&!basic(me)&&!mobility(me,1),'burst action lock');
 const count=shots.length;reload(me);assert(me.reload===0,'burst reload lock');
 elapsed+=.10;b132Tick(me);assert(shots.length===count,'no premature second shot');
 me.angle=-.35;elapsed+=.03;b132Tick(me);
 assert(shots.length===2&&shots.at(-1).vy<0&&me.ammo===1,'second round follows aim');
 me.angle=.35;elapsed+=.13;b132Tick(me);
 assert(shots.length===3&&shots.at(-1).vy>0&&!bQVolleyActive(me)&&me.ammo===1,'third round follows aim');
 assert(shots.map(s=>s.bQVolleyStage).join(',')==='0,1,2','one projectile per beat');
 const volley=fx.filter(f=>f.kind==='b134'&&f.type==='quiverVolley');
 assert(volley.length===3,'one FX per muzzle');
 for(const [i,s] of shots.entries())assert(Math.hypot(volley[i].x-s.launchX,volley[i].y-s.launchY)<1e-6&&Math.cos(volley[i].angle-Math.atan2(s.vy,s.vx))>.999,'volley FX tracks aim');
 assert(fx.filter(f=>f.kind==='b134'&&f.type==='quiverReserve').length===1,'one reservation cue');
 render(1,0);
 setup(1,2,900);assert(!skill(me,1)&&me.ammo===2&&!shots.length,'insufficient burst ammo');
 setup(1,4,900);assert(skill(me,1),'death burst');me.hp=0;
 elapsed+=.3;b132Tick(me);assert(!b132State(me).volley&&shots.length===1,'death cancels reserved shots');
 setup(1,4,900);assert(skill(me,1),'respawn burst');resetIdentity(me);
 elapsed+=.3;b132Tick(me);assert(!b132State(me).volley&&shots.length===1,'reset cancels reserved shots');
 // A defender hears confirmed contacts, without the shooter's turn feedback.
 setup(0,4,190);assert(skill(me,2),'defender audio setup');
 const caster=me;
 try{
  me=actors[1];advance(88);
  assert(soundEvents.length===2&&soundEvents.every(event=>event.received),'defender hears both confirmed passes');
  assert(!feedbackEvents.length,'return feedback remains local to the caster');
 }finally{me=caster;}
 // The shorter outward leg must narrow AI and touch targeting reach too.
 assert(TOUCH_REACH[68][3]===BOT_STYLE[68].ult&&BOT_STYLE[68].ult<650,'turnaround targeting limit');
 setup(0,4,800);assert(b132Bot(me,actors[1],800)&&!shots.some(s=>s.bQReturnPhase===0)&&me.ult===100,'AI holds Q outside reach');
 setup(0,4,315);assert(b132Bot(me,actors[1],315)&&shots.some(s=>s.bQReturnPhase===0),'AI uses Q inside reach');
 setup(0,0,120);assert(!skill(me,2)&&me.ult===100&&!shots.length,'empty magazine preserves Q charge');
 setup(0,4,200);me.transcend=true;assert(skill(me,2),'ascended Q');
 const asc=shots.at(-1);assert(asc.n===46&&asc.bQReturnDamage===54,'ascension splits +8 between the two legs');
 // Both stance-switch directions retain the speed benefit and show the resulting stance.
 for(const form of [0,1]){setup(form,4,900);assert(skill(me,0),'switch rejected');
  assert(b132State(me).form===1-form&&me.auxSpeedT>0&&me.auxSpeedValue>=.10,'stance and speed');
  const cues=fx.filter(f=>f.kind==='b134'&&f.type==='quiverSwitch');
  assert(cues.length===1&&cues[0].form===1-form&&!shots.length,'switch depicts new stance without firing');render(1,0);
 }
 bQImpactSound=originalImpact;bQFeedback=originalFeedback;
 return result;
}"""

def capture(browser, root, candidate):
    with serve(root) as url, browser.new_context(viewport={"width":1280,"height":800},service_workers="block") as context:
        page=context.new_page()
        errors=[]
        page.on("pageerror", lambda e:errors.append(str(e)))
        page.add_init_script(FREEZE_LOOP)
        page.goto(url)
        select_hero(page,68)
        page.evaluate(OBSERVE)
        page.evaluate("window.qaManualFrames=true")
        result=page.evaluate(COMBAT,dict(prepare=PREPARE,heroes=["vark","nox","meridian","updraft","lattice"],capture=False,current=True))
        if candidate:
            print(json.dumps(page.evaluate(CASES,PREPARE)),flush=True)
        assert not errors,errors
        return result

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--reference",type=Path,required=True)
    args=p.parse_args()
    with sync_playwright() as pw, pw.chromium.launch(executable_path="/usr/bin/chromium") as browser:
        before=capture(browser,args.reference,False)
        after=capture(browser,ROOT,True)
        assert before==after,"non-target combat changed"
        print("Matched non-target timelines:",len(after))
if __name__=="__main__":
    main()

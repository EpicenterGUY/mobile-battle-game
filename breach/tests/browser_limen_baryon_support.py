"""Limen built platforms and Baryon shield-dependent team lift, controlled native mechanics."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_quality import serve

ROOT=Path(__file__).resolve().parents[2]
PROBE=r"""({provider,recipient,variant,charge})=>{
  deckMode='ascension';start();paused=true;
  elapsed=30;uid=0;actors=[];shots=[];fx=[];feed=[];mapInit();resetTactics();
  const x=6000,g=750,pad=610,upper=provider===57?330:500;
  platforms=[{x:0,y:g,w:W},{x:x-160,y:upper,w:320}];walls=[];
  const s=make(provider,0,x-55),a=make(recipient,0,x),enemy=make(recipient,1,x);
  me=make(0,0,210,true,true);actors=[s,a,enemy];clearInput();
  for(const t of actors){
    placeBR(t,{x:t===s?x-55:x,y:g},0);
    t.level=6;recalcBuild(t);t.hp=maxHP(t);t.angle=0;t.face=1;
  }
  const jump=t=>{
    let apex=t.y,minY=t.y,owner=null;
    for(let i=0;i<240;i++){
      elapsed+=STEP;physics(t,STEP,0,i===0,false);
      if(i===0)owner=t.b163Lift?.owner===s;
      minY=Math.min(minY,t.y);
      if(i>0&&t.ground)return {landing:t.y,apex:apex-minY,owner};
    }return {landing:null,apex:apex-minY,owner};
  };
  const put=(t,y)=>{t.x=t.px=x;t.y=t.py=y;t.vx=t.vy=0;t.ground=true;};
  const row={provider:HERO[provider].id,recipient:HERO[recipient].id,variant,charge};
  const check=(ok,reason)=>{if(!ok)throw Error(reason+' '+JSON.stringify(row));};
  if(provider===57){
    s.mutations=[variant,0];s.brain.supportPoint={x,y:pad};
    row.accepted=!!skill(s,0);s.brain.supportPoint=null;
    row.queued=s.b293Builds?.length||0;
    check(row.accepted&&row.queued===1,'build queue');
    elapsed+=.18;b293LimenTick(s);
    const f=b66nPlatforms().find(p=>p.owner===s);
    row.platform=f?{x:f.x,y:f.y,w:f.w,boost:f.b163Boost}:null;
    check(!!f&&f.y===pad,'actual platform');
    row.first=jump(a);check(row.first.landing===pad&&!row.first.owner,'normal landing on built platform');
    put(enemy,pad);
    row.enemyBoost=b163JumpBoost(enemy,false);
    row.boost=b163JumpBoost(a,false);
    const plan=b164LiftPlan(a,x,upper);
    row.valid=!!plan&&b168LiftValid(a,plan);
    row.second=jump(a);
    const expected=[1.35,1.45,1.22][variant];
    // The alternative may not reach a 280px gap; route margin is separately checked.
    row.expectedUpper=variant!==2;
    check(Math.abs(row.boost-expected)<1e-6&&row.enemyBoost===1&&row.second.owner,'boost isolation');
    check(row.valid===row.expectedUpper&&row.second.landing===(row.expectedUpper?upper:pad),'route and landing');
    put(a,pad);row.reenter=b163JumpBoost(a,false);
    check(row.reenter===1,'one use per platform per life');
    elapsed=f.until+.01;b293LimenTick(s);
    row.expired=!b66nPlatforms().includes(f);check(row.expired,'platform expiry');
  }else{
    s.mutations=[0,variant];b132State(s).n=charge;
    row.accepted=!!skill(s,1);
    const z=b132State(s),f=b163Winds(s).find(p=>p.slot==='gravity');
    row.shield=z.shield;row.boost=b163JumpBoost(a,false);
    row.enemyBoost=b163JumpBoost(enemy,false);
    const expected=1.25+charge*.05;
    check(row.accepted&&!!f&&Math.abs(row.boost-expected)<1e-6&&row.enemyBoost===1,'gravity cast');
    const plan=b164LiftPlan(a,x,upper);
    row.valid=!!plan&&b168LiftValid(a,plan);
    row.jump=jump(a);
    check(row.valid&&row.jump.owner&&row.jump.landing===upper,'assisted landing');
    put(a,g);row.reenter=b163JumpBoost(a,false);check(row.reenter===1,'one use per field per life');
    // Fresh ally life isolates the shield-depletion gate from the consumed-field gate.
    a.lifeStart+=.001;
    row.freshBoost=b163JumpBoost(a,false);
    check(row.freshBoost>1,'field still live');
    for(let i=0;i<20&&z.shield>0;i++)hit(enemy,s,20);
    row.shieldAfter=z.shield;row.sourceAlive=b47Live(s);
    row.afterBreak=b163JumpBoost(a,false);
    check(row.sourceAlive&&row.shieldAfter===0&&row.afterBreak===1,'shield break removes field');
  }
  return row;
}"""


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--browser',required=True)
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    args.out.parent.mkdir(parents=True,exist_ok=True)
    rows=[]
    with serve(ROOT) as url,sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=args.browser)
        for recipient in (3,12):
            for provider,variant,charge in [(57,v,0) for v in range(3)]+[(65,v,n) for v in range(3) for n in (0,3)]:
                with browser.new_context(service_workers='block') as ctx:
                    page=ctx.new_page()
                    errors=[]
                    page.on('pageerror',lambda e:errors.append(str(e)))
                    page.goto(url)
                    page.locator('#btEnter').click()
                    assert page.evaluate('HERO[57].id==="limen"&&HERO[65].id==="baryon"')
                    row=page.evaluate(PROBE,dict(provider=provider,recipient=recipient,variant=variant,charge=charge))
                    assert not errors,errors
                    rows.append(row)
                    args.out.write_text(json.dumps(rows,indent=2,allow_nan=False))
                    print(row,flush=True)
        browser.close()


if __name__=='__main__':
    main()

"""B293 evidence from the live Chromium engine and the normal game controls."""

import argparse
from base64 import b64decode
from io import BytesIO
from pathlib import Path

from PIL import Image

from playwright.sync_api import sync_playwright

from browser_quality import RENDER_POSES, serve
from browser_regression import OBSERVE, PREPARE, ROOT, prepare, screenshot, select_hero

HEROES = {57: "limen", 58: "shigure", 59: "monolith", 21: "barrage", 22: "onyx", 23: "cantor"}


def setup(page, url, hero, out):
    page.goto(url)
    select_hero(page, hero)
    page.evaluate(OBSERVE)
    prepare(page, HEROES[hero], dist=155, transcend=True)
    page.evaluate("platforms=[{x:0,y:750,w:W}]")
    screenshot(page, out, HEROES[hero]+"-training")


def limen(page, out):
    detail = page.evaluate("""() => {
     const a=me, ally=actors[2], foe=actors[1], origin=a.x;
     const test=(condition,message)=>{if(!condition)throw Error(message);};
     const cast=(k,p,v=0)=>{
      a.castTime=a.actionLock=0;a.cool=[0,0];a.ult=100;a.mutations[k]=v;
      a.qaCastPoint=p;try{return skill(a,k);}finally{a.qaCastPoint=null;}
     };
     const renderOnce=()=>{shake=0;render(1,0);};
     const time=(seconds, applyTick=true)=>{
      for(let i=0;i<Math.ceil(seconds/STEP);i++){
       elapsed+=STEP;
       if(applyTick)updateHero(a,STEP);
       updateHeroFields(STEP);
      }
     };
     paused=true;
     const first=navTopology(),p={x:origin+45,y:640};
     test(cast(0,p),'SHIFT cast');
     test(!b66nPlatforms().length&&a.b293Builds.length===1,'preview has no collision');
     renderOnce();
     time(.19);
     const pad=b66nPlatforms()[0],second=navTopology();
     test(pad&&pad.w===125&&pad.y===640&&second!==first&&second.surfaces.includes(pad),'install invalidates cache');
     test(second===navTopology(),'cache reused');
     for(const b of [ally,foe]){
      b.x=b.px=p.x;b.y=b.py=750;b.vx=b.vy=0;b.ground=true;
      test(b66n2cPlatformPlan(b,p.x,p.y)?.land===p.x,'AI route for team '+b.team);
      for(let i=0;i<155;i++)physics(b,STEP,0,i===0,false);
      test(b.ground&&b.y===pad.y,'real physical landing for team '+b.team);
     }
     a.x=a.px=p.x;a.y=a.py=p.y;a.ground=true;
     Object.assign(foe,{x:p.x,px:p.x,y:750,py:750,ground:true,vy:0,vx:0,dummy:false,botTimer:0});
     let botLanded=false;
     for(let i=0;i<130&&!botLanded;i++){
      elapsed+=STEP;bot(foe,STEP);
      botLanded=foe.ground&&foe.y===pad.y;
     }
     test(botLanded,'enemy bot actually jumps onto the installed surface');
     foe.dummy=true;
     a.x=a.px=origin;a.y=a.py=750;a.ground=true;a.hp=maxHP(a);a.knock=0;a.vx=a.vy=0;
     walls=[{x:origin+90,y:670,w:80,h:80,hp:99,max:99,id:3}];
     test(!b66nSite(a,{x:origin+145,y:665},125),'wall rejects pads');
     walls=[];
     test(!b66nSite(a,p,125),'overlap rejected');
     const untouched=foe.hp;
     test(cast(1,{x:p.x,y:p.y-24}),'linked E cast');
     test(foe.hp<untouched&&foe.slow>0,'linked E damages and slows');
     const boost=b163JumpBoost(ally,false),enemyBoost=b163JumpBoost(foe,false);
     test(boost>1&&enemyBoost===1,'only allies receive launch boost');
     elapsed=pad.until-.04;renderOnce();
     time(.05);
     test(!b66nPlatforms().length&&navTopology()!==second&&!navTopology().surfaces.includes(pad),'expiry invalidates');
     for(const b of [ally,foe]){
      for(let i=0;i<125;i++)physics(b,STEP,0,false,false);
      test(b.ground&&b.y===750,'expiry falls and lands for team '+b.team);
     }
     const ladder={x:origin+22,y:649};
     test(cast(2,ladder),'Q cast');
     time(.78);
     test(b66nPlatforms().length===3&&b66nPlatforms().every(p=>p.w===108),'Q creates three solid rungs');
     renderOnce();
     return {sites:b66nPlatforms().map(p=>[p.x,p.y,p.w]),boost,enemyBoost,cues:qa.cues.map(c=>c.style)};
    }""")
    assert "b293DeckBuild" in detail["cues"] and "b293DeckFade" in detail["cues"], detail
    screenshot(page, out, "limen-ultimate", world=True)
    print("Limen preview, placement, both teams' landings, AI routes, linked E, expiry, 3 Q rungs", detail, flush=True)


COMBAT_FIXTURE = """() => {
 paused=true;
 const a=me,b=actors[1],ally=actors[2];
 const require=(v,message)=>{if(!v)throw Error(message);};
 const position=(actor,x,y=750)=>{
  Object.assign(actor,{x,px:x,y,py:y,ground:true,vx:0,vy:0,protect:0,knock:0,dash:0});
 };
 const reset=(distance=100)=>{
  position(a,465);position(b,465+distance);position(ally,383);
  Object.assign(a,{actionLock:0,castTime:0,attack:0,basicArt:false,basicArtT:0,cool:[0,0],shot:0,ult:100,ultLock:0,angle:0,face:1});
  b.hp=2000;walls=[];shots=[];heroFields=[];qa.cues.length=0;
 };
 const step=(duration,move=false)=>{
  for(let i=0;i<Math.ceil(duration/STEP);i++){
   elapsed+=STEP;updateHero(a,STEP);
   a.attack=Math.max(0,a.attack-STEP);a.castTime=Math.max(0,a.castTime-STEP);
   if(move){physics(a,STEP,0,false,false);a.dash=Math.max(0,a.dash-STEP);}
   simulateShots(STEP);updateHeroFields(STEP);
  }
 };
 return {a,b,ally,require,position,reset,step};
}"""


def combat(page, actions):
    return page.evaluate("({setup,actions}) => eval(actions)(eval(setup)())",
                         {"setup": COMBAT_FIXTURE, "actions": actions})


def shigure(page, out):
    result = combat(page, """({a,b,require,position,reset,step})=>{
     reset(90);
     require(basic(a),'basic input');
     step(.075);require(b.hp===2000,'draw anticipation');
     step(.06);require(b.hp<2000,'draw contact');
     reset(104);
     require(skill(a,0),'draw dash');
     step(.28,true);
     require(b67fMarks(a).some(m=>m.target===b)&&b.hp<2000,'dash movement and slash mark');
     a.dash=0;a.actionLock=0;a.castTime=0;a.cool[1]=0;
     position(a,b.x-85,b.y);a.angle=0;
     require(skill(a,1),'follow-up input');
     step(.15);
     const hp=b.hp;
     require(!b67fMarks(a).length&&a.sgEchoes.length===1,'mark consumed at E contact');
     step(.19);
     require(b.hp<hp&&qa.cues.some(c=>c.style==='b293DrawEchoHit'),'delayed echo landed');
     const echo=b.hp-hp;
     reset(95);b67fMark(a,b);
     require(skill(a,1),'dodge fixture E');step(.15);
     const dodgeHP=b.hp;
     position(b,b.x+130);
     step(.2);
     require(b.hp===dodgeHP&&qa.cues.some(c=>c.style==='b293DrawEchoMiss'),'target evades fixed echo');
     reset(85);
     require(skill(a,2),'ultimate cast');
     const hitTimes=[];
     for(let i=0;i<82;i++){
      const hp=b.hp;step(STEP);if(b.hp<hp)hitTimes.push(i+1);
     }
     require(hitTimes.length===3,'three ultimate damage frames '+hitTimes);
     require(qa.cues.filter(c=>c.style==='b293DrawSlash').map(c=>c.art.stage).join()==='0,1,2','three stage cues');
     render(1,0);
     return {echo,hitTimes};
    }""")
    screenshot(page, out, "shigure-ultimate", world=True)
    print("Shigure draw/dash/motion, mark, escapable fixed echo and three ultimate hits", result, flush=True)


def monolith(page, out):
    result = combat(page, """({a,b,require,position,reset,step})=>{
     const wall=(x,id)=>({x,y:640,w:18,h:110,hp:330,max:330,id});
     const fireThrough=(count,prepared)=>{
      reset(390);
      if(prepared){require(skill(a,1),'deploy E');a.actionLock=0;a.castTime=0;}
      walls=Array.from({length:count},(_,i)=>wall(640+i*80,i+1));
      a.mlStable=1;
      require(skill(a,0),'prepared fire');
      step(.57);
      return [b.hp,...walls.map(w=>w.hp)];
     };
     const mobile=fireThrough(1,false);
     require(mobile[0]===2000&&mobile[1]<330,'mobile shot hits and stops at cover');
     const braced=fireThrough(1,true);
     require(braced[0]<2000&&braced[1]<mobile[1]&&b293MonolithBase(a)?.loaded===false,'mounted shot penetrates and uses one breach round');
     a.actionLock=a.castTime=0;a.cool[0]=0;
     b.hp=2000;require(skill(a,0),'second shot');step(.5);
     require(b.hp===2000,'no second penetrating round');
     const blocked=fireThrough(2,true);
     require(blocked[0]===2000&&blocked[2]<330,'second wall stops same round');
     position(a,a.x+20);step(.02);
     require(!a.mlBase&&qa.cues.some(c=>c.style==='b293SiegeFold'),'movement folds the base');
     reset(390);walls=[wall(650,1)];a.mlStable=.8;
     require(skill(a,2),'Q cast');step(.68);
     require(b.hp<2000&&qa.cues.some(c=>c.art?.ult&&c.style==='b293SiegeMuzzle'),'Q launches independently through one wall');
     render(1,0);
     return {mobile,braced,blocked};
    }""")
    screenshot(page, out, "monolith-ultimate", world=True)
    print("Monolith fixed mount, single siege round, real cover collisions, fold and ultimate", result, flush=True)


def barrage(page, out):
    result = combat(page, """({a,b,require,reset,step})=>{
     reset(320);a.ammo=b111Ammo(a);
     a.angle=-.18;
     walls=[{x:695,y:630,w:36,h:120,hp:150,max:150,id:3}];
     require(basic(a),'grenade input');
     const s=shots.at(-1),start={x:s.x,y:s.y,vy:s.vy},hp=walls[0].hp;
     require(s.b243Gravity>0&&start.vy<0&&s.launchX===s.x,'actual muzzle and upward initial velocity');
     step(.13);
     require(s.vy>start.vy&&s.y<start.y,'flying curved trajectory');
     step(.22);
     const impact=qa.cues.find(f=>f.style==='b293GrenadeContact');
     require(impact&&Math.abs(impact.x-walls[0].x)<3&&impact.r===55&&walls[0].hp<hp,'wall explosion at real collision');
     reset(165);a.qaCastPoint={x:620,y:722};
     require(skill(a,0),'coordinate marking');
     a.qaCastPoint=null;
     const coord=barrageCoord(a);
     require(coord&&coord.x===620,'map coordinate');
     a.actionLock=0;a.castTime=0;
     require(skill(a,2),'barrage Q');
     const shells=heroFields.filter(f=>f.type==='artilleryShell'&&f.b218Stage==='q');
     require(shells.length===4&&shells.every((f,i)=>f.b218Index===i),'four staggered target locations');
     step(1.65);
     require(qa.cues.filter(f=>f.style==='b218Impact'&&f.art?.stage==='q').length===4,'four actual Q impacts');
     render(1,0);
     return {muzzle:start,impact:{x:impact.x,y:impact.y,r:impact.r},points:shells.map(f=>[f.x,f.y])};
    }""")
    screenshot(page, out, "barrage-artillery", world=True)
    print("Barrage grenade arc, actual wall explosion and staggered artillery", result, flush=True)


def onyx(page, out):
    result = combat(page, """({a,b,require,position,reset,step})=>{
     reset(50);
     require(basic(a),'jab input');step(.07);require(b.hp===2000,'jab windup');
     step(.06);
     const jab=qa.cues.find(f=>f.style==='b293FistImpact');
     require(jab?.art.hit&&b.hp<2000&&jab.x>a.x+15&&jab.r===32,'jab follows the lead fist '+JSON.stringify({jab,hp:b.hp,qaOnyx:a.qaOnyx}));
     a.shot=a.actionLock=0;
     require(basic(a),'hook input');step(.16);
     const hook=qa.cues.filter(f=>f.style==='b293FistImpact').at(-1);
     require(hook.art.hook&&hook.art.hit&&hook.r>jab.r,'hook follows the alternate fist');
     reset(105);require(basic(a),'out-of-reach input');step(.18);
     require(b.hp===2000&&qa.cues.some(f=>f.style==='b293FistImpact'&&!f.art.hit),'no damage outside the fist effect');
     reset(55);
     require(skill(a,1),'guard input');
     const counter=onyxParry(a,b,40);
     require(counter<40&&a.onyxRipUntil>elapsed,'timed parry arms counter');
     a.shot=a.actionLock=a.castTime=0;
     require(basic(a),'riposte input');step(.17);
     require(qa.cues.some(f=>f.style==='b293FistImpact'&&f.art.rip&&f.art.hit),'armed counter contacts');
     a.shot=a.actionLock=a.castTime=0;
     require(skill(a,2),'ground slam');
     step(1);
     require(qa.cues.filter(f=>f.style==='b219Quake').length>=3,'three trans ult phases');
     render(1,0);
     return {jab:jab.x-a.x,hook:hook.x-a.x,parry:counter};
    }""")
    screenshot(page, out, "onyx-impact", world=True)
    print("Onyx jab, hook, outer miss, guard riposte and ultimate", result, flush=True)


def cantor(page, out):
    result = combat(page, """({a,b,ally,require,position,reset,step})=>{
     const phrase=(notes)=>{
      reset(52);position(ally,485);ally.hp=maxHP(ally)-75;ally.wardT=ally.auxSpeedT=0;
      a.notes=[];for(const note of notes)addNote(a,note);
      a.qaCastPoint={x:485,y:722};const label=b76cHUD(a);
      require(skill(a,2),'motif ultimate');
      a.qaCastPoint=null;
      const fields=heroFields.filter(f=>f.type==='cantorChord');
      const before={hp:ally.hp,foe:b.hp};
      step(.20);
      return {voices:fields.map(f=>f.b293Voice),label,healed:ally.hp-before.hp,damage:before.foe-b.hp,
       firstHeal:fields[0].heal,firstDamage:fields[0].n,ward:ally.wardT,speed:ally.auxSpeedT};
     };
     const attack=phrase(['A','A']),support=phrase(['S','S']),as=phrase(['A','S']),sa=phrase(['S','A']);
     require(attack.damage>support.damage&&support.healed>attack.healed&&support.ward>attack.ward,'pure score functions differ');
     require(as.damage>sa.damage&&sa.healed>as.healed&&sa.speed>0&&!as.speed,'note ordering changes early combat');
     require(as.label.includes('공격→지원')&&sa.label.includes('지원→공격'),'HUD communicates Q order');
     step(1.32);require(qa.cues.some(f=>f.style==='b66CantorEcho'),'transcend encore cue');
     render(1,0);
     return {attack,support,as,sa};
    }""")
    screenshot(page, out, "cantor-encore", world=True)
    print("Cantor pure scores, mixed ordering, actual heal/guard/speed, HUD and Encore", result, flush=True)


def motion(page, hero, out):
    data = page.evaluate(RENDER_POSES, {"prepare": PREPARE, "hero": hero, "columnCount": 8})
    assert data["id"] == HEROES[hero]
    assert data["limbs"] and all(row[1] < 28 for row in data["limbs"]), data["limbs"]
    if out:
        (out / (HEROES[hero]+"-poses.png")).write_bytes(b64decode(data["data"]))
    print(HEROES[hero], "32 real Canvas poses, both aim sides, run/back/jump/attack/skills", flush=True)


def shigure_sequence(page, out):
    encoded = combat(page, """({a,require,reset,step})=>{
     reset(85);
     require(basic(a),'draw sequence input');
     const sheet=document.createElement('canvas');sheet.width=300;sheet.height=180;
     const target=sheet.getContext('2d'),frames=[],drawn=[];
     for(let i=0;i<15;i++){
      target.fillStyle='#162734';target.fillRect(0,0,300,180);target.save();
      target.translate(142,149);target.scale(1.9,1.9);target.translate(-a.x,-a.y);
      const previous=ctx;ctx=target;
      try{drawActor(a,1);}finally{ctx=previous;target.restore();}
      frames.push(sheet.toDataURL().split(',')[1]);
      drawn.push(b293ShigureSheath(a,b162CommonRig(a,weaponPose(a,true))).b293Blade);
      step(4*STEP);
     }
     require(drawn[0]<.1&&drawn.some(v=>v>.98)&&drawn.at(-1)<.1,'sheath, draw and resheath');
     return frames;
    }""")
    if out:
        frames = [Image.open(BytesIO(b64decode(p))).convert("RGB") for p in encoded]
        frames[0].save(out/"shigure-draw-cut-sheath.gif",save_all=True,
                      append_images=frames[1:],duration=33,loop=0)
    print("Shigure 15 actual draw-to-sheath frames", flush=True)


def mobile(browser, url, out):
    for label, width, height in (("fold7-cover",360,840),("fold7-inner",656,728)):
        with browser.new_context(viewport={"width":width,"height":height},
                                 device_scale_factor=3,has_touch=True,is_mobile=True) as context:
            for hero,name in HEROES.items():
                page=context.new_page()
                errors=[]
                page.on("pageerror",lambda error:errors.append(error.stack or str(error)))
                page.set_default_timeout(6500)
                page.goto(url)
                page.locator("#btEnter").click()
                page.locator(f"[data-hero='{hero}']").click()
                if out:
                    page.locator("#liveHeroPortrait").screenshot(path=out/f"{name}-{label}-selection.png")
                page.locator("#toDeployment").click()
                page.locator("[data-mode=practice]").click()
                page.locator("#b83Preset").select_option("base")
                page.locator("#start").click()
                page.wait_for_function("h=>running&&mode==='practice'&&me.hero===h",arg=hero)
                page.evaluate(OBSERVE)
                page.evaluate(PREPARE,{"id":name,"dist":75 if name in ("onyx","shigure") else 165})
                page.evaluate("platforms=[{x:0,y:750,w:W}];reduceMotion=true")
                page.locator("#fire").tap()
                page.wait_for_function("qa.cues.length>0||me.basicArt||me.attack>0||shots.some(s=>s.a===me)")
                page.wait_for_function("b493Wait(me)<=0")
                if name=="limen":
                    # Mobile taps use auto-aim and the aimed button also accepts a dragged point.
                    page.evaluate("actors[1].x=actors[1].px=me.x+100; actors[1].y=actors[1].py=620")
                page.locator("#touchSkill1").tap()
                page.wait_for_function("me.castKind===0")
                page.wait_for_function("b493Wait(me)<=0")
                page.locator("#touchSkill2").tap()
                page.wait_for_function("me.castKind===1&&visualDensity===2")
                assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
                screenshot(page,out,f"{name}-{label}-low")
                assert not errors, (name,label,errors)
                page.close()
        print(label,"six live selections and low-quality touch basic/SHIFT/E",flush=True)


def aim_sweep(page, url):
    setup(page,url,59,None)
    result=page.evaluate("""({prepare,heroes})=>{
     paused=true;
     const original=b170BeginArms,rows=[];
     let longest=0,grip=0,count=0;
     b170BeginArms=function(a,p,preview){
      if(a===me){
       const arms=armPresentation(p.b437r?.actor||a,p);
       for(const h of [arms.rear,arms.front]){
        if(!Number.isFinite(h.x+h.y))throw Error(HERO[a.hero].id+' hand at '+a.angle);
       }
       if(p.b162Shoulders){
        longest=Math.max(longest,...[arms.rear,arms.front].map((h,i)=>Math.hypot(h.x-p.b162Shoulders[i].x,h.y-p.b162Shoulders[i].y)));
       }
       if((a.hero===21||a.hero===59)&&p.def.front&&!arms.free){
        const z=p.point(...p.def.front);
        grip=Math.max(grip,Math.hypot(z.x-arms.front.x,z.y-arms.front.y));
       }
       count++;
      }
      return original.apply(this,arguments);
     };
     try{
      for(const [hero,id] of heroes){
       eval(prepare)({id});qa.poses.length=0;me.readyPose=1;
       for(const grounded of [true,false])for(const reduced of [false,true]){
        me.ground=grounded;me.vy=grounded?0:-210;reduceMotion=reduced;visualDensity=reduced?2:0;
        for(let i=0;i<72;i++){
         me.angle=i*Math.PI/36;syncFacing(me);b437rUpdate(me,.035);
         ctx.save();ctx.translate(-390,-610);drawActor(me,1);ctx.restore();
        }
       }
       rows.push(HERO[hero].id);
      }
     }finally{b170BeginArms=original;reduceMotion=false;}
     return {rows,longest,grip,count};
    }""",{"prepare":PREPARE,"heroes":list(HEROES.items())})
    assert result["count"] == 1728 and result["longest"] < 28 and result["grip"] < .35, result
    print("1728 actual Canvas frames at 5-degree aim intervals, standing/air, normal/low", result, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hero", choices=HEROES.values())
    parser.add_argument("--screenshots", type=Path)
    parser.add_argument("--mobile-only", action="store_true")
    parser.add_argument("--aim-only", action="store_true")
    args = parser.parse_args()
    if args.screenshots:
        args.screenshots.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p, serve(ROOT) as url:
        browser = p.chromium.launch(executable_path="/usr/bin/chromium")
        if args.aim_only:
            page=browser.new_page(viewport={"width":1280,"height":800})
            errors=[]
            page.on("pageerror",lambda error:errors.append(error.stack or str(error)))
            aim_sweep(page,url)
            assert not errors, errors
            browser.close()
            return
        if args.mobile_only:
            mobile(browser,url,args.screenshots)
            browser.close()
            return
        for hero, name in HEROES.items():
            if args.hero and name != args.hero:
                continue
            with browser.new_context(viewport={"width": 1280, "height": 800}) as context:
                page = context.new_page()
                page.set_default_timeout(6500)
                errors = []
                page.on("pageerror", lambda error: errors.append(error.stack or str(error)))
                setup(page, url, hero, args.screenshots)
                targeted = {"limen": limen, "shigure": shigure, "monolith": monolith,
                            "barrage": barrage, "onyx": onyx, "cantor": cantor}.get(name)
                if targeted:
                    targeted(page, args.screenshots)
                if name == "shigure":
                    shigure_sequence(page, args.screenshots)
                motion(page, hero, args.screenshots)
                assert not errors, errors
        browser.close()


if __name__ == "__main__":
    main()

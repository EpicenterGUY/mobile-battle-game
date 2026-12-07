"""B294 ultimate routes, real Canvas comparisons and optional image evidence."""

import argparse
import json
from base64 import b64decode
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image
from playwright.sync_api import sync_playwright

from browser_quality import RENDER_POSES, serve
from browser_regression import OBSERVE, PREPARE, select_hero

FOCUS = ("arcanum", "sanguis", "astraea", "kestrel", "mantis", "vesper")
FRAMES = {
    "arcanum": 90, "sanguis": 85, "astraea": 67,
    "kestrel": 108, "mantis": 86, "vesper": 69,
}


def matrix(page, output, only_focus=False):
    data = page.evaluate("""([focus,frames,capture,onlyFocus]) => {
      const lab=ultimateStudy;
      return lab.roster.filter(row=>!onlyFocus||focus.includes(row.id)).map(row=>{
       const variants=[];
       for(const ascend of [false,true]){
        const first=lab.reset(row.id,ascend,ascend?'low':'normal',ascend);
        if(!first.accepted)throw Error('cast '+row.id);
        const sample=[],images=[];
        const captureHero=capture&&focus.includes(row.id)&&!ascend;
        for(const at of [0,12,24,36,48,60,72,84,96,108,120,132,144,156,168,180,192,204,216,228,240,360,600,960]){
         sample.push(lab.seek(at));
         if(at<=240&&(captureHero||at===60||at===120)){
          const canvas=lab.paint();
          if(captureHero)images.push(canvas.toDataURL());
         }
        }
        let still=null;
        if(captureHero){
         lab.reset(row.id,false,'normal',false);
         lab.seek(frames[row.id]);still=lab.paint().toDataURL();
        }
        variants.push({sample,images,still});
       }
       return {...row,variants};
      });
    }""", [FOCUS, FRAMES, bool(output), only_focus])
    expected = len(FOCUS) if only_focus else 70
    assert len(data) == len({r["id"] for r in data}) == expected
    if output:
        output.mkdir(parents=True, exist_ok=True)
        for row in data:
            for variant in row["variants"]:
                images = variant.pop("images")
                still = variant.pop("still")
                if images:
                    animation = [Image.open(BytesIO(b64decode(x.split(",", 1)[1]))).convert("RGB") for x in images]
                    animation[0].save(output / f"{row['id']}.gif", save_all=True,
                                      append_images=animation[1:], duration=100, loop=0)
                if still:
                    (output / f"{row['id']}.png").write_bytes(b64decode(still.split(",", 1)[1]))
        (output / "ultimate-trace.json").write_text(json.dumps(data, ensure_ascii=False, indent=2))
    print(f"{expected} × base/transcend accepted, tick 0–960 and Canvas samples", flush=True)
    return {row["id"]: row for row in data}


def compare(browser, url, output):
    for width, height in ((1280, 800), (360, 840), (656, 728)):
        mobile = width != 1280
        page = browser.new_page(viewport={"width": width, "height": height},
                                is_mobile=mobile, has_touch=mobile,
                                device_scale_factor=2 if mobile else 1)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(url + "ultimate-lab.html?pair=arcanum,sanguis")
        page.locator("#controls:not([disabled])").wait_for()
        assert page.locator("article select").first.locator("option").count() == 70
        assert page.locator("article h2").first.inner_text() == "쌍문 대성식"
        page.locator("#pair").select_option("arcanum,arcanum")
        assert "대성식 증폭" in page.locator("article h2").last.inner_text()
        page.locator("#quality").select_option("low")
        page.locator("#team").select_option("enemy")
        page.locator("#time").evaluate("(node) => { node.value=85; node.dispatchEvent(new Event('input')); }")
        assert page.locator("#clock").inner_text() == "0.71초"
        assert page.evaluate("document.scrollingElement.scrollWidth===innerWidth")
        assert page.locator("#stage canvas").first.evaluate("(n) => n.getContext('2d').getImageData(0,0,1,1).data[3]>0")
        if output:
            page.screenshot(path=output / f"study-{width}.png", full_page=True)
        page.locator("#play").click()
        page.wait_for_function("Number(document.querySelector('#time').value)>85")
        page.locator("#play").click()
        assert page.locator("#play").inner_text() == "재생"
        assert not errors, errors
        page.close()
    print("Comparison controls, PC and mobile cover/inner layouts", flush=True)


def operative_cases(browser, url, output):
    setup = """({id,prepare})=>{
     const fixture=eval(prepare), reset=(dist=132,ascend=false)=>{
      fixture({id,dist,transcend:ascend});paused=true;
      elapsed=30;platforms=[{x:0,y:750,w:W}];clearInput();aim={x:1,y:0};
      me.level=6;return [me,actors[1],actors[2]];
     };
     const target=(a,b,k=2,x=b.x,y=b.y-28)=>{
      a.actionLock=a.castTime=0;a.cool=[0,0];a.ult=100;
      a.qaCastPoint={x,y};try{return skill(a,k);}finally{a.qaCastPoint=null;}
     };
     const pass=(required,why)=>{if(!required)throw Error(id+': '+why);};
     const steps=n=>{for(let i=0;i<n;i++)tick(STEP);};
     const move=(b,x,y=b.y)=>Object.assign(b,{x,px:x,y,py:y});
     const wall=(x)=>({id:9999,x,y:650,w:24,h:100,hp:500,max:500});
     let [a,b,ally]=reset();
     if(id==='arcanum'){
      target(a,b,1);target(a,b,0);const before=b.hp;
      pass(target(a,b)&&b75bState(a).runes===0,'consume two prepared runes');
      steps(45);pass(b.hp<before&&fx.some(f=>f.style==='b294ArcWarn'),'ice setup before fire corridor');
      const prior=b.hp;steps(42);
      pass(b.hp<prior&&fx.some(f=>f.style==='b294ArcStrike'),'late on-path fire');
      [a,b]=reset();target(a,b,0);target(a,b,1);target(a,b);
      steps(52);pass(fx.some(f=>f.style==='b79aConfluence'),'ice-last impact');
      pass(!fx.some(f=>f.style==='b294ArcStrike'),'ice-last geometry');
     }else if(id==='sanguis'){
      a.hp*=.85;const start=a.hp,paid=[b75bBlood(a),b75bBlood(a),b75bBlood(a),b75bBlood(a)];
      pass(paid.slice(0,3).every(n=>n>0)&&paid[3]===0&&a.hp<start,'non-free blood and cap');
      target(a,b);const hp=a.hp,foe=b.hp;steps(75);
      pass(a.hp>hp&&b.hp<foe,'connected payout heals real health');
      [a,b]=reset();b75bBlood(a);target(a,b);walls=[wall(a.x+65)];
      const before=b.hp;steps(75);pass(b.hp===before,'cover severs the pending payout');
      [a,b]=reset();target(a,b);const current=b.hp;move(b,a.x+280);
      steps(75);pass(b.hp===current,'walking out severs the pending payout');
      [a,b]=reset(132,true);target(a,b);const marked=b.hp;move(b,a.x+245);
      steps(75);pass(b.hp<marked,'transcendent payout reaches 245');
     }else if(id==='astraea'){
      b75bState(a).stars=[{x:a.x+35,y:a.y-28,until:elapsed+7},{x:a.x+76,y:a.y-28,until:elapsed+7}];
      move(b,a.x+239);target(a,b);const hp=b.hp;steps(70);
      pass(b.hp<hp&&b75bStars(a).length===2,'remote Q preserves placed stars');
      [a,b]=reset();target(a,b,0,b.x-52,b.y-28);target(a,b,0,b.x+53,b.y-28);
      target(a,b);const before=b.hp;steps(36);
      pass(b.hp<before&&b75bStars(a).length===0,'actual linked stars fire first and are consumed');
      const linked=b.hp;steps(31);pass(b.hp<linked,'linked follow-up center hit');
     }else if(id==='kestrel'){
      [a,b]=reset(160,true);a.ammo=1;
      for(let i=0;i<3;i++)gainNinth(a);
      target(a,b);pass(!a.ground&&a.vy<0&&ninthStacks(a)===0,'physical launch spends charge');
      steps(35);pass(b.hp===2000,'no pre-landing damage');
      steps(175);
      pass(a.ground&&b.hp<2000&&a.ammo===4&&a.b294Kestrel===null,'landed damage and real three rounds');
      [a,b]=reset(160);target(a,b);aim={x:-1,y:0};steps(210);
      pass(b.hp===2000&&a.x<465,'changing aim during launch changes landing side');
     }else if(id==='mantis'){
      [a,b]=reset(100,true);target(a,b,0,b.x+32,b.y-28);
      const disc=a.disc;pass(disc?.flight,'physical curve');steps(48);
      pass(b.hp<2000&&a.disc===disc,'moving disc contact');
      target(a,b,1);steps(80);pass(!a.disc,'return removes disc');
      target(a,b);const f=heroFields.find(f=>f.type==='mantisSpin');
      pass(f.blades.length===3&&f.blades[1].dir===-1,'three physical transcendent blades');
      const pos={...f.blades[0].pos};steps(36);
      pass(Math.hypot(f.blades[0].pos.x-pos.x,f.blades[0].pos.y-pos.y)>20,'physical positions update');
     }else if(id==='vesper'){
      [a,b,ally]=reset(225,true);target(a,b,0,a.x+132,b.y-28);
      move(ally,a.x+80);ally.hp*=.55;
      target(a,b);const before=b.hp;steps(70);
      pass(b.hp<before&&ally.wardT>3&&ally.auxSpeedT>2,'actual line extension and ally support');
      [a,b,ally]=reset(180);target(a,b,0,b.x,b.y-28);
      walls=[wall(a.x+77)];move(ally,a.x+42);
      target(a,b);steps(70);
      pass(ally.wardT===0&&!fx.some(f=>f.style==='b294RelayStrike'),'solid wall clips Q to relay side');
      [a,b,ally]=reset(180);target(a,b,0,b.x,b.y-28);target(a,b);
      const relay=relayOf(a);relay.t=.1;const stopped=b.hp;steps(70);
      pass(b.hp===stopped,'relay expiry during warmup cancels this shot');
      [a,b]=reset(180);target(a,b,0,b.x,b.y-28);target(a,b);
      const prior=b.hp;target(a,b,0,a.x-100,b.y-28);steps(70);
      pass(b.hp===prior,'replacement relay cannot discharge the old line');
     }
     return true;
    }"""
    for hero, name in ((60, "arcanum"), (61, "sanguis"), (62, "astraea"),
                       (24, "kestrel"), (25, "mantis"), (26, "vesper")):
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(url)
        select_hero(page, hero)
        page.evaluate(OBSERVE)
        pose = page.evaluate(RENDER_POSES, {"hero": hero, "prepare": PREPARE, "columnCount": 8})
        assert len(pose["limbs"]) >= 32 and all(max(limb[1:]) < 48 for limb in pose["limbs"]), name
        if output:
            (output / f"{name}-poses.png").write_bytes(b64decode(pose["data"]))
        assert page.evaluate(setup, {"id": name, "prepare": PREPARE})
        sweep = page.evaluate("""() => {
          const saved=b170BeginArms;
          let count=0;
          b170BeginArms=function(a,p,preview){
           if(a===me){
            const arms=armPresentation(p.b437r?.actor||a,p);
            for(const point of [arms.front,arms.rear]){
             if(!Number.isFinite(point.x+point.y))throw Error('nonfinite aim grip');
            }
            if([24,25].includes(a.hero)&&p.def.front&&!arms.free){
             const support=p.point(...p.def.front);
             if(Math.hypot(support.x-arms.front.x,support.y-arms.front.y)>.35)throw Error('grip');
            }
            count++;
           }
           return saved.apply(this,arguments);
          };
          try{
           for(const ground of [true,false])for(const low of [false,true]){
            me.ground=ground;me.vy=ground?0:-200;reduceMotion=low;visualDensity=low?2:0;
            for(let i=0;i<72;i++){
             me.angle=i*Math.PI/36;syncFacing(me);b437rUpdate(me,.035);
             ctx.save();ctx.translate(-390,-610);drawActor(me,1);ctx.restore();
            }
           }
          }finally{b170BeginArms=saved;reduceMotion=false;}
          return count;
        }""")
        assert sweep == 288, (name, sweep)
        assert not errors, errors
        print(name, "selection, 32 motion poses, 288 aim renders, execution/counterplay checks", flush=True)
        page.close()


def match_cases(browser, url, output):
    for form, width, height, density in (("pc", 1280, 800, 1), ("fold7-cover", 360, 840, 3),
                                         ("fold7-inner", 656, 728, 3)):
        mobile = form != "pc"
        with browser.new_context(viewport={"width": width, "height": height}, is_mobile=mobile,
                                 has_touch=mobile, device_scale_factor=density) as context:
            for hero in (60, 61, 62, 24, 25, 26):
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(url)
                page.locator("#btEnter").click()
                page.locator(f"[data-hero='{hero}']").click()
                if output and form == "pc":
                    page.locator("#liveHeroPortrait").screenshot(path=output / f"{hero}-selection.png")
                page.locator("#toDeployment").click()
                page.locator("[data-mode=ascension]").click()
                page.locator("#start").click()
                page.wait_for_function("""h=>running&&mode==='ascension'&&me?.hero===h&&me.protect===0&&
                 actors.filter(a=>!a.b71Neutral&&a.team===0).length===3&&
                 actors.filter(a=>!a.b71Neutral&&a.team===1).length===3""", arg=hero)
                page.evaluate(OBSERVE)
                page.evaluate("""transcend=>{
                  reduceMotion=transcend;elapsed=Math.max(elapsed,ULT_RULES.opening+1);
                  me.level=6;me.ult=100;me.transcend=transcend;
                }""", mobile)
                if mobile:
                    page.locator("#touchUlt").tap()
                else:
                    page.keyboard.press("KeyQ")
                try:
                    page.wait_for_function("me.castKind===2&&me.ult<10", timeout=6500)
                except Exception:
                    print(form, hero, page.evaluate("""() => ({ready:ultReady(me),elapsed,
                      gate:ultGate(me),cast:me.castKind,ult:me.ult,edges:[...edges]})"""), flush=True)
                    raise
                if output:
                    page.screenshot(path=output / f"{hero}-{form}-q.png")
                assert not errors, errors
                page.close()
        print(form, "six actual 3v3 base/transcend input paths after spawn shield", flush=True)


def reference_study(reference, destination, current):
    """Serve the historical gameplay with only the fixed-step study entry point injected."""
    target = destination / "breach"
    target.mkdir()
    baseline = reference / "breach"
    current = current / "breach"
    for file in baseline.iterdir():
        if file.is_file() and file.name not in ("index.html", "ultimate-lab.js", "ultimate-lab.html"):
            (target / file.name).symlink_to(file.resolve())
    for name in ("ultimate-lab.js", "ultimate-lab.html"):
        (target / name).symlink_to((current / name).resolve())
    marker = "// B146: bind title first;"
    engine = (current / "index.html").read_text()
    start = engine.index("function b294UltimateStudy()")
    bridge = engine[start:engine.index(marker, start)]
    baseline_engine = (baseline / "index.html").read_text()
    entry = """if(window!==parent&&new URLSearchParams(location.search).get('ultimateStudy')==='1'){
 window.ultimateStudy=b294UltimateStudy();
}else{
"""
    baseline_engine = baseline_engine.replace(marker, bridge + entry + marker, 1)
    end = baseline_engine.rindex("</script>")
    (target / "index.html").write_text(baseline_engine[:end] + "}\n" + baseline_engine[end:])


def run_study(browser, root, output, only_focus, baseline):
    with serve(root) as url:
        page = browser.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(url + "ultimate-lab.html")
        page.locator("#controls:not([disabled])").wait_for()
        print("Fixtures started", flush=True)
        data = matrix(page.frames[1], output, only_focus)
        for hero in FOCUS:
            for variant in data[hero]["variants"]:
                sample = variant["sample"][-1]
                print(hero, sample["damage"], sample["healing"], sample["effects"][-7:], flush=True)
        assert not errors, errors
        page.close()
        if not baseline:
            compare(browser, url, output)


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--browser", default="/usr/bin/chromium")
    cli.add_argument("--out", type=Path)
    cli.add_argument("--reference", type=Path, help="B293 checkout for the same camera and timeline")
    cli.add_argument("--focus-only", action="store_true")
    cli.add_argument("--operatives-only", action="store_true")
    cli.add_argument("--match-only", action="store_true")
    args = cli.parse_args()
    if args.out:
        args.out.mkdir(parents=True, exist_ok=True)
    root = Path(__file__).resolve().parents[2]
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=args.browser)
        if args.match_only or args.operatives_only:
            with serve(root) as url:
                run = match_cases if args.match_only else operative_cases
                run(browser, url, args.out)
        else:
            run_study(browser, root, args.out, args.focus_only, baseline=False)
            if args.reference:
                with TemporaryDirectory(prefix="breach-reference-") as temporary:
                    destination = Path(temporary)
                    reference_study(args.reference, destination, root)
                    run_study(browser, destination, args.out / "b293" if args.out else None,
                              args.focus_only, baseline=True)
        browser.close()


if __name__ == "__main__":
    main()

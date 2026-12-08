"""Compare B296's external FX dispatch and service worker with a B294 checkout."""

import argparse
from base64 import b64decode
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_b294 import matrix
from browser_quality import serve
from browser_regression import ROOT

MODULE = "effects/follow-art-dispatch.js"
# The last cases share styles across painters, use inline art, or reach the legacy fallback.
CASES = (
    (294, "b294ArcStrike", 60), (293, "b293DeckLive", 58),
    (292, "b292BannerWall", 66), (291, "b291DeckImpact", 30),
    (290, "b270Basic", 56), (289, "b289PrecisionShot", 39),
    (288, "b288SwitchShot", 39), (287, "b263Edge", 42),
    (286, "b286Salvo", 39), (285, "b257Heal", 36),
    (284, "b254Strike", 33), (288, "b286PrismBeam", 41),
    (288, "b255Hit", 34), (283, "b251MeridianHit", 30),
    (0, "b59Escort", 0),
)
TRACE_AND_PAINT = """cases => {
 const frame=document.createElement('canvas');
 frame.width=320;frame.height=220;
 const canvas=frame.getContext('2d');
 const paintNames=Array.from({length:11},(_,i)=>'drawB'+(294-i)+'Effect');
 const external=['b270TeamCue',...paintNames];
 const names=[...external,'b283Art','b77cPulse'];
 const original=names.map(name=>window[name]);
 const saved={ctx,me,visualDensity,reduceMotion};
 let calls=[], cue;
 for(const [i,name] of names.entries()){
  window[name]=function(...args){
   if(paintNames.includes(name)){
    if(args[0]!==canvas||args[1]!==cue||args[2]!==me.team||
      args[3]!== (reduceMotion||visualDensity===2))throw Error('arguments '+name);
   }else if(args[0]!==cue)throw Error('cue '+name);
   const handled=original[i].apply(this,args);
   calls.push([name,Boolean(handled)]);
   return handled;
  };
 }
 const rows=[];
 try{
  ctx=canvas;me={team:0};
  for(const [winner,style,hero] of cases)for(const team of [0,1]){
   for(const quality of ['normal','reduced-motion','low-density']){
    reduceMotion=quality==='reduced-motion';
    visualDensity=quality==='low-density'?2:0;
    ctx.reset();
    cue={style,hero,team,x:160,y:110,r:58,angle:.16,color:'#bbdcea',life:.58,max:1,art:{width:33}};
    calls=[];
    drawFollowArt(cue);
    const painter=winner===283?'b283Art':'drawB'+winner+'Effect';
    const expected=winner>=284?external.slice(0,external.indexOf(painter)+1)
      :[...external,'b283Art', ...(winner===0?['b77cPulse']:[])];
    const handled=winner===0?[]:[painter];
    if(JSON.stringify(calls.map(([name])=>name))!==JSON.stringify(expected)||
       JSON.stringify(calls.filter(([,match])=>match).map(([name])=>name))!==JSON.stringify(handled))
     throw Error(style+': '+JSON.stringify(calls));
    const alpha=ctx.getImageData(0,0,frame.width,frame.height).data;
    let painted=0;
    for(let i=3;i<alpha.length;i+=4)if(alpha[i])painted++;
    // A team marker alone fits in 16 × 16 px.
    if(painted<=256)throw Error('missing effect: '+style);
    rows.push({style,team,quality,calls,painted,png:frame.toDataURL().split(',')[1]});
   }
  }
 }finally{
  for(const [i,name] of names.entries())window[name]=original[i];
  ({ctx,me,visualDensity,reduceMotion}=saved);
 }
 return rows;
}"""

SAVE_PROFILE = """() => {
 pick(39);
 deckMode='practice';b83Preset='base';b124wTarget='same';
 bindControl('q','u');controlSettings.portrait.opacity=77;
 labPresets[39]=cleanLab({level:10,items:[],mutations:[2,1],transcend:true});
 reduceMotion=true;soundEnabled=false;saveLobby();saveControls();
 localStorage.setItem('breach.lab.v1',JSON.stringify(labPresets));
 localStorage.setItem('breach.reduced','on');localStorage.setItem('breach.sfx','off');
}"""
READ_SAVE = """() => ({
 selected:HERO[selected].id, index:selected, mode:deckMode, target:b124wTarget,
 controls:[controlSettings.keys.q,controlSettings.portrait.opacity],
 lab:labPresets[39], reduced:reduceMotion, sound:soundEnabled, roster:HERO.map(h=>h.id)
})"""


def collect(browser, root):
    with serve(root) as url, browser.new_context(service_workers="block") as context:
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.add_init_script(FREEZE_LOOP)
        page.add_init_script("window.qaManualFrames=true")
        page.goto(url)
        pixels = page.evaluate(TRACE_AND_PAINT, CASES)
        page.goto(url + "ultimate-lab.html")
        page.locator("#controls:not([disabled])").wait_for()
        study = page.frames[1]
        study.evaluate("""() => {
          let seed=296;
          Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
        }""")
        combat = matrix(study, None, only_focus=True)
        assert not errors, errors
        return pixels, combat


def upgrade(browser, reference, *, previous=("B294", "breach-offline-v295-b294"),
            target=("B296", "breach-offline-v296-b296"), resources=(MODULE,), offline_switch=None):
    before_build = previous[0]
    after_build, after_cache = target
    with TemporaryDirectory(prefix="breach-upgrade-") as directory:
        root = Path(directory)
        site = root / "breach"
        site.symlink_to(reference / "breach", target_is_directory=True)
        with serve(root) as url, browser.new_context() as context:
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(url)
            page.wait_for_function("""async ([build, cache]) => BREACH_BUILD===build&&
              navigator.serviceWorker.controller&&(await caches.keys()).includes(cache)""", arg=previous)
            page.evaluate(SAVE_PROFILE)
            page.reload()
            page.wait_for_function("navigator.serviceWorker.controller")
            saved = page.evaluate(READ_SAVE)
            assert saved["selected"] == "switchback" and saved["index"] == 39, saved
            assert saved["mode"] == "practice" and saved["target"] == "same", saved
            assert saved["controls"] == ["u", 77] and saved["lab"]["transcend"], saved
            assert saved["reduced"] and not saved["sound"], saved

            updated = root / "next"
            updated.symlink_to(ROOT / "breach", target_is_directory=True)
            updated.replace(site)
            page.evaluate("window.dispatchEvent(new Event('focus'))")
            page.wait_for_function("build => document.querySelector('#btBuild').textContent.includes(build)",
                                   arg=after_build)
            page.locator("#btUpdate").click()
            page.wait_for_function("build => typeof BREACH_BUILD!=='undefined' && BREACH_BUILD===build",
                                   arg=after_build)
            page.wait_for_function("""async ([cache, resources]) => {
              const keys=(await caches.keys()).filter(k=>k.startsWith('breach-offline-'));
              if(!navigator.serviceWorker.controller||keys.length!==1||keys[0]!==cache)return false;
              const active=await caches.open(cache);
              for(const file of resources)if(!await active.match(new URL(file,location.href)))return false;
              return true;
            }""", arg=[after_cache, resources])
            assert page.evaluate(READ_SAVE) == saved
            assert page.evaluate("typeof drawExternalFollowArt") == "function"

            if offline_switch is not None:
                offline_switch()
            context.set_offline(True)
            page.reload()
            assert page.evaluate("build => BREACH_BUILD===build && typeof drawExternalFollowArt==='function'", after_build)
            assert page.evaluate(READ_SAVE) == saved
            assert len(page.evaluate(TRACE_AND_PAINT, CASES[:1])) == 6
            assert page.evaluate("""async () => {
              try { return !(await fetch('./index.html?buildCheck=offline')).ok; } catch { return true; }
            }""")
            assert page.goto(url + "fx-lab.html").ok
            page.locator("a[href='./fx-b294.html']").click()
            assert page.locator("li a[href^='./ultimate-lab.html']").count() == 4
            page.locator("li a[href^='./ultimate-lab.html']").first.click()
            page.locator("#controls:not([disabled])").wait_for()
            assert page.locator("#stage canvas").count() == 2
            assert not errors, errors
            print(f"{before_build} → {after_build} via title update, 70 slots + saved lobby/controls/lab/preferences, offline labs", flush=True)


def assert_equivalent(reference, current):
    pixels, combat = current
    for before, after in zip(reference[0], pixels, strict=True):
        assert before == after, (after["style"], after["team"], after["quality"])
    assert combat.keys() == reference[1].keys()
    for hero, row in combat.items():
        assert row == reference[1][hero], hero
    assert any(s["damage"] > 0 for v in combat["arcanum"]["variants"] for s in v["sample"])
    assert any(s["ward"] > 0 and s["speed"] > 0 for v in combat["vesper"]["variants"] for s in v["sample"])
    print(f"{len(pixels)} exact Canvas/dispatch samples, 12 focused combat timelines match", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, required=True,
                        help="checkout of main 959ae98 with the B294 runtime")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path="/usr/bin/chromium")
        reference, current = collect(browser, args.reference.resolve()), collect(browser, ROOT)
        assert_equivalent(reference, current)
        upgrade(browser, args.reference.resolve())
        browser.close()
    if args.out:
        args.out.mkdir(parents=True, exist_ok=True)
        for row in current[0]:
            image = b64decode(row.pop("png"))
            row["sha256"] = sha256(image).hexdigest()
            if row["style"] in ("b294ArcStrike", "b286PrismBeam", "b251MeridianHit"):
                stem = f"{row['style']}-{row['team']}-{row['quality']}"
                (args.out / f"{stem}.png").write_bytes(image)
        (args.out / "fx-and-combat.json").write_text(json.dumps(current, ensure_ascii=False, indent=2)+"\n")


if __name__ == "__main__":
    main()

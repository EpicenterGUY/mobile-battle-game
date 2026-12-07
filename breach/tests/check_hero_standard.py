"""Read the resolved roster and sample the actual Breach renderer in Chromium.

Use --report for JSON evidence, --gait for driven comparisons and --screenshots
for side-by-side backward-walk GIFs. Requires Playwright, Pillow and jsonschema.
"""

import argparse
import base64
import hashlib
import io
import json
import math
from pathlib import Path
import statistics
import subprocess
import zlib

from jsonschema import Draft202012Validator
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_b294_gait import gait_metrics
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

HERE = Path(__file__).parent
STANDARDS = HERE.parent / "standards"
REPRESENTATIVES = ("aurora", "vantage", "orbit", "vector", "reaper", "switchback", "trigon")
VALIDATED_PATHS = ("index.html", "b289-switchback.js", "ultimate-lab.js", "sw.js")


def read_json(path):
    return json.loads(path.read_text())


def filled(value, count=None):
    return isinstance(value, list) and (count is None or len(value) == count) and all(
        isinstance(entry, str) and entry.strip() for entry in value
    )


def finite(value):
    return isinstance(value, (float, int)) and not isinstance(value, bool) and math.isfinite(value)


def numeric_vector(value, count=None):
    return isinstance(value, list) and (count is None or len(value) == count) and all(map(finite, value))


def read_definition(path, schema):
    definition=read_json(path)
    Draft202012Validator(schema).validate(definition)
    combat=definition["combat"]
    actions={action["id"] for action in combat["actions"]}
    if len(actions)!=len(combat["actions"]):
        raise ValueError(f"{path}: duplicate action ID")
    for variant in combat["variants"]+combat["transcend"]:
        if variant["action"] not in actions:
            raise ValueError(f"{path}: unknown action {variant['action']}")
    for group, entries in (("motion",definition["motion"]["states"]),
                           ("variant",[v["id"] for v in combat["variants"]])):
        if len(entries)!=len(set(entries)):
            raise ValueError(f"{path}: duplicate {group} registration")
    return definition


def validate_roster(payload):
    roster = payload["data"]
    runtime = [(r["index"],r["id"]) for r in roster]
    expected = [tuple(row) for row in read_json(STANDARDS / "roster-order.json")["order"]]
    if runtime != expected:
        raise ValueError("Runtime roster order differs from the B294 save/protocol contract")
    if len(runtime) != len({entry[1] for entry in runtime}):
        raise ValueError("Duplicate runtime hero ID")
    invalid_core = [name for name, kind in payload["core"] if kind != "function"]
    if invalid_core:
        raise ValueError(f"Incompatible engine entry points: {invalid_core}")

    known_items = set(payload["moduleIds"])
    findings = []
    measurements = {}
    for row in roster:
        index, hero = row["index"], row["id"]
        def report(level, field, detail):
            findings.append({"id":hero,"index":index,"level":level,"field":field,"detail":detail})

        fields = ("id","name","ko","role","sigil","color","basic")
        for prop in fields:
            if not isinstance(row.get(prop), str) or not row[prop].strip():
                report("error",prop,"missing runtime text")
        for prop,count in (("slots",3),("desc",3),("glyphs",3),("passive",2),
                           ("transcend",2),("castFx",3)):
            if not filled(row.get(prop),count):
                report("error",prop,"missing or malformed runtime slot")
        for prop in ("mutations","alternate"):
            variants = row.get(prop)
            if not isinstance(variants,list) or len(variants)!=2 or not all(filled(v,2) for v in variants):
                report("error",prop,"invalid S/E variant metadata")
        hp,speed,ammo,rate,reload=row["stats"]
        if not all(map(finite,row["stats"])) or not (hp>0 and speed>0 and rate>0 and ammo>=0 and reload>=0):
            report("error","stats","nonfinite/invalid base stat")
        if not numeric_vector(row.get("cd"),2) or not all(t>=0 for t in row["cd"]):
            report("error","cooldown","invalid S/E cooldown")
        for prop in ("gait","stance","locomotion","retreat"):
            if not numeric_vector(row.get(prop)) or not row[prop]:
                report("error",prop,"invalid motion table entry")
        if not row.get("silhouette") or not row.get("appearance") or not row.get("equipment"):
            report("error","appearance","missing resolved paint table entry")
        if row["footwear"] is None:
            report("note","footwear","implicit neutral boot fallback")
        rig=row.get("rig")
        if not isinstance(rig,dict) or not finite(rig.get("tip")) or not numeric_vector(rig.get("rear"),2):
            report("error","rig","missing base rig, tip or rear anchor")
        elif "front" in rig and not numeric_vector(rig["front"],2):
            report("error","rig.front","invalid defined support anchor")
        ai=row.get("ai",{})
        if not all(finite(ai.get(k)) and ai[k]>=0 for k in ("range","fire","ult")):
            report("error","ai","invalid base BOT_STYLE")
        growth=row.get("growth",{})
        if not growth.get("class") or not all(growth.get(key) and all(map(finite,growth[key].values()))
                                               for key in ("classic","ascension")):
            report("error","growth","growth projections must resolve to finite values")
        if not row.get("voice"):
            report("error","voice","missing hit voice profile")
        if not payload["functions"].get(row.get("dispatch")):
            report("error","dispatch","skill dispatch function unavailable")
        if row["seed"] is not None and not 0<=row["seed"]<index:
            report("error","seed","invalid inherited source index")
        missing=set(row.get("buildRefs") or [])-known_items
        if missing:
            report("error","buildRefs",", ".join(sorted(missing)))
        for choices in row.get("buildChoices",[]) or []:
            if not isinstance(choices,list) or len(choices)!=2 or any(v not in (0,1,2) for v in choices):
                report("error","buildChoices","invalid variant index")
        actions=payload["execute"][index]["actions"]
        for action in actions:
            if action["accepted"] and row["dispatch"] not in action["calls"]:
                report("error","dispatch",f"slot {action['slot']} did not enter {row['dispatch']}")
            if not action["accepted"]:
                report("note","execution",f"slot {action['slot']} needs another state or target")
        samples=payload["samples"][index]
        moves=samples["reversal"]
        if moves[0]["vx"]<=0 or moves[-1]["vx"]>=0 or moves[0]["face"]==moves[-1]["face"]:
            report("error","reversal","ground fixture did not complete the direction change")
        if any([l["far"] for l in m["legs"]]!=[True,False] or
               any(not numeric_vector(p,2) for p in m["grips"] or [[]]) for m in moves):
            report("error","reversal","invalid hand or leg results during direction change")
        measures=measurements[hero]={"legs":[],"reach":[],"anchor_delta":[],"support_flags":[]}
        for label,probe in samples["poses"].items():
            if probe is None:
                report("error",label,"no live rig at sampled state")
                continue
            if any(not numeric_vector(p,2) for p in probe["grips"]+probe["nominal"]):
                report("error",label,"nonfinite wrist or contact point")
            if not all(map(finite,probe["reach"])):
                report("error",label,"nonfinite shoulder-to-wrist distance")
            measures["reach"].extend(probe["reach"])
            budget=probe["reachBudget"]
            if budget is not None and any(reach>budget+1e-6 for reach in probe["reach"]):
                report("error",label,"hand exceeds the selected shoulder reach budget")
            if probe["unreachableSupport"]:
                measures["support_flags"].append(label)
                report("error",label,"common rig cannot reach its support anchor")
            if numeric_vector(probe["frontAnchor"],2) and numeric_vector(probe["nominal"][1],2):
                delta=math.dist(probe["frontAnchor"],probe["nominal"][1])
                measures["anchor_delta"].append(round(delta,3))
                if delta>1e-6:
                    report("error",label,"attached support wrist differs from rendered anchor")
            if ammo>0 and not numeric_vector(probe["launch"],3):
                report("error",label,"nonfinite launch in clear fixture")
            legs=probe["legs"]
            if [leg["far"] for leg in legs] != [True,False]:
                report("error",label,"unrecognized normal humanoid leg paint")
            for leg in legs:
                if not all(finite(leg[field]) for field in ("x","y","kx","ky","fx","fy","sole")):
                    report("error",label,"nonfinite leg")
                else:
                    thigh=math.hypot(leg["kx"]-leg["x"],leg["ky"]-leg["y"])
                    shin=math.hypot(leg["fx"]-leg["kx"],leg["fy"]-leg["ky"])
                    measures["legs"].append([round(thigh,3),round(shin,3)])
                    # Noncrouched humanoid routes use 13 px per limb and
                    # the engine stretch calculation based on a 25.9 px chain.
                    span=math.hypot(leg["fx"]-leg["x"],leg["fy"]-leg["y"])
                    limit=13*max(1,span/25.9)
                    if min(thigh,shin)<=0 or max(thigh,shin)>limit+1e-6:
                        report("error",label,"leg segment outside the selected solver envelope")
                    if label!="air" and leg["sole"]>0.01:
                        report("error",label,"sole penetrates reference ground")
    return findings,measurements


def performance_snapshot(browser, url, root, browser_version):
    assets={}
    for filename in VALIDATED_PATHS:
        body=(root/"breach"/filename).read_bytes()
        assets[filename]={"bytes":len(body),"gzip9_bytes":len(zlib.compress(body,9,wbits=31)),
                          "sha256":hashlib.sha256(body).hexdigest()}
    timings=[]
    frame_samples=[]
    for _ in range(3):
        with browser.new_context(viewport={"width":1280,"height":800},
                                 service_workers="block") as context:
            page=context.new_page()
            page.goto(url,wait_until="load")
            page.locator("#btEnter").wait_for()
            timing=page.evaluate("""() => {
             const n=performance.getEntriesByType('navigation')[0];
             const p=performance.getEntriesByType('paint')
               .find(e=>e.name==='first-contentful-paint');
             return {dom:n.domContentLoadedEventEnd, load:n.loadEventEnd,
              firstContent:p?.startTime??null, bytes:n.transferSize, ready:performance.now()};
            }""")
            timings.append(timing)
            select_hero(page,39)
            page.evaluate(OBSERVE)
            baseline=page.evaluate("""prepare=>{
             eval(prepare)({id:'switchback',dist:300});
             paused=true;platforms=[{x:0,y:750,w:W}];keys.add('d');firing=true;
             const samples=[];
             for(let frame=0;frame<72;frame++){
              const start=performance.now();
              tick(STEP);tick(STEP);tick(STEP);tick(STEP);
              b437rUpdate(me,STEP*4);render(1,0);
              if(frame>=12)samples.push(performance.now()-start);
             }
             return samples;
            }""",PREPARE)
            frame_samples.extend(baseline)
    source=(root/"breach/index.html").read_text().splitlines()
    landmarks={name:next(i for i,line in enumerate(source,1)
                         if f"function {name}(" in line)
               for name in ("make","physics","projectileStart","b66d1gLegPose",
                            "b162CommonRig","drawActor","skill","render","b294UltimateStudy")}
    return {"chromium":browser_version,"assets":assets,
            "index_lines":len(source),"landmarks":landmarks,"navigation_samples":timings,
            "navigation_median_load_ms":statistics.median(t["load"] for t in timings),
            "update_paint_ms":{"n":len(frame_samples),"median":statistics.median(frame_samples),
                               "p95":sorted(frame_samples)[math.ceil(len(frame_samples)*.95)-1]}}


def compare_gait(frames, output, findings):
    groups={}
    for row in frames:
        usable=row["track"][12:] if row["purpose"]=="native-backward" else row["track"]
        metrics=gait_metrics(usable)
        metrics["speed"]=round(statistics.mean(abs(p["vx"]) for p in usable),2)
        metrics["retreat"]=round(statistics.mean(p["retreat"] for p in usable),3)
        metrics["paint_samples"]=len(usable)
        hero, scenario=row["id"],row["purpose"]
        groups.setdefault(hero,{})[scenario]=metrics
        if metrics["cycles"]<2 or scenario!="native-backward" and abs(metrics["speed"]-220)>.01:
            findings.append({"id":hero,"level":"error","field":"gait",
                             "detail":f"{scenario}: insufficient steady-speed coverage"})
        if metrics["crossings"]<4:
            level="error" if hero in ("switchback","trigon") else "note"
            findings.append({"id":hero,"level":level,"field":"gait",
                             "detail":f"{scenario}: {metrics['crossings']} ordered crossings"})
    if output:
        output.mkdir(parents=True,exist_ok=True)
        for purpose in ("backward","native-backward"):
            rows=[r for r in frames if r["purpose"]==purpose]
            rendered=[]
            for index in range(len(rows[0]["images"])):
                board=Image.new("RGB",(236*4,190*2),"#152433")
                labels=ImageDraw.Draw(board)
                for i,row in enumerate(rows):
                    im=Image.open(io.BytesIO(base64.b64decode(row["images"][index]))).convert("RGB")
                    x,y=(i%4)*236,(i//4)*190
                    board.paste(im.resize((236,168),Image.Resampling.NEAREST),(x,y+22))
                    labels.text((x+5,y+4),row["id"],fill="white")
                rendered.append(board)
            rendered[17].save(output/f"{purpose}.png")
            rendered[0].save(output/f"{purpose}.gif",save_all=True,append_images=rendered[1:],
                             duration=33,loop=0)
    return groups


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--report",type=Path)
    cli.add_argument("--definition",type=Path,action="append",default=[],
                     help="validate an additional authored definition and its action references")
    cli.add_argument("--gait",action="store_true")
    cli.add_argument("--screenshots",type=Path)
    cli.add_argument("--performance",action="store_true")
    cli.add_argument("--compatibility-only",action="store_true",
                     help="report baseline findings while keeping ID and entry-point checks strict")
    args=cli.parse_args()
    schema=read_json(STANDARDS/"hero.schema.json")
    Draft202012Validator.check_schema(schema)
    for path in [STANDARDS/"hero.template.json",*args.definition]:
        read_definition(path,schema)

    with serve(ROOT) as url, sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path="/usr/bin/chromium")
        with browser.new_context(viewport={"width":1280,"height":800}) as context:
            page=context.new_page()
            errors=[]
            page.on("pageerror",lambda error: errors.append(str(error)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page,39)
            page.evaluate(OBSERVE)
            page.evaluate("window.qaManualFrames=true")
            payload=page.evaluate((HERE/"hero_standard_probe.js").read_text(),{
                "prepare":PREPARE,
                "representatives":REPRESENTATIVES if args.gait or args.screenshots else [],
                "capture":bool(args.screenshots)
            })
            if errors:
                raise RuntimeError(errors)
        if args.performance:
            payload["performance"]=performance_snapshot(browser,url,ROOT,browser.version)
        browser.close()
    payload["source_commit"]=subprocess.check_output(
        ["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip()
    payload["findings"],payload["measurements"]=validate_roster(payload)
    payload["gait"]=compare_gait(payload.pop("frames"),args.screenshots,payload["findings"])
    if args.report:
        args.report.parent.mkdir(parents=True,exist_ok=True)
        args.report.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n")
    n=len(payload["data"])
    issues=[f for f in payload["findings"] if f["level"]=="error"]
    executed=sum(a["accepted"] for h in payload["execute"] for a in h["actions"])
    print(f"{payload['build']} {n} runtime IDs; {5*n} renderer samples; "
          f"{32*n} turning frames; {executed}/{3*n} accepted action fixtures; "
          f"{len(issues)} errors, {len(payload['findings'])-len(issues)} findings",flush=True)
    for finding in payload["findings"]:
        print(finding,flush=True)
    if issues and not args.compatibility_only:
        raise SystemExit(1)


if __name__=="__main__":
    main()

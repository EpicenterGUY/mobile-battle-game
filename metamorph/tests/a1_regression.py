#!/usr/bin/env python3
"""L1 A12 CSS extraction regression: static, real Chromium and offline smoke."""
import argparse
import functools
import http.server
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import threading

ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = "70e81632b5b09340acbc83338da08712ebad038d"
LINK = '<link rel="stylesheet" href="./ui/game.css">'
SELECTORS = ["#titleScreen", "#titlePlay", "#titleLab", "#menu", "#chars",
             "#selectedOverview", "#labEditor", "#labLaunch", "#world",
             "#hud", "#attack", "#joy", "#skills"]
PROPS = ["display", "position", "width", "height", "backgroundColor", "color",
         "fontSize", "fontFamily", "borderRadius", "padding", "overflow",
         "pointerEvents", "touchAction", "visibility", "flexDirection"]

def check(value, message):
    if not value:
        raise AssertionError(message)

def original(relative):
    return subprocess.check_output(["git", "show", f"{BASE}:metamorph/{relative}"], cwd=ROOT).decode("utf-8")

def static():
    html = (ROOT / "index.html").read_bytes().decode("utf-8")
    css = (ROOT / "ui/game.css").read_bytes().decode("utf-8")
    old = original("index.html")
    check(html.count(LINK) == 1, "stylesheet link")
    math = (ROOT / "core/math.js").read_text()
    motion = math.split("// L2 BEGIN MOVEMENT\n", 1)[1].split("// L2 END MOVEMENT\n", 1)[0]
    quality = math.split("// L2 BEGIN QUALITY\n", 1)[1].split("// L2 END QUALITY\n", 1)[0]
    tag = '<script src="./core/math.js"></script>\n'
    check(html.count(tag) == 1, "math script link")
    restored = html.replace(tag, "").replace("// L2: joystickVector and directSlide in core/math.js\n", motion).replace("// L2: qualityScale in core/math.js\n", quality)
    joystick = (ROOT / "ui/joystick.js").read_text()
    parts = [joystick.split(f"// L3 BEGIN {i}\n", 1)[1].split(f"// L3 END {i}\n", 1)[0] for i in range(6)]
    jtag = '<script src="./ui/joystick.js"></script>\n'
    jcall = 'bindOriginJoystick(); // L3 joystick registration\n'
    check(html.count(jtag) == 1 and html.count(jcall) == 1, "joystick load and bind")
    restored = restored.replace(jtag, "").replace(jcall, "".join(parts))
    subprocess.run(["node", "--check", str(ROOT / "ui/joystick.js")], check=True)
    controls = (ROOT / "ui/combat-input.js").read_text()
    cparts = [controls.split(f"// L3B BEGIN {i}\n", 1)[1].split(f"// L3B END {i}\n", 1)[0] for i in range(3)]
    ctag = '<script src="./ui/combat-input.js"></script>\n'
    cmark = '// L3B: skill input functions in ui/combat-input.js\n'
    ccall = 'bindOriginCombatControls(); // L3B combat registration\n'
    check(html.count(ctag) == 1 and html.count(cmark) == 1 and html.count(ccall) == 1, "combat controls load and bind")
    restored = restored.replace(ctag, "").replace(cmark, cparts[0]).replace(ccall, cparts[1] + cparts[2])
    subprocess.run(["node", "--check", str(ROOT / "ui/combat-input.js")], check=True)
    hud = (ROOT / "ui/hud.js").read_text()
    htag = '<script src="./ui/hud.js"></script>\n'
    check(html.count(htag) == 1, "HUD load")
    restored = restored.replace(htag, "")
    for i in range(3):
        part = hud.split(f"// L3C BEGIN {i}\n", 1)[1].split(f"// L3C END {i}\n", 1)[0]
        restored = restored.replace(f"// L3C: HUD function {i} in ui/hud.js\n", part)
    subprocess.run(["node", "--check", str(ROOT / "ui/hud.js")], check=True)
    roster = (ROOT / "data/roster.js").read_text()
    rtag = '<script src="./data/roster.js"></script>\n'
    rmark = '// L4: roster registration in data/roster.js\n'
    check(html.count(rtag) == 1 and html.count(rmark) == 1, "roster load")
    rpart = roster.split("// L4 BEGIN ROSTER\n", 1)[1].split("// L4 END ROSTER\n", 1)[0]
    restored = restored.replace(rtag, "").replace(rmark, rpart)
    subprocess.run(["node", "--check", str(ROOT / "data/roster.js")], check=True)
    mutations = (ROOT / "data/mutations.js").read_text()
    mtag = '<script src="./data/mutations.js"></script>\n'
    check(html.count(mtag) == 1, "mutation data load")
    restored = restored.replace(mtag, "")
    for i in range(3):
        part = mutations.split(f"// L4B BEGIN {i}\n", 1)[1].split(f"// L4B END {i}\n", 1)[0]
        restored = restored.replace(f"// L4B: mutation registration {i} in data/mutations.js\n", part)
    subprocess.run(["node", "--check", str(ROOT / "data/mutations.js")], check=True)
    equipment = (ROOT / "data/equipment.js").read_text()
    etag = '<script src="./data/equipment.js"></script>\n'
    emark = '// L4C: armament and equipment registration in data/equipment.js\n'
    check(html.count(etag) == 1 and html.count(emark) == 1, "equipment load")
    epart = equipment.split("// L4C BEGIN EQUIPMENT\n", 1)[1].split("// L4C END EQUIPMENT\n", 1)[0]
    restored = restored.replace(etag, "").replace(emark, epart)
    subprocess.run(["node", "--check", str(ROOT / "data/equipment.js")], check=True)
    weapon_art = (ROOT / "render/weapon-art.js").read_text()
    watag = '<script src="./render/weapon-art.js"></script>\n'
    wamark = '// L5: weapon art in render/weapon-art.js\n'
    check(html.count(watag) == 1 and html.count(wamark) == 1, "weapon art load")
    wapart = weapon_art.split("// L5 BEGIN WEAPON ART\n", 1)[1].split("// L5 END WEAPON ART\n", 1)[0]
    restored = restored.replace(watag, "").replace(wamark, wapart)
    subprocess.run(["node", "--check", str(ROOT / "render/weapon-art.js")], check=True)
    rig = (ROOT / "render/weapon-rig.js").read_text()
    rigtag = '<script src="./render/weapon-rig.js"></script>\n'
    check(html.count(rigtag) == 1, "weapon rig load")
    restored = restored.replace(rigtag, "")
    for i in range(2):
        part = rig.split(f"// L5B BEGIN {i}\n", 1)[1].split(f"// L5B END {i}\n", 1)[0]
        restored = restored.replace(f"// L5B: weapon rig section {i} in render/weapon-rig.js\n", part)
    subprocess.run(["node", "--check", str(ROOT / "render/weapon-rig.js")], check=True)
    body = (ROOT / "render/character-body.js").read_text()
    btag = '<script src="./render/character-body.js"></script>\n'
    bmark = '// L5C: character body and pose in render/character-body.js\n'
    check(html.count(btag) == 1 and html.count(bmark) == 1, "character body load")
    bpart = body.split("// L5C BEGIN BODY\n", 1)[1].split("// L5C END BODY\n", 1)[0]
    restored = restored.replace(btag, "").replace(bmark, bpart)
    subprocess.run(["node", "--check", str(ROOT / "render/character-body.js")], check=True)
    motion_clips = (ROOT / "render/motion-clips.js").read_text()
    combat_fx = (ROOT / "render/combat-fx.js").read_text()
    for file in ("render/motion-clips.js", "render/combat-fx.js"):
        tag = f'<script src="./{file}"></script>\n'
        check(html.count(tag) == 1, f"L5d load {file}")
        restored = restored.replace(tag, "")
        subprocess.run(["node", "--check", str(ROOT / file)], check=True)
    for i, marker in enumerate(("// L5D: base motion and skill clip catalog in render/motion-clips.js\n", "// L5D: weapon recovery clip catalog in render/motion-clips.js\n")):
        part = motion_clips.split(f"// L5D BEGIN {i}\n", 1)[1].split(f"// L5D END {i}\n", 1)[0]
        check(html.count(marker) == 1, "L5d motion marker")
        restored = restored.replace(marker, part)
    marker = "// L5D: shared combat visual FX in render/combat-fx.js\n"
    check(html.count(marker) == 1, "L5d FX marker")
    restored = restored.replace(marker, combat_fx.split("// L5D BEGIN FX\n", 1)[1].split("// L5D END FX\n", 1)[0])
    mutation_clips = (ROOT / "render/mutation-clips.js").read_text()
    skill_fx = (ROOT / "render/skill-fx.js").read_text()
    for file in ("render/mutation-clips.js", "render/skill-fx.js"):
        tag = f'<script src="./{file}"></script>\n'
        check(html.count(tag) == 1, f"L5e load {file}")
        restored = restored.replace(tag, "")
        subprocess.run(["node", "--check", str(ROOT / file)], check=True)
    marker = "const {SKILL_BY_ID,MUTATION_VISUAL_GROUPS,MUTATION_VISUAL_MODE,MUTATION_REWORK_POSES,MUTATION_REWORK_EXACT,MUTATION_CLIPS,W10_VISUAL_PROFILES,ORIGIN_PHASE1_POSES,ORIGIN_PHASE2_POSES,ORIGIN_PHASE3_POSES,ORIGIN_PHASE4_POSES,ORIGIN_PHASE5_POSES,ORIGIN_PHASE6_POSES,ORIGIN_PHASE7_POSES,ORIGIN_PHASE8_POSES,ORIGIN_MUTATION_BEATS,originMutationMotion,WAVE9_ART_BASE,W10_REVERSE_VISUAL,WAVE9_ART_VARIANTS}=initOriginMutationClips(); // L5E ordered clip registration\n"
    check(html.count(marker) == 1, "ordered mutation clip init")
    restored = restored.replace(marker, mutation_clips.split("// L5E BEGIN INIT\n", 1)[1].split("// L5E END INIT\n", 1)[0])
    for i in range(3):
        marker = f"// L5E: skill FX section {i} in render/skill-fx.js\n"
        check(html.count(marker) == 1, "L5e FX marker")
        restored = restored.replace(marker, skill_fx.split(f"// L5E BEGIN {i}\n", 1)[1].split(f"// L5E END {i}\n", 1)[0])
    for file, marker, section in (
        ("render/aim-preview.js", "// L5F: skill aim and cast preview in render/aim-preview.js\n", "AIM"),
        ("render/projectile-art.js", "// L5F: projectile visual rendering in render/projectile-art.js\n", "PROJECTILE"),
    ):
        tag = f'<script src="./{file}"></script>\n'
        check(html.count(tag) == 1 and html.count(marker) == 1, f"L5f load {file}")
        source = (ROOT / file).read_text()
        restored = restored.replace(tag, "").replace(marker, source.split(f"// L5F BEGIN {section}\n", 1)[1].split(f"// L5F END {section}\n", 1)[0])
        subprocess.run(["node", "--check", str(ROOT / file)], check=True)
    for file, marker, section in (
        ("render/battlefield-art.js", "// L5G: battlefield material and geometry art in render/battlefield-art.js\n", "ART"),
        ("render/scene-cache.js", "// L5G: static scene cache and map renderer in render/scene-cache.js\n", "CACHE"),
    ):
        tag = f'<script src="./{file}"></script>\n'
        check(html.count(tag) == 1 and html.count(marker) == 1, f"L5g load {file}")
        source = (ROOT / file).read_text()
        restored = restored.replace(tag, "").replace(marker, source.split(f"// L5G BEGIN {section}\n", 1)[1].split(f"// L5G END {section}\n", 1)[0])
        subprocess.run(["node", "--check", str(ROOT / file)], check=True)
    check(restored.replace(LINK, "<style>" + css + "</style>") == old, "exact source reconstruction")
    subprocess.run(["node", "--check", str(ROOT / "core/math.js")], check=True)
    check(not re.search(r"url\s*\(", css, re.I), "review relative CSS URLs")
    sw = (ROOT / "sw.js").read_text()
    check("'ui/game.css'" in sw and "'core/math.js'" in sw and "'ui/joystick.js'" in sw and "'ui/combat-input.js'" in sw and "'ui/hud.js'" in sw and "'data/roster.js'" in sw and "'data/mutations.js'" in sw and "'data/equipment.js'" in sw and "'render/weapon-art.js'" in sw and "'render/weapon-rig.js'" in sw and "'render/character-body.js'" in sw, "offline CSS/math/input/HUD/roster/mutations/equipment/weapon art/rig/body precache")
    check("'render/motion-clips.js'" in sw and "'render/combat-fx.js'" in sw, "L5d precache")
    check("'render/mutation-clips.js'" in sw and "'render/skill-fx.js'" in sw, "L5e precache")
    check("'render/aim-preview.js'" in sw and "'render/projectile-art.js'" in sw, "L5f precache")
    check("'render/battlefield-art.js'" in sw and "'render/scene-cache.js'" in sw, "L5g precache")
    with tempfile.TemporaryDirectory() as temp:
        js = pathlib.Path(temp) / "game.js"
        js.write_text(re.search(r"<script>(.*?)</script>", html, re.S).group(1))
        subprocess.run(["node", "--check", str(js)], check=True)
        subprocess.run(["node", "--check", str(ROOT / "sw.js")], check=True)
    tool = [sys.executable, str(ROOT / "tools/source_slice.py")]
    stats = subprocess.check_output(tool + ["--stats"], text=True)
    check("inline script:" in stats and "inline style:" not in stats, "source stats")
    found = subprocess.check_output(tool + ["--find", "joystickVector", "--limit", "1"], text=True)
    check("joystickVector" in found and len(found.splitlines()) == 2, "bounded search")
    all_stats = subprocess.check_output(tool + ["--all", "--stats"], text=True)
    check("render/battlefield-art.js:" in all_stats and "render/scene-cache.js:" in all_stats and "ui/game.css:" in all_stats, "runtime module inventory")
    all_found = subprocess.check_output(tool + ["--all", "--find", "function fieldAtlas(", "--limit", "1"], text=True)
    check(all_found.startswith("render/battlefield-art.js:") and len(all_found.splitlines()) == 3 and "shown 1 (global limit 1)" in all_found, "global bounded module search")
    all_multi = subprocess.check_output(tool + ["--all", "--find", "function ", "--limit", "2"], text=True)
    check(len(all_multi.splitlines()) == 4 and "shown 2 (global limit 2)" in all_multi, "global hit budget")
    all_bad = subprocess.run(tool + ["--all", "--lines", "1", "2"], capture_output=True)
    check(all_bad.returncode != 0, "reject ambiguous multi-file range")
    bounded = subprocess.check_output(tool + ["--lines", "1", "1"], text=True)
    check(bounded.startswith("1: "), "bounded line read")
    bad = subprocess.run(tool + ["--file", "../README.md", "--stats"], capture_output=True)
    check(bad.returncode != 0, "reject paths outside Origin")
    print("Static: exact reconstruction, CSS URLs, precache, JS syntax, source utility PASS")

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

def browser(candidate_dir=None):
    from playwright.sync_api import sync_playwright
    with tempfile.TemporaryDirectory() as temp:
        root = pathlib.Path(temp)
        for name in ("base", "candidate"):
            dest = root / name
            source = candidate_dir if name == "candidate" and candidate_dir is not None else ROOT
            shutil.copytree(source, dest, ignore=shutil.ignore_patterns("tests", "tools", "__pycache__", "node_modules", ".vite-stage", "dist", ".git"))
            if name == "base":
                for file in ("index.html", "sw.js"):
                    (dest / file).write_bytes(original(file).encode("utf-8"))
                (dest / "ui/game.css").unlink()
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(root)))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{server.server_port}"
        try:
            with sync_playwright() as p:
                chromium = p.chromium.launch(args=["--no-sandbox"])
                for label, w, h, touch in (("PC", 1280, 720, False), ("Fold cover", 960, 411, True), ("Fold inner", 900, 800, True)):
                    results = []
                    for variant in ("base", "candidate"):
                        context = chromium.new_context(viewport={"width": w, "height": h}, has_touch=touch, service_workers="block")
                        page = context.new_page()
                        errors = []
                        page.on("pageerror", lambda error: errors.append(str(error)))
                        page.goto(f"{url}/{variant}/index.html?artqa=1", wait_until="load")
                        page.locator("#titlePlay").wait_for()
                        page.evaluate("document.fonts.ready")
                        def styles():
                            return page.evaluate("""([selectors, props]) => selectors.map(s => {
                                const n = document.querySelector(s); const style = getComputedStyle(n);
                                return [s, ...props.map(p => style[p])];
                            })""", [SELECTORS, PROPS])
                        title = styles()
                        page.locator("#titlePlay").click()
                        page.locator("#chars").wait_for()
                        select = styles()
                        page.locator("#stageBack").click()
                        page.locator("#titleLab").click()
                        page.locator("#labLaunch").wait_for()
                        check(page.locator("#labLaunch").is_enabled(), f"{label} {variant} lab disabled")
                        lab = styles()
                        qa = page.evaluate("""() => {
                            const api = window.metamorphArtQA;
                            const canvas = document.createElement('canvas');
                            canvas.width = canvas.height = 192;
                            const g = canvas.getContext('2d');
                            const names = api.names();
                            let count = 0;
                            for (let c = 0; c < names.length; c++) {
                                for (const [a,k,phase] of [[0,-1,'idle'],[Math.PI,-1,'walk'],[0,0,'release']]) {
                                    const q = api.sample(g,c,a,k,-1,phase,.5,19);
                                    const points = [q.tip,q.rig.main,q.rig.off,q.rig.weapon].filter(Boolean);
                                    if (!points.every(v => Number.isFinite(v.x+v.y))) throw Error('invalid pose '+c);
                                    if (!g.getImageData(0,0,192,192).data.some((v,i)=>i%4===3&&v)) throw Error('blank pose '+c);
                                    count++;
                                }
                            }
                            return {names,count};
                        }""")
                        page.locator("#labLaunch").click()
                        page.locator("#labBar").wait_for(timeout=30000)
                        check(page.locator("#labBar").is_visible(), "training failed")
                        page.wait_for_timeout(500)
                        if touch:
                            box = page.locator("#attack").bounding_box()
                            check(box is not None, "attack button missing")
                            page.touchscreen.tap(box["x"] + box["width"]/2, box["y"] + box["height"]/2)
                        else:
                            page.keyboard.press("q")
                        page.wait_for_timeout(300)
                        check(not errors, f"{label} {variant}: {errors[:3]}")
                        hud = page.evaluate("""() => {
                            labPaused=true;
                            elapsed=12.25; me.hp=stats(me).max*.75; me.credits=1;
                            me.cd=[elapsed,elapsed+3,elapsed,elapsed+5];
                            aim=-1; me.inputGrace=null;
                            const snap=()=>({
                                clock:$('clock').textContent, name:$('name').textContent,
                                hp:$('hp').firstChild.style.width, gear:$('gear').textContent,
                                evolution:$('evoNotice').hidden,
                                skills:[0,1,2,3].map(i=>{
                                    const b=$('skill'+i);
                                    return [b.firstChild.textContent,b.lastChild.textContent,
                                        b.getAttribute('aria-disabled'),b.getAttribute('aria-label'),
                                        b.classList.contains('aiming'),b.classList.contains('waiting'),
                                        b.classList.contains('cooling'),b.style.getPropertyValue('--cool')];
                                })
                            });
                            ui(); const ready=snap();
                            aim=2; me.inputGrace={k:0,x:me.x,y:me.y,expires:elapsed+.1,version:me.mut[0]};
                            ui(); const queued=snap();
                            if(ready.clock!=='00:12'||ready.skills[1][0]!=='3.0'||ready.skills[3][0]!=='5.0'
                                ||!queued.skills[2][4]||!queued.skills[0][5])throw Error('HUD state mismatch');
                            return {ready,queued};
                        }""")
                        roster = page.evaluate("""() => ({
                            roster:C, mutations:MUT, arms:ARMAMENTS,
                            weapons, cores, marks, frames:FRAMES, synergies:SYNERGIES.map(({name,bonus,desc})=>({name,bonus,desc})),
                            adapt:ADAPT, over:OVER, reverse:REVERSE, summonTypes:SUMMON_TYPES, summonSlots:SUMMON_SKILLS,
                            clips:SKILL_CLIPS, mutationClips:MUTATION_CLIPS,
                            baseMotions:BASE_MOTIONS, weaponClips:WEAPON_CLIPS, motionModes:MOTION_MODES,
                            fxQuality:COMBAT_FX_QUALITY, fxThemes:COMBAT_FX_THEME,
                            fxProfiles:SKILL_FX_PROFILES, skillIdCount:Object.keys(SKILL_BY_ID).length,
                            identities:OPERATIVE_IDENTITIES, hair:HAIR_STYLES, body:READABLE_OPERATIVES
                        })""")
                        aim_samples = page.evaluate("""() => {
                            const out=[];
                            for(const ch of [2,6,7]){
                                const p={...me,x:75,y:80,char:ch,weapon:ARMAMENTS[ch].family,mut:[],hist:[],heat:80,shadowAnchor:null,teamId:null,facing:0};
                                const at={x:78,y:82};
                                for(let k=0;k<4;k++){
                                    if(ch!==2&&k!==3)continue;
                                    out.push([ch,k,-1,previewGeometry(p,k,at)]);
                                }
                                if(ch===6||ch===7){p.mut[3]=0;out.push([ch,3,0,previewGeometry(p,3,at)]);}
                            }
                            return out;
                        }""")
                        check(len(aim_samples) == 8, "aim preview samples")
                        results.append((title, select, lab, qa, hud, roster, aim_samples))
                        # Additional deterministic weapon/rig sample hashes from actual Canvas.
                        # Run before launch in a separate page for a fixed visual clock.
                        artpage = context.new_page()
                        artpage.goto(f"{url}/{variant}/index.html?artqa=1", wait_until="load")
                        weapon_samples = artpage.evaluate("""() => {
                            const api=window.metamorphArtQA, canvas=document.createElement('canvas');
                            canvas.width=canvas.height=192;
                            const g=canvas.getContext('2d'), out=[];
                            const hash=bytes=>{let a=2166136261,b=0;for(let i=0;i<bytes.length;i++){a=Math.imul(a^bytes[i],16777619);b=(b+bytes[i])>>>0}return [a>>>0,b]};
                            for(let char=0;char<api.names().length;char++){
                                for(const ang of [0,Math.PI/2,Math.PI,Math.PI*1.5]){
                                    for(const [slot,phase,age] of [[-1,'idle',0],[-1,'basicWindup',.4],[-1,'basicRelease',.25],[0,'windup',.6],[3,'release',.35]]){
                                        const q=api.sample(g,char,ang,slot,-1,phase,age,19);
                                        out.push([char,ang,slot,phase,hash(g.getImageData(0,0,192,192).data),q.tip,q.rig.main,q.rig.off]);
                                    }
                                }
                            }
                            return out;
                        }""")
                        # Deterministic base/variant skill FX pixel comparisons, all 40 heroes and QWER.
                        fx_samples = artpage.evaluate("""() => {
                            const canvas=document.createElement('canvas');canvas.width=canvas.height=96;
                            const g=canvas.getContext('2d'),out=[],prior=renderQuality;
                            try {
                                for(let ch=0;ch<SKILL_CLIPS.length;ch++)for(let k=0;k<4;k++){
                                    const variants=[SKILL_CLIPS[ch][k],...MUTATION_CLIPS[ch][k]];
                                    for(let j=0;j<variants.length;j++){
                                        const c=variants[j],kind=['cue','impact','field','contact'][(ch+k+j)%4],u=[.18,.38,.68][(ch+j)%3];
                                        renderQuality=['low','standard','high'][(ch+k+j)%3];
                                        g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,96,96);g.save();g.translate(48,48);
                                        signatureEffect(g,c,32,u,C[ch].color,kind,k*Math.PI/4);g.restore();
                                        let a=2166136261,b=0;for(const byte of g.getImageData(0,0,96,96).data){a=Math.imul(a^byte,16777619);b=(b+byte)>>>0}
                                        out.push([c.id,kind,renderQuality,a>>>0,b]);
                                    }
                                }
                            } finally {renderQuality=prior}
                            return out;
                        }""")
                        check(len(fx_samples) >= 1160, "all base and mutation FX sampled")
                        projectile_samples = artpage.evaluate("""() => {
                            const canvas=document.createElement('canvas');canvas.width=canvas.height=96;
                            const g=canvas.getContext('2d'),out=[],prior=renderAlpha;
                            const styles=['arrow','bullet','sniper','orb','rune'];
                            try{
                                for(let ch=0;ch<40;ch++)for(const quality of ['low','standard','high']){
                                    const style=styles[ch%styles.length],col=C[ch].color,hot=fxTheme(ch)[1];
                                    g.clearRect(0,0,96,96);g.save();g.translate(48,48);
                                    flightDetail(g,ch,style,col,hot,22,.2,ch%2===0,quality,ch%3);g.restore();
                                    let a=2166136261,b=0;for(const byte of g.getImageData(0,0,96,96).data){a=Math.imul(a^byte,16777619);b=(b+byte)>>>0}
                                    out.push([ch,quality,a>>>0,b]);
                                }
                                for(const angle of [0,.8,2.5,-1.4])for(const alpha of [0,.5,1])for(const style of styles){
                                    renderAlpha=alpha;const ux=Math.cos(angle),uy=Math.sin(angle);
                                    const m={x:ux-uy*.3,y:uy+ux*.3,sx:0,sy:0,ux,uy,advance:1};
                                    for(const mode of ['projectile','straightArrow','cassianStraight','physicalBasic','cassianClose','ray']){
                                        const s={muzzle:m,style,visualChar:12,x:ux*4,y:uy*4,prevX:ux*2,prevY:uy*2,tx:ux*9,ty:uy*9,t:.11,life:.4};
                                        if(mode!=='ray')s[mode]=true;
                                        const before=JSON.stringify(s),v=shotVisual(s);
                                        const finite=!!v&&[v.x,v.y,v.angle,v.travel,v.fade].every(Number.isFinite);
                                        const unchanged=JSON.stringify(s)===before;
                                        if(!finite||!unchanged)throw Error('shot visual '+JSON.stringify({url:location.pathname,angle,alpha,style,mode,renderAlpha,finite,unchanged,input:s,output:v}));
                                        if(v.travel<0||v.fade<0||v.fade>1)throw Error('shot visual range '+JSON.stringify({angle,alpha,style,mode,v}));
                                        out.push([angle,alpha,style,mode,v]);
                                    }
                                }
                            }finally{renderAlpha=prior}
                            return out;
                        }""")
                        check(len(projectile_samples) == 480, "projectile visual samples")
                        terrain_samples = artpage.evaluate("""() => {
                            const out=[],prior=renderQuality;
                            FIELD_CACHE.clear();
                            try{
                                for(const quality of ['low','standard','high']){
                                    renderQuality=quality;
                                    for(let z=0;z<16;z++){
                                        const cv=fieldAtlas(z,quality);
                                        if(!cv||cv.width<=0||cv.height<=0||fieldAtlas(z,quality)!==cv)throw Error('atlas cache miss '+z);
                                        const bytes=cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data;
                                        let a=2166136261,b=0;for(const byte of bytes){a=Math.imul(a^byte,16777619);b=(b+byte)>>>0}
                                        if(!b||FIELD_CACHE.size>FIELD_CACHE_LIMIT)throw Error('blank or unbounded atlas '+z);
                                        out.push([z,quality,cv.width,cv.height,a>>>0,b,[...FIELD_CACHE.keys()]]);
                                    }
                                }
                                const keys=[...FIELD_CACHE.keys()];
                                if(keys.length!==6||keys[0]!=='10:high'||keys[5]!=='15:high')throw Error('atlas eviction order '+keys);
                                clearSceneCache();
                                if(SCENE_CACHE.size||MAP_BASE_CACHE.size||scenePixels||sceneHits||sceneMisses||sceneDraws)throw Error('scene cache reset');
                            } finally {renderQuality=prior;FIELD_CACHE.clear()}
                            return out;
                        }""")
                        check(len(terrain_samples) == 48, "terrain atlas pixel samples")
                        artpage.close()
                        results[-1] = (*results[-1], weapon_samples, fx_samples, projectile_samples, terrain_samples)
                        context.close()
                    check(results[0] == results[1], f"{label} computed styles, HUD or QA roster mismatch")
                    print(f"{label}: computed styles, lobby, training, input/HUD smoke, {results[0][3]['count']} poses and {len(results[0][-3])} FX pixel, {len(results[0][-2])} projectile, and {len(results[0][-1])} terrain samples per build PASS")
                context = chromium.new_context()
                page = context.new_page()
                page.goto(f"{url}/candidate/index.html", wait_until="load")
                page.evaluate("navigator.serviceWorker.register('./sw.js', {scope: './'})")
                page.wait_for_function("!!navigator.serviceWorker.controller", timeout=30000)
                check(page.evaluate("""async () => !!(await caches.match(new URL('ui/game.css',location.href).href))"""), "stylesheet not cached")
                check(page.evaluate("""async () => !!(await caches.match(new URL('core/math.js',location.href).href))"""), "math not cached")
                check(page.evaluate("""async () => !!(await caches.match(new URL('ui/joystick.js',location.href).href))"""), "joystick not cached")
                check(page.evaluate("""async () => !!(await caches.match(new URL('ui/combat-input.js',location.href).href))"""), "combat input not cached")
                check(page.evaluate("""async () => !!(await caches.match(new URL('ui/hud.js',location.href).href))"""), "HUD not cached")
                check(page.evaluate("""async () => !!(await caches.match(new URL('data/roster.js',location.href).href))"""), "roster not cached")
                check(page.evaluate("""async () => !!(await caches.match(new URL('data/mutations.js',location.href).href))"""), "mutations not cached")
                check(page.evaluate("""async () => !!(await caches.match(new URL('data/equipment.js',location.href).href))"""), "equipment not cached")
                check(page.evaluate("""async () => !!(await caches.match(new URL('render/weapon-art.js',location.href).href))"""), "weapon art not cached")
                check(page.evaluate("""async () => !!(await caches.match(new URL('render/weapon-rig.js',location.href).href))"""), "weapon rig not cached")
                check(page.evaluate("""async () => !!(await caches.match(new URL('render/character-body.js',location.href).href))"""), "character body not cached")
                for file in ("render/motion-clips.js", "render/combat-fx.js", "render/mutation-clips.js", "render/skill-fx.js", "render/aim-preview.js", "render/projectile-art.js", "render/battlefield-art.js", "render/scene-cache.js"):
                    check(page.evaluate("async file => !!(await caches.match(new URL(file,location.href).href))", file), f"{file} not cached")
                before = page.locator("#titlePlay").evaluate("(e) => getComputedStyle(e).backgroundColor")
                context.set_offline(True)
                page.reload(wait_until="load")
                page.locator("#titlePlay").wait_for()
                check(page.locator("#titlePlay").evaluate("(e) => getComputedStyle(e).backgroundColor") == before, "offline CSS differs")
                page.locator("#titleLab").click()
                check(page.locator("#labLaunch").is_enabled(), "offline lab editor")
                context.close()
                chromium.close()
                print("Offline: service-worker cache, reload, computed style, lab editor PASS")
        finally:
            server.shutdown()
            server.server_close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--static-only", action="store_true")
    parser.add_argument("--candidate-dir", type=pathlib.Path, help="Optional built runtime directory for browser comparison")
    args = parser.parse_args()
    if args.candidate_dir is not None and not (args.candidate_dir / "index.html").is_file():
        parser.error("candidate-dir must contain index.html")
    static()
    if not args.static_only:
        browser(args.candidate_dir)

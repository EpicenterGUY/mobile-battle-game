"""B309 before/after frames for the implemented ring-FX replacements (diagnostic, not an approval).

Runs the same real-engine scene as browser_b309_ring_audit.py (its PROBE) on a baseline checkout and
on the candidate, for Baryon B/S/E/Q (gravity lens) and Glyph E (결 rune stamp) and the Glyph Q warning (rune order echo), both facing sides,
ally view (me = caster) and enemy view (me = target). Quality: 1280 normal and low, 360/656 low +
reduced motion (mobile touch). Also records the enemy HP loss of every run so the damage can be
compared between baseline and candidate (FX-only change => equal).

  python breach/tests/browser_b309_lens_compare.py --reference <baseline checkout> --width 360 --out <dir>
"""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from browser_b293 import FREEZE_LOOP
from browser_b309_ring_audit import PROBE as AUDIT_PROBE, load
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, ROOT, select_hero

# Glyph Q: seed a mixed rune record (열 결 결 = seal) so the warning shows the echoed rune order.
SEED = "if(id===64)b132State(a).n=3;"
assert SEED in AUDIT_PROBE
PROBE = AUDIT_PROBE.replace(SEED, SEED + "if(id===69){const z=b132State(a);z.runes=['열','결','결'];z.n=3;}")
# Stage 2: per-case target distance (melee reach / drain range) and two seeded star cores for Astraea E.
for old, new in (("({prepare,id,cast,side,low,ticks,attribute})", "({prepare,id,cast,side,low,ticks,attribute,dist})"),
                 ("place(b,a.x+side*300)", "place(b,a.x+side*(dist||300))"),
                 ("out.ok=!!skill(a,k);}", "if(id===62&&k===1)b75bState(a).stars=[{x:p.x-side*150,y:722,until:elapsed+7},{x:p.x,y:722,until:elapsed+7}];if(id===53&&k>0)a.stake={x:p.x-side*40,y:p.y,r:115,until:elapsed+5};if(id===57&&cast==='El')b66nPlace(a,{x:p.x-side*90,y:700},125,6,1.35);if(id===64&&cast==='E')a.hp=Math.round(maxHP(a)*.6);if(id===64&&cast==='Ef')c.hp=maxHP(c);if(id===64&&(cast==='Eb'||cast==='Qf'))Object.assign(b132State(a),{until:elapsed+8,n:3});out.ok=!!skill(a,k);}")):
    assert PROBE.count(old) == 1, old
    PROBE = PROBE.replace(old, new)
# Stage 5: Popo E variant 2 (EP): the 50% ally is made healable for the cast, then the enemy hits it twice so the entrusted
# petals visibly break (baseline: the same ally just gets the old +6 heal and takes full damage).
for old, new in (("out.ok=!!skill(a,k);}", "if(id===64&&cast==='EP'){a.mutations=[0,2];c.dummy=false;}out.ok=!!skill(a,k);if(cast==='EP')c.dummy=true;}"),
                 ("tick(STEP);firing=false;if(i>=1)a.qaCastPoint=null;", "tick(STEP);firing=false;if(i>=1)a.qaCastPoint=null;if(cast==='EP'&&(i===16||i===30))hit(b,actors[2],22,0,0,{x:b.x,y:b.y-28});")):
    assert PROBE.count(old) == 1, old
    PROBE = PROBE.replace(old, new)
# B311: cast suffix L = cast the real S first (Lattice point at the target, Relaya link, Nexus drone), then the cast.
for old, new in (("if(id===64&&cast==='EP'){a.mutations=[0,2];c.dummy=false;}out.ok=", "if(cast[1]==='L'){const b311Pre=(q0)=>{const q=q0;a.qaCastPoint=q;a.angle=Math.atan2(q.y-(a.y-28),q.x-a.x);syncFacing(a);skill(a,0);for(let j=0;j<40;j++){clearInput();tick(STEP);a.qaCastPoint=null;}a.cool=[0,0,0,0,0];a.ult=100;a.ultLock=0;a.actionLock=0;a.castTime=0;a.qaCastPoint=p;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);syncFacing(a);}; b311Pre(id===20&&cast[0]==='E'?{x:a.x+side*80,y:a.y-70}:p);if(cast[2]==='L')b311Pre({x:(a.x+p.x)/2,y:p.y-110});}if(id===64&&cast==='EP'){a.mutations=[0,2];c.dummy=false;}out.ok="),):
    assert PROBE.count(old) == 1, old
    PROBE = PROBE.replace(old, new)
# Cast suffixes (Ef/Eb/Qf) select the skill slot by their first letter.
assert PROBE.count("k='SEQ'.indexOf(cast)") == 1
PROBE = PROBE.replace("k='SEQ'.indexOf(cast)", "k='SEQ'.indexOf(cast[0])")

# (runtime id, cast, ticks at 1/120 s[, target distance])
SETS = {}
SETS['lens'] = CASES = [
    (65, 'B', (4, 12, 22, 32)),
    (65, 'S', (3, 9, 17, 28)),
    (65, 'E', (4, 16, 60, 240)),
    (65, 'Q', (8, 30, 56, 88)),
    (69, 'E', (3, 12, 24, 40)),
    (69, 'Q', (6, 30, 60, 90)),
]
SETS['stage2'] = [
    (65, 'B', (3, 8, 14, 24), 90),
    (65, 'S', (3, 8, 14, 24), 100),
    (61, 'S', (3, 12, 30, 60)),
    (61, 'E', (4, 16, 34, 60), 100),
    (62, 'S', (3, 10, 24, 44)),
    (62, 'E', (6, 20, 30, 50)),
]
# Stage 3: Ruber S (angular crystal masses) and Cairn S/E/Q (strata fissure); Cairn E/Q use a stake seeded 40 px short of the target.
SETS['stage3'] = [
    (61, 'S', (3, 12, 30, 60)),
    (53, 'S', (3, 12, 30, 55)),
    (53, 'E', (4, 14, 30, 60)),
    (53, 'Q', (12, 26, 84, 100)),
]
# Stage 4: Popo starlight petals and Raimen E deck planks. E = heal (caster at 60%; the probe's 50% ally is a dummy, which heals skip), Ef = nobody to heal (damage burst),
# Eb = beast E bloom, Q = transform starfall, Qf = beast Q finish.
SETS['stage4'] = [
    (64, 'E', (3, 14, 30, 50)),
    (64, 'Ef', (3, 10, 20, 30), 90),
    (64, 'Eb', (3, 10, 20, 30), 100),
    (64, 'Q', (8, 30, 60, 90), 100),
    (64, 'Qf', (8, 30, 60, 90), 120),
    # Raimen E: plain pulse and linked pulse (own deck seeded beside the impact so the relay route is live).
    (57, 'E', (3, 10, 22, 40), 200),
    (57, 'El', (3, 10, 22, 40), 200),
]

# Stage 5: Popo damage E / beast E without the hero-colour swing circle, Popo E variant 2 petals (EP), Arcanum E rune crystals and
# dual-rune Q finish (runes 3, last fire: fire lane + finish), Cairn Q floor warning (early ticks show the warning).
SETS['stage5'] = [
    (64, 'Ef', (3, 10, 20, 30), 90),
    (64, 'Eb', (3, 10, 20, 30), 100),
    (64, 'EP', (3, 12, 18, 33)),
    (60, 'E', (4, 14, 30, 60), 240),
    (60, 'Q', (6, 40, 60, 90)),
    (53, 'Q', (6, 12, 26, 84)),
]

# B310 flat-FX pass (reference = public B309 main): Barrage impact stakes and falling shells (S shift shell 0.42 s, E 0.30 s,
# Q three shells 0.36/0.76/1.16 s). Target 200 px away so all three Q impacts stay inside the crop.
SETS['b310'] = [
    (21, 'S', (30, 40, 56, 110), 200),
    (21, 'E', (14, 28, 42, 100), 200),
    (21, 'Q', (30, 38, 47, 95, 200), 200),
    # Seraph: S light 0.52 s, E mark (+ heal area when it marks), Q sanctum waves at 0.22/0.74/1.26 s.
    (2, 'S', (2, 10, 30, 55), 150),
    (2, 'E', (2, 10, 30, 48), 150),
    (2, 'Q', (14, 30, 90, 160), 200),
    # Updraft: S forward lift cone + 3 s lift zone at the caster, E crush 120 + 5 s lift zone, Q pulses 0.20/0.55/0.90 s + 5 s zone 145.
    (31, 'S', (2, 12, 40, 200), 90),
    (31, 'E', (2, 12, 40, 300), 150),
    (31, 'Q', (12, 30, 70, 160, 300), 200),
]
# B311 Lattice S point 0 s r120 (+ after-beat), E fallback r135 at the caster, EL corridor caster -> lattice point,
# QL pulses 0.20/0.65/1.10 s at the lattice point; Relaya S link dash + pulse r95, EL linked aid r125, Q 0.18/0.56/0.94 s r145.
SETS['b311'] = [
    (32, 'S', (2, 10, 30, 60, 110), 200),
    (32, 'E', (2, 10, 30, 60, 110), 150),
    (32, 'EL', (2, 10, 30, 60, 110), 200),
    (32, 'QL', (14, 30, 80, 140, 200), 200),
    (29, 'S', (2, 10, 30, 60, 110), 200),
    (29, 'EL', (2, 10, 30, 60, 110), 200),
    (29, 'Q', (12, 26, 80, 124, 200), 200),
    # Nexus: S drone deploy (attack field 135, periodic beam), EL drone placed near the caster then commanded to the target,
    # QL drone at the target then the Q pulse r150.
    (20, 'S', (2, 30, 90, 160, 200), 200),
    (20, 'EL', (2, 20, 60, 120, 200), 200),
    (20, 'QL', (2, 10, 30, 60, 110), 200),
]

# B312 skill-shape rule (S small/short, E directional, Q big signature), reference = public B311 main.
# Cantor S r120 at the aim point, E self r165 (ally 90 px behind), Q chord beats 0.16/0.57/0.99 s r155.
# Anchor S stake r95, EL stake then pull/dash r120, QL stake then 3 beats 0.24/0.61/0.98 s (145/125/95).
# Trigon S prism lands ~0.12 s r85, ELL two prisms then the prism link, QLL two prisms then the closed loop at 0.32 s.
# Lattice S (small) / E fallback (directional) / QL (walls + dome); Nexus S deploy / EL command / E deploy pulse / QL.
SETS['b312'] = [
    (23, 'S', (2, 10, 30, 50, 80), 200),
    (23, 'E', (2, 12, 26, 50, 80), 150),
    (23, 'Q', (22, 34, 72, 122, 150, 200), 200),
    (27, 'S', (2, 8, 16, 40, 60), 200),
    (27, 'EL', (2, 10, 24, 40, 70), 200),
    (27, 'QL', (32, 40, 78, 122, 140, 190), 200),
    (41, 'S', (14, 18, 26, 40, 60), 200),
    (41, 'ELL', (2, 8, 16, 30, 40), 200),
    (41, 'QLL', (39, 44, 52, 70, 90, 120), 200),
    (32, 'S', (2, 10, 30, 50), 200),
    (32, 'E', (2, 12, 24, 50, 90), 150),
    (32, 'QL', (14, 30, 80, 140, 200), 200),
    (20, 'S', (2, 8, 20, 40), 200),
    (20, 'EL', (2, 10, 20, 34), 200),
    (20, 'E', (2, 10, 20, 34), 200),
    (20, 'QL', (2, 10, 30, 60, 110), 200),
]

# B312 motion pass (top 10 static of browser_b312_motion_survey.py): dense ticks (every 4-6 ticks) so the frames show the
# shape changing (unfold / sweep / spin / fly / shatter / ghost) instead of only fading; plus the B312b Nexus amber attack
# mode and the Trigon Q prism-shard links.
_M = (2, 6, 10, 16, 22, 30, 40)
SETS['b312m'] = [
    (18, 'S', _M, 150), (58, 'E', _M, 150), (39, 'Q', (4, 10, 20, 30, 45, 60, 80), 150), (19, 'S', _M, 150),
    (35, 'S', _M, 150), (52, 'Q', (4, 12, 24, 36, 50, 66, 84), 150), (43, 'S', _M, 150), (40, 'Q', (4, 12, 24, 36, 50, 66, 84), 150),
    (66, 'E', _M, 150), (67, 'E', _M, 150),
    (20, 'QL', (2, 10, 20, 30, 45, 60, 80), 200), (41, 'QLL', (39, 42, 46, 52, 60, 75, 100), 200),
]

# B312d art rework (owner: Switchback Q / Vector S / Fulcrum S barely visible, Tecton S faint, Morrow Q only a circle) plus
# Tecton/Colossus basic attack, Vector Q, Nexus S/E shake and the Trigon Q option 1 runtime (converge -> burst -> shards).
_D = (2, 5, 9, 14, 20, 28, 38, 50)
SETS['b312d'] = [
    (39, 'Q', (3, 8, 14, 22, 32, 46, 64, 84), 150), (19, 'S', _D, 150), (19, 'Q', (3, 8, 14, 22, 32, 46, 64, 84), 150),
    (43, 'S', _D, 150), (35, 'S', _D, 150), (35, 'B', _D, 70), (40, 'B', _D, 70),
    (52, 'Q', (3, 8, 14, 22, 32, 46, 64, 84), 150), (20, 'S', (2, 8, 16, 26, 40, 60, 90), 200),
    (20, 'E', (2, 8, 16, 26, 40, 60, 90), 200), (41, 'QLL', (8, 20, 32, 39, 42, 46, 52, 62, 80, 110), 200),
]

# B313. 120 Hz simulation, include the attack windup and adjacent 60 Hz frames around contact.
PROBE = PROBE.replace("out.ok=!!skill(a,k);", "if(id===63&&cast==='Qo')b75bState(a).open=true;out.ok=!!skill(a,k);")
SETS['b313'] = [
    (54, 'B', (12, 20, 22, 23, 24, 26, 28, 30, 34, 40, 48, 56), 90),
    (54, 'S', _D, 100), (54, 'E', _D, 100), (54, 'Q', (2, 18, 34, 50, 70, 90, 120, 160), 100),
    (0, 'S', (0, 4, 8, 16, 32, 345, 380, 383, 384, 388, 396, 410, 430), 100),
    (44, 'Q', (1, 5, 10, 14, 18, 24, 40, 60, 72, 80, 90, 120), 150),
    (7, 'Q', (1, 5, 10, 14, 18, 24, 40, 60, 72, 80, 90, 120), 150),
    (50, 'E', (0, 2, 6, 10, 16, 22, 30, 40), 140),
    (63, 'B', (12, 16, 18, 20, 22, 24, 28, 32, 38, 44, 50), 100),
    (63, 'Q', (10, 26, 27, 36, 55, 71, 72, 77, 87, 102, 120, 140), 100),
    (63, 'Qo', (10, 26, 27, 36, 55, 71, 72, 77, 87, 102, 120, 140), 100),
    (9, 'Q', (1, 5, 10, 14, 18, 24, 40, 60, 72, 80, 90, 120), 150),
]

# Damage/state check with the target inside melee reach (the frame scene keeps it 300 px away).
DAMAGE = """({prepare})=>{
 const setup=eval(prepare),out={};
 const place=(a,x,y=750)=>Object.assign(a,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0});
 for(const [id,cast,dist] of [[65,'B',70],[65,'S',90],[65,'E',90],[65,'Q',140],[69,'E',200],[69,'Q',200],[61,'S',200],[61,'E',90],[61,'E3',90],[62,'S',250],[62,'E',250],[62,'E0',150],[53,'S',200],[53,'E',90],[53,'Ei',50],[53,'EA',90],[53,'Q',90],[53,'Qo',150],[64,'E',90],[64,'Ef',90],[64,'Eb',100],[64,'Q',100],[64,'Qf',120],[64,'Qo',170],[57,'E',200],[57,'El',200],[60,'E',220],[60,'En',90],[60,'Q',240],[60,'Qc',200],[21,'S',200],[21,'E',200],[21,'Q',200],[21,'Qn',120],[2,'S',150],[2,'E',150],[2,'Q',200],[31,'S',90],[31,'E',150],[31,'Q',200],[32,'S',200],[32,'E',150],[32,'EL',200],[32,'QL',200],[29,'S',200],[29,'E',150],[29,'EL',200],[29,'Q',200],[20,'S',200],[20,'E',150],[20,'EL',200],[20,'QL',200],[20,'Q',120],[23,'S',200],[23,'E',150],[23,'Q',200],[27,'S',200],[27,'E',150],[27,'EL',200],[27,'QL',200],[41,'S',200],[41,'EL',200],[41,'ELL',200],[41,'QLL',200],[18,'B',70],[18,'S',150],[18,'E',150],[58,'B',70],[58,'E',150],[58,'Q',150],[39,'S',150],[39,'E',150],[39,'Q',150],[19,'S',150],[19,'Q',150],[35,'B',70],[35,'S',150],[35,'E',150],[35,'Q',150],[52,'S',150],[52,'E',150],[52,'Q',150],[43,'S',150],[43,'Q',150],[40,'B',70],[40,'Q',150],[66,'B',70],[66,'E',150],[67,'B',70],[67,'E',150],
  [54,'B',90],[54,'B',170],[54,'S',100],[54,'E',100],[54,'Q',100],[0,'S',100],[44,'Q',150],[7,'Q',150],[50,'E',140],[63,'B',100],[63,'Q',100],[63,'Qo',100],[9,'Q',150]])for(const side of [1,-1]){
  elapsed=35;clearInput();setup({id:HERO[id].id,side,dist,transcend:false});platforms=[{x:0,y:750,w:W}];walls=[];
  const [a,b]=actors;a.level=5;a.ultLock=0;a.arrivalAt=-100;a.mutations=[0,0];a.cool=[0,0,0,0,0];a.ult=100;
  if(cast==='EA')a.mutations=[0,2];if(id===60&&cast==='Q')Object.assign(b75bState(a),{runes:3,lastRune:1});if(id===60&&cast==='Qc')Object.assign(b75bState(a),{runes:3,lastRune:2});place(a,W*.45);place(b,a.x+side*dist);b.dummy=true;b.protect=0;b.hp=2000;for(const x of actors)x.locomotion=makeLocomotion(x);
  const p={x:b.x,y:b.y-28},k='SEQ'.indexOf(cast[0]),orb=id===61||id===62,z=orb?b75bState(a):b132State(a),log=[];
  if(id===63&&cast==='Qo')b75bState(a).open=true;
  if(id===65)z.n=3;if(id===69&&cast==='Q'){z.runes=['열','결','결'];z.n=3;}
  if(id===61&&cast==='E3')z.blood=3;if(id===62&&cast==='E')z.stars=[{x:b.x-40,y:b.y-28,until:elapsed+7},{x:b.x+40,y:b.y-28,until:elapsed+7}];
  a.hp=Math.round(maxHP(a)*.6);
  if(id===57&&cast==='El')b66nPlace(a,{x:p.x-side*90,y:700},125,6,1.35);
  if(cast==='Ef')a.hp=maxHP(a);if(id===64&&(cast==='Eb'||cast==='Qf'))Object.assign(z,{until:elapsed+8,n:3});if(id===64&&cast[0]==='Q'&&cast!=='Qf')z.n=3;
  a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);syncFacing(a);
  if(cast[1]==='L'){const b311Pre=(q0)=>{const q=q0;a.qaCastPoint=q;a.angle=Math.atan2(q.y-(a.y-28),q.x-a.x);syncFacing(a);skill(a,0);for(let j=0;j<40;j++){clearInput();tick(STEP);a.qaCastPoint=null;}a.cool=[0,0,0,0,0];a.ult=100;a.ultLock=0;a.actionLock=0;a.castTime=0;a.qaCastPoint=p;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);syncFacing(a);}; b311Pre(id===20&&cast[0]==='E'?{x:a.x+side*80,y:a.y-70}:p);if(cast[2]==='L')b311Pre({x:(a.x+p.x)/2,y:p.y-110});}
  const ok=cast==='B'?true:(a.qaCastPoint=p,!!skill(a,k));
  const T=id===0?450:[54,44,7,50,63,9,21,2,31,32,29,20,23,27,41].includes(id)?240:90;for(let i=0;i<T;i++){if(cast==='B'){if(id===54||id===63){mouse.active=true;mouse.x=(p.x-camX)*scale;mouse.y=(p.y-camY)*scale;}
    firing=i<40;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);}tick(STEP);firing=false;a.qaCastPoint=null;
   if(i%15===14)log.push([+(2000-b.hp).toFixed(2),+b.x.toFixed(1),+(b.slow||0).toFixed(2),+(z.shield||0).toFixed(1),orb?[z.blood,z.stars.length]:z.n||0,a.b163Winds?.gravity?a.b163Winds.gravity.boost:0,+a.hp.toFixed(2)]);}
  out[id+cast+side+(id===54&&dist===170?'miss':'')]={ok,log};}
 return out;}"""


def damage(root):
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(root) as url, browser.new_context(viewport={'width': 1280, 'height': 800}) as context:
            page = context.new_page()
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, 0)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            return page.evaluate(DAMAGE, dict(prepare=PREPARE))


def run(root, width, low, ids, cases):
    size = {1280: 800, 360: 840, 656: 728}[width]
    mobile = width != 1280
    out = {}
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with serve(root) as url, browser.new_context(viewport={'width': width, 'height': size},
                                                   is_mobile=mobile, has_touch=mobile) as context:
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.add_init_script(FREEZE_LOOP)
            page.goto(url)
            select_hero(page, 0)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            for hid, cast, ticks, *dist in cases:
                if ids and hid not in ids:
                    continue
                for side in (1, -1):
                    r = page.evaluate(PROBE, dict(prepare=PREPARE, id=hid, cast=cast, side=side, low=low,
                                                  ticks=list(ticks), attribute=False, dist=dist[0] if dist else 300))
                    out[(hid, cast, side)] = r
            assert not errors, errors
    return out


def sheet(path, title, rows, shrink):
    tw, th = rows[0][1][0][1].size
    cols = max(len(r[1]) for r in rows)
    img = Image.new('RGB', (cols * (tw + 4) + 4, 22 + len(rows) * (th + 32)), '#10161f')
    d = ImageDraw.Draw(img)
    d.text((4, 4), title, fill='#ffd27a')
    y = 22
    for label, row in rows:
        d.text((4, y), label, fill='#ffb27a' if label.startswith('BEFORE') else '#9fe3ff')
        for i, (cap, t) in enumerate(row):
            x = 4 + i * (tw + 4)
            d.text((x + 2, y + 14), cap, fill='white')
            img.paste(t, (x, y + 28))
        y += th + 32
    if shrink != 1:
        img = img.resize((int(img.width * shrink), int(img.height * shrink)), Image.LANCZOS)
    img.save(path, quality=72)


PREFIX = {'b313': 'b313', 'lens': 'lens', 'stage2': 's2', 'stage3': 's3', 'stage4': 's4', 'stage5': 's5', 'b310': 'b310', 'b311': 'b311', 'b312': 'b312', 'b312m': 'b312m', 'b312d': 'b312d'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--reference', type=Path, required=True, help='baseline checkout (before)')
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--width', type=int, default=1280, choices=(1280, 360, 656))
    parser.add_argument('--normal', action='store_true', help='request normal quality on mobile')
    parser.add_argument('--low', action='store_true', help='1280 only: low quality + reduced motion')
    parser.add_argument('--only', help='comma-separated runtime IDs')
    parser.add_argument('--shrink', type=float, default=.75)
    parser.add_argument('--damage', action='store_true', help='only the in-reach damage/state comparison')
    parser.add_argument('--before-label', default='2e9110f, public B308 runtime', help='what --reference is, for sheet titles')
    parser.add_argument('--after-label', default='B309 candidate', help='what --root is, for sheet titles')
    parser.add_argument('--set', default='lens', choices=tuple(SETS), help='lens = stage 1 (Baryon/Glyph), stage2 = Baryon B/S near + Ruber/Astraea S/E')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    ids = {int(x) for x in args.only.split(',')} if args.only else set()
    if args.damage:
        ref, cand = damage(args.reference), damage(args.root)
        for key in cand:
            print('DAMAGE', key, 'ok', cand[key]['ok'], 'final [hpLoss,x,slow,shield,n|[blood,stars],boost,casterHP]', cand[key]['log'][-1],
                  'same' if ref[key] == cand[key] else 'CHANGED', flush=True)
        (args.out / f'{PREFIX[args.set]}-damage.json').write_text(json.dumps({'reference': ref, 'candidate': cand}, indent=1), encoding='utf-8')
        assert ref == cand, 'damage/state changed'
        for side in (1, -1):
            for h in (54, 63):
                assert cand[f'{h}B{side}']['log'][-1][0] > 0, (h, side, 'basic missed')
            assert cand[f'54B{side}miss']['log'][-1][0] == 0, (side, 'out of range hit')
        return
    low = (args.width != 1280 and not args.normal) or args.low
    tag = f"{args.width}{'-low' if low else ''}"
    cases, prefix = SETS[args.set], PREFIX[args.set]
    before = run(args.reference, args.width, low, ids, cases)
    after = run(args.root, args.width, low, ids, cases)
    summary, keys = {}, []
    for hid, cast, ticks, *_ in cases:
        if ids and hid not in ids:
            continue
        rows, n = [], len(ticks)
        slug = after[(hid, cast, 1)]['slug']
        for side in (1, -1):
            b, a = before[(hid, cast, side)], after[(hid, cast, side)]
            for v, view in enumerate(('ally', 'enemy')):
                for name, r in (('BEFORE', b), ('AFTER', a)):
                    frames = r['frames'][v * n:(v + 1) * n]
                    rows.append((f'{name} side {side:+d} {view} view',
                                 [(f"{f['label']} turns {f['rings']} full {f['full']}", load(f['image'])) for f in frames]))
            dmg = {k: [b[k], a[k]] for k in ('enemy_ally', 'enemy_enemy')}
            peak = [max(f['rings'] for f in b['frames']), max(f['rings'] for f in a['frames'])]
            summary[f'{hid + 1}-{slug}-{cast}{side:+d}'] = {'ok': [b['ok'], a['ok']], 'enemy_hp_loss': dmg,
                                                         'peak_turns_incl_characters': peak}
            print('LENS', tag, hid + 1, slug, cast, side, 'ok', b['ok'], a['ok'], 'dmg', json.dumps(dmg),
                  'peak turns', peak, flush=True)
            if side == 1:
                keys.append((hid, slug, cast, b['frames'][:n], a['frames'][:n]))
        sheet(args.out / f'{prefix}-{hid + 1:02d}-{slug}-{cast}-{tag}.jpg',
              f'{hid + 1} {slug} {cast} @{tag} - BEFORE ({args.before_label}) vs AFTER ({args.after_label}); '
              f'turns = circle arcs swept r>=10 incl. characters', rows, args.shrink)
    # Key sheet: per cast one BEFORE frame and the AFTER sequence, side +1, ally view.
    krows = []
    for hid, slug, cast, bf, af in keys:
        krows.append((f'{hid + 1} {slug} {cast}', [(f"BEFORE {bf[1]['label']} turns {bf[1]['rings']}", load(bf[1]['image']))] +
                      [(f"AFTER {f['label']} turns {f['rings']}", load(f['image'])) for f in af]))
    if krows:
        sheet(args.out / f'{prefix}-key-{tag}.jpg', f'{args.after_label} {args.set} @{tag}: side +1 ally view, 1 BEFORE frame then AFTER sequence',
              krows, 1 if args.width == 360 else args.shrink)
    (args.out / f'{prefix}-compare-{tag}.json').write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding='utf-8')
    bad = [k for k, v in summary.items() if v['enemy_hp_loss']['enemy_ally'][0] != v['enemy_hp_loss']['enemy_ally'][1]
           or v['enemy_hp_loss']['enemy_enemy'][0] != v['enemy_hp_loss']['enemy_enemy'][1] or v['ok'][0] != v['ok'][1]]
    assert not bad, ('damage/cast result changed', bad)


if __name__ == '__main__':
    main()

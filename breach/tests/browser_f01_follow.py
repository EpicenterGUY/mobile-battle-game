"""Follow accepted casts without a direct hit, plus Switchback's intercept lane.
Runs only the subset named by a completed browser_f01 report.
"""
import json
import sys
from pathlib import Path
from browser_f01 import PROBE, OBSERVE, PREPARE, FREEZE_LOOP, sync_playwright, serve, select_hero

# Do not treat cooldown, pose or passive clock changes as evidence of an effect.
extra = """[a,b,c].map(x=>[x.auxArmorT,x.auxSpeedT,x.auxArmor,x.auxSpeed,
 x.b46Burst,x.b289Morph?.end,x.b289Order?.until,x.b289Order?.open,
 x.b289Gate && [x.b289Gate.x,x.b289Gate.y,x.b289Gate.angle,x.b289Gate.length,x.b289Gate.arm],
 x.mlBrace,x.mlStable,x.wardT,x.shield,x.guard,x.onyxParryUntil,x.slow,x.knock,
 x.ammo,x.reload,x.vx,x.vy,x.hp,x.ult,b66s2Left(x,'disarm')])"""
probe = PROBE.replace('let t=0', 'let lane=null,t=0').replace('if(k>=0)ok=!!skill(a,k);', '''if(k>=0)ok=!!skill(a,k);
 lane=a.b289Gate?{...a.b289Gate}:null;''')
probe = probe.replace('log.push([sample(a)', 'log.push(['+extra+',sample(a)').replace('return {ok,firstEffect','return {lane,ok,firstEffect')
ref, new, records, output = map(Path,sys.argv[1:])
cases = [k for k,(x,y) in json.loads(records.read_text()).items()
         if (x['ok'] and x['firstEffect'] is None) or k.startswith('switchback/E')]
if not cases:
    raise ValueError('empty follow-up set')
results = {}
with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
    for root in (ref,new):
        with serve(root.resolve()) as url:
            page=browser.new_page()
            page.add_init_script(f"({FREEZE_LOOP})(); Math.random=()=>.37")
            page.goto(url)
            select_hero(page,37)
            page.evaluate(OBSERVE)
            page.evaluate('window.qaManualFrames=true')
            for k in cases:
                hero,cast,side,dist,mode=k.split('/')
                for red in [False, True]:
                    row=page.evaluate(probe,dict(prepare=PREPARE,id=hero,cast=cast,
                        side=int(side),dist=int(dist),mode=mode,red=red))
                    if not row['ok']:
                        raise ValueError(k)
                    results.setdefault(k,[]).append(row)
            page.close()
diffs = {k:v for k,v in results.items() if len(v)!=4 or any(r!=v[0] for r in v)}
lanes = {k:v for k,v in results.items() if v[0]['lane']}
bad = [k for k,(x,y,u,v) in results.items() if x!=u or u!=v]
output.write_text(json.dumps(dict(count=len(cases),changes=diffs,lanes=lanes,errors=bad),indent=1))
print(len(cases),len(lanes),list(diffs)[:10],bad[:10])
if bad or not lanes:
    raise SystemExit(1)

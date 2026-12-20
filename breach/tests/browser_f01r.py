"""Compare the F-01 and F-01-R Switchback renderer with the same 120 Hz inputs."""
import gzip
import json
import math
import sys
from pathlib import Path

from browser_b293 import FIXTURE, FREEZE_LOOP, VIEWPORT
from browser_f01 import OBSERVE, PREPARE, select_hero, serve, sync_playwright

CASES = ('still', 'moving', 'high', 'down', 'turn', 'r', 'shift', 'e', 'q', 'hit', 'wall')
RUN = """({action,dir,reduce})=>{
 reduceMotion=reduce;visualDensity=0;b124zPerf.level=0;
 const a=me, foe=actors[1], start=36, rows=[];
 const continuous=['still','moving','high','down','turn'].includes(action);
 a.angle=dir===1?0:Math.PI;syncFacing(a);
 a.x=a.px=W*.45;foe.x=foe.px=a.x+dir*850;
 camX=a.x-vw/scale*.5;camY=verticalCamera(a.y);
 const begin=b170BeginArms;
 let rig,base;
 b170BeginArms=function(actor,p,...args){
  if(actor===a){
   rig=p;base=null;
   // Inside drawActor, a.walk is the visual clock. Compare here before it is restored.
   const shot=a.b122cVisualShot;
   if(shot&&elapsed-shot.at>=0&&elapsed-shot.at<=.075){
    const raw=b289RiflePose(a,shot.poseAngle,false);
    base=raw.point(raw.def.tip);
    const again=b289LiveRig(a),q=again.point(again.def.tip),m=p.point(p.def.tip);
    if(q.x!==m.x||q.y!==m.y)throw Error('repeat drift '+action);
   }
  }
  return begin.call(this,actor,p,...args);
 };
 try{
  for(let t=-start;t<(continuous?154:50);t++){
   const side=action==='turn'&&t>=5?-dir:dir;
   const pitch=action==='high'?-1.44:action==='down'?1.44:0;
   const angle=side===1?pitch:Math.PI-pitch;
   edges.clear();keys.clear();
   if(action==='moving'||action==='turn')keys.add(side===1?'d':'a');
   firing=t>=0&&(continuous||t===0);
   if(t===0&&action==='wall')walls.push({x:a.x+dir*20-2,y:650,w:4,h:100,hp:500,max:500});
   if(t===4){
    if(['r','shift','e','q'].includes(action))edges.add(action);
    if(action==='hit')hit(foe,a,5,-dir*120,-55);
    if(action==='cancel')edges.add('e');
   }
   if(t===10&&action==='cancel')hit(foe,a,5,-dir*120,-55);
   mouse.x=(a.x+Math.cos(angle)*180-camX)*scale;
   mouse.y=(a.y+bodyPose(a).sh+Math.sin(angle)*180-camY)*scale;
   tick(STEP);
   if(t< -1)continue;
   rig=null;
   b437rUpdate(a,STEP);
   ctx.save();ctx.translate(220-a.x,220-a.y);drawActor(a,1);ctx.restore();
   const arms=B169_WRISTS.get(a), shot=a.b122cVisualShot;
   if(!rig||arms.length!==2)throw Error('incomplete actor');
   const age=shot?elapsed-shot.at:null, p=rig, xy=q=>[q.x,q.y], load=p.b289.load;
   const [fx,fy]=p.def.front, front=load>.01?[fx-load*5,fy+load*5.5]:p.def.front;
   const row={t,age,angle:p.angle,axis:[p.ux,p.uy],origin:[p.ox,p.oy],tip:xy(p.point(p.def.tip)),
    rear:xy(p.point(...p.def.rear)),front:xy(p.point(...front)),body:[p.body.lean,p.body.sh],
    hp:a.hp,enemy:foe.hp,ammo:a.ammo,mode:!!a.b46Burst,pos:xy(a),aim:a.angle,
    hit:a.hit,knock:a.knock,gate:!!a.b289Gate,order:!!a.b289Order,reload:a.reload,cast:a.castTime,
    launch:shot?[shot.x,shot.y,shot.angle,shot.poseAngle]:null,blocked:!!shot?.blocked,
    local:shot?xy(shot.b189Local):null,cover:walls.map(w=>w.hp),
    rounds:shots.map(s=>[s.x,s.y,s.vx,s.vy,s.life,s.n,!!s.b123aBlocked])};
   for(const w of arms){
    const key=w.support?'support':'trigger';row[key]=xy(w);row[key+'Elbow']=[w.ex,w.ey];
   }
   if(base)row.base=xy(base);
   rows.push(row);
  }
 }finally{b170BeginArms=begin;firing=false}
 return rows;
}"""


def capture(browser, root):
    with serve(root.resolve()) as url, browser.new_context(viewport=VIEWPORT) as context:
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.add_init_script(f"({FREEZE_LOOP})();Math.random=()=>.37")
        page.goto(url)
        select_hero(page, 39)
        page.evaluate(OBSERVE)
        page.evaluate('window.qaManualFrames=true')
        out = {}
        for reduce in (True, False):
            for burst in (False, True):
                for direction in (1, -1):
                    for action in CASES if burst else CASES + ('cancel',):
                        key = f"{'on' if reduce else 'off'}/{'burst' if burst else 'precision'}/{direction}/{action}"
                        page.evaluate(FIXTURE, dict(prepare=PREPARE, burst=burst))
                        print(root, key, flush=True)
                        out[key] = page.evaluate(RUN, dict(action=action, dir=direction, reduce=reduce))
        assert not errors, errors
        return out


JOINTS = ['tip', 'trigger', 'triggerElbow', 'support', 'supportElbow']
MOVABLE = set(JOINTS + ['origin', 'rear', 'front'])


def compare(key, old, new):
    setting, mode, side, action = key.split('/')
    on = setting == 'on'
    shots = [r for r in new if r['age'] == 0]
    multiple = action in CASES[:5]
    assert len(shots) == (3 if multiple else 1) and shots[0]['t'] == 0, key
    assert [r['t'] for r in new] == list(range(-1, 154 if multiple else 50)), key
    assert len(old) == len(new)
    assert all(r['blocked'] == (action == 'wall') for r in shots), key
    if action == 'moving':
        assert (shots[-1]['pos'][0] - shots[0]['pos'][0])*int(side) > 40
    if action == 'still':
        assert all(r['pos'] == new[0]['pos'] for r in new)
    if action == 'turn':
        assert math.cos(shots[-1]['angle'])*int(side) < 0
    if action in ('high', 'down'):
        assert all(math.sin(r['angle'])*(1 if action == 'down' else -1) > .98 for r in shots)
    if action == 'r':
        assert any(r['reload'] > 0 for r in new)
    if action in ('shift', 'e', 'q'):
        assert any(r['cast'] > 0 for r in new)
        if action == 'shift':
            assert new[-1]['mode'] != new[0]['mode']
        if action == 'q':
            assert new[-1]['order']
        if action == 'e' and mode == 'precision':
            assert any(r['gate'] for r in new)
    if action in ('hit', 'cancel'):
        assert any(r['hit'] and r['knock'] for r in new) and new[-1]['hp'] < new[0]['hp']
        if action == 'cancel':
            assert new[10]['gate'] and not new[11]['gate'] and new[11]['knock'] > 0
    peak = grip = residual = axis = 0
    for a, b in zip(old, new):
        assert a.keys() == b.keys()
        for k in a.keys() - MOVABLE:
            assert a[k] == b[k], (key, a['t'], k, a[k], b[k])
        if not on or b['blocked'] or 'base' not in b or b['age'] == 0:
            assert a == b, (key, a['t'])
        else:
            u = b['age'] / .075
            weight = (1-u)**2 * (1+2*u)
            expected = [x + weight*(y-x) for x, y in zip(b['base'], b['local'])]
            residual = max(residual, math.dist(expected, b['tip']))
            peak = max(peak, math.dist(b['base'], b['tip']))
            for k in ('origin', 'trigger', 'support'):
                assert all(abs((y-x)-(v-w)) < 1e-9 for x, y, w, v in
                           zip(a[k], b[k], a['tip'], b['tip'])), (key, b['t'], k)
        grip = max(grip, math.dist(b['trigger'], b['rear']), math.dist(b['support'], b['front']))
        ux, uy = b['axis']
        dx, dy = (q-p for p, q in zip(b['origin'], b['tip']))
        axis = max(axis, abs(dx*uy-dy*ux))
    release = max((math.dist(r['tip'], r['local']) for r in shots if on and not r['blocked']), default=0)
    assert max(grip, residual, axis, release) < 1e-9, key

    def steps(rows):
        edges = [(a,b) for a,b in zip(rows, rows[1:]) if a['age'] is not None and a['age'] <= .07500001 < b['age']]
        assert len(edges) == len(shots)
        return [max(math.dist(a[k], b[k]) for a,b in edges) for k in JOINTS]
    return dict(frames=len(new), shots=len(shots), before=steps(old), after=steps(new),
                release=release, grip=grip, axis=axis, residual=residual, peakOffset=peak)


if __name__ == '__main__':
    ref, src, dst = map(Path, sys.argv[1:])
    dst.mkdir(exist_ok=True, parents=True)
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        before, after = [capture(browser, root) for root in (ref, src)]
    assert len(before) == 92 and before.keys() == after.keys()
    with gzip.open(dst/'poses.json.gz', 'wt') as f:
        json.dump([before,after], f, separators=(',',':'))
    results = {k: compare(k, before[k], after[k]) for k in before}
    (dst/'poses-summary.json').write_text(json.dumps(dict(points=JOINTS, cases=results), indent=1)+'\n')
    print(len(results), 'cases', sum(r['shots'] for r in results.values()), 'shots')

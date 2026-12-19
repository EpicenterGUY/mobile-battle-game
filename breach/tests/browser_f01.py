"""F-01 fixed 120 Hz, paired motion options. Run once per checkout, then --compare.
Exit 2 retains incomplete coverage if the engine rejected a request. Compare
the rejection reason separately. No-effect matches are never effect passes."""
import argparse, json
from pathlib import Path
from browser_b293 import FREEZE_LOOP
from browser_quality import serve
from browser_regression import OBSERVE, PREPARE, select_hero
from playwright.sync_api import sync_playwright

PROBE = r"""async ({prepare,id,cast,side,dist,mode,red,seeded=false})=>{
 elapsed=35; clearInput(); reduceMotion=red; visualDensity=0;
 // Match the gait/Glacier fixture or use a repeatable nonconstant stream per case.
 let seed=0xF01;
 Math.random=seeded?()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296):()=>.37;
 eval(prepare)({id,side,dist,transcend:cast==='QT'});
 const [a,b,c]=actors; platforms=[{x:0,y:750,w:W}];walls=[];
 Object.assign(a,{level:5,ultLock:0,arrivalAt:-100,mutations:[0,0],cool:[0,0,0,0,0],ult:100,mobCD:0});
 function place(x,z){x.x=x.px=z;x.locomotion=makeLocomotion(x)}
 place(a,W*.45);place(b,a.x+side*dist);place(c,a.x-side*90);c.hp=maxHP(c)*.5;
 if(mode==='burst')a.b46Burst=true;
 if(mode==='wall') walls.push({x:a.x+side*64-5,y:651,w:10,h:99,hp:500,max:500});
 const p={x:b.x,y:b.y-28},aim=()=>{keys.clear();edges.clear();mouse.active=true;mouse.x=(p.x-camX)*scale;mouse.y=(p.y-camY)*scale;
 if(mode==='run')keys.add(side===1?'d':'a')};
 for(let i=0;i<6;i++){aim();tick(STEP)}
 if(mode==='air'){a.y=a.py=707;a.vy=-100;a.ground=false}
 const k='SEQ'.indexOf(cast[0]),h=a.hero,orig=fire,log=[],launch=[],events=[];
 let t=0,hp=b.hp,hitTick=null,ok=false,firstEffect=null;
 if(k>=0){
  a.qaCastPoint=p;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);syncFacing(a);
  if(+cast[1])a.mutations[k]=+cast[1];
  if(k===2){
   a.tenthCharge=3;a.tenthUntil=elapsed+8;
   if(h===60)Object.assign(b75bState(a),{runes:3,lastRune:1});
   if(h===61)for(let i=0;i<3;i++)b75bBlood(a);
   if(h===62)b75bState(a).stars=[{x:p.x-80,y:722,until:elapsed+7},{x:p.x+80,y:722,until:elapsed+7}];
   if(h===64)b132State(a).n=3;
  }
 }
 if(id==='fulcrum'&&cast==='S2')a.ammo--;
 const sample=x=>[x.x,x.y,x.vx,x.vy,x.hp,x.protect,x.slow,x.guard,x.wardT,x.shield,x.healBlock,x.root,x.silence,x.knock,x.stun,x.dash,x.ammo,x.reload,x.shot,x.ult,x.cool.slice(),x.mobCD,x.actionLock,x.tenthCharge,b66s2Left(x,'disarm')];
 fire=function(owner,...args){const v=orig.call(this,owner,...args),s=shots.at(-1);
 if(owner===a&&s?.a===a)launch.push([t,s.launchX-a.x,s.launchY-a.y,s.vx,s.vy,s.life,s.n,!!s.b123aBlocked]);return v};
 try{
 const bow=cast==='B'&&h===15;
 if(bow)b207Begin(a);
 if(k>=0)ok=!!skill(a,k);
 if(cast==='X')ok=!!mobility(a);
 for(t=0;t<(k===2?360:cast==='B'?120:240);t++){
  aim();firing=cast==='B'&&(bow?t<24:t===0);if(bow&&t===24)b207Release(a,true); tick(STEP); firing=false;if(t>=1)a.qaCastPoint=null;
  if(t===(bow?24:0)&&cast==='B')ok=!!(a.shot>0||a.attack>0||a.basicArtT>0||launch.length);
  if(t===0&&k>=0&&b126aVariant(a,k)!==(cast==='QT'?1:+cast[1]||0))ok=false;
  if(b.hp!==hp){if(hitTick===null&&b.hp<hp)hitTick=t;events.push([t,hp-b.hp]);hp=b.hp}
  if(firstEffect===null&&(launch.length||shots.length||heroFields.length||events.length||a.dash>0||b.slow>0||c.hp!==maxHP(c)*.5||walls.some(w=>w.hp!==500)))firstEffect=t;
  log.push([sample(a),sample(b),sample(c),shots.map(s=>[s.x,s.y,s.vx,s.vy,s.life,s.n]),heroFields.map(f=>[f.type,f.x,f.y,f.r,f.t]),walls.map(w=>w.hp)]);
 }
 }finally{fire=orig}
 const data=new TextEncoder().encode(JSON.stringify(log));
 const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',data)),x=>x.toString(16).padStart(2,'0')).join('');
 return {ok,firstEffect,hitTick,events,launch,hash,wall:walls.map(w=>w.hp),ticks:t}
}"""

def scenarios(hero):
    focus=hero in ('glacier','astraea','switchback')
    cases=[('B',1,47,'idle'),('B',1,215,'idle'),('B',-1,215,'run'),('B',1,105,'air'),('B',-1,175,'wall')]
    cases += [(k,1,92,'idle') for k in 'S S1 S2 E E1 E2 Q QT X'.split()]
    cases += [(k,-1,162,'run') for k in ['S','E','Q','QT']]
    if hero=='switchback':
        cases += [('B',1,202,'burst'),('E',-1,202,'burst')]
    if hero=='onyx':
        cases += [('B',d,x,m) for d in [-1,1] for x in range(51,68) for m in ['idle','run']]
    if focus:
        cases += [(k,d,x,m) for k in ['B','S'] for d in [1,-1] for x,m in [(215,'idle'),(218,'idle'),(221,'idle'),(43,'idle'),(215,'run'),(215,'air'),(215,'wall')]]
    return dict.fromkeys(cases)


def run(args):
    with sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as br, serve(args.root.resolve()) as url:
        pg=br.new_page()
        pg.add_init_script(f"({FREEZE_LOOP})();Math.random=()=>.37")
        pg.goto(url)
        select_hero(pg,37)
        pg.evaluate(OBSERVE)
        ids=pg.evaluate('window.qaManualFrames=true;HERO.map(h=>h.id)')
        assert len(set(ids))==70
        out={}
        for hero in ids:
            focus=hero in ('glacier','astraea','switchback')
            if args.focus and not focus: continue
            for cast,side,dist,mode in scenarios(hero):
                key=f'{hero}/{cast}/{side}/{dist}/{mode}'
                out[key]=[pg.evaluate(PROBE,dict(prepare=PREPARE,id=hero,cast=cast,side=side,dist=dist,mode=mode,red=r,seeded=args.seeded)) for r in (False,True)]
                a,b=out[key]
                if a!=b or not a['ok']:
                    print(key,a['ok'],*[([round(v,3) for v in z['launch'][0][:3]] if z['launch'] else None,z['hitTick']) for z in (a,b)],flush=True)
            if focus or hero==ids[-1]: args.out.write_text(json.dumps(out,separators=(',',':')))
            print('done',hero,len(out),flush=True)


def classify(row):
    if not row['ok']:
        return 'not-fired'
    if row['firstEffect'] is None:
        return 'activation-only'
    return 'observed'


def compare(before, after, expected):
    if not expected or set(before) != expected or set(after) != expected:
        raise ValueError('empty or missing cases')
    counts = {}
    for key in sorted(expected):
        cast = key.split('/')[1]
        length = 360 if cast.startswith('Q') else 120 if cast == 'B' else 240
        a, b = before[key]
        x, y = after[key]
        for row in (a, b, x, y):
            if row['ticks'] != length or len(row['hash']) != 64:
                raise ValueError('incomplete trace: '+key)
        if any(not 0 <= shot[0] < length for shot in row['launch']):
                raise ValueError('out-of-window launch: '+key)
        if a != x or x != y:
            raise ValueError('normal drift or residual option difference: '+key)
        status = classify(x)
        counts[status] = counts.get(status, 0)+1
        if status == 'not-fired':
            print('NOT FIRED', key)
        if a != b:
            counts['baseline-diff'] = counts.get('baseline-diff', 0)+1
    if not counts.get('observed'):
        raise ValueError('no observed effects')
    return counts


def self_test():
    key = 'sample/B/1/215/idle'
    ok = dict(ok=True, ticks=120, firstEffect=24, launch=[[24]], hash='a'*64)
    good = {key: [ok,ok]}
    for bad in [{}, {key:[dict(ok,launch=[[120]])]*2}, {key:[]}, {key:[dict(ok,ticks=119)]*2},
                {key:[dict(ok,ok=False)]*2}, {key:[dict(ok,firstEffect=None)]*2},
                {key:[ok,dict(ok,hash='b'*64)]}]:
        try:
            compare(bad,bad,{key})
        except ValueError:
            continue
        raise AssertionError('invalid sample accepted')
    assert compare(good,good,{key}) == {'observed':1}
    print('self-test OK')


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('root',type=Path,nargs='?')
    ap.add_argument('out',type=Path,nargs='?')
    ap.add_argument('--seeded',action='store_true')
    ap.add_argument('--focus',action='store_true')
    ap.add_argument('--compare',action='store_true',help='arguments are before.json and after.json')
    ap.add_argument('--self-test',action='store_true')
    args=ap.parse_args()
    if args.self_test:
        self_test()
    elif not args.root or not args.out:
        ap.error('provide both paths')
    elif args.compare:
        roster=json.loads((Path(__file__).resolve().parents[1]/'standards/roster-order.json').read_text())['order']
        expected={f'{hero}/{k}/{side}/{d}/{mode}' for _,hero in roster for k,side,d,mode in scenarios(hero)}
        if len(roster)!=70 or len(expected)!=1408:
            raise ValueError('scenario manifest mismatch')
        counts=compare(json.loads(args.root.read_text()), json.loads(args.out.read_text()), expected)
        print(counts)
        if counts.get('not-fired'):
            raise SystemExit(2)
    else:
        run(args)

"""Resumable B313 visual survey. One real combat sheet per hero and layout."""
import argparse
import hashlib
import json
from pathlib import Path

import browser_b309_lens_compare as lens
from browser_b313_crowd import EXTRA, ANCHOR

TICKS = dict(B=[0,3,8,14,20,22,23,27,36,48,66], S=[0,4,10,18,28,42,60,84,112],
             E=[0,4,10,18,28,42,60,84,112], Q=[0,6,14,24,36,53,72,92,120,158,210])
PROBE = lens.PROBE
for old, new in [
    ("for(const view of ['ally','enemy'])", "for(const view of [low?'enemy':'ally'])"),
    ('cx=a.x+side*120', 'cx=a.x+side*77'),
    ('ww=520,wh=250,ow=364,oh=175', 'ww=438,wh=250,ow=306,oh=175'),
    ("if(cast==='B')firing=i<60;", "if(cast==='B'){firing=i<38;a.angle=Math.atan2(p.y-(a.y-28),p.x-a.x);}"),
    ('if(!ticks.includes(i))continue;', '''if(b.hp<hp0&&out.hit==null)out.hit=i;
    if(cast==='B'&&out.action==null&&(a.attack>0||a.basicArtT>0||shots.some(s=>s.a===a)))out.action=i;
    if(!ticks.includes(i))continue;'''),
    ('return out;', 'out.ko=HERO[id].ko;return out;')
]:
    assert PROBE.count(old)==1,old
    PROBE=PROBE.replace(old,new)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--width',type=int,choices=(1280,360,656),required=True)
    ap.add_argument('--first',type=int,default=1)
    ap.add_argument('--last',type=int,default=70)
    ap.add_argument('--root',type=Path,default=lens.ROOT)
    args=ap.parse_args()
    w=args.width
    mobile=w!=1280
    side=-1 if w==360 else 1
    probe=PROBE.replace(ANCHOR,EXTRA+ANCHOR) if w==360 else PROBE
    out=args.out/str(w)
    out.mkdir(exist_ok=True,parents=True)
    version=hashlib.sha256((args.root/'breach/index.html').read_bytes()+Path(__file__).read_bytes()).hexdigest()
    with lens.sync_playwright() as pw,pw.chromium.launch(executable_path='/usr/bin/chromium') as browser:
        with lens.serve(args.root) as url, browser.new_context(viewport={'width':w,'height':{1280:800,360:840,656:728}[w]},
                is_mobile=mobile,has_touch=mobile) as context:
            errors=[]
            for number in range(args.first,args.last+1):
                path=out/f'{number:02}.json'
                if path.exists() and path.with_suffix('.jpg').exists() and json.loads(path.read_text())['version']==version:
                    continue
                if not context.pages or number%10==1:
                    for item in context.pages:
                        item.close()
                    page=context.new_page()
                    page.on('pageerror',lambda e:errors.append(str(e)))
                    page.add_init_script(lens.FREEZE_LOOP)
                    page.goto(url)
                    lens.select_hero(page,0)
                    page.evaluate(lens.OBSERVE)
                    page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
                rows=[]
                info=dict(number=number,width=w,version=version,casts={})
                for cast,ticks in TICKS.items():
                    dist=90 if cast=='B' else 150
                    data=page.evaluate(probe,dict(prepare=lens.PREPARE,id=number-1,cast=cast,side=side,
                                       low=mobile,ticks=ticks,attribute=False,dist=dist))
                    assert len(data['frames'])==len(ticks) and not errors,(number,cast,errors)
                    info.update(slug=data['slug'],ko=data['ko'])
                    ok=data['action'] is not None if cast=='B' and 'action' in data else cast!='B' and data['ok']
                    info['casts'][cast]=dict(ok=ok,hit=data.get('hit'),loss=data['enemy_enemy' if mobile else 'enemy_ally'])
                    rows.append((f"{cast} {dist}px  first damage {data.get('hit')}  {'check cast' if not ok else ''}",
                                 [(f['label'],lens.load(f['image'])) for f in data['frames']]))
                lens.sheet(path.with_suffix('.jpg'),f"{number} {data['slug']} {w} side {side} / B313 120Hz",rows,.72)
                path.write_text(json.dumps(info,ensure_ascii=False,indent=1)+'\n')
                print(number,info['slug'],[c for c,x in info['casts'].items() if not x['ok']],flush=True)

if __name__=='__main__':
    main()

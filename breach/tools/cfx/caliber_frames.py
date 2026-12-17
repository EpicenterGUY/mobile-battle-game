"""Capture real Caliber combat at 120 Hz. Uses the paired B313 probe including its SHIFT recast."""
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'tests'))
from browser_b313_caliber import lens

CASES={'B':270,'S':270,'SC':270,'E':162,'Q':270,'QC':210}
VIEWS={'movie':(1280,800,2),'cover':(915,412,2.625),'inner':(840,760,2),'low':(915,412,2.625),'pc':(1280,800,1)}
def probe():
    # Keep the original setup, combat calls, hit/pose recorders and cleanup.
    js=lens.PROBE
    for old,new in [
        # Movies render each tick. Advance the pose bridge clock as in live play.
        # Sparse screenshots retain the original B313 setup for paired stills.
        ('me=view;running=false;', 'const pausedBefore=paused;me=view;running=movie;if(movie)paused=false;'),
        ('running=run;me=keep;', 'running=run;me=keep;paused=pausedBefore;'),
        ("if(cast.startsWith('QC'))", "if(cast==='SC'||cast==='QC')"),
        ('out.lock=!!skill(a,0);', "if(cast==='QC'){out.lock=!!skill(a,0);"),
        ('target();\n }\n if(cast=', 'target();}\n }\n if(cast='),
        ('const basic=cast.startsWith', '''if(cast==='QC'){
           const e=make(3,b.team,b.x+42);resetIdentity(e);place(e,b.x+42,692);
           e.locomotion=makeLocomotion(e);e.dummy=true;e.protect=0;e.hp=2000;actors.push(e);
          }
          const basic=cast.startsWith'''),
        (js[js.index('const frame={t,count:'):js.index('\n  }\n }finally{hit=damage;')], '''const z=cv.width/vw*scale;
          tile.width=1000;tile.height=600;
          tc.drawImage(cv,Math.round((mx-camX)*z)-500,Math.round((my-camY)*z)-354,1000,600,0,0,1000,600);
          out.frames.push({t,image:(movie?tile:cv).toDataURL('image/jpeg',.97).split(',')[1],
           d:visualDensity,reduced:reduceMotion,locked:!!b306Chamber(a)});
          '''),
        ('prepare,cast,side,low,ticks,dist','prepare,cast,side,low,ticks,dist,movie')]:
        assert js.count(old)==1,old
        js=js.replace(old,new)
    return js

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('views',nargs='+',choices=VIEWS)
    args=parser.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    js=probe()
    with lens.sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser, lens.serve(args.root.resolve()) as url:
        for mode in args.views:
            w,h,dpr=VIEWS[mode]
            page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=dpr,is_mobile=w<1000,has_touch=w<1000)
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.add_init_script(lens.FREEZE_LOOP)
            page.goto(url)
            lens.select_hero(page,34)
            page.evaluate(lens.OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            for cast,dist in CASES.items():
                ticks=list(range(85)) if mode=='movie' else [0,2,5,8,10,12,14,16,18,20,22,24,26,28,32,40,58,84]
                data=page.evaluate(js,dict(prepare=lens.PREPARE,cast=cast,dist=dist,side=1,ticks=ticks,low=mode=='low',movie=mode=='movie'))
                assert data['ok'] and not errors,(cast,errors)
                assert cast!='SC' or data['frames'][0]['locked']
                assert cast!='QC' or (data['lock'] and sum(i[4]=='b255Vent' for i in data['impacts'])==2)
                print(mode,cast,data['hits'],flush=True)
                (args.out/f'{mode}-{cast}.json').write_text(json.dumps(data))
            page.close()
if __name__=='__main__':main()

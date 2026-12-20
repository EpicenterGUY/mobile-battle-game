"""Capture live Glacier shots, shatter and shrinking ice fields on the B313 scene."""
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'tests'))
from browser_b313_glacier import lens

CASES={'B':(215,47,[1,10,19,24]),'S':(215,61,[4,13,17,25,36]),
       'EC':(215,53,[0,6,13,24,36]),'Q':(215,202,[20,30,77,90,143,150,160,179])}
VIEWS={'movie':(1280,800,2),'cover':(915,412,2.625),'inner':(840,760,2),'low':(915,412,2.625)}

def probe():
    js=lens.PROBE
    for old,new in [
        ("for(const view of ['ally','enemy'])","for(const view of [attribute?'enemy':'ally'])"),
        ('if(attribute&&', 'if(false&&'),
        ('me=view;running=false;', 'const pause=paused;me=view;running=true;paused=false;'),
        ('me=saved;running=run;', 'me=saved;running=run;paused=pause;'),
        ('if(!ticks.includes(i))continue;', ''),
        ('frame=crop(view+\' t\'+i);', '''frame={t:i};'''),
        ('out.frames.push(frame);','''if(ticks.includes(i)){
          const z=scale*cv.width/vw;
          tile.width=880;tile.height=720;
          tc.drawImage(cv,Math.round((cx-camX)*z)-440,Math.round((cy-camY)*z)-(cast[0]==='Q'?373:335),880,720,0,0,880,720);
          frame.image=(vw===1280?tile:cv).toDataURL('image/jpeg',.96).split(',')[1];
          frame.low=visualDensity;frame.reduce=reduceMotion;
          out.frames.push(frame);
         }''')]:
        assert old in js,old
        js=js.replace(old,new)
    return js

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('root',type=Path)
    ap.add_argument('out',type=Path)
    ap.add_argument('views',nargs='+',choices=VIEWS)
    args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    with lens.sync_playwright() as pw, pw.chromium.launch(executable_path='/usr/bin/chromium') as browser, lens.serve(args.root.resolve()) as url:
        for mode in args.views:
            w,h,dpr=VIEWS[mode]
            page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=dpr,is_mobile=w<1000,has_touch=w<1000)
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.add_init_script(lens.FREEZE_LOOP)
            page.goto(url)
            lens.select_hero(page,37)
            page.evaluate(lens.OBSERVE)
            page.evaluate('window.qaManualFrames=true; Math.random=()=>.37')
            for cast,(dist,end,frames) in CASES.items():
                ticks=list(range(end+1)) if mode=='movie' else frames
                data=page.evaluate(probe(),dict(prepare=lens.PREPARE,id=37,cast=cast,dist=dist,side=1,
                                   ticks=ticks,low=mode=='low',attribute=mode=='inner'))
                assert data['ok'] and not errors,(cast,errors)
                hp=2000
                hits=[]
                for i,row in enumerate(data['track']):
                    if row[0]<hp:hits.append(i)
                    hp=row[0]
                print(mode,cast,hits,flush=True)
                (args.out/f'{mode}-{cast[0]}.json').write_text(json.dumps(data))
            page.close()
if __name__=='__main__':main()

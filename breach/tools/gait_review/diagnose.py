"""Opt-in extended stride measurement. No edits to the game or legacy gait gates."""
import argparse
import base64
import io
import json
import shutil
import time
from pathlib import Path
from PIL import Image
from metrics import contacts, reversals, section
from walk import PROBE, ROOT, serve, FREEZE_LOOP, select_hero, OBSERVE, PREPARE, sync_playwright

HEROES={'reaper':17.93,'caliber':20.46,'tecton':19.73}


def measure(browser,url,dest):
    page=browser.new_page(viewport={'width':1280,'height':800})
    page.add_init_script(f"({FREEZE_LOOP})();Math.random=()=>.37")
    errors=[]
    page.on('console',lambda m:errors.append(m.type) if m.type=='error' else None)
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(url)
    select_hero(page,37)
    page.evaluate(OBSERVE)
    page.evaluate('window.qaManualFrames=true')
    summary={}
    for hero,prior in HEROES.items():
        result=summary[hero]=dict(priorMax=prior)
        for mode in ('slow','DA','AD'):
            slow=mode=='slow'
            frames=page.evaluate(PROBE,dict(prepare=PREPARE,id=hero,diagnose=True,
                film=False if slow else list(range(240,270)),limit=240 if slow else 270,
                inverse=mode=='AD',slowEnd=240 if slow else 60))['frames']
            if slow:
                rows=frames[30:240]
                result[mode]=contacts(rows)
                result[mode]['speed']=section(rows)['speed']
                assert result[mode]['stats']['all']['pairs']>0,hero
            else:
                result[mode]=reversals(frames[240:270])
                result[mode]['preTurn']=contacts(frames[90:240])['stats']
                strip=Image.new('RGB',(1920,300))
                first=max(240,min(266,result[mode]['frames'][0]-1))
                result[mode]['filmStart']=first
                for i,f in enumerate(frames[first:first+4]):
                    strip.paste(Image.open(io.BytesIO(base64.b64decode(f['image']))),(480*i,0))
                strip.save(dest/f'{hero}-{mode}.jpg',quality=91)
        print(hero,[(m,result[m]['p95'],result[m]['max'],result[m]['frames']) for m in ('DA','AD')],flush=True)
    assert not errors,errors
    page.close()
    return summary


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('out',type=Path)
    dest=ap.parse_args().out
    dest.mkdir(parents=True,exist_ok=False)
    start=time.monotonic()
    with sync_playwright() as pw,pw.chromium.launch(executable_path=shutil.which('chromium')) as browser,serve(ROOT) as url:
        data=measure(browser,url,dest)
        (dest/'gait.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
    print('seconds',round(time.monotonic()-start,2))

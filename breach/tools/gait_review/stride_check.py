"""Extra slow-distance and heavy-contact windows on the candidate."""
from walk import PROBE,ROOT,serve,FREEZE_LOOP,select_hero,OBSERVE,PREPARE,sync_playwright,shutil,json,Path,sys
from metrics import section
dest=Path(sys.argv[1])
with sync_playwright() as pw,pw.chromium.launch(executable_path=shutil.which('chromium')) as browser,serve(ROOT) as url:
    pg=browser.new_page(viewport={'width':1280,'height':800})
    pg.add_init_script(FREEZE_LOOP)
    pg.goto(url)
    select_hero(pg,37)
    pg.evaluate(OBSERVE)
    pg.evaluate('window.qaManualFrames=true')
    heavy=pg.evaluate('()=>[...C3_HEAVY.keys()].map(i=>HERO[i].id)')
    assert len(heavy)==8
    out={}
    for mode,ids in [('slow',['reaper','caliber','tecton']),('heavy',heavy)]:
        probe=PROBE.replace('f<750','f<240' if mode=='slow' else 'f<380')
        if mode=='slow':probe=probe.replace('f<60?m','f<240?m')
        for h in ids:
            a=pg.evaluate(probe,dict(prepare=PREPARE,id=h,film=False))['frames']
            d=out.setdefault(h,{})
            if mode=='slow':d['steady35']=section(a[30:240])
            else:
                d['forward']=section(a[90:240]);d['back']=section(a[270:380])
            print(h,mode,[(k,v['plantPairs'],v['plant95'],v['ms'])for k,v in d.items()],flush=True)
    dest.write_text(json.dumps(out,indent=1))

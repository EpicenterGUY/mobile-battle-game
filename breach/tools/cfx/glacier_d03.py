"""Glacier 360 CSS px. Synthetic actors, no data copied from a user session."""
import argparse
from base64 import b64decode
import json
from pathlib import Path
import time

from PIL import Image

import glacier_frames as g

from browser_b313_glacier import B, S

lens=g.lens
CASES={'B':[1,18,19,24],'S':[1,16,17,25],'X':[0,4,12,26,40],
       'EM':[0,8,13,20],'QM':[77,89,90,91,99,143,149,150,160]}


def probe():
    js=g.probe()
    for old,new in [
        ("cast.endsWith('M')&&[0,8,30,90,150].includes(i)",'false'),
        ("if(cast==='S2')", """if(cast==='X'&&dist===111){
          for(const x of [-112,-111,112])add(0,x-dist);
        }
        if(cast==='S2')"""),
        ("else if(cast==='X'){out.ok=!!mobility(a);}", """else if(cast==='X'||cast==='idle'){
          out.ok=cast==='idle'||!!mobility(a);
          out.pulse=actors.filter(e=>e.team!==a.team).map(e=>[e.x-a.x,2000-e.hp,e.slow]);
          out.center=[a.x,a.y-28];
        }"""),
        ('const boxes=[],stamp=',"""const geometry=[],stampLine=P.lineTo,stampArc=P.arc;
        const boxes=[],stamp="""),
        ('return drawIce(ctx,f,...args);',"""if(f.style!=='b258Vent')return drawIce(ctx,f,...args);
          const arcs=[],xs=[];
          P.arc=function(x,y,r){arcs.push(r);return stampArc.apply(this,arguments)};
          P.lineTo=function(x){xs.push(x);return stampLine.apply(this,arguments)};
          try{return drawIce(ctx,f,...args)}
          finally{
            P.lineTo=stampLine;P.arc=stampArc;
            geometry.push({center:[f.x,f.y],angle:f.angle,r:f.r,arcs,extent:[Math.min(...xs),Math.max(...xs)]});
          }"""),
        ('frame.warnings=warnings;',"""frame.warnings=warnings;
          frame.targets=actors.filter(e=>e.team!==a.team).map(e=>[actors.indexOf(e),e.x,e.y-28,e.hp,e.slow,b66s2Left(e,'disarm')]);
          frame.locks=fx.filter(f=>f.style==='b258Ult').flatMap(f=>f.art.locks.map(([x,y])=>[x+f.x,y+f.y]));
          frame.fractures=fx.filter(f=>f.b319Fracture).map(f=>[f.x,f.y]);
          frame.vent=geometry;
          frame.motion=[a.attack,a.castTime,a.castKind,qa.poses.at(-1)?.coordinates];
          frame.scale=scale;""")]:
        assert js.count(old)==1,old
        js=js.replace(old,new)
    return js


def run(pg,out,cast,dist,ticks,enemy=False):
    key=cast+('-enemy' if enemy else '-edge' if dist==111 else '')
    d=pg.evaluate(probe(),dict(prepare=lens.PREPARE,id=37,cast=cast,side=1,dist=dist,
                               ticks=ticks,low=False,attribute=enemy))
    assert d['ok'] and d.get('join',True),key
    hp=2000
    hits={}
    for t,row in enumerate(d['track']):
        if row[0]<hp:
            hits[t]=round(hp-row[0],5)
        hp=row[0]
    result=dict(hits=hits,sites=d.get('sites'),pulse=d.get('pulse'),frames=d['frames'])
    print(key,hits,d.get('pulse'),flush=True)
    for f in d['frames']:
        raw=b64decode(f.pop('image'))
        if cast!='idle' and dist!=111:
            (out/f"{key}-{f['t']:03}.jpg").write_bytes(raw)
        for k in ['rings','full','low','reduce','cuffs']:
            del f[k]
    if cast in ('B','S'):
        effect=next(v for row in d['track'] for v in row if isinstance(v,list) and v[0]=='b258Hit')
        result['contact']=effect
        assert list(hits)==[18 if cast=='B' else 16],hits
        assert abs(effect[1]-d['track'][next(iter(hits))][1])<=17
        assert effect[4]==(18 if cast=='B' else 85)
    elif cast in CASES:
        baseline=json.loads((lens.ROOT/'breach/evidence/cfx-glacier/refine/report-360.json').read_text())
        ref=baseline[f'360-{cast}-1']
        assert list(hits)==ref['hits'] and d.get('sites')==ref['sites'],key
        for style,args in ref['cues'].items():
            if style.startswith('b258'):
                assert any(isinstance(v,list) and v[0]==style and v[4]==args[3]
                           for v in d['track'][args[0]]),(key,style)
    if cast=='X':
        f=d['frames'][0]
        for x,damage,slow in d['pulse']:
            assert (damage>0 and slow==1.5) if abs(x)<=111 else (damage==slow==0)
        vent=f['vent'][0]
        assert vent['center']==d['center'] and vent['arcs']==[100,100] and vent['angle']==0,vent
        assert vent['extent'][0]<0<vent['extent'][1]
        if dist==78:
            assert all(frame['vent'][0]['arcs']==[100,100] for frame in d['frames'][:-1])
            assert not d['frames'][-1]['vent']
            assert all(frame['targets'][0][4]>0 for frame in d['frames'])
    if cast=='QM':
        frames={f['t']:f for f in d['frames']}
        assert frames[89]['warnings']==[[115,2,75,False]]
        assert frames[90]['warnings']==[[75,3,None,False]] and not frames[150]['warnings']
        assert frames[91]['warnings']==[[75,3,None,False]]
        f=frames[90]
        ids=[[x,y] for _,x,y,_,_,cc in f['targets'] if cc>0]
        assert len(ids)==3 and sorted(f['locks'])==sorted(ids) and not f['fractures'],f
        f=frames[150]
        assert not f['locks'] and len(f['fractures'])==3,f
        assert sorted(f['fractures'])==sorted([x,y] for _,x,y,*_ in f['targets'])
        assert all(t[3]<prior[3] for t,prior in zip(f['targets'],frames[149]['targets']))
    (out/f'{key}.json').write_text(json.dumps(result,indent=1)+'\n')
    return result


def sheet(out,key,ticks):
    strip=Image.new('RGB',(360*len(ticks),840))
    for i,t in enumerate(ticks):
        with Image.open(out/f'{key}-{t:03}.jpg') as image:
            strip.paste(image.resize((360,840),Image.Resampling.LANCZOS),(360*i,0))
    strip.save(out/f'{key}.jpg',quality=93)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('out',type=Path)
    out=ap.parse_args().out
    out.mkdir(parents=True,exist_ok=False)
    start=time.monotonic()
    with lens.sync_playwright() as pw,pw.chromium.launch(executable_path='/usr/bin/chromium') as browser,lens.serve(lens.ROOT) as url:
        page=browser.new_page(viewport=dict(width=360,height=840),device_scale_factor=3,is_mobile=True,has_touch=True)
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('console',lambda m:errors.append(m.type) if m.type=='error' else None)
        page.add_init_script(f"({lens.FREEZE_LOOP})();Math.random=()=>.37")
        page.goto(url)
        lens.select_hero(page,37)
        page.evaluate(lens.OBSERVE)
        page.evaluate('window.qaManualFrames=true')
        run(page,out,'idle',78,CASES['X'])
        run(page,out,'X',111,[0])
        for cast,ticks in CASES.items():
            run(page,out,cast,78 if cast=='X' else 215,ticks)
            sheet(out,cast,ticks if cast!='QM' else [89,90,91,149,150])
        run(page,out,'QM',215,CASES['QM'],True)
        sheet(out,'QM-enemy',[89,90,91,149,150])
        assert not errors,errors
    # Keep the original DPR1, reduced-motion, sampled-render hit ticks separate.
    ref=json.loads((lens.ROOT/'breach/evidence/cfx-glacier/refine/report-360.json').read_text())
    controls={}
    for (_,cast,side),r in lens.run(lens.ROOT,360,True,None,[(37,'B',B,215),(37,'S',S,215)]).items():
        key=f'360-{cast}-{side}'
        track=r['track'][:len(r['track'])//2]
        hits=[i for i,row in enumerate(track) if row[0]<(track[i-1][0] if i else 2000)]
        assert hits==ref[key]['hits'],(key,hits)
        controls[key]=hits
    (out/'controls.json').write_text(json.dumps(controls,indent=1)+'\n')
    print('seconds',round(time.monotonic()-start,2))

"""Compare airborne swings and hits before/after the Reaper basic's damage tick."""
import argparse, base64, io, json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'tests'))
from browser_b313_reaper import lens

def probe():
    js=lens.PROBE
    for old,new in [
        ("for(const view of ['ally','enemy'])", "for(const view of ['ally'])"),
        ("if(cast==='B')", "if(cast.startsWith('B'))"),
        ("if(cast.startsWith('B'))firing=i<60;", """if(cast.startsWith('B'))firing=i===0;
         if((cast==='BH'&&i===10)||(cast==='BR'&&i===22))hit(b,a,16,-side*120,-70);"""),
        ("me=view;running=false;", "const pause=paused;me=view;running=true;paused=false;"),
        ("me=saved;running=run;", "me=saved;running=run;paused=pause;"),
        ("if(!ticks.includes(i))continue;", ""),
        ("const setup=eval(prepare)", """const original=b437qaFlash;let rig;
         b437qaFlash=function(e,r,...args){if(e===actors[0])rig=r;return original(e,r,...args);};
         const setup=eval(prepare)"""),
        ("}finally{P.arc=arc;", "}finally{b437qaFlash=original;P.arc=arc;"),
        ("frame=crop(view+' t'+i);", """frame={};
         const wrists=B169_WRISTS.get(a)||[];
         const grip=['rear','front'].map((key,k)=>{
          const point=rig.point(...rig.def[key]);
          const hand=wrists.find(h=>h.support===(k===1));
          return hand?Math.hypot(point.x-hand.x,point.y-hand.y):null;
         });
         (out.grips??=[]).push(grip);
         (out.state??=[]).push([a.hp,b.hp,a.knock,a.ground,a.b76a2?.pending??false]);
         if(ticks.includes(i)){
          const z=cv.width/vw*scale;
          tile.width=260;tile.height=230;
          tc.drawImage(cv,(a.x-camX-85)*z,(a.y-camY-135)*z,170*z,150*z,0,0,260,230);
          frame.image=tile.toDataURL().split(',')[1];
         }"""),
        ('out.frames.push(frame);','if(ticks.includes(i))out.frames.push(frame);')]:
        assert old in js,old
        js=js.replace(old,new)
    return js

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference',type=Path,required=True)
    parser.add_argument('--root',type=Path,default=lens.ROOT)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    lens.PROBE=probe()
    times=[0,9,10,17,18,22,26,38,54]
    cases=[(18,c,times,93) for c in ['BA','SA','EA','BH','BR']]
    runs=[lens.run(path.resolve(),1280,False,None,cases) for path in [args.reference,args.root]]
    font=ImageFont.truetype('DejaVuSans-Bold.ttf',16)
    result={}
    for side in (1,-1):
        board=Image.new('RGB',(260*len(times),260*len(cases)), '#121a26')
        for j,(_,cast,_,_) in enumerate(cases):
            old,d=[run[18,cast,side] for run in runs]
            for field in ('track','conditions','state','grips'):
                assert d[field]==old[field],(field,cast,side)
            strikes=[i for i,(_,hp,*_) in enumerate(d['state']) if hp<(d['state'][i-1][1] if i else 2000)]
            rows=[v for pair in d['grips'] for v in pair]
            result[cast+str(side)]=dict(hits=strikes,gripMax=max(v for v in rows if v is not None),
                missing=rows.count(None),states=d['state'])
            print(cast,side,strikes,rows.count(None),result[cast+str(side)]['gripMax'],flush=True)
            if cast=='BH':assert not strikes and d['state'][10][2]>0
            if cast=='BR':assert strikes==[18] and d['state'][22][2]>0
            if cast.endswith('A'):assert not d['state'][0][3]
            for n,(t,f) in enumerate(zip(times,d['frames'])):
                x,y=n*260,j*260
                ImageDraw.Draw(board).text((x+9,y+5),f'{cast}    /   t +{t:02}',font=font,fill='#ead4ff')
                board.paste(Image.open(io.BytesIO(base64.b64decode(f['image']))),(x,y+28))
        board.save(args.out/f'grip-{side}.jpg',quality=93,subsampling=0)
    (args.out/'interrupt.json').write_text(json.dumps(result,indent=1))

if __name__=='__main__':
    main()

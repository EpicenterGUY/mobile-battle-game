"""Reaper-only visual review. Matched fixed-step combat, actual canvas text and frame strips."""
import argparse
import json
from pathlib import Path
from browser_b313_blades import lens

CUT = [0, 1, 2, 3, 5, 8, 12, 16, 20, 25, 30, 34, 44]
HARVEST = [0, 12, 20, 21, 22, 28, 42, 61, 62, 63, 72, 88, 102, 103, 104, 110, 118, 129, 135]
CASES = [(18, 'B', [13, 16, 17, 18, 19, 20, 24, 30, 42, 54], 105),
         (18, 'Q', HARVEST, 90), (18, 'QT', HARVEST + [143, 144, 145, 152, 166, 177], 96),
         (18, 'QC', [21, 27, 62, 68, 102, 103, 104, 109, 117, 131], 88)]
CASES += [(18, c, CUT, d) for c, d in [('S', 90), ('E', 90), ('S1', 155), ('E1', 120),
          ('S2', 118), ('E2', 110), ('EC', 90), ('EM', 200), ('SA', 105), ('EA', 110)]]

def inject(key, code):
    assert lens.PROBE.count(key) == 1, key
    lens.PROBE = lens.PROBE.replace(key, code)

inject('for(const x of actors)x.locomotion', """
 if(cast.endsWith('C'))for(const [h,dx] of [[54,86],[61,105]]){
  const e=make(h,b.team,a.x+side*dx);place(e,a.x+side*dx);
  e.dummy=true;e.protect=0;e.hp=2000;actors.push(e);
 }
 if(cast.endsWith('A')){place(a,a.x,680);a.vx=-side*110;a.vy=-65;}
 for(const x of actors)x.locomotion""")
inject('out.ok=!!skill(a,k);', """
 if(k<2)a.mutations[k]=Number(cast[1])||0;
 if(['E1','E2','EC','EM','QT'].includes(cast)){
  a.hp=maxHP(a)*.5;a.souls=3;a.soulUntil=elapsed+10;
 }
 if(cast==='QT'){a.transcend=true;a.level=8;a.contrib.damage=1100;}
 out.ok=!!skill(a,k);""")
inject('if(!ticks.includes(i))continue;', """
 (out.conditions??=[]).push([a.hp,a.vx,a.vy,a.soulUntil,b.vx,b.vy,
  ...actors.slice(3).map(e=>[e.hp,e.slow,e.vx,e.vy]),...heroFields.map(f=>[f.stage,f.r,f.next])]);
 if(!ticks.includes(i))continue;
 // Profile text bounds in the same pass as the image. Match drawDamageLabel's canvas stroke.
 const boxes=[],stamp=P.strokeText;
 P.strokeText=function(t,x,y){
  if(this===ctx&&fx.some(f=>f.damageTarget!==undefined&&f.text===t)){
   const m=this.measureText(t),w=m.width/2+this.lineWidth/2,h=parseFloat(this.font.match(/[0-9.]+px/)[0])*.5+this.lineWidth/2;
   boxes.push([x-w,y-h,x+w,y+h]);
  }
  return stamp.apply(this,arguments);
 };
 """)
inject("out.frames.push(frame);", """P.strokeText=stamp;
 frame.count=boxes.length;
 frame.overlaps=boxes.reduce((n,b,j)=>n+boxes.slice(0,j).filter(a=>a[0]<b[2]&&b[0]<a[2]&&a[1]<b[3]&&b[1]<a[3]).length,0);
 out.frames.push(frame);""")
inject('cx=a.x+side*120', "cx=a.x+side*(k===2||cast[1]==='2'?0:65)")
inject('ww=520,wh=250,ow=364,oh=175', 'ww=414,wh=376,ow=310,oh=282')

def flow(folder):
    """Every display frame in a reduced-motion cover simulation, including the second basic."""
    inject("firing=i<60", "firing=i<132")
    inject("if(!ticks.includes(i))continue;", """
     if(cast==='S'&&i===1)p.x=a.x-side*230;
     if(!ticks.includes(i))continue;""")
    inject("ww=414,wh=376,ow=310,oh=282", "ww=480,wh=520,ow=264,oh=286")
    inject("cy=a.y-50", "cy=a.y-90")
    inject("for(const view of ['ally','enemy'])", "for(const view of ['ally'])")
    inject("frame.count=boxes.length;", """
     frame.fullView=(cast==='QC'&&[21,63,103,111].includes(i)||cast==='EC'&&i===1)?
      cv.toDataURL().split(',')[1]:null;
     frame.step=a.heavyPair?.step;
     frame.count=boxes.length;""")
    stats = {}
    for c,first,last,d in [('B',0,146,105),('S',1,39,90),('EC',1,41,90),('QC',1,141,89),('QT',1,177,96)]:
        times = range(first,last+1,2)
        run = lens.run(lens.ROOT,360,True,None,[(18,c,times,d)])
        for (hero,cast,side),data in run.items():
            frames = data['frames']
            assert len(frames)==len(times) and data['ok']
            assert all(f['overlaps']==0 for f in frames),c
            hits=[i for i,v in enumerate(data['track']) if v[0]<(data['track'][i-1][0] if i else 2000)]
            if c=='B':
                assert len(hits)>=2 and any(f.get('step')==1 for f in frames)
            stats[f'{c}/{side}']=dict(hits=hits,frames=len(frames),labels=sum(f['count'] for f in frames))
            if side==1:
                continue
            rows=[]
            for j in range(0,len(frames),10):
                row=frames[j:j+10]
                rows.append((c,[(f['label'],lens.load(f['image'])) for f in row]))
            lens.sheet(folder/f'flow-{c}.jpg','360 / 60 Hz / '+c,rows,.76)
            full=[(f['label'],lens.load(f['fullView'])) for f in frames if f['fullView']]
            if full:
                lens.sheet(folder/f'viewport-{c}.jpg','360 / full canvas',[(c,full)],1)
        print(c,stats[f'{c}/-1'],flush=True)
    (folder/'flow.json').write_text(json.dumps(stats,indent=1)+'\n')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, default=lens.ROOT)
    parser.add_argument('--reference', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--width', type=int, choices=[1280,360,656])
    parser.add_argument('--flow',action='store_true')
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    if args.flow:
        return flow(args.out)
    for w in ([args.width] if args.width else [360,656,1280]):
        run = lens.run(args.root,w,w!=1280,None,CASES)
        report, kit, variants, crowd = {}, [], [], []
        for h,c,t,d in CASES:
            for side in (1,-1):
                a = run[h,c,side]
                key = f'{c}-{side}-{w}'
                path = key+'.json'
                assert a['ok'],key
                versions = [('base',a)]
                if args.reference:
                    b = json.loads((args.reference/path).read_text())
                    for field in ('track','conditions'):
                        assert a[field]==b[field],(key,field)
                    versions = [('before',b),('after',a)]
                else:
                    (args.out/path).write_text(json.dumps(a))
                hits = [i for i,v in enumerate(a['track'][:max(t)+1]) if v[0]<(a['track'][i-1][0] if i else 2000)]
                assert hits==({'B':[18],'Q':[21,62,103],'QT':[21,62,103,144],'QC':[21,62,103],'EM':[]}.get(c,[0])),(key,hits)
                report[key] = dict(hits=hits,ticks=len(a['track']),damage=a['enemy_ally'],
                    labels={name:[sum(f[k] for f in data['frames']) for k in ('count','overlaps')] for name,data in versions},
                    scenes=a['scenes'])
                if args.reference:
                    assert report[key]['labels']['after'][1]==0, key
                    assert report[key]['labels']['before'][0]==report[key]['labels']['after'][0], key
                if side!=(-1 if w==360 else 1):continue
                for name,data in versions:
                    frames=data['frames'][:len(t)] if w==1280 else data['frames'][len(t):]
                    row=[(f['label'],lens.load(f['image'])) for f in frames]
                    if c in ('B','S','E','Q'):
                        kit.append((c+' '+name,row if c!='Q' else row[:10]))
                        if c=='Q':kit.append((c+' '+name+' finish',row[10:]))
                    elif c.endswith('C'):
                        crowd.append((c+' '+name,row))
                    elif data is a:
                        for j in range(0,len(t),13):variants.append((c,row[j:j+13]))
        (args.out/f'report-{w}.json').write_text(json.dumps(report,indent=1)+'\n')
        for tag,rows in [('kit',kit),('variants',variants),('crowd',crowd)]:
            lens.sheet(args.out/f'{tag}-{w}.jpg',f'Reaper / {w} / 120 Hz / '+tag, rows,.8)
        print(w,'matched' if args.reference else 'captured',flush=True)

if __name__=='__main__':
    main()

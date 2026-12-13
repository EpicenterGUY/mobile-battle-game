"""Tessen: matched real casts with open/closed stance, counters and mixed damage."""
import argparse
import json
from pathlib import Path
from browser_b313_blades import lens

def inject(key,replacement):
    assert lens.PROBE.count(key)==1,key
    lens.PROBE=lens.PROBE.replace(key,replacement)

inject('for(const x of actors)x.locomotion',"""
 const z=b75bState(a);z.open=cast.includes('O');a.mobCD=0;
 if(cast.includes('M')){
  for(const [hero,dx,team] of [[54,82,b.team],[61,100,b.team],[1,24,a.team]]){
   const extra=make(hero,team,a.x+side*dx);
   place(extra,a.x+side*dx);extra.protect=0;extra.dummy=true;extra.hp=2000;actors.push(extra);
  }
 }
 if(cast==='EA'){place(a,a.x,666);a.vy=-110;}
 for(const x of actors)x.locomotion""")
inject("if(cast==='B'){out.ok=true;}", """if(cast.startsWith('B')){out.ok=true;}
 else if(cast.startsWith('X')){a.mobCD=0;out.ok=!!mobility(a);}""")
inject('out.ok=!!skill(a,k);',"""
 if(cast.includes('2')||cast.includes('1'))a.mutations[k]=Number(cast[1]);
 if(cast.includes('T'))a.transcend=true;
 if(cast.startsWith('E2'))a.mobCD=6;
 if(cast==='EC'){out.pre=!!skill(a,0);for(let j=0;j<65;j++){clearInput();tick(STEP);}
   a.qaCastPoint=p;a.angle=Math.atan2(p.y-a.y+28,p.x-a.x);syncFacing(a);}
 out.ok=!!skill(a,k);""")
inject("if(cast==='B')firing=i<60;", """
 if(cast.startsWith('B'))firing=i===0;
 if(cast.includes('K')&&i===(k===2?42:10))a.knock=.12;
 if(cast.includes('M')&&i===(k===2?67:0)){
   const ally=actors.at(-1);ally.angle=side===1?0:Math.PI;syncFacing(ally);
   ally.qaCastPoint=p;ally.cool=[0,0,0,0,0];ally.actionLock=0;out.join=!!skill(ally,0);
 }""")
inject("if(!ticks.includes(i))continue;", """
 (out.states??=[]).push([a.hp,a.vx,a.vy,b.vx,b.vy,b307FanSpread(b75bState(a)),
   a.b75b?.counter?.at,a.b75b?.fanUlt?.stage,...actors.slice(3).map(e=>[e.hp,e.slow,e.x,e.y])]);
 if(!ticks.includes(i))continue;
 const boxes=[],tags=[],stamp=P.strokeText;
 P.strokeText=function(t,x,y){
  if(this===ctx&&HERO.some(h=>h.name===t))tags.push(t);
  if(this===ctx&&fx.some(f=>f.damageTarget!==undefined&&f.text===t)){
   const w=this.measureText(t).width/2+this.lineWidth/2,h=parseFloat(this.font.match(/[0-9.]+px/)[0])*.5+this.lineWidth/2;
   boxes.push([x-w,y-h,x+w,y+h]);
  }
  return stamp.apply(this,arguments);
 };""")
inject('out.frames.push(frame);', """P.strokeText=stamp;
 frame.count=boxes.length;frame.tags=tags;
 frame.overlaps=boxes.reduce((n,b,j)=>n+boxes.slice(0,j).filter(a=>a[0]<b[2]&&b[0]<a[2]&&a[1]<b[3]&&b[1]<a[3]).length,0);
 const e=fx.find(f=>f.b313Edge);
 frame.tip=e?.b313Edge;frame.pin=e?.b313Pin;
 if(cast.includes('M')&&[0,6,71,76].includes(i)&&view==='ally'&&side===1)frame.canvas=cv.toDataURL().split(',')[1];
 out.frames.push(frame);""")
inject('cx=a.x+side*120,cy=a.y-50','cx=a.x+side*(k===2?0:45),cy=a.y-82')
inject('ww=520,wh=250,ow=364,oh=175','ww=400,wh=430,ow=280,oh=301')

CUT=[0,1,2,3,4,6,9,12,16,21,27,34,42,51]
Q=[0,16,25,26,27,32,46,65,70,71,72,79,91,112,133,150]
COUNTER=[0,8,16,18,19,20,21,25,31,39,50,60]
BASE=[(c,CUT,90) for c in ['S','SO','E','EO','EM']]
BASE += [(c,Q,90) for c in ['Q','QO','QOM']]
BASE += [(c,COUNTER,90) for c in ['E2','E2K']]
BASE += [(c,[0,10,17,18,19,26,36,50],82) for c in ['B','BO','X','XO']]
EXTRA=[('E2F',COUNTER,160),('E2O',CUT,110),('E1',CUT,110),('S1',CUT,95),
       ('S2O',CUT,90),('QT',Q,90),('QTO',Q,90),('QK',Q,90),('BK',[0,9,10,18,26],85),
       ('EA',CUT,55),('EC',CUT,85),('EF',CUT,155)]

def sequence(root,out):
    """Every simulation tick across contact, including the overlapping ally."""
    spans=dict(B=15,BO=15,S=0,SO=0,E=0,EO=0,EM=0,E2=16,Q=68,QOM=68)
    cases=[(63,c,list(range(t,t+9)),82 if c.startswith('B') else 90)
           for c,t in spans.items()]
    run=lens.run(root,360,True,None,cases)
    rows=[]
    for c in spans:
        a=run[63,c,1]
        assert a['ok'] and a.get('join',True)
        assert all(f['overlaps']==0 for f in a['frames'])
        rows.append((c,[(f['label'],lens.load(f['image']).crop((12,42,268,248)))
                        for f in a['frames'][:9]]))
    lens.sheet(out/'sequence.jpg','360 / ally / consecutive ticks at 120 Hz',rows,1)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--root',type=Path,default=lens.ROOT)
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--cache',type=Path,required=True)
    ap.add_argument('--reference',type=Path)
    ap.add_argument('--sequence',action='store_true')
    ap.add_argument('--width',type=int)
    args=ap.parse_args()
    for p in (args.out,args.cache):p.mkdir(exist_ok=True,parents=True)
    if args.sequence:
        sequence(args.root,args.out)
        return
    for w in ([args.width] if args.width else [360,1280,656]):
        cases=[(63,*v) for v in BASE+(EXTRA if w==360 else [])]
        run=lens.run(args.root,w,w!=1280,None,cases)
        report,groups={},dict(blade=[],forms=[],extra=[],crowd=[])
        for (_,c,side),a in run.items():
            name=f'{w}-{c}-{side}'
            assert a["ok"] and a.get("pre",True) and a.get("join",True),name
            (args.cache/(name+'.json')).write_text(json.dumps(a))
            data=[('base',a)]
            if args.reference:
                b=json.loads((args.reference/(name+'.json')).read_text())
                for key in ['track','states','scenes']:
                    assert a[key]==b[key],(name,key)
                assert [f['count'] for f in a['frames']]==[f['count'] for f in b['frames']],name
                if c in ['X','XO','BK','E2K']:
                    assert [f['image'] for f in a['frames']]==[f['image'] for f in b['frames']],name
                data=[('before',b),('after',a)]
            n=len(a['track'])//2
            hits=[j for j,v in enumerate(a['track'][:n]) if v[0]<(a['track'][j-1][0] if j else 2000)]
            expected=([18] if c in ('B','BO') else [19] if c=='E2' else
                      [] if c in ('E2K','E2F','EF','BK','X','XO') else
                      [26] if c=='QK' else [26,67,71] if c=='QOM' else
                      [26,71] if c.startswith('Q') else [0])
            assert hits==expected,(name,hits)
            contact={}
            if args.reference and c in ('B','S','SO','E','EO','E2','EM','EA'):
                j=next(t for c0,t,d in BASE+EXTRA if c0==c).index(hits[0])
                frame=a['frames'][j]
                contact['tip']=frame['tip']
                if c in ('S','SO'):
                    contact['pin']=frame['pin']
                    assert abs(sum((x-y)**2 for x,y in zip(frame['pin'],frame['tip']))-900)<.01
                assert contact['tip'][0]>0,name
            report[name]=dict(contact=contact,ticks=n*2,hits=hits,loss=a['enemy_ally'],refund=a['track'][n-1][15],
                tags=max((f['tags'] for f in a['frames']),key=len),
                labels={label:[sum(f[k] for f in d['frames']) for k in ['count','overlaps']] for label,d in data})
            if side==1:
                print(name,hits,report[name]['labels'],flush=True)
            if side!=(-1 if w==360 else 1):continue
            for label,d in data:
                tag='crowd' if 'M' in c else 'blade' if c in ('S','SO','E','EO','E2') else 'forms' if c in ('Q','QO','B','BO','X','XO') else 'extra'
                if label=='before' and tag=='extra':continue
                frames=d['frames'];j=len(frames)//2 if w==656 else 0
                groups[tag].append((c+' '+label,[(f['label'],lens.load(f['image'])) for f in frames[j:j+len(frames)//2]]))
        for tag,rows in groups.items():
            if rows:lens.sheet(args.out/f'{tag}-{w}.jpg',f'Tessen {w} / 120 Hz / '+tag,rows,.72)
        if w!=1280:
            rows=[(c,[(f['label'],lens.load(f['canvas'])) for f in run[63,c,1]['frames'] if 'canvas' in f]) for c in ('EM','QOM')]
            lens.sheet(args.out/f'canvas-{w}.jpg','Tessen + Tempest',rows,1)
        (args.out/f'{w}.json').write_text(json.dumps(report,indent=1)+'\n')

        if args.reference:
            assert not any(d["labels"]["after"][1] for d in report.values())

if __name__=='__main__':
    main()

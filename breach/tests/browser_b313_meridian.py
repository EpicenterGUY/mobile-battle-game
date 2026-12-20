"""Meridian: compare live 120 Hz combat and Chromium frames on stacked decks."""
import argparse
import json
from pathlib import Path
from browser_b313_blades import lens

def inject(key, replacement):
    assert lens.PROBE.count(key)==1,key
    lens.PROBE=lens.PROBE.replace(key,replacement)

inject('for(const x of actors)x.locomotion',"""
 const add=(h,x,y,team=b.team)=>{
  const e=make(h,team,x);place(e,x,y);e.ground=true;e.dummy=true;e.hp=2000;e.protect=0;actors.push(e);
 };
 a.mobCD=0;
 if(cast==='BH'){platforms.push({x:a.x-32,y:585,w:64});place(a,a.x,585);a.ground=true;}
 if(k===0||k===2||cast==='EA'){
  for(const y of [585,420,255])platforms.push({x:b.x-400,y,w:800});
  if(cast==='SD'||cast==='QE'){place(a,a.x,585);a.ground=true;}
  if(cast==='EA'){place(b,b.x,585);b.ground=true;}
  if(k===2)for(const y of [585,420,255])add(54,b.x+side*20,y);
 }
 if(cast==='EW')walls.push({x:b.x-35*side-5,y:665,w:10,h:85,hp:500,max:500});
 if(cast.endsWith('M')){
  add(61,b.x+side*32,750);add(54,b.x-side*34,750);add(1,b.x-side*96,750,a.team);
 }
 for(const x of actors)x.locomotion""")
inject("cx=a.x+side*120,cy=a.y-50", """cx=k===0||cast==='X'?a.x+side*44:k>0?b.x:a.x+side*125,
 cy=k===2?520:k===0?605:b.y-80;
 if(cast==='SU'||cast==='S1')p.y-=250;
 if(cast==='EW')p.x-=side*70;
 if(cast==='QE')p.y-=165""")
inject('ww=520,wh=250,ow=364,oh=175','ww=k===2?442:416,wh=k===2?748:408,ow=Math.round(ww*.7),oh=Math.round(wh*.7)')
inject("if(cast==='B'){out.ok=true;}", """if(cast.startsWith('B')){out.ok=true;}
 else if(cast==='X'){out.ok=!!mobility(a);}""")
inject('out.ok=!!skill(a,k);',"""
 if(+cast[1])a.mutations[k]=+cast[1];
 if(cast==='QT')a.transcend=true;
 if(cast==='EQ'){out.pre=!!skill(a,0);for(let j=0;j<60;j++){clearInput();tick(STEP);}a.qaCastPoint=p;}
 out.ok=!!skill(a,k);
 out.sites=heroFields.filter(f=>f.type==='b291Deck').map(f=>[f.x,f.y,f.r,f.next]);""")
inject("if(cast==='B')firing=i<60;", """
 if(cast.startsWith('B'))firing=i===0;
 if(cast==='QD'&&i===55)a.hp=0;
 if(cast.endsWith('K')&&i===10)a.knock=.2;
 if(cast.endsWith('M')&&i===(k===1?31:43)){
  const d=actors.at(-1);d.angle=a.angle;syncFacing(d);d.qaCastPoint=p;
  d.actionLock=0;d.cool=[0,0,0,0,0];out.join=!!skill(d,0);
 }""")
inject("if(!ticks.includes(i))continue;", """
 const shotsHere=shots.filter(s=>s.a===a).map(s=>[s.x,s.y]);
 (out.states??=[]).push([a.hp,a.vx,a.vy,a.ground,b.vx,b.vy,shotsHere,
   ...actors.slice(3).map(e=>[e.hp,e.slow,e.x,e.y])]);
 if(!ticks.includes(i))continue;
 const boxes=[],stamp=P.strokeText;
 P.strokeText=function(t,x,y){
  if(this===ctx&&fx.some(f=>f.damageTarget!==undefined&&f.text===t)){
   const w=this.measureText(t).width/2+this.lineWidth/2,h=parseFloat(this.font.match(/[0-9.]+px/)[0])*.5+this.lineWidth/2;
   boxes.push([x-w,y-h,x+w,y+h]);
  }
  return stamp.apply(this,arguments);
 };""")
inject('out.frames.push(frame);',"""P.strokeText=stamp;
 frame.count=boxes.length;
 frame.overlaps=boxes.reduce((n,b,j)=>n+boxes.slice(0,j).filter(a=>a[0]<b[2]&&b[0]<a[2]&&a[1]<b[3]&&b[1]<a[3]).length,0);
 if(cast.endsWith('M')&&[34,46,70,94].includes(i)&&side===1&&view==='ally')frame.canvas=cv.toDataURL().split(',')[1];
 out.frames.push(frame);""")

S=[0,2,4,7,11,15,19,24,30,36,44,80]
E=[0,10,21,29,31,32,33,34,35,36,40,46,53,64,85]
Q=[0,22,40,44,45,46,49,60,68,69,70,74,88,92,93,94,98,110,126,146]
BASE={'B':list(range(1,19))+[24,32], 'SU':S,'SD':S,'S':S,'E':E,'Q':Q,'QM':Q,'EM':E,'X':S}
MORE={'BH':BASE['B'],'S1':S,'S2':S,'SK':S,'E1':E,'E2':E,'EW':E,'EA':E,'EK':E,'QK':Q,'QE':Q,'QD':Q,'EQ':E,'QT':sorted(Q+[115,116,117,118,132,165])}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--root',type=Path,default=lens.ROOT)
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--reference',type=Path)
    ap.add_argument('--case')
    ap.add_argument('--width',type=int)
    args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    for w in ([args.width] if args.width else [360,656,1280]):
        cases=[(30,c,t,235 if c.startswith('B') else 175) for c,t in (BASE|(MORE if w==360 else {})).items() if not args.case or args.case==c]
        rows={}; report={}
        run=lens.run(args.root,w,w!=1280,None,cases)
        for (_,c,side),a in run.items():
            name=f'{w}-{c}-{side}'
            (args.out/(name+'.json')).write_text(json.dumps(a))
            n=len(a['track'])//2
            hits=[i for i,v in enumerate(a['track'][:n]) if v[0]<(a['track'][i-1][0] if i else 2000)]
            # Distinct anchors survive longer than the interval between hits.
            seen=set()
            impacts=[]
            for i,v in enumerate(a['track'][:n]):
                for cue in v:
                    if isinstance(cue,list) and cue[0]=='b291DeckImpact' and cue[2] not in seen:
                        impacts.append(i)
                        seen.add(cue[2])
            if side==1:print(name,a['ok'],hits,impacts,a.get('join'),a['track'][n-1][4],flush=True)
            assert a['ok'] and a.get('join',True) and a.get('pre',True),name
            if not args.reference:continue
            if c.startswith('Q'):
                assert impacts==([45] if c=='QD' else [45,69,93,117] if c=='QT' else [45,69,93]),name
            if c.startswith('E'):
                assert impacts==[33] and (not hits)==(c in ('EA','EW')),name
            contact=None
            if c.startswith('B'):
                assert len(hits)==1,name
                frame=a['track'][hits[0]]
                contact=next(x[1:3] for x in frame if isinstance(x,list) and x[0]=='b251MeridianHit')
                assert abs(contact[0]-frame[1])<=15 and 0<frame[2]-contact[1]<60,name
            b=json.loads((args.reference/(name+'.json')).read_text())
            for key in ['track','states','scenes','sites','ok','join']:
                assert a.get(key)==b.get(key),(name,key)
            assert [f['count'] for f in a['frames']]==[f['count'] for f in b['frames']],name
            if c=='X':assert [f['image'] for f in a['frames']]==[f['image'] for f in b['frames']],name
            report[name]=dict(ok=a['ok'],contact=contact,ticks=2*n,hits=hits,sites=a.get('sites'),impacts=impacts,
                frames=len(a['frames']),loss=a['enemy_ally'],labels=[[sum(f[k] for f in v['frames']) for k in ('count','overlaps')] for v in (b,a)])
            if side==1 and c.endswith('M') and w!=1280:
                lens.sheet(args.out/f'{c}-{w}.jpg','Mixed / '+c,[(tag,[(f['label'],lens.load(f['canvas'])) for f in v['frames'] if 'canvas' in f]) for tag,v in [('before',b),('after',a)]],1)
            if side!=(-1 if w==656 else 1):continue
            group=c[0] if c in BASE else 'more-'+c[0]
            for tag,v in [('before',b),('after',a)]:
                if tag=='before' and (c in MORE or c=='X'):continue
                frames=v['frames'];m=len(frames)//2;j=m if w==656 else 0
                rows.setdefault(group,[]).append((c+' '+tag,[(f['label'],lens.load(f['image'])) for f in frames[j:j+m]]))
        if args.reference:
            (args.out/f'report-{w}.json').write_text(json.dumps(report,indent=1)+'\n')
            for key,data in rows.items():lens.sheet(args.out/f'{key}-{w}.jpg',key+' / '+str(w)+' / 120 Hz',data,.75)
            if w==360 and not args.case:
                windows=[]
                for c,start in [('B',8),('BH',12),('E',31),('Q',44),('Q',68),('QT',116)]:
                    ticks=next(t for _,key,t,_ in cases if key==c)
                    j=ticks.index(start)
                    length=5 if c[0]!='Q' else 3
                    frames=run[30,c,1]['frames'][j:j+length]
                    windows.append((c,[(f['label'],lens.load(f['image'])) for f in frames]))
                lens.sheet(args.out/'contact.jpg','120 Hz / consecutive ticks',windows,1)
            assert all(d['labels'][1][1]==0 for d in report.values()),w

if __name__=='__main__':
    main()

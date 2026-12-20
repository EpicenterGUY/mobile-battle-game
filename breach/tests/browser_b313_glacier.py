"""Glacier: matched ice impacts, slow, pressure, disarm and shrinking zones at 120 Hz."""
import argparse
import json
from pathlib import Path
from browser_b313_blades import lens

def inject(key, replacement):
    assert lens.PROBE.count(key)==1,key
    lens.PROBE=lens.PROBE.replace(key,replacement)

inject('for(const x of actors)x.locomotion',"""
 const add=(h,offset,team=b.team)=>{
  const e=make(h,team,b.x+side*offset);place(e,b.x+side*offset);
  e.dummy=true;e.hp=2000;e.protect=0;actors.push(e);
 };
 a.mobCD=0;
 if(cast.endsWith('M')){
  add(61,37);add(54,-37);add(1,-96,a.team);
 }
 if(cast==='S2')add(61,69);
 if(cast==='QR'){for(const x of [88,124,168,183])add(61,x);}
 if(cast==='EW')walls.push({x:b.x-35*side-5,y:665,w:10,h:85,hp:500,max:500});
 if(cast==='BA'){place(a,a.x,647);a.vy=-150;}
 for(const x of actors)x.locomotion""")
inject("cx=a.x+side*120,cy=a.y-50", """cx=k<=0?a.x+side*105:b.x,cy=b.y-56;
 if(cast==='EW')p.x-=side*70""")
inject('ww=520,wh=250,ow=364,oh=175','ww=490,wh=472,ow=343,oh=330')
inject("if(cast==='B'){out.ok=true;}", """
 if(cast.includes('C')){b.slow=1.2;a.tenthCharge=2;a.tenthUntil=elapsed+7;}
 if(cast==='EB'){
  for(let t=0;t<172;t++){clearInput();aimAt(a,p);firing=t<110;tick(STEP);firing=false;}
  out.chain=[b.hp,tenthCharge(a),b.slow];
 }
 if(cast.startsWith('B')){out.ok=true;}
 else if(cast==='X'){out.ok=!!mobility(a);}""")
inject('out.ok=!!skill(a,k);',"""
 if(+cast[1])a.mutations[k]=+cast[1];
 if(cast==='QT')a.transcend=true;
 if(k===2&&!cast.includes('C'))a.tenthCharge=0;
 out.ok=!!skill(a,k);
 out.sites=heroFields.filter(f=>f.type==='b66h2Ice').map(f=>[f.x,f.y,f.r,f.next,f.n]);""")
inject("if(cast==='B')firing=i<60;", """
 if(cast.startsWith('B'))firing=i===0;
 if(cast==='QD'&&i===56)a.hp=0;
 if(cast.endsWith('K')&&i===6)a.knock=.2;
 if(cast.endsWith('M')&&i===(k===2?87:0)){
  const d=actors.at(-1);d.angle=a.angle;syncFacing(d);d.qaCastPoint=p;
  d.actionLock=0;d.cool=[0,0,0,0,0];out.join=!!skill(d,0);
 }""")
inject("if(!ticks.includes(i))continue;", """
 const shotsHere=shots.filter(s=>s.a===a).map(s=>[s.x,s.y,s.pierce,s.blastR]);
 (out.states??=[]).push([a.hp,tenthCharge(a),b.slow,b66s2Left(b,'disarm'),shotsHere,
   ...actors.slice(3).map(e=>[e.hp,e.slow,e.x,e.y,b66s2Left(e,'disarm')])]);
 if(!ticks.includes(i))continue;
 const boxes=[],stamp=P.strokeText,warnings=[],drawIce=drawB285Effect;
 drawB285Effect=function(ctx,f,...args){
  if(f.style==='b258Warning')warnings.push([f.r,f.art.stage,f.art.nextRadius??null,!!f.art.sameRadius]);
  return drawIce(ctx,f,...args);
 };
 P.strokeText=function(t,x,y){
  if(this===ctx&&fx.some(f=>f.damageTarget!==undefined&&f.text===t)){
   const w=this.measureText(t).width/2+this.lineWidth/2,h=parseFloat(this.font.match(/[0-9.]+px/)[0])*.5+this.lineWidth/2;
   boxes.push([x-w,y-h,x+w,y+h]);
  }
  return stamp.apply(this,arguments);
 };""")
inject('out.frames.push(frame);',"""P.strokeText=stamp;
 drawB285Effect=drawIce;
 frame.warnings=warnings;
 frame.count=boxes.length;
 frame.cuffs=fx.filter(f=>f.style==='b258Ult'&&f.art?.locks?.length).length;
 frame.overlaps=boxes.reduce((n,b,j)=>n+boxes.slice(0,j).filter(a=>a[0]<b[2]&&b[0]<a[2]&&a[1]<b[3]&&b[1]<a[3]).length,0);
 if(cast.endsWith('M')&&[0,8,30,90,150].includes(i)&&side===1&&view==='ally')frame.canvas=cv.toDataURL().split(',')[1];
 out.frames.push(frame);""")

# 04U-V: object-identity log of every Glacier Q cue and third-hit sliver: one record per
# created object, [view, first tick, style, x, y, r, life, max, stage, count, removal tick].
# Read-only; repeats at the same position and radius stay separate.
inject("(out.track??=[]).push([b.hp,", """{
 const live=i===0?(window.__qaLive=new Map()):window.__qaLive;
 for(const f of fx)if(!live.has(f)&&((f.style==='b258Ult'&&f.owner===a.id)||f.b319Fracture)){
  const rec=[view,i,f.style||'b319Fracture',f.x,f.y,f.r,f.life,f.max,f.art?.stage??null,f.art?.count??null,null];
  live.set(f,rec);(out.spawns??=[]).push(rec);
 }
 for(const [f,rec] of live)if(!fx.includes(f)){rec[10]=i;live.delete(f);}
}
 (out.track??=[]).push([b.hp,""")

B=list(range(0,24))+[28,35,46]
S=[0,5,10,12,13,14,15,16,17,18,19,20,21,23,26,30,36,41,48,58,70]
E=[0,1,2,3,4,5,7,10,14,18,23,29,35,41,50]
Q=[0,12,24,28,29,30,31,36,45,60,77,88,89,90,91,96,106,123,143,148,149,150,151,156,167,180,199]
BASE={'B':B,'S':S,'E':E,'Q':Q,'X':E,'EM':E,'QM':Q}
MORE={'BC':B,'BA':B,'S1':S,'S2':S,'SK':S,'E1':E,'E2':E,'EC':E,'EB':E,'EW':E,
      'QC':Q,'QK':Q,'QD':Q,'QR':Q,'QT':Q+[202,203,204,205,206,212,225,240,255]}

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
        cases=[(37,c,t,78 if c=='X' else 215) for c,t in (BASE|(MORE if w==360 else {})).items() if not args.case or args.case==c]
        rows={}; report={}
        run=lens.run(args.root,w,w!=1280,None,cases)
        for (_,c,side),a in run.items():
            name=f'{w}-{c}-{side}'
            (args.out/(name+'.json')).write_text(json.dumps(a))
            n=len(a['track'])//2
            hits=[i for i,v in enumerate(a['track'][:n]) if v[0]<(a['track'][i-1][0] if i else (a.get('chain') or [2000])[0])]
            states=a['states'][:n]
            locks=[i for i,v in enumerate(states) if v[3]>0 and (not i or not states[i-1][3])]
            cues={}
            for i,v in enumerate(a['track'][:n]):
                for x in v:
                    if isinstance(x,list) and x[0]:
                        cues.setdefault(x[0],[i,x[1],x[2],x[4],x[5]])
            if side==1:print(name,a['ok'],hits,locks,a.get('chain'),a['scenes'][min(6,len(a['scenes'])-1)][2][:12],flush=True)
            assert a['ok'] and a.get('join',True),name
            if not args.reference:continue
            b=json.loads((args.reference/(name+'.json')).read_text())
            for key in ['track','states','scenes','sites','ok','join','chain']:
                assert a.get(key)==b.get(key),(name,key)
            assert [f['count'] for f in a['frames']]==[f['count'] for f in b['frames']],name
            assert not any(f['overlaps'] for f in a['frames']),name
            if c[0] in 'BS':
                t,x,y,r,_=cues['b258Hit']
                assert hits==[t] and abs(x-a['track'][t][1])<=17,(name,hits,x)
                assert r==({'S':85,'SK':85,'S1':115}.get(c,18)),name
                if c=='S2':assert states[30][5][0]<2000 and states[30][5][1]>0,name
                if c=='BC':assert states[-1][1]==3,name
            elif c[0]=='Q':
                assert hits==([30] if c=='QD' else [30,87,90,150] if c=='QM'
                              else [30,90,150,204] if c=='QT' else [30,90,150]),name
                assert locks==([] if c=='QD' else [30] if c=='QC' else [90]),(name,locks)
                assert [v[2] for v in a['sites']]==[160,115,75]+([75] if c=='QT' else []),name
                onsets=[t for t,f in zip((BASE|MORE)[c],a['frames']) if t in hits and f['cuffs']]
                assert onsets==locks,(name,onsets)
                if c=='QT':
                    assert [f['warnings'] for t,f in zip(MORE[c],a['frames']) if t in [24,77,143,199,225]]==[
                        [[160,1,115,False]],[[115,2,75,False]],[[75,3,75,True]],[[75,4,None,False]],[]],name
                if c=='QR':
                    # Body contact includes half-width. The outermost actor stays clear.
                    assert [sum(v[j][0]<(states[i-1][j][0] if i else 2000)
                                for i,v in enumerate(states)) for j in range(5,9)]==[2,2,1,0]
            else:
                assert hits==([] if c=='EW' else [0]),name
                assert ('b258Break' in cues)==(c in ('EC','EB')),name
                if c=='EB':assert a['chain'][1]==1 and states[0][1]==0
            report[name]=dict(ticks=2*n,hits=hits,disarm=locks,warnings=[f['warnings'] for t,f in zip(Q,a['frames']) if t in [24,77,143,199]] if c=='QT' else None,sites=a.get('sites'),chain=a.get('chain'),
                slow=max(v[2] for v in states),charge=max(v[1] for v in states),cues=cues,
                frames=len(a['frames']),loss=a['enemy_ally'],labels=[[sum(f[k] for f in v['frames']) for k in ('count','overlaps')] for v in (b,a)])
            if side==1 and c.endswith('M') and w!=1280:
                lens.sheet(args.out/f'{c}-{w}.jpg','Mixed / '+c,[(tag,[(f['label'],lens.load(f['canvas'])) for f in v['frames'] if 'canvas' in f]) for tag,v in [('before',b),('after',a)]],1)
            if side!=(-1 if w==656 else 1):continue
            group=c[0] if c in BASE else 'more-'+c[0]
            for tag,v in [('before',b),('after',a)]:
                if tag=='before' and c in MORE:continue
                frames=v['frames'];m=len(frames)//2;j=m if w==656 else 0
                rows.setdefault(group,[]).append((c+' '+tag,[(f['label'],lens.load(f['image'])) for f in frames[j:j+m]]))
        if args.reference:
            (args.out/f'report-{w}.json').write_text(json.dumps(report,indent=1)+'\n')
            if not args.case:
                windows=[]
                for c,start,n in [('B',17,5),('S',15,6),('E',0,6),('Q',28,4),('Q',88,4),('Q',148,4)]:
                    j=BASE[c].index(start)
                    group=run[37,c,1]['frames'][j:j+n]
                    windows.append((c,[(f['label'],lens.load(f['image'])) for f in group]))
                lens.sheet(args.out/f'contact-{w}.jpg','Glacier / consecutive ticks / 120 Hz',windows,1)
            for key,data in rows.items():lens.sheet(args.out/f'{key}-{w}.jpg',key+' / '+str(w)+' / 120 Hz',data,.75)

if __name__=='__main__':
    main()

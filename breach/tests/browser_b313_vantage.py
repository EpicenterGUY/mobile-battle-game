"""Paired 120 Hz Vantage renders. Record real final rig, shot and contact coordinates."""
import argparse,json,math
from pathlib import Path
from browser_b313_blades import lens

lens.PROBE="""({prepare,cast,side,low,ticks,dist})=>{
 const setup=eval(prepare),k='SEQ'.indexOf(cast[0]),out={track:[],frames:[],poses:[],hits:[],contacts:[],impacts:[]};
 elapsed=35;clearInput();setup({id:'vantage',side,dist,transcend:cast==='QT'});
 platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
 const [a,b,c]=actors;
 const place=(e,x,y=750)=>Object.assign(e,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0,protect:0});
 const steep=cast==='BU'||cast==='BD',up=cast==='BU',mixed=cast==='QM',wall=cast.endsWith('W');
 const view=side<0?b:a;
 place(a,W*.45,cast==='BD'?397:750);
 place(b,a.x+side*dist,up?397:750);b.hp=2000;b.dummy=true;
 place(c,a.x-side*200);c.dummy=true;
 if(mixed||cast==='SP'){
  const e=make(61,b.team,b.x+side*67);place(e,b.x+side*67);e.dummy=true;e.hp=2000;actors.push(e);
  if(mixed){const d=make(1,a.team,b.x-side*82);place(d,b.x-side*82);d.dummy=true;actors.push(d);}
 }
 if(wall)walls.push({id:401,hp:1000,max:1000,x:a.x+side*265-8,y:620,w:16,h:130});
 for(const e of actors)e.locomotion=makeLocomotion(e);
 Object.assign(a,{level:5,ultLock:0,arrivalAt:-100,mutations:[0,0],cool:[0,0,0,0,0],ult:100,mobCD:0,transcend:cast==='QT'});
 if(+cast[1])a.mutations[k]=+cast[1];
 const p={x:b.x,y:b.y-(cast.endsWith('H')?44:23)};
 function aim(){clearInput();mouse.active=true;mouse.x=(p.x-camX)*scale;mouse.y=(p.y-camY)*scale;}
 for(let i=0;i<6;i++){aim();tick(STEP);}
 function target(){a.angle=Math.atan2(p.y-a.y+36,p.x-a.x);syncFacing(a);a.qaCastPoint=p;}
 target();
 if(['ES','S1','S2','EQ','ER','EB'].includes(cast)){
  if(cast==='ES'||cast==='EQ'||cast==='EB'||cast==='ER')a.mutations[1]=0;
  out.first=!!skill(a,1);
  for(let i=0;i<65;i++){aim();tick(STEP);a.qaCastPoint=null;}
  out.mark=vantageMarked(a,b);target();
 }
 a.focus=['B','BH','BU','BD','BW','S'].includes(cast)?0:1;
 if(cast==='E2'||cast[0]==='X'){a.focus=0;a.ammo=1;}
 const P=CanvasRenderingContext2D.prototype,stroke=P.strokeText,flash=b437qaFlash,contact=b88ShotContact,damage=hit;
 let t=0,pose,boxes=[];
 b437qaFlash=function(e,r,ink,x,y){
  if(e===a){const v=r.point(r.def.tip);pose=[x+v.x,y+v.y,r.angle,r.rear.x,r.rear.y,r.front.x,r.front.y];}
  return flash.apply(this,arguments);
 };
 b88ShotContact=function(s){if(s.a===a)out.contacts.push([t,s.x,s.y]);return contact.apply(this,arguments);};
 hit=function(src,d,n,x,y,source){const hp=d.hp;const res=damage.apply(this,arguments);
  if(src===a&&hp>d.hp)out.hits.push([t,hp-d.hp,!!source?.b120Head,actors.indexOf(d)]);
  return res;};
 P.strokeText=function(v,x,y){
  if(this===ctx&&fx.some(f=>f.damageTarget!==undefined&&f.text===v)){
   const w=this.measureText(v).width/2+this.lineWidth/2,h=parseFloat(this.font.match(/[0-9.]+px/)[0])*.5+this.lineWidth/2;
   boxes.push([x-w,y-h,x+w,y+h]);
  }return stroke.apply(this,arguments);
 };
 const tile=document.createElement('canvas'),tc=tile.getContext('2d'),mx=cast==='QT'||cast.endsWith('L')?b.x:steep?a.x:(a.x+b.x)/2,my=steep?534:691;
 function grab(x,y,w,h,f=1){
  const z=cv.width/vw*scale;
  tile.width=Math.round(w*f);tile.height=Math.round(h*f);
  tc.drawImage(cv,(x-camX-w/2)*z,(y-camY-h/2)*z,w*z,h*z,0,0,tile.width,tile.height);
  return tile.toDataURL('image/jpeg',.92).split(',')[1];
 }
 try{
  const basic=cast.startsWith('B')||cast==='EB';
  out.ok=basic||!!(cast==='Z'?skill(a,4):cast[0]==='X'?mobility(a,cast==='XR'?-side:0):skill(a,cast==='ES'?0:cast==='EQ'?2:k));
  for(t=0;t<=ticks.at(-1);t++){
   aim();firing=basic&&t===0;
   if(cast==='QK'&&t===6)hit(b,a,15,-side*100,-50);
   if(mixed&&t===14){const d=actors.at(-1);d.angle=a.angle;syncFacing(d);d.qaCastPoint=p;out.join=!!skill(d,0);}
   tick(STEP);firing=false;a.qaCastPoint=null;
   const s=a.b122cVisualShot;
   if(t===0&&s&&elapsed-s.at<.02)out.launch=[s.x,s.y,s.angle,s.blocked];
   out.track.push([a.x,a.y,a.hp,a.ammo,a.focus,a.dash,a.castTime,a.reload,a.ult,a.mobCD,...a.cool,b.hp,b.slow,vantageMarked(a,b),
    walls[0]?.hp,actors[3]?.hp,shots.filter(v=>v.a===a).map(v=>[v.x,v.y,v.vx,v.vy,v.n,v.life,v.pierce]),heroFields.map(f=>[f.type,f.x,f.y,f.r,f.next])]);
   for(const f of fx)if(f.owner===a.id&&f.style==='b201VantageImpact'&&!out.impacts.some(i=>i[1]===f.x&&i[2]===f.y)){
    out.impacts.push([t,f.x,f.y,!!f.art.head,!!f.art.cover]);
   }
   if(vantageMarked(a,b))out.duration=b.b199VantageMarks[a.id].total;
   if(!ticks.includes(t))continue;
   const keep=me,run=running;me=view;running=false;boxes=[];pose=null;
   // Portrait screens have less than 620 world units of horizontal space.
   // Follow the shot from the launch side to the target, never crop both off.
   const pan=dist===620&&vw/scale<dist+150?side*128*(2*Math.min(1,t/23)-1):0;
   camX=mx+pan-vw*.5/scale;camY=my-vh*.52/scale;shake=0;
   try{render(1,STEP);}finally{running=run;me=keep;}
   out.poses.push([t,pose]);
   const overlap=boxes.reduce((n,b,j)=>n+boxes.slice(0,j).filter(a=>a[0]<b[2]&&b[0]<a[2]&&a[1]<b[3]&&b[1]<a[3]).length,0);
   const frame={t,count:boxes.length,overlap,image:grab(mx+pan,my-(steep?0:25),steep?255:Math.min(dist+224,vw/scale*.99),steep?494:247,.94)};
   if(mixed&&[12,15,19,22,26].includes(t))frame.full=cv.toDataURL('image/jpeg',.91).split(',')[1];
   out.frames.push(frame);
  }
 }finally{hit=damage;b437qaFlash=flash;b88ShotContact=contact;P.strokeText=stroke;}
 return out;
}"""
BASE='B BF S E Q QM'.split()
MORE='BH BU BD BW SW QW ES EB EQ S1 S2 SP E1 E2 ER QT QK X XR Z BL QL EW'.split()
def times(c):
    if c in ('X','XR','ER','E2','Z'):return [0,2,6,10,17,25,34,42]
    return list(range(44))+[46]+([47,48,49] if c=='BL' else [])+[50,58,65,66,67,73,81,100]
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--root',type=Path,default=lens.ROOT)
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--reference',type=Path)
    ap.add_argument('--width',type=int)
    ap.add_argument('--case')
    args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    for w in ([args.width] if args.width else [360,1280,656]):
        cases=[(12,c,times(c),52 if c in ('BU','BD') else 920 if c.endswith('L') else 685 if c=='QT' else 348 if c=='QM' else 414 if w==360 else 620) for c in (args.case.split(',') if args.case else BASE+(MORE if w==360 else []))]
        data=lens.run(args.root,w,w!=1280,None,cases)
        for (_,c,d),v in data.items():
            name=f'{w}-{c}-{d}'
            (args.out/(name+'.json')).write_text(json.dumps(v))
            if d==1:print(name,v['ok'],v['hits'],flush=True)
        if args.reference:
            compare(args.out,args.reference,w,cases)
            if not args.case:sheets(args.out,args.reference,w)

def compare(out,reference,w,cases):
    report={}
    def read(folder,c,d):
        return json.loads((folder/f'{w}-{c}-{d}.json').read_text())
    def labels(v):
        return [sum(f[k] for f in v['frames']) for k in ('count','overlap')]
    for _,c,_,_ in cases:
        for d in (1,-1):
            old=read(reference,c,d)
            a=read(out,c,d)
            name=f'{c}/{d}'
            assert a['ok'] and a.get('first',True) and a.get('join',True),name
            for key in ('track','hits','contacts','launch','ok','join','first','mark'):
                assert old.get(key)==a.get(key),(name,key)
            assert [f['count'] for f in a['frames']]==[f['count'] for f in old['frames']],name
            assert not labels(a)[1],name
            assert [v[:3] for v in a['impacts']]==a['contacts'],name
            assert [v[0] for v in a['impacts'] if v[3]]==[v[0] for v in a['hits'] if v[2]],name
            hits=[h[0] for h in a['hits']]
            if c.endswith('W'):
                assert not hits and a['impacts'][0][4] and abs(a['contacts'][0][1]-2430-d*257)<.001,name
            elif c in ('Z','X','XR','ER','E2'):
                assert not hits and not a.get('launch'),name
                if c in ('Z','XR','ER'):assert a['track'][0][5]>0,name
                if c=='E2':assert a['track'][0][3]==3 and a['track'][0][4]>.64,name
            else:
                # A penetrating shot can end on the platform after the last victim.
                assert all(abs(v[2]-750)<.001 for v in a['impacts'] if v[4]),name
                assert hits and (hits[:-1] if c=='QT' else hits)==[v[0] for v in a['impacts'] if not v[4]],name
            if c=='BH':assert a['hits'][0][2],name
            if c in ('E','E1'):assert a['duration']==(6 if c=='E1' else 4),name
            if c in ('ES','EQ','S1','S2','EB','ER'):
                assert a['mark'] and a['track'][-1][17]==(c in ('EB','ER')),name
            if c in ('SP','QM'):assert [v[3] for v in a['hits']]==[1,3],name
            if c=='QT':assert hits==[28,65] and a['track'][0][-1][0][3]==100,name
            delta=None
            if a.get('launch') and a['poses'][0][1]:
                x,y,an,blocked=a['launch']
                p=a['poses'][0][1]
                delta=[math.dist((x,y),p[:2]),abs(math.remainder(an-p[2],math.tau))]
                assert not blocked and max(delta)<.001,(name,delta)
            def jump(row):
                pts=[p[:2] for t,p in row['poses'] if t<=11 and p]
                return round(max((math.dist(p,q) for p,q in zip(pts,pts[1:])),default=0),3)
            report[name]=dict(ticks=len(a['track']),frames=len(a['frames']),hits=a['hits'],launch=a.get('launch'),
              impact=a['impacts'],delta=delta,labels=[labels(old),labels(a)],maxStep0to11=[jump(old),jump(a)],
              focus=a['track'][0][4],markSeconds=a.get('duration'),markAtEnd=a['track'][-1][17])
    (out/f'report-{w}.json').write_text(json.dumps(report,indent=1)+'\n')

def sheets(out,reference,w):
    def series(c,ts,source=out,d=1,full=False):
        a=json.loads((source/f'{w}-{c}-{d}.json').read_text())
        frames={f['t']:f for f in a['frames']}
        return [(f't{t}',lens.load(frames[t]['full' if full else 'image'])) for t in ts]
    rows=[]
    for c in ('B','BF','S','E','Q'):
        hit={'B':19,'BF':19,'S':17,'E':24,'Q':15}[c] if w==360 else {'B':30,'BF':30,'S':28,'E':39,'Q':25}[c]
        for tag,folder in [('BEFORE',reference),('AFTER',out)]:
            rows.append((tag+' '+c,series(c,[1,10,hit,hit+3],folder,-1 if w==656 else 1)))
    lens.sheet(out/f'compare-{w}.jpg',f'Vantage / {w} / 120 Hz',rows,.87 if w==360 else .74)
    if w!=360:return
    for name,spec in {
      'contact': [('B',18),('BH',18),('E',23),('ES',16),('S2',18),('Q',14),('QM',15)],
      'recovery':[('S1',6),('E1',6),('Q',6)],
      'variants':[('SP',[0,17,21,34]),('E2',[0,2,6,17]),('ER',[0,2,6,17]),('X',[0,2,6,17]),('XR',[0,2,6,17]),('Z',[0,2,6,17]),('QK',[5,6,7,15])],
      'cover':[('BW',9),('SW',9),('EW',13),('QW',8)],
      'range':[('BL',[47,48,49,58]),('QL',[38,39,40,46]),('QT',[28,42,58,65]),('QT',[66,67,73,100])],
      'steep':[('BU',11),('BD',13)]}.items():
        rows=[]
        for c,t in spec:
            ticks=list(range(t,t+4)) if isinstance(t,int) else t
            for tag,folder in ([('BEFORE',reference),('AFTER',out)] if name=='recovery' else [('AFTER',out)]):
                for d in ([1,-1] if name=='steep' else [1]):
                    rows.append((tag+' '+c+(' left' if d<0 else ''),series(c,ticks,folder,d)))
        lens.sheet(out/(name+'.jpg'),'Vantage / 360 / '+name,rows,1)
    lens.sheet(out/'mixed.jpg','Vantage Q + Tempest S / 360',[(tag,series('QM',[12,15,19,22,26],src,1,True)) for tag,src in [('BEFORE',reference),('AFTER',out)]],1)

if __name__=='__main__':main()

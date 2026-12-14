"""Paired 120 Hz Caliber renders. Record real final rig, shot and contact coordinates."""
import argparse,json,math
from pathlib import Path
from browser_b313_blades import lens

lens.PROBE="""({prepare,cast,side,low,ticks,dist})=>{
 const setup=eval(prepare),k='SEQ'.indexOf(cast[0]),out={track:[],frames:[],poses:[],hits:[],contacts:[],impacts:[]};
 elapsed=35;clearInput();setup({id:'caliber',charge:2,side,dist,transcend:cast.endsWith('T')});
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
 Object.assign(a,{level:5,ultLock:0,arrivalAt:-100,mutations:[0,0],cool:[0,0,0,0,0],ult:100,mobCD:0,transcend:cast.endsWith('T')});
 if(+cast[1])a.mutations[k]=+cast[1];
 const p={x:b.x,y:b.y-(cast.endsWith('H')?44:23)};
 function aim(){clearInput();mouse.active=true;mouse.x=(p.x-camX)*scale;mouse.y=(p.y-camY)*scale;}
 for(let i=0;i<6;i++){aim();tick(STEP);}
 function target(){a.angle=Math.atan2(p.y-a.y+36,p.x-a.x);syncFacing(a);a.qaCastPoint=p;}
 target();
 a.ammo=4;
 if(cast.startsWith('QC')){
  out.first=!!skill(a,0);
  for(let i=0;i<70;i++){aim();tick(STEP);}
  out.lock=!!skill(a,0);
  for(let i=0;i<49;i++){aim();tick(STEP);}
  target();
 }
 if(cast==='B'||cast==='EF')a.tenthCharge=0;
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
 const tile=document.createElement('canvas'),tc=tile.getContext('2d'),mx=cast.endsWith('L')?b.x:steep?a.x:(a.x+b.x)/2,my=steep?534:691;
 function grab(x,y,w,h,f=1){
  const z=cv.width/vw*scale;
  tile.width=Math.round(w*f);tile.height=Math.round(h*f);
  tc.drawImage(cv,(x-camX-w/2)*z,(y-camY-h/2)*z,w*z,h*z,0,0,tile.width,tile.height);
  return tile.toDataURL('image/jpeg',.92).split(',')[1];
 }
 try{
  const basic=cast.startsWith('B');
  out.ok=basic||!!(cast==='Z'?skill(a,4):cast[0]==='X'?mobility(a,cast==='XR'?-side:0):skill(a,k));
  for(t=0;t<=ticks.at(-1);t++){
   aim();firing=basic&&t===0;
   if(cast==='QK'&&t===6)hit(b,a,15,-side*100,-50);
   if(mixed&&t===14){const d=actors.at(-1);d.angle=a.angle;syncFacing(d);d.qaCastPoint=p;out.join=!!skill(d,0);}
   tick(STEP);firing=false;a.qaCastPoint=null;
   const s=a.b122cVisualShot;
   if(t===0&&s&&elapsed-s.at<.02)out.launch=[s.x,s.y,s.angle,s.blocked];
   out.track.push([a.x,a.y,a.hp,a.ammo,tenthCharge(a),a.dash,a.castTime,a.reload,a.ult,a.mobCD,...a.cool,b.hp,b.slow,!!b306Chamber(a),
    walls[0]?.hp,actors[3]?.hp,shots.filter(v=>v.a===a).map(v=>[v.x,v.y,v.vx,v.vy,v.n,v.life,v.pierce]),heroFields.map(f=>[f.type,f.x,f.y,f.r,f.next])]);
   for(const f of fx)if(f.owner===a.id&&['b255Hit','b255Cover','b255Vent'].includes(f.style)&&!out.impacts.some(i=>i[1]===f.x&&i[2]===f.y&&i[3]===f.angle&&i[4]===f.style)){
    out.impacts.push([t,f.x,f.y,f.angle,f.style,f.r]);
   }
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
BASE='B BF S E Q QC QCT QM'.split()
MORE='BH BU BD BW SW QW S1 S2 SP E1 E2 EF QT QK X XR Z BL QL EW'.split()
def times(c):
    if c in ('X','XR','E2','Z'):return [0,2,6,10,17,25,34,42]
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
        cases=[(34,c,times(c),52 if c in ('BU','BD') else 920 if c.endswith('L') else 162 if c in ('E','EF','E1','E2','QC','QCT') else 348 if c=='QM' else 414 if w==360 else 620) for c in (args.case.split(',') if args.case else BASE+(MORE if w==360 else []))]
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
            assert (a['ok'] or c=='Z') and a.get('first',True) and a.get('join',True),name
            for key in ('track','hits','contacts','launch','ok','join','first','lock'):
                assert old.get(key)==a.get(key),(name,key)
            assert [f['count'] for f in a['frames']]==[f['count'] for f in old['frames']],name
            assert not labels(a)[1],name
            if c.startswith('QC'):assert a['lock'] and len([i for i in a['impacts'] if i[4]=='b255Vent'])==2,name
            if c not in ('X','XR','Z'):assert sorted(p[:3] for p in a['impacts'] if p[4]!='b255Vent')==sorted(a['contacts']),name
            if c.endswith('W'):assert not a['hits'] and a['contacts'],name
            if c in ('B','BF','S','E','Q','QC','QCT'):assert a['hits'],name
            for p in a['impacts']:
                assert p[:3] in a['contacts'],(name,p)
            delta=None
            if a.get('launch') and a['poses'][0][1]:
                x,y,an,blocked=a['launch']
                p=a['poses'][0][1]
                delta=[math.dist((x,y),p[:2]),abs(math.remainder(an-p[2],math.tau))]
                assert not blocked and delta[0]<.001 and delta[1] < (.066 if c in ('S2','E2','QT') else .001),(name,delta)
            grips=[math.dist(p[3:5],p[5:7]) for t,p in a['poses'] if p and t<18]
            if grips:
                assert min(grips)>0 and max(grips)-min(grips)<.001,(name,grips)
            def jump(row):
                pts=[p[:2] for t,p in row['poses'] if t<=11 and p]
                return round(max((math.dist(p,q) for p,q in zip(pts,pts[1:])),default=0),3)
            report[name]=dict(ticks=len(a['track']),frames=len(a['frames']),hits=a['hits'],launch=a.get('launch'),
              impact=a['impacts'],delta=delta,labels=[labels(old),labels(a)],maxStep0to11=[jump(old),jump(a)],
              gripRange=[min(grips),max(grips)] if grips else None,pressure=a['track'][0][4],contacts=a['contacts'])
    (out/f'report-{w}.json').write_text(json.dumps(report,indent=1)+'\n')

def sheets(out,reference,w):
    def series(c,ts,source=out,d=1,full=False):
        a=json.loads((source/f'{w}-{c}-{d}.json').read_text())
        frames={f['t']:f for f in a['frames']}
        return [(f't{t}',lens.load(frames[t]['full' if full else 'image'])) for t in ts]
    rows=[]
    for c in BASE:
        d=-1 if w==656 else 1
        data=json.loads((out/f'{w}-{c}-{d}.json').read_text())
        t=data['hits'][0][0] if data['hits'] else 16
        for tag,folder in [('Before',reference),('After',out)]:
            rows.append((tag+' '+c,series(c,[0,t//2,t if t<44 else 46,t+5 if t<39 else 50],folder,d)))
    lens.sheet(out/f'compare-{w}.jpg',f'Caliber / {w} / 120 Hz',rows,.8)
    if w==360:
        for label,casts,ts in [('rig',['B','S','E','Q','QC'],[0,6,7,8,9,10,15,25]),('steep',['BU','BD'],[0,3,7,10,15,25]),('kit',['S1','S2','E1','E2','QT','QK','QW','X','Z'],[0,2,6,17,25]),('contact',['B','S','E','Q','QC','QK','QW','E1'],None),('crowd',['QM'],[12,15,19,22,26])]:
            if label=='contact':
                rows=[]
                for c in casts:
                    data=json.loads((out/f'{w}-{c}-1.json').read_text())
                    t=data['contacts'][0][0]
                    rows.append((c,series(c,range(t-2,t+4))))
                lens.sheet(out/'contact.jpg','First contact, 120 Hz',rows,1)
                continue
            lens.sheet(out/f'{label}.jpg',label,[(c,series(c,ts,out,1,label=='crowd')) for c in casts],1)

if __name__=='__main__':main()

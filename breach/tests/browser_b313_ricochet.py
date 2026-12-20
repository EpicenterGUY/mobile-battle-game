"""Actual 120 Hz shots and rendered poses, matched across two game roots."""
import argparse, hashlib, json, math
from pathlib import Path
from PIL import Image,ImageDraw
import browser_b309_lens_compare as lens

CASES='B BR S S1 S2 S2W SE E E1 E2 Q QT QM BU BD AIR RUN BACK R K QK RK QB X'.split()
lens.PROBE="""({prepare,cast,side,low,ticks})=>{
 const k='SEQ'.indexOf(cast[0]),crowd=cast==='QM',steep=['BU','BD'].includes(cast),
  reverse=['BR','S','SE','E2','QB'].includes(cast),corridor=['S1','Q','QT','E','E1'].includes(cast);
 elapsed=35;clearInput();eval(prepare)({id:'ricochet',side,charge:k>=1?3:0,transcend:cast==='QT'||crowd});
 const [a,b]=actors,cx=2250;
 actors=crowd?[a,make(28,0,cx-75),make(28,1,cx+75),make(28,1,cx+194)]:[a,b];
 platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
 function place(e,x,y=750){
  Object.assign(e,{x,px:x,y,py:y,ground:y===750,hp:e===a?maxHP(a):2000,knock:0,
   vx:0,vy:0,level:5,ammo:7,dummy:e!==a,protect:0,arrivalAt:-100,ultLock:0,
   mutations:[0,0],cool:[0,0,0,0,0],ult:100,mobCD:0,angle:side===1?0:Math.PI});
  e.locomotion=makeLocomotion(e);
 }
 const wall=(offset,id)=>walls.push({id,x:cx+side*offset-6,y:450,w:12,h:300,hp:2000,max:2000});
 place(a,cx,cast==='BD'?460:750);
 place(b,cx+side*(steep?42:reverse?-108:corridor?740:280),cast==='BU'?460:750);
 if(corridor||reverse||cast==='S2W')wall(174,501);
 if(corridor)wall(-155,502);
 if(cast==='S2'||cast==='E2'){
  const d=make(1,1,cx);place(d,cx+side*(reverse?-176:361));actors.push(d);
 }
 if(crowd){
  actors.forEach((e,i)=>place(e,cx+side*[-194,-75,75,194][i]));
  wall(270,501);wall(-270,502);
 }
 if(+cast[1])a.mutations[k]=+cast[1];
 function point(){
  clearInput();mouse.active=true;
  const up=cast==='BU'?-280:cast==='BD'?290:cast==='AIR'?100:0;
  const angle=Math.atan2(up,side*(steep?42:345));
  mouse.x=(a.x+400*Math.cos(angle)-camX)*scale;mouse.y=(a.y-36+400*Math.sin(angle)-camY)*scale;
  a.angle=angle;syncFacing(a);
 }
 for(let i=0;i<5;i++){point();tick(STEP);}
 if(cast==='AIR'){a.ground=false;a.y=a.py=650;a.vy=30;}
 const z={track:[],shots:[],contacts:[],turns:[],hits:[],poses:[],cues:[],frames:[],difficulty:B124D_SUMMARY[28][3]??null,aux:auxData(a),extra:b54Extras(28)};
 const orig=[fire,b88ShotContact,tenthBounce,hit,b437qaFlash,b123cGripHand,b73Cue],ids=new WeakMap();
 let t=0,pose,hands,boxes=[];
 const proto=CanvasRenderingContext2D.prototype,stroke=proto.strokeText;
 proto.strokeText=function(v,x,y){
  if(this===ctx&&fx.some(f=>f.damageTarget!==undefined&&f.text===v)){
   const w=this.measureText(v).width/2+this.lineWidth/2,h=parseFloat(this.font.match(/[0-9.]+px/)[0])*.5+this.lineWidth/2;
   boxes.push([x-w,y-h,x+w,y+h]);
  }return stroke.apply(this,arguments);
 };
 z.labels=[];
 fire=function(e){
  const res=orig[0].apply(this,arguments),s=shots.at(-1);
  if(e.hero===28&&s?.a===e){
   ids.set(s,z.shots.length);
   z.shots.push([t,actors.indexOf(e),s.x,s.y,s.vx,s.vy,s.n,s.bounce,s.pierce||0,s.b250Kind,s.b123aBlocked]);
  }return res;
 };
 b88ShotContact=function(s,kind){
  z.contacts.push([t,ids.get(s),s.x,s.y,kind,s.vx,s.vy,s.n]);return orig[1].apply(this,arguments);
 };
 tenthBounce=function(s){
  const before=[t,ids.get(s),s.x,s.y,s.vx,s.vy,s.n];
  const result=orig[2].apply(this,arguments);
  if(result)z.turns.push([...before,s.vx,s.vy,s.n,s.bounce]);return result;
 };
 hit=function(src,d,n,x,y,source){
  const hp=d.hp,res=orig[3].apply(this,arguments);
  if(src.hero===28&&hp>d.hp)z.hits.push([t,actors.indexOf(src),actors.indexOf(d),hp-d.hp,!!source?.reflected]);return res;
 };
 b437qaFlash=function(e,r,ink,x,y){
  if(e===a){const u=r.point(r.def.tip);pose=[x+u.x,y+u.y,r.angle,r.rear.x,r.rear.y,r.front.x,r.front.y];}
  return orig[4].apply(this,arguments);
 };
 b123cGripHand=function(e,r,h,ink,support){if(e===a)hands[support?1:0]=[h.x,h.y];return orig[5].apply(this,arguments);};
 b73Cue=function(e,style,x,y,r,angle,life,art){
  if(e.hero===28&&/^b250|^b78Bank/.test(style))z.cues.push([t,style,x,y,angle,art?.incoming,art?.reflected]);
  return orig[6].apply(this,arguments);
 };
 const tile=document.createElement('canvas'),tc=tile.getContext('2d');
 try{
  point();
  if(crowd){
   actors.forEach((e,i)=>{e.angle=Math.atan2(i%2?.06:-.06,i<2?side:-side);syncFacing(e);
    e.transcend=i%2===0;if(!skill(e,2))throw Error('crowd');});
  }else if(k>=0){if(!skill(a,k))throw Error(cast);}
  else if(cast==='X'){mobility(a,side);}
  else if(cast.startsWith('R')&&cast!=='RUN'){a.ammo=1;reload(a);}
  else if(cast!=='RUN'&&cast!=='BACK')basic(a);
  for(t=0;t<=ticks.at(-1);t++){
   point();
   if(cast==='RUN'||cast==='BACK')keys.add(side*(cast==='RUN'?1:-1)>0?'d':'a');
   if((cast==='K'||cast==='QK')&&t===3||cast==='RK'&&t===25)hit(b,a,17,-side*125,-70);
   if(cast==='SE'&&t===61&&!skill(a,1))throw Error('bank spend');
   if(t)tick(STEP);
   z.track.push([a.x,a.y,a.hp,a.ammo,a.reload,tenthCharge(a),a.tenthUntil,a.b78Bank?.until, a.ult,...a.cool,a.knock,a.ground,
    actors.map(e=>e.hp),walls.map(w=>w.hp),shots.map(s=>[ids.get(s),s.x,s.y,s.vx,s.vy,s.n,s.life,s.bounce,s.pierce])]);
   if(!ticks.includes(t))continue;
   const old=me,run=running;running=false;if(side<0&&!crowd)me=b;
   const mx=crowd||corridor?cx:steep?cx:reverse?cx+side*12:cx+side*120;
   camX=mx-vw*.5/scale;camY=(steep?580:670)-vh*.5/scale;shake=0;pose=null;hands=[];boxes=[];
   try{render(1,STEP);}finally{me=old;running=run;}
   z.poses.push([t,pose,hands]);
   z.labels.push([t,boxes.length,boxes.reduce((n,b,j)=>n+boxes.slice(0,j).filter(a=>a[0]<b[2]&&b[0]<a[2]&&a[1]<b[3]&&b[1]<a[3]).length,0)]);
   const w=Math.min(cv.width,Math.ceil(scale*(crowd?630:steep?260:490))),h=Math.min(cv.height,Math.ceil(scale*(steep?435:crowd?410:265)));
   tile.width=w;tile.height=h;tc.drawImage(cv,Math.round((w-cv.width)/2),Math.round((h-cv.height)/2));
   z.frames.push([t,tile.toDataURL('image/jpeg',.94).split(',')[1]]);
  }
 }finally{proto.strokeText=stroke;[fire,b88ShotContact,tenthBounce,hit,b437qaFlash,b123cGripHand,b73Cue]=orig;clearInput();}
 return z;
}"""

def ticks(c):
    if c in ['R','RK']:return [0,10,25,42,65,88,110,130,145,160,180,205]
    end=111 if c in ['QB','SE','Q','QT','QM','S1','E','E1'] else 65
    return sorted(set([0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,20,22,24,26,28,30,32,34,36,38,40,44,48,54,60,end]+list(range(64,end,5))+([61,62,63,72,75,97] if c=='SE' else [])))

def check(name,c,r,before):
    keys=['track','shots','turns','hits','contacts','aux','extra','difficulty']
    for key in keys:
        assert r[key]==before[key],(name,key)
    def digest(a):
        return hashlib.sha256(json.dumps([a[k] for k in keys]).encode()).hexdigest()
    def events(kind):
        return [v for v in r['cues'] if v[1]==kind]
    def labels(a):
        return [sum(v[i]for v in a['labels']) for i in [1,2]]
    def pose(a):
        p={t:j for t,j,h in a['poses'] if j}
        grip=[math.dist(x,j[3+2*i:5+2*i]) for _,j,h in a['poses'] if j for i,x in enumerate(h) if x]
        jumps=[math.dist(pt[:2],p[t-1][:2]) for t,pt in p.items() if t-1 in p]
        return p,[len(grip),max(grip,default=0)],max(jumps,default=0)
    p,grip,jump=pose(r)
    assert len(p)==len(r['frames']) and grip[0]==2*len(p) and grip[1]<.001,(name,grip)
    casts=r['shots']
    muzzle=[]
    assert len(casts)==len(events('b250Launch'))
    for shot,e in zip(casts,events('b250Launch')):
        t,o,x,y,vx,vy,n,bank,pierce,k,blocked=shot
        assert e[0]==t and e[2:4]==[x,y] and abs(math.remainder(math.atan2(vy,vx)-e[4],math.tau))<1e-6
        if not o and not blocked:
            assert t in p
            muzzle.append(math.dist(p[t][:2],[x,y]))
    assert max(muzzle,default=0)<.001,(name,muzzle)
    turns=r['turns']
    assert len(turns)==len(events('b250Bounce'))
    for v,e in zip(turns,events('b250Bounce')):
        t,i,x,y,dx,dy,n,ux,uy,m,left=v
        assert [t,x,y]==[e[0],*e[2:4]] and abs(m-.92*n)<1e-6
        assert (dx==-ux and dy==uy) or (dx==ux and dy==-uy)
        assert abs(math.atan2(dy,dx)-e[5])<1e-6 and abs(math.atan2(uy,ux)-e[4])<1e-6
    hits=events('b250Hit')
    assert [(e[0],e[6]) for e in hits]==[(h[0],h[4]) for h in r['hits']],name
    for e in hits:
        assert any(t==e[0] and kind=='actor' and [x,y]==e[2:4] for t,_,x,y,kind,*_ in r['contacts'])
    assert [v[:2]for v in before['labels']]==[v[:2]for v in r['labels']],name
    assert labels(r)[1]==0,(name,labels(r))
    track=r['track']
    if c in ('Q','QT'):
        assert len(casts)==(3 if c=='Q' else 5)
        assert all(sum(v[1]==i for v in turns)==2 for i in range(len(casts)))
    if c=='QM':assert len(casts)==16 and len({s[1]for s in casts})==4 and hits and turns
    if c=='QB':assert any(e[6]for e in hits)
    if c=='S1':assert len(turns)==3 and not hits and events('b250Stop')
    if c=='S2W':assert not turns and not hits and events('b250Stop')
    if c in ('S2','E2'):assert len(hits)==2 and bool(turns)==(c=='E2')
    if c in ('B','BR','S','BD','BU','AIR'):assert hits and track[-1][5]==int(c in ('BR','S'))
    if c in ('E','E1'):assert track[0][5]==2 and len(casts)==(3 if c=='E' else 5)
    if c in ('E2','Q','QT'):assert track[0][5]==0
    if c=='SE':
        assert track[60][7] and track[60][5]==1 and track[61][5]==0 and not track[61][7]
        assert track[61][3]==track[60][3]+1 and track[60][9]-track[61][9]>1 and casts[2][7]==3
    if c in ('K','QK','RK'):assert track[-1][2]<track[0][2]
    if c in ('R','RK'):assert track[0][4]>0 and track[-1][4]==0
    if c in ('RUN','BACK','X'):assert abs(track[-1][0]-track[0][0])>60
    if c=='AIR':assert track[0][1]<750 and track[-1][1]==750
    return dict(ticks=len(track),frames=len(p),grip=grip,muzzle=[len(muzzle),max(muzzle,default=0)],
                jump=[pose(before)[2],jump],labels=[labels(before),labels(r)],shots=casts,
                contacts=r['contacts'],hits=r['hits'],turns=turns,digest=[digest(before),digest(r)],
                charge=[[i,*v[3:8],v[9]]for i,v in enumerate(track) if i==0 or v[5:8]!=track[i-1][5:8]])


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--root',type=Path,default=lens.ROOT)
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--reference',type=Path)
    ap.add_argument('--width',type=int)
    ap.add_argument('--case')
    ap.add_argument('--saved',action='store_true')
    args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    cases=args.case.split(',') if args.case else CASES
    report={}
    for w in ([args.width] if args.width else [360,656,1280]):
        data={} if args.saved else lens.run(args.root,w,w!=1280,None,[(28,c,ticks(c))for c in cases])
        for c in cases:
            for d in [1,-1]:
                name=f'{w}-{c}-{d}'
                path=args.out/(name+'.json')
                if not args.saved:path.write_text(json.dumps(data[28,c,d]))
                r=json.loads(path.read_text())
                if d==1:print(name,len(r['shots']),len(r['turns']),len(r['hits']),r['track'][-1][5],r['difficulty'],flush=True)
                if args.reference:
                    before=json.loads((args.reference/path.name).read_text())
                    report[name]=check(name,c,r,before)
        if args.reference:(args.out/'report.json').write_text(json.dumps(report,indent=1))

if __name__=='__main__':main()

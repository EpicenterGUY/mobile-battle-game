"""Paired 120 Hz Monolith renders. Record real final rig, shot and contact coordinates."""
import argparse,json,math
from pathlib import Path
from browser_b313_blades import lens

lens.PROBE="""({prepare,cast,side,low,ticks,dist})=>{
 const setup=eval(prepare),k='SEQ'.indexOf(cast[0]),out={track:[],frames:[],poses:[],hits:[],contacts:[],impacts:[]};
 elapsed=35;clearInput();setup({id:'monolith',charge:2,side,dist,transcend:cast.endsWith('T')});
 platforms=[{x:0,y:750,w:W}];walls=[];reduceMotion=low;visualDensity=low?2:0;
 const [a,b,c]=actors;
 const place=(e,x,y=750)=>Object.assign(e,{x,px:x,y,py:y,ground:y===750,vx:0,vy:0,knock:0,protect:0});
 const steep=cast==='BU'||cast==='BD',up=cast==='BU',mixed=cast==='QM',wall=cast.includes('W'),mounted=cast.includes('P');
 const view=side<0?b:a;
 place(a,W*.45,cast==='BD'?397:750);
 place(b,a.x+side*dist,up?397:750);b.hp=2000;b.dummy=true;
 place(c,a.x-side*200);c.dummy=true;
 if(cast==='EE'){
  place(a,a.x,625);
  platforms.push({x:side===1?a.x-100:a.x-7,y:625,w:107});
 }
 if(mixed||cast==='QT'){
  const e=make(61,b.team,b.x+side*67);place(e,b.x+side*67);e.dummy=true;e.hp=2000;actors.push(e);
  if(cast==='QT'){const e=make(61,b.team,b.x+side*133);place(e,b.x+side*133);e.dummy=true;e.hp=2000;actors.push(e);}
  if(mixed){const d=make(1,a.team,b.x-side*82);place(d,b.x-side*82);d.dummy=true;actors.push(d);}
 }
 if(wall)walls.push({id:401,hp:1000,max:1000,x:a.x+side*265-8,y:620,w:16,h:130});
 if(cast.endsWith('WW'))walls.push({...walls[0],id:402,x:walls[0].x+side*70});
 for(const e of actors)e.locomotion=makeLocomotion(e);
 Object.assign(a,{level:5,ultLock:0,arrivalAt:-100,mutations:[0,0],cool:[0,0,0,0,0],ult:100,mobCD:0,transcend:cast.endsWith('T')});
 if(+cast[1])a.mutations[k]=+cast[1];
 const p={x:b.x,y:b.y-(cast.endsWith('H')?44:23)};
 function aim(){clearInput();mouse.active=true;mouse.x=(p.x-camX)*scale;mouse.y=(p.y-camY)*scale;}
 for(let i=0;i<6;i++){aim();tick(STEP);}
 function target(){a.angle=Math.atan2(p.y-a.y+36,p.x-a.x);syncFacing(a);a.qaCastPoint=p;}
 target();
 out.aux=auxData(a);out.additional=b54Extras(a.hero);
 a.ammo=b111Ammo(a);
 if(mounted){
  out.first=!!skill(a,1);
  for(let i=0;i<70;i++){aim();tick(STEP);}
  target();
 }
 a.mlStable=cast==='B'||cast==='EA'?0:1;
 if(cast==='BJ'){a.ground=false;a.y=a.py=667;a.vy=-150;target();}
 if(cast==='Z'||cast.startsWith('X')){a.ammo--;a.mlStable=.2;}
 const P=CanvasRenderingContext2D.prototype,stroke=P.strokeText,flash=b437qaFlash,contact=b88ShotContact,damage=hit;
 const grip=b123cGripHand,baseArt=window.b313Mount,art=drawB293Effect;
 let t=0,pose,boxes=[],hands,foot;
 out.paint=[];
 b123cGripHand=function(e,rig,h,ink,support){
  if(e===a)hands[support?'support':'main']=[h.x,h.y];
  return grip.apply(this,arguments);
 };
 if(baseArt)window.b313Mount=function(g,o,edge,q){
  const m=g.getTransform(),z=cv.width/vw*scale;
  const x=m.e/z+camX,y=m.f/z+camY;
  foot=[q,x,y,o.dx+x,o.dy+y,o.left+x,o.right+x];
  return baseArt.apply(this,arguments);
 };
 drawB293Effect=function(g,f){
  if(f.style==='b293SiegeSight')hands.sight=[f.x,f.y,f.r,f.angle,f.art.through];
  return art.apply(this,arguments);
 };
 b437qaFlash=function(e,r,ink,x,y){
  if(e===a){const v=r.point(r.def.tip);pose=[x+v.x,y+v.y,r.angle,r.rear.x,r.rear.y,r.front.x,r.front.y,x+r.point(32,3).x,y+r.point(32,3).y];}
  return flash.apply(this,arguments);
 };
 b88ShotContact=function(s){if(s.a===a)out.contacts.push([t,s.x,s.y,arguments[1],s.wallPierce,s.pierce]);return contact.apply(this,arguments);};
 hit=function(src,d,n,x,y,source){const hp=d.hp;const res=damage.apply(this,arguments);
  if(src===a&&hp>d.hp)out.hits.push([t,hp-d.hp,!!source?.b120Head,actors.indexOf(d)]);
  return res;};
 P.strokeText=function(v,x,y){
  if(this===ctx&&fx.some(f=>f.damageTarget!==undefined&&f.text===v)){
   const w=this.measureText(v).width/2+this.lineWidth/2,h=parseFloat(this.font.match(/[0-9.]+px/)[0])*.5+this.lineWidth/2;
   boxes.push([x-w,y-h,x+w,y+h]);
  }return stroke.apply(this,arguments);
 };
 const tile=document.createElement('canvas'),tc=tile.getContext('2d'),mx=steep||cast.startsWith('E')?a.x:(a.x+b.x)/2,my=cast==='EE'?569:cast==='BJ'?681:steep?534:691;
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
   if((cast==='QK'||cast==='SK'||cast==='EK')&&t===16)hit(b,a,15,-side*100,-50);
   if(cast==='QD'&&t===16)hit(b,a,9999,0,0);
   if(cast==='SI')b.protect=1;
   if(mixed&&t===59){const d=actors.at(-1);d.angle=a.angle;syncFacing(d);d.qaCastPoint=p;out.join=!!skill(d,0);}
   if(cast==='EF'&&t===55||cast==='SPMW'&&t===9)a.vx=270;
   if(cast==='QR'&&t>=14){mouse.x=(a.x-side*330-camX)*scale;mouse.y=(a.y-28-camY)*scale;}
   tick(STEP);firing=false;a.qaCastPoint=null;
   const s=a.b122cVisualShot;
   if(s&&elapsed===s.at)out.launch=[s.x,s.y,s.angle,s.blocked,t];
   const mount=b293MonolithBase(a);
   if(cast==='EA'||cast==='BJ')(out.stance??=[]).push([t,a.y,!!a.ground,a.mlStable]);
   out.track.push([a.x,a.y,a.hp,a.ammo,a.mlStable,a.dash,a.castTime,a.reload,a.ult,a.mobCD,...a.cool,b.hp,b.slow,mount?.loaded??null,a.mlBrace,!!a.mlShot,walls[1]?.hp,
    walls[0]?.hp,actors[3]?.hp,shots.filter(v=>v.a===a).map(v=>[v.x,v.y,v.vx,v.vy,v.n,v.life,v.pierce,v.wallPierce,v.b293Siege]),heroFields.map(f=>[f.type,f.x,f.y,f.r,f.next])]);
   for(const f of fx)if(f.owner===a.id&&/^b293Siege(Impact|Pierce|Muzzle)$/.test(f.style)&&!out.impacts.some(i=>i[1]===f.x&&i[2]===f.y&&i[3]===f.angle&&i[4]===f.style)){
    out.impacts.push([t,f.x,f.y,f.angle,f.style,f.r,!!f.art?.ult,!!f.art?.planted]);
   }
   if(!ticks.includes(t))continue;
   const keep=me,run=running;me=view;running=false;boxes=[];pose=null;hands={};foot=null;
   // Portrait screens have less than 620 world units of horizontal space.
   // Follow the shot from the launch side to the target, never crop both off.
   const pan=side*Math.max(0,(dist+180-vw/scale)*.5)*(2*clamp((t-(out.launch?.[4]??t))/Math.max(1,dist/21),0,1)-1);
   camX=mx+pan-vw*.5/scale;camY=my-vh*.52/scale;shake=0;
   try{render(1,STEP);}finally{running=run;me=keep;}
   out.poses.push([t,pose]);out.paint.push([t,hands,foot]);
   const overlap=boxes.reduce((n,b,j)=>n+boxes.slice(0,j).filter(a=>a[0]<b[2]&&b[0]<a[2]&&a[1]<b[3]&&b[1]<a[3]).length,0);
   const frame={t,count:boxes.length,overlap,image:grab(mx+pan,my-(steep?0:25),steep?255:Math.min(dist+224,vw/scale*.99),steep?494:247,.94)};
   if(mixed&&[49,58,63,73,80].includes(t)||['E','EF','SPW','QPW','B','S'].includes(cast)&&[0,12,24,29,39,50,58,63,68,73,80,92].includes(t))frame.full=cv.toDataURL('image/jpeg',.91).split(',')[1];
   out.frames.push(frame);
  }
 }finally{b123cGripHand=grip;if(baseArt)window.b313Mount=baseArt;drawB293Effect=art;hit=damage;b437qaFlash=flash;b88ShotContact=contact;P.strokeText=stroke;}
 return out;
}"""

BASE='B S E SPW Q QPW EF QM'.split()
MORE='BF BU BD BW SW SPWW S1 S2P SK E1 E2 EK QT QK QWW X XR Z BL QL BP'.split()

def times(c):
    if c in ('X','XR','E2','Z'):return list(range(0,46,3))
    if c=='EA':return [0,6,12,18,24,30,36,42,48,60,72,84,96,108,114,118]
    if c=='BJ':return list(range(0,84))+[92,100,118]
    if c in ('E0','E1X'):
        end=360 if c=='E0' else 480
        return [0,12,24,39,64,end-6,end-1,end,end+7,end+14,end+28,end+42]
    n={'B':0,'S':29,'Q':58,'E':35}[c[0]]
    if c=='S2P':n=17
    return sorted(({44,45,46,47,48} if c=='BL' else set())|set(range(0,n,4))|set(range(max(0,n-4),n+44))|{0,12,24,29,39,49,50,58,63,68,73,80,92,104,118})

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--root',type=Path,default=lens.ROOT)
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--reference',type=Path)
    ap.add_argument('--width',type=int)
    ap.add_argument('--case')
    ap.add_argument('--saved',action='store_true',help='Compare captures already stored under --out')
    args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    for w in ([args.width] if args.width else [360,1280,656]):
        cases=[(59,c,times(c),52 if c in ('BU','BD') else 950 if c.endswith('L') else 325 if c in ('QM','QT') else 414 if w==360 else 620) for c in (args.case.split(',') if args.case else BASE+(MORE if w==360 else []))]
        data={} if args.saved else lens.run(args.root,w,w!=1280,None,cases)
        for (_,c,d),v in data.items():
            name=f'{w}-{c}-{d}'
            (args.out/(name+'.json')).write_text(json.dumps(v))
            if d==1:print(name,v['ok'],v['hits'],flush=True)
        if args.reference:
            compare(args.out,args.reference,w,cases)
            if args.case=='EA,BJ':
                rows=[]
                for c,ts in [('EA',[0,12,24,36,72,96,118]),('BJ',[0,7,14,26,40,55,74])]:
                    for tag,src in [('BEFORE',args.reference),('AFTER',args.out)]:
                        fs={f['t']:f for f in read(src,w,c,1)['frames']}
                        x=0 if c=='BJ' else 180
                        rows.append((tag+' '+c,[(str(t),lens.load(fs[t]['image']).crop((x,0,x+205,225))) for t in ts]))
                lens.sheet(args.out/'stance.jpg','Deployed stability and airborne return',rows,1)
            if not args.case:sheets(args.out,args.reference,w)
            elif args.case=='QR,QD,SI,EE,SPMW,E0,E1X':extra_sheets(args.out,args.reference,w)
    if args.reference:summarize(args.out)


def read(folder,w,c,d):
    return json.loads((folder/f'{w}-{c}-{d}.json').read_text())


def compare(out,reference,w,cases):
    report={}
    for _,c,_,_ in cases:
        for d in (1,-1):
            name=f'{c}/{d}'
            a,b=[read(path,w,c,d) for path in (out,reference)]
            for k in ('track','launch','contacts','hits','ok','join','first'):
                assert a.get(k)==b.get(k),(name,k)
            assert a['ok']==(c!='Z') and a.get('join',True) and a.get('first',True),name
            assert not a['additional']
            if c in ('EA','BJ'):
                assert a['stance']==b['stance']
                if c=='EA':assert a['stance'][0][3]<.01 and a['stance'][-1][3]==1
                if c=='BJ':assert not a['stance'][0][2] and a['stance'][-1][2]
            if c in ('X','XR'):
                assert a['track'][0][3]==4 and .45<=a['track'][0][4]<.46
            if c=='QD':assert a['track'][16][2]<=0 and not a['track'][16][19] and not a.get('launch') and not a['hits']
            if c=='SI':assert not a['hits'] and not any(r[4]=='b293SiegeImpact' for r in a['impacts'] if r[0]<50)
            if c in ('SK','QK','EK'):
                assert not a.get('launch') and not a['contacts'] and not a['track'][16][19]
            if c in ('EF','EK'):
                assert a['track'][0][17] and a['track'][-1][17] is None
            if c=='SPMW':
                assert a['track'][0][17] and a['track'][12][17] is None
                assert not a['hits'] and a['contacts'][0][3]=='wall' and a['contacts'][0][4]==0
            if c=='QR':assert a['hits'] and d*math.cos(a['launch'][2])>0
            if c in ('EE','E0','E1X'):
                assert a['track'][0][17]
                if c!='EE':
                    end=360 if c=='E0' else 480
                    assert a['track'][end-1][17] and a['track'][end][17] is None
            if c in ('BP','S2P'):assert a['track'][-1][17]
            if c in ('SPW','QPW','SPWW'):assert a['track'][-1][17] is False
            if c.endswith('WW'):
                assert not a['hits'] and [v[3] for v in a['contacts']]==['wall','wall']
            if c in ('SW','BW'):assert not a['hits'] and a['contacts'][0][3]=='wall'
            if c in ('B','S','Q','QPW','SPW','BU','BD','BL','QL'):assert a['hits'],name
            if c=='QT':assert len(a['hits'])==3
            launch=a.get('launch')
            ps=dict(a['poses'])
            muzzle=[r for r in a['impacts'] if r[4]=='b293SiegeMuzzle']
            impacts=[r for r in a['impacts'] if r[4]!='b293SiegeMuzzle']
            assert [r[:3] for r in impacts]==[r[:3] for r in a['contacts']],name
            for r,v in zip(impacts,a['contacts']):
                assert (r[4]=='b293SiegePierce')==(v[3]=='wall' and (v[4] or 0)>0)
            delta=None
            def jump(row):
                poses=dict(row['poses'])
                return max((math.dist(p[:2],poses[t-1][:2]) for t,p in poses.items()
                    if p and poses.get(t-1) and launch[4]<t<=launch[4]+12),default=0)
            if launch:
                x,y,ang,blocked,t=launch
                assert not blocked and len(muzzle)==1 and muzzle[0][:3]==[t,x,y] and abs(muzzle[0][3]-ang)<1e-10,name
                p=ps[t]
                assert p and abs(math.remainder(ang-p[2],math.tau))<.001,name
                delta=[math.dist(dict(old['poses'])[t][:2],(x,y)) for old in (b,a)]
                assert delta[1]<.001,(name,delta)
                for _,u,v,*_ in a['contacts']:
                    assert abs((u-x)*math.sin(ang)-(v-y)*math.cos(ang))<.001,(name,u,v)
            else:assert not muzzle
            errors={'hands':[],'sight':[],'pads':[],'saddle':[]}
            for t,h,f in a['paint']:
                p=ps[t]
                if p:
                    errors['hands'].append(max(math.dist(h['main'],p[3:5]),math.dist(h['support'],p[5:7])))
                    if 'sight' in h:errors['sight'].append(math.dist(h['sight'][:2],p[:2]))
                if f:
                    q,x,y,hx,hy,left,right=f
                    assert left<=x<=right and 0<=q<=1
                    if c=='EE':assert x-left<= (100 if d==1 else 7) and right-x<=(7 if d==1 else 100)
                    errors['pads'].append(abs(y-(625 if c=='EE' else 750)))
                    if p and q==1:errors['saddle'].append(math.dist(p[7:9],[hx,hy]))
            if c in ('E','SPW','QPW'):assert errors['saddle']
            if c in ('S','Q'):assert errors['sight']
            for k,v in errors.items():assert max(v,default=0)<.001,(name,k,max(v))
            assert [f['count'] for f in a['frames']]==[f['count'] for f in b['frames']],name
            labels=[[sum(f[key] for f in row['frames']) for key in ('count','overlap')] for row in (b,a)]
            assert labels[1][1]==0,(name,labels)
            if c=='QR':
                def peak(row):
                    points=dict(row['poses'])
                    return max(math.dist(p[:2],points[t-1][:2]) for t,p in points.items() if t>57 and t-1 in points)
                assert peak(a)<18,(name,peak(a))
            report[name]=dict(stance=a.get('stance'),turn=[peak(b),peak(a)] if c=='QR' else None,
                states=[[i,v[2],v[17],v[19]] for i,v in enumerate(a['track']) if i==0 or
                        any(v[k]!=a['track'][i-1][k] for k in (2,17,19))],ticks=len(a['track']),frames=len(a['frames']),labels=labels,launch=launch,
                delta=delta,step=[jump(b),jump(a)] if launch else None,hits=a['hits'],contacts=a['contacts'],
                impacts=a['impacts'],errors={k:[len(v),max(v,default=0)] for k,v in errors.items()})
    (out/f'report-{w}.json').write_text(json.dumps(report,indent=1)+'\n')


def sheets(out,reference,w):
    from PIL import Image,ImageDraw
    def series(c,ts,src=out,d=1,full=False):
        fs={f['t']:f for f in read(src,w,c,d)['frames']}
        return [(f't{t}',lens.load(fs[t]['full' if full else 'image'])) for t in ts]
    side=-1 if w==656 else 1
    rows=[]
    for c,ts in [('B',[0,6,17,28]),('S',[20,28,36,43]),('E',[0,12,24,39]),
                 ('EF',[54,60,73,92]),('SPW',[28,36,43,53]),('QPW',[50,57,64,71])]:
        if w!=360 and c=='QPW':ts=[50,57,64,80]
        for src,tag in [(reference,'BEFORE'),(out,'AFTER')]:
            rows.append((tag+' '+c,series(c,ts,src,side)))
    lens.sheet(out/f'compare-{w}.jpg',f'Monolith / {w} / 120 Hz',rows,.82)
    # Crop without resizing. Keep the HUD and both edges in the separate native canvas.
    strips=[]
    for c,ts in [('E',[0,12,24,39]),('EF',[50,58,68,92]),('QPW',[50,58,63,73]),('QM',[58,63,73,80])]:
        for src,tag in [(reference,'BEFORE'),(out,'AFTER')]:
            group=[]
            for label,im in series(c,ts,src,side,True):
                if src==out and label=='t73' and c=='QM':im.save(out/f'canvas-{w}.png')
                cx=im.width//2;cy=int(im.height*.52)
                width=im.width
                group.append((label,im.crop((cx-width//2,cy-104,cx+width//2,cy+106))))
            strips.append((tag+' '+c,group))
    width=strips[0][1][0][1].width
    sheet=Image.new('RGB',((width+3)*4,234*len(strips)),'#101820')
    draw=ImageDraw.Draw(sheet)
    for i,(tag,group) in enumerate(strips):
        for j,(label,im) in enumerate(group):
            x=j*(width+3);y=i*234
            draw.text((x+4,y+3),tag+'   '+label,fill='#f3c487' if not i%2 else '#95ecfa')
            sheet.paste(im,(x,y+20))
    sheet.save(out/f'native-{w}.png')
    if w!=360:return
    for label,sets in {
        'rig':[(c,[n+i for i in (0,3,6,9,10,12,18,28,40)]) for c,n in [('B',0),('S',28),('SPW',28),('Q',57),('QPW',57)]],
        'steep':[(c,[0,3,7,12,14,19]) for c in ('BU','BD')],
        'kit':[('S1',[0,28,34,43]),('S2P',[0,16,23,31]),('E1',[0,12,24,39]),('E2',[0,6,15,30]),('X',[0,6,15,30]),('QT',[57,67,70,73]),('QK',[12,16,24,50]),('EK',[12,16,24,50])],
        'cover':[('SW',[33,35,36,37,39,43]),('SPW',[33,35,36,37,39,43]),('SPWW',[35,36,37,38,39,40]),('QPW',[63,64,65,66,71,78]),('QWW',[63,64,65,66,67,68])],
        'ultimate':[(c,[0,24,40,52,57,60,64,71,80,92]) for c in ('Q','QPW','QT','QM')],
        'mount':[('E',[0,8,16,24,32,39]),('EF',[54,58,64,73,80,92]),('EK',[12,16,20,24,32,39])],
        'range':[('BL',[0,15,32,46]),('QL',[57,68,80,94])]
    }.items():
        rows=[]
        for c,ts in sets:
            for src,tag in [(reference,'BEFORE'),(out,'AFTER')]:
                frames=series(c,ts,src)
                if label in ('rig','mount'):
                    x=0 if label=='rig' else frames[0][1].width//2-88
                    frames=[(t,im.crop((x,102,x+196,220)).resize((294,177))) for t,im in frames]
                rows.append((tag+' '+c,frames))
        lens.sheet(out/(label+'.jpg'),label+' / 120 Hz',rows,1 if label in ('rig','mount') else .88)



def extra_sheets(out,reference,w):
    def frames(folder,c,d,ts,x):
        data={f['t']:f for f in read(folder,w,c,d)['frames']}
        return [(str(t),lens.load(data[t]['image']).crop((x-86,45,x+107,224))) for t in ts]
    rows=[]
    for d in (1,-1):
        for label,folder in [('BEFORE',reference),('AFTER',out)]:
            rows.append((label+' QR '+str(d),frames(folder,'QR',d,[57,63,67,73,79,85,90,95],86 if d==1 else 459)))
    lens.sheet(out/'turn.jpg','Commit to cast direction, then turn / 120 Hz',rows,1)
    rows=[]
    for c,ts in [('EE',[0,12,24,39,50]),('E0',[354,360,367,374,402]),
                 ('E1X',[474,480,487,494,522]),('QD',[0,12,16,24,58]),('SPMW',[0,12,28,35,39])]:
        for label,folder in [('BEFORE',reference),('AFTER',out)]:
            rows.append((label+' '+c,frames(folder,c,1,ts,270 if c.startswith('E') else 86)))
    lens.sheet(out/'conditions.jpg','Ledge, 3s / 4s expiry, death, lost mount',rows,1)


def summarize(out):
    rs=[r for f in out.glob('report-*.json') for r in json.loads(f.read_text()).values()]
    if not rs:return
    result=dict(cases=len(rs),ticks=sum(r['ticks'] for r in rs),frames=sum(r['frames'] for r in rs),
                contacts=sum(len(r['contacts']) for r in rs),hits=sum(len(r['hits']) for r in rs),
                launch=sum(bool(r['launch']) for r in rs))
    for k in ('hands','sight','pads','saddle'):
        result[k]=[sum(r['errors'][k][0] for r in rs),max(r['errors'][k][1] for r in rs)]
    for k in ['delta','step','turn']:
        result[k]=[max((r[k][i] for r in rs if r[k]),default=None) for i in [0,1]]
    result['labels']=[[sum(r['labels'][i][k] for r in rs) for k in [0,1]] for i in [0,1]]
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':main()

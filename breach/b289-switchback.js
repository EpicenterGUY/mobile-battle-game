'use strict';

const B289_INTERCEPT_HALF = 19;
const B289_SWEEP_ARC = .77;

function b289Protocol(a){
 return a.b289Order?.until>elapsed?a.b289Order:null;
}
function b289MorphTime(a){
 return a.b289Morph?.end>elapsed?a.b289Morph:null;
}
function b289ModeBlend(a,reduced=reduceMotion){
 const morph=b289MorphTime(a),to=Number(!!a.b46Burst);
 if(!morph||reduced)return to;
 return lerp(1-to,to,bladeEase(clamp((elapsed-morph.start)/(morph.end-morph.start),0,1)));
}
function b289Basic(a){
 const burst=!!a.b46Burst,kind=burst?'burst':'precision';
 a.b289Gate=null;
 const angles=burst?[-.063,.063]:[0];
 a.b289RecoilAt=elapsed;
 if(burst)a.shot*=.76;
 for(const angle of angles)fire(a,a.angle+angle,burst?11:29,burst?1240:1570,burst?.39:.59,
  HERO[39].color,false,{b289Round:kind,b260Kind:kind,qa2Mode:kind,b289Center:angle===angles[0]});
}

function b289OpenSlot(a){
 const order=b289Protocol(a),index=Number(!!a.b46Burst);
 if(!order||order.used[index]||order.open===index)return;
 order.open=index;
 a.cool[1]=0;
}
function b289InterceptRay(a,angle,variant){
 const rig=b289RiflePose(a,angle,false,true),tip=rig.point(rig.def.tip);
 const x=a.x+tip.x,y=a.y+tip.y,length=variant===2?405:variant===1?670:590;
 const ray={x,y,angle,length,width:B289_INTERCEPT_HALF};
 ray.length=clearLine(a.x,a.y-28,x,y)?b289LineLength(ray):0;
 return ray;
}
function b289EnemyOnRay(a,b,ray){
 if(b.team===a.team||!b47Live(b)||b.protect>0||ray.length<14)return null;
 const y=b.y-(b.crouch?20:28),dx=b.x-ray.x,dy=y-ray.y,c=Math.cos(ray.angle),s=Math.sin(ray.angle);
 const along=clamp(dx*c+dy*s,0,ray.length);
 const x=ray.x+c*along,Y=ray.y+s*along;
 if(Math.hypot(b.x-x,y-Y)>ray.width||!clearLine(ray.x,ray.y,b.x,y))return null;
 return {b,x,y:Y,along};
}
function b289Sweep(a,variant){
 const o={x:a.x,y:a.y-28},angle=a.castAngle,r=variant===1?238:variant===2?176:210,backup=variant===2;
 a.b289RecoilAt=elapsed;
 for(const b of actors){
  if(b.team===a.team||!b47Live(b)||b.protect>0||!bodyContact(o.x,o.y,b,r,angle,B289_SWEEP_ARC)||
   !clearLine(o.x,o.y,b.x,b.y-(b.crouch?20:28)))continue;
  const hp=b.hp;
  hit(a,b,backup?19:24,Math.cos(angle)*65,0,o);
  if(b.hp<hp){
   b.slow=Math.max(b.slow,backup?1.45:1);
   b73Cue(a,'b289ScatterHit',b.x,b.y-28,23,angle,.28);
  }
 }
 coreArea(a,o.x,o.y,r,backup?19:24,angle,null,B289_SWEEP_ARC);
 b73Cue(a,'b289Sweep',o.x,o.y,r,angle,.40,{arc:B289_SWEEP_ARC,back:backup});
 if(!backup||a.ground){
  const dir=(backup?-1:1)*(Math.abs(Math.cos(angle))>.24?Math.sign(Math.cos(angle)):a.face);
  a.dash=.17;a.vx=dir*480;
 }
}
function b289Skill(a,k){
 const v=k===2?Number(a.transcend):a.mutations[k];
 if(k===0){
  const dur=v===2?.43:v===1?.24:.31;
  a.b46Burst=!a.b46Burst;
  a.b289Gate=null;
  a.b289Morph={start:elapsed,end:elapsed+dur};
  a.castTime=a.castDur=dur;a.actionLock=Math.max(a.actionLock,dur);
  if(v===2)a.auxArmorT=Math.max(a.auxArmorT,1.15);
  else if(a.b46Burst)giveAuxSpeed(a,.17,1.55);
  if(b289Protocol(a))a.cool[0]=Math.min(a.cool[0],1.5);
  b289OpenSlot(a);
  b73Cue(a,'b289Morph',a.x,a.y-28,42,a.angle,dur+.14,{burst:a.b46Burst,armor:v===2});
  return;
 }
 if(k===2){
  const duration=v?8:6;
  a.b289Order={start:elapsed,until:elapsed+duration,open:-1,used:[false,false]};
  a.cool[0]=0;
  a.ultLock=Math.max(a.ultLock,duration);
  b289OpenSlot(a);
  b73Cue(a,'b289Protocol',a.x,a.y-28,62,0,.72,{asc:!!v});
  return;
 }
 const order=b289Protocol(a);
 if(order)order.used[Number(!!a.b46Burst)]=true;
 if(a.b46Burst){b289Sweep(a,v);return;}
 const ray=b289InterceptRay(a,a.castAngle,v),arm=elapsed+(v===2?.24:.38);
 a.b289Gate={...ray,anchorX:a.x,anchorY:a.y-28,arm,until:arm+(v===1?1.55:1.15),damage:v===2?25:34};
}
function b289Tick(a){
 const gate=a.b289Gate;
 if(!gate)return;
 if(elapsed>=gate.until||a.knock>0||a.reload>0||a.b46Burst||
  Math.hypot(a.x-gate.anchorX,a.y-28-gate.anchorY)>20||!clearLine(a.x,a.y-28,gate.x,gate.y)){
  a.b289Gate=null;return;
 }
 if(elapsed<gate.arm)return;
 // A newly deployed wall can shorten the stored lane. Trace the stored muzzle rather than moving its origin.
 const limit=b289LineLength(gate);
 if(limit<14){a.b289Gate=null;return;}
 const targets=actors.map(b=>b289EnemyOnRay(a,b,{...gate,length:limit})).filter(Boolean);
 const first=targets.sort((u,v)=>u.along-v.along)[0];
 if(!first)return;
 a.b289Gate=null;
 a.b289InterceptAim={angle:gate.angle,until:elapsed+.17};
 const hp=first.b.hp;
 hit(a,first.b,gate.damage,0,0,{x:gate.x,y:gate.y});
 b73Cue(a,'b289Intercept',gate.x,gate.y,gate.width,gate.angle,.29,{length:first.along});
 if(first.b.hp<hp){
  first.b.slow=Math.max(first.b.slow,.7);
  b73Cue(a,'b289PrecisionHit',first.b.x,first.b.y-28,31,gate.angle,.28);
 }
 a.b289RecoilAt=elapsed;
 if(a===me)sfx(a,'basic');
}
function b289LineLength(g){
 const point=t=>({x:g.x+Math.cos(g.angle)*t,y:g.y+Math.sin(g.angle)*t});
 let hi=g.length,lo=0,end=point(hi);
 if(clearLine(g.x,g.y,end.x,end.y))return hi;
 for(let i=0;i<12;i++){
  const mid=(hi+lo)*.5,p=point(mid);
  if(clearLine(g.x,g.y,p.x,p.y))lo=mid;else hi=mid;
 }
 return lo;
}
function b289Aux(a){
 const old=a.ammo;
 a.ammo=Math.min(b111Ammo(a),a.ammo+3);
 if(a.ammo>=b111Ammo(a))a.reload=0;
 if(a.b46Burst)giveAuxSpeed(a,.13,1.4);
 else a.shot=Math.min(a.shot,.16);
 b73Cue(a,'b289Service',a.x,a.y-28,34,0,.36,{n:a.ammo-old,burst:a.b46Burst});
}
function b289Bot(a,b,d){
 if(a.reload>0||b289MorphTime(a)||a.b289Gate)return false;
 const visible=clearLine(a.x,a.y-28,b.x,b.y-28);
 const order=b289Protocol(a),i=Number(!!a.b46Burst),near=d<(order?260:235),far=d>(order?325:430);
 if(ultReady(a)&&visible&&d<580&&a.cool[1]>.9&&a.ammo>=2)return skill(a,2);
 if(a.cool[0]<=0&&a.ammo>0&&visible&&((!i&&near&&Math.abs(b.y-a.y)<100)||(i&&far)))return skill(a,0);
 if(a.cool[1]<=0&&visible){
  if(i&&d<185&&Math.abs(a.y-b.y)<90)return skill(a,1);
  if(!i&&d>155&&d<520&&Math.abs(a.vx)<85&&
   b289EnemyOnRay(a,b,b289InterceptRay(a,a.angle,a.mutations[1])))return skill(a,1);
 }
 if(a.mobCD<=0&&a.ammo<=3)return mobility(a);
 return false;
}
function b289RifleLength(a,morph=b289ModeBlend(a)){return lerp(33,25,morph);}
// F-01: shots and interception rays share normal shoulder, stock and recoil.
function b289RiflePose(a,aim=a.angle,carry=false,combat=false){
 const reduced=!combat&&reduceMotion;
 const b=bodyPose(a,true,true,reduced),speed=clamp(Math.abs(a.vx)/280,0,1),morph=b289ModeBlend(a,reduced);
 const useAim=!carry||a.readyPose>.28||a.flash>0||a.castTime>0||a.b289Gate||a.reload>0;
 const rest=(a.face||1)===1?.15+speed*.09:Math.PI-.15-speed*.09;
 const load=a.reload>0?Math.sin(Math.PI*clamp(a.reload/(HERO[39].reload||1),0,1)):0;
 let angle=useAim?aim:rest;
 if(carry&&!reduced){
  const raise=a.castKind===2&&a.castTime>0?Math.sin(Math.PI*clamp(1-a.castTime/a.castDur,0,1))*.21:0;
  angle+=Math.cos(aim)*(load*.30-raise);
 }
 const ux=Math.cos(angle),uy=Math.sin(angle),yaw=clamp(ux/.34,-1,1);
 const f=ux<0?-1:1,side=Math.sign(yaw||f)*(.22+.78*Math.abs(yaw)),depth=Math.sign(uy)*Math.sqrt(Math.max(0,1-yaw*yaw));
 const contact={x:b.lean+yaw*1.6,y:b.sh+1.6};
 const ax=b.lean-yaw*1.6,ay=b.sh+2.2;
 const def={rear:[7,5.3],front:[lerp(16.3,14.6,morph),4.3],tip:b289RifleLength(a,morph)};
 const age=elapsed-(a.b289RecoilAt??-100),kick=reduced?0:clamp(1-age/.16,0,1)*lerp(2.4,1.2,morph);
 const outward=yaw*5.6*Math.abs(uy)-depth*8;
 let ox=contact.x+outward-ux*kick,oy=contact.y-uy*kick-(a.ground?Math.max(0,uy)*3:0);
 const clearance=oy+uy*def.tip+(Math.max(0,uy)*2);
 if(a.ground&&clearance>-4)oy-=clearance+4;
 const point=(x,y=0)=>({x:ox+ux*x-uy*side*y,y:oy+uy*x+ux*side*y});
 const service=load>.01?[def.front[0]-load*5,4.3+load*5.5]:def.front;
 const held=point(...service),dx=held.x-ax,dy=held.y-ay,span=Math.hypot(dx,dy);
 if(span>23.2){const pull=1-23.2/span;ox-=dx*pull;oy-=dy*pull;}
 const front=point(...service),rear=point(...def.rear);
 const b162Arms={rear,front,ax,ay,free:false,assist:1,b289:true};
 const rig={body:b,sh:b.sh,ox,oy,ux,uy,angle,flip:f,point,front,rear,def,recoil:0,
  b289:{morph,load},b162Arms,b437r:{yaw,side,depth}};
 return b293RifleLower(a,rig);
}
function b289LiveRig(a){
 const shot=a.b122cVisualShot,age=shot?elapsed-shot.at:Infinity,hold=.075;
 if(age>=0&&age<=hold){
  const rig=b289RiflePose(a,shot.poseAngle,false);
  if(!reduceMotion||shot.blocked||!shot.b189Local)return rig;
  // Ease the shared release offset out of the fresh pose during the aim lock.
  const tip=rig.point(rig.def.tip),weight=1-bladeEase(age/hold);
  const dx=(shot.b189Local.x-tip.x)*weight,dy=(shot.b189Local.y-tip.y)*weight;
  const shift=p=>({...p,x:p.x+dx,y:p.y+dy}),front=shift(rig.front),rear=shift(rig.rear);
  return {...rig,ox:rig.ox+dx,oy:rig.oy+dy,front,rear,point:(x,y)=>shift(rig.point(x,y)),
   b162Arms:{...rig.b162Arms,front,rear}};
 }
 if(a.b289InterceptAim?.until>elapsed)return b289RiflePose(a,a.b289InterceptAim.angle,false);
 return b289RiflePose(a,a.b289Gate?.angle??a.angle,true);
}
function b289RifleArt(a,p){
 const {morph,load}=p.b289,tip=p.def.tip,front=p.def.front[0],charge=b289Protocol(a),glow=charge?'#ffe6a1':morph>.5?'#f9a065':'#9bf4e9';
 const edge='#11212d',shell='#495c63',light='#becad0';
 ctx.save();
 try{
  ctx.translate(p.ox,p.oy);ctx.rotate(p.angle);ctx.scale(1,p.b437r.side);
  poly([[-4,-4],[2,-5],[12,-5],[18,-3],[tip-3,-2.3],[tip,-2.3],[tip,2.3],[18,2.8],[12,5],[-4,4]],shell,edge,1.1);
  poly([[-4,-5],[1,-4],[1,4],[-4,5]],'#263440',light,.8);
  poly([[4,3],[9,3],[8.5,10],[4,11]],'#1d2e39',light,.7);
  poly([[10,4+load*5],[14,4+load*5],[13,9+load*5],[10,9+load*5]],'#2e454b',glow,.7);
  poly([[front-3,2],[front+3,2],[front+3,6],[front-3,6]],'#1c333c',light,.7);
  const optic=6+morph*3;
  poly([[optic,-5],[optic+1,-9+morph*2],[optic+7,-9+morph*2],[optic+8,-5]],'#26414b',light,.9);
  line(optic+2,-7+morph*2,optic+6,-7+morph*2,glow,1.25);
  for(const d of [-1,1]){
   const fin=d*(3.4+3.7*morph),base=front+3;
   poly([[base,d*2],[base+4,fin],[tip-2,fin*.57],[tip-4,d*1.3]],'#497a83',light,1.1);
   line(base+4,fin,tip-3,fin*.61,glow,1.6);
  }
  line(tip-3,-2.5,tip-3,2.5,edge,1.6);
  line(2,-2.4,front+1,-2.4,glow,1.5);
  if(charge){
   for(let i=0;i<2;i++)circle(3+i*3,-.4,1.05,charge.used[i]?'#485254':'#ffe5a4');
   const plate=reduceMotion?0:Math.max(0,1-(elapsed-charge.start)/.58)*5;
   if(plate>.1)for(const d of [-1,1]){
    poly([[front+1,d*(5+plate)],[tip-4,d*(4+plate)],[tip-7,d*(7+plate)],[front-2,d*(8+plate)]],
     '#596c67','#ffe4a2',1.3);
    line(front+1,d*(6+plate),tip-5,d*(5+plate),'#fff2c0',1.5);
   }
  }
 }finally{ctx.restore();}
}
function b289Status(a){
 const order=b289Protocol(a),gate=a.b289Gate;
 return [a.b46Burst?'연사 · 기동 제압':'정밀 · 사선 차단',...(gate?[elapsed<gate.arm?'차단선 준비':'차단선 감시']:[]),
  ...(order?['교전 프로토콜 '+(order.until-elapsed).toFixed(1)+'초 · '+(order.used[0]?'정밀 소진':'정밀 준비')+' / '+(order.used[1]?'연사 소진':'연사 준비')]:[])];
}

function b289DrawGate(a){
 const g=a.b289Gate;
 if(!g||!b47Live(a)||!onScreen(g.x,g.y,g.length+40))return;
 if(a.team!==me?.team&&!visibleInFrame(g.x,g.y))return;
 const armed=elapsed>=g.arm,life=armed?1:clamp((g.arm-elapsed)/.38,0,1);
 drawB289Effect(ctx,{...g,style:'b289Gate',team:a.team,r:g.width,life,max:1,
  art:{length:b289LineLength(g),armed}},me?.team,visualDensity===2||reduceMotion);
}
function b289DrawIndicator(a,head){
 const order=b289Protocol(a);
 const y=head-15,col=a.b46Burst?'#ffc075':'#baffea';
 for(const d of [-1,1])line(d*4,y,d*(a.b46Burst?7:13),y,col,2);
 if(order)for(let i=0;i<2;i++)circle((i-.5)*10,y-6,2.6,order.used[i]?'#29414c':'#fff1b9','#273343',.8);
}
function b289RoundArt(s){
 const burst=s.b289Round==='burst',l=burst?15:33,c=burst?'#ffba75':'#b2fff1';
 line(-l,0,-1,0,burst?'#663d33':'#244c61',burst?4.5:6.2);
 line(-l*.92,0,-2,0,c,burst?2.4:3.4);
 poly([[-6,-2],[2,-2],[burst?4:8,0],[2,2],[-6,2]],'#fff8df',c,1);
}

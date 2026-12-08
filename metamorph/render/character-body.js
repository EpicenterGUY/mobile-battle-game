'use strict';
// L5C BEGIN BODY
function operativePose(p,r){let now=visualTime(),ang=p.facing||0,live=p.cast?.kind==='skill'?p.cast:null,rel=p.releaseMotion,phase='idle',family='',energy=0,age=0,ult=false,skillClip=null,theta=ang,open=0,recoil=0,spin=0;
let attack=0,hit=clamp(1-(now-(p.hitMotionAt??-100))/.22,0,1),death=p.alive?0:clamp((now-(p.deathAt??now))/.62,0,1);
if(live||rel&&now<rel.end&&!p.cast&&!p.action&&p.guard<=elapsed&&p.alive){let m=live?skillMotion(p,live.k):rel;family=m.family;skillClip=m.clip||null;phase=live?'windup':'release';age=live?clamp((now-live.start)/Math.max(.001,live.end-live.start),0,1):clamp((now-rel.start)/Math.max(.001,rel.end-rel.start),0,1);energy=live?easeMotion(age):1-easeMotion(age);ult=(live?live.k:rel.k)===3;let power=m.power||1,pre=live?energy:0,post=live?0:energy;open=energy*(ult?.34:.23)*Math.min(power,1.6);attack=0;
if(family==='slash'||family==='slam'){theta=ang+(-1.18*pre+1.08*post)*Math.min(power,1.45);spin=(-.24*pre+.24*post)}
else if(family==='shot'){recoil=.35*post;open*=.65}
else if(family==='dash'){recoil=-.25*post;open*=.8}
else if(family==='guard'){open=.17*energy;recoil=.06*energy}
else if(family==='heal'||family==='recall'){spin=-energy*.40;open*=.8}
else if(family==='summon'){spin=energy*.25;open*=1.2}
else if(family==='scan'){spin=energy*.55;open*=.6}
else{spin=energy*(ult?.65:.30);recoil=.08*post}
}else if(p.guard>elapsed){phase='guard';family='guard';energy=.8;open=.16;attack=0}
else if(p.action){phase='work';family='summon';energy=.45+.2*Math.sin(now*9);open=.07;attack=0}
else if(p.alive&&(p.cast?.kind==='basic'||p.cast?.kind==='cover'||now<(p.basicReleaseAt??-100)+weaponRecovery(p))){let pre=p.cast?.kind==='basic'||p.cast?.kind==='cover',style=weapons[p.weapon].style;phase=pre?'basicWindup':'basicRelease';age=pre?clamp((now-(p.swingAt??now))/Math.max(.001,p.cast.end-(p.swingAt??now)),0,1):clamp((now-p.basicReleaseAt)/weaponRecovery(p),0,1);let strength=pre?easeMotion(age):1-easeMotion(age);attack=pre?age:strength;energy=strength;family=['slash','great','dagger'].includes(style)?'slash':style==='thrust'||style==='fist'||style==='bash'?'slam':'shot';if(family==='slash')theta=ang+(pre?-1.02:1.10)*strength;else if(family==='shot')recoil=pre?.07*strength:.29*strength;else open=(pre?.07:.27)*strength}
if(p.char===19&&p.alive&&phase==='idle'&&p.cassianAmmo===0&&p.cassianReloadAt>now&&!p.cast&&!p.action){phase='reload';family='reload';age=clamp(1-(p.cassianReloadAt-now)/1.2,0,1);energy=Math.sin(Math.PI*age);open=.1*energy}
if(impactMotion&&p.visualImpact&&p.visualImpact.at===p.hitMotionAt&&now>=p.visualImpact.at){const hold=p.visualImpact.until-p.visualImpact.at;hit=clamp(1-Math.max(0,now-p.hitMotionAt-hold)/.22,0,1)}
const heading=ang;if(phase==='release'&&Number.isFinite(rel?.angle))ang=rel.angle;else if(phase==='basicRelease'&&Number.isFinite(p.basicReleaseAngle))ang=p.basicReleaseAngle;
let shrink=1-easeMotion(death)*.36,pre=phase==='windup'||phase==='basicWindup',post=phase==='release'||phase==='basicRelease',lunge=(pre?-.045*Math.sin(age*Math.PI):post?.065*Math.sin(Math.PI*age):0)*energy*(ult?1.3:1),walking=!!(p.alive&&!p.cast&&!p.action&&Number.isFinite(p.px)&&Math.hypot(p.x-p.px,p.y-p.py)>.004&&Math.hypot(p.x-p.px,p.y-p.py)<1),walk=walking?Math.sin((p.moved||0)*1.9):0,stretch=1+(post?.12:pre?-.09:0)*energy,wide=1+(pre?.08:post?-.06:0)*energy;
let bodyAng=visualHeading(p,heading,now),view=bodyView(bodyAng);return {ang,bodyAng,view,side:profileSide(p,bodyAng),theta,phase,family,energy,age,ult,skillClip,open,recoil,spin,attack,hit,death,shrink,stretch,wide,walk,walking,shiftX:(Math.cos(ang)*lunge-(p.hitMotionDX||0)*hit*.13)*r,shiftY:(Math.sin(ang)*lunge-(p.hitMotionDY||0)*hit*.13)*r}}
function tokenPath(g,pts,fill,stroke,lw=.045){g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath();if(fill){g.fillStyle=fill;g.fill()}if(stroke){g.strokeStyle=stroke;g.lineWidth=lw;g.stroke()}}
function tokenArc(g,r,a,b,c,w){g.beginPath();g.arc(0,0,r,a,b);g.strokeStyle=c;g.lineWidth=w;g.stroke()}
function tokenCircle(g,r,fill,stroke,lw=.045){g.beginPath();g.arc(0,0,r,0,TAU);if(fill){g.fillStyle=fill;g.fill()}if(stroke){g.strokeStyle=stroke;g.lineWidth=lw;g.stroke()}}
function tokenSigil(g,kind,col){g.save();g.strokeStyle=col;g.fillStyle=col;g.lineWidth=.075;g.lineCap='round';g.lineJoin='round';const line=(pts)=>{g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.stroke()};const diamond=(x,y,w,h)=>tokenPath(g,[[x,y-h],[x+w,y],[x,y+h],[x-w,y]],null,col,.055);
switch(kind){
case 'blade':tokenPath(g,[[-.09,-.39],[.10,-.27],[.04,.14],[-.07,.20],[-.14,.12]],col,null);line([[-.24,.11],[.17,.19]]);line([[-.02,.17],[-.08,.35]]);line([[.22,-.24],[.33,-.13]]);break;
case 'clock':tokenCircle(g,.34,null,col,.055);for(let j=0;j<8;j++){g.save();g.rotate(j*TAU/8);line([[.26,0],[.33,0]]);g.restore()}line([[0,-.21],[0,0],[.17,.10]]);break;
case 'light':tokenPath(g,[[-.09,-.36],[.09,-.36],[.09,-.09],[.35,-.09],[.35,.09],[.09,.09],[.09,.36],[-.09,.36],[-.09,.09],[-.35,.09],[-.35,-.09],[-.09,-.09]],col,null);break;
case 'venom':for(let j=0;j<3;j++){g.save();g.rotate(j*TAU/3);diamond(0,-.23,.12,.14);g.restore()}tokenCircle(g,.075,col,null);break;
case 'scope':tokenCircle(g,.28,null,col,.065);for(let j=0;j<4;j++){g.save();g.rotate(j*TAU/4);line([[.15,0],[.38,0]]);g.restore()}tokenCircle(g,.06,col,null);break;
case 'steel':tokenPath(g,[[0,-.36],[.31,-.23],[.27,.13],[0,.37],[-.27,.13],[-.31,-.23]],null,col,.07);line([[-.15,-.08],[0,.10],[.15,-.08]]);break;
case 'fire':tokenPath(g,[[0,-.40],[.15,-.12],[.24,-.20],[.34,.11],[.12,.35],[-.16,.35],[-.32,.13],[-.18,-.12],[-.10,.03]],col,null);tokenPath(g,[[0,-.05],[.13,.19],[0,.29],[-.13,.19]],'#5a3128',null);break;
case 'shadow':g.beginPath();g.arc(0,0,.36,-1.2,1.2,true);g.quadraticCurveTo(-.09,0,.13,-.335);g.closePath();g.fill();break;
case 'volt':tokenPath(g,[[.03,-.39],[-.25,.05],[-.04,.05],[-.12,.38],[.28,-.10],[.06,-.10]],col,null);break;
case 'trap':for(let j=0;j<6;j++){g.save();g.rotate(j*TAU/6);line([[0,0],[.34,0]]);g.restore()}for(let r of [.17,.34]){let pts=Array.from({length:6},(_,j)=>[Math.cos(j*TAU/6)*r,Math.sin(j*TAU/6)*r]);tokenPath(g,pts,null,col,.04)}break;
case 'blood':g.beginPath();g.moveTo(0,-.39);g.bezierCurveTo(-.10,-.18,-.38,.07,-.22,.25);g.bezierCurveTo(-.10,.42,.25,.37,.29,.14);g.bezierCurveTo(.31,-.04,.09,-.25,0,-.39);g.fill();line([[.12,.12],[.09,.21]]);break;
case 'mirror':diamond(0,0,.33,.40);diamond(0,0,.15,.23);line([[-.33,0],[.33,0]]);break;
}g.restore()}
// Distinct outer silhouettes, not just different colors on one shell.
// Directional armoured figures: front is +X. No radial shells or rotating body ornaments.
// Each character has an individual rounded polygon, a shoulder line and a rear silhouette.
const UNIT_SHELLS={
blade:{body:[[-.94,-.40],[-.65,-.78],[.26,-.83],[.76,-.52],[.97,-.12],[.91,.32],[.48,.72],[-.56,.76],[-.94,.37]],rear:'coat',brow:'ridge',width:.88},
clock:{body:[[-.95,-.29],[-.65,-.68],[.12,-.80],[.77,-.44],[.91,.01],[.70,.50],[.15,.77],[-.70,.66],[-.95,.30]],rear:'mantle',brow:'clock',width:.83},
light:{body:[[-.91,-.40],[-.56,-.73],[.35,-.80],[.82,-.41],[.99,0],[.80,.43],[.35,.80],[-.56,.73],[-.91,.40]],rear:'robe',brow:'crest',width:.86},
venom:{body:[[-.94,-.58],[-.48,-.84],[.40,-.72],[.81,-.44],[.88,.27],[.51,.66],[-.40,.79],[-.94,.50]],rear:'canister',brow:'vent',width:.85},
scope:{body:[[-.87,-.54],[-.52,-.70],[.56,-.70],[.93,-.40],[.93,.29],[.53,.65],[-.54,.67],[-.87,.46]],rear:'pack',brow:'visor',width:.78},
steel:{body:[[-.94,-.73],[-.62,-.99],[.33,-1.02],[.85,-.71],[1.04,-.33],[1.04,.33],[.85,.71],[.33,1.02],[-.62,.99],[-.94,.73]],rear:'plate',brow:'bulwark',width:1.02},
fire:{body:[[-1.00,-.47],[-.69,-.77],[.20,-.83],[.80,-.54],[1.00,-.05],[.84,.42],[.40,.77],[-.66,.72],[-1.00,.31]],rear:'coat',brow:'ember',width:.90},
shadow:{body:[[-1.04,-.31],[-.71,-.73],[.16,-.67],[.82,-.41],[.99,.01],[.67,.47],[.20,.67],[-.69,.58],[-1.04,.29]],rear:'cloak',brow:'blade',width:.73},
volt:{body:[[-.91,-.45],[-.62,-.73],[.33,-.76],[.86,-.39],[.96,0],[.79,.49],[.26,.75],[-.65,.70],[-.91,.37]],rear:'pack',brow:'charge',width:.81},
trap:{body:[[-.96,-.48],[-.60,-.74],[.30,-.68],[.76,-.48],[.91,.02],[.66,.48],[.24,.73],[-.62,.73],[-.96,.46]],rear:'spool',brow:'hook',width:.77},
blood:{body:[[-.91,-.42],[-.55,-.77],[.26,-.78],[.76,-.49],[.97,0],[.76,.49],[.26,.78],[-.55,.77],[-.91,.42]],rear:'robe',brow:'fang',width:.83},
mirror:{body:[[-.94,-.36],[-.56,-.79],[.28,-.72],[.87,-.37],[1.02,.04],[.67,.50],[.21,.79],[-.63,.65],[-.94,.31]],rear:'mantle',brow:'facet',width:.84}};
const VISUAL_COLORS={self:'#aee8cd',enemy:'#e49b8e',aim:'#8ee8e3',danger:'#f19a7c',heal:'#9bdd9c',shield:'#8edaf4',slow:'#91b9e4',poison:'#bdd87c',guard:'#e5d39c'};
function roundedUnitPath(g,pts,fill,stroke,lw=.045,round=.22){g.beginPath();for(let k=0;k<pts.length;k++){let a=pts[(k+pts.length-1)%pts.length],b=pts[k],c=pts[(k+1)%pts.length],inX=b[0]+(a[0]-b[0])*round,inY=b[1]+(a[1]-b[1])*round,outX=b[0]+(c[0]-b[0])*round,outY=b[1]+(c[1]-b[1])*round;k?g.lineTo(inX,inY):g.moveTo(inX,inY);g.quadraticCurveTo(b[0],b[1],outX,outY)}g.closePath();if(fill){g.fillStyle=fill;g.fill()}if(stroke){g.strokeStyle=stroke;g.lineWidth=lw;g.stroke()}}
function drawRearUnit(g,kind,rear,base,metal,col,e){
if(rear==='coat'||rear==='cloak'||rear==='robe'||rear==='mantle'){let len=rear==='cloak'?1.27:rear==='robe'?1.17:1.09,w=rear==='mantle'?.79:.73;roundedUnitPath(g,[[-.27,-.55],[-.78,-w],[-len,-w*.77],[-len+.19,-.10],[-len,.56],[-.61,.78],[-.27,.52]],base,'#0a141d',.085,.17);tokenPath(g,[[-.75,-w*.76],[-len+.07,-w*.64],[-.96,-.10],[-.69,-.30]],col+'40',null);g.strokeStyle=metal;g.lineWidth=.035;g.beginPath();g.moveTo(-.95,-.38);g.lineTo(-.73,-.14);g.lineTo(-.99,.30);g.stroke()}
else if(rear==='canister'){for(let d of [-1,1]){roundedUnitPath(g,[[-1.17,d*.30],[-1.17,d*.66],[-.78,d*.72],[-.62,d*.55],[-.63,d*.29]],'#25382e',metal,.06);g.fillStyle=col;g.fillRect(-1.07,d*.48-.05,.22,.10)}}
else if(rear==='spool'){roundedUnitPath(g,[[-1.17,-.34],[-.84,-.54],[-.56,-.35],[-.56,.35],[-.84,.54],[-1.17,.34]],base,metal,.07);for(let n=0;n<3;n++){g.fillStyle=metal;g.fillRect(-1.08+n*.13,-.26,.045,.52)}}
else {roundedUnitPath(g,[[-1.07,-.56],[-.74,-.64],[-.51,-.46],[-.51,.46],[-.74,.64],[-1.07,.56]],base,metal,.05);g.fillStyle=col+'99';g.fillRect(-1.01,-.33,.09,.66)}
}
function drawUnitFront(g,kind,base,metal,col,e,guard){let lift=e*(guard?.13:.065);g.save();g.translate(lift,0);
let brow=kind==='steel'?[[.30,-.68],[.73,-.62],[.99,-.34],[.99,.34],[.73,.62],[.30,.68],[.47,0]]:kind==='shadow'?[[.30,-.49],[.89,-.39],[1.02,0],[.69,.45],[.25,.42],[.47,0]]:[[.33,-.46],[.75,-.46],[.95,-.23],[.95,.23],[.75,.46],[.33,.46],[.49,0]];
roundedUnitPath(g,brow,base,metal,.052,.14);tokenPath(g,[[.54,-.31],[.76,-.28],[.88,-.13],[.88,.13],[.76,.28],[.54,.31],[.61,0]],'#111d27',null);
if(kind==='steel'||kind==='blade'){tokenPath(g,[[.66,-.35],[.88,-.20],[.95,0],[.88,.20],[.66,.35],[.80,0]],metal,null)}
else if(kind==='scope'){g.fillStyle=col;g.fillRect(.65,-.28,.10,.56);g.fillStyle='#dceaf0';g.fillRect(.77,-.08,.08,.16)}
else if(kind==='venom'){for(let y of [-.20,0,.20]){g.fillStyle=col;g.fillRect(.66,y-.035,.17,.07)}}
else if(kind==='mirror'){tokenPath(g,[[.58,-.30],[.88,0],[.58,.30],[.70,0]],metal,col,.045)}
else if(kind==='shadow'||kind==='blood'||kind==='trap'){for(let d of [-1,1])tokenPath(g,[[.59,d*.12],[.91,d*.30],[.83,d*.07]],col,null)}
else if(kind==='clock'){g.strokeStyle=col;g.lineWidth=.045;g.beginPath();g.arc(.64,0,.22,-Math.PI/2,Math.PI/2);g.stroke();g.fillStyle=metal;g.fillRect(.64,-.025,.17,.05)}
else{tokenPath(g,[[.58,-.28],[.89,0],[.58,.28],[.68,0]],col,null)}
g.restore()}
// Round combat emblems: a single readable mass, individualized inset crest and solid edge panels.
// Flat 2D emblem fighters: colored body, distinct class silhouette, round grip hands.
// Modern field gear: charcoal/desaturated fabric + one role accent.
const EMBLEM_LOOK=[
 ['#384048','#d9675c','blade'],['#43404f','#ae98d6','clock'],['#bdc8c6','#75cabb','light'],
 ['#414c43','#99b96d','venom'],['#3c4b57','#82b9e5','scope'],['#59636a','#c1c9c9','steel'],
 ['#443c39','#e49b58','fire'],['#35353f','#a08bc7','shadow'],['#354e56','#6fd4dc','volt'],
 ['#505448','#c7af76','trap'],['#49383f','#ca718b','blood'],['#48595f','#aed9e4','mirror'],
 ['#4c5545','#b6c28a','sniper']
,['#364b5c','#82ddff','sniper'],['#644437','#ffad76','fire'],['#524568','#bda4ff','mirror']];
EMBLEM_LOOK.push(['#59463d','#edab79','scope']);
EMBLEM_LOOK.push(['#42364f','#bea3e9','shadow']);
EMBLEM_LOOK.push(['#426665','#83d9c8','light']);
EMBLEM_LOOK.push(['#39444e','#f2be78','scope']);
EMBLEM_LOOK.push(['#50384d','#ef9bc5','shadow']);
EMBLEM_LOOK.push(['#4b4c39','#d6a76a','steel']);
EMBLEM_LOOK.push(['#44382f','#e0ae82','steel']);
EMBLEM_LOOK.push(['#324b60','#8dc9e9','light']);
EMBLEM_LOOK.push(['#34574b','#a2d6aa','light']);
EMBLEM_LOOK.push(['#314b40','#b1d5a5','trap']);
EMBLEM_LOOK.push(['#513d51','#d7a9cf','steel']);
EMBLEM_LOOK.push(['#30495d','#8fcdf1','light']);
EMBLEM_LOOK[28]=["#35596c","#80cfe7","scope"];
EMBLEM_LOOK[29]=["#4a4334","#e1b66d","steel"];
EMBLEM_LOOK[30]=["#344e42","#a8e0a0","blade"];
EMBLEM_LOOK[31]=["#795064","#f0a9bd","light"];
function emblemPath(g,pts,fill,stroke='#101923',w=.055){tokenPath(g,pts,fill,stroke,w)}
function emblemLine(g,pts,color,w=.075){g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.strokeStyle=color;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.stroke()}
function emblemDisk(g,x,y,r,fill,edge='#101923',w=.06){g.save();g.translate(x,y);tokenCircle(g,r,fill,edge,w);g.restore()}
// Original side-profile round fighters, with no central badge or body rotation.
function creatureCurve(g,fill,fn,edge='#101923',width=.055){g.beginPath();fn(g);g.closePath();if(fill){g.fillStyle=fill;g.fill()}if(edge){g.strokeStyle=edge;g.lineWidth=width;g.stroke()}}
const BODY_TURN_TIME=.090; // nominal 95% settling time for remote bodies
function angleDelta(a,b){return Math.atan2(Math.sin(b-a),Math.cos(b-a))}
// Frame-time based turning with a bounded angular speed. Preserve the fast
// response for small inputs; only large changes are rate limited.
function turnHeadingStep(yaw,target,dt,tau,turnSign=0){
 let d=angleDelta(yaw,target);
 // Stabilize the ambiguous antipodal choice without quantizing directions.
 if(Math.abs(d)>Math.PI-.12&&turnSign&&Math.sign(d)!==turnSign)d-=Math.sign(d)*TAU;
 const distance=Math.abs(d),limit=dt*32;
 // Exact integration of a capped exponential: linear while far, exponential near.
 const threshold=32*tau,linearTime=Math.max(0,(distance-threshold)/32),linear=Math.min(dt,linearTime);
 const left=Math.max(0,distance-32*linear),advance=32*linear+left*(-Math.expm1(-Math.max(0,dt-linear)/tau));
 const step=Math.min(distance,limit,advance);
 return {yaw:yaw+Math.sign(d)*step,turnSign:distance>.04?Math.sign(d):turnSign};
}
function visualHeading(p,target,now){
 let q=p.visualHeading;if(!q||!Number.isFinite(q.yaw)||now<q.last){p.visualHeading={yaw:target,to:target,last:now,turnSign:0};return target}
 const dt=clamp(now-q.last,0,.1),tau=p===me&&joyVec?.active? .020:.030;
 if(dt>0){const next=turnHeadingStep(q.yaw,target,dt,tau,q.turnSign);q.yaw=next.yaw;q.turnSign=next.turnSign}
 q.to=target;q.last=now;return q.yaw;
}
function profileSide(p,ang){const x=Math.cos(ang);if(Math.abs(x)>.18||!p.visualSide)p.visualSide=x<0?-1:1;return p.visualSide;}
function bodyView(yaw){const x=Math.cos(yaw),y=Math.sin(yaw);return {x,y,side:x<0?-1:1,sideWeight:Math.abs(x),front:Math.max(0,y),back:Math.max(0,-y),sector:((Math.round(yaw/(Math.PI/4))%8)+8)%8};}
function visualIdleOffset(x,y,r,pose,dir){
 const angle=Number.isFinite(pose.bodyAng)?pose.bodyAng:pose.ang;
 // One continuous local body frame; no side/front interpolation or mirroring.
 return armRotate(y*r,x*r*(pose.weaponSide??gunSide(angle)),angle);
}

// Low-profile backpacks and equipment; no capes, crowns or floating ornaments.
function gearPanel(g,pts,fill,edge='#101923'){emblemPath(g,pts,fill,edge,.045)}
function gearRect(g,x,y,w,h,fill,edge='#101923'){
 const k=Math.min(w,h)*.17;gearPanel(g,[[x+k,y],[x+w-k,y],[x+w,y+k],[x+w,y+h-k],[x+w-k,y+h],[x+k,y+h],[x,y+h-k],[x,y+k]],fill,edge);
}
function gearLine(g,pts,c,w=.045){emblemLine(g,pts,c,w)}
function profileBack(g,p,base,trim,pose){
 const R=(x,y,w,h,c)=>gearRect(g,x,y,w,h,c),L=(pts,c,w)=>gearLine(g,pts,c,w),P=(pts,c)=>gearPanel(g,pts,c);
 switch(p.char){
 case 0: P([[-.94,-.63],[-.77,-.69],[-.44,.65],[-.61,.71]],'#242d34');L([[-.93,-.62],[-.77,-.68]],trim,.065);break;
 case 1: P([[-.65,.04],[-.91,.21],[-1.00,.78],[-.66,.80],[-.38,.54]],'#2b303d');break;
 case 2: R(-1.02,-.31,.41,.71,'#687a7b');L([[-.97,-.16],[-.69,-.16]],trim,.085);break;
 case 3: R(-1.02,-.39,.34,.78,'#293931');L([[-.98,-.26],[-.72,-.26]],trim,.065);L([[-.98,.21],[-.72,.21]],trim,.065);break;
 case 4: R(-.98,-.56,.35,.42,'#263946');L([[-.93,-.46],[-.69,-.46]],trim,.05);break;
 case 5: R(-1.00,-.28,.40,.69,'#414c54');break;
 case 6: R(-1.02,-.36,.36,.77,'#332f2f');L([[-.97,-.23],[-.71,-.23]],trim,.08);break;
 case 7: P([[-.68,.16],[-.98,.31],[-.88,.48],[-.58,.43]],'#242630');break;
 case 8: R(-.97,-.43,.34,.64,'#273c43');L([[-.92,-.26],[-.70,-.26]],trim,.09);break;
 case 9: P([[-.91,-.55],[-.72,-.60],[-.47,.63],[-.68,.68]],'#30382e');for(let j=0;j<3;j++){L([[-.87+j*.07,-.79],[-.72+j*.07,-.41]],'#a0a9a0',.042);P([[-.92+j*.07,-.81],[-.84+j*.07,-.86],[-.81+j*.07,-.70]],trim)}break;
 case 10:P([[-.62,.05],[-.87,.22],[-.94,.77],[-.60,.81],[-.40,.59]],'#322a33');break;
 case 11:R(-.94,-.43,.36,.69,'#35494f');L([[-.90,-.29],[-.64,-.29]],trim,.055);break;
 case 12:R(-.95,-.30,.34,.64,'#343e34');break;
 }
}
// Face area stays empty. Clothing panels and hardware only, never eyes or class symbols.
function profileCostume(g,p,base,trim){
 const P=(pts,c,edge='#101923')=>gearPanel(g,pts,c,edge),L=(pts,c,w)=>gearLine(g,pts,c,w),R=(x,y,w,h,c)=>gearRect(g,x,y,w,h,c);
 const jacket=(c,hem=.73)=>{creatureCurve(g,c,g=>{g.moveTo(-.76,.02);g.lineTo(-.40,-.10);g.lineTo(.32,.10);g.lineTo(.76,.16);g.quadraticCurveTo(.71,.65,.26,hem);g.lineTo(-.35,hem);g.quadraticCurveTo(-.69,.65,-.76,.02)} ,'#101923',.045)};
 const hood=(c)=>{creatureCurve(g,c,g=>{g.moveTo(.43,-.64);g.quadraticCurveTo(-.05,-.92,-.48,-.67);g.quadraticCurveTo(-.86,-.42,-.79,.21);g.lineTo(-.53,.39);g.lineTo(-.31,.10);g.quadraticCurveTo(-.54,-.39,-.02,-.59)} ,'#101923',.045);L([[-.53,-.51],[-.23,-.69],[.10,-.71]],trim,.035)};
 const highneck=(c)=>P([[-.68,.02],[-.45,-.12],[-.20,.04],[.18,.09],[.53,.18],[.54,.34],[-.48,.22]],c);
 const strap=(c)=>{P([[-.52,.01],[-.37,-.07],[.19,.69],[.02,.76]],c);R(-.14,.30,.18,.17,'#263039')};
 switch(p.char){
 case 0:jacket('#252e36');strap(trim);P([[-.72,-.50],[-.45,-.76],[.20,-.75],[.45,-.57],[-.25,-.57],[-.58,-.32]],'#252d36');break;
 case 1:jacket('#2f303e',.78);highneck('#262734');L([[-.28,.23],[-.13,.72]],trim,.065);break;
 case 2:jacket('#d7dfdb');P([[-.60,.22],[-.37,.11],[-.22,.34],[-.43,.62]],'#7e9392');R(-.06,.44,.35,.15,trim);break;
 case 3:jacket('#293830');highneck('#26332d');R(-.40,.48,.26,.19,trim);break;
 case 4:jacket('#2d3c48');P([[-.71,-.53],[-.43,-.76],[.18,-.72],[.39,-.60],[-.17,-.60],[-.60,-.30]],'#273843');R(-.33,.14,.28,.15,trim);break;
 case 5:jacket('#414b53');P([[-.61,.11],[-.36,-.02],[.30,.17],[.67,.27],[.47,.62],[-.33,.69]],'#76828a');L([[-.40,.34],[.46,.42]],'#3b4850',.065);break;
 case 6:jacket('#302f31');P([[-.60,.08],[-.34,.16],[-.15,.72],[-.37,.72]],'#6a4e40');L([[-.32,.19],[-.10,.68]],trim,.07);break;
 case 7:hood('#262731');jacket('#252732');highneck('#3e384a');L([[-.59,.29],[-.12,.49]],trim,.055);break;
 case 8:jacket('#273b45');P([[-.64,-.43],[-.40,-.74],[.10,-.78],[.31,-.65],[-.27,-.56]],'#29404b');L([[-.52,.18],[-.26,.42],[-.05,.48]],trim,.08);break;
 case 9:hood('#343b32');jacket('#41483d');strap(trim);break;
 case 10:jacket('#302b34',.79);highneck('#3e3039');L([[-.29,.27],[-.14,.73]],trim,.075);break;
 case 11:jacket('#34454e');P([[-.69,.03],[-.44,-.02],[-.04,.23],[-.29,.68],[-.53,.57]],'#617c85');L([[-.39,.12],[-.18,.29]],trim,.06);break;
 case 12:hood('#343e33');jacket('#3a4437');strap('#a1ac83');break;
 }
}
// Front and rear patterns are actual clothing geometry. Diagonal view blends
// compressed side panels with these patterns, never rotates a face or adds a badge.
function axialCostume(g,p,base,trim,front){
 const P=(pts,c,edge='#101923')=>gearPanel(g,pts,c,edge),L=(pts,c,w)=>gearLine(g,pts,c,w),R=(x,y,w,h,c)=>gearRect(g,x,y,w,h,c);
 const coats=['#252e36','#2f303e','#d7dfdb','#293830','#2d3c48','#414b53','#302f31','#252732','#273b45','#41483d','#302b34','#34454e','#3a4437','#304b64','#744137','#574675','#59483d','#493653','#42716f'];
 const c=coats[p.char],hood=[7,9,12].includes(p.char),high=[1,3,7,10].includes(p.char);
 if(hood){creatureCurve(g,'#252e34',g=>{g.moveTo(-.73,-.13);g.quadraticCurveTo(-.87,-.79,0,-.84);g.quadraticCurveTo(.87,-.79,.73,-.13);g.lineTo(.49,-.16);g.quadraticCurveTo(.48,-.64,0,-.65);g.quadraticCurveTo(-.48,-.64,-.49,-.16)});if(!front){R(-.43,-.62,.86,.59,'#30393c');L([[0,-.59],[0,-.12]],'#59646a',.035)}}
 creatureCurve(g,c,g=>{g.moveTo(-.76,.10);g.lineTo(-.47,-.10);g.lineTo(.47,-.10);g.lineTo(.76,.10);g.quadraticCurveTo(.74,.66,.30,.78);g.lineTo(-.30,.78);g.quadraticCurveTo(-.74,.66,-.76,.10)});
 if(front){
   if(high)P([[-.48,-.11],[.48,-.11],[.41,.17],[-.41,.17]],'#262d34');
   if(p.char===5){P([[-.56,.10],[.56,.10],[.48,.59],[-.48,.59]],'#76828a');L([[-.43,.32],[.43,.32]],'#43525a',.065)}
   else if([0,9,12].includes(p.char)){P([[-.50,-.02],[-.33,-.05],[.48,.66],[.30,.72]],trim);R(-.11,.28,.20,.17,'#263039')}
   else{L([[0,.19],[0,.71]],'#202b32',.055);R(.18,.28,.27,.15,trim)}
   if(p.char===2)R(-.48,.25,.24,.23,'#8ca09d');
 }else{
   if([2,3,4,5,6,8,11,12].includes(p.char)){R(-.45,-.04,.90,.66,'#303c43');L([[-.35,.09],[.35,.09]],trim,.065);L([[-.28,.50],[.28,.50]],'#627079',.045)}
   else if(p.char===0||p.char===9){P([[-.55,-.17],[-.34,-.23],[.49,.62],[.30,.70]],'#273239');L([[-.53,-.13],[-.35,-.19]],trim,.065);if(p.char===9)for(let j=0;j<3;j++)L([[-.50+j*.09,-.35],[-.31+j*.09,-.10]],trim,.042)}
   else{L([[-.36,.10],[-.26,.66]],trim,.05);L([[.36,.10],[.26,.66]],'#58626a',.05)}
 }
}
function shadeHex(hex,k){return '#'+[1,3,5].map(i=>Math.round(clamp(parseInt(hex.slice(i,i+2),16)*k,0,255)).toString(16).padStart(2,'0')).join('')}
// Stable top-down silhouette: no costume blending, clipping or sprite switching.
// Individual solid-shell art: no front/side texture cross-fade. Coordinates
// remain inside the existing grip clearance. Gameplay radius is untouched.
const OPERATIVE_ART=[
 {coat:'#303b43',shell:[[-.34,-.79],[.31,-.80],[.65,-.49],[.81,-.13],[.69,.44],[.37,.75],[-.31,.77],[-.65,.49],[-.85,.02],[-.70,-.43]],round:.18,cap:[[-.43,-.34],[-.31,-.67],[.31,-.68],[.48,-.35],[.30,-.15],[-.30,-.15]]},
 {coat:'#373443',shell:[[-.38,-.75],[.38,-.75],[.59,-.52],[.72,-.12],[.64,.48],[.29,.82],[-.29,.82],[-.64,.48],[-.72,-.12],[-.59,-.52]],round:.24,cap:[[-.40,-.25],[-.39,-.54],[-.18,-.73],[.24,-.72],[.43,-.46],[.38,-.23]]},
 {coat:'#b7c9c7',shell:[[-.25,-.79],[.25,-.79],[.57,-.52],[.69,-.12],[.79,.28],[.48,.69],[0,.85],[-.48,.69],[-.79,.28],[-.69,-.12],[-.57,-.52]],round:.25,cap:[[-.45,-.27],[-.30,-.62],[0,-.76],[.30,-.62],[.45,-.27],[0,-.12]]},
 {coat:'#394c3d',shell:[[-.37,-.75],[.37,-.75],[.70,-.45],[.79,-.12],[.79,.35],[.45,.70],[-.45,.70],[-.79,.35],[-.79,-.12],[-.70,-.45]],round:.15,cap:[[-.47,-.31],[-.37,-.65],[.37,-.65],[.47,-.31],[.31,-.12],[-.31,-.12]]},
 {coat:'#344957',shell:[[-.24,-.80],[.35,-.77],[.69,-.41],[.81,.02],[.63,.49],[.31,.75],[-.40,.72],[-.74,.34],[-.76,-.19],[-.54,-.58]],round:.16,cap:[[-.48,-.28],[-.38,-.59],[.25,-.69],[.47,-.42],[.38,-.18],[-.27,-.14]]},
 {coat:'#515e64',shell:[[-.47,-.67],[.47,-.67],[.77,-.43],[.88,-.08],[.80,.35],[.48,.69],[-.48,.69],[-.80,.35],[-.88,-.08],[-.77,-.43]],round:.09,cap:[[-.53,-.26],[-.40,-.61],[.40,-.61],[.53,-.26],[.38,-.12],[-.38,-.12]]},
 {coat:'#4a3934',shell:[[-.33,-.78],[.33,-.78],[.70,-.49],[.83,-.10],[.73,.42],[.38,.74],[-.38,.74],[-.73,.42],[-.83,-.10],[-.70,-.49]],round:.08,cap:[[-.43,-.25],[-.31,-.65],[0,-.74],[.31,-.65],[.43,-.25],[0,-.09]]},
 {coat:'#302b40',shell:[[0,-.86],[.42,-.62],[.64,-.27],[.68,.23],[.41,.65],[0,.81],[-.41,.65],[-.68,.23],[-.64,-.27],[-.42,-.62]],round:.24,cap:[[0,-.79],[.38,-.43],[.40,-.18],[0,-.30],[-.40,-.18],[-.38,-.43]]},
 {coat:'#344f59',shell:[[-.28,-.77],[.28,-.77],[.64,-.50],[.78,-.14],[.67,.39],[.30,.77],[-.30,.77],[-.67,.39],[-.78,-.14],[-.64,-.50]],round:.12,cap:[[-.38,-.29],[-.28,-.66],[.28,-.66],[.38,-.29],[.23,-.14],[-.23,-.14]]},
 {coat:'#4a4c3d',shell:[[-.34,-.72],[.32,-.76],[.62,-.49],[.80,-.05],[.75,.36],[.40,.71],[-.31,.78],[-.65,.47],[-.80,.04],[-.66,-.40]],round:.16,cap:[[-.45,-.25],[-.30,-.62],[.13,-.73],[.43,-.43],[.32,-.18],[-.26,-.13]]},
 {coat:'#49303e',shell:[[-.29,-.79],[.29,-.79],[.60,-.50],[.71,-.12],[.62,.44],[.30,.80],[-.30,.80],[-.62,.44],[-.71,-.12],[-.60,-.50]],round:.16,cap:[[-.40,-.24],[-.28,-.66],[.28,-.66],[.40,-.24],[0,-.10]]},
 {coat:'#435b66',shell:[[-.26,-.81],[.35,-.73],[.72,-.42],[.82,.08],[.55,.57],[.12,.83],[-.48,.66],[-.76,.29],[-.73,-.25],[-.52,-.57]],round:.07,cap:[[-.43,-.29],[-.22,-.70],[.30,-.62],[.46,-.25],[.08,-.11],[-.29,-.15]]},
 {coat:'#45513b',shell:[[-.43,-.69],[.31,-.77],[.59,-.53],[.72,-.16],[.68,.35],[.40,.70],[-.35,.75],[-.70,.43],[-.79,-.08],[-.66,-.45]],round:.24,cap:[[-.48,-.25],[-.39,-.61],[-.02,-.74],[.34,-.59],[.47,-.26],[.24,-.11],[-.28,-.11]]}
,{coat:'#344a5a',shell:[[-.43,-.69],[.31,-.77],[.59,-.53],[.72,-.16],[.68,.35],[.40,.70],[-.35,.75],[-.70,.43],[-.79,-.08],[-.66,-.45]],round:.16,cap:[[-.48,-.25],[-.39,-.61],[0,-.74],[.34,-.69],[.47,-.26],[.24,-.11],[-.28,-.11]]},{coat:'#573b36',shell:[[-.45,-.72],[.45,-.72],[.79,-.4],[.85,-.05],[.74,.42],[.38,.76],[-.38,.76],[-.74,.42],[-.85,-.05],[-.79,-.4]],round:.14,cap:[[-.46,-.25],[-.30,-.65],[.05,-.76],[.36,-.60],[.46,-.25],[.23,-.12],[-.25,-.12]]},{coat:'#51436c',shell:[[-.38,-.75],[.38,-.75],[.64,-.48],[.78,0],[.64,.48],[.3,.8],[-.3,.8],[-.64,.48],[-.78,0],[-.64,-.48]],round:.22,cap:[[-.46,-.27],[-.31,-.65],[0,-.76],[.31,-.65],[.46,-.27],[.23,-.12],[-.23,-.12]]}];
OPERATIVE_ART.push({...OPERATIVE_ART[4],coat:'#59483d'});
OPERATIVE_ART.push({...OPERATIVE_ART[7],coat:'#493653'});
OPERATIVE_ART.push({...OPERATIVE_ART[2],coat:'#42716f'});
OPERATIVE_ART.push({...OPERATIVE_ART[4],coat:'#303d48'});
OPERATIVE_ART.push({...OPERATIVE_ART[10],coat:'#50384d'});
OPERATIVE_ART.push({...OPERATIVE_ART[5],coat:'#4b4c39'});
OPERATIVE_ART.push({...OPERATIVE_ART[5],coat:'#493c35'});
OPERATIVE_ART.push({...OPERATIVE_ART[11],coat:'#314b62'});
OPERATIVE_ART.push({...OPERATIVE_ART[2],coat:'#34574b'});
OPERATIVE_ART.push({...OPERATIVE_ART[9],coat:'#314b40'});
OPERATIVE_ART.push({...OPERATIVE_ART[5],coat:'#513d51'});
OPERATIVE_ART.push({...OPERATIVE_ART[4],coat:'#30495d'});
OPERATIVE_ART[28]={...OPERATIVE_ART[4],coat:"#35596c"};
OPERATIVE_ART[29]={...OPERATIVE_ART[5],coat:"#4a4334"};
OPERATIVE_ART[30]={...OPERATIVE_ART[7],coat:"#344e42"};
OPERATIVE_ART[31]={...OPERATIVE_ART[2],coat:"#795064"};
function costumeProjection(view){return {side:view.x,vertical:view.y,packX:-.56*view.x,packY:-.15*view.y}}
function roundedShell(g,pts,round,fill,edge='#101923',width=.055){
 const lerp=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t];
 creatureCurve(g,fill,g=>{for(let n=0;n<pts.length;n++){let a=pts[n],b=lerp(a,pts[(n+pts.length-1)%pts.length],round),c=lerp(a,pts[(n+1)%pts.length],round);if(n===0)g.moveTo(...b);else g.lineTo(...b);g.quadraticCurveTo(...a,...c)}},edge,width);
}
function artGradient(g,c,bright=1.30,dark=.72){const a=g.createLinearGradient(-.56,-.65,.59,.78);a.addColorStop(0,shadeHex(c,bright));a.addColorStop(.48,c);a.addColorStop(1,shadeHex(c,dark));return a}
function drawStableCostume(g,p,base,trim,v){
 const ch=p.char,A=OPERATIVE_ART[ch],c=A.coat,metal=shadeHex(c,1.38),dark=shadeHex(c,.68),light=shadeHex(trim,1.26),fine=renderQuality!=='low';
 const P=(pts,col,edge='#101923')=>gearPanel(g,pts,col,edge),L=(pts,col,w=.035)=>gearLine(g,pts,col,w),R=(x,y,w,h,col,edge='#101923')=>gearRect(g,x,y,w,h,col,edge),D=(x,y,r,col)=>emblemDisk(g,x,y,r,col,'#101923',.035);
 // Opaque layered chest structure, individual shell silhouette and material.
 P([[-.64,.05],[-.39,-.14],[.37,-.14],[.64,.05],[.54,.46],[.26,.65],[-.26,.65],[-.54,.46]],artGradient(g,c,1.22,.77));
 const plate=(x,y,w,h)=>R(x,y,w,h,metal);
 const slit=(x,y,w)=>L([[x,y],[x+w,y]],light,.032);
 if(ch===32){for(let i=0;i<4;i++)R(-.33+i*.16,.12,.11,.33,i%2?metal:trim);P([[-.66,-.10],[-.40,-.19],[-.27,.20],[-.59,.36]],metal);R(.29,.04,.28,.45,dark);slit(.33,.15,.18)}if(ch===33){for(const d of [-1,1])P([[d*.66,-.20],[d*.38,-.26],[d*.20,.05],[d*.45,.35],[d*.67,.19]],metal);D(0,.32,.21,dark);D(0,.32,.13,trim)}if(ch===34){for(let j=0;j<3;j++)P([[-.46+j*.25,.12],[-.26+j*.25,.05],[-.12+j*.25,.38],[-.32+j*.25,.45]],j===2?trim:metal);L([[-.42,.48],[0,.62],[.42,.48]],light)}if(ch===35){P([[-.52,-.04],[0,.16],[.52,-.04],[.35,.57],[0,.72],[-.35,.57]],metal);D(0,.25,.19,dark);D(0,.25,.10,trim);L([[-.28,.43],[0,.51],[.28,.43]],light)}
 switch(ch){
 case 0:P([[-.74,-.09],[-.45,-.27],[-.27,-.04],[-.42,.28],[-.70,.19]],metal);P([[-.39,.05],[-.24,-.02],[.40,.47],[.22,.57]],trim);R(-.09,.27,.19,.13,dark);L([[.37,.04],[.52,.17],[.47,.34]],metal);break;
 case 1:P([[-.48,-.13],[-.12,.03],[-.20,.62],[-.52,.45]],dark);P([[.48,-.13],[.12,.03],[.20,.62],[.52,.45]],metal);D(.05,.30,.18,dark);D(.05,.30,.115,trim);L([[.05,.22],[.05,.30],[.13,.34]],light,.03);break;
 case 2:P([[-.51,.06],[-.26,-.09],[0,.48],[-.25,.66],[-.51,.39]],'#e0e8df');P([[.51,.06],[.26,-.09],[0,.48],[.25,.66],[.51,.39]],'#9dafad');P([[0,.06],[.15,.26],[0,.46],[-.15,.26]],trim);slit(-.43,.23,.12);slit(.30,.23,.12);break;
 case 3:for(const d of [-1,1]){R(d*.39-.11,.03,.22,.45,dark);R(d*.39-.07,.12,.14,.29,trim);slit(d*.39-.06,.22,.12)}R(-.16,.09,.32,.23,metal);L([[-.25,.44],[0,.55],[.25,.44]],trim);break;
 case 4:P([[-.58,.04],[-.26,-.11],[.23,.05],[.06,.46],[-.46,.40]],metal);R(.18,.02,.32,.28,dark);D(.34,.16,.09,trim);L([[-.39,.14],[-.14,.14],[-.04,.28]],trim);slit(-.23,.49,.30);break;
 case 5:for(const d of [-1,1]){P([[d*.77,-.15],[d*.48,-.23],[d*.33,.04],[d*.44,.43],[d*.72,.26]],metal);R(d*.51-.10,.04,.20,.23,dark)}P([[-.28,.04],[.28,.04],[.25,.41],[0,.58],[-.25,.41]],'#818e91');R(-.19,.18,.38,.14,dark);slit(-.12,.25,.24);break;
 case 6:for(const d of [-1,1]){P([[d*.68,-.10],[d*.34,-.17],[d*.20,.08],[d*.42,.39],[d*.66,.26]],metal);for(let k=0;k<3;k++)L([[d*(.36+k*.055),.04],[d*(.30+k*.07),.22]],trim,.042)}P([[0,.03],[.15,.26],[0,.52],[-.15,.26]],dark);L([[0,.12],[.04,.23],[-.02,.39]],light,.045);break;
 case 7:P([[-.54,.04],[-.18,-.16],[.36,.08],[.25,.23],[-.44,.20]],metal);P([[-.46,.21],[.31,.12],[.51,.33],[.25,.59],[-.23,.61]],dark);L([[-.39,.32],[-.08,.29],[.25,.46]],trim,.04);break;
 case 8:for(const d of [-1,1]){P([[d*.65,.02],[d*.36,-.14],[d*.26,.16],[d*.44,.48],[d*.60,.27]],metal);R(d*.43-.075,.08,.15,.28,dark);slit(d*.43-.055,.16,.11)}P([[.03,.03],[-.15,.31],[0,.28],[-.03,.53],[.20,.20],[.06,.22]],trim);break;
 case 9:P([[-.62,.03],[-.23,-.14],[.42,.44],[.29,.57]],metal);for(let k=0;k<3;k++)R(-.45+k*.16,.38,.14,.20,k%2?trim:dark);R(.23,.08,.26,.29,dark);slit(.28,.17,.15);break;
 case 10:P([[-.57,-.01],[-.22,-.16],[0,.32],[-.26,.63],[-.52,.38]],metal);P([[.57,-.01],[.22,-.16],[0,.32],[.26,.63],[.52,.38]],dark);P([[0,.06],[.17,.27],[0,.51],[-.17,.27]],trim);L([[0,.12],[0,.38]],light,.04);break;
 case 11:P([[-.67,.02],[-.32,-.16],[.08,.10],[-.12,.38],[-.51,.35]],'#7896a2');P([[.12,.02],[.55,-.05],[.62,.24],[.27,.57],[-.04,.43]],'#506b7a');P([[-.35,-.05],[-.16,.10],[-.31,.25],[-.49,.12]],trim);L([[.21,.09],[.42,.12],[.22,.35]],light,.035);break;
 case 12:P([[-.63,.04],[-.37,-.15],[.37,.47],[.21,.57]],'#7c8767');for(let k=0;k<3;k++)R(.05+k*.15,.10,.13,.28,k%2?metal:dark);P([[-.51,.27],[-.28,.30],[-.20,.47],[-.43,.54]],dark);slit(.13,.48,.22);break;
 }
 // A single crown plate moves continuously in the direction of the body.
 // It never changes opacity or collapses edge-on.
 g.save();g.translate(v.side*.105,v.vertical*.065);roundedShell(g,A.cap,.13,artGradient(g,base,1.42,.82),'#14202a',.045);
 L([[-.23,-.45],[-.12,-.53],[.20,-.53]],shadeHex(base,1.50),.035);
 const x=v.side*.21,y=-.34+v.vertical*.11;
 R(x-.085,y-.045,.17,.09,dark);L([[x-.047,y],[x+.047,y]],trim,.04);
 g.restore();
 // Small hard-surface fittings; low quality retains the unique major plates.
 if(fine){for(const d of [-1,1]){D(d*.45,.48,.034,metal);L([[d*.37,.57],[d*.22,.63]],shadeHex(c,1.42),.025)}}
}
// Readability pass: explicit head, collar, torso, shoulders and boots.
// All pieces stay in the existing visual envelope; no gameplay dimensions change.
// Body colors are broad solid materials, not tiny markings or additive glow.
const READABLE_OPERATIVES=[
 // coat, shoulder, helmet, accent, shoulder span, head shape, coat cut
 ['#803c35','#d3a49a','#aeb9c1','#ff846d',.77,'knight','split'],
 ['#594579','#ba9760','#d8ba86','#f1ce80',.62,'round','long'],
 ['#d7e6df','#92c9b8','#eef5e8','#40bda2',.73,'crown','robe'],
 ['#526a32','#91b45e','#a6bb83','#c2ed76',.75,'mask','tanks'],
 ['#365c83','#78b3d9','#94b2d0','#a4dcff',.66,'sensor','vest'],
 ['#697b85','#c5cfd0','#b5c4c9','#e9d8b1',.89,'heavy','armor'],
 ['#a64c28','#e2a25d','#7a4b36','#ffc46f',.84,'forge','armor'],
 ['#49365e','#8c77bc','#776193','#d5baff',.58,'hood','split'],
 ['#246d83','#82d4df','#88c7d2','#c1faff',.73,'crest','vest'],
 ['#806137','#d0af6c','#a68d5b','#ffe0a1',.74,'hood','tanks'],
 ['#91354e','#db839b','#c27e97','#ffb0c7',.62,'crown','long'],
 ['#557d91','#b5e6f0','#c6e8ee','#e5ffff',.69,'facet','robe'],
 ['#636a45','#b6c396','#a3ad8b','#ead9a5',.65,'cap','vest']
,['#304b64','#a2c7d9','#9cb7cc','#82ddff',.76,'heavy','tanks'],['#744137','#c4aa9b','#c9a18c','#ffad76',.85,'forge','armor'],['#574675','#c1b4dc','#d5c9ef','#bda4ff',.69,'facet','robe']];
READABLE_OPERATIVES.push(['#59483d','#c4a888','#bcb7a5','#edab79',.79,'cap','vest']);
READABLE_OPERATIVES.push(['#493653','#aca0c1','#9e8eb3','#bea3e9',.65,'hood','split']);
READABLE_OPERATIVES.push(['#42716f','#d5e3d9','#c4d9d4','#83d9c8',.64,'facet','robe']);
READABLE_OPERATIVES.push(['#303d48','#d9c0a4','#9ba8ad','#f2be78',.78,'cap','vest']);
READABLE_OPERATIVES.push(['#50384d','#e8c6cf','#a881ac','#ef9bc5',.70,'facet','robe']);
READABLE_OPERATIVES.push(['#4b4c39','#d4bd94','#a5aba1','#d6a76a',.90,'helmet','plate']);
READABLE_OPERATIVES.push(['#34424b','#e5ab78','#77848c','#e0ae82',.95,'helmet','plate']);
READABLE_OPERATIVES.push(['#314b62','#a9c0d2','#d2e2ea','#8dc9e9',.73,'facet','robe']);
READABLE_OPERATIVES.push(['#34574b','#d6e5cf','#9bb9a6','#a2d6aa',.69,'facet','robe']);
READABLE_OPERATIVES.push(['#314b40','#b0bdae','#8fa498','#b1d5a5',.74,'sensor','vest']);
READABLE_OPERATIVES.push(['#513d51','#c5b4bd','#aaa4b6','#d7a9cf',.90,'heavy','armor']);
READABLE_OPERATIVES.push(['#30495d','#b8d5e3','#8eacbf','#8fcdf1',.69,'facet','vest']);
READABLE_OPERATIVES[28]=["#35596c","#c1e4ee","#a7d6e5","#80cfe7",0.7,"facet","vest"];
READABLE_OPERATIVES[29]=["#4a4334","#c6b69a","#b8b3a2","#e1b66d",0.96,"heavy","vest"];
READABLE_OPERATIVES[30]=["#344e42","#b3d1ba","#a0bea8","#a8e0a0",0.63,"facet","vest"];
READABLE_OPERATIVES[31]=["#795064","#ead9e1","#edbfd2","#f0a9bd",0.67,"facet","vest"];
const READABLE_HELMETS={
 knight:[[-.33,-.15],[-.27,-.34],[.27,-.34],[.36,-.11],[.30,.22],[0,.33],[-.30,.22]],
 round:[[-.30,-.24],[0,-.36],[.30,-.24],[.36,.05],[.23,.29],[-.23,.29],[-.36,.05]],
 crown:[[-.36,-.14],[-.28,-.36],[-.08,-.26],[0,-.40],[.08,-.26],[.28,-.36],[.36,-.14],[.25,.29],[-.25,.29]],
 mask:[[-.35,-.22],[-.18,-.34],[.22,-.34],[.36,-.17],[.34,.13],[.22,.33],[-.22,.33],[-.34,.13]],
 sensor:[[-.34,-.23],[.22,-.31],[.38,-.13],[.32,.24],[-.30,.28],[-.38,.04]],
 heavy:[[-.43,-.22],[-.30,-.34],[.30,-.34],[.43,-.22],[.43,.17],[.27,.31],[-.27,.31],[-.43,.17]],
 forge:[[-.38,-.17],[-.30,-.37],[.30,-.37],[.38,-.17],[.27,.30],[-.27,.30]],
 hood:[[0,-.43],[.31,-.25],[.40,.05],[.26,.34],[0,.25],[-.26,.34],[-.40,.05],[-.31,-.25]],
 crest:[[-.34,-.17],[-.20,-.34],[.05,-.43],[.30,-.25],[.37,-.03],[.24,.30],[-.25,.30]],
 facet:[[-.37,-.14],[-.12,-.37],[.23,-.30],[.39,.02],[.18,.33],[-.24,.27]],
 cap:[[-.35,-.15],[-.29,-.31],[.29,-.31],[.35,-.15],[.28,.28],[-.28,.28]]
};
// Character choreography is visual only. All weapon grips and muzzle transforms
// still use handRig; internal body articulation does not move the actor origin.
const OPERATIVE_MOTION=[
 // gait, stride, shoulder, head, gesture, release accent
 [1.12,.085,.075,.045,-.18,.78], [ .76,.038,.045,.085,.32,.52],
 [ .86,.035,.065,.05,-.28,.62], [ .94,.065,.045,.035,.12,.88],
 [1.06,.055,.035,.08,-.12,.72], [ .68,.095,.085,.025,.16,.92],
 [ .82,.092,.10,.04,-.24,1], [1.38,.11,.045,.075,.38,.65],
 [1.20,.075,.075,.06,-.30,.84], [1.04,.065,.06,.055,.22,.70],
 [ .88,.044,.075,.07,-.34,.74], [ .92,.042,.085,.085,.30,.63],
 [ .72,.052,.025,.035,.08,1]
,[.63,.065,.035,.025,.05,1.2],[1.35,.095,.10,.04,-.18,1.18],[.88,.05,.06,.05,.24,.85]];
OPERATIVE_MOTION.push([1.02,.078,.06,.04,-.08,1.15]);
OPERATIVE_MOTION.push([1.25,.085,.065,.07,.25,.95]);
OPERATIVE_MOTION.push([.94,.055,.06,.06,.25,.8]);
OPERATIVE_MOTION.push([1.28,.072,.05,.055,-.12,.95]);
OPERATIVE_MOTION.push([.90,.05,.08,.07,.35,.8]);
OPERATIVE_MOTION.push([.84,.085,.095,.04,-.15,1.22]);
OPERATIVE_MOTION.push([.88,.075,.09,.05,-.12,1.18]);
OPERATIVE_MOTION.push([1.1,.06,.07,.07,.22,.88]);
OPERATIVE_MOTION.push([.97,.055,.065,.06,.28,.84]);
OPERATIVE_MOTION.push([1.13,.066,.065,.052,-.22,.92]);
OPERATIVE_MOTION.push([.89,.08,.09,.04,-.19,1.24]);
OPERATIVE_MOTION.push([1.08,.054,.07,.062,.23,.84]);
OPERATIVE_MOTION.push([1.04,.06,.06,.06,.15,.9],[.82,.085,.09,.045,-.18,1.25],[1.28,.08,.055,.07,.22,.88],[.96,.06,.06,.06,.24,.84]);
OPERATIVE_MOTION[36]=[.79,.095,.105,.035,-.18,1.3];OPERATIVE_MOTION[37]=[.84,.052,.038,.045,.12,.86];OPERATIVE_MOTION[38]=[.67,.06,.045,.035,.05,1.14];OPERATIVE_MOTION[39]=[1.26,.09,.055,.07,.28,.95];
function operativeChoreography(p,pose){
 const [gait,stride,shoulder,head,gesture,force]=OPERATIVE_MOTION[p.char]||OPERATIVE_MOTION[0];
 const v=clamp(pose.age||0,0,1),pre=/windup/i.test(pose.phase),post=/release/i.test(pose.phase);
 const smooth=t=>t*t*(3-2*t);
 const charge=pre?smooth(v):post?1-smooth(v):pose.phase==='guard'?.68:pose.phase==='work'?.35:0;
 // Each of the 40 basic-beat profiles now also drives the body/equipment impulse.
 const beat=/^basic/i.test(pose.phase)?ORIGIN_BASIC_BEATS[p.char]:null;
 const decay=beat?1.45+1.6*(1-(beat.hold??.36))+1.25*(1-(beat.sweep??.4)):2.2;
 const impact=post?Math.sin(Math.PI*v)*Math.exp(-decay*v)*force:0;
 const gaitPhase=(p.handTravel??p.moved??0)*1.9*gait,weight=clamp(p.handWalkWeight??(pose.walking?1:0),0,1),walk=Math.sin(gaitPhase)*weight;
 const bob=Math.sin(gaitPhase*2)*.025*weight;
 return {charge,impact,walk,bob,stride,shoulder,head,gesture,force,active:pre||post,pre,post};
}
// Passive equipment feedback. Never read another player's private counters.
// The only public cues are existing HUD-visible focus and mirror ward.
function passiveVisualState(p,own,t,ownTarget=null,trapCount=0){
 if(!p?.alive)return null;
 const timed=x=>Number.isFinite(x)&&x>t;
 const ratio=(n,max)=>Math.max(0,Math.min(1,(Number.isFinite(n)?n:0)/max));
 const state=(kind,value,full=false,slot=-1)=>({kind,value:ratio(value,1),full,slot});
 if(!own){
   if(p.char===0&&timed(p.cairnParryUntil))return state('ward',1,true);
   if(p.char===12&&timed(p.sniperFocusUntil))return state('focus',1,true);
   if(p.char===11&&timed(p.mirrorWard?.until))return state('ward',1,true);
   return null;
 }
 const maxStack=(map,max)=>{let n=0;for(const x of Object.values(map||{}))if(timed(x?.until))n=Math.max(n,Math.min(max,Math.max(0,x.n||0)));return n};
 const hit=((Number.isFinite(p.hit)?Math.floor(p.hit):0)%3+3)%3;
 switch(p.char){
 case 0:return state('combo',timed(p.cairnParryUntil)?1:cairnWeaveReady(p,t)?.8:0,timed(p.cairnParryUntil)||cairnWeaveReady(p,t));
 case 1:{const link=ownTarget&&p.chronoLinks?.[ownTarget.id],ready=!!(link?.until>t);return state('history',ready?Math.min(1,(link.until-t)/5):0,ready,ready?link.k:-1)}
 case 2:{const n=graceCount(p,t);return state('grace',n/3,n===3)}
 case 3:{const n=venomCount(p,ownTarget,t);return state('venom',n/3,n===3)}
 case 4:{const n=maxStack(p.observation,2);return state('observe',n/2,n===2)}
 case 5:return state('structure',ratio(p.structure,100),p.structure>=100);
 case 6:return state('heat',ratio(p.heat,100),p.heat>=100);
 case 7:return state('ambush',timed(p.shadowReady)?1:0,timed(p.shadowReady));
 case 8:{const n=maxStack(p.charges,3);return state('charge',n/3,n===3)}
 case 9:return state('traps',ratio(trapCount,3),trapCount>=3);
 case 10:return state('blood',ratio(p.blood,100),p.blood>=100);
 case 11:{const q=p.mirrorMemory;if(timed(q?.until)&&Number.isInteger(q.k)&&q.k>=0&&q.k<4)return state('record',ratio(q.until-t,10),true,q.k);if(timed(p.mirrorWard?.until))return state('ward',1,true);return null}
 case 21:return state('charge',p.baltheonLong?1:0,!!p.baltheonLong);
 case 20:{const v=sereniaPuppet(p);return state('charge',v?ratio(v.hp,v.max):0,!!v)}
 case 19:{const v=p.cassianAmmo??6;return state('charge',v/6,v===6)}
 case 18:{const v=p.lyreaUntil>t?p.lyreaStacks||0:0;return state('charge',v/2,v>=2)}
 case 17:{const v=p.silkaTensionUntil>t?p.silkaTension||0:0;return state('combo',v/2,v>=2)}
 case 16:{const active=Object.values(p.levianMarks||{}).some(timed);return state('focus',active||timed(p.levianLoadUntil)?1:0,active)}
 case 15:return state('charge',novaOrbs(p).length/2,novaOrbs(p).length===2);
 case 14:return state('combo',razenCount(p)/5,razenCount(p)===5);
 case 13:return state('focus',ratio(p.vesperCharge,100),p.vesperCharge>=100);
 case 12:return state('focus',timed(p.sniperFocusUntil)?1:0,timed(p.sniperFocusUntil));
 case 28:return state('focus',Object.values(p.originMarks||{}).some(timed)?1:0,Object.values(p.originMarks||{}).some(timed));case 29:return state('structure',ratio(p.originPressure,100),p.originPressure>=100);case 30:return state('combo',timed(p.originWind)?1:0,timed(p.originWind));case 31:return state('grace',(p.originLife||0)/2,p.originLife>=2);
 case 32:{const hot=timed(p.waveHeatUntil),n=timed(p.waveStacksUntil)?p.waveStacks||0:0;return state(hot?'heat':'combo',hot?1:n/5,hot||n===5)}case 33:{const n=timed(p.waveStacksUntil)?p.waveStacks||0:0;return state('charge',n/3,n===3)}case 34:return state('charge',(p.waveStacks||0)/3,p.waveStacks>=3);case 35:return state('grace',(p.waveStacks||0)/2,p.waveStacks>=2);
 default:return null;
 }
}
const PASSIVE_PALETTE={combo:'#ff987b',history:'#f4d391',grace:'#a6ffdb',venom:'#bce879',observe:'#9bdaff',structure:'#e6e0c4',heat:'#ff9c49',ambush:'#c8aaff',charge:'#9af5ff',traps:'#f3cc7c',blood:'#ff849d',record:'#c0efff',ward:'#c4e5f0',focus:'#e9f3ae'};
function passiveEquipmentBody(g,p,state){
 if(!state||state.value<=0)return;
 const v=state.value,hot=PASSIVE_PALETTE[state.kind],dark='#17242e',white='#fff3d9';
 const P=(pts,c)=>emblemPath(g,pts,c,dark,.045),L=(pts,c,w=.07)=>emblemLine(g,pts,c,w),R=(x,y,w,h,c)=>gearRect(g,x,y,w,h,c,dark);
 // Equipment-mounted bars and mechanical forms, not extra floating status rings.
 const cell=(x,y,w,h,fill)=>{R(x,y,w,h,dark);if(fill>0)R(x+.025,y+.025,Math.max(.008,(w-.05)*fill),h-.05,hot)};
 const segments=(n,x,y,w,h)=>{const gap=.035,b=(w-gap*(n-1))/n;for(let j=0;j<n;j++)cell(x+j*(b+gap),y,b,h,Math.max(0,Math.min(1,v*n-j)))};
 g.save();
 switch(state.kind){
 case 'combo':segments(2,-.30,.45,.60,.13);if(state.full)L([[-.36,.14],[-.25,.02]],white,.075);break;
 case 'history':{const a=v*TAU-Math.PI/2;g.beginPath();g.arc(0,.30,.17,-Math.PI/2,a);g.strokeStyle=hot;g.lineWidth=.075;g.stroke();break}
 case 'grace':segments(p.char===2?3:2,-.29,.46,.58,.13);if(state.full)L([[-.16,.24],[0,.39],[.16,.24]],white,.075);break;
 case 'venom':segments(3,-.30,.43,.60,.13);if(state.full)for(const d of [-1,1])R(d*.26-.06,.12,.12,.30,hot);break;
 case 'observe':segments(2,-.26,.24,.52,.14);break;
 case 'structure':for(const d of [-1,1]){P([[d*.36,.05],[d*(.36+.18*v),.08],[d*(.36+.15*v),.39],[d*.36,.36]],hot)}segments(4,-.27,.41,.54,.12);break;
 case 'heat':for(const d of [-1,1]){P([[d*.40,-.09],[d*(.40+.20*v),-.12],[d*(.40+.20*v),.14],[d*.40,.16]],'#9a4e2c');L([[d*.46,-.05],[d*.46,.12]],state.full?white:hot,.075)}segments(4,-.27,.43,.54,.14);break;
 case 'ambush':P([[-.36,.15],[.32,.26],[.24,.39],[-.29,.28]],hot);L([[-.24,.43],[.14,.54]],white,.075);break;
 case 'charge':segments(3,-.29,.43,.58,.13);if(state.full)L([[-.19,.12],[0,.26],[.15,.13]],white,.07);break;
 case 'traps':segments(3,-.30,.26,.60,.18);break;
 case 'blood':P([[0,.08],[.18,.30],[0,.52],[-.18,.30]],'#502b3c');P([[0,.30-.19*v],[.145*v,.30],[0,.30+.19*v],[-.145*v,.30]],state.full?white:hot);segments(4,-.27,.57,.54,.12);break;
 case 'record':{const colors=['#8ce5ff','#b4e3a8','#f0ca8d','#f0a9d2'];for(let j=0;j<4;j++)R(-.31+j*.16,.39,.13,.16,j===state.slot?colors[j]:dark);cell(-.30,.57,.60,.11,v);break}
 case 'ward':P([[-.32,.08],[0,.22],[.32,.08],[.22,.36],[0,.50],[-.22,.36]],hot);break;
 case 'focus':L([[-.29,.13],[.29,.13]],hot,.10);P([[.18,.24],[.28,.34],[.18,.44],[.08,.34]],hot);break;
 }
 g.restore();
}
// Rounded subculture silhouette: soft coat shapes, compact head and expressive
// hair/accessories. Keep the original detached-hand weapon rig and radius.
// One faceless circular operative; costume and gear, never facial features.
function roundPart(g,x,y,rx,ry,fill,edge='#18222c',width=.055){
 g.beginPath();g.ellipse(x,y,rx,ry,0,0,TAU);g.fillStyle=fill;g.fill();if(edge){g.strokeStyle=edge;g.lineWidth=width;g.stroke()}
}
// Exact circular silhouettes: one colour field, one readable class emblem,
// one small heading notch, and a compact equipment-status strip.
const CIRCLE_UNIT_RADIUS=.85;
// Individual costume patterns independent of weapon and element.
function circleBodyPattern(g,char,coat,armor,accent){
 const dark=shadeHex(coat,.65),seam=shadeHex(coat,.48),light=shadeHex(armor,1.12);
 const P=(pts,col)=>emblemPath(g,pts,col,seam,.035),L=(pts,col,w=.05)=>emblemLine(g,pts,col,w);
 const D=(x,y,r,col)=>roundPart(g,x,y,r,r,col,seam,.025);
 const R=(x,y,w,h,col)=>P([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],col);
 g.save();g.beginPath();g.arc(0,0,CIRCLE_UNIT_RADIUS-.035,0,Math.PI);g.closePath();g.clip();
 // Compress the authored clothing into the torso without stretching the circle.
 g.translate(0,.38);g.scale(1,.50);
 switch(char){
 case 0:
  P([[-.78,-.43],[-.64,-.63],[.71,.42],[.57,.64]],dark);L([[-.66,-.53],[.63,.53]],armor,.055);P([[-.12,-.07],[.01,-.20],[.16,-.05],[.03,.08]],light);break;
 case 1:
  for(const d of [-1,1]){P([[d*.72,-.66],[d*.20,-.37],[d*.07,.80],[d*.76,.82]],dark);P([[d*.40,-.47],[d*.12,-.24],[d*.27,.17],[d*.58,-.24]],armor)}
  L([[0,-.18],[0,.75]],seam,.04);for(let j=0;j<3;j++)D(.045,.13+j*.21,.043,accent);break;
 case 2:
  for(const d of [-1,1]){P([[d*.43,-.83],[d*.20,-.83],[d*.16,.84],[d*.45,.84]],armor);L([[d*.30,-.68],[d*.29,.68]],light,.05)}break;
 case 3:
  P([[-.85,-.60],[-.31,-.78],[.08,-.29],[-.17,.78],[-.85,.85]],dark);L([[-.31,-.69],[.04,-.25],[-.17,.72]],armor,.065);R(.24,.12,.27,.36,dark);L([[.27,.19],[.47,.19]],accent,.05);break;
 case 4:
  P([[.05,-.85],[.85,-.85],[.85,.43],[.43,.32],[.16,-.08]],dark);P([[-.70,.33],[-.24,.18],[.13,.49],[.08,.83],[-.70,.83]],armor);L([[.17,-.61],[.56,-.21],[.57,.14]],light,.055);break;
 case 5:
  for(let j=0;j<3;j++){const y=-.50+j*.36;P([[-.80,y],[.80,y],[.73,y+.27],[-.73,y+.27]],j===1?dark:armor);L([[-.57,y+.055],[.57,y+.055]],light,.045)}break;
 case 6:
  P([[-.78,-.78],[.78,-.78],[.53,.84],[-.53,.84]],'#483238');for(const x of [-.28,0,.28])L([[x,-.43],[x*.75,.34],[x*.60,.58]],armor,.085);L([[-.60,.51],[-.41,.64]],accent,.06);break;
 case 7:
  P([[-.85,-.51],[.45,-.17],[.72,.15],[-.46,.84],[-.85,.84]],dark);L([[-.76,-.35],[.40,-.05],[-.39,.65]],armor,.07);D(-.47,.46,.065,light);break;
 case 8:
  for(const d of [-1,1]){P([[d*.85,-.70],[d*.41,-.52],[d*.22,.20],[d*.34,.83],[d*.85,.83]],dark);L([[d*.42,-.44],[d*.29,.12],[d*.40,.60]],armor,.085)}break;
 case 9:
  P([[-.73,-.64],[-.58,-.76],[.68,.63],[.54,.77]],dark);P([[.67,-.69],[.79,-.49],[-.65,.68],[-.78,.50]],armor);R(-.13,-.13,.26,.26,light);D(0,0,.06,dark);break;
 case 10:
  P([[-.79,-.69],[-.44,-.75],[0,.22],[.44,-.75],[.79,-.69],[.30,.73],[-.30,.73]],dark);L([[-.44,-.65],[0,.24],[.44,-.65]],armor,.11);L([[-.34,.54],[.34,.54]],accent,.055);break;
 case 11:
  P([[-.83,-.55],[-.25,-.66],[-.08,.03],[-.51,.53],[-.85,.36]],armor);P([[.18,-.76],[.78,-.57],[.83,.17],[.35,.09]],dark);P([[.21,.28],[.81,.20],[.56,.84],[-.14,.84]],armor);L([[-.56,-.35],[-.23,-.40],[-.15,-.12]],light,.045);break;
 case 12:
  P([[-.61,-.79],[-.34,-.79],[-.26,-.29],[.26,-.29],[.34,-.79],[.61,-.79],[.75,.84],[-.75,.84]],dark);for(let j=0;j<3;j++){const x=-.39+j*.27;R(x,.19,.23,.36,armor);L([[x+.025,.28],[x+.205,.28]],seam,.045)}L([[-.63,.01],[.63,.01]],light,.055);break;
 case 13:for(const d of [-1,1]){P([[d*.19,-.72],[d*.66,-.78],[d*.76,.8],[d*.20,.8]],dark);R(d*.38-.10,-.12,.20,.64,armor);L([[d*.38,-.02],[d*.38,.43]],accent,.08)}L([[-.63,.61],[.63,.61]],light,.055);break;
 case 14:P([[-.84,-.70],[-.18,-.72],[-.33,.75],[-.83,.75]],dark);P([[.08,-.62],[.82,-.60],[.82,.72],[.29,.72]],armor);for(let j=0;j<3;j++)L([[.27,.03+j*.22],[.65,.03+j*.22]],accent,.08);break;
 case 15:for(const d of [-1,1]){P([[d*.12,-.7],[d*.73,-.73],[d*.68,.82],[d*.24,.6]],dark);L([[d*.32,-.55],[d*.55,.15],[d*.36,.67]],accent,.065)}D(0,.34,.14,light);break;
 case 16:P([[-.76,-.74],[-.24,-.76],[.64,.54],[.44,.77]],dark);L([[-.57,-.58],[.50,.59]],armor,.12);for(let j=0;j<4;j++){let x=-.56+j*.27;R(x,.18,.19,.48,dark);R(x+.045,.21,.10,.31,accent)}break;
 case 17:P([[-.80,-.55],[-.20,-.75],[.36,-.17],[.16,.84],[-.70,.84]],dark);L([[-.66,-.39],[-.18,-.55],[.24,-.13]],armor,.085);D(.41,.35,.23,armor);D(.41,.35,.14,dark);D(.41,.35,.065,accent);break;
 case 18:for(const d of [-1,1]){P([[d*.69,-.75],[d*.22,-.74],[d*.12,.68],[d*.55,.83]],armor);L([[d*.33,-.62],[d*.24,.31],[d*.43,.67]],accent,.07)}D(0,.08,.19,dark);D(0,.08,.11,accent);break;
 case 19: // gold-lined cropped jacket, cartridge harness
 for(const d of [-1,1]){P([[d*.78,-.76],[d*.38,-.65],[d*.15,-.23],[d*.32,.72],[d*.76,.70]],dark);L([[d*.39,-.57],[d*.19,-.21],[d*.36,.43]],armor,.075)}
 P([[-.61,-.35],[-.44,-.48],[.51,.55],[.35,.70]],dark);for(let j=0;j<4;j++)R(-.42+j*.20,-.29+j*.22,.11,.24,accent);break;
 case 20: // stage coat, scalloped lapels and ribbon
 for(const d of [-1,1]){P([[d*.77,-.70],[d*.33,-.81],[d*.15,-.21],[d*.38,.76],[d*.73,.67]],armor);L([[d*.52,-.55],[d*.29,-.22],[d*.42,.51]],dark,.075)}
 P([[-.28,-.18],[0,-.02],[.28,-.18],[.20,.27],[0,.10],[-.20,.27]],accent);D(0,.06,.068,dark);break;
 case 21: // brass chevrons on olive cuirass
 P([[-.78,-.71],[.78,-.71],[.63,.69],[0,.86],[-.63,.69]],dark);for(let j=0;j<2;j++){let y=-.53+j*.37;P([[-.67,y],[0,y+.23],[.67,y],[.56,y+.22],[0,y+.48],[-.56,y+.22]],armor);L([[-.56,y+.06],[0,y+.27],[.56,y+.06]],light,.055)}break;
 case 22: // vertical shock dampers instead of chevron plates
 P([[-.81,-.70],[.81,-.70],[.66,.80],[-.66,.80]],dark);for(const d of [-1,1]){R(d*.39-.15,-.55,.30,1.12,armor);R(d*.39-.095,-.37,.19,.77,dark);for(let j=0;j<3;j++)L([[d*.39-.095,-.22+j*.23],[d*.39+.095,-.22+j*.23]],accent,.085)}R(-.13,.30,.26,.34,light);break;
 case 23: // diagonal optical coat
 P([[-.82,-.74],[-.27,-.77],[.12,-.10],[-.20,.80],[-.75,.80]],dark);P([[.12,-.71],[.75,-.73],[.70,.80],[.25,.63],[.05,.16]],armor);L([[-.55,-.57],[.10,-.03],[-.17,.61]],accent,.075);P([[.42,-.19],[.59,.05],[.42,.29],[.25,.05]],dark);D(.42,.05,.06,accent);break;
 case 24: // field mantle, cream trim and dispatch satchel
 for(const d of [-1,1]){P([[d*.76,-.74],[d*.26,-.76],[d*.12,-.24],[d*.31,.74],[d*.68,.63]],armor);L([[d*.32,-.60],[d*.23,-.17],[d*.38,.57]],dark,.08)}
 P([[-.47,.15],[.10,.15],[.16,.63],[-.50,.63]],dark);L([[-.43,.31],[.10,.31]],accent,.065);D(-.16,.37,.06,light);break;
 case 32:P([[-.78,-.73],[-.42,-.75],[.67,.62],[.45,.83]],dark);L([[-.58,-.52],[.52,.57]],armor,.12);for(let j=0;j<5;j++){const x=-.57+j*.23;R(x,.10,.17,.54,dark);R(x+.035,.16,.10,.32,accent);L([[x+.03,.51],[x+.14,.51]],light,.04)}D(.45,-.38,.14,armor);D(.45,-.38,.075,accent);break;
 case 33:P([[-.82,-.75],[.82,-.75],[.68,.72],[0,.88],[-.68,.72]],dark);for(const d of [-1,1]){P([[d*.14,-.62],[d*.73,-.48],[d*.67,.09],[d*.28,.22]],armor);L([[d*.25,-.47],[d*.58,-.28],[d*.53,-.01]],light,.065);P([[d*.31,.29],[d*.65,.20],[d*.59,.65],[d*.24,.76]],armor)}D(0,.16,.22,armor);D(0,.16,.14,dark);D(0,.16,.08,accent);break;
 case 34:for(const d of [-1,1]){P([[d*.74,-.76],[d*.22,-.72],[d*.08,-.13],[d*.32,.71],[d*.68,.82]],armor);L([[d*.28,-.54],[d*.17,-.15],[d*.39,.61]],accent,.065)}P([[-.33,.05],[.04,-.06],[.21,.58],[-.16,.68]],dark);P([[-.18,.03],[.17,-.06],[.35,.50],[0,.59]],coat);L([[-.10,.19],[.15,.34]],light,.07);D(0,-.35,.08,accent);break;
 case 35:for(const d of [-1,1]){P([[d*.77,-.74],[d*.24,-.70],[d*.11,-.12],[d*.32,.74],[d*.65,.83]],armor);L([[d*.41,-.52],[d*.22,-.10],[d*.41,.62]],accent,.07)}P([[0,-.44],[.20,-.02],[0,.38],[-.20,-.02]],dark);D(0,-.02,.105,accent);L([[-.39,.55],[0,.71],[.39,.55]],light,.07);break;
 }
 g.restore();
}
// Small character-specific costume silhouettes; the core remains an exact circle.
function identitySilhouette(g,char,armor,accent,coat){
 const v=OPERATIVE_IDENTITIES[char],span=v.span,dark=shadeHex(coat,.64),mid=shadeHex(armor,.81),light=shadeHex(armor,1.18),edge='#14212b';
 const P=(pts,c)=>emblemPath(g,pts,c,edge,.045),L=(pts,c,w=.045)=>emblemLine(g,pts,c,w);
 const D=(x,y,r,c)=>roundPart(g,x,y,r,r,c,edge,.032);
 const shoulder=(d,x,y)=>[d*x,y];
 const curve=(d,h=.86,w=.64)=>{g.beginPath();g.moveTo(d*.22,.15);g.quadraticCurveTo(d*(w+.16),.40,d*w,h);g.quadraticCurveTo(d*.29,h+.12,d*.12,.70);g.closePath();g.fillStyle=artGradient(g,coat,1.14,.68);g.fill();g.strokeStyle=edge;g.lineWidth=.045;g.stroke();L([[d*.40,.44],[d*(w-.03),h-.08],[d*.29,h+.02]],accent,.037)};
 g.save();
 switch(v.shape){
 case 'plate':case 'heavy':case 'forge':
  for(const d of [-1,1]){P([shoulder(d,.53,-.27),shoulder(d,span-.10,-.35),shoulder(d,span+.13,-.12),shoulder(d,span+.10,.22),shoulder(d,.62,.45)],mid);P([shoulder(d,.64,-.18),shoulder(d,span+.08,-.10),shoulder(d,span+.02,.13),shoulder(d,.65,.20)],armor);L([shoulder(d,.69,-.12),shoulder(d,span-.02,-.06)],light,.055);if(v.shape==='heavy'){P([shoulder(d,.64,.21),shoulder(d,span+.05,.14),shoulder(d,span-.03,.37),shoulder(d,.70,.48)],dark)}else if(v.shape==='forge')L([shoulder(d,.74,.21),shoulder(d,span-.01,.33)],accent,.07)}
  if(v.shape==='plate')curve(-1,.93,.78);if(char===21){for(const d of [-1,1]){P([[d*.75,-.30],[d*1.06,-.43],[d*1.13,-.16],[d*.83,.02]],armor);L([[d*.84,-.27],[d*1.04,-.30]],accent,.07)}}if(char===22){for(const d of [-1,1]){P([[d*.79,-.21],[d*1.09,-.20],[d*1.12,.40],[d*.91,.47],[d*.82,.23]],dark);for(let j=0;j<3;j++)L([[d*.94,.02+j*.12],[d*1.08,.02+j*.12]],accent,.075)}}break;
 case 'pack':case 'optic':case 'rail':
  for(const d of [-1,1]){const w=span+(v.shape==='rail'&&d===-1?.15:.02);P([shoulder(d,.61,-.21),shoulder(d,w,-.17),shoulder(d,w+.13,.15),shoulder(d,w+.10,.49),shoulder(d,.64,.56)],dark);P([shoulder(d,w-.08,-.08),shoulder(d,w+.09,.02),shoulder(d,w+.08,.31),shoulder(d,w-.07,.37)],mid);L([shoulder(d,w+.02,.05),shoulder(d,w+.01,.28)],accent,.07);if(v.shape==='pack'){D(d*(w+.02),.43,.075,armor)}}
  break;
 case 'harness':for(const d of [-1,1]){const w=span+(d===1?.13:0);P([shoulder(d,.49,-.17),shoulder(d,w,-.25),shoulder(d,w+.10,.08),shoulder(d,.62,.35)],mid);L([shoulder(d,.58,-.11),shoulder(d,w+.05,.04)],light,.045)}if(char===9){D(-.86,.34,.12,mid);D(-.86,.34,.06,accent)}break;
 case 'tailcoat':curve(-1,.92,.72);curve(1,.88,.69);for(const d of [-1,1])P([shoulder(d,.53,-.22),shoulder(d,span,-.20),shoulder(d,span+.08,.02),shoulder(d,.56,.26)],mid);break;
 case 'shadow':curve(char===17?-1:1,.99,.76);P([[-.73,-.16],[-.96,.02],[-.86,.28],[-.59,.35]],dark);if(char===17){D(.83,.38,.13,mid);D(.83,.38,.06,accent)}break;
 case 'mantle':case 'mirror':case 'orbit':case 'harmony':
  for(const d of [-1,1]){curve(d,v.shape==='harmony'?.99:.89,v.shape==='mirror'?.74:.68);g.beginPath();g.moveTo(d*.49,-.20);g.quadraticCurveTo(d*(span+.21),-.24,d*(span+.13),.06);g.quadraticCurveTo(d*.72,.27,d*.52,.25);g.closePath();g.fillStyle=mid;g.fill();g.strokeStyle=edge;g.lineWidth=.038;g.stroke();if(v.shape==='mirror')P([[d*.83,.02],[d*.96,.14],[d*.83,.28],[d*.73,.14]],armor);if(v.shape==='orbit')D(d*.83,.24,.09,accent);if(v.shape==='harmony')L([[d*.65,.09],[d*.87,.15],[d*.69,.27]],light,.045)}
  break;
 }
 g.restore();
}

function circleCostume(g,char,armor,accent,coat,rear){
 const edge='#14212b',dark=shadeHex(coat,.65),light=shadeHex(armor,1.15);
 const P=(pts,c=armor)=>emblemPath(g,pts,c,edge,.05),L=(pts,c=accent,w=.055)=>emblemLine(g,pts,c,w);
 const D=(x,y,r,c=accent)=>roundPart(g,x,y,r,r,c,edge,.035);
 const gem=(x,y,r)=>P([[x,y-r],[x+r*.7,y],[x,y+r],[x-r*.7,y]],accent);
 g.save();
 if(rear){
  identitySilhouette(g,char,armor,accent,coat);
  g.restore();return;
 }
 // Hats and fittings sit along the rim, away from the central class symbol.
 switch(char){
 case 0:P([[-.49,-.61],[-.29,-.83],[.21,-.86],[.48,-.64],[.31,-.53],[-.31,-.53]],armor);L([[-.24,-.71],[.21,-.74]],light);break;
 case 1:P([[-.46,-.65],[-.37,-1.02],[.25,-1.02],[.38,-.65]],dark);P([[-.58,-.68],[.51,-.68],[.47,-.57],[-.52,-.57]],armor);L([[-.32,-.76],[.29,-.76]],accent,.08);D(.15,-.77,.075);break;
 case 2:P([[-.44,-.63],[-.35,-.91],[-.13,-.73],[0,-1.01],[.13,-.73],[.35,-.91],[.44,-.63]],armor);gem(0,-.72,.10);break;
 case 3:for(const d of [-1,1]){P([[d*.67,-.21],[d*.84,-.18],[d*.87,.26],[d*.68,.33]],armor);L([[d*.76,-.10],[d*.78,.19]],accent,.08)}break;
 case 4:P([[.34,-.72],[.60,-.62],[.74,-.37],[.55,-.32]],armor);D(.56,-.50,.10,dark);D(.56,-.50,.05,accent);break;
 case 5:for(const d of [-1,1]){P([[d*.59,-.48],[d*.84,-.35],[d*.92,-.04],[d*.76,.22],[d*.59,.10]],armor);D(d*.76,-.19,.055,dark)}break;
 case 6:for(const d of [-1,1]){P([[d*.45,-.61],[d*.59,-.90],[d*.72,-.79],[d*.68,-.43]],dark);L([[d*.57,-.74],[d*.64,-.56]],accent,.08)}break;
 case 7:g.beginPath();g.arc(0,0,.83,Math.PI*1.05,Math.PI*1.95);g.strokeStyle=dark;g.lineWidth=.16;g.stroke();L([[-.61,-.51],[-.30,-.76],[.09,-.82]],armor,.045);P([[-.67,.35],[-.45,.44],[-.39,.61],[-.58,.73]],dark);break;
 case 8:for(const d of [-1,1]){P([[d*.39,-.70],[d*.48,-.92],[d*.64,-.88],[d*.69,-.62]],armor);L([[d*.51,-.83],[d*.59,-.68]],accent,.085)}break;
 case 9:P([[-.46,-.64],[-.20,-.90],[.35,-.78],[.58,-.57],[.21,-.58],[-.28,-.54]],armor);D(-.56,.36,.13,dark);D(-.56,.36,.065,armor);break;
 case 10:P([[-.36,-.68],[-.23,-.87],[0,-.70],[.23,-.87],[.36,-.68],[.20,-.55],[-.20,-.55]],dark);gem(0,-.70,.13);break;
 case 11:gem(-.57,-.57,.19);gem(.10,-.82,.17);gem(.58,-.54,.13);break;
 case 12:P([[-.50,-.62],[-.39,-.85],[.20,-.88],[.44,-.69],[.32,-.57],[-.42,-.55]],armor);P([[-.17,-.60],[.64,-.62],[.51,-.49],[-.20,-.49]],dark);L([[-.24,-.76],[.17,-.77]],accent);break;
 case 13:P([[.52,-.58],[.71,-.66],[.83,-.45],[.70,-.27],[.55,-.35]],armor);L([[.68,-.54],[.72,-.38]],accent,.065);L([[-.50,-.71],[-.16,-.79]],light,.05);break;
 case 14:P([[-.43,-.73],[-.17,-.91],[.42,-.80],[.55,-.62],[.24,-.63]],dark);L([[-.18,-.80],[.27,-.74]],accent,.08);break;
 case 15:gem(-.58,-.55,.11);gem(.57,-.56,.15);break;
 case 16:P([[-.60,-.57],[-.43,-.82],[.26,-.86],[.54,-.66],[.27,-.57]],armor);L([[-.30,-.70],[.17,-.72]],accent,.07);break;
 case 17:g.beginPath();g.arc(0,0,.84,Math.PI*1.05,Math.PI*1.95);g.strokeStyle=dark;g.lineWidth=.13;g.stroke();D(-.67,.30,.13,armor);D(-.67,.30,.06,accent);break;
 case 18:for(const d of [-1,1]){L([[d*.48,-.75],[d*.61,-.58],[d*.61,-.40]],light,.06);L([[d*.56,-.72],[d*.70,-.60]],accent,.05);gem(d*.61,-.42,.07)}break;
 case 19:P([[-.53,-.63],[-.32,-.77],[.18,-.80],[.49,-.65],[.26,-.54],[-.44,-.55]],dark);L([[-.34,-.63],[.28,-.66]],accent,.07);break;
 case 20:P([[-.67,-.57],[-.74,-.81],[-.43,-.72],[-.24,-.87],[-.20,-.55]],armor);gem(-.45,-.66,.09);break;
 case 21:P([[-.62,-.62],[-.49,-.88],[-.15,-.92],[0,-.72],[.15,-.92],[.49,-.88],[.62,-.62]],armor);L([[-.46,-.73],[0,-.59],[.46,-.73]],accent,.075);break;
 case 22:P([[-.58,-.57],[-.64,-.79],[-.35,-.94],[.35,-.94],[.64,-.79],[.58,-.57]],dark);for(const d of [-1,1]){P([[d*.39,-.83],[d*.61,-.77],[d*.53,-.55],[d*.33,-.62]],armor);L([[d*.43,-.75],[d*.40,-.63]],accent,.075)}break;
 case 23:gem(.54,-.62,.16);L([[.45,-.72],[.68,-.59]],light,.06);break;
 case 24:P([[-.60,-.60],[-.39,-.85],[.17,-.80],[.46,-.60],[.20,-.53],[-.41,-.53]],armor);P([[-.25,-.72],[.15,-.72],[.15,-.63],[-.25,-.63]],dark);gem(-.05,-.67,.072);break;
 
 }
 g.restore();
}
// Upper semicircle = head. No eyes, mouth, nose, floating head or second circle.
// Hair/helmet silhouettes are character-specific, while the blank face stays clean.
const HALF_HEAD_LOOK=[
 ['#b9c8d0','#647480','helmet'],['#e9c7ae','#78624e','sidepart'],
 ['#f1dcc6','#e2dec6','veil'],['#9eaa72','#465d40','respirator'],
 ['#e4c6ad','#597793','swept'],['#aab8c0','#526875','heavy'],
 ['#c28d69','#6e4333','forge'],['#c3b3cf','#4b395f','hood'],
 ['#a9cbd6','#48889a','electrode'],['#e3c7a4','#90724a','fringe'],
 ['#e6bbc7','#933d59','parted'],['#c4e4ee','#769bab','facet'],
 ['#dec9a6','#666d49','crop']
,['#b7c8d6','#486478','heavy'],['#d7b198','#684137','forge'],['#dfccf1','#715e98','facet']];
HALF_HEAD_LOOK.push(['#d8b49a','#584335','crop']);
HALF_HEAD_LOOK.push(['#e0c9dc','#44354e','hood']);
HALF_HEAD_LOOK.push(['#eed7c3','#789c97','swept']);
HALF_HEAD_LOOK.push(['#e0c1a2','#443b38','sidepart']);
HALF_HEAD_LOOK.push(['#edd1c9','#63395c','parted']);
HALF_HEAD_LOOK.push(['#cdbda3','#675d42','helmet']);
HALF_HEAD_LOOK.push(['#d6b8a0','#5c4c43','helmet']);
HALF_HEAD_LOOK.push(['#e6d2c2','#62758b','sidepart']);
HALF_HEAD_LOOK.push(['#eed5c7','#8b5b47','parted']);
HALF_HEAD_LOOK.push(['#d7bf9e','#556a58','swept']);
HALF_HEAD_LOOK.push(['#d6b8a0','#4c364b','forge']);
HALF_HEAD_LOOK.push(['#e9d0c5','#566980','parted']);
// Hair is cosmetic only: the circular body, hurtbox and rigid weapon rig remain unchanged.
const HAIR_STYLES=[
 ['crest',0,0],['sidepart',0,0],['braid',1,.94],
 ['sealed',0,0],['swept',0,0],['helmet',0,0],
 ['shortspike',0,0],['lowtail',-1,.82],['shortlayer',0,0],
 ['ponytail',1,1.03],['twintail',0,.82],['longwave',-1,1.05],['tied',-1,.58]
,['helmet',0,0],['shortspike',0,0],['longwave',1,.95]];
HAIR_STYLES.push(['shortspike',0,0]);
HAIR_STYLES.push(['braid',-1,1.1]);
HAIR_STYLES.push(['longwave',-1,1.05]);
HAIR_STYLES.push(['sidepart',0,0]);
HAIR_STYLES.push(['longwave',1,1.12]);
HAIR_STYLES.push(['crest',0,0]);
HAIR_STYLES.push(['crest',0,0]);
HAIR_STYLES.push(['sidepart',0,0]);
HAIR_STYLES.push(['braid',-1,1.02]);
HAIR_STYLES.push(['swept',0,0]);
HAIR_STYLES.push(['shortspike',0,0]);
HAIR_STYLES.push(['longwave',1,1.08]);
HALF_HEAD_LOOK[28]=["#e4c9b3","#a7d6e5","parted"];
HALF_HEAD_LOOK[29]=["#e4c9b3","#b8b3a2","helmet"];
HALF_HEAD_LOOK[30]=["#e4c9b3","#a0bea8","crop"];
HALF_HEAD_LOOK[31]=["#e4c9b3","#edbfd2","parted"];
HAIR_STYLES[28]=["braid",-1,1.08];
HAIR_STYLES[29]=["crest",0,0];
HAIR_STYLES[30]=["shortspike",0,0];
HAIR_STYLES[31]=["longwave",1,1.12];
const OPERATIVE_IDENTITIES=Object.freeze([{"name":"카이른","gender":"남성","design":"철제 기사 투구·비대칭 견갑·붉은 망토","shape":"plate","span":0.93,"hair":"crest","side":0,"len":0,"head":"helmet"},{"name":"크로벨","gender":"남성","design":"짧은 가르마·높은 목깃·금색 시계 단추","shape":"tailcoat","span":0.77,"hair":"sidepart","side":0,"len":0,"head":"sidepart"},{"name":"엘리시아","gender":"여성","design":"은빛 땋은 머리·성직자 베일·백색 로브","shape":"mantle","span":0.72,"hair":"braid","side":1,"len":0.94,"head":"veil"},{"name":"베르녹","gender":"남성","design":"밀폐형 방독면·넓은 약제통 하네스","shape":"pack","span":0.94,"hair":"sealed","side":0,"len":0,"head":"respirator"},{"name":"오르비스","gender":"남성","design":"올린 청회색 머리·비대칭 관측 장비","shape":"optic","span":0.82,"hair":"swept","side":0,"len":0,"head":"swept"},{"name":"바스티온","gender":"남성","design":"중장갑 투구·가장 넓은 겹견갑","shape":"heavy","span":1.02,"hair":"helmet","side":0,"len":0,"head":"heavy"},{"name":"이그니스","gender":"남성","design":"짧은 불꽃형 머리·내열 견갑","shape":"forge","span":0.98,"hair":"shortspike","side":0,"len":0,"head":"forge"},{"name":"네미아","gender":"여성","design":"짧은 낮은 묶음머리·비대칭 후드·은밀한 코트","shape":"shadow","span":0.66,"hair":"lowtail","side":-1,"len":0.79,"head":"hood"},{"name":"볼테르","gender":"남성","design":"전극형 짧은 머리·절연 견갑","shape":"optic","span":0.87,"hair":"shortlayer","side":0,"len":0,"head":"electrode"},{"name":"아라크네","gender":"여성","design":"높은 포니테일·실타래 브로치·기동형 하네스","shape":"harness","span":0.73,"hair":"ponytail","side":1,"len":1.03,"head":"fringe"},{"name":"카르미아","gender":"여성","design":"적갈색 양갈래·혈정 왕관·긴 코트","shape":"tailcoat","span":0.7,"hair":"twintail","side":0,"len":0.82,"head":"parted"},{"name":"미라젠","gender":"여성","design":"긴 청은색 웨이브·거울 파편 머리장식·층진 로브","shape":"mirror","span":0.71,"hair":"longwave","side":-1,"len":1.05,"head":"facet"},{"name":"세이블","gender":"여성","design":"짧은 묶음머리·저격 모자·비대칭 전술 견갑","shape":"harness","span":0.73,"hair":"tied","side":-1,"len":0.62,"head":"scout"},{"name":"베스퍼","gender":"여성","design":"차가운 은청색 단발·측면 통신기·레일포 방열 장구","shape":"rail","span":0.82,"hair":"bob","side":-1,"len":0.4,"head":"rail"},{"name":"라젠","gender":"남성","design":"짧은 적갈색 머리·두꺼운 충격 방호 견갑","shape":"heavy","span":1,"hair":"shortspike","side":0,"len":0,"head":"forge"},{"name":"노바","gender":"여성","design":"반묶음 긴 머리·천체형 머리핀·별 궤도 망토","shape":"orbit","span":0.7,"hair":"halfup","side":1,"len":0.91,"head":"facet"},{"name":"레비안","gender":"남성","design":"짧은 갈색 머리·탄띠·무거운 산탄총용 숄더패드","shape":"pack","span":0.93,"hair":"shortspike","side":0,"len":0,"head":"crop"},{"name":"실카","gender":"여성","design":"길게 땋은 머리·후드·사슬 릴과 초승달 장식","shape":"shadow","span":0.72,"hair":"braid","side":-1,"len":1.14,"head":"hood"},{"name":"리레아","gender":"여성","design":"높은 번과 길게 흐르는 옆머리·음차 머리핀·공명 로브","shape":"harmony","span":0.67,"hair":"bunwave","side":-1,"len":0.89,"head":"swept"},{"name":"카시안","gender":"남성","design":"검은 가르마 머리·금색 탄띠·짧은 전술 재킷·쌍권총","shape":"harness","span":0.78,"hair":"sidepart","side":0,"len":0,"head":"sidepart"},{"name":"세레니아","gender":"여성","design":"자주색 긴 웨이브·리본형 머리장식·겹쳐진 무대 코트·조종륜","shape":"tailcoat","span":0.7,"hair":"longwave","side":1,"len":1.12,"head":"parted"},{"name":"발테온","gender":"남성","design":"황동 전투 투구·올리브 중장갑·가변 도끼","shape":"heavy","span":0.9,"hair":"crest","side":0,"len":0,"head":"helmet"},{"name":"테르칸","gender":"남성","design":"구리색 완충 장갑·각진 투구·대형 충격 해머","shape":"heavy","span":0.95,"hair":"crest","side":0,"len":0,"head":"helmet"},{"name":"루시엔","gender":"남성","design":"청회색 비대칭 코트·은청색 가르마·쌍면 광학 굴절륜","shape":"tailcoat","span":0.73,"hair":"sidepart","side":0,"len":0,"head":"sidepart"},{"name":"아델리아","gender":"여성","design":"적갈색 옆땋은 머리·녹색 전술 망토·등불형 신호 지팡이","shape":"mantle","span":0.69,"hair":"braid","side":-1,"len":1.02,"head":"parted"},{"name":"에이든","gender":"남성","design":"회녹색 올린 머리·비대칭 관측 견갑·접이식 전술궁","shape":"optic","span":0.74,"hair":"swept","side":0,"len":0,"head":"swept"},{"name":"벨라트","gender":"남성","design":"자회색 짧은 머리·분절 중갑·비대칭 철권추 회수 장치","shape":"heavy","span":0.9,"hair":"shortspike","side":0,"len":0,"head":"forge"},{"name":"이오나","gender":"여성","design":"청회색 긴 웨이브·비대칭 통신 재킷·휴대형 중계기와 날개형 드론","shape":"optic","span":0.69,"hair":"longwave","side":1,"len":1.08,"head":"parted"},{"name":"니베라","gender":"여성","design":"빙청색 땋은 머리·백청색 방한 코트·냉각통이 붙은 소총","shape":"optic","span":0.7,"hair":"braid","side":-1,"len":1.08,"head":"parted"},{"name":"그라비스","gender":"남성","design":"황동 압력계·검은 중장갑·겹판형 방패","shape":"heavy","span":0.96,"hair":"crest","side":0,"len":0,"head":"helmet"},{"name":"제피르","gender":"남성","design":"녹회색 경량 코트·짧은 머리·접이식 이중 칼날","shape":"shadow","span":0.63,"hair":"shortspike","side":0,"len":0,"head":"crop"},{"name":"오렐리아","gender":"여성","design":"장밋빛 긴 웨이브·백색 치료 코트·꽃잎형 광륜","shape":"harmony","span":0.67,"hair":"longwave","side":1,"len":1.12,"head":"parted"},{"name":"카르덴","gender":"남성","design":"황동 탄열 하네스·방열 고글","shape":"optic","span":0.84,"hair":"sidepart","side":0,"len":0,"head":"sidepart"},{"name":"그라비온","gender":"남성","design":"철퇴·철제 견갑","shape":"heavy","span":0.92,"hair":"crest","side":0,"len":0,"head":"helmet"},{"name":"이스벨","gender":"여성","design":"보라색 카드 덱·긴 망토","shape":"mirror","span":0.72,"hair":"longwave","side":1,"len":1.08,"head":"parted"},{"name":"에르시아","gender":"여성","design":"청록 성봉·서약 베일","shape":"mantle","span":0.73,"hair":"braid","side":1,"len":0.95,"head":"veil"},...WAVE10.map(h=>{const [gender,hair,side,len,head,span,shape]=h.identity;return {name:h.name,gender,hair,side,len,head,span,shape,design:h.arm+' · '+h.role}})].map(Object.freeze));
for(let i=0;i<4;i++){const h=WAVE9[i],src=[4,22,11,2][i],base=['#51412e','#624438','#45395f','#295b57'][i];HALF_HEAD_LOOK.push([...HALF_HEAD_LOOK[src]]);HAIR_STYLES.push([...HAIR_STYLES[src]]);READABLE_OPERATIVES.push([base,['#d7bf90','#d0b19c','#d9c7eb','#d4eee6'][i],h.color,h.color,[.84,.92,.72,.73][i],['sensor','plate','facet','light'][i],['pack','armor','robe','mantle'][i]]);}
for(let i=0;i<4;i++){const h=WAVE10[i],src=h.src;HALF_HEAD_LOOK.push([['#d4b5a5','#e3dbcf','#d9d9e5','#e5d2e7'][i],['#46312d','#507b77','#323a61','#59416d'][i],HALF_HEAD_LOOK[src][2]]);HAIR_STYLES.push([...HAIR_STYLES[src]]);READABLE_OPERATIVES.push([h.coat,['#bd9b87','#d2e9df','#a8bce5','#c9b2de'][i],h.color,h.color,.8,'sensor','armor'])}
for(let i=0;i<C.length;i++){const v=OPERATIVE_IDENTITIES[i];if(!v||v.name!==C[i].name)throw Error('Operative identity mismatch '+i);HAIR_STYLES[i]=[v.hair,v.side,v.len];HALF_HEAD_LOOK[i][2]=v.head;READABLE_OPERATIVES[i][4]=v.span;}
HALF_HEAD_LOOK[13][0]='#e1cfd1';HALF_HEAD_LOOK[13][1]='#9db7c8';
// Smooth, bounded left/right projection. Never rotate the head/torso seam.
function hairFacingStep(previous,heading,dt,tau=.10){
 const target=clamp(Math.cos(heading),-1,1);
 if(!Number.isFinite(previous)||!Number.isFinite(dt)||dt<0||dt>.25)return target;
 return target+(previous-target)*Math.exp(-dt/tau);
}
function hairSway(p,pose){
 const a=Number.isFinite(pose.bodyAng)?pose.bodyAng:(pose.ang||0),t=clamp(pose.age||0,0,1);
 const weight=clamp(p.handWalkWeight??(pose.walking?1:0),0,1),travel=Number.isFinite(p.handTravel)?p.handTravel:0;
 const gait=Math.sin(travel*1.45)*weight*.075,action=/release/i.test(pose.phase||'')?Math.sin(Math.PI*t):0;
 const dash=pose.family==='dash'?action:action*.28;
 const face=clamp(Number.isFinite(p.hairFacing)?p.hairFacing:Math.cos(a),-1,1),mode=HAIR_STYLES[p.char]?.[0];
 const flex=mode==='braid'?.58:mode==='tied'?.55:mode==='longwave'?.84:1;
 const vx=Number.isFinite(p.hairMoveX)?p.hairMoveX:Math.cos(a);
 return {face,bend:clamp((-vx*weight*.11-Math.cos(a)*dash*.22+gait)*flex,-.28,.28),lift:(weight*.045+dash*.10)*flex};
}
function drawRearHair(g,p,pose,accent){
 const [mode,side,len]=HAIR_STYLES[p.char];if(!len)return;
 const hair=HALF_HEAD_LOOK[p.char][1],dark=shadeHex(hair,.68),light=shadeHex(hair,1.28),edge='#15212c',m=hairSway(p,pose);
 const line=(pts,c,w)=>emblemLine(g,pts,c,w);
 const disk=(x,y,r,c)=>roundPart(g,x,y,r,r,c,edge,.03);
 const sides=mode==='twintail'||mode==='bob'?[-1,1]:[side];
 g.save();if(mode==='bunwave'){const x=-m.face*.46,y=-.86;roundPart(g,x,y,.23,.21,hair,edge,.045);roundPart(g,x,y,.13,.11,light,edge,.025);disk(x+.17,y+.04,.065,accent)}
 for(const d of sides){
  // Anchor near the back of the head; the tip flexes, never the attachment.
  const twin=mode==='twintail'||mode==='bob',back=-m.face,neutral=d*(1-Math.abs(back));
  const root={x:twin?d*.46+back*.10:back*.43+neutral*.20,y:-.46};
  const end={x:(twin?d*.80+back*.23:back*.94+neutral*.28)+m.bend*(twin?1+d*.15:1),y:-.40+len-m.lift};
  const mid={x:(twin?d*.88+back*.15:back*.94+neutral*.24)+m.bend*.35,y:-.37+len*.45};
  const at=t=>({x:(1-t)*(1-t)*root.x+2*(1-t)*t*mid.x+t*t*end.x,y:(1-t)*(1-t)*root.y+2*(1-t)*t*mid.y+t*t*end.y});
  if(mode==='braid'){
   // Interwoven alternating segments, tapered and tied at the end.
   for(let j=0;j<7;j++){
    const t=j/7+.055,q=at(t),a=at(Math.min(1,t+.035)),ang=Math.atan2(a.y-q.y,a.x-q.x);
    const w=.135*(1-.36*t);
    g.save();g.translate(q.x,q.y);g.rotate(ang+(j%2?.35:-.35));
    roundPart(g,0,0,w*1.20,w,j%2?hair:shadeHex(hair,.91),edge,.033);
    line([[-w*.58,-w*.28],[w*.18,-w*.50]],light,.028);g.restore();
   }
   disk(end.x,end.y,.075,accent);const tip=at(.96);
   emblemPath(g,[[tip.x-.07,tip.y],[tip.x+.07,tip.y],[end.x+d*.04,end.y+.16]],hair,edge,.025);
  }else{
   const wide=['longwave','halfup','bunwave'].includes(mode)?.23:mode==='bob'?.18:mode==='twintail'?.15:mode==='tied'?.12:.18;
   // Smooth layered locks, with darker outer silhouette and a thin strand highlight.
   g.beginPath();g.moveTo(root.x-d*.06,root.y);
   g.bezierCurveTo(mid.x-d*wide,mid.y-.20,end.x-d*wide,end.y-.13,end.x-d*.03,end.y+.13);
   g.bezierCurveTo(end.x+d*wide,end.y-.03,mid.x+d*wide,mid.y+.12,root.x+d*.13,root.y-.09);
   g.closePath();g.fillStyle=artGradient(g,hair,1.16,.77);g.fill();g.strokeStyle=edge;g.lineWidth=.045;g.stroke();
   const a=at(.37),b=at(.68);g.beginPath();g.moveTo(a.x+d*.045,a.y-.08);g.quadraticCurveTo(b.x+d*.065,b.y,end.x+d*.055,end.y-.035);g.strokeStyle=light;g.lineWidth=.036;g.stroke();
   if(['longwave','halfup','bunwave'].includes(mode)){const a=at(.50),b=at(.84);g.beginPath();g.moveTo(a.x-d*.10,a.y);g.quadraticCurveTo(b.x-d*.12,b.y,end.x-d*.07,end.y+.07);g.strokeStyle=dark;g.lineWidth=.045;g.stroke()}
   if(!['longwave','bob'].includes(mode)){const knot=at(.26);disk(knot.x,knot.y,.076,accent)}
  }
 }
 g.restore();
}
function circleHeadPattern(g,char,armor,accent,helmet,heading){
 const [base,hair,kind]=HALF_HEAD_LOOK[char],edge='#15212c',dark=shadeHex(hair,.69),light=shadeHex(hair,1.20);
 const P=(pts,c)=>emblemPath(g,pts,c,edge,.032),L=(pts,c,w=.047)=>emblemLine(g,pts,c,w);
 const D=(x,y,r,c)=>roundPart(g,x,y,r,r,c,edge,.03);
 const dx=Math.cos(heading)*.055;
 g.save();g.beginPath();g.arc(0,0,CIRCLE_UNIT_RADIUS-.033,Math.PI,TAU);g.closePath();g.clip();
 g.fillStyle=artGradient(g,base,1.10,.91);g.fillRect(-.88,-.88,1.76,.88);
 // Slide the fringe and headgear detail within the fixed circular clip.
 // Shear only the painted hair, with the collar and outer circle fixed.
 g.transform(1,0,-Math.cos(heading)*.15,1,Math.cos(heading)*.065,0);
 // Distinct hair/headwear silhouette without facial features.
 switch(kind){
 case 'helmet':
  P([[-.86,-.84],[.86,-.84],[.86,-.23],[.59,-.15],[.44,-.33],[-.44,-.33],[-.59,-.15],[-.86,-.23]],hair);
  L([[dx,-.70],[dx,-.38]],light,.065);break;
 case 'sidepart':
  P([[-.86,-.85],[.86,-.85],[.77,-.43],[.39,-.43],[.11,-.58],[-.17,-.40],[-.57,-.33],[-.78,-.20]],hair);
  L([[-.55,-.47],[-.17,-.66],[.12,-.70]],light,.04);break;
 case 'veil':
  P([[-.85,-.86],[.85,-.86],[.79,-.04],[.60,-.04],[.47,-.43],[.10,-.56],[-.12,-.43],[-.31,-.52],[-.47,-.32],[-.60,-.04],[-.79,-.04]],hair);
  L([[-.58,-.44],[0,-.66],[.58,-.44]],armor,.062);L([[-.37,-.47],[-.15,-.61]],light,.043);break;
 case 'respirator':
  P([[-.85,-.85],[.85,-.85],[.85,-.32],[.57,-.15],[-.57,-.15],[-.85,-.32]],hair);
  P([[-.39,-.05],[-.48,-.24],[-.28,-.38],[.28,-.38],[.48,-.24],[.39,-.05]],dark);
  for(const d of [-1,1]){D(d*.32,-.18,.088,armor);L([[d*.29,-.18],[d*.35,-.18]],accent,.035)}break;
 case 'swept':
  P([[-.85,-.85],[.85,-.85],[.80,-.38],[.47,-.27],[.29,-.49],[-.05,-.31],[-.18,-.54],[-.57,-.38],[-.80,-.15]],hair);
  L([[-.53,-.56],[.04,-.73]],light,.055);break;
 case 'heavy':
  P([[-.85,-.85],[.85,-.85],[.85,-.12],[.55,-.05],[.42,-.32],[-.42,-.32],[-.55,-.05],[-.85,-.12]],hair);
  for(const d of [-1,1])P([[d*.53,-.60],[d*.72,-.48],[d*.71,-.18],[d*.57,-.12]],armor);
  L([[-.31,-.58],[.31,-.58]],light,.09);break;
 case 'forge':
  P([[-.85,-.85],[.85,-.85],[.82,-.33],[.40,-.25],[.30,-.46],[0,-.32],[-.30,-.46],[-.40,-.25],[-.82,-.33]],hair);
  for(const d of [-1,1])L([[d*.52,-.50],[d*.44,-.32]],accent,.065);break;
 case 'hood':
  P([[-.85,-.85],[.85,-.85],[.85,-.02],[.55,-.02],[.43,-.43],[0,-.57],[-.43,-.43],[-.55,-.02],[-.85,-.02]],hair);
  L([[-.48,-.39],[0,-.60],[.48,-.39]],dark,.075);
  P([[-.43,-.42],[-.14,-.50],[-.25,-.19],[-.43,-.27]],shadeHex(hair,1.18));break;
 case 'electrode':
  P([[-.85,-.85],[.85,-.85],[.82,-.35],[.40,-.29],[.28,-.46],[-.28,-.46],[-.40,-.29],[-.82,-.35]],hair);
  L([[-.24,-.64],[.24,-.64]],light,.08);break;
 case 'fringe':
  P([[-.85,-.85],[.85,-.85],[.78,-.32],[.50,-.44],[.18,-.27],[-.07,-.47],[-.38,-.29],[-.78,-.43]],hair);
  L([[-.45,-.55],[-.10,-.66]],light,.045);L([[.31,-.62],[.53,-.49]],dark,.04);break;
 case 'parted':
  P([[-.85,-.85],[.85,-.85],[.78,-.05],[.58,-.05],[.45,-.45],[.08,-.62],[-.27,-.41],[-.58,-.05],[-.78,-.05]],hair);
  L([[.08,-.63],[.39,-.48]],light,.055);L([[-.50,-.36],[-.26,-.53]],light,.045);break;
 case 'facet':
  P([[-.85,-.85],[.85,-.85],[.78,-.38],[.35,-.23],[.10,-.51],[-.24,-.26],[-.42,-.45],[-.78,-.23]],hair);
  P([[.32,-.68],[.54,-.48],[.32,-.27],[.14,-.47]],helmet);
  L([[-.53,-.51],[-.25,-.63],[-.04,-.58]],light,.05);break;
 case 'scout':
  P([[-.86,-.85],[.86,-.85],[.78,-.29],[.48,-.35],[.17,-.49],[-.15,-.31],[-.62,-.29],[-.84,-.40]],hair);L([[-.58,-.53],[-.12,-.69],[.32,-.57]],light,.047);break;
 case 'rail':
  P([[-.86,-.85],[.86,-.85],[.79,-.14],[.61,-.16],[.42,-.43],[.04,-.58],[-.37,-.41],[-.61,-.13],[-.80,-.12]],hair);L([[-.54,-.51],[-.14,-.68],[.33,-.58]],light,.055);P([[.54,-.53],[.70,-.50],[.73,-.25],[.58,-.22]],helmet);L([[.63,-.46],[.64,-.29]],accent,.055);break;
 case 'crop':
  P([[-.85,-.85],[.85,-.85],[.83,-.35],[.52,-.31],[.26,-.42],[-.28,-.38],[-.62,-.30],[-.83,-.35]],hair);break;
 }
 if(char===32){P([[-.48,-.55],[-.27,-.73],[.26,-.73],[.50,-.55],[.39,-.39],[-.39,-.39]],shadeHex(armor,.69));for(const d of [-1,1]){D(d*.23+dx,-.56,.12,accent);D(d*.23+dx,-.56,.055,light)}L([[-.46,-.42],[.46,-.42]],edge,.06)}
 if(char===33){P([[-.65,-.50],[-.47,-.78],[-.14,-.86],[0,-.63],[.14,-.86],[.47,-.78],[.65,-.50],[.43,-.35],[.27,-.49],[-.27,-.49],[-.43,-.35]],armor);L([[-.43,-.63],[0,-.49],[.43,-.63]],accent,.075)}
 if(char===34){P([[.17+dx,-.75],[.40+dx,-.82],[.56+dx,-.43],[.33+dx,-.38]],armor);L([[.29+dx,-.67],[.44+dx,-.51]],accent,.07);D(-.49,-.42,.075,accent)}
 if(char===35){P([[-.57,-.48],[-.37,-.67],[0,-.80],[.37,-.67],[.57,-.48],[.34,-.51],[0,-.66],[-.34,-.51]],armor);P([[dx,-.76],[dx+.12,-.59],[dx,-.44],[dx-.12,-.59]],accent);L([[-.50,-.43],[-.39,-.27]],light,.06);L([[.50,-.43],[.39,-.27]],light,.06)}
 g.restore();
}
function wave10Costume(g,ch,coat,armor,accent,heading){
 const P=(pts,c)=>emblemPath(g,pts,c,'#15212c',.034),L=(pts,c=accent,w=.05)=>emblemLine(g,pts,c,w),D=(x,y,r,c)=>roundPart(g,x,y,r,r,c,'#15212c',.025),dark=shadeHex(coat,.60),hot=shadeHex(armor,1.13);
 g.save();g.beginPath();g.arc(0,0,CIRCLE_UNIT_RADIUS-.045,0,Math.PI);g.closePath();g.clip();
 if(ch===36){for(const d of [-1,1]){P([[d*.09,.12],[d*.67,.08],[d*.72,.34],[d*.28,.49]],armor);P([[d*.28,.49],[d*.66,.40],[d*.52,.67],[d*.18,.73]],dark);L([[d*.19,.19],[d*.54,.18],[d*.62,.30]],hot,.052)}for(let j=0;j<3;j++)L([[-.15,.34+j*.12],[.15,.34+j*.12]],accent,.08)}
 if(ch===37){P([[-.71,.10],[-.32,.05],[.03,.36],[-.19,.80],[-.65,.65]],armor);P([[.19,.05],[.62,.10],[.66,.62],[.28,.76],[.11,.36]],dark);for(let j=0;j<3;j++){const x=.23+j*.12;P([[x,.31],[x+.09,.31],[x+.09,.55],[x,.55]],accent)}L([[-.42,.16],[-.17,.39],[-.34,.66]],hot,.07);L([[-.40,.42],[-.19,.42]],accent,.075);L([[-.295,.32],[-.295,.52]],accent,.075)}
 if(ch===38){for(const d of [-1,1]){P([[d*.10,.08],[d*.64,.17],[d*.55,.55],[d*.25,.72],[d*.06,.43]],dark);L([[d*.16,.14],[d*.51,.22],[d*.44,.48]],accent,.08);L([[d*.22,.32],[d*.42,.43]],armor,.07)}D(0,.40,.17,armor);D(0,.40,.115,dark);D(0,.40,.055,accent)}
 if(ch===39){for(const d of [-1,1]){P([[d*.18,.08],[d*.71,.16],[d*.62,.59],[d*.30,.78],[d*.08,.36]],dark);L([[d*.30,.16],[d*.20,.36],[d*.39,.61]],armor,.07);L([[d*.43,.23],[d*.47,.47]],accent,.045)}P([[0,.15],[.17,.38],[0,.66],[-.17,.38]],armor);L([[0,.24],[0,.56]],accent,.075)}
 g.restore();
}
function wave10HeadDetail(g,ch,armor,accent,heading){const d=Math.cos(heading)*.07,P=(pts,c)=>emblemPath(g,pts,c,'#15212c',.035),L=(pts,c,w=.05)=>emblemLine(g,pts,c,w);g.save();g.translate(d,0);if(ch===36){P([[-.40,-.64],[-.28,-.87],[.28,-.87],[.40,-.64],[.28,-.48],[-.28,-.48]],armor);L([[-.24,-.72],[.24,-.72]],accent,.10);for(const z of [-1,1])L([[z*.28,-.57],[z*.36,-.49]],'#f5e9df',.06)}if(ch===37){P([[-.55,-.68],[-.23,-.76],[.03,-.63],[-.14,-.54],[-.51,-.52]],armor);L([[-.45,-.64],[-.22,-.67]],accent,.065)}if(ch===38){P([[.13,-.71],[.46,-.75],[.65,-.53],[.40,-.44],[.14,-.54]],armor);L([[.28,-.61],[.51,-.62]],accent,.09)}if(ch===39){P([[-.53,-.53],[-.37,-.77],[0,-.89],[.37,-.77],[.53,-.53],[.33,-.63],[0,-.74],[-.33,-.63]],armor);L([[-.34,-.65],[0,-.77],[.34,-.65]],accent,.06)}g.restore()}
// Distinct physical silhouette classes; collision and HUD radii stay shared.
function originNonhumanShell(g,p,pose,coat,armor,accent){
 const ch=p.char;if(![11,15,33].includes(ch))return false;
 const ang=Number.isFinite(pose.bodyAng)?pose.bodyAng:pose.ang,edge='#141e2a',e=clamp(pose.energy||0,0,1);
 const poly=(pts,col)=>emblemPath(g,pts,col,edge,.055);
 const line=(pts,col,w=.045)=>emblemLine(g,pts,col,w);
 const disk=(x,y,r,col)=>roundPart(g,x,y,r,r,col,edge,.035);
 g.save();g.rotate(ang);
 if(ch===11){
  // Mirazen: articulated mirror construct, no hair or human collar.
  const pts=[[.87,0],[.37,-.66],[-.38,-.72],[-.83,0],[-.38,.72],[.37,.66]];
  poly(pts,coat);for(const d of [-1,1]){poly([[.70,0],[.32,d*.56],[-.35,d*.58],[-.12,0]],armor);poly([[.27,d*.59],[-.29,d*.85],[-.68,d*.48],[-.34,d*.24]],shadeHex(armor,.78));line([[.12,d*.47],[-.22,d*.53]],accent,.05)}
  poly([[.45,0],[0,-.34],[-.43,0],[0,.34]],'#243c50');poly([[.25,0],[0,-.20],[-.25,0],[0,.20]],accent);
 }else if(ch===15){
  // Nova: stellar core with independent orbiting physical shell segments.
  disk(0,0,.48,'#29213e');disk(0,0,.33,accent);
  g.save();g.rotate((pose.age||0)*e*.65);
  for(let j=0;j<3;j++){g.save();g.rotate(j*TAU/3);const x=.62+e*.10;poly([[x,-.34],[x+.19,-.19],[x+.23,.15],[x,.34],[x-.13,.12],[x-.13,-.12]],armor);line([[x+.05,-.18],[x+.11,0],[x+.05,.18]],accent);g.restore()}
  g.restore();disk(0,0,.12,'#f4edff');
 }else{
  // Graviton: four massive gravity plates surrounding a dark machine core.
  disk(0,0,.52,'#22272d');for(let j=0;j<4;j++){g.save();g.rotate(Math.PI/4+j*TAU/4);const x=.46+e*.08;poly([[x,-.34],[x+.30,-.26],[x+.42,0],[x+.30,.26],[x,.34],[x-.08,.16],[x-.08,-.16]],coat);line([[x+.08,-.20],[x+.25,-.14],[x+.30,0],[x+.25,.14]],armor,.075);g.restore()}
  disk(0,0,.28,armor);disk(0,0,.17,'#271e24');disk(0,0,.085,accent);
 }
 if(pose.hit>0){g.globalAlpha*=pose.hit*.35;disk(0,0,.4,'#fff1d9')}
 g.restore();return true
}
// A6: distinct internal armor panels; circular collision and silhouette unchanged.
function originA6Armor(g,ch,armor,accent){
 if(ch>7)return;g.save();g.beginPath();g.arc(0,0,CIRCLE_UNIT_RADIUS-.095,0,TAU);g.clip();
 const L=(pts,col,w=.027)=>emblemLine(g,pts,col,w),P=(pts,col)=>emblemPath(g,pts,col,'#15232b',.025);
 if(ch===0){for(const d of [-1,1]){P([[d*.15,.27],[d*.49,.17],[d*.67,.32],[d*.44,.55],[d*.23,.44]],shadeHex(armor,.8));L([[d*.25,.31],[d*.44,.24],[d*.56,.32]],accent)}L([[0,.25],[0,.61]],'#c7d1d1',.035)}
 if(ch===1){P([[-.43,.2],[.43,.2],[.32,.62],[0,.73],[-.32,.62]],shadeHex(armor,.76));g.beginPath();g.arc(0,.43,.16,0,TAU);g.strokeStyle=accent;g.lineWidth=.032;g.stroke();for(let i=0;i<8;i++){const a=i*TAU/8;L([[.12*Math.cos(a),.43+.12*Math.sin(a)],[.16*Math.cos(a),.43+.16*Math.sin(a)]],accent,.018)}}
 if(ch===2){for(const d of [-1,1]){P([[d*.1,.25],[d*.36,.15],[d*.59,.30],[d*.25,.63],[d*.12,.49]],shadeHex(armor,1.08));L([[d*.18,.28],[d*.39,.24],[d*.29,.45]],accent,.035)}P([[0,.26],[.11,.43],[0,.61],[-.11,.43]],accent)}
 if(ch===3){for(const d of [-1,1]){P([[d*.19,.22],[d*.48,.19],[d*.57,.49],[d*.29,.62],[d*.16,.49]],shadeHex(armor,.68));for(let i=0;i<3;i++)L([[d*.26,.31+i*.085],[d*.44,.28+i*.085]],accent,.032)}L([[-.16,.60],[0,.68],[.16,.60]],accent,.035)}
 if(ch===4){P([[-.48,.23],[.48,.23],[.28,.63],[-.28,.63]],shadeHex(armor,.78));for(const d of [-1,1]){L([[d*.42,.28],[d*.24,.41],[d*.42,.53]],accent,.035)}g.beginPath();g.arc(0,.43,.14,0,TAU);g.strokeStyle=accent;g.lineWidth=.035;g.stroke()}
 if(ch===5){for(const d of [-1,1]){P([[d*.06,.21],[d*.53,.19],[d*.65,.43],[d*.33,.64],[d*.06,.49]],shadeHex(armor,.72));L([[d*.14,.29],[d*.46,.28],[d*.42,.49]],accent,.04)}}
 if(ch===6){P([[-.42,.18],[.42,.18],[.52,.47],[0,.72],[-.52,.47]],shadeHex(armor,.70));for(let i=-1;i<=1;i++)L([[i*.16,.26],[i*.12,.48],[i*.08,.59]],accent,.042)}
 if(ch===7){for(const d of [-1,1]){P([[d*.12,.2],[d*.56,.27],[d*.43,.57],[d*.21,.64]],shadeHex(armor,.72));L([[d*.43,.3],[d*.29,.44],[d*.38,.55]],accent,.027)}}
 g.restore();
}
function drawToken(g,p,a,r,pose,own){
 const [coat,armor,helmet,accent]=READABLE_OPERATIVES[p.char];
 const radius=CIRCLE_UNIT_RADIUS,sz=r*pose.shrink,heading=Number.isFinite(pose.bodyAng)?pose.bodyAng:pose.ang;
 const edge='#111b26',light=shadeHex(armor,1.14);
 g.save();g.translate(a.x+pose.shiftX,a.y+pose.shiftY);g.scale(sz,sz);g.lineCap='round';g.lineJoin='round';
 if(originNonhumanShell(g,p,pose,coat,armor,accent)){g.restore();return}
 circleCostume(g,p.char,armor,accent,coat,true);
 drawRearHair(g,p,pose,accent);
 // A single arc-defined circle, with identical x/y scale in every stance.
 g.beginPath();g.arc(0,0,radius,0,TAU);g.fillStyle=artGradient(g,coat,1.23,.86);g.fill();g.strokeStyle=edge;g.lineWidth=.076;g.stroke();
 circleBodyPattern(g,p.char,coat,armor,accent);originA6Armor(g,p.char,armor,accent);if(p.char>=36)wave10Costume(g,p.char,coat,armor,accent,heading);
 circleHeadPattern(g,p.char,armor,accent,helmet,heading);if(p.char>=36)wave10HeadDetail(g,p.char,armor,accent,heading);
 // A collar seam divides head and torso, still within the single circle.
 g.save();g.beginPath();g.arc(0,0,radius-.036,0,TAU);g.clip();
 emblemLine(g,[[-.83,0],[.83,0]],edge,.045);
 emblemPath(g,[[-.26,.015],[0,.12],[.26,.015],[.19,.15],[0,.23],[-.19,.15]],armor,edge,.03);
 g.restore();
 // Thin material border, no separate head circle.
 g.beginPath();g.arc(0,0,radius-.071,0,TAU);g.strokeStyle=shadeHex(armor,.88);g.lineWidth=.038;g.stroke();
 g.save();g.translate(Math.cos(heading)*.055,0);circleCostume(g,p.char,armor,accent,coat,false);g.restore();
 // Small static specular highlight, outside the emblem area.
 g.beginPath();g.arc(0,0,radius-.12,Math.PI*1.08,Math.PI*1.37);g.strokeStyle=light;g.lineWidth=.035;g.stroke();
 if(pose.hit>0){g.globalAlpha*=pose.hit*.22;g.beginPath();g.arc(0,0,radius,0,TAU);g.fillStyle='#fff1db';g.fill()}
 g.restore();
}
function drawOperative(p,a,r,pose=operativePose(p,r)){drawToken(ctx,p,a,r,pose,p===me)}
function drawCharacterShadow(p,a,r,pose){
 ctx.save();ctx.translate(a.x+pose.shiftX,a.y+pose.shiftY);ctx.scale(r*pose.shrink,r*pose.shrink);
 ctx.fillStyle='#080e1670';ctx.beginPath();ctx.ellipse(0,.77,.77,.19,0,0,TAU);ctx.fill();ctx.restore();
}
// Character-specific energy accents: purely cosmetic, deterministic, local to
// the visible silhouette. No persistent particles, full-screen flash or hit area.
const MYSTIC_LOOK=[
 ['#e97b6c','#ffe3c7'],['#c9a7ee','#f7e0b4'],['#8be6c9','#f4fff7'],
 ['#a1db74','#e3ffbf'],['#7eb9ee','#dff5ff'],['#d1c8a8','#fff2d6'],
 ['#ff9b50','#fff2b1'],['#ac91df','#dbc5ff'],['#79dfea','#efffff'],
 ['#dabb7a','#ffebbc'],['#dc718e','#ffd3d9'],['#ade4ed','#f6ffff'],
 ['#c5d0b3','#f8efcc']
,['#82ddff','#e7fbff'],['#ffad76','#ffdfc7'],['#bda4ff','#f6eaff']];
MYSTIC_LOOK.push(['#edab79','#ffebce']);
MYSTIC_LOOK.push(['#bea3e9','#f2e6ff']);
MYSTIC_LOOK.push(['#83d9c8','#eefff9']);
MYSTIC_LOOK.push(['#f2be78','#fff0ca'],['#ef9bc5','#ffd5e9']);
MYSTIC_LOOK.push(['#d6a76a','#fff1c8']);
MYSTIC_LOOK.push(['#e0ae82','#fff0d0']);
MYSTIC_LOOK.push(['#8dc9e9','#e8faff']);
MYSTIC_LOOK.push(['#a2d6aa','#efffe9']);
MYSTIC_LOOK.push(['#b1d5a5','#eaffdf']);
MYSTIC_LOOK.push(['#d7a9cf','#fff0f6']);
MYSTIC_LOOK.push(['#8fcdf1','#edfaff']);
MYSTIC_LOOK[28]=["#80cfe7","#f3ffff"];
MYSTIC_LOOK[29]=["#e1b66d","#f3ffff"];
MYSTIC_LOOK[30]=["#a8e0a0","#f3ffff"];
MYSTIC_LOOK[31]=["#f0a9bd","#f3ffff"];
function mysticStrength(p,pose){
 if(!p.alive)return 0;
 // Suppress incidental glow while concealed, even for the owner.
 if(p.shadowVeil>elapsed||p.stance===2||p.cloakUntil>elapsed)return 0;
 const e=clamp(pose.energy||0,0,1);
 return Math.min(1,.24+e*(pose.ult?.66:.42));
}
function mysticLocal(g,p,pose,rig,r,now,strength,layer){
 if(strength<=0)return;
 const [col,hot]=MYSTIC_LOOK[p.char]||[C[p.char]?.color||'#b5ccd0','#ffffff'],t=now*.9+(p.id||0)*.73,beat=.74+.26*Math.sin(t*2.8),side=pose.side||1;
 const vx=rig.main.x/r,vy=rig.main.y/r,ux=rig.off.x/r,uy=rig.off.y/r;
 const tip=rig.weapon?weaponOffset((WEAPON_TIP[rig.style]||0)*rig.sz/32,0,rig.theta,rig.mirror):{x:0,y:0};
 // Close to the grip rather than the distant tip, so idle cues cannot mimic attacks.
 const wx=rig.weapon?rig.weapon.x/r+tip.x/r*.28:vx,wy=rig.weapon?rig.weapon.y/r+tip.y/r*.28:vy;
 const line=(pts,c=col,w=.045)=>emblemLine(g,pts,c,w);
 const dot=(x,y,rad,c=hot)=>emblemDisk(g,x,y,rad,c,null);
 const shard=(x,y,h,w,ang=0,c=col)=>{g.save();g.translate(x,y);g.rotate(ang);emblemPath(g,[[0,-h],[w,0],[0,h],[-w,0]],c,null);g.restore()};
 const arc=(x,y,rad,a,b,w=.045,c=col)=>{g.beginPath();g.arc(x,y,rad,a,b);g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.stroke()};
 g.save();g.globalAlpha*=strength*beat;
 if(layer==='rear'){
   // No ring around the whole actor: only a restrained silhouette-side motif.
   switch(p.char){
   case 0:line([[-side*.73,.28],[-side*.99,.49],[-side*1.19,.52]],col,.05);break;
   case 1:for(let i=0;i<2;i++){let a=t*.55+i*.50+2.1;arc(0,0,.97+i*.10,a,a+.32,.043,i?col:hot)}break;
   case 2:for(let i=0;i<3;i++){let u=(t*.29+i/3)%1;dot(-side*(.78+.17*Math.sin(u*3.14)),.57-u*.78,.034+u*.025,i===1?hot:col)}break;
   case 3:for(let i=0;i<2;i++){let u=(t*.24+i*.5)%1;g.save();g.globalAlpha*=.75*(1-u);dot(-side*(.83+.16*u),.45-u*.55,.07+.06*u,col);g.restore()}break;
   case 4:line([[-side*.98,-.40],[-side*1.10,-.40],[-side*1.10,-.16]],col,.04);line([[-side*1.10,.10],[-side*1.10,.31],[-side*.98,.31]],col,.04);break;
   case 5:line([[-side*.91,-.25],[-side*1.07,-.09],[-side*1.07,.19],[-side*.91,.35]],col,.07);break;
   case 6:for(let i=0;i<3;i++){let u=(t*.44+i/3)%1;shard(-side*(.82+.12*Math.sin(u*4+i)),.58-u*.85,.06+.035*(1-u),.032,side*.30,i===0?hot:col)}break;
   case 7:for(let i=0;i<2;i++){let u=(t*.25+i*.5)%1;g.save();g.globalAlpha*=1-u;line([[-side*.79,.28-u*.3],[-side*(1.06+u*.15),.39-u*.45],[-side*(.97+u*.24),.56-u*.4]],col,.07);g.restore()}break;
   case 8:line([[-side*.91,-.39],[-side*1.06,-.19],[-side*.93,-.13],[-side*1.07,.06]],col,.05);break;
   case 9:line([[-side*.77,.29],[-side*1.10,.50],[-side*.89,.68]],col,.035);dot(-side*1.10,.50,.04);break;
   case 10:shard(-side*.91,.46+.08*Math.sin(t),.12,.048,-side*.18,col);break;
   case 11:shard(-side*.96,-.12+.08*Math.sin(t),.15,.065,side*.4,col);shard(-side*.89,.32,.075,.04,-side*.3,hot);break;
   case 12:line([[-side*.89,.40],[-side*1.09,.40]],col,.036);dot(-side*1.09,.40,.035);break;
   case 13:line([[-side*.88,.15],[-side*1.08,.05],[-side*1.08,.36]],col,.05);dot(-side*1.08,.36,.035);break;
   case 14:for(let j=0;j<2;j++)line([[-side*.80,.14+j*.16],[-side*1.06,.25+j*.16]],col,.055);break;
   case 15:for(let j=0;j<2;j++)arc(0,0,.96+j*.12,t+j*.6,t+j*.6+.48,.035,col);break;
   case 16:for(let j=0;j<2;j++)dot(-side*(.86+j*.13),.35+j*.10,.035,col);break;
   case 17:for(let j=0;j<3;j++)arc(-side*(.83+.10*j),.22+j*.13,.055,0,TAU,.026,col);break;
   case 18:for(let j=0;j<2;j++)arc(-side*.82,.30,.15+j*.12,1.2,4.5,.034,col);break;
   }
 }else{
   // The visible coat accent is below the blank face, never a central badge.
   const view=bodyView(Number.isFinite(pose.bodyAng)?pose.bodyAng:pose.ang);
   const cx=side*(.18+.25*view.sideWeight),cy=.42;
   g.save();g.globalAlpha*=.85;line([[cx,cy-.07],[cx+side*.13,cy+.06]],col,.10);line([[cx,cy-.07],[cx+side*.13,cy+.06]],hot,.032);g.restore();
   switch(p.char){
   case 0:line([[wx-side*.13,wy+.08],[wx+side*.18,wy-.03]],col,.065);break;
   case 1:arc(ux,uy,.23,t,t+.80,.035,hot);dot(ux+.22*Math.cos(t),uy+.22*Math.sin(t),.04,col);break;
   case 2:shard(wx,wy,.12,.045,.20,hot);dot(wx+.17,wy-.09,.038,col);break;
   case 3:dot(wx-.05,wy,.068,col);dot(wx+.09,wy-.08,.036,hot);break;
   case 4:line([[wx-.14,wy-.14],[wx+.12,wy-.14]],hot,.035);dot(wx+.12,wy-.14,.045,col);break;
   case 5:line([[vx-.12,vy-.12],[vx+.12,vy-.12]],col,.05);break;
   case 6:shard(wx,wy-.11,.11,.055,-.28,hot);break;
   case 7:line([[vx-.15,vy+.11],[vx+.03,vy+.17]],col,.04);break;
   case 8:line([[wx-.14,wy+.03],[wx-.04,wy-.10],[wx+.01,wy+.04],[wx+.16,wy-.08]],hot,.045);break;
   case 9:line([[vx,vy],[wx,wy]],col,.027);dot(wx,wy,.043);break;
   case 10:shard(ux,uy-.14,.12,.065,Math.sin(t)*.20,col);break;
   case 11:shard(wx,wy,.105,.048,.55,hot);break;
   case 12:line([[wx-.12,wy],[wx+.14,wy]],hot,.04);break;
   case 13:line([[wx-.16,wy-.05],[wx+.16,wy-.05]],hot,.04);dot(wx,wy,.045,col);break;
   case 14:for(const pt of [[vx,vy],[ux,uy]])arc(pt[0],pt[1],.15,t,t+1.1,.045,col);break;
   case 15:arc(wx,wy,.20,t,t+1.4,.04,hot);break;
   case 16:line([[wx-.10,wy-.08],[wx+.13,wy-.08]],hot,.045);break;
   case 17:for(let j=0;j<3;j++)arc(wx+j*.06,wy+.06,.04,0,TAU,.023,col);break;
   case 18:for(let j=0;j<2;j++)arc(wx,wy,.10+j*.07,-.9,.9,.028,j?col:hot);break;
   }
 }
 g.restore();
}
function drawMysticLayer(p,a,r,pose,rig,layer,strength){
 if(strength<=0)return;
 ctx.save();ctx.translate(a.x+pose.shiftX,a.y+pose.shiftY);ctx.scale(r*pose.shrink,r*pose.shrink);
 mysticLocal(ctx,p,pose,rig,r,visualTime(),strength,layer);ctx.restore();
}
function drawCombatant(p,a,r,pose,rig=handRig(p,r,pose)){
 const strength=mysticStrength(p,pose);
 drawCharacterShadow(p,a,r,pose);
 drawMysticLayer(p,a,r,pose,rig,'rear',strength);
 drawSwingTrail(p,a,r,pose,rig);
 drawOperative(p,a,r,pose);
 // All held equipment is a single foreground assembly, independent of heading.
 // No depth slice, torso masking or rear-hand occlusion; keep the exact grip
 // and muzzle coordinates so projectiles still originate at the weapon tip.
 drawMysticLayer(p,a,r,pose,rig,'front',strength);
 drawWeapon(p,a,r,pose,rig,{main:'front',off:'front',held:rig.weapon?'front':null,cut:0},'all');
}
function sortCombatants(items){return items.sort((a,b)=>a.a.y-b.a.y||a.a.x-b.a.x||a.order-b.order)}

// L5C END BODY

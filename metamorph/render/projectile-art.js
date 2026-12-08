'use strict';
// L5F BEGIN PROJECTILE
function shotVisual(s){
 const m=s.muzzle;if(!m)return null;
 const ux=m.ux,uy=m.uy;
 if(s.cassianClose)return {x:m.x,y:m.y,angle:Math.atan2(uy,ux),travel:0,visible:false,fade:0};
  if(s.straightArrow||s.cassianStraight||s.physicalBasic){const x=Number.isFinite(s.prevX)?s.prevX+(s.x-s.prevX)*renderAlpha:s.x,y=Number.isFinite(s.prevY)?s.prevY+(s.y-s.prevY)*renderAlpha:s.y;return {x,y,angle:Math.atan2(uy,ux),travel:Math.max(0,(x-m.sx)*ux+(y-m.sy)*uy),visible:true,fade:1}}
 if(s.projectile){
   const rx=Number.isFinite(s.prevX)?s.prevX+(s.x-s.prevX)*renderAlpha:s.x,ry=Number.isFinite(s.prevY)?s.prevY+(s.y-s.prevY)*renderAlpha:s.y,travelled=Math.max(0,(rx-m.sx)*ux+(ry-m.sy)*uy),along=Math.max(0,travelled-m.advance);
   const align=clamp(along/3,0,1),ease=align*align*(3-2*align),offset=(m.x-m.sx)*(-uy)+(m.y-m.sy)*ux,
   lateral=offset*(1-ease),slope=-offset*(align>0&&align<1?2*align*(1-align):0),
   px=m.sx+ux*(m.advance+along)-uy*lateral,py=m.sy+uy*(m.advance+along)+ux*lateral;
   return {x:px,y:py,angle:Math.atan2(uy+ux*slope,ux-uy*slope),travel:along,visible:s.style==='arrow'||travelled>=m.advance,fade:1};
 }
 const dx=s.tx-m.x,dy=s.ty-m.y,len=Math.hypot(dx,dy);
 if(dx*ux+dy*uy<=.02||len<.02)return {x:m.x,y:m.y,angle:Math.atan2(uy,ux),travel:0,visible:false,fade:0};
 const flight=clamp(len/(s.style==='sniper'?(s.visualChar===12?185:s.visualChar===13?115:150):s.style==='arrow'?32:65),.055,Math.min(.25,s.life)),u=clamp(s.t/flight,0,1);
 return {x:m.x+dx*u,y:m.y+dy*u,angle:Math.atan2(dy,dx),travel:len*u,visible:true,fade:s.t<=flight?1:clamp(1-(s.t-flight)/Math.max(.01,s.life-flight),0,1)};
}
// Compact screen-space projectile signatures, kept separate from collision geometry.

/* Flight detail is bounded by the already-visible trail. Never duplicate the projectile
   center or the active muzzle; compact, local geometry for all quality levels. */
const FLIGHT_SIGNATURES=['edge','clock','cross','spore','optic','plate','ember','crescent','fork','arrow','blood','prism','needle','rail','fist','orbit','pellet','chain','wave','single','puppet','axe','plate','refraction','signal'];
function flightDetail(g,id,style,col,hot,len,age,heavy,quality=renderQuality,variant=null){
 const kind=FLIGHT_SIGNATURES[id],low=quality==='low',z=heavy?8:5,back=Math.min(Math.max(0,len),z*(low?1.4:2.6)),w=heavy?1.65:1.05;
 if(!kind||style==='arrow'||kind==='wave'&&style==='orb')return;
 const L=(p,c=col,l=w)=>angularLine(g,p,c,l),E=(x,y,rx,ry,c=col,l=w)=>vfxEllipse(g,x,y,rx,ry,c,l),D=(x,y,a,b,c=col)=>{g.beginPath();g.moveTo(x+a,y);g.lineTo(x,y-b);g.lineTo(x-a,y);g.lineTo(x,y+b);g.closePath();g.strokeStyle=c;g.lineWidth=w;g.stroke()};
 const fill=(pts,c,alpha=.38)=>{g.save();g.globalAlpha*=alpha;g.beginPath();pts.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.closePath();g.fillStyle=c;g.fill();g.restore()};
 g.save();g.globalAlpha*=.92;
 switch(kind){
 case 'clock':E(0,0,z*1.25,z*1.25);g.save();g.rotate(age*12);L([[0,-z],[0,0],[z*.8,0]],hot);g.restore();break;
 case 'cross':for(const d of [-1,1])L([[-Math.min(back,z*.7),d*z*.8],[0,d*z*.25],[z*.45,d*z*.8]],hot);break;
 case 'spore':E(0,0,z*1.2,z*.72);if(!low&&back>2)for(const d of [-1,1])E(-back*.65,d*z*.58,z*.25,z*.22,hot);break;
 case 'optic':for(const d of [-1,1])L([[-back,d*z*.55],[0,d*z*.55],[z*.5,d*z*.25]],hot);break;
 case 'ember':for(const d of [-1,1]){const p=[[-back,d*z*.77],[-back*.42,d*z*.34],[z*.6,0]];fill([...p,[0,d*z*.15]],col);L(p,hot,w*.75)}break;
 case 'blood':D(0,0,z*1.25,z*.84,hot);if(!low&&back>4)D(-back*.55,0,z*.35,z*.35);break;
 case 'prism':for(const d of [-1,1])D(0,d*z*.58,z*.55,z*.34,hot);break;
 case 'needle':L([[-back,0],[z*1.35,0]],hot,w*1.5);for(const d of [-1,1])L([[-back*.65,d*z*.32],[0,d*z*.12]],col);break;
 case 'rail':for(const d of [-1,1]){const p=[[-back,d*z*.68],[-back*.30,d*z*.68],[z,d*z*.27]];L(p,col,w*1.5);L([p[1],p[2]],hot,w*.7)}if(!low&&back>3)L([[-back*.65,-z*.55],[-back*.42,0],[-back*.65,z*.55]],hot,w*.7);break;
 case 'orbit':E(0,0,z*1.25,z*.65,hot);g.save();g.rotate(age*9);E(0,0,z*1.45,z*.42);g.restore();break;
 case 'pellet':L([[-back,0],[z*.35,0]],hot,w*.75);if(!low&&back>2)L([[-back*.64,-z*.27],[-back*.3,0]],col,w*.6);break;
 case 'fork':for(const d of [-1,1])L([[-back,d*z*.55],[-back*.55,-d*z*.27],[0,d*z*.16]],hot);break;
 case 'plate':case 'fist':D(0,0,z*.85,z*.8,hot);break;
 case 'crescent':case 'edge':case 'chain':case 'axe':for(const d of [-1,1])L([[-back,d*z*.42],[0,d*z*.14],[z*.6,0]],hot);break;
 case 'signal':D(0,0,z*.9,z*.8,hot);for(const d of [-1,1])L([[-back,d*z*.45],[-back*.42,d*z*.25],[0,0]],col,w*.8);break;
 case 'refraction':D(0,0,z*1.05,z*.58,hot);for(const d of [-1,1])L([[-back,d*z*.5],[-back*.42,d*z*.18],[z*.5,0]],col,w*.8);break;
 case 'single':L([[-back,0],[z*.70,0]],hot,w);break;
 case 'puppet':D(0,0,z*.9,z*.58,hot);for(const d of [-1,1])L([[-back,d*z*.66],[-back*.42,d*z*.25],[0,0]],col,w*.72);break;
 default:break;
 }
 if(variant!=null&&!low&&back>5&&kind!=='single'&&kind!=='pellet'){for(let j=0;j<Math.min(2,1+variant%3);j++){let x=-back*(j+1)/3;L([[x,-z*.2],[x+z*.2,0],[x,z*.2]],col,w*.65)}}
 g.restore()
}
function drawFlightSignature(g,s,v,len){
 const id=s.visualChar??s.owner?.char,clip=SKILL_BY_ID[s.skillVisual];
 flightDetail(g,id,s.style,s.c,fxTheme(id)[1],len,s.t||0,!!s.heavy||clip?.k===3||clip?.variant===4,renderQuality,clip?.variant);
}
function originLongGunTracer(g,ch,len,heavy,col,hot,quality){
 const L=Math.max(0,len);if(L<.1)return;
 const rail=ch===13,w=rail?(heavy?3.8:2.6):(heavy?2.2:1.35);
 if(quality!=='low'){g.save();g.globalAlpha*=.20;vfxLine(g,[[-L,0],[0,0]],col,w*3);g.restore()}
 vfxLine(g,[[-L,0],[0,0]],col,w);
 vfxLine(g,[[-L*.82,0],[0,0]],hot,Math.max(.8,w*.48));
 if(rail){for(const d of [-1,1])vfxLine(g,[[-L*.76,d*w*.8],[-L*.08,d*w*.8],[0,0]],col,Math.max(.75,w*.32))}
 else if(L>3){g.beginPath();g.moveTo(0,0);g.lineTo(-Math.min(L,8),-w*.55);g.lineTo(-Math.min(L,8),w*.55);g.closePath();g.fillStyle=hot;g.fill()}
}
function originCompactBullet(g,len,col,hot,pellet=false){const L=Math.min(pellet?13:20,Math.max(0,len));if(L<=.1)return;angularLine(g,[[-L,0],[0,0]],col,pellet?1.7:2.2);const d=Math.min(L,pellet?3:5),h=pellet?1.1:1.8;g.fillStyle=hot;g.beginPath();g.moveTo(0,0);g.lineTo(-d,-h);g.lineTo(-d,h);g.closePath();g.fill()}
function drawMuzzleShot(s,v){
 if(s.muzzle?.blocked){if(!s.projectile)return;const x=Number.isFinite(s.prevX)?s.prevX+(s.x-s.prevX)*renderAlpha:s.x,y=Number.isFinite(s.prevY)?s.prevY+(s.y-s.prevY)*renderAlpha:s.y;v={x,y,angle:Math.atan2(s.vy,s.vx),travel:Math.max(0,Math.hypot(x-s.muzzle.sx,y-s.muzzle.sy)),visible:true,fade:1}}if(!v.visible||v.fade<=0||!onScreen(v.x,v.y,4)||!groundSight(me,v))return;
 const a=screen(v.x,v.y),col=s.c,q=fxBudget(),hot=fxTheme(s.visualChar)[1],len=visibleShotTrail(s,v,s.style==='sniper'?Math.min(125,scale*7):s.style==='bullet'?34:s.style==='arrow'?30:26),heavy=!!s.heavy;
 ctx.save();ctx.translate(a.x,a.y);ctx.rotate(v.angle);ctx.globalAlpha*=v.fade;
 if(s.style==='sniper'&&[12,13].includes(s.visualChar)){originLongGunTracer(ctx,s.visualChar,len,heavy,col,hot,renderQuality);ctx.restore();return}
 if(s.visualChar===28&&s.style==='bullet'){originLongGunTracer(ctx,28,Math.min(len,26),heavy,col,hot,renderQuality);ctx.restore();return}
 if(s.cassianSingle||s.cassianVolley||s.visualChar===16&&s.style==='bullet'){originCompactBullet(ctx,len,col,hot,s.visualChar===16);ctx.restore();return}
 if(len>.1&&s.style!=='arrow'){
  if(q.trail>=2){ctx.save();ctx.globalAlpha*=.25;vfxLine(ctx,[[-len,0],[0,0]],col,heavy?12:7);ctx.restore()}
  if(q.trail>=3){ctx.save();ctx.globalAlpha*=.35;vfxLine(ctx,[[-len*.82,-1.6],[-len*.25,-1],[0,0]],col,2);ctx.restore()}
  vfxLine(ctx,[[-len,0],[0,0]],col,heavy?5:3);vfxLine(ctx,[[-len*.72,0],[0,0]],hot,heavy?2:1.3);
 }
 if(s.skillKind==='lyreaQ'||s.visualChar===18&&s.style==='orb'){const rr=clamp((s.half||.38)*scale,5,22);ctx.strokeStyle=col;ctx.lineWidth=heavy?3:2;for(const x of [-rr*.75,0,rr*.75]){ctx.beginPath();ctx.ellipse(x,0,rr*.36,rr,0,-Math.PI/2,Math.PI/2);ctx.stroke()}ctx.strokeStyle=hot;ctx.lineWidth=1.2;ctx.beginPath();ctx.ellipse(rr*.75,0,rr*.36,rr,0,-Math.PI/2,Math.PI/2);ctx.stroke();ctx.restore();return}
 if(s.style==='orb'||s.style==='rune'){
 if(q.glow)vfxGlow(ctx,0,0,heavy?12:8,col);
 const z=heavy?6:4;
 if(s.visualChar===1){vfxEllipse(ctx,0,0,z,z,hot,1.4);vfxLine(ctx,[[0,-z],[0,0],[z*.65,0]],col,1.3)}
 else if(s.visualChar===2){fxShard(ctx,0,0,z*1.35,0,hot);vfxLine(ctx,[[0,-z],[0,z]],col,1.4)}
 else if(s.visualChar===10){fxShard(ctx,0,0,z*1.25,0,col);fxShard(ctx,0,0,z*.65,0,hot)}
 else if(s.visualChar===34){const x=z*1.2,y=z*.72;ctx.fillStyle='#51466e';ctx.strokeStyle=hot;ctx.lineWidth=1.2;ctx.beginPath();ctx.moveTo(-x,-y);ctx.lineTo(x,-y);ctx.lineTo(x,y);ctx.lineTo(-x,y);ctx.closePath();ctx.fill();ctx.stroke();vfxLine(ctx,[[0,-y*.7],[x*.45,0],[0,y*.7],[-x*.45,0],[0,-y*.7]],col,1.1)}else if(s.visualChar===35){vfxEllipse(ctx,0,0,z*1.35,z,hot,1.3);vfxLine(ctx,[[-z,0],[z,0]],col,1.4);vfxLine(ctx,[[0,-z],[0,z]],hot,1.3)}else if(s.visualChar===11){for(const d of [-1,1])fxShard(ctx,-1,d*z*.54,z*.74,d*.25,hot)}else if(s.visualChar===15){vfxEllipse(ctx,0,0,z*1.4,z*1.4,hot,1.6);vfxEllipse(ctx,0,0,z*1.75,z*.65,col,1.4);vfxGlow(ctx,0,0,z,hot)}
 else fxShard(ctx,0,0,z,0,hot);
 }
 else if(s.style==='arrow'){if(s.skillKind==='arachQ'&&len>.1){vfxLine(ctx,[[-len,0],[0,0]],col,3);vfxLine(ctx,[[-len*.8,0],[0,0]],hot,1.2)}const length=Math.max(9,(s.arrowLength||.9)*scale);const tail=visibleShotTrail(s,v,Math.min(length*.8,len));if(tail>.1){ctx.save();ctx.globalAlpha*=.32;angularLine(ctx,[[-tail,0],[0,0]],col,1);ctx.restore()}const rear={x:v.x-Math.cos(v.angle)*length/scale,y:v.y-Math.sin(v.angle)*length/scale};if(groundSight(me,rear))arrowArt(ctx,0,length,col);else arrowArt(ctx,0,Math.max(2,Math.min(length,len)),col)}
 else {const h=heavy?4:s.visualChar===3?3.2:s.visualChar===16?1.6:s.visualChar===19?1.9:2.3,L=heavy?10:s.visualChar===12?10:s.visualChar===4?7:s.visualChar===16?4:6;ctx.fillStyle=hot;ctx.beginPath();ctx.moveTo(L,0);ctx.lineTo(0,-h);ctx.lineTo(-Math.min(len,L*.55),0);ctx.lineTo(0,h);ctx.closePath();ctx.fill()}
 drawFlightSignature(ctx,s,v,len);
 ctx.restore();
}
function drawOriginTravelShot(s){
 const x=s.prevX+(s.x-s.prevX)*renderAlpha,y=s.prevY+(s.y-s.prevY)*renderAlpha,a=screen(x,y),p=s.owner,prism=s.skillKind==='lucienPrism',r=clamp((prism?.35:.45)*scale,5,24),ang=Math.atan2(s.vy,s.vx);
 if(!onScreen(x,y,3)||!groundSight(me,{x,y}))return;
 ctx.save();ctx.translate(a.x,a.y);ctx.rotate(ang);
 if(prism){vfxLine(ctx,[[-r*2.2,0],[-r*.45,0]],s.c,2);ctx.fillStyle='#a3d7eb';ctx.strokeStyle='#eaffff';ctx.lineWidth=1.4;ctx.beginPath();ctx.moveTo(r,0);ctx.lineTo(0,-r*.72);ctx.lineTo(-r*.85,0);ctx.lineTo(0,r*.72);ctx.closePath();ctx.fill();ctx.stroke();vfxLine(ctx,[[0,-r*.65],[-r*.1,0],[0,r*.65]],'#365a77',1.5)}
 else{ctx.rotate(s.t*12);ctx.fillStyle='#514858';ctx.strokeStyle='#e6d9df';ctx.lineWidth=1.6;ctx.beginPath();for(let j=0;j<12;j++){const a=j*TAU/12,l=j%2?r*.75:r;j?ctx.lineTo(Math.cos(a)*l,Math.sin(a)*l):ctx.moveTo(Math.cos(a)*l,Math.sin(a)*l)}ctx.closePath();ctx.fill();ctx.stroke();vfxEllipse(ctx,0,0,r*.4,r*.4,s.c,2)}
 ctx.restore()
}
function drawOriginPhysicalBeam(s){
 const L=Math.hypot(s.tx-s.x,s.ty-s.y),age=clamp(s.t/s.life,0,1),ch=s.visualChar;if(L<.05)return;
 const N=Math.max(1,Math.min(96,Math.ceil(L/.5))),width=(ch===12?1.4:ch===13?3.3:ch===37?2:2.4)*(s.heavy?1.5:1)*(1-age*.75);
 ctx.save();ctx.globalAlpha*=1-age;const ux=(s.tx-s.x)/L,uy=(s.ty-s.y)/L;
 for(let j=0;j<N;j++){const d1=L*j/N,d2=L*(j+1)/N,from={x:s.x+ux*d1,y:s.y+uy*d1},to={x:s.x+ux*d2,y:s.y+uy*d2};if(!onScreen(from.x,from.y,4)||!groundSight(me,from)||!groundSight(me,to))continue;
 const a=screen(from.x,from.y),b=screen(to.x,to.y);
 if(ch===13||ch===38){const off=width*(ch===38&&s.lens?1.8:.85);for(const sign of [-1,1])vfxLine(ctx,[[a.x-uy*off*sign,a.y+ux*off*sign],[b.x-uy*off*sign,b.y+ux*off*sign]],s.c,Math.max(.65,width*.48))}
 vfxLine(ctx,[[a.x,a.y],[b.x,b.y]],s.c,width);vfxLine(ctx,[[a.x,a.y],[b.x,b.y]],ch===37?'#ddfff2':'#fff5da',Math.max(.6,width*.35));
 if(ch===37&&j%4===0){const r=width*1.8;vfxLine(ctx,[[a.x-uy*r,a.y+ux*r],[a.x+uy*r,a.y-ux*r]],'#a7e9cc',1)}
 }
 ctx.restore()
}
function drawSupportTrace(s){
 const a=screen(s.x,s.y),b=screen(s.tx,s.ty),L=Math.hypot(b.x-a.x,b.y-a.y),u=clamp(s.t/s.life,0,1),fade=1-u,w=Math.max(2,(s.half||.6)*scale);
 if(L<.01)return;ctx.save();ctx.translate(a.x,a.y);ctx.rotate(Math.atan2(b.y-a.y,b.x-a.x));ctx.globalAlpha*=fade;
 if(s.supportTrace==='thread'){for(const d of [-1,1]){vfxLine(ctx,[[0,0],[L*.32,d*w*.42],[L*.68,-d*w*.35],[L,0]],s.c,2.7);vfxLine(ctx,[[0,0],[L*.32,d*w*.42],[L*.68,-d*w*.35],[L,0]],'#fff1fa',.9)}}
 else if(s.supportTrace==='relay'){ctx.fillStyle=s.c+'33';ctx.fillRect(0,-w,L,w*2);for(const d of [-1,1])vfxLine(ctx,[[0,d*w],[L,d*w]],s.c,2.8);for(let i=0;i<7;i++){const x=((i+u*2)%7)/7*L;vfxLine(ctx,[[x-w*.4,-w*.65],[x+w*.4,0],[x-w*.4,w*.65]],'#e8f8ff',1.7)}}
 else{vfxLine(ctx,[[0,0],[L,0]],s.c,Math.max(4,w*.65));vfxLine(ctx,[[0,0],[L,0]],'#edfff3',1.8);ctx.strokeStyle=s.c;ctx.lineWidth=1.5;ctx.strokeRect(L-4,-4,8,8)}
 ctx.restore();
}
function drawShot(s){
 if(s.supportTrace){drawSupportTrace(s);return}
 if(s.physicalBeam){drawOriginPhysicalBeam(s);return}
 if(s.skillKind==='lucienPrism'||s.skillKind==='bellatHead'){drawOriginTravelShot(s);return}
 if(s.muzzle){drawMuzzleShot(s,shotVisual(s));return}
 const a=screen(s.x,s.y),t=clamp(s.t/s.life,0,1),R=characterRadius(),H=0,angle=s.projectile?Math.atan2(s.vy,s.vx):Math.atan2(s.ty-s.y,s.tx-s.x),d=s.projectile?0:Math.hypot(s.tx-s.x,s.ty-s.y)*scale,col=s.c;
 ctx.save();ctx.translate(a.x,a.y);ctx.globalAlpha*=s.projectile?1:1-t;
 if(s.projectile){
   let len=s.style==='sniper'?Math.min(110,scale*7):s.style==='bullet'?28:s.style==='arrow'?24:17;
   ctx.translate(0,-H);ctx.rotate(angle);vfxLine(ctx,[[-len,0],[0,0]],col,s.style==='sniper'?3.8:3.5);vfxLine(ctx,[[-len*.72,0],[0,0]],'#fff7d9',1.3);
   if(['orb','rune'].includes(s.style))vfxGlow(ctx,0,0,8,col);else{ctx.fillStyle='#fff4d7';ctx.beginPath();ctx.moveTo(5,0);ctx.lineTo(-3,-2.3);ctx.lineTo(-3,2.3);ctx.closePath();ctx.fill()}
 }else if(['slash','great','dagger'].includes(s.style)){ctx.rotate(angle);const L=Math.max(R*1.15,d),w=R*(s.style==='great'?.43:.25);ctx.fillStyle=col;ctx.beginPath();ctx.moveTo(L*.08,-w*.2);ctx.lineTo(L*.56,-w);ctx.lineTo(L,0);ctx.lineTo(L*.56,-w*.30);ctx.lineTo(L*.08,w*.12);ctx.closePath();ctx.fill();angularLine(ctx,[[L*.12,-w*.2],[L*.56,-w],[L,0]],'#fff4df',1.5)}
 else if(s.style==='sniper'){ctx.rotate(angle);const fade=1-t;vfxLine(ctx,[[0,0],[d,0]],col,s.heavy?7*fade+1:3.5*fade+1);vfxLine(ctx,[[0,0],[d,0]],'#fff9e6',s.heavy?2.6:1.5);vfxGlow(ctx,0,0,R*(s.heavy?1.05:.75)*fade,col);vfxGlow(ctx,d,0,R*.45*fade,col);}
 else if(['thrust','bullet','arrow'].includes(s.style)){ctx.translate(0,-H);ctx.rotate(angle);vfxLine(ctx,[[0,0],[d,0]],col,s.style==='sniper'?6:4);vfxLine(ctx,[[0,0],[d,0]],'#fff6db',1.7);vfxGlow(ctx,0,0,R*.42*(1-t),col);vfxGlow(ctx,d,0,R*.31*(1-t),col);}
 else if(s.style==='rune'){ctx.translate(0,-H);let pts=[];for(let i=0;i<=8;i++){let u=i/8,off=i===0||i===8?0:Math.sin(i*2.6)*7;pts.push([Math.cos(angle)*d*u-Math.sin(angle)*off,Math.sin(angle)*d*u+Math.cos(angle)*off])}vfxLine(ctx,pts,col,4);vfxLine(ctx,pts,'#f4ffff',1.2);}
 else{ctx.translate(Math.cos(angle)*d,Math.sin(angle)*d-H);vfxGlow(ctx,0,0,R*.48*(1-t)+3,col);vfxSparks(ctx,R*.7,R*.4,t,col,5)}
 ctx.restore();
}
// L5F END PROJECTILE

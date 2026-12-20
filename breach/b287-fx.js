'use strict';

const B287_STYLES = new Set([
 'b263Basic','b263Edge','b263Spin','b263Hook','b263Push','qaHalberd','b287HalberdWarning',
 'b264Launch','b264Hit','b108BloomE','b108BloomWard','qaBloomOpen','qaBloomHeal',
 'b275ShadeBasic','b66WireCut','b287WireField','qaForgeShell','b275ForgeDeploy'
]);

function drawB287Effect(ctx,f,ownTeam,low=false){
 const {style,r,angle=0}=f;
 if(!B287_STYLES.has(style))return false;
 const a=f.art||{},q=Math.max(0,Math.min(1,1-f.life/Math.max(.001,f.max)));
 const enemy=f.team!==ownTeam,edge=enemy?'#ff9c90':'#a3e9ff',white='#fff5e5',tau=Math.PI*2;
 const ink='#283445',aid=enemy?'#ffc1cf':'#92ecc0';
 const line=(x,y,X,Y,c,w)=>{
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(X,Y);ctx.strokeStyle=c;ctx.lineWidth=w;ctx.stroke();
 };
 const arc=(R,start,end,c,w,x=0,y=0)=>{
  ctx.beginPath();ctx.arc(x,y,Math.max(.01,R),start,end);ctx.strokeStyle=c;ctx.lineWidth=w;ctx.stroke();
 };
 const plate=(points,c,stroke=white,w=2)=>{
  ctx.beginPath();ctx.moveTo(...points[0]);for(const p of points.slice(1))ctx.lineTo(...p);
  ctx.closePath();ctx.fillStyle=c;ctx.fill();ctx.strokeStyle=stroke;ctx.lineWidth=w;ctx.stroke();
 };
 const label=(value,x,y)=>{
  ctx.fillStyle='#202637';ctx.fillRect(x-24,y-8,48,16);ctx.fillStyle=white;
  ctx.font='bold 10px system-ui';ctx.textAlign='center';ctx.fillText(value,x,y+3);
 };
 const boundary=(half=Math.PI,support=false)=>{
  const c=support?aid:edge;
  ctx.setLineDash(support?[3,6]:enemy?[8,5]:[]);arc(r,-half,half,ink,5);arc(r,-half,half,c,2);
  if(half<Math.PI)for(const d of [-1,1])line(0,0,r*Math.cos(half),d*r*Math.sin(half),c,1.4);
  ctx.setLineDash([]);
 };
 const repeat=(n,draw)=>{
  for(let i=0;i<n;i++){ctx.save();ctx.rotate(i*tau/n);draw(i);ctx.restore();}
 };
 const z=r*(.46+.54*q);
 ctx.save();
 try{
  ctx.translate(f.x,f.y);ctx.rotate(angle);ctx.lineCap='round';ctx.lineJoin='round';
  if(!['b287WireField','b287HalberdWarning'].includes(style))ctx.globalAlpha*=1-.80*q;
  if(style==='b66WireCut'||style==='b287WireField'){
   const width=a.width||16, cut=style==='b66WireCut';
   line(-r,0,r,0,enemy?'#f7838026':'#85dcff27',width*2);
   const ends=[[-r,Math.PI/2,Math.PI*1.5],[r,-Math.PI/2,Math.PI/2]];
   ctx.setLineDash(enemy?[7,5]:[]);
   for(const d of [-1,1])line(-r,d*width,r,d*width,edge,1.5);
   for(const [x,lo,hi] of ends)arc(width,lo,hi,edge,1.5,x);
   ctx.setLineDash([]);
   line(-r,0,r,0,ink,cut?8:6);line(-r,0,r,0,white,cut?2.6:1.6);
   const n=Math.min(low?4:9,Math.max(2,Math.floor(r/14)));
   for(let i=0;i<n;i++){
    const x=-r+2*r*(i+.5)/n, size=cut?6:a.cage?4:3;
    plate([[x-size,-size],[x+size,0],[x-size,size],[x-size*.45,0]],'#3e6e94',edge,1.6);
   }
  }else if(style==='b275ShadeBasic'){
   const half=f.arc||Math.acos(.25),step=a.step||0;
   boundary(half);
   const cuts=step===2?[[-.95,.18,.83],[.10,1.02,1]]:step===1?[[-.31,1.06,1]]:[[-1.06,.30,1]];
   // Owner option A: the real +-75.5 deg hit fan shows as a thin, sharp afterglow that is clearly lighter than the bright
   // main cut: a faint wedge, one hairline light-sweep across the whole fan, and a cut mark at every real contact that falls outside the main cut.
   {
    const lowD=low,fade=1-q;
    ctx.save();
    ctx.beginPath();ctx.moveTo(0,0);ctx.arc(0,0,r,-half,half);ctx.closePath();
    const g=ctx.createRadialGradient(0,0,r*.2,0,0,r);g.addColorStop(0,'rgba(206,145,238,0)');g.addColorStop(1,enemy?'rgba(255,170,160,.075)':'rgba(206,145,238,.075)');
    ctx.fillStyle=g;ctx.globalAlpha*=Math.max(0,1-q*3.2);ctx.fill();
    ctx.restore();
    if(!lowD){
     const head=-half+2*half*Math.min(1,q/.45),tail=Math.max(-half,head-.85);
     if(head>-half&&q<.9){ctx.save();ctx.globalAlpha*=Math.min(1,fade*1.6);arc(r,tail,head,'#2a1735',3.2);arc(r,tail,head,'#f6e4ff',1.3);ctx.restore();}
    }
    const span=[Math.min(...cuts.map(c=>c[0]))-.12,Math.max(...cuts.map(c=>c[1]))+.12];
    for(const h of f.hits||[]){
     if(h.a>=span[0]&&h.a<=span[1])continue;
     const x=Math.cos(h.a)*Math.min(h.d,r),y=Math.sin(h.a)*Math.min(h.d,r),t=h.a+Math.PI/2,L=15+4*(1-q);
     ctx.save();ctx.globalAlpha*=Math.max(.35,1-q*.9);ctx.translate(x,y);
     if(q<.22){ctx.globalAlpha*=1;arc(7+q*30,0,tau,'rgba(255,245,255,.55)',1.6);}
     // one blade-sharp sliver (long, tapered) and a short parallel follow-up cut: reads as a cut, not as a cancel mark
     const sliver=(len,w,dx,dy,rot)=>{
      ctx.save();ctx.translate(dx,dy);ctx.rotate(rot);ctx.beginPath();ctx.moveTo(-len,0);ctx.quadraticCurveTo(0,-w,len,0);ctx.quadraticCurveTo(0,w*.3,-len,0);ctx.closePath();
      ctx.fillStyle='#fff4ff';ctx.strokeStyle='#2a1735';ctx.lineWidth=2.2;ctx.stroke();ctx.fill();ctx.restore();
     };
     sliver(L,4.4,0,0,t-.42);sliver(L*.55,3,Math.cos(t+.5)*4,Math.sin(t+.5)*4,t-.42);
     if(!low)for(const sgn of [-1,1])line(0,0,Math.cos(t+sgn*.9)*7,Math.sin(t+sgn*.9)*7,'#edc3ff',1.2);
     ctx.restore();
    }
   }
   for(const [lo,hi,scale] of cuts){
    const reach=z*scale;
    arc(reach,lo,hi,'#522c67',step===2?15:11);
    arc(reach,lo,hi,'#ce91ee',step===2?8:6);
    arc(reach*.98,lo,hi,'#fff0ff',3);
    for(const t of [lo,(lo+hi)*.5,hi])line(Math.cos(t)*reach*.76,Math.sin(t)*reach*.76,Math.cos(t)*reach,Math.sin(t)*reach,'#edc3ff',2);
   }
  }else if(style.startsWith('b263')||style.includes('Halberd')){
   const full=style==='b263Spin',half=full?Math.PI:1.16,warning=style==='b287HalberdWarning';
   boundary(half);
   if(a.edge){ctx.setLineDash([4,5]);arc(a.edge,-half,half,'#ffe2a5',2.2);ctx.setLineDash([]);}
   const hook=style==='b263Hook',push=style==='b263Push',reach=warning?r*.91:hook?r*(1-.43*q):z;
   const n=full?(low?4:7):low?3:5;
   for(let i=0;i<n;i++){
    const heading=-half+(i+.5)*2*half/n;
    ctx.save();ctx.rotate(heading);
    const d=hook?-1:1,u=push||hook?12:8;
    plate([[reach*.66,0],[reach*.82,-u],[reach-d*6,-u*.65],[reach,0],[reach-d*8,u],[reach*.79,u]],'#70514c','#ffdc9c',2.8);
    line(reach*.73,0,reach-d*3,0,white,2);ctx.restore();
   }
   if(warning)arc(r*.86,-half,-half+half*2*q,white,3);
   if(a.stage)label(a.stage+'/'+a.count,r*.50,-11);
  }else if(style.startsWith('b264')){
   const k=a.k||'basic',six=k==='six',last=k==='last',hit=style==='b264Hit';
   if(six&&!hit){
    for(let i=0;i<6;i++){
     ctx.save();ctx.rotate((i-2.5)*.11);
     const len=r*(.61+.07*(i%3));
     plate([[3,-2],[len*.62,-4],[len,0],[len*.63,3],[3,2]],'#824f49','#ffdfa1',2);
     ctx.restore();
    }
   }else{
    const width=last?10:k==='split'?4:6,d=hit?-1:1;
    plate([[0,-3],[d*z*.56,-width],[d*z,0],[d*z*.66,width],[0,4]],'#724b45','#ffd89e',2.6);
    line(0,0,d*z*.83,0,white,3);
    if(last)for(const j of [-1,1])line(d*z*.2,j*10,d*z*.60,j*5,'#ffb36f',3);
   }
  }else if(style==='qaForgeShell'||style==='b275ForgeDeploy'){
   const deploy=style==='b275ForgeDeploy';
   if(!deploy)boundary();
   repeat(deploy?4:low?5:8,()=>{
    const inlay=deploy?z*.30:z*.42;
    plate([[inlay,-6],[z*.66,-12],[z*.88,-8],[z,0],[z*.77,9],[inlay,7]],'#69463b','#ffc287',3);
    line(z*.58,-5,z*.88,0,white,2.3);
   });
   if(a.detonate)label('기폭',0,0);
  }else{
   const attack=style==='qaBloomOpen'||a.attack,support=style!=='qaBloomOpen';
   boundary(Math.PI,!attack);
   repeat(low?4:7,i=>{
    const R=z*(.80+.16*(i%2)),bud=attack?'#943977':style==='b108BloomWard'?'#3e705e':'#356257';
    ctx.beginPath();ctx.moveTo(R*.21,0);ctx.bezierCurveTo(R*.49,-24,R*.79,-21,R,0);ctx.bezierCurveTo(R*.78,19,R*.50,21,R*.21,0);
    ctx.fillStyle=bud;ctx.fill();ctx.strokeStyle=attack?'#f5acd8':aid;ctx.lineWidth=3.2;ctx.stroke();
    if(support){line(R*.58,-6,R*.58,6,white,2.6);line(R*.52,0,R*.64,0,aid,3);}
    else line(R*.42,0,R*.89,0,white,2.7);
   });
  }
 }finally{ctx.restore();}
 return true;
}

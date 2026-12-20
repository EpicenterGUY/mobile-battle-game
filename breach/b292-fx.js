function drawB292Effect(ctx,f,ownTeam,low=false){
 const k=f.style;
 if(!k?.startsWith('b292'))return false;
 const a=f.art||{},r=f.r,enemy=ownTeam!=null&&f.team!==ownTeam;
 const team=enemy?'#ffac94':'#a9e6f4',gold='#ffcf83',paper='#fff2ce',dark='#212731';
 const progress=f.max?Math.max(0,Math.min(1,1-f.life/f.max)):0;
 const line=(x,y,X,Y,c,w)=>{ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(X,Y);ctx.strokeStyle=c;ctx.lineWidth=w;ctx.stroke();};
 const poly=(points,fill,stroke,w)=>{ctx.beginPath();ctx.moveTo(...points[0]);for(const p of points.slice(1))ctx.lineTo(...p);
  ctx.closePath();if(fill){ctx.fillStyle=fill;ctx.fill();}if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=w;ctx.stroke();}};
 const arc=(x,y,r,from,to,c,w)=>{ctx.beginPath();ctx.arc(x,y,r,from,to);ctx.strokeStyle=c;ctx.lineWidth=w;ctx.stroke();};
 ctx.save();
 try{
  ctx.translate(f.x,f.y);ctx.rotate(f.angle||0);ctx.globalAlpha*=Math.sqrt(1-progress);
  if(k==='b292BannerWall'||k==='b292BannerPlant'||k==='b292BannerFold'){
   const fixed=a.fixed??true,h=k==='b292BannerFold'?r*(1-progress):r;
   poly([[-3,-h], [3,-h],[4,h-9],[1,h],[-4,h-5]],'#493d33',team,2.3);
   for(const y of [-.72,0,.69]){
    line(-7,y*h,7,y*h,dark,6);line(-5,y*h,5,y*h,gold,3);
   }
   if(fixed){line(-11,h,11,h,dark,6);line(-9,h,9,h,gold,3);}
   if(a.fraction!=null){line(-21,-h-7,21,-h-7,dark,4);line(-21,-h-7,-21+42*a.fraction,-h-7,paper,2.5);}
  }else if(k==='b292BannerHammer'){
   // Freeze the contact in cue space. Only the torn brass fins travel, never the range edge.
   const p=f.b313Tip||{x:60,y:0,ux:1,uy:0},q=progress;
   ctx.globalAlpha=Math.min(1,(1-q)/.48);
   const lift=1-Math.pow(1-Math.min(1,q/.64),3),breakup=Math.max(0,(q-.29)/.71);
   arc(0,0,r,-1.16,1.16,team,low?2.5:1.8);
   ctx.beginPath();ctx.moveTo(0,0);ctx.arc(0,0,r-2,-1.16,1.16);ctx.closePath();ctx.clip();
   ctx.translate(p.x,p.y);
   // Impact face follows the steel cap. The split propagates into the aimed cone.
   ctx.save();ctx.rotate(Math.atan2(p.uy,p.ux));
   const h=15+lift*7,b=7*(1-q);
   poly([[-3,-h],[b,-6],[b*2,0],[b,5],[-3,h],[0,3],[-5,0],[0,-5]],paper,gold,2);
   ctx.restore();
   // Steep aim can put the cap near the flank of the cone. Shear the plate
   // from the cap onto the committed axis, then peel it away from the cap.
   const skew=Math.min(1,Math.max(0,(Math.abs(p.y)-16)/24));
   if(skew){
    const dx=(68-p.x)*skew,dy=-p.y*skew,len=Math.hypot(dx,dy);
    const tail=breakup*len,w=skew*(8+lift*3)*(1-breakup);
    ctx.save();ctx.rotate(Math.atan2(dy,dx));
    const mid=tail+(len-tail)*.58;
    poly([[tail,0],[mid,-w],[mid-3,-w*.37],[len,0],[mid+2,w*.75],[mid,w*.3]],'#874323',gold,1.6);
    poly([[tail,0],[mid,-w*.7],[len,0],[mid,w*.16]],paper);
    ctx.restore();ctx.translate(dx,dy);
   }
   const mirror=Math.cos(f.angle||0)<0?-1:1;
   ctx.scale(1,mirror);
   for(const [i,tilt] of (low?[-.86,-.12,.72]:[-.86,-.12,.72,-1.27,.36]).entries()){
    const size=[45,58,33,26,37][i],w=(i<3?7:3.5)*(1-.8*breakup);
    const end=size*(.34+.66*lift),start=3+(end-5)*breakup;
    ctx.save();ctx.rotate(tilt);ctx.translate(0,breakup*breakup*12);
    const mid=start+(end-start)*.64;
    poly([[start,0],[mid,-w],[end,-w*.56],[end-5,0],[end,3],[mid,w*.62]],'#703e21',gold,1.6);
    poly([[start,0],[mid,-w],[end,-w*.56],[mid,0]],paper);
    if(!low)line(mid,0,end-5,0,'#ffac43',1.7);
    ctx.restore();
   }
   // Rivet heads split away on different trajectories, with a bright sheared edge.
   for(let i=0;i<(low?3:6);i++){
    const t=q*(1+i*.07),x=8+(i%3)*4+t*(26+i*6),y=(i%2?18:-32)*t*(1+i*.28)+t*t*25;
    ctx.save();ctx.translate(x,y);ctx.rotate(i+t*4);
    poly([[-4,-2],[1,-4],[5,1],[0,3]],dark,gold,1.6);line(-4,-2,1,-4,paper,2);
    ctx.restore();
   }
  }else if(k==='b292BannerBlock'){
   const s=r*(.45+.46*progress);
   arc(0,0,s,0,Math.PI*2,dark,7);
   arc(0,0,s,0,Math.PI*2,gold,4);
   for(const i of [-1,1])line(-s,i*s,s*.7,i*s*.4,paper,2.5);
  }else if(k==='b292BannerFault'||k==='b292BannerWarning'){
   const warn=k==='b292BannerWarning',s=warn?r:r*(.42+.58*progress);
   arc(0,0,r,0,Math.PI*2,team,warn?2:2.5);
   for(const x of [-.69,-.32,0,.32,.69]){
    const y=r*(warn?.58:.59-progress*.43),h=(1-Math.abs(x))*s*.88;
    poly([[x*s-7,y],[x*s-3,y-h],[x*s+6,y-h*.72],[x*s+5,y]],warn?null:'#574236',gold,warn?2:3);
   }
  }else if(k==='b292Screen'||k==='b292ScreenMiss'){
   const h=a.width||55,miss=k==='b292ScreenMiss',width=miss?1.8:2.5;
   if(miss)ctx.setLineDash([5,8]);
   const corners=[[0,-h],[r,-h],[r,h],[0,h]],fill=miss?null:enemy?'#b5574520':'#6cc6df1b';
   if(a.fixed){
    poly(corners,fill);
    for(const side of [-1,1]){
     const y=side*h;
     line(0,y,r,y,team,width);line(0,y,0,y-side*17,paper,3);
    }
    line(r,-h-7,r,h+7,paper,3);
   }else poly(corners,fill,team,width);
   for(const y of [-h,h])for(let x=18;x<r;x+=low?72:42){
    line(x,y,x+8,y-Math.sign(y)*7,team,width);
   }
   if(!miss)for(let i=0;i<Math.min(10,a.count||0);i++)line(6+i*6,-h-6,9+i*6,-h-6,paper,3);
  }else if(k==='b292ScreenCatch'||k==='b292ScreenReply'){
   const reply=k==='b292ScreenReply',s=r*(.55+.45*progress);
   for(const d of [-1,1]){
    line(reply?0:-s*.65,d*s*.46,s*.44,d*s*.18,dark,7);
    line(reply?0:-s*.65,d*s*.46,s*.44,d*s*.18,reply?gold:team,4);
    line(s*.44,d*s*.18,s,d*s*(reply?0:.63),paper,2.6);
   }
  }else if(k==='b292Debt'){
   const left=a.left??2,tint=left<1?'#ff9a98':'#f5afd0';
   poly([[-r,-6],[r,-6],[r+3,0],[r,6],[-r,6],[-r-3,0]],dark,tint,1.7);
   line(-r+4,2,r-4,2,'#4a3848',3.4);
   if(a.fraction>0)line(-r+4,2,-r+4+(2*r-8)*Math.min(1,a.fraction),2,tint,3.4);
   ctx.font='800 10px system-ui';ctx.textAlign='center';ctx.fillStyle=paper;
   ctx.fillText(Math.ceil(a.debt||0)+' · '+left.toFixed(1),0,-9);
  }else if(['b292DebtDue','b292DebtClear','b292DebtHeal'].includes(k)){
   const due=k==='b292DebtDue',heal=k==='b292DebtHeal',s=r*(.52+.38*progress),ink=heal?'#a6ebc7':due?'#ff9b9e':'#e4b9f4';
   if(heal){line(-s*.35,0,s*.35,0,ink,4.5);line(0,-s*.35,0,s*.35,ink,4.5);arc(0,0,s,0,Math.PI*2,ink,2);}
   else for(const d of [-1,1]){
    const x=d*s*(due?.9:.7);
    line(x,-s*.7,x,s*.7,dark,6);line(x,-s*.7,x,s*.7,ink,3.5);
    line(x,-s*.7,x-d*s*.5,-s*.7,paper,2.8);line(x,s*.7,x-d*s*.5,s*.7,paper,2.8);
    if(due)line(x,-s*.3,0,s*.4,ink,3.5);
   }
  }else if(k==='b292VectorReady'||k==='b292VectorPair'){
   for(const d of [-1,1]){
    line(d*r*.82,-r*.38,d*r*.45,0,dark,8);line(d*r*.45,0,d*r*.82,r*.38,dark,8);
    line(d*r*.82,-r*.38,d*r*.45,0,gold,4);line(d*r*.45,0,d*r*.82,r*.38,gold,4);
   }
   if(k==='b292VectorPair')line(-r*.25,0,r*.25,0,paper,4.5);
  }else return false;
  return true;
 }finally{ctx.restore();}
}

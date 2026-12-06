'use strict';

// Combat cues and the B286 lab share every path below.
const B286_EFFECTS = new Set([
 'b286Step','b286Mark','b286Cross','b286Salvo','b286PrismDeploy','b286PrismPulse','b286PrismNode','b286PrismBeam','b286PrismSweep',
 'b261Punch','b261Drive','b261Brace','b261Counter','b261Ult','b261Echo','b286QuakeWarning'
]);

function drawB286Effect(ctx,f,ownTeam,low=false) {
 const {style,r,art={},angle=0} = f;
 if (!B286_EFFECTS.has(style)) return false;
 const a=art||{}, q=Math.max(0,Math.min(1,1-f.life/Math.max(.001,f.max)));
 const edge=f.team===ownTeam?'#95e9ff':'#ff9d90', tau=Math.PI*2, white='#fff6e3';
 const prism=style.startsWith('b286Prism'), heavy=style.startsWith('b261')||style==='b286QuakeWarning';
 const c=prism?'#82edd9':heavy?'#ffb486':a.burst?'#ffb567':'#f3e596';
 const ink=prism?'#21434d':heavy?'#4d303b':'#454052';
 const line=(x,y,X,Y,col,w)=>{
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(X,Y);ctx.strokeStyle=col;ctx.lineWidth=w;ctx.stroke();
 };
 const arc=(R,lo,hi,col,w)=>{
  ctx.beginPath();ctx.arc(0,0,R,lo,hi);ctx.strokeStyle=col;ctx.lineWidth=w;ctx.stroke();
 };
 const fill=(points,outline=c,w=2)=>{
  ctx.beginPath();ctx.moveTo(...points[0]);for(const v of points.slice(1))ctx.lineTo(...v);
  ctx.closePath();ctx.fillStyle=ink;ctx.fill();ctx.strokeStyle=outline;ctx.lineWidth=w;ctx.stroke();
 };
 const boundary=(half=Math.PI,inner=0)=>{
  ctx.setLineDash(f.team===ownTeam?[]:[8,5]);
  arc(r,-half,half,ink,5);arc(r,-half,half,edge,2);
  ctx.setLineDash([]);
  if(inner){ctx.setLineDash([4,5]);arc(inner,-half,half,edge,2);ctx.setLineDash([]);}
  if(half<Math.PI)for(const d of [-1,1])line(0,0,Math.cos(half)*r,d*Math.sin(half)*r,edge,1.5);
 };
 const label=(message,y)=>{
  ctx.fillStyle='#252330';ctx.fillRect(-36,y-8,72,16);ctx.fillStyle=white;
  ctx.textAlign='center';ctx.font='bold 10px system-ui';ctx.fillText(message,0,y+3);
 };
 ctx.save();
 try {
  ctx.translate(f.x,f.y);
  ctx.lineJoin='round';ctx.lineCap='round';
  ctx.globalAlpha*=style==='b286QuakeWarning'?.91:a.persistent?.96:1-.82*q;
  const z=r*(low?.60+.29*q:.38+.62*q);
  if(style==='b286Mark'||style==='b286Cross'){
   if(style==='b286Cross'){
    for(const heading of [a.incoming||0,angle]){
     ctx.save();ctx.rotate(heading);
     fill([[-z,0],[-z*.38,-6],[z*.65,-3],[z,0],[z*.65,3],[-z*.38,6]],white,2);
     line(-z*.73,0,z*.78,0,c,3);ctx.restore();
    }
   }else{
    ctx.rotate(angle);const R=a.persistent?r:z;
    fill([[-R,0],[-R*.29,-R*.67],[R*.70,-R*.49],[R*.42,0],[R*.70,R*.49],[-R*.29,R*.67]],edge,2);
    line(-R*.49,0,R*.31,0,white,2);
   }
  }else if(style==='b286Step'||style==='b286Salvo'){
   ctx.rotate(angle);
   if(style==='b286Step'){
    for(const side of [-1,1]){
     fill([[-z*.95,side*9],[-z*.40,side*15],[z*.84,side*4],[z*.41,side*11]],c,2.4);
     line(-z*.67,side*10,z*.49,side*5,white,2.1);
    }
   }else{
    const count=a.count||4;
    for(let i=0;i<count;i++){
     ctx.save();ctx.rotate((i-(count-1)/2)*.13);
     const start=i%2?z*.38:z*.53;
     line(start,0,z,0,ink,7);line(start,0,z,0,white,3);line(z*.73,0,z,0,c,2);
     ctx.restore();
    }
   }
  }else if(style==='b286PrismBeam'){
   ctx.rotate(angle);
   const length=a.length||160, outer=a.ultimate?8:5;
   line(0,0,length,0,'#82edd928',r*2);
   ctx.setLineDash(f.team===ownTeam?[]:[8,5]);
   for(const d of [-1,1])line(0,d*r,length,d*r,edge,2);
   ctx.save();arc(r,Math.PI/2,Math.PI*1.5,edge,2);ctx.translate(length,0);arc(r,-Math.PI/2,Math.PI/2,edge,2);ctx.restore();
   ctx.setLineDash([]);
   line(0,0,length,0,ink,outer+8);line(0,0,length,0,c,outer);
   const count=Math.min(low?3:7,Math.floor(length/31));
   for(let i=1;i<=count;i++){
    const x=(i+(q-.5)*.28)*length/(count+1),h=a.ultimate?8:5;
    fill([[x-h,0],[x,-h],[x+h,0],[x,h]],white,2);
   }
  }else if(style==='b286PrismSweep'){
   ctx.rotate(angle);boundary(1.16);
   for(const d of [-1,1]){
    fill([[z*.24,0],[z*.61,d*z*.52],[z,d*z*.19],[z*.78,d*z*.05]],white,2.4);
    line(z*.57,d*z*.27,z*.89,d*z*.13,c,3);
   }
  }else if(prism){
   if(style!=='b286PrismNode')boundary();
   const R=style==='b286PrismPulse'?z*.96:z*.83;
   const corners=Array.from({length:3},(_,i)=>{
    const t=i*tau/3-Math.PI/2;return [Math.cos(t)*R,Math.sin(t)*R];
   });
   for(let i=0;i<3;i++){
    const p=corners[i],t=corners[(i+1)%3],u=t.map((v,j)=>v*.48+p[j]*.52);
    fill([[0,0],p,u],c,style==='b286PrismNode'?2.4:4);
    line(p[0]*.90,p[1]*.90,u[0],u[1],white,2.4);
   }
  }else if(style==='b261Punch'||style==='b261Drive'){
   ctx.rotate(angle);boundary(1.16);
   const doubled=style==='b261Drive';
   for(const d of (doubled?[-1,1]:[0])){
    const y=d*12;
    fill([[z*.24,y-4],[z*.60,y-8],[z*.93,y-9],[z,y-3],[z,y+5],[z*.92,y+10],[z*.66,y+8]],c,3.8);
    line(z*.40,y,z*.91,y,white,3.2);
   }
  }else{
   const inner=a.inner||0, warning=style==='b286QuakeWarning';
   boundary(Math.PI,inner);
   const wave=warning?inner+(r-inner)*.83:inner+(r-inner)*(.43+.55*q);
   const n=low?5:9;
   for(let i=0;i<n;i++){
    ctx.save();ctx.rotate(i*tau/n+(style==='b261Echo'?.17:0));
    const first=inner||wave*.25, end=Math.max(first+1,wave);
    fill([[first,0],[first+(end-first)*.38,-8],[end-4,-10],[end,0],[end-7,9],[first+(end-first)*.42,6]],c,style==='b261Ult'?4:2.8);
    line(first+(end-first)*.45,0,end-5,0,white,2.7);ctx.restore();
   }
   if(warning){arc(r*.94,-Math.PI/2,-Math.PI/2+tau*q,white,3);label('외곽 여진',-r*.76);}
   if(style==='b261Ult'&&a.count>1)label('붕괴 1/2',-r*.32);
   if(style==='b261Echo')label('외곽 여진 2/2',-r*.32);
  }
 }finally{ctx.restore();}
 return true;
}

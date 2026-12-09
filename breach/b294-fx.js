'use strict';

function b294LineArt(ctx, x, end, width, color, age, warning) {
 ctx.beginPath();
 ctx.moveTo(x,-width);ctx.lineTo(end,-width);
 ctx.moveTo(x,width);ctx.lineTo(end,width);
 ctx.strokeStyle=color;ctx.lineWidth=warning?2:4;
 ctx.setLineDash(warning?[8,6]:[]);ctx.stroke();ctx.setLineDash([]);
 const d=end-x;
 for(let i=0;i<3;i++){
  const px=x+d*(warning?(i+1)/4:(i*.29+age*.42)%1);
  ctx.beginPath();ctx.moveTo(px-9,-9);ctx.lineTo(px,0);ctx.lineTo(px-9,9);
  ctx.stroke();
 }
}

function drawB294Effect(ctx,f,team,low) {
 const style=f.style;
 if(!style?.startsWith('b294'))return false;
 const q=Math.max(0,Math.min(1,1-f.life/f.max)),r=f.r;
 const red=team!=null&&f.team!==team;
 const line=(x,y,xx,yy)=>{ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(xx,yy);ctx.stroke();};
 const arc=(x,y,radius,from,to)=>{ctx.beginPath();ctx.arc(x,y,radius,from,to);ctx.stroke();};
 ctx.save();
 try{
  ctx.translate(f.x,f.y);ctx.rotate(f.angle||0);
  ctx.lineCap='round';ctx.lineJoin='round';
  ctx.globalAlpha*=style.endsWith('Warn')?.88:Math.max(.18,1-q*.86);
  switch(style){
   case 'b294ArcWarn':
   case 'b294ArcStrike': {
    const warning=style.endsWith('Warn'),color=red?'#ff9793':'#ffc484';
    const width=f.art?.width||43;
    if(r>3){
     b294LineArt(ctx,-r,r,width,color,q,warning);
     if(!warning){
      ctx.strokeStyle='#fff4d6';ctx.lineWidth=low?4:8*(1-q)+2;
      line(-r,0,r,0);
     }
    }
    if(f.art?.blocked){
     const span=Math.min(width,18),back=Math.min(r,8);
     ctx.strokeStyle=warning?color:'#fff4d6';ctx.lineWidth=warning?3:4;
     line(r,-span,r,span);
     for(const side of [-1,1])line(r,side*span,r-back,side*(span-5));
    }
    break;
   }
   case 'b294ArcFreeze': {
    const edge=red?'#ffb292':'#9de6ff';
    const reach=r*(.56+.44*q);
    ctx.strokeStyle=edge;ctx.lineWidth=2.5;arc(0,0,r,0,Math.PI*2);
    const spokes=low?4:8;
    for(let i=0;i<spokes;i++){
     const a=i*Math.PI*2/spokes,ux=Math.cos(a),uy=Math.sin(a),x=ux*reach,y=uy*reach;
     const shoulder=reach*.62,wing=reach*.12;
     ctx.strokeStyle='#e0f5ff';ctx.lineWidth=2.4;
     line(ux*reach*.17,uy*reach*.17,x,y);
     line(ux*shoulder-uy*wing,uy*shoulder+ux*wing,x,y);
     line(x,y,ux*shoulder+uy*wing,uy*shoulder-ux*wing);
    }
    break;
   }
   case 'b294BloodSeal':
   case 'b294BloodMark':
    ctx.strokeStyle=f.art?.linked===false?'#c89ba5':red?'#ffa19e':'#ffb3cf';
    ctx.lineWidth=style.endsWith('Seal')?4:2.5;
    for(let i=0;i<(low?4:6);i++){
     ctx.save();ctx.rotate(i*Math.PI/(low?2:3)+q*.12);
     const p=r*(style.endsWith('Seal')?.62+q*.33:1);
     ctx.beginPath();ctx.moveTo(p*.76,-11);ctx.quadraticCurveTo(p+8,-6,p,7);ctx.lineTo(p*.82,14);ctx.stroke();
     ctx.restore();
    }
    break;
   case 'b294BloodDraw':
    ctx.strokeStyle=red?'#ff9689':'#ffbddd';ctx.lineWidth=low?3:5;
    ctx.beginPath();ctx.moveTo(-r,0);ctx.bezierCurveTo(-r/2,-24,r/4,22,r,0);ctx.stroke();
    ctx.strokeStyle='#fff1fa';ctx.lineWidth=1.5;
    line(r-16,-7,r,0);line(r-16,7,r,0);
    break;
   case 'b294Dive':
    ctx.strokeStyle=red?'#ffaea0':'#e7baff';ctx.lineWidth=4;
    for(const offset of [-12,12]){
     line(-r*q-20,offset,5,offset*.64);line(5,offset*.64,20,offset*.33);
    }
    break;
   case 'b294Landing': {
    const color=red?'#ffb094':'#f1c0ff';
    ctx.strokeStyle=color;ctx.lineWidth=4.8;
    const spread=r*(.28+.69*q);
    for(const side of [-1,1]){
     const x=side*spread;
     ctx.beginPath();ctx.moveTo(x,25);ctx.lineTo(x-side*13,15);
     ctx.lineTo(x-side*25,23);ctx.lineTo(side*21,26);ctx.stroke();
     ctx.beginPath();ctx.moveTo(side*14,25);ctx.quadraticCurveTo(x*.72,3,x,14);ctx.stroke();
     if(!low){ctx.lineWidth=2.3;line(x*.7,8,x*.77,-5);ctx.lineWidth=4.8;}
    }
    ctx.strokeStyle='#fff2f9';ctx.lineWidth=3;
    line(-14,24,0,-11+q*24);line(0,-11+q*24,14,24);
    break;
   }
   case 'b294RelayNode':
    ctx.strokeStyle=red?'#ffaaa8':'#95e8cd';ctx.lineWidth=3;
    for(const side of [-1,1]){
     ctx.save();if(side<0)ctx.rotate(Math.PI);
     ctx.beginPath();ctx.moveTo(r*.61,-16);ctx.lineTo(r*.76,-16);
     ctx.lineTo(r*.83,0);ctx.lineTo(r*.76,16);ctx.lineTo(r*.61,16);ctx.stroke();
     ctx.restore();
    }
    if(f.art?.blocked){ctx.setLineDash([4,7]);arc(0,0,r,0,Math.PI*2);}
    break;
   case 'b294StarWarn':
   case 'b294StarImpact': {
    const warning=style.endsWith('Warn');
    const color=red?'#ffc0ab':'#cad6ff',theta=[-1.4,-.5,.65,1.65,2.75,3.55];
    ctx.strokeStyle=color;ctx.lineWidth=warning?1.5:3.5;
    if(warning)ctx.setLineDash([4,9]);
    arc(0,0,r,0,Math.PI*2);ctx.setLineDash([]);
    const size=warning?(1-.46*q):(.25+.74*q);
    ctx.beginPath();
    for(const [i,t] of theta.entries()){
     const d=r*size*(i%2?.56:.8);
     const x=Math.cos(t)*d,y=Math.sin(t)*d;
     if(i===0)ctx.moveTo(x,y);else ctx.lineTo(x,y);
    }
    ctx.closePath();ctx.stroke();
    if(!warning){
     ctx.strokeStyle='#eef2ff';ctx.lineWidth=low?2.5:4.5;
     line(-r*.65*size,0,r*.65*size,0);
     if(!low){line(0,-r*.36*size,0,r*.36*size);}
    }
    break;
   }
   case 'b294RelayStrike':
    b294LineArt(ctx,-r,r,f.art?.width||48,red?'#ff9e99':'#b7cdff',q,false);
    ctx.strokeStyle='#eaf5ff';ctx.lineWidth=2;line(-r,0,r,0);
    break;
   default:return false;
  }
  return true;
 }finally{ctx.restore();}
}

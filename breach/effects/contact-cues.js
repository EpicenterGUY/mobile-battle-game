'use strict';

// Geometry only. The game owns visibility, shot exclusions, team selection,
// launch history, width scaling and style-aware drawing primitives.
const contactCueArt = {
 projectile(ctx,line,poly,x,y,an,c,r,len,ink) {
  ctx.save();
  try {
   ctx.translate(x,y);ctx.rotate(an);ctx.globalAlpha=.9;
   line(-len,0,0,0,'#101722',r*2.5);
   line(-len,0,0,0,ink,r*.65);
   poly([[r+1,0],[-r,-r],[-r*.5,0],[-r,r]],c,'#101722',.9);
  } finally {ctx.restore();}
 },
 shieldContact(ctx,line,poly,cue,hostile,low) {
  const q=1-cue.life/cue.max,broken=cue.art.broken,edge=hostile?'#ffb29d':'#a8edff';
  ctx.save();
  try {
   ctx.translate(cue.x,cue.y);ctx.rotate(cue.angle);ctx.globalAlpha*=1-q;
   const rim=cue.r*(broken?1+.28*q:1-.18*q);
   for(const side of [-1,1]){
    const spread=(broken?4+8*q:1)*side;
    poly([[rim-5,spread],[rim,spread+side*5],[rim-5,spread+side*12],
     [rim-8,spread+side*10]],'#212b3e',edge,2.4);
    if(broken&&!low)line(rim+4,spread+side*4,rim+9,spread+side*8,'#f5faff',1.6);
   }
   if(!broken)line(rim-4,0,rim+5,0,'#f5faff',2.2);
  } finally {ctx.restore();}
 },
 boundary(ctx,arcLine,line,x,y,r,a,lo,hi,c,w,hostile) {
  ctx.save();
  try {
   ctx.globalAlpha*=.94;
   arcLine(x,y,r,lo,hi,'#101722',w+2.1);
   ctx.setLineDash(hostile?[7,4]:[]);
   arcLine(x,y,r,lo,hi,c,w);
   ctx.setLineDash([]);
   if(a<Math.PI-.01)for(const n of [lo,hi]){
    line(x+Math.cos(n)*r,y+Math.sin(n)*r,x+Math.cos(n)*r*.84,y+Math.sin(n)*r*.84,c,w);
   }
  } finally {ctx.restore();}
 }
};

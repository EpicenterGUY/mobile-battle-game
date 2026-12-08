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

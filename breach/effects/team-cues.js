'use strict';

// The caller supplies the active Canvas and the engine's style-aware primitives.
const teamCueArt = {
 mark(ctx, arcLine, poly, x, y, enemy, alpha = .8, radius = 9) {
  const color = enemy ? '#ff9a8d' : '#a6ecff';
  const r = Math.max(6, Math.min(17, radius));
  ctx.save();
  try {
   ctx.globalAlpha *= alpha;
   ctx.translate(x,y);
   if (enemy) {
    const points = [[0,-r],[r,0],[0,r],[-r,0]];
    poly(points,undefined,'#101722',3);
    poly(points,undefined,color,1.7);
   } else {
    arcLine(0,0,r,0,Math.PI*2,'#101722',3);
    arcLine(0,0,r,0,Math.PI*2,color,1.7);
   }
  } finally {
   ctx.restore();
  }
 },

 beamEdge(ctx, line, x, y, endX, endY, enemy) {
  const color = enemy ? '#ff998b' : '#a6ecff';
  ctx.save();
  try {
   ctx.globalAlpha *= .78;
   ctx.setLineDash(enemy ? [7,5] : []);
   line(x,y,endX,endY,'#101722',6);
   line(x,y,endX,endY,color,4);
   ctx.setLineDash([]);
  } finally {
   ctx.restore();
  }
 },

 fieldBoundary(ctx, arcLine, line, r, enemy, support, warning) {
  const edge = enemy ? (support ? '#e6adad' : '#ff968d') : '#8dd8ed';
  const turn = Math.PI * 2;
  ctx.save();
  try {
   ctx.globalAlpha = enemy ? .94 : .84;
   arcLine(0,0,r,0,turn,'#101722',3.5);
   ctx.setLineDash(enemy ? [7,5] : []);
   arcLine(0,0,r,0,turn,edge,enemy ? 2 : 1.6);
   ctx.setLineDash([]);
   if (enemy && !support) {
    for (let j=0;j<4;j++) {
     const an=j*turn/4,x=Math.cos(an),y=Math.sin(an);
     line(x*r*.89,y*r*.89,x*r,y*r,edge,2);
    }
   } else if (support) {
    for (const sign of [-1,1]) {
     const y=sign*r*.78;
     line(-5,y,5,y,edge,1.6);
     line(0,y-5,0,y+5,edge,1.6);
    }
   }
   if (warning>0) {
    ctx.globalAlpha=.65+.35*warning;
    arcLine(0,0,r*.94,-Math.PI/2,-Math.PI/2+turn*warning,edge,enemy ? 3 : 2);
   }
  } finally {
   ctx.restore();
  }
 }
};

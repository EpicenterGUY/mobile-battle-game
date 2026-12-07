'use strict';

// Shape only; visibility, lifetime and team selection remain engine-owned.
function drawBreachTeamMark(ctx,x,y,enemy,alpha,r,clamp,poly,arcLine,TAU){const c=enemy?'#ff9a8d':'#a6ecff';ctx.save();try{ctx.globalAlpha*=alpha;ctx.translate(x,y);const z=clamp(r,6,17);if(enemy){poly([[0,-z],[z,0],[0,z],[-z,0]],undefined,'#101722',3);poly([[0,-z],[z,0],[0,z],[-z,0]],undefined,c,1.7);}else{arcLine(0,0,z,0,TAU,'#101722',3);arcLine(0,0,z,0,TAU,c,1.7);}}finally{ctx.restore();}}

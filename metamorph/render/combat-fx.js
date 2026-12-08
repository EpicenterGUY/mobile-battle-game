// L5D BEGIN FX
/* Visual-only layers; deterministic and bounded by graphics quality. */
const COMBAT_FX_QUALITY={low:{particles:3,glow:false,trail:1},standard:{particles:5,glow:true,trail:2},high:{particles:8,glow:true,trail:3}};
const COMBAT_FX_THEME=[['cut','#ffdbd0'],['time','#fff0c7'],['light','#e6fff5'],['toxin','#e0f8a0'],['optic','#d5eeff'],['steel','#f4dfb9'],['heat','#ffe4af'],['shadow','#d8c8ff'],['electric','#eaffff'],['wire','#ffe9ac'],['blood','#ffc2ce'],['prism','#e5f5ff'],['ballistic','#fff3d6'],['ballistic','#d9faff'],['cut','#ffe5ce'],['prism','#f4e9ff']];

COMBAT_FX_THEME.push(['ballistic','#ffe3b9']);
COMBAT_FX_THEME.push(['cut','#f2e6ff']);
COMBAT_FX_THEME.push(['prism','#e9fff6']);
COMBAT_FX_THEME.push(['ballistic','#fff0ca']);
COMBAT_FX_THEME.push(['wire','#ffd5e9']);
COMBAT_FX_THEME.push(['steel','#fff1c8']);
COMBAT_FX_THEME.push(['steel','#fff0d0']);
COMBAT_FX_THEME.push(['prism','#e8faff']);
COMBAT_FX_THEME.push(['prism','#efffe9']);
COMBAT_FX_THEME.push(['wire','#eaffdf']);
COMBAT_FX_THEME.push(['steel','#fff0f6']);
COMBAT_FX_THEME.push(['prism','#edfaff']);
COMBAT_FX_THEME.push(...[["optic","#f4ffff"],["steel","#f4ffff"],["cut","#f4ffff"],["light","#f4ffff"]]);
function fxBudget(){return COMBAT_FX_QUALITY[renderQuality]||COMBAT_FX_QUALITY.standard}
COMBAT_FX_THEME[36]=['steel','#ffe8c8'];COMBAT_FX_THEME[37]=['light','#d8fff3'];COMBAT_FX_THEME[38]=['electric','#e3edff'];COMBAT_FX_THEME[39]=['shadow','#f5dcff'];
function fxTheme(char){return COMBAT_FX_THEME[char]||COMBAT_FX_THEME[12]}
function fxShard(g,x,y,size,a,col){g.save();g.translate(x,y);g.rotate(a);g.fillStyle=col;g.beginPath();g.moveTo(size,0);g.lineTo(0,-size*.33);g.lineTo(-size*.63,0);g.lineTo(0,size*.33);g.closePath();g.fill();g.restore()}
function combatTexture(g,char,R,u,col,kind,angle,heavy=false){
 const [theme,hot]=fxTheme(char),q=fxBudget(),n=q.particles+(heavy&&renderQuality!=='low'?2:0),fade=1-clamp(u,0,1),field=kind==='field',r=Math.max(1,R);
 if(kind==='cue')return;
 g.save();g.globalAlpha*=field?.30:Math.max(0,fade)*.62;
 const rad=field?.60+.055*Math.sin(u*TAU):.22+.62*u;
 if(!field&&heavy&&q.glow&&u<.20)vfxGlow(g,0,0,Math.min(22,r*.19)*(1-u/.20),col);
 for(let i=0;i<n;i++){
  const a=angle+i*TAU/n+.28,cs=Math.cos(a),sn=Math.sin(a),x=cs*r*rad,y=sn*r*rad,d=Math.max(1,Math.min(8,r*.08)),w=heavy?2:1.25;
  if(theme==='cut'||theme==='shadow')vfxLine(g,[[x-sn*d*1.8,y+cs*d*1.8],[x+cs*d*.3,y+sn*d*.3],[x+sn*d,y-cs*d]],i%2?col:hot,w);
  else if(theme==='time'||theme==='optic'){g.save();g.translate(x,y);g.rotate(a-u*.7);vfxLine(g,[[-d,-d],[d,-d],[d,d*.3]],hot,w);g.restore()}
  else if(theme==='light'||theme==='toxin')vfxEllipse(g,x,y,d*(theme==='toxin'?1.2:.45),d*.65,i%2?col:hot,w);
  else if(theme==='steel'||theme==='prism'||theme==='blood')fxShard(g,x,y,d,a+(theme==='prism'?u*2:0),i%2?col:hot);
  else if(theme==='heat'){vfxLine(g,[[x-cs*d*.8,y-sn*d*.8],[x+cs*d*.75,y+sn*d*.75]],hot,w*1.5);if(q.glow&&i%3===0)vfxGlow(g,x,y,d*.65,col)}
  else if(theme==='electric')vfxLine(g,[[x-cs*d,y-sn*d],[x-sn*d*.6,y+cs*d*.6],[x+cs*d,y+sn*d]],hot,w);
  else if(theme==='wire'){vfxLine(g,[[x-sn*d,y+cs*d],[x+sn*d,y-cs*d]],hot,w);fxShard(g,x,y,d*.4,a,col)}
  else vfxLine(g,[[x-cs*d,y-sn*d],[x+cs*d*.85,y+sn*d*.85]],hot,w);
 }
 g.restore();
}
function muzzleFlash(s,p){const m=s.muzzle;if(!m||!Number.isFinite(m.x+m.y)||!['sniper','bullet','arrow','orb','rune','thrust'].includes(s.style))return;
 const life=s.style==='sniper'?.15:.105;fx.push({type:'muzzleFlash',x:m.x,y:m.y,r:.7,c:s.c,owner:p,style:s.style,heavy:!!s.heavy,cassianSingle:!!(s.cassianSingle||s.cassianVolley),angle:Math.atan2(m.uy,m.ux),life,max:life});
}
function drawMuzzleFlash(f,a,t){
 const q=fxBudget(),R=characterRadius(),hot=fxTheme(f.owner?.char)[1],r=R*(f.heavy?.80:f.style==='sniper'?.59:.37),fade=clamp(t,0,1);
 if(f.owner!==me&&(!f.owner?.alive||!sight(me,f.owner)))return;
 ctx.save();ctx.translate(a.x,a.y);ctx.rotate(f.angle);ctx.globalAlpha*=fade;
 if(f.cassianSingle){ctx.fillStyle=hot;ctx.beginPath();ctx.moveTo(0,-r*.18);ctx.lineTo(r*.96,0);ctx.lineTo(0,r*.18);ctx.closePath();ctx.fill();ctx.restore();return}
 if(q.glow&&f.style!=='arrow')vfxGlow(ctx,0,0,r*.9*fade,f.c);
 if(['orb','rune'].includes(f.style)){vfxEllipse(ctx,0,0,r*.65,r*.65,f.c,2);fxShard(ctx,r*.25,0,r*.45,0,hot)}
 else if(f.style==='arrow'){angularLine(ctx,[[-r*.45,-r*.25],[0,0],[-r*.45,r*.25]],f.c,1.4)}
 else{ctx.fillStyle=hot;ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(r*.33,-r*.36);ctx.lineTo(r*.60,-r*.13);ctx.lineTo(r*1.38,0);ctx.lineTo(r*.60,r*.13);ctx.lineTo(r*.33,r*.36);ctx.closePath();ctx.fill();for(let i=0;i<q.particles;i++){let ang=(i-(q.particles-1)/2)*.17,d=r*(.7+(1-fade)*1.2);vfxLine(ctx,[[d*.63*Math.cos(ang),d*.63*Math.sin(ang)],[d*Math.cos(ang),d*Math.sin(ang)]],f.c,1.4)}}
 ctx.restore();
}
function visibleShotTrail(s,v,maxPixels){
 let limit=Math.min(maxPixels,Math.max(0,v.travel*scale)),ux=Math.cos(v.angle),uy=Math.sin(v.angle);
 if(limit<=.1)return 0;let allowed=0;
 for(let j=1;j<=4;j++){let d=limit*j/4,pt={x:v.x-ux*d/scale,y:v.y-uy*d/scale};if(!groundSight(me,pt))break;allowed=d}
 return allowed;
}

function angularLine(g,pts,col,w){g.beginPath();pts.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.strokeStyle=col;g.lineWidth=w;g.lineCap='butt';g.lineJoin='bevel';g.stroke()}
function vfxLine(g,pts,col,w){g.beginPath();pts.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.strokeStyle=col;g.lineWidth=w;g.lineCap='round';g.stroke()}
function vfxEllipse(g,x,y,rx,ry,col,w){g.beginPath();g.ellipse(x,y,Math.max(.1,rx),Math.max(.1,ry),0,0,TAU);g.strokeStyle=col;g.lineWidth=w;g.stroke()}
function vfxGlow(g,x,y,R,col){if(R<=.1)return;let gr=g.createRadialGradient(x,y,0,x,y,R);gr.addColorStop(0,'#fff8df');gr.addColorStop(.3,col);gr.addColorStop(1,'#ffffff00');g.fillStyle=gr;g.fillRect(x-R,y-R,R*2,R*2)}
function vfxSparks(g,R,H,v,col,n=6){for(let i=0;i<n;i++){let a=i*TAU/n+.37,x=Math.cos(a)*R*(.32+v*.72),y=Math.sin(a)*R*(.32+v*.72);vfxLine(g,[[x*.78,y*.78],[x,y]],col,Math.max(1.2,R*.025));}}
function vfxRibbon(g,angle,R,H,width,col,v,span=1.1){
 const arc=(radius)=>Array.from({length:17},(_,i)=>{let u=i/16,q=angle+(u-.5)*span*2+v*.30;return [Math.cos(q)*radius,Math.sin(q)*radius]});
 let outer=arc(R),inner=arc(Math.max(1,R-width)).reverse();
 g.beginPath();outer.concat(inner).forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.closePath();
 let gr=g.createRadialGradient(0,0,Math.max(0,R-width),0,0,R);gr.addColorStop(0,'#ffffff00');gr.addColorStop(.62,col);gr.addColorStop(1,'#fff6df');g.fillStyle=gr;g.fill();vfxLine(g,outer,'#fff4d6',Math.max(1.3,width*.10));
}
function vfxWave(g,R,v,col,w=3){vfxEllipse(g,0,0,R*(.62+.38*v),R*(.62+.38*v),col,w);}
function drawSelfAura(p,a,r,pose){
 if(!isSelfMotion(p,pose))return false;
 const k=p.cast?.kind==='skill'?p.cast.k:p.releaseMotion?.k,release=pose.phase==='release',guard=pose.phase==='guard',v=pose.age,e=guard?.65:pose.energy;
 if(e<=.015)return true;
 if(!guard&&pose.phase==='windup'&&previewGeometry(p,k,p.cast).some(g=>g.r>0&&g.kind!=='supportRange'&&g.kind!=='support'))return true;
 if(release&&fx.some(f=>f.type==='spell'&&f.owner===p&&f.k===k&&f.selfCast))return true;
 const heal=['heal','recall'].includes(pose.family),def=guard||pose.family==='guard',col=def?'#9bd4e1':heal?'#9de9b6':C[p.char].color,R=r*(release?2.4+.65*v:2.15+.20*e)*(pose.ult?1.16:1);
 ctx.save();ctx.translate(a.x,a.y);ctx.globalAlpha*=release?Math.max(0,1-v)*.85:guard?.55:.38+e*.48;
 if(def){vfxEllipse(ctx,0,0,R*.80,R*.80,col,Math.max(2,r*.12));}
 else if(heal){vfxWave(ctx,R,v,col,Math.max(2,r*.10));for(let j=0;j<4;j++){let q=j*TAU/4+.65,x=Math.cos(q)*R*.7,y=Math.sin(q)*R*.7,d=r*.17;vfxLine(ctx,[[x-d,y],[x+d,y]],col,r*.075);vfxLine(ctx,[[x,y-d],[x,y+d]],col,r*.075)}}
 else{vfxWave(ctx,R,v,col,Math.max(2,r*.12));if(release)vfxSparks(ctx,R,0,v,col,5)}
 ctx.restore();return true;
}
// Slot-specific preparation only: no aim, grip, recovery or hitbox changes.

/* Family-aware preparation, anchored to the existing hand/muzzle rig. */
function castPrepArt(g,clip,R,u,col,hot,quality=renderQuality){
 const low=quality==='low',n=low?2:clip.k===3?4:3,w=Math.max(.75,R*.11),family=clip.family,group=clip.group,reach=R*(1.15-.40*u),L=(pts,c=col,l=w)=>angularLine(g,pts,c,l),A=(rr,a,b,c=col,l=w)=>{g.beginPath();g.arc(0,0,Math.max(.1,rr),a,b);g.strokeStyle=c;g.lineWidth=l;g.stroke()},P=(r,a)=>[r*Math.cos(a),r*Math.sin(a)];
 g.save();
 if(family==='shot'||group==='aim'){for(const s of [-1,1]){L([[-reach,s*R*.48],[-R*.2,s*R*.20],[R*.42,s*R*.08]],col);L([[R*.48,s*R*.32],[R*.72,s*R*.16]],hot,w*.7)}}
 else if(family==='slash'||family==='slam'||family==='dash'){for(let j=0;j<n;j++){const a=-.7+j*1.4/Math.max(1,n-1);L([P(reach*.45,a-.25),P(reach,a),P(reach*.82,a+.16)],j%2?hot:col,w*1.2)}}
 else if(family==='guard'){for(const s of [-1,1])L([[s*reach,-R*.57],[s*reach*.65,-R*.22],[s*reach*.65,R*.32],[s*reach*.42,R*.63]],col,w*1.4)}
 else if(family==='heal'||family==='recall'||group==='drain'){for(let j=0;j<n;j++){const a=j*TAU/n-u*.45;L([P(reach,a-.15),P(reach*.63,a),P(reach,a+.15)],hot)}}
 else if(family==='scan'){for(let j=0;j<n;j++){let a=j*TAU/n-u*1.4;A(reach,a,a+.55,col);L([P(reach*.8,a),P(reach,a)],hot,w*.7)}}
 else if(family==='summon'){for(let j=0;j<n;j++){const a=j*TAU/n;L([P(reach,a),P(reach*.78,a+.23),P(reach*.48,a)],col);L([P(reach*.78,a+.23),P(reach*.55,a+.38)],hot,w*.7)}}
 else{for(let j=0;j<n;j++){let a=j*TAU/n+u*.7;A(reach,a,a+.65,col);L([P(reach*.52,a+.26),P(reach*.84,a+.26)],hot,w*.75)}}
 if(clip.k===3&&!low){for(let j=0;j<4;j++){let a=j*TAU/4;A(R*1.12,a-.14,a+.14,hot,w*.6)}}
 if(clip.variant!=null&&!low){const z=R*.23;L([[-z,0],[0,-z],[z,0],[0,z],[-z,0]],hot,w*.65)}
 g.restore()
}
function drawCastSignature(g,p,r,pose,rig){
 const clip=pose.skillClip;if(!clip||pose.phase!=='windup')return;
 const u=clamp(pose.age,0,1),e=Math.sin(Math.PI*u*.82),col=C[p.char].color,hot=fxTheme(p.char)[1];
 const h=pose.family==='shot'?muzzleLocal(rig,pose):rig.two?rig.main:rig.off;
 const x=pose.family==='shot'?h.x-pose.shiftX:h.x,y=pose.family==='shot'?h.y-pose.shiftY:h.y,R=Math.max(4,r*(clip.k===3?.52:.32));
 g.save();g.translate(x,y);g.rotate(pose.ang);g.globalAlpha*=e*.82;castPrepArt(g,clip,R,u,col,hot);g.restore();
}
function drawMotionCharge(p,a,r,pose,rig=handRig(p,r,pose)){
 if(pose.energy<=.02||pose.phase==='work'||p.char===19&&pose.phase.startsWith('basic'))return;
 if(pose.skillClip&&pose.phase==='release'&&pose.family!=='shot')return;
 if(!pose.skillClip&&drawSelfAura(p,a,r,pose))return;
 const e=pose.energy,col=C[p.char].color,release=/release/i.test(pose.phase),basic=pose.phase.startsWith('basic'),v=pose.age,f=pose.family;
 ctx.save();ctx.translate(a.x+pose.shiftX,a.y+pose.shiftY);ctx.globalAlpha*=release?Math.max(.05,e)*.83:.28+e*.54;
 drawCastSignature(ctx,p,r,pose,rig);
 if(pose.skillClip&&!release&&f!=='shot'){const h=rig.two?rig.main:rig.off;ctx.save();ctx.translate(h.x,h.y);signatureEffect(ctx,pose.skillClip,r*.46,.25+v*.4,col,'cue',pose.ang);ctx.restore();ctx.restore();return}
 if(f==='slash'||f==='slam'){if(release&&!basic&&v<.55)vfxRibbon(ctx,pose.ang,r*(1.95+v*.45),0,r*.49,col,v,1.20);else if(!release)vfxGlow(ctx,rig.main.x,rig.main.y,r*.28*e,col);}
 else if(f==='shot'){if(!release&&rig.style!=='arrow'){const tip=muzzleLocal(rig,pose);vfxGlow(ctx,tip.x-pose.shiftX,tip.y-pose.shiftY,r*.23*e,col);}}
 else if(f==='dash'){ctx.rotate(pose.ang);for(let i=0;i<3;i++)vfxLine(ctx,[[-r*(1.2+v*.5),r*(-.45+i*.45)],[-r*.45,r*(-.45+i*.45)]],col,2);}
 else{vfxGlow(ctx,rig.off.x,rig.off.y,r*(.25+e*.25),col);if(release&&!basic)vfxSparks(ctx,r*1.6,0,v,col,5)}
 ctx.restore();
}
// L5D END FX

'use strict';
// L5B BEGIN 0
// Two independent gauntlets, driven by the same transform as the held weapon.
const HAND_LOOK=[
{type:'plate',size:1.05,metal:'#b6bfc4'},{type:'clock',size:.96,metal:'#b0a8d9'},{type:'light',size:.94,metal:'#e6d7aa'},
{type:'venom',size:1.02,metal:'#93ad78'},{type:'scope',size:.94,metal:'#a7c2d3'},{type:'heavy',size:1.25,metal:'#c1c5ba'},
{type:'fire',size:1.10,metal:'#ca8966'},{type:'claw',size:.93,metal:'#a69aca'},{type:'volt',size:1.02,metal:'#91d6df'},
{type:'joint',size:.91,metal:'#c5ad79'},{type:'blood',size:1.00,metal:'#d49aa9'},{type:'mirror',size:1.00,metal:'#c8e5e9'},{type:'scope',size:1,metal:'#a7b9a2'},{type:'scope',size:1.1,metal:'#a2c7d9'},{type:'heavy',size:1.18,metal:'#d4aa85'},{type:'mirror',size:1.0,metal:'#c2b3e2'}];
HAND_LOOK.push({type:'scope',size:1.1,metal:'#c4a888'});
HAND_LOOK.push({type:'shadow',size:.94,metal:'#b1a2c8'});
HAND_LOOK.push({type:'light',size:.95,metal:'#c7e0da'});
HAND_LOOK.push({type:'scope',size:.94,metal:'#c5ad85'});
HAND_LOOK.push({type:'shadow',size:.91,metal:'#e2b2cf'});
HAND_LOOK.push({type:'heavy',size:1.08,metal:'#d4bd94'});
HAND_LOOK.push({type:'heavy',size:1.1,metal:'#c7b7a4'});
HAND_LOOK.push({type:'light',size:.94,metal:'#c5dbe8'});
HAND_LOOK.push({type:'light',size:.92,metal:'#c7dcc2'});
HAND_LOOK.push({type:'scope',size:1,metal:'#b0bdae'});
HAND_LOOK.push({type:'heavy',size:1.1,metal:'#c5b4bd'});
HAND_LOOK.push({type:'light',size:.94,metal:'#b8d5e3'});
HAND_LOOK[28]={"type":"scope","size":0.98,"metal":"#c1e4ee"};
HAND_LOOK[29]={"type":"heavy","size":1.25,"metal":"#c6b69a"};
HAND_LOOK[30]={"type":"claw","size":0.93,"metal":"#b3d1ba"};
HAND_LOOK[31]={"type":"light","size":0.94,"metal":"#ead9e1"};
const GRIP_POINTS={slash:[-10,0],great:[-8,0],dagger:[-8,0],thrust:[-10,0],orb:[-8,0],rune:[-10,7],bullet:[-7,5],sniper:[-5,3],bash:[-9,0],arrow:[7,0]};
const RIG_SIZE={arrow:2.08,great:2.05,thrust:1.92,sniper:2.12,bullet:1.62,dagger:1.26};
function rigSize(style,r){return r*(RIG_SIZE[style]||1.60)}
function secondaryGrip(style,draw=0){return style==='arrow'?[-6-6*draw,0]:style==='sniper'?[9,-1]:style==='bullet'?[4,-2]:style==='great'?[-14,0]:[-3,0]}
function isGun(style){return style==='sniper'||style==='bullet'}
// Signed side projection preserves the upright side of an asymmetric weapon.
 // Smooth through a vertical heading; no 180-degree tip reversal or binary flip.
function gunSide(theta){const x=clamp(Math.cos(theta)/.48,-1,1);return x*(1.5-.5*x*x)}
function weaponSide(style,theta){
 // Bow limbs and shield outline are bilateral; keep their readable full width.
 return style==='bash'||style==='fist'?1:gunSide(theta);
}
function twoHandRest(style,theta,r){
 if(isGun(style))return armRotate(.97*r,.23*r*gunSide(theta),theta);
 const grip=GRIP_POINTS[style],off=secondaryGrip(style),unit=rigSize(style,r)/32;
 return armRotate(.96*r-(off[0]-grip[0])*unit*.5,.23*r*gunSide(theta)-(off[1]-grip[1])*unit*.5,theta);
}
// Resolve a whole rigid assembly analytically along its local side normal.
// Positive local side is fixed for the character, including rear-facing poses.
function solveRigClearance(q,r){
 const min=.96*r;
 if(!q.weapon)return q;
 if(!q.two){
 const len=Math.hypot(q.main.x,q.main.y)||1,ux=q.main.x/len,uy=q.main.y/len;let extra=Math.max(0,min-len);
 if(q.style==='rune'){
  const ax=Math.cos(q.theta),ay=Math.sin(q.theta),unit=q.sz/32;
  const support=unit*(14*Math.abs(ux*ax+uy*ay)+10*Math.abs(-ux*ay+uy*ax));
  extra=Math.max(extra,.64*r+support-(q.weapon.x*ux+q.weapon.y*uy));
 }
 const dx=ux*extra,dy=uy*extra;q.main.x+=dx;q.main.y+=dy;q.weapon.x+=dx;q.weapon.y+=dy;return q;
 }
 if(isGun(q.style)){const ax=Math.cos(q.theta),ay=Math.sin(q.theta),nx=-ay,ny=ax;let push=0;for(const h of [q.main,q.off]){const x=h.x*ax+h.y*ay,y=h.x*nx+h.y*ny;const bound=Math.sqrt(Math.max(0,min*min-y*y));push=Math.max(push,bound-x)}if(push>0)for(const h of [q.main,q.off,q.weapon]){h.x+=ax*push;h.y+=ay*push}return q}
 const nx=-Math.sin(q.theta),ny=Math.cos(q.theta),ax=Math.cos(q.theta),ay=Math.sin(q.theta);
 if(q.style==='arrow'){
  const unit=q.sz/32,along=q.weapon.x*ax+q.weapon.y*ay;let push=Math.max(0,.82*r+2*unit-along);for(const h of [q.main,q.off]){const x=h.x*ax+h.y*ay,y=h.x*nx+h.y*ny;push=Math.max(push,Math.sqrt(Math.max(0,min*min-y*y))-x)}for(const h of [q.main,q.off,q.weapon]){h.x+=ax*push;h.y+=ay*push}return q;
 }
 let push=0;
 for(const h of [q.main,q.off]){const x=h.x*ax+h.y*ay,y=h.x*nx+h.y*ny;const bound=Math.sqrt(Math.max(0,min*min-y*y));push=Math.max(push,bound-x)}
 if(push>0)for(const h of [q.main,q.off,q.weapon]){h.x+=ax*push;h.y+=ay*push}
 return q;
}
// No arm skeleton: two small hands move with the actual weapon grip coordinates.
function armRotate(x,y,t){return {x:x*Math.cos(t)-y*Math.sin(t),y:x*Math.sin(t)+y*Math.cos(t)}}
// Hands are real grip points. Idle weapons rest beside the silhouette; strike paths
// move around the body, with preparation, acceleration, follow-through and recovery.
// Screen-space side poses, world-space attacks; the grip assembly moves as one unit.
function weaponOffset(x,y,theta,mirror=1){return armRotate(x,y*mirror,theta)}
// Distinct one-hand and two-hand stances. Rest movement fades out before
// the actual attack; two-hand animation always moves the complete assembly.
const HAND_GESTURES=[
 [1.12,.055,.19,.46],[.78,.085,.11,.62],[.88,.09,.10,.70],[.94,.04,.12,.35],
 [1.03,.045,.10,.32],[.70,.035,.09,.28],[.82,.045,.14,.38],[1.35,.07,.24,.62],
 [1.18,.06,.17,.55],[1.06,.04,.13,.34],[.90,.085,.12,.72],[.92,.09,.12,.67],[.68,.025,.065,.18]
,[.60,.025,.07,.20],[1.4,.07,.22,.48],[.85,.085,.12,.64]];
HAND_GESTURES.push([.9,.035,.1,.28]);
HAND_GESTURES.push([1.28,.065,.21,.55]);
HAND_GESTURES.push([.95,.075,.13,.65]);
HAND_GESTURES.push([1.21,.065,.14,.35]);
HAND_GESTURES.push([.9,.06,.22,.62]);
HAND_GESTURES.push([.86,.07,.18,.55]);
HAND_GESTURES.push([1.06,.055,.14,.62]);
HAND_GESTURES.push([.98,.07,.12,.65]);
HAND_GESTURES[24]=[1.02,.06,.12,.62];
HAND_GESTURES[25]=[1.12,.06,.14,.45];
HAND_GESTURES[26]=[.90,.08,.19,.58];
HAND_GESTURES[27]=[1.04,.06,.15,.62];
HAND_GESTURES.push([1.05,.06,.14,.44],[.82,.075,.18,.58],[1.3,.075,.2,.48],[.97,.06,.14,.64]);
function usesTwoHands(char,style){return style==='sniper'||style==='arrow'||style==='great'||style==='thrust'||(style==='bullet'&&char!==3&&char!==19)}
function handRestMotion(p,pose,now){
 const [cadence,lift,swing,follow]=HAND_GESTURES[p.char]||HAND_GESTURES[0];
 // Idle is a stable grip, not a looping oscillation. The visual walk cycle
 // uses a continuous travelled distance, not the resettable combat counter.
 const gait=(Number.isFinite(p.handTravel)?p.handTravel:0)*1.45*cadence,step=Math.sin(gait);
 const speed=clamp(p.handWalkWeight||0,0,1),style=weapons[p.weapon].style,heavy=style==='great'||style==='bash'||style==='sniper'||p.char===16||p.char===22,gun=['bullet','sniper','arrow'].includes(style),amp=Math.min(swing,heavy?.10:.13)*speed;
 // Heavy grips stay braced; free hands and lighter weapons follow the gait.
 const back=clamp(p.handBackpedal||0,0,1),pace=1-.35*back;
 return {main:step*amp*(heavy?.18:gun?.22:.42)*pace,off:Math.sin(gait+.7)*amp*(heavy?.30:.65)*pace,
 radial:Math.cos(gait*2)*amp*(heavy?.12:.20)*pace,follow:Math.min(follow,.45)};
}
// Skill-only visual phrasing: normalized anticipation, follow-through and gesture.
// The impact remains at the existing cast boundary; projectile rigs are untouched.
const SKILL_PHRASING={
 cross:[.42,.28,1.25,.72],slashes:[.48,.56,.85,1.12],cracks:[.69,.61,1.4,1.18],
 crescent:[.36,.36,.68,.90],bloodcut:[.51,.43,1.05,1.06],shock:[.64,.32,1.3,.90],
 debris:[.44,.32,1.45,.76],streak:[.35,.24,1.5,.65],rewind:[.57,.43,.86,.85],
 plates:[.62,.38,1.1,.84],fortress:[.73,.55,1.4,1.2],membrane:[.51,.48,.95,1.1],
 vent:[.42,.36,1.25,.92],rise:[.38,.54,.78,1.16],clock:[.70,.42,1.15,.95],
 grid:[.58,.48,1.0,1.10],net:[.60,.56,1.12,1.15],wire:[.46,.32,1.28,.82],
 mark:[.68,.25,1.25,.78],drain:[.42,.57,.75,1.18],prism:[.55,.42,.95,1.08],
 reflect:[.41,.46,.83,1.16],nova:[.70,.62,1.4,1.2],pillar:[.66,.57,1.3,1.12],
 deploy:[.60,.32,1.15,.82],scan:[.72,.38,1.2,.88],rings:[.43,.54,.8,1.12],
 echo:[.49,.46,.86,1.14],veil:[.35,.48,.75,.98],moon:[.72,.63,1.32,1.2]
};
const SKILL_PHRASING_OVERRIDES={
 cairn_dash:[.34,.22,1.5,.74],cairn_dance:[.40,.58,.83,1.13],cairn_oath:[.70,.62,1.4,1.20],
 bastion_shock:[.66,.32,1.35,.94],razen_cross:[.35,.30,1.45,.76],razen_final:[.73,.56,1.5,1.16],
 silka_crescent:[.43,.45,.82,1.06],silka_cycle:[.53,.66,.70,1.23],
 baltheon_cleave:[.60,.54,1.08,1.12],baltheon_final:[.76,.65,1.45,1.24],
 terkan_q:[.57,.30,1.45,.92],terkan_r:[.76,.62,1.55,1.21]
};
const BASIC_SKILL_PHRASING=[[[34,24,150,74],[62,35,130,90],[40,58,83,113],[70,62,140,120]],[[46,35,82,105],[74,46,145,112],[55,36,110,95],[78,62,135,125]],[[49,39,95,108],[61,48,80,120],[36,29,135,85],[76,58,125,125]],[[45,32,118,85],[63,45,90,104],[51,48,105,115],[72,66,115,130]],[[60,34,145,80],[73,40,150,96],[69,45,135,88],[81,61,140,118]],[[66,32,135,94],[58,39,110,100],[38,28,155,75],[78,60,120,128]],[[43,41,115,80],[51,52,78,116],[65,46,145,105],[77,68,138,132]],[[29,22,158,78],[39,41,85,111],[31,27,148,82],[68,55,120,119]],[[47,35,132,94],[64,44,98,110],[33,31,155,83],[79,63,148,127]],[[58,30,138,87],[68,44,125,98],[32,24,160,90],[75,56,146,121]],[[42,38,112,102],[60,51,87,122],[49,55,79,118],[80,65,129,134]],[[52,38,110,106],[67,43,115,114],[41,50,91,120],[75,64,141,131]],[[71,39,152,76],[80,46,128,91],[33,26,162,84],[84,62,158,110]],[[68,42,150,84],[57,46,112,105],[35,29,151,79],[83,68,145,124]],[[30,25,160,76],[48,38,120,96],[35,30,145,76],[73,56,150,116]],[[44,44,103,93],[50,55,82,113],[37,42,95,118],[76,67,117,130]],[[48,36,128,88],[56,44,112,91],[34,38,147,80],[69,65,134,117]],[[43,45,82,106],[54,38,126,98],[36,49,120,108],[53,66,70,123]],[[46,48,94,111],[59,52,84,124],[47,56,90,118],[74,69,109,135]],[[42,36,132,84],[55,45,108,98],[31,28,156,78],[66,63,139,116]],[[45,40,122,106],[62,48,95,112],[40,34,135,97],[78,64,120,133]],[[60,54,108,112],[65,41,117,96],[39,36,142,85],[76,65,145,124]],[[57,30,145,92],[64,42,115,104],[41,38,138,88],[76,62,155,121]],[[51,36,127,89],[32,30,153,82],[59,48,112,116],[80,64,131,128]],[[50,40,120,94],[60,49,92,120],[48,46,105,115],[77,67,118,132]]].map(row=>row.map(v=>v.map(n=>n/100)));
BASIC_SKILL_PHRASING.push([[.67,.34,1.36,.85],[.34,.29,1.5,.82],[.52,.48,1.1,1.13],[.78,.62,1.38,1.19]]);
BASIC_SKILL_PHRASING.push([[.66,.34,1.36,1.1],[.44,.44,.94,1.2],[.35,.52,1.44,1.05],[.81,.62,1.52,1.26]]);
BASIC_SKILL_PHRASING.push([[.52,.36,1.2,.90],[.57,.48,.9,1.13],[.42,.52,.95,1.16],[.76,.66,1.22,1.28]]);
BASIC_SKILL_PHRASING.splice(0,4,...[[[0.27,0.36,1.65,0.9],[0.69,0.25,1.35,1.06],[0.38,0.72,0.83,1.23],[0.81,0.7,1.42,1.36]],[[0.48,0.27,0.84,1.22],[0.79,0.42,1.5,1.18],[0.56,0.42,1.06,1.17],[0.84,0.66,1.36,1.32]],[[0.52,0.32,1.06,1.19],[0.69,0.48,0.78,1.3],[0.36,0.3,1.46,0.94],[0.83,0.62,1.27,1.35]],[[0.45,0.32,1.18,0.96],[0.67,0.49,0.82,1.24],[0.55,0.49,0.95,1.31],[0.8,0.68,1.17,1.4]]]);
BASIC_SKILL_PHRASING.splice(4,4,...[[[0.59,0.31,1.43,0.86],[0.77,0.34,1.28,1.1],[0.68,0.44,1.38,1.08],[0.82,0.6,1.43,1.29]],[[0.7,0.39,1.25,1.16],[0.58,0.36,1.06,1.06],[0.36,0.3,1.56,0.84],[0.79,0.64,1.2,1.35]],[[0.43,0.39,1.3,0.94],[0.66,0.48,0.91,1.23],[0.64,0.61,1.23,1.18],[0.82,0.7,1.48,1.4]],[[0.29,0.24,1.6,0.84],[0.42,0.31,0.88,1.15],[0.27,0.28,1.62,0.84],[0.68,0.57,1.4,1.3]]]);
BASIC_SKILL_PHRASING.splice(8,4,...[[[0.37,0.35,1.53,0.92],[0.65,0.36,1.08,1.14],[0.49,0.52,1.4,1.15],[0.79,0.65,1.46,1.34]],[[0.56,0.31,1.37,0.9],[0.67,0.44,1.12,1.11],[0.49,0.38,1.28,0.98],[0.81,0.61,1.25,1.35]],[[0.45,0.48,1.2,1.06],[0.65,0.47,0.92,1.27],[0.58,0.52,1.1,1.19],[0.83,0.66,1.38,1.4]],[[0.48,0.35,1.25,0.99],[0.7,0.31,1.2,1.08],[0.58,0.51,1.06,1.16],[0.8,0.64,1.39,1.38]]]);
BASIC_SKILL_PHRASING.splice(12,4,...[[[0.55,0.29,1.58,0.89],[0.65,0.35,1.12,1.02],[0.29,0.27,1.57,0.82],[0.83,0.47,1.62,1.15]],[[0.72,0.4,1.27,1.05],[0.62,0.4,1.06,1.12],[0.34,0.29,1.5,0.85],[0.86,0.62,1.36,1.32]],[[0.26,0.29,1.62,0.87],[0.55,0.28,1.31,1.06],[0.28,0.31,1.57,0.89],[0.65,0.63,1.52,1.31]],[[0.51,0.38,1.15,1.09],[0.55,0.43,1.09,1.14],[0.44,0.49,0.88,1.2],[0.81,0.66,1.35,1.37]]]);
BASIC_SKILL_PHRASING.splice(16,4,...[[[0.48,0.34,1.48,0.91],[0.67,0.43,1.05,1.19],[0.36,0.35,1.48,0.94],[0.72,0.55,1.35,1.26]],[[0.48,0.67,1.03,1.23],[0.53,0.35,1.38,1.02],[0.38,0.59,1.24,1.18],[0.77,0.72,1.1,1.38]],[[0.57,0.39,1.16,1.08],[0.66,0.47,0.92,1.22],[0.47,0.46,1.11,1.16],[0.82,0.62,1.26,1.36]],[[0.32,0.29,1.59,0.88],[0.61,0.4,1.12,1.1],[0.3,0.31,1.55,0.9],[0.72,0.51,1.45,1.3]]]);
BASIC_SKILL_PHRASING.splice(20,4,...[[[0.47,0.45,1.15,1.12],[0.62,0.44,1.04,1.2],[0.35,0.3,1.46,0.9],[0.82,0.63,1.28,1.38]],[[0.58,0.55,1.14,1.18],[0.65,0.35,1.08,1.15],[0.36,0.36,1.48,0.94],[0.79,0.67,1.2,1.35]],[[0.72,0.36,1.26,1.27],[0.63,0.34,0.96,1.14],[0.42,0.34,1.32,1.03],[0.84,0.49,1.22,1.42]],[[0.42,0.32,1.47,0.94],[0.29,0.28,1.51,0.87],[0.57,0.43,1.21,1.1],[0.81,0.63,1.35,1.36]]]);
function skillPhrasing(s){
 if(s.originMotion)return s.originMotion;
 const a=(s.variant==null?BASIC_SKILL_PHRASING[s.char]?.[s.k]:null)||SKILL_PHRASING[s.motif]||[.54,.43,1,1];
 return {ready:a[0],sweep:a[1],tempo:a[2],gesture:a[3]};
}
function skillGesture(v,pre,phrasing){
 const t=clamp(v,0,1),q=pre?Math.pow(t,phrasing.tempo):1-Math.pow(t,1/phrasing.tempo);
 return easeMotion(q);
}
// Only normalized animation phases; attack windup/recovery simulation is unchanged.
const ORIGIN_BASIC_BEATS=[{ready:.37,sweep:.48,hold:.32},{ready:.30,sweep:.29,hold:.30},{ready:.57,sweep:.43,hold:.42},{ready:.48,sweep:.36,hold:.36},{ready:.55,sweep:.32,hold:.38},{ready:.68,sweep:.41,hold:.40},{ready:.64,sweep:.59,hold:.37},{ready:.25,sweep:.27,hold:.26},{ready:.36,sweep:.33,hold:.32},{ready:.62,sweep:.31,hold:.42},{ready:.49,sweep:.45,hold:.37},{ready:.57,sweep:.38,hold:.40},{ready:.64,sweep:.28,hold:.31},{ready:.72,sweep:.39,hold:.44},{ready:.24,sweep:.25,hold:.27},{ready:.49,sweep:.39,hold:.37},{ready:.52,sweep:.32,hold:.37},{ready:.44,sweep:.66,hold:.38},{ready:.56,sweep:.39,hold:.42},{ready:.29,sweep:.27,hold:.28},{ready:.49,sweep:.44,hold:.38},{ready:.56,sweep:.55,hold:.38},{ready:.70,sweep:.39,hold:.42},{ready:.36,sweep:.32,hold:.33},{ready:.50,sweep:.38,hold:.36},{ready:.62,sweep:.28,hold:.32},{ready:.72,sweep:.56,hold:.44},{ready:.46,sweep:.31,hold:.38},{ready:.58,sweep:.29,hold:.32},{ready:.72,sweep:.43,hold:.45},{ready:.23,sweep:.62,hold:.27},{ready:.55,sweep:.40,hold:.41}];
ORIGIN_BASIC_BEATS[36]={ready:.47,sweep:.34,hold:.38};ORIGIN_BASIC_BEATS[37]={ready:.58,sweep:.27,hold:.34};ORIGIN_BASIC_BEATS[38]={ready:.74,sweep:.38,hold:.47};ORIGIN_BASIC_BEATS[39]={ready:.32,sweep:.61,hold:.29};
// A8: visual-only alternating strokes; count accepted attacks, not damage events.
function originA8StartBasic(p){if(p.char<8)p.originBasicBeat=((p.originBasicBeat??1)+1)%2}
function originA8Beat(p,pose){return p.char<8&&/^basic/i.test(pose.phase)?(p.originBasicBeat||0):0}
function originBasicMotion(p,pose,base){
 if(!ORIGIN_BASIC_BEATS[p.char]||!/^basic/i.test(pose.phase))return base;
 const b=ORIGIN_BASIC_BEATS[p.char],out={...base};
 if(Number.isFinite(base.ready))out.ready=b.ready;
 if(Number.isFinite(base.sweep))out.sweep=b.sweep;
 if(Number.isFinite(base.hold))out.hold=b.hold;
 if(originA8Beat(p,pose)){
  if(p.char===0&&Number.isFinite(out.ready)){out.ready=.52;out.sweep=.38;out.wind*=.86;out.follow*=1.12}
  if(p.char===1&&Number.isFinite(out.hold))out.hold=.42;
  if(p.char===2&&Number.isFinite(out.hold))out.hold=.32;
  if(p.char===3&&Number.isFinite(out.hold))out.hold=.46;
  if(p.char===4&&Number.isFinite(out.hold))out.hold=.50;
  if(p.char===5&&Number.isFinite(out.ready)){out.ready=.48;out.sweep=.32}
  if(p.char===6&&Number.isFinite(out.ready)){out.ready=.49;out.sweep=.48}
  if(p.char===7&&Number.isFinite(out.ready)){out.ready=.46;out.sweep=.36}
 }
 return out;
}
function originLongGunMotion(p,pose,base){
 if(![12,13,16,19,28,37,38].includes(p.char)||pose.family!=='shot'||!Number.isFinite(base.kick)||!Number.isFinite(base.decay))return base;
 const profile={12:[1.42,1.04,1.12],13:[.92,.66,.91],16:[1.30,.94,1],19:[.80,1.38,1],28:[1.18,1.08,1],37:[.65,1.42,.96],38:[.52,.72,1.06]}[p.char];return {...base,kick:base.kick*profile[0],decay:base.decay*profile[1],reach:base.reach*profile[2]};
}
const ORIGIN_MELEE_MOTION=Object.freeze({
 0:[1.28,1.16,.48,.25,2.35],5:[1.08,.78,.16,.10,2.7],6:[1.33,1.26,.68,.34,1.9],
 7:[.86,1.05,.12,.32,3.45],8:[1.12,.80,.10,.12,2.7],14:[.84,.78,.12,.15,3.3],
 17:[1.25,1.32,.46,.46,1.65],26:[1.37,.92,.54,.35,1.95],29:[1.12,.70,.15,.12,2.5],
 30:[.96,1.28,.26,.48,3.0],33:[1.39,1.15,.73,.38,2.1],36:[1.18,1.12,.26,.21,2.6],39:[1.13,1.34,.28,.48,2.5]
});
function originHeavyProfile(char,longForm){const a=ORIGIN_MELEE_MOTION[char];if(a)return {wind:a[0],follow:a[1],readyTilt:a[2],followTilt:a[3],exponent:a[4]};return char===22?{wind:1.38,follow:.74,readyTilt:.76,followTilt:.30,exponent:2.75}:char===21?{wind:longForm?1.16:1.30,follow:longForm?1.22:.94,readyTilt:longForm?.42:.64,followTilt:.25,exponent:longForm?1.75:2.10}:{wind:1,follow:1,readyTilt:null,followTilt:.12,exponent:null}}
function handRig(p,r,pose){
 const style=weapons[p.weapon].style,ang=pose.ang,dir=pose.side||profileSide(p,ang),v=clamp(pose.age||0,0,1),pre=/windup/i.test(pose.phase),post=/release/i.test(pose.phase),guard=pose.phase==='guard',f=pose.family;
 const ease=x=>{x=clamp(x,0,1);return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t,angleMix=(a,b,t)=>a+Math.atan2(Math.sin(b-a),Math.cos(b-a))*t;
 const bodyAngle=Number.isFinite(pose.bodyAng)?pose.bodyAng:ang,sideBlend=p.char===12?1:gunSide(bodyAngle),profile=(x,y)=>visualIdleOffset(x,y,r,{...pose,weaponSide:sideBlend},dir),world=(x,y)=>armRotate(x*r,y*r,ang);
 const bodyAng=Number.isFinite(pose.bodyAng)?pose.bodyAng:ang,restAngle=(offset)=>bodyAng-offset*sideBlend,idleAngle=restAngle(.48),ranged=['arrow','bullet','sniper'].includes(style),blade=['slash','great','dagger'].includes(style),two=usesTwoHands(p.char,style);
 let main=two?twoHandRest(style,idleAngle,r):profile(.58,.83),off=profile(-.72,.61),theta=idleAngle,offTheta=null,draw=0,sz=0,weapon=null,second=null;
 const cast=['heal','recall','cast','ritual','scan','summon'].includes(f),swing=['slash','slam','dash'].includes(f),gestureClip=pose.skillClip&&(pose.skillClip.variant==null||pose.skillClip.originMotion)?skillPhrasing(pose.skillClip):null,charge=pre?(gestureClip&&f!=='shot'?skillGesture(v,true,gestureClip):ease(v)):post?(gestureClip&&f!=='shot'?skillGesture(v,false,gestureClip):1-ease(v)):guard?.85:0,blend=(a,b,t)=>({x:mix(a.x,b.x,t),y:mix(a.y,b.y,t)});
 const outside=(q,min=.86*r)=>{let d=Math.hypot(q.x,q.y);if(d<1e-8)return profile(.70,.65);return d<min?{x:q.x*min/d,y:q.y*min/d}:q};
 const active=pre||post,signature=active?pose.skillClip:null,baseClip=originLongGunMotion(p,pose,originBasicMotion(p,pose,WEAPON_CLIPS[style])),
 phrasing=signature?skillPhrasing(signature):null,baseSkill=signature&&signature.variant==null,profiled=baseSkill||!!signature?.originMotion,
 clip=signature?{...baseClip,reach:baseClip.reach*signature.reach,wind:(baseClip.wind||1)*signature.sweep,follow:(baseClip.follow||1)*signature.sweep,...(phrasing&&swing&&(blade||profiled)?{ready:phrasing.ready,sweep:phrasing.sweep}:{}),...(profiled&&f==='shot'&&Number.isFinite(baseClip.hold)?{hold:clamp(baseClip.hold+(phrasing.sweep-.43)*.45,.2,.72)}:{})}:baseClip,
 stage=active?clipStage(pre,v,clip):guard?'guard':'idle';
 // Polar interpolation prevents hands crossing the body during wide sweeps.
 const polar=(a,b,t)=>{let x=Math.atan2(a.y,a.x),y=Math.atan2(b.y,b.x),d=mix(Math.hypot(a.x,a.y),Math.hypot(b.x,b.y),t);return armRotate(d,0,angleMix(x,y,t))};
 const shotEase=x=>profiled&&f==='shot'?ease(Math.pow(clamp(x,0,1),phrasing.tempo)):ease(x);
 const sign=p.char===12?1:dir*([0,6,7].includes(p.char)&&blade&&originA8Beat(p,pose)?-1:1); // alternate Cairn's actual blade sweep without changing impact direction
 const strike=style==='great'||style==='slash'||style==='dagger';
 if(blade){
   if(p.char===21&&p.baltheonLong&&baseSkill&&signature.k===0&&active){const ready=world(.84,.11*sign),hit=world(1.66,.04*sign),t=pre?ease(v):1-ease(v);main=pre&&v<.56?polar(main,ready,ease(v/.56)):pre?blend(ready,hit,ease((v-.56)/.44)):polar(main,hit,t);theta=angleMix(idleAngle,ang,pre?ease(Math.min(1,v/.56)):t)}
   else if(f==='shot'&&active){const t=pre?ease(v):v<.40?1:1-ease((v-.40)/.60);main=polar(main,world(1.03,.12*sign),t);theta=angleMix(theta,ang,t)}
   else if(swing&&active){
     const amp=pose.ult?1.13:1,heavy=originHeavyProfile(p.char,p.baltheonLong),
      // Heavy weapons pull farther back; the hammer stops after impact, while
      // gravity maces follow through. Long blades retain a broad arc.
      slam=style==='great'&&f==='slam',windScale=slam?(p.char===22?1.26:1.13):style==='slash'?(p.char===0&&baseSkill?1.30:1.16):1,
      followScale=slam&&p.char===22?.78:slam&&p.char===33?1.17:style==='slash'?(p.char===0&&baseSkill?1.24:1.14):1,
      wind=ang-sign*Math.min(2.85,clip.wind*amp*heavy.wind*windScale),
      follow=ang+sign*Math.min(2.65,clip.follow*amp*heavy.follow*followScale),rest=main;
     const ready=armRotate(r*clip.windR,0,wind),hit=world(clip.reach*(pose.ult?1.08:1),0),end=armRotate(r*clip.followR,0,follow);
     const readyTheta=wind-sign*((heavy.readyTilt??(style==='dagger'?.14:.38))+(slam?.21:0)),followTheta=follow+sign*heavy.followTilt;
     if(pre&&v<clip.ready){const t=ease(v/clip.ready);main=polar(rest,ready,t);theta=angleMix(idleAngle,readyTheta,t)}
     else if(pre){const t=ease((v-clip.ready)/(1-clip.ready));main=armRotate(r*mix(clip.windR,clip.reach*(pose.ult?1.08:1),t),0,mix(wind,ang,t));theta=mix(readyTheta,ang,t)}
     else if(v<clip.sweep){const t=1-Math.pow(1-v/clip.sweep,heavy.exponent??(style==='great'?1.85:style==='dagger'?3.2:2.55));main=armRotate(r*mix(clip.reach*(pose.ult?1.08:1),clip.followR,t),0,mix(ang,follow,t));theta=mix(ang,followTheta,t)}
     else{const t=ease((v-clip.sweep)/(1-clip.sweep)),weight=style==='great'?.32:style==='slash'?.16:.05,settle=Math.sin(Math.PI*t)*weight;
       main=polar(end,rest,t);main=armRotate(Math.hypot(main.x,main.y)+r*settle*.18,0,Math.atan2(main.y,main.x)+sign*settle*.24);
       theta=angleMix(followTheta,idleAngle,t)+sign*settle;}
   }else if(cast||guard){main=polar(main,profile(.85,.22),charge);theta=angleMix(idleAngle,bodyAng-1.28*sideBlend,charge);off=outside(polar(off,profile(-.45,-.85),charge))}
 }else if(ranged){
   if(p.char===19&&active&&f==='shot'){
     // Both guns face the target, but only the selected basic hand recoils.
     const basic=/^basic/i.test(pose.phase),fire=pre?(p.cassianNextHand||0):(p.cassianBasicHand||0),t=pre?shotEase(v):v<clip.hold?1:1-shotEase((v-clip.hold)/(1-clip.hold)),kick=post?clipRecoil(v,clip):0;
     const restTheta=restAngle(.20),restMain=profile(.44,.96),restOff=profile(-.72,.61),reach=clip.reach,mainActive=cassianHandActive(p,pose,0),offActive=cassianHandActive(p,pose,1);
     main=polar(restMain,world(mainActive?reach-kick:.45,mainActive?.50:.94),t);
     off=polar(restOff,world(offActive?reach-kick:.45,offActive?-.50:-.94),t);
     theta=angleMix(restTheta,ang+(mainActive?0:1.02),t);
     offTheta=angleMix(restTheta,ang-(offActive?0:1.02),t);
   }else{
   theta=restAngle(isGun(style)?(two?0:.20):.08);main=style==='arrow'?armRotate(1.03*r,.30*r*gunSide(theta),theta):two?twoHandRest(style,theta,r):profile(.44,.96);
   if(active&&f==='shot'){
     const t=pre?shotEase(v):v<clip.hold?1:1-shotEase((v-clip.hold)/(1-clip.hold)),kick=post?clipRecoil(v,clip):0;
     main=polar(main,style==='arrow'?world(1.28-kick,.22*gunSide(ang)):world(clip.reach-kick,clip.lateral*(p.char===12?1:gunSide(ang))),t);theta=angleMix(theta,ang,t);
     draw=style==='arrow'?(pre?ease(v):Math.max(0,1-ease(v/.16))):0;
   }else if(cast||guard){main=polar(main,profile(.60,.73),charge);theta=angleMix(theta,bodyAng-.35*sideBlend,charge)}
   }
 }else if(style==='thrust'||style==='bash'){
   const isShield=style==='bash';theta=restAngle(isShield?.06:.10);main=isShield?profile(.67,.61):twoHandRest(style,theta,r);
   if(active&&(swing||f==='shot'||isShield&&f==='guard')){
     const rest=main,lat=isShield?.05:.23*sign,ready=world(clip.windR,lat),hit=world(clip.reach,lat),end=world(clip.reach*.83,lat),restTheta=theta;
     if(pre&&v<clip.ready){main=polar(rest,ready,ease(v/clip.ready));theta=angleMix(restTheta,ang,ease(v/clip.ready))}
     else if(pre){main=blend(ready,hit,ease((v-clip.ready)/(1-clip.ready)));theta=ang}
     else if(v<clip.sweep){main=blend(hit,end,ease(v/clip.sweep));theta=ang}
     else{const t=ease((v-clip.sweep)/(1-clip.sweep));main=polar(end,rest,t);theta=angleMix(ang,restTheta,t)}
   }else if(guard||cast||active){main=polar(main,world(isShield?1.12:1.04,.08),charge);theta=angleMix(theta,ang,charge)}
 }else if(style==='orb'||style==='rune'){
   theta=style==='rune'?bodyAng+.57*sideBlend:-Math.PI/2+Math.cos(bodyAng)*.28;main=style==='rune'?profile(.57,.89):profile(.77,.56);
   if(active&&f==='shot'){
     const t=pre?shotEase(v):v<clip.hold?1:1-shotEase((v-clip.hold)/(1-clip.hold)),kick=post?clipRecoil(v,clip):0;
     main=polar(main,world(clip.reach-kick,clip.lateral*sign),t);theta=angleMix(theta,ang,t);
     off=outside(polar(off,profile(style==='orb'?-.78:-.53,-.35),t));
   }else if(active||guard){const t=pre?ease(v):guard?.85:1-ease(v);main=polar(main,cast?profile(.85,-.40):world(1.08,.05),t);off=outside(polar(off,profile(-.78,-.30),t));theta=angleMix(theta,cast?(style==='rune'?bodyAng+1.0*sideBlend:ang):ang,t)}
 }else if(style==='fist'){
   main=profile(.73,.56);off=profile(-.72,.54);
   if(active&&swing){const lead=(p.hit||0)%2===0,razen=p.char===14,velkron=p.char===36,k=pose.skillClip?.k,lat=lead?.29:-.29,ready=world(razen?.45:velkron?.78:clip.windR,lat*(razen?2.9:1)),hit=world(clip.reach*(razen?1.34:velkron?1.18:1),lat),rest=lead?main:off;
     let q=pre&&v<clip.ready?polar(rest,ready,ease(v/clip.ready)):pre?blend(ready,hit,ease((v-clip.ready)/(1-clip.ready))):polar(hit,rest,ease(v));
     if(lead)main=q;else off=q;if(velkron&&signature&&k===0){const t=pre?ease(v):1-ease(v);main=polar(main,world(1.48,.49),t);off=polar(off,world(1.48,-.49),t)}else if(razen&&signature&&k===2){const t=pre?ease(v):1-ease(v);main=polar(main,world(.70,1.25),t);off=polar(off,world(.70,-1.25),t)}else if(baseSkill){const e=Math.sin(Math.PI*v)*phrasing.gesture*.18;if(lead)off=polar(off,world(.72,-.82),e);else main=polar(main,world(.72,.82),e)}}
   if(guard){main=profile(.83,-.21);off=profile(.76,.48)}
   return {style,theta:ang,sz,weapon,main:outside(main),off:outside(off),two:true,draw:0,mirror:1,stage};
 }
 // Individual non-projectile casting gestures modify the primary pose and free
 // hand before the rigid grip solver; do not rotate muzzle-based shot clips.
 if(signature&&f!=='shot'&&style!=='orb'){
   const e=phrasing&&(!ranged||baseSkill)?skillGesture(v,pre,phrasing):pre?ease(v):1-ease(v),tilt=signature.angle*(swing?.24:.72)*e*(p.char===12?1:gunSide(ang));
   theta+=tilt;
   if(!swing){main=polar(main,world(signature.reach,Math.sin(signature.angle)*.66*(p.char===12?1:gunSide(ang))),e*.64)}
   if(!two)off=polar(off,armRotate(r*(.96+.12*signature.reach),0,ang+signature.gesture),Math.min(1,e*.82*(ranged&&!baseSkill?1:phrasing?.gesture||1)));
 }
 // Animate the rest layer after the action solver, with zero displacement at
 // the release endpoint. Free hands additionally counterbalance strikes.
 const motion=handRestMotion(p,pose,visualTime()),restWeight=active?(pre?1-ease(v):ease(v)):guard?0:1;
 const orbit=(h,delta,radial=0)=>{const t=Math.atan2(h.y,h.x)+delta,len=Math.max(.96*r,Math.hypot(h.x,h.y)+radial*r);return armRotate(len,0,t)};
 if(restWeight>0){
   const sway=motion.main*restWeight*(two?.55:1);
   main=orbit(main,sway,motion.radial*restWeight*(two?.45:1));theta+=sway*(two?.8:.70);
   if(!two)off=orbit(off,-motion.off*restWeight,motion.radial*restWeight*.65);
 }
 if(p.char===3&&style==='bullet'&&active&&f==='shot'&&!two){const e=Math.sin(Math.PI*v);off=polar(off,world(.55,-.94*sign),e*.55)}
 // Distinct free-hand follow-through; zero at release/idle boundaries.
 if(p.char<8&&active&&!two&&/^basic/i.test(pose.phase)){
  const beat=originA8Beat(p,pose),e=Math.sin(Math.PI*v),gesture=[
   [.32,-.26],[-.28,.36],[.23,-.38],[-.20,.27],[-.19,.24],[.18,-.14],[.28,-.32],[-.38,.32]
  ][p.char][beat];
  off=orbit(off,gesture*e*dir,(p.char===1?.12:p.char===2?.09:.055)*e);
 }
 if(!two&&active&&swing){
   const e=pre?Math.sin(Math.PI*v)*.5:Math.sin(Math.PI*v);
   off=orbit(off,-motion.follow*e,.075*e);
 }
 // Distinct non-projectile gestures, bounded to the interior of each clip.
 // No offset at windup/release endpoints, and no change to shot/muzzle poses.
 const special=originSpecialPose(p.char,style,pose);
 if(special&&f!=='shot'&&active){
   const e=special.pulse,side=sign;
   if((style==='orb'||style==='rune')&&!swing){
     main=orbit(main,special.turn*e*side,special.reach*e);
     theta+=special.turn*e*side;off=orbit(off,-special.free*e*side,.08*e);
   }else if(style==='thrust'||style==='bash'){
     main=orbit(main,special.turn*e*side,special.reach*e);
     theta+=special.turn*e*side*.48;
   }else if(blade&&swing&&!two){
     off=orbit(off,-special.free*e*side,.10*e);
   }
 }
 // Staff spells share the same held-shaft animation. Individual free-hand
 // gestures and the original prism/crystal weapon effects remain independent.
 if(signature&&style==='orb'&&f!=='shot'){const e=skillGesture(v,pre,phrasing);off=polar(off,armRotate(r*1.05,0,ang+signature.gesture),Math.min(1,e*.62*phrasing.gesture));if(special&&active&&!swing)off=orbit(off,-special.free*special.pulse*sign,.08*special.pulse)}
 if(waveGunReloadPose(p,pose)){const t=originServiceLoad(originServiceProgress(pose));main=polar(main,world(.82,.62*sign),t);theta=angleMix(theta,ang-(p.char===37?.58:.85)*sign,t)}
 if(cassianReloadPose(p,pose)){const t=pose.phase==='reload'?Math.sin(Math.PI*v):Math.sin(Math.PI*(pre?v*.5:.5+v*.5));main=polar(main,world(.62,-.90*sign),t);off=polar(off,world(.50,.97*sign),t);theta=angleMix(theta,ang-1.12*sign,t);offTheta=angleMix(offTheta??theta,ang+1.12*sign,t)}
 sz=rigSize(style,r);
 main=outside(main);off=outside(off);
  if(p.char===19&&active&&f==='shot'){const basic=/^basic/i.test(pose.phase),fire=pre?(p.cassianNextHand||0):(p.cassianBasicHand||0),aim=basic?(pre&&p.cast?.target?basicAimPoint(p,p.cast.target):p.cassianBasicAim):post?p.cassianSkillAim:null,t=pre?shotEase(v):v<clip.hold?1:1-shotEase((v-clip.hold)/(1-clip.hold));if(basic&&aim){if(fire===0)theta=angleMix(theta,cassianAimTheta(p,pose,main,sz,ang,aim),t);else offTheta=angleMix(offTheta??theta,cassianAimTheta(p,pose,off,sz,ang,aim),t)}else if(!basic&&aim){if(aim[0])theta=angleMix(theta,cassianAimTheta(p,pose,main,sz,ang,aim[0]),t);if(aim[1])offTheta=angleMix(offTheta??theta,cassianAimTheta(p,pose,off,sz,ang,aim[1]),t)}}
  const mirror=weaponSide(style,theta),grip=GRIP_POINTS[style]||[-8,0],unit=sz/32,delta=weaponOffset(grip[0]*unit,grip[1]*unit,theta,mirror);weapon={x:main.x-delta.x,y:main.y-delta.y};
 if(two){second=waveGunReloadPose(p,pose)&&isGun(style)?originServiceGrip(p.char,pose,style,draw):secondaryGrip(style,draw);const d=weaponOffset(second[0]*unit,second[1]*unit,theta,mirror);off={x:weapon.x+d.x,y:weapon.y+d.y}}
 return solveRigClearance({style,theta,offTheta:offTheta??theta,sz,weapon,main,off,two,draw,second,mirror,offMirror:weaponSide(style,offTheta??theta),stage},r);
}
function rigSnapshot(rig,r){
 const point=q=>q?{x:q.x/r,y:q.y/r}:null;
 return {style:rig.style,theta:rig.theta,main:point(rig.main),off:point(rig.off),draw:rig.draw};
}
function mixRigPoint(a,b,t,r){
 const aa=Math.atan2(a.y,a.x),bb=Math.atan2(b.y,b.x),theta=aa+angleDelta(aa,bb)*t;
 return armRotate((Math.hypot(a.x,a.y)*r*(1-t)+Math.hypot(b.x,b.y)*t),0,theta);
}
function blendRig(rig,from,r,t,turn=null){
 if(!from||from.style!==rig.style||t>=1)return rig;
 t=clamp(t,0,1);const theta=from.theta+(Number.isFinite(turn)?turn:angleDelta(from.theta,rig.theta))*t;
 // Interpolate the two-hand assembly in weapon-local space, not two independent arcs.
 const local=(a,b)=>{const aa=armRotate(a.x*r,a.y*r,-from.theta),bb=armRotate(b.x,b.y,-rig.theta);return armRotate(aa.x+(bb.x-aa.x)*t,aa.y+(bb.y-aa.y)*t,theta)};
 const q={...rig,theta,draw:from.draw*(1-t)+rig.draw*t,main:rig.two&&rig.weapon?local(from.main,rig.main):mixRigPoint(from.main,rig.main,t,r),off:mixRigPoint(from.off,rig.off,t,r)};
 if(!q.weapon)return q;
 if(!q.two){const d=Math.hypot(q.off.x,q.off.y);if(d>1e-8&&d<.96*r){q.off.x*=.96*r/d;q.off.y*=.96*r/d}}
 q.mirror=weaponSide(q.style,q.theta);
 const unit=q.sz/32,grip=GRIP_POINTS[q.style],g=weaponOffset(grip[0]*unit,grip[1]*unit,q.theta,q.mirror);
 q.weapon={x:q.main.x-g.x,y:q.main.y-g.y};
 if(q.two){q.second=q.style==='arrow'?secondaryGrip(q.style,q.draw):rig.second||secondaryGrip(q.style,q.draw);const z=weaponOffset(q.second[0]*unit,q.second[1]*unit,q.theta,q.mirror);q.off={x:q.weapon.x+z.x,y:q.weapon.y+z.y}}
 return solveRigClearance(q,r);
}
function windupBlend(age){const t=clamp(age/.42,0,1);return t*t*(3-2*t)}
function presentedRig(p,r,pose){
 const now=visualTime(),previous=p.rigPresentation,pre=/windup/i.test(pose.phase);
 // Measure travel in the rendered coordinate stream; ease into/out of motion.
 // The held weapon never follows simulation-step walking toggles or idle time.
 const x=p.rx??p.x,y=p.ry??p.y,last=p.handMotionSample;
 if(!last||now<last.at||now-last.at>.25||!Number.isFinite(x)||!Number.isFinite(y)){
  p.handTravel=0;p.handWalkWeight=0;p.handBackpedal=0;p.hairFacing=Math.cos(pose.bodyAng);p.hairMoveX=0;
 }else if(now>last.at){
  const dt=now-last.at,d=Math.hypot(x-last.x,y-last.y),moving=d<1.2&&d/dt>.20;
  if(moving)p.handTravel=(p.handTravel||0)+d;
  const tau=({2:.14,7:.09,9:.10,10:.115,11:.17,12:.08})[p.char]||.10;
  p.hairFacing=hairFacingStep(p.hairFacing,pose.bodyAng,dt,tau);
  const mx=moving?(x-last.x)/Math.max(d,1e-8):0;
  p.hairMoveX=mx+((p.hairMoveX||0)-mx)*Math.exp(-dt/.10);
  const targetWeight=moving?1:0;
  const back=moving?Math.max(0,-((x-last.x)*Math.cos(pose.ang)+(y-last.y)*Math.sin(pose.ang))/Math.max(d,1e-8)):0;
  p.handBackpedal=back+((p.handBackpedal||0)-back)*Math.exp(-dt/.10);
  p.handWalkWeight=targetWeight+((p.handWalkWeight||0)-targetWeight)*Math.exp(-dt/.09);
  if(p.handWalkWeight<.008)p.handWalkWeight=0;
 }
 p.handMotionSample={x,y,at:now};
 const target=handRig(p,r,pose);
 const key=pre?pose.phase+':'+(p.cast?.start??p.swingAt??0)+':'+(p.cast?.k??-1):pose.phase;
 let from=previous?.key===key?previous.from:null,turn=previous?.key===key?previous.turn:null;
 if(pre&&previous&&previous.key!==key&&now-previous.at>=0&&now-previous.at<.12)from=previous.snapshot;
 if(pre&&from){const raw=angleDelta(from.theta,target.theta);turn=Number.isFinite(turn)?turn+angleDelta(turn,raw):raw}
 let rig=pre&&from&&p.char!==19?blendRig(target,from,r,windupBlend(pose.age),turn):target;
 // Very short local visual hold only for non-attacking target hands; release
 // frames and ongoing cast poses always stay live and aligned with projectiles.
 const hold=p.visualImpact;
 if(impactMotion&&hold&&now>=hold.at&&now<hold.until&&pose.phase==='idle'&&previous?.key==='idle'&&now-previous.at<.10){rig=blendRig(target,previous.snapshot,r,0)}
 p.rigPresentation={key,at:now,from:pre?from:null,turn:pre?turn:null,snapshot:rigSnapshot(rig,r)};
 return rig;
}

// Per-pixel depth cut: keep the same grip and weapon coordinates on both sides.
 // A long weapon can straddle the torso instead of popping to a different layer.
// Conservative geometry bounds include the stroke, bow pulleys and nocked arrow.
const WEAPON_ART_EXTENTS={slash:[21,7],great:[29,11],dagger:[17,7],thrust:[29,6],orb:[24,7],rune:[14,10],sniper:[27,10],bullet:[16,10],bash:[18,16],arrow:[23,21],fist:[8,8]};
function alignedDepthCut(a,r,pose,dprY){
 const raw=-.055*r,sy=a.y+pose.shiftY,shrink=Math.max(.01,pose.shrink),d=Math.max(.01,dprY);
 // Both clip passes meet at exactly the same physical pixel row. No half-covered
 // seam, and the character/weapon coordinates are never rounded independently.
 return (Math.round((sy+raw*shrink)*d)/d-sy)/shrink;
}
function weaponLayers(rig,r,cut=-.055*r){
 const layer=(lo,hi)=>hi<cut?'rear':lo>cut?'front':'split',
 hand=h=>{const extent=r*(rig.style==='fist'?.58:.21)+2;return layer(h.y-extent,h.y+extent)};
 if(!rig.weapon)return {main:hand(rig.main),off:hand(rig.off),held:null,cut};
 const unit=rig.sz/32,[ex,ey]=WEAPON_ART_EXTENTS[rig.style]||[32,20],span=(Math.abs(Math.sin(rig.theta))*ex+Math.abs(Math.cos(rig.theta))*ey)*unit+2;
 return {held:layer(rig.weapon.y-span,rig.weapon.y+span),main:hand(rig.main),off:hand(rig.off),cut};
}
function drawSwingTrail(p,a,r,pose,rig){
 if(!rig.weapon||!/release/i.test(pose.phase)||!['slash','great','dagger'].includes(rig.style)||!['slash','slam','dash'].includes(pose.family)||pose.age>=(pose.skillClip?skillPhrasing(pose.skillClip).sweep:originBasicMotion(p,pose,WEAPON_CLIPS[rig.style]).sweep))return;
 if(p.char===21&&p.baltheonLong&&pose.skillClip?.k===0&&pose.skillClip.variant==null)return;
 const tip=WEAPON_TIP[rig.style]+(p.char===21?6*baltheonFormVisual(p):0),pts=[],n=renderQuality==='low'?4:renderQuality==='high'?10:7;
 for(let j=0;j<n;j++){const t=pose.age-(n-1-j)*.27/(n-1),q=handRig(p,r,t<0?{...pose,phase:pose.phase.startsWith('basic')?'basicWindup':'windup',age:Math.max(pose.skillClip?skillPhrasing(pose.skillClip).ready:originBasicMotion(p,pose,WEAPON_CLIPS[rig.style]).ready,1+t)}:{...pose,age:t}),d=weaponOffset(tip*q.sz/32,0,q.theta,q.mirror);pts.push([q.weapon.x+d.x,q.weapon.y+d.y])}
 ctx.save();ctx.translate(a.x+pose.shiftX,a.y+pose.shiftY);ctx.scale(pose.shrink,pose.shrink);ctx.globalAlpha*=.56*(1-pose.age);const width=r*(rig.style==='great'?.25:rig.style==='dagger'?.095:.15),col=EMBLEM_LOOK[p.char][1];if(renderQuality!=='low'){ctx.save();ctx.globalAlpha*=.40;vfxLine(ctx,pts,col,Math.max(2,width*1.9));ctx.restore()}if(renderQuality!=='low'&&pts.length>=3){ctx.save();ctx.globalAlpha*=.32;for(let i=1;i<pts.length;i++){const a=pts[i-1],b=pts[i],f=i/pts.length,k=1-(.13+.15*f);ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(b[0]*k,b[1]*k);ctx.lineTo(a[0]*k,a[1]*k);ctx.closePath();ctx.fillStyle=col;ctx.fill()}ctx.restore()}vfxLine(ctx,pts,col,Math.max(1.5,width));vfxLine(ctx,pts.slice(-Math.max(2,Math.ceil(n*.55))),fxTheme(p.char)[1],Math.max(1,width*.34));ctx.restore();
}
function drawWeapon(p,a,r,pose=operativePose(p,r),rig=handRig(p,r,pose),layers=weaponLayers(rig,r),pass='all',g=ctx){
 const [base,trim]=EMBLEM_LOOK[p.char],baseMotion={...operativeChoreography(p,pose),reload:cassianReloadPose(p,pose),bellatDeployed:p.char===26&&!!(p.bellatFlight||bellatHead(p)),passive:pose.passive,baltheonForm:p.char===21?baltheonFormVisual(p):0},gunMotion=hand=>{const enabled=p.char!==19||pose.family!=='shot'||cassianHandActive(p,pose,hand),out=enabled?baseMotion:{...baseMotion,active:false,charge:0,impact:0};return {...out,gunCycle:originGunCycle(p.char,pose,enabled,out.reload||waveGunReloadPose(p,pose)),special:originSpecialPose(p.char,rig.style,pose)}},has=layer=>!!layer&&(pass==='all'||layer===pass||layer==='split');
 if(!has(layers.main)&&!has(layers.off)&&(!layers.held||!has(layers.held)))return;
 g.save();g.translate(a.x+pose.shiftX,a.y+pose.shiftY);g.scale(pose.shrink,pose.shrink);
 if(pass!=='all'){const limit=r*12,cut=layers.cut;g.beginPath();if(pass==='rear')g.rect(-limit,-limit,2*limit,limit+cut);else g.rect(-limit,cut,2*limit,limit-cut);g.clip()}
 const hand=(h,holding)=>{g.save();g.translate(h.x,h.y);g.rotate(holding?(p.char===19&&h===rig.off?rig.offTheta??rig.theta:rig.theta):Math.atan2(h.y,h.x)+Math.PI/2);
 if([11,15,33].includes(p.char)){
 const size=r*(p.char===33?.23:.18),col=READABLE_OPERATIVES[p.char][1];g.fillStyle=col;g.strokeStyle='#101923';g.lineWidth=Math.max(1.2,r*.055);g.beginPath();
 for(let j=0;j<(p.char===11?4:6);j++){const n=p.char===11?4:6,a=j*TAU/n;const x=Math.cos(a)*size,y=Math.sin(a)*size;j?g.lineTo(x,y):g.moveTo(x,y)}g.closePath();g.fill();g.stroke();g.fillStyle=trim;g.beginPath();g.arc(0,0,size*.38,0,TAU);g.fill();
 }else{roundPart(g,0,0,r*.18,r*.18,READABLE_OPERATIVES[p.char][1],'#101923',Math.max(1.2,r*.06));
 g.beginPath();g.moveTo(-r*.09,-r*.065);g.lineTo(r*.08,-r*.065);g.strokeStyle=trim;g.lineWidth=Math.max(1,r*.035);g.stroke()}g.restore();
 if(rig.style==='fist'){g.save();g.translate(h.x,h.y);g.rotate(pose.ang);weaponArt(g,'fist',r*(p.char===14?(h===rig.main?1.18:.99):p.char===36?1.42:.77),trim,0,p.char,true,1,{...operativeChoreography(p,pose),passive:pose.passive,special:pose.phase==='guard'||p.char===36&&pose.family==='guard'||(h===rig.main)===(p.hit%2===0)?originSpecialPose(p.char,rig.style,pose):null});g.restore()}};
 if(!rig.two&&has(layers.off)){if(p.char===19){g.save();g.translate(rig.off.x,rig.off.y);g.rotate(rig.offTheta??rig.theta);const gp=GRIP_POINTS.bullet,unit=rig.sz/32,mirror=rig.offMirror??rig.mirror;g.translate(-gp[0]*unit,-gp[1]*unit*mirror);weaponArt(g,'bullet',rig.sz,trim,rig.draw,p.char,true,mirror,gunMotion(1));g.restore()}hand(rig.off,p.char===19)}
 if(rig.weapon&&has(layers.held)){g.save();g.translate(rig.weapon.x,rig.weapon.y);g.rotate(rig.theta);weaponArt(g,rig.style,rig.sz,trim,rig.draw,p.char,rig.style!=='arrow'||(/windup/i.test(pose.phase)&&pose.family==='shot'),rig.mirror,gunMotion(0));g.restore()}
 if(rig.two&&has(layers.off))hand(rig.off,true);
 if(has(layers.main))hand(rig.main,true);g.restore();
}
// Muzzle math uses the exact weapon transform, including mirrored grip and body
// translation/scale. Visual-only: collision stays on the existing simulation ray.
// L5B END 0
// L5B BEGIN 1
// Same grip-space transform as drawWeapon, including mirrored grip and body scale.
function cassianAimTheta(p,pose,hand,sz,ang,target){
 const gp=GRIP_POINTS.bullet,u=sz/32,shrink=pose.shrink||1,dx=(target.x-p.x)*scale-(pose.shiftX||0)-hand.x*shrink,dy=(target.y-p.y)*scale-(pose.shiftY||0)-hand.y*shrink;
 // Solve from the hand to the aim point, allowing for the mirrored grip-to-bore offset.
 if(dx*Math.cos(ang)+dy*Math.sin(ang)<(14-gp[0])*u*shrink*.8)return ang;
 let a=ang;for(let i=0;i<8;i++){const side=weaponSide('bullet',a),next=Math.atan2(dy,dx)+Math.asin(clamp(gp[1]*u*side*shrink/Math.max(1,Math.hypot(dx,dy)),-.8,.8));a=ang+clamp(angleDelta(ang,next),-.85,.85)}return a
}
function cassianMuzzleLocal(rig,pose,hand){const o=hand?rig.off:rig.main,gp=GRIP_POINTS.bullet,u=rig.sz/32,tip=weaponOffset((14-gp[0])*u,-gp[1]*u,hand?rig.offTheta??rig.theta:rig.theta,hand?rig.offMirror??rig.mirror:rig.mirror);return {x:pose.shiftX+(o.x+tip.x)*pose.shrink,y:pose.shiftY+(o.y+tip.y)*pose.shrink}}
function muzzleLocal(rig,pose){
 const tipX=rig.style==='arrow'?19-6*rig.draw:(WEAPON_TIP[rig.style]||0),tip=rig.weapon?weaponOffset(tipX*rig.sz/32,0,rig.theta,rig.mirror):{x:0,y:0},o=rig.weapon||rig.main;
 return {x:pose.shiftX+(o.x+tip.x)*pose.shrink,y:pose.shiftY+(o.y+tip.y)*pose.shrink};
}
// L5B END 1

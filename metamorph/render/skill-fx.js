// L5E BEGIN 0
// Readable attack choreography: short core, a moving silhouette and a thin tail.
// Profiles are indexed by actual clip id; the base motif remains the identity.
const FX_GROUP_SHAPES={shot:'axis',aim:'brackets',move:'axis',recall:'inward',heal:'inward',guard:'plates',field:'grid',recoveryField:'inward',delayed:'brackets',double:'echo',deploy:'plates',network:'grid',scan:'brackets',reset:'inward',conceal:'echo',chain:'fork',drain:'inward',burst:'fracture',mark:'brackets',cut:'cut',ritual:'fracture',mirror:'prism'};
const FX_FAMILY_SHAPES={shot:'axis',dash:'axis',slash:'cut',slam:'fracture',guard:'plates',summon:'grid',scan:'brackets',heal:'inward',recall:'echo',cast:'prism',ritual:'fracture'};
function visualProfile(clip){
 const v=clip.variant??-1,heavy=clip.k===3||v===4,shape=FX_GROUP_SHAPES[clip.group]||FX_FAMILY_SHAPES[clip.family]||'prism';
 return {shape,heavy,variant:v,phase:(clip.char*.17+clip.k*.31+(v+1)*.13),segments:heavy?6:4,core:heavy?.26:.18,spread:heavy?.92:.77};
}
// L5E END 0
// L5E BEGIN 1
function fxEnvelope(u,kind,heavy){
 u=clamp(u,0,1);
 if(kind==='field')return {core:0,form:.35,tail:.26,progress:u};
 if(kind==='cue')return {core:0,form:.62,tail:0,progress:u};
 return {core:Math.pow(Math.max(0,1-u/(heavy?.30:.22)),1.6),form:Math.min(1,.90+u*2.5)*Math.pow(1-u,1.15),tail:Math.sin(Math.PI*u)*(.55+.45*u),progress:u};
}
function signatureAccent(g,clip,R,u,col,kind,angle){
 const p=SKILL_FX_PROFILES[clip.id]||visualProfile(clip),env=fxEnvelope(u,kind,p.heavy),hot=fxTheme(clip.char)[1],r=Math.min(R,kind==='cue'?26:180),w=Math.max(1,Math.min(3,r*.033)),q=fxBudget();
 if(r<4)return;
 const line=(pts,c=col,ww=w)=>angularLine(g,pts,c,ww),pt=(n,a)=>[r*n*Math.cos(a),r*n*Math.sin(a)];
 const path=(pts,c,alpha)=>{g.save();g.globalAlpha*=alpha;g.fillStyle=c;g.beginPath();pts.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.closePath();g.fill();g.restore()};
 g.save();g.rotate(angle);
 // Short impact core, no full-screen flashes or new damage area.
 if(env.core>.01){g.save();g.globalAlpha*=env.core*.85;const l=r*p.core;
  path([[l,0],[0,-l*.25],[-l,0],[0,l*.25]],hot,1);
  if(p.heavy)line([[-l*.72,-l*.55],[l*.72,l*.55]],hot,w*1.2);
  g.restore()}
 if(kind!=='field'&&kind!=='cue'&&env.tail>.01){g.save();g.globalAlpha*=env.tail*.66;
 const n=renderQuality==='low'?Math.min(3,p.segments):p.segments,reach=.34+p.spread*u*.60;
 for(let j=0;j<n;j++){const a=p.phase+j*TAU/n,px=pt(reach,a),cs=Math.cos(a),sn=Math.sin(a),l=Math.min(12,r*.12);
  if(p.shape==='axis'){const d=j%2?1:-1,x=r*(-.65+.92*u)+Math.floor(j/2)*r*.17,y=d*r*(.14+.09*u);line([[x-l,y],[x,y],[x+l*.5,y-d*l*.30]],j%2?col:hot,w)}
  else if(p.shape==='cut'){line([[px[0]-sn*l,px[1]+cs*l],[px[0]+cs*l*.3,px[1]+sn*l*.3],[px[0]+sn*l,px[1]-cs*l]],j%2?col:hot,w)}
  else if(p.shape==='inward'){let b=pt(.89-.55*u,a);line([pt(.97-.55*u,a),b],hot,w);line([pt(.84-.55*u,a-.09),b,pt(.84-.55*u,a+.09)],col,w)}
  else if(p.shape==='plates'||p.shape==='brackets'){line([pt(reach,a-.18),px,pt(reach-.13,a),pt(reach-.13,a+.15)],j%2?col:hot,w)}
  else if(p.shape==='grid'||p.shape==='echo'){line([pt(reach,a),pt(reach,a+.24),pt(reach-.13,a+.24)],col,w)}
  else if(p.shape==='fork'){line([pt(reach-.18,a),pt(reach-.10,a+.10),px],hot,w)}
  else fxShard(g,px[0],px[1],Math.max(1,l*.55),a+u*.35,j%2?col:hot);
 }
 g.restore()}
 // Variant treatment encodes the actual category, not a larger shared glow.
 if(p.variant>=0&&kind!=='cue'){g.save();g.globalAlpha*=env.form*.66;
 const z=.80,turn=p.phase;
 switch(p.variant){
 case 0:line([pt(z,turn-.16),pt(z,turn),pt(z-.12,turn)],hot,w);break;
 case 1:line([pt(z,turn+.12),pt(z-.15,turn),pt(z,turn-.12)],hot,w);break;
 case 2:for(const d of [-1,1])line([pt(z,turn+d*.38),pt(z-.17,turn+d*.18),pt(z-.23,turn+d*.18)],hot,w);break;
 case 3:for(let j=0;j<3;j++)line([pt(.72,turn+j*TAU/3-.08),pt(.88,turn+j*TAU/3),pt(.72,turn+j*TAU/3+.08)],hot,w);break;
 case 4:for(let j=0;j<3;j++)path([pt(.92,turn+j*TAU/3),pt(.68,turn+j*TAU/3-.13),pt(.76,turn+j*TAU/3),pt(.68,turn+j*TAU/3+.13)],hot,.85);break;
 case 5:for(let j=0;j<3;j++)line([pt(.86,turn+j*TAU/3-.11),pt(.63+.08*(1-u),turn+j*TAU/3),pt(.86,turn+j*TAU/3+.11)],hot,w);break;
 case 6:for(let j=0;j<4;j++){let a=turn+j*TAU/4;line([pt(.68,a-.16),pt(.78,a-.13),pt(.78,a+.13),pt(.68,a+.16)],col,w)}break;
 }
 g.restore()}
 // Ultimate aftershock: sparse broken boundary and a delayed second pulse.
 if(p.heavy&&kind==='impact'&&renderQuality!=='low'&&u>.18&&u<.86){g.save();g.globalAlpha*=Math.sin((u-.18)/.68*Math.PI)*.58;let rad=.58+.39*u;for(let j=0;j<4;j++){let a=p.phase+j*TAU/4;line([pt(rad,a-.14),pt(rad,a),pt(rad,a+.14)],hot,w*1.35)}g.restore()}
 g.restore();
}

// Per-skill choreography, visual only. Lead/spread/beat count differ by QWER.
const HERO_FX_BEATS=[
 [['edge',.04,.62,2],['plate',.09,.70,2],['edge',.03,.82,3],['edge',.13,.91,3]],
 [['clock',.06,.72,2],['clock',.14,.78,3],['echo',.10,.61,2],['clock',.18,.92,4]],
 [['ray',.08,.78,3],['in',.09,.65,3],['mark',.04,.57,2],['ray',.18,.92,4]],
 [['drop',.05,.61,3],['plate',.10,.68,2],['drop',.14,.84,3],['drop',.19,.91,4]],
 [['axis',.02,.63,2],['scan',.10,.81,3],['mark',.14,.77,2],['scan',.18,.93,4]],
 [['plate',.04,.70,2],['plate',.12,.79,3],['edge',.03,.73,2],['plate',.18,.90,4]],
 [['axis',.04,.67,2],['in',.09,.65,3],['edge',.10,.83,3],['ray',.19,.92,4]],
 [['edge',.02,.58,2],['echo',.08,.65,2],['edge',.03,.75,2],['echo',.16,.90,3]],
 [['fork',.04,.72,2],['in',.11,.70,3],['fork',.05,.82,3],['fork',.18,.91,4]],
 [['axis',.02,.69,2],['mark',.12,.69,3],['ray',.06,.77,2],['scan',.18,.90,4]],
 [['edge',.04,.72,2],['in',.09,.69,3],['in',.08,.82,3],['drop',.18,.92,4]],
 [['shard',.06,.70,2],['plate',.10,.72,3],['echo',.08,.77,3],['shard',.19,.93,4]],
 [['axis',.02,.72,1],['scan',.11,.66,3],['echo',.04,.69,2],['axis',.14,.94,3]]
,
 [['axis',.03,.76,2],['mark',.09,.68,2],['edge',.04,.78,2],['axis',.14,.94,4]],
 [['edge',.03,.68,2],['plate',.06,.70,3],['edge',.04,.80,3],['plate',.13,.90,4]],
 [['ray',.03,.72,2],['echo',.09,.78,3],['in',.10,.73,2],['ray',.17,.92,4]],
 [['axis',.02,.69,3],['plate',.09,.65,2],['axis',.03,.73,2],['axis',.12,.90,4]],
 [['edge',.03,.82,3],['mark',.05,.69,2],['edge',.04,.80,3],['edge',.16,.94,4]],
 [['ray',.06,.75,3],['in',.05,.62,2],['echo',.09,.78,3],['ray',.16,.94,4]]
];
HERO_FX_BEATS.push([['plate',.03,.82,3],['plate',.08,.68,2],['edge',.04,.78,3],['plate',.13,.94,4]]);
HERO_FX_BEATS.push([['ray',.03,.83,3],['edge',.06,.68,2],['shard',.05,.87,4],['scan',.13,.94,4]]);
HERO_FX_BEATS.push([['ray',.04,.82,3],['plate',.06,.72,2],['scan',.05,.86,4],['in',.12,.94,4]]);
HERO_FX_BEATS[22]=[['plate',.04,.82,3],['plate',.08,.72,2],['edge',.04,.8,3],['plate',.13,.94,4]];
HERO_FX_BEATS[23]=[['ray',.03,.83,3],['edge',.06,.68,2],['shard',.05,.87,4],['scan',.13,.94,4]];
HERO_FX_BEATS[24]=[['ray',.04,.82,3],['plate',.06,.72,2],['scan',.05,.86,4],['in',.12,.94,4]];
HERO_FX_BEATS[25]=[['ray',.05,.84,4],['edge',.04,.70,3],['shard',.06,.86,4],['ray',.12,.96,5]];
HERO_FX_BEATS[26]=[['edge',.05,.85,4],['plate',.04,.72,3],['shard',.06,.86,4],['in',.12,.96,5]];
HERO_FX_BEATS[27]=[['ray',.04,.83,4],['scan',.05,.75,3],['plate',.06,.86,4],['in',.12,.96,5]];
HERO_FX_BEATS[28]=[["axis",0.035,0.72,3],["plate",0.060000000000000005,0.7849999999999999,3],["shard",0.085,0.85,3],["scan",0.11000000000000001,0.915,5]];
HERO_FX_BEATS[29]=[["plate",0.035,0.72,3],["in",0.060000000000000005,0.7849999999999999,3],["edge",0.085,0.85,3],["plate",0.11000000000000001,0.915,5]];
HERO_FX_BEATS[30]=[["edge",0.035,0.72,3],["echo",0.060000000000000005,0.7849999999999999,3],["edge",0.085,0.85,3],["shard",0.11000000000000001,0.915,5]];
HERO_FX_BEATS[31]=[["ray",0.035,0.72,3],["in",0.060000000000000005,0.7849999999999999,3],["plate",0.085,0.85,3],["in",0.11000000000000001,0.915,5]];
function skillBeatProfile(clip){
 const b=HERO_FX_BEATS[clip.char]?.[clip.k]||['ray',.08,.70,2];
 if(clip.variant==null)return b;
 const modes={shot:'axis',dash:'edge',slash:'edge',slam:'plate',guard:'plate',heal:'in',recall:'echo',scan:'scan',summon:'mark',ritual:'ray',cast:'shard'};
 const groups={chain:'fork',drain:'in',delayed:'clock',network:'scan',conceal:'echo',mirror:'shard',mark:'mark'};
 return [groups[clip.group]||modes[clip.family]||b[0],b[1],Math.min(.94,b[2]+(clip.variant===4?.08:0)),Math.min(4,b[3]+(clip.variant===4?1:0))];
}
function drawSkillBeat(g,clip,R,u,col,kind,angle){
 if(kind==='field'||kind==='cue'||R<7)return;
 const [mode,lead,spread,beats]=skillBeatProfile(clip),q=fxBudget(),hot=fxTheme(clip.char)[1],r=Math.min(R,180),n=Math.min(beats,q.trail===1?2:4),w=Math.max(1,Math.min(3,r*.028));
 const point=(z,a)=>[r*z*Math.cos(a),r*z*Math.sin(a)];
 g.save();g.rotate(angle);
 for(let j=0;j<n;j++){
  const age=(u-lead-j*.075)/(.55+j*.025);if(age<=0||age>=1)continue;
  const e=Math.sin(Math.PI*age)*Math.pow(1-age,.35),z=.22+(spread-.22)*age;
  g.save();g.globalAlpha*=e*.78;
  const a=j*TAU/n+clip.k*.29;
  if(mode==='edge'){const h=.14+age*.16;g.rotate((j-(n-1)/2)*.62);const pts=[[-r*z,r*h],[-r*z*.14,-r*h*.50],[r*z,-r*h]];vfxLine(g,pts,col,w*2.6);vfxLine(g,pts,hot,w)}
  else if(mode==='axis'){const y=(j-(n-1)/2)*r*.09;vfxLine(g,[[-r*z*.65,y],[r*z,y]],col,w*2.1);vfxLine(g,[[r*z*.15,y],[r*z,y]],hot,w)}
  else if(mode==='fork'){const pts=[point(.13,a),point(z*.48,a+.20),point(z*.65,a-.13),point(z,a)];vfxLine(g,pts,col,w*2.4);vfxLine(g,pts,hot,w)}
  else if(mode==='plate'||mode==='scan'||mode==='clock'){
   const z2=mode==='clock'?spread-(spread-.34)*age:z;
   g.beginPath();g.arc(0,0,r*z2,a-.34,a+.34);g.strokeStyle=col;g.lineWidth=w*2;g.stroke();
   angularLine(g,[point(z2*.82,a-.34),point(z2,a-.34),point(z2,a-.16)],hot,w);
  }else if(mode==='in'){const z2=spread-(spread-.18)*age;angularLine(g,[point(z2+.045,a-.08),point(z2,a),point(z2+.045,a+.08)],hot,w*1.5)}
  else if(mode==='echo'){g.translate(...point(z*.66,a));g.rotate(a);angularLine(g,[[-r*.12,-r*.08],[r*.14,0],[-r*.12,r*.08]],col,w*1.5)}
  else if(mode==='drop'){const p=point(z,a);vfxEllipse(g,p[0],p[1],r*.06,r*.095,col,w)}
  else if(mode==='shard'){const p=point(z,a);fxShard(g,p[0],p[1],Math.max(2,r*.09*(1-age*.5)),a,hot)}
  else{angularLine(g,[point(z*.52,a),point(z,a)],hot,w*1.5);if(mode==='mark')angularLine(g,[point(z,a-.11),point(z,a),point(z,a+.11)],col,w)}
  g.restore();
 }
 g.restore();
}
// Render-only finishing pass: character material, skill direction and tier stay independent of hit geometry.

/* Character-specific material pass. Replace the generic finish rather than stacking another
   full-screen layer. Radius, aim guides, fog and projectile simulation remain untouched. */
const HERO_MATERIALS=['steelblade','chronogear','sunshard','spore','optics','armor','flame','nightblade','lightning','thread','bloodgem','mirror','needle','railcoil','fist','gravity','pellet','chainblade','soundwave','twinflash','puppet','morphaxe','shockhammer','refraction','signal','thread','chainblade','signal'];
HERO_MATERIALS.push('needle','armor','nightblade','sunshard');
HERO_MATERIALS[36]='shockhammer';HERO_MATERIALS[37]='sunshard';HERO_MATERIALS[38]='railcoil';HERO_MATERIALS[39]='nightblade';
function premiumSkillFinish(g,clip,R,u,col,kind,angle){
 if((kind!=='impact'&&kind!=='contact')||R<5||u>=1)return;
 const material=HERO_MATERIALS[clip.char]||'optics',hot=fxTheme(clip.char)[1],heavy=clip.k===3||clip.variant===4,low=renderQuality==='low',high=renderQuality==='high',contact=kind==='contact',r=Math.min(R,contact?62:180),age=clamp(u,0,1);
 const fade=Math.sin(Math.PI*clamp(age+.13,0,1))*Math.pow(1-age,.75),w=Math.max(.65,Math.min(2.5,r*.026)),n=contact?2:low?2:high?6:4,sp=.32+.52*age;
 const pt=(z,a)=>[r*z*Math.cos(a),r*z*Math.sin(a)],line=(pts,c=col,l=w)=>vfxLine(g,pts,c,l),arc=(z,a,b,c=col,l=w)=>{g.beginPath();g.arc(0,0,r*Math.max(.02,z),a,b);g.strokeStyle=c;g.lineWidth=l;g.stroke()};
 const fill=(pts,c=col,alpha=.22)=>{g.save();g.globalAlpha*=alpha;g.beginPath();pts.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.closePath();g.fillStyle=c;g.fill();g.restore()};
 const edge=(pts)=>{line(pts,col,w*2.1);line(pts,hot,w*.72)};
 const shard=(z,a,size=.09)=>{const p=pt(z,a);g.save();g.translate(...p);g.rotate(a);const l=r*size;fill([[-l*.7,0],[0,-l*.64],[l,0],[0,l*.64]],col,.7);line([[-l*.7,0],[0,-l*.64],[l,0]],hot,w*.6);g.restore()};
 const radial=fn=>{for(let j=0;j<n;j++)fn(j,j*TAU/n+clip.k*.26)};
 g.save();g.globalAlpha*=fade*(contact?.95:.69);g.rotate(Number.isFinite(angle)?angle:0);
 // Slot/variant phase controls timing rather than changing the gameplay silhouette.
 const rotation=clip.k===2?-.36:clip.k===1?.24:0;
 g.rotate(rotation+(clip.variant==null?0:(clip.variant-2)*.045));
 switch(material){
 case 'steelblade':for(let j=0;j<(heavy?3:2);j++){const a=(j-(heavy?1:.5))*.48;g.save();g.rotate(a);const p=[pt(sp*.25,-.54),pt(sp*.72,-.38),pt(sp,.1),pt(sp*.48,.06)];fill(p,col,.44);edge(p.slice(0,3));g.restore()}break;
 case 'chronogear':radial((j,a)=>{const z=.85-.40*age;arc(z,a-age*.6,a+.42-age*.6,col,w*1.8);line([pt(z-.13,a),pt(z,a),pt(z,a+.12)],hot,w*.7)});break;
 case 'sunshard':radial((j,a)=>{fill([pt(.18,a),pt(sp,a-.09),pt(.92*sp,a),pt(sp,a+.09)],col,.45);edge([pt(.20,a),pt(sp,a)])});break;
 case 'spore':radial((j,a)=>{const p=pt(sp,a);vfxEllipse(g,p[0],p[1],r*.065,r*.040,col,w);if(!low)shard(sp*.65,a+.14,.055)});break;
 case 'optics':radial((j,a)=>{line([pt(sp-.15,a-.12),pt(sp,a-.12),pt(sp,a+.12),pt(sp-.15,a+.12)],hot,w);line([pt(.26,a),pt(.46,a)],col,w*.8)});break;
 case 'armor':radial((j,a)=>{const p=[pt(sp-.12,a-.22),pt(sp+.06,a-.20),pt(sp+.06,a+.20),pt(sp-.12,a+.22)];fill(p,col,.42);line(p,hot,w);if(!low)line([pt(sp-.04,a-.1),pt(sp-.04,a+.1)],col,w)});break;
 case 'flame':radial((j,a)=>{const p=[pt(.24,a-.10),pt(sp*.63,a+.15),pt(sp,a-.04),pt(sp*.55,a-.14)];fill(p,col,.52);edge(p.slice(0,3));if(!low)shard(sp,a+.10,.04)});break;
 case 'nightblade':for(let j=0;j<2;j++){const a=(j-.5)*.55;g.save();g.rotate(a);fill([pt(.25,-.65),pt(sp,-.35),pt(sp,.22),pt(.37,.06)],'#110b21',.78);arc(sp,-.53,.23,col,w*2);arc(sp-.03,-.38,.11,hot,w*.6);g.restore()}break;
 case 'lightning':radial((j,a)=>{const pts=[pt(.16,a),pt(sp*.49,a+.19),pt(sp*.71,a-.14),pt(sp,a)];edge(pts);if(!low)line([pts[1],pt(sp*.76,a+.36)],col,w*.7)});break;
 case 'thread':radial((j,a)=>{line([pt(.17,a),pt(sp,a),pt(sp,a+TAU/n)],col,w*.75);shard(sp,a,.06)});break;
 case 'bloodgem':radial((j,a)=>{shard(.83-.49*age,a,.12);line([pt(.26,a),pt(.66-.25*age,a)],col,w*.7)});break;
 case 'signal':radial((j,a)=>{const p=[pt(sp*.52,a-.18),pt(sp,a),pt(sp*.52,a+.18)];edge(p);if(!low)shard(sp*.36,a,.045)});break;
 case 'refraction':radial((j,a)=>{const p=[pt(.24,a-.15),pt(sp,a),pt(sp*.65,a+.22)];fill(p,col,.35);edge(p);});break;
 case 'mirror':radial((j,a)=>{const p=[pt(sp-.18,a-.18),pt(sp+.04,a),pt(sp-.13,a+.25)];fill(p,col,.45);line(p,hot,w);if(!low)line([p[0],p[2]],col,w*.65)});break;
 case 'needle':{const l=r*sp;edge([[-l*.72,0],[l,0]]);for(const s of [-1,1])line([[l*.52,s*r*.10],[l,s*r*.04]],col,w*.75);break}
 case 'railcoil':{const l=r*sp;for(const s of [-1,1])edge([[-l*.58,s*r*.13],[l,s*r*.075]]);for(let j=0;j<n;j++){const x=-l*.4+j*l*1.2/n;line([[x,-r*.13],[x+r*.08,0],[x,r*.13]],hot,w*.65)}break}
 case 'fist':for(let j=0;j<(heavy?3:2);j++){const a=(j-1)*.4;g.save();g.rotate(a);fill([pt(.15,-.18),pt(sp,-.14),pt(sp,.14),pt(.15,.18)],col,.34);edge([pt(sp,-.18),pt(sp,.18)]);g.restore()}break;
 case 'gravity':radial((j,a)=>{const z=.86-.55*age;arc(z,a+.5*age,a+.65+.5*age,col,w*1.8);shard(z,a+.65+.5*age,.055)});break;
 case 'pellet':for(let j=0;j<n+1;j++){const a=(j-n/2)*.20;edge([pt(sp*.52,a),pt(sp,a)]);if(!low)shard(sp,a,.045)}break;
 case 'chainblade':{arc(sp,-1.18,1.06,col,w*2);arc(sp-.045,-.84,.86,hot,w*.7);for(let j=0;j<n;j++){const a=-1.05+j*2.1/Math.max(1,n-1),p=pt(sp-.13,a);g.save();g.translate(...p);g.rotate(a+Math.PI/2);vfxEllipse(g,0,0,r*.065,r*.027,col,w*.65);g.restore()}break}
 case 'soundwave':for(let j=0;j<n;j++){const z=Math.min(.92,sp*.64+j*.11);arc(z,-.86,.86,col,w*1.45);arc(z,-.24,.24,hot,w*.7)}break;
 case 'twinflash':for(const s of [-1,1]){const y=s*r*.15,l=r*sp;edge([[-l*.48,y],[l,y]]);line([[l*.58,y-s*r*.06],[l,y],[l*.58,y+s*r*.06]],hot,w*.7)}break;
 case 'puppet':radial((j,a)=>{const p=pt(sp,a);line([[0,-r*.13],p,pt(sp*.74,a+.22)],col,w*.75);shard(sp,a,.075)});break;
 case 'shockhammer':{const z=.23+.67*age;for(let j=0;j<(low?2:3);j++){const a=(j-1)*.83;g.save();g.rotate(a);const pts=[pt(z*.20,-.24),pt(z*.63,-.13),pt(z*.79,.12),pt(z,.06)];edge(pts);if(!contact)line([pt(z*.70,-.30),pt(z*.91,-.19),pt(z*.98,.17)],col,w*.85);g.restore()}break}
 case 'morphaxe':{const long=clip.k===1||clip.k===2;const p=long?[pt(.18,-.08),pt(sp,-.16),pt(sp,.16),pt(.18,.08)]:[pt(.25,-.5),pt(sp,-.55),pt(sp,.47),pt(.31,.16)];fill(p,col,.48);edge(p.slice(0,3));if(!long)arc(sp,-.55,.47,hot,w*.9);break}
 }
 // Sparse ultimate punctuation; not a filled flash or another targeting boundary.
 if(heavy&&!low&&!contact){for(let j=0;j<4;j++){const a=j*TAU/4;line([pt(.83,a-.09),pt(.90,a),pt(.83,a+.09)],hot,w*.65)}}
 g.restore();
}
// A1: four distinct operative signatures; decoration only, never a hit area.
function originPhase1Finish(g,clip,R,u,col,kind,angle){
 if(!Number.isFinite(R+u)||R<5||u>=1||!['impact','contact','field','cue'].includes(kind)||clip.char<0||clip.char>3)return;
 const r=Math.min(R,kind==='contact'?55:160),k=clip.k,ch=clip.char,low=renderQuality==='low',hot=fxTheme(ch)[1],w=Math.max(.8,Math.min(2.6,r*.025));
 const t=clamp(u,0,1),e=kind==='field'?.38:Math.sin(Math.PI*clamp(t+.12,0,1))*(1-t),z=.28+.57*t;
 const pt=(a,b)=>[r*a*Math.cos(b),r*a*Math.sin(b)];
 const edge=(p)=>{vfxLine(g,p,col,w*2.1);vfxLine(g,p,hot,w*.65)};
 const arc=(a,b,c,ink=col,weight=1.45)=>{g.beginPath();g.arc(0,0,r*a,b,c);g.strokeStyle=ink;g.lineWidth=w*weight;g.stroke()};
 const blade=(a,span,rad)=>{const p=[pt(rad*.28,a-span*.75),pt(rad*.78,a-span*.48),pt(rad,a),pt(rad*.71,a+span*.16),pt(rad*.28,a-span*.75)];g.save();g.globalAlpha*=.38;g.beginPath();p.forEach(([x,y],j)=>j?g.lineTo(x,y):g.moveTo(x,y));g.fillStyle=col;g.fill();g.restore();edge(p.slice(0,3))};
 const n=low?3:k===3?8:5;
 g.save();g.rotate(angle||0);g.globalAlpha*=e;
 if(ch===0){ // Cairn: solid steel silhouettes, parry and directional arcs.
  if(k===0){for(const j of [-1,1])edge([[-r*z,j*r*.16],[-r*.12,j*r*.05],[r*z,j*r*.25]]);blade(-.14,.62,z)}
  if(k===1){for(const j of [-1,0,1]){const a=j*.42;edge([pt(.55,a-.16),pt(.78,a-.12),pt(.88,a),pt(.78,a+.12),pt(.55,a+.16)])}arc(.9,-.73,.73,hot)}
  if(k===2){for(let j=0;j<(low?2:3);j++)blade(j*2.05+t*.65,1.15,.92)}
  if(k===3){blade(-.18+t*.36,.72,.98);for(let j=0;j<n;j++){let a=-.72+1.44*j/(n-1);edge([pt(.20,a),pt(.45,a+.05),pt(.66,a-.06),pt(z,a)])}}
 }else if(ch===1){ // Krobel: inward rewind, delayed clock, displaced echo, frozen dial.
  if(k===0){const rad=.9-.58*t;for(let j=0;j<n;j++){const a=j*TAU/n-t*.8;edge([pt(rad,a-.18),pt(rad*.74,a),pt(rad,a+.18)])}arc(rad,-2.7,2.7)}
  if(k===1){arc(.82,-Math.PI,Math.PI);arc(.72,-Math.PI,-Math.PI+TAU*t,hot,2.1);for(let j=0;j<n;j++){let a=j*TAU/n;edge([pt(.68,a),pt(.82,a)])}edge([[0,0],pt(.59,-Math.PI/2+t*TAU)])}
  if(k===2){for(const j of [-1,1]){g.save();g.translate(j*r*.35,0);arc(.32,-Math.PI,Math.PI);edge([[-r*.16,0],[0,-r*.20],[r*.16,0],[0,r*.20],[-r*.16,0]]);g.restore()}edge([[-r*.16,0],[r*.16,0]])}
  if(k===3){arc(.87,-Math.PI,Math.PI);arc(.52,-Math.PI,Math.PI,hot);for(let j=0;j<n;j++){let a=j*TAU/n;edge([pt(.74,a),pt(.87,a)])}edge([pt(.60,-Math.PI/2),[0,0],pt(.40,.35)]);edge([pt(.48,-Math.PI/2),[0,0],pt(.31,.35)])}
 }else if(ch===2){ // Elysia: focused rays, inward healing cross, seal, radiant judgment.
  if(k===0){for(let j=0;j<n;j++){let a=j*TAU/n;edge([pt(.12,a),pt(z,a),pt(z*.65,a+.14)])}arc(.24,0,TAU,hot)}
  if(k===1){const d=r*(.58-.25*t);edge([[-d,0],[d,0]]);edge([[0,-d],[0,d]]);for(const a of [0,Math.PI/2,Math.PI,Math.PI*1.5]){arc(.74-.28*t,a-.22,a+.22)}}
  if(k===2){const a=.68*r;edge([[0,-a],[a*.66,0],[0,a],[-a*.66,0],[0,-a]]);edge([[-a*.24,0],[a*.24,0]]);edge([[0,-a*.24],[0,a*.24]])}
  if(k===3){for(let j=0;j<n;j++){let a=j*TAU/n;edge([pt(.20,a-.07),pt(.90,a),pt(.20,a+.07)])}arc(.83,0,TAU,hot);arc(.34,0,TAU)}
 }else{ // Vernok: impact droplets, membrane lobes, spreading colonies, rupture.
  if(k===0){for(let j=0;j<n;j++){let a=j*TAU/n;const q=pt(z,a);g.save();g.translate(...q);g.beginPath();g.arc(0,0,r*.055,0,TAU);g.fillStyle=col;g.fill();g.restore();edge([pt(.18,a),pt(z*.85,a+.1)])}}
  if(k===1){for(let j=0;j<n;j++){const a=j*TAU/n;arc(.72,a-.34,a+.34);edge([pt(.72,a-.34),pt(.53,a),pt(.72,a+.34)])}arc(.49,0,TAU)}
  if(k===2){for(let j=0;j<n;j++){const a=j*TAU/n+t*.25,q=pt(.55,a);g.save();g.translate(...q);arc(.16+.08*t,0,TAU);arc(.08,0,TAU,hot);g.restore();edge([pt(.23,a),pt(.42,a)])}}
  if(k===3){for(let j=0;j<n;j++){let a=j*TAU/n;edge([pt(.13,a),pt(.37,a+.20),pt(.63,a-.13),pt(z,a)]);arc(.62,a-.19,a+.19)}arc(.91,0,TAU)}
 }
 g.restore();
}
// Distinct mutation tier marks and passive/basic contact accents. All local-space, bounded.
function originMutationFinish(g,c,R,u,col,kind,angle){
 if(c.char>=32||c.variant==null||R<5||u>=1)return;
 const r=Math.min(R,kind==='contact'?48:kind==='cue'?55:150),v=c.variant,k=c.k,t=clamp(u,0,1),low=renderQuality==='low',hot=fxTheme(c.char)[1],w=Math.max(.8,Math.min(2.4,r*.025)),n=low?2:v===4?5:3;
 const pt=(z,a)=>[r*z*Math.cos(a),r*z*Math.sin(a)],edge=p=>{vfxLine(g,p,col,w*1.7);vfxLine(g,p,hot,w*.65)};
 const arc=(z,a,b)=>{g.beginPath();g.arc(0,0,r*z,a,b);g.strokeStyle=col;g.lineWidth=w;g.stroke()};
 g.save();g.rotate(angle||0);g.globalAlpha*=kind==='field'?.52:Math.sin(Math.PI*clamp(t+.12,0,1))*(1-t);
 for(let j=0;j<n;j++){const a=j*TAU/n+(v===5?-t:t)*.7+k*.24,z=.42+.40*t;
  if(c.char===0)edge([pt(.25,a-.25),pt(z,a),pt(.52,a+.32)]);
  else if(c.char===1){arc(z,a-.26,a+.26);edge([pt(z,a),pt(.38,a)])}
  else if(c.char===2)edge([pt(.29,a),pt(z,a-.16),pt(.82,a),pt(z,a+.16),pt(.29,a)]);
  else if(c.char===3){edge([pt(.24,a),pt(z*.66,a+.14),pt(z,a-.14)]);arc(.73,a-.14,a+.14)}else if(c.char===4){arc(z,a-.24,a+.24);edge([pt(.60,a),pt(.87,a)])}else if(c.char===5)edge([pt(.45,a-.25),pt(.78,a-.25),pt(.88,a),pt(.78,a+.25),pt(.45,a+.25)]);else if(c.char===6)edge([pt(.20,a),pt(.49,a+.22),pt(.58,a-.19),pt(z,a+.08)]);else if(c.char===7){arc(z,a-.52,a+.12);edge([pt(.22,a+.22),pt(z,a-.12)])}else if(c.char===8)edge([pt(.15,a),pt(.43,a+.23),pt(.52,a-.21),pt(z,a)]);else if(c.char===9){edge([pt(.43,a-.22),pt(.83,a),pt(.43,a+.22),pt(.43,a-.22)]);arc(.7,a-.12,a+.12)}else if(c.char===10)edge([pt(.23,a),pt(.59,a-.23),pt(z,a),pt(.59,a+.23),pt(.23,a)]);else if(c.char===11){edge([pt(.3,a-.2),pt(z,a-.2),pt(z,a+.2),pt(.3,a+.2)]);arc(.58,a-.15,a+.15)}else if(c.char===12){edge([pt(.42,a),pt(.85,a)]);arc(.72,a-.15,a+.15)}else if(c.char===13){edge([pt(.24,a-.09),pt(z,a-.09),pt(z,a+.09),pt(.24,a+.09)])}else if(c.char===14)edge([pt(.23,a-.25),pt(z,a),pt(.48,a+.25)]);else if(c.char===15){arc(z,a-.38,a+.38);edge([pt(.3,a),pt(.62,a+.14)])}else if(c.char===16){for(const d of [-.12,0,.12])edge([pt(.36,a+d),pt(z,a+d)])}else if(c.char===17){arc(z,a-.38,a+.38);edge([pt(.66,a-.25),pt(z,a),pt(.58,a+.2)])}else if(c.char===18){arc(z,a-.30,a+.30);arc(z*.67,a-.30,a+.30)}else if(c.char===19){edge([pt(.28,a-.13),pt(z,a-.13)]);edge([pt(.28,a+.13),pt(z,a+.13)])}else if(c.char===20){edge([pt(.22,a-.16),pt(z,a),pt(.22,a+.16)]);arc(.75,a-.16,a+.16)}else if(c.char===21){edge([pt(.35,a-.28),pt(z,a-.18),pt(z,a+.18),pt(.35,a+.28)])}else if(c.char===22){edge([pt(.18,a),pt(.42,a+.14),pt(.55,a-.17),pt(z,a)]);arc(.8,a-.2,a+.2)}else if(c.char===23){edge([pt(.22,a-.23),pt(.52,a),pt(z,a+.26)]);arc(.78,a-.22,a+.22)}else if(c.char===24){edge([pt(.32,a-.2),pt(.64,a),pt(.32,a+.2)]);arc(.8,a-.12,a+.12)}else if(c.char===25){edge([pt(.2,a-.12),pt(z,a+.12)]);edge([pt(.2,a+.12),pt(z,a-.12)])}else if(c.char===26){edge([pt(.35,a-.24),pt(.75,a-.24),pt(.82,a),pt(.75,a+.24),pt(.35,a+.24)]);arc(z,a-.2,a+.2)}else if(c.char===27){arc(.55,a-.27,a+.27);arc(.84,a-.16,a+.16);edge([pt(.55,a),pt(.84,a)])}else if(c.char===28){edge([pt(.2,a),pt(z,a)]);edge([pt(.55,a-.2),pt(.73,a),pt(.55,a+.2)])}else if(c.char===29){arc(.75,a-.36,a+.36);edge([pt(.86,a-.22),pt(.43,a),pt(.86,a+.22)])}else if(c.char===30){edge([pt(.17,a-.3),pt(z,a+.24)]);edge([pt(.3,a-.42),pt(z,a+.10)])}else{edge([pt(.38,a),pt(.62,a-.24),pt(.84,a),pt(.62,a+.24),pt(.38,a)]);arc(.88,a-.18,a+.18)}
  if(v===3)edge([pt(.84,a-.12),pt(.95,a),pt(.84,a+.12)]);
  else if(v===4)edge([pt(.52,a),pt(.95,a+.09)]);
  else if(v===5)edge([pt(.62,a-.15),pt(.42,a),pt(.62,a+.15)]);
  else if(v===6){arc(.91,a-.25,a+.25);edge([pt(.91,a),pt(.70,a)])}
  else if(v===1)arc(.58,a-.18,a+.18);else if(v===2)edge([pt(.62,a-.1),pt(.79,a+.10)]);
 }
 g.restore();
}
function arcContact(g,r,a,b,col,w){g.beginPath();g.arc(0,0,r,a,b);g.strokeStyle=col;g.lineWidth=w;g.stroke()}
function originContactAccent(g,ch,R,u,col,kind,angle=0){
 if(ch<0||ch>31||!Number.isFinite(ch)||u>=1)return;
 const r=Math.min(48,R),w=Math.max(1,r*.055),hot=fxTheme(ch)[1],z=.45+.5*u,n=renderQuality==='low'?2:3;
 const pt=(v,a)=>[r*v*Math.cos(a),r*v*Math.sin(a)],edge=p=>{vfxLine(g,p,col,w*1.8);vfxLine(g,p,hot,w*.65)};
 g.save();g.rotate(angle);g.globalAlpha*=1-u;
 for(let j=0;j<n;j++){const a=j*TAU/n+u*.5;
  if(ch===0){const y=(j-(n-1)/2)*r*.28;edge([[-r*z,y+r*.2],[r*z,y-r*.2]])}
  else if(ch===1){g.beginPath();g.arc(0,0,r*z,a-.25,a+.25);g.strokeStyle=col;g.lineWidth=w;g.stroke();edge([pt(z,a),pt(.32,a)])}
  else if(ch===2)edge([pt(.22,a),pt(z,a-.15),pt(z+.08,a),pt(z,a+.15),pt(.22,a)]);
  else if(ch===3)edge([pt(.23,a),pt(z*.6,a+.16),pt(z,a-.12)]);else if(ch===4){arcContact(g,r*z,a-.2,a+.2,col,w);edge([pt(.4,a),pt(z,a)])}else if(ch===5)edge([pt(.35,a-.28),pt(z,a-.28),pt(z,a+.28),pt(.35,a+.28)]);else if(ch===6)edge([pt(.14,a),pt(.5,a+.2),pt(z,a-.1)]);else if(ch===7)edge([pt(.1,a+.35),pt(.58,a+.09),pt(z,a-.35)]);else if(ch===8)edge([pt(.15,a),pt(.44,a+.3),pt(.5,a-.19),pt(z,a)]);else if(ch===9)edge([pt(.35,a-.22),pt(z,a),pt(.35,a+.22),pt(.35,a-.22)]);else if(ch===10)edge([pt(.14,a),pt(.49,a-.25),pt(z,a),pt(.49,a+.25),pt(.14,a)]);else if(ch===11){edge([pt(.22,a-.23),pt(z,a-.23),pt(z,a+.23),pt(.22,a+.23)]);edge([pt(.28,a),pt(z,a)])}else if(ch===12)edge([pt(.42,a),pt(z,a)]);else if(ch===13){edge([pt(.2,a-.13),pt(z,a-.13)]);edge([pt(.2,a+.13),pt(z,a+.13)])}else if(ch===14)edge([pt(.23,a-.18),pt(z,a),pt(.42,a+.18)]);else if(ch===15){arcContact(g,r*z,a-.38,a+.38,col,w);edge([pt(.3,a),pt(z,a)])}else if(ch===16){for(const d of [-.12,.12])edge([pt(.34,a+d),pt(z,a+d)])}else if(ch===17){arcContact(g,r*z,a-.38,a+.38,col,w);edge([pt(.48,a-.16),pt(z,a),pt(.52,a+.2)])}else if(ch===18){arcContact(g,r*z,a-.28,a+.28,col,w);arcContact(g,r*z*.68,a-.28,a+.28,col,w)}else if(ch===19){edge([pt(.30,a-.12),pt(z,a-.12)]);edge([pt(.30,a+.12),pt(z,a+.12)])}else if(ch===20){edge([pt(.18,a-.14),pt(z,a),pt(.18,a+.14)])}else if(ch===21){edge([pt(.35,a-.24),pt(z,a-.24),pt(z,a+.24),pt(.35,a+.24)])}else if(ch===22){edge([pt(.12,a),pt(.43,a+.16),pt(.51,a-.17),pt(z,a)])}else if(ch===23){edge([pt(.16,a-.28),pt(.55,a),pt(z,a+.28)])}else if(ch===24){edge([pt(.27,a-.25),pt(z,a),pt(.27,a+.25)]);arcContact(g,r*z,a-.15,a+.15,col,w)}else if(ch===25){edge([pt(.15,a-.12),pt(z,a+.12)]);edge([pt(.15,a+.12),pt(z,a-.12)])}else if(ch===26){edge([pt(.25,a-.3),pt(z,a-.3),pt(z,a+.3),pt(.25,a+.3)])}else if(ch===27){arcContact(g,r*z,a-.25,a+.25,col,w);arcContact(g,r*z*.6,a-.25,a+.25,col,w)}else if(ch===28){edge([pt(.18,a),pt(z,a)]);edge([pt(.4,a-.25),pt(.58,a),pt(.4,a+.25)])}else if(ch===29){arcContact(g,r*z,a-.34,a+.34,col,w);edge([pt(z,a),pt(.2,a)])}else if(ch===30){edge([pt(.18,a-.25),pt(z,a+.25)]);edge([pt(.3,a-.4),pt(z,a+.06)])}else{edge([pt(.2,a),pt(.5,a-.22),pt(z,a),pt(.5,a+.22),pt(.2,a)])}
 }
 if(kind==='parry'){edge([[-r*.4,r*.25],[0,-r*.45],[r*.4,r*.25]])}
 g.restore();
}
function drawOriginPassive(f,a,t){
 if(f.owner!==me||!f.target||!(f.target===me||(f.kind==='traps'?groundSight(me,f):sight(me,f.target))))return;
 ctx.save();ctx.translate(a.x,a.y);originContactAccent(ctx,f.owner.char,Math.max(8,Math.min(characterRadius(),f.r*scale)),1-t,f.c,f.kind);ctx.restore();
}
function originPhase2Finish(g,c,R,u,col,kind,angle){
 if(c.char<4||c.char>=8||R<5||u>=1)return;
 const ch=c.char,k=c.k,r=Math.min(R,kind==='contact'?50:kind==='cue'?55:160),t=clamp(u,0,1),low=renderQuality==='low',n=low?2:k===3?6:4,hot=fxTheme(ch)[1],w=Math.max(.8,Math.min(2.7,r*.025)),z=.32+.53*t;
 const pt=(v,a)=>[r*v*Math.cos(a),r*v*Math.sin(a)],edge=p=>{vfxLine(g,p,col,w*2);vfxLine(g,p,hot,w*.7)},arc=(v,a,b)=>arcContact(g,r*v,a,b,col,w);
 g.save();g.rotate(angle||0);g.globalAlpha*=kind==='field'?.48:Math.sin(Math.PI*clamp(t+.13,0,1))*(1-t);
 for(let j=0;j<n;j++){const a=j*TAU/n;
 if(ch===4){
  if(k===0){edge([pt(.68,a-.24),pt(.68,a),pt(.44,a)]);arc(z,a-.17,a+.17)}
  if(k===1){arc(z,a-.45,a+.45);edge([pt(.22,a),pt(z,a)])}
  if(k===2){edge([pt(.82,a-.2),pt(.59,a-.2),pt(.59,a+.2),pt(.82,a+.2)]);arc(.40,a-.19,a+.19)}
  if(k===3){arc(.85,a-.30,a+.30);edge([pt(.18,a),pt(.56,a),pt(.82,a+.15)])}
 }else if(ch===5){
  if(k===0){edge([pt(.18,a),pt(.48,a-.17),pt(z,a+.1)])}
  if(k===1){edge([pt(.42,a-.30),pt(.72,a-.30),pt(.82,a),pt(.72,a+.30),pt(.42,a+.30)])}
  if(k===2){edge([[-r*z,(j-(n-1)/2)*r*.27],[r*z,(j-(n-1)/2)*r*.13]])}
  if(k===3){arc(.85,a-.36,a+.36);edge([pt(.36,a-.22),pt(.69,a),pt(.36,a+.22)])}
 }else if(ch===6){
  if(k===0)edge([pt(.16,a),pt(.48,a+.20),pt(z,a-.12)]);
  if(k===1){edge([pt(.26,a-.23),pt(z,a-.10),pt(.52,a+.18)]);arc(z,a-.16,a+.16)}
  if(k===2){edge([pt(.22,a),pt(.52,a+.19),pt(.70,a-.15),pt(.86,a)]);arc(.78,a-.23,a+.23)}
  if(k===3){edge([pt(.10,a),pt(.43,a-.22),pt(.60,a+.13),pt(z,a)]);arc(.86,a-.29,a+.29)}
 }else{
  if(k===0)edge([pt(.18,a+.36),pt(.50,a+.11),pt(z,a-.35)]);
  if(k===1){arc(.84-.45*t,a-.36,a+.28);edge([pt(.66,a-.15),pt(.30,a)])}
  if(k===2){edge([pt(.20,a+.25),pt(z,a-.14),pt(.60,a-.44)])}
  if(k===3){arc(.86,a-.50,a+.05);edge([pt(.24,a+.30),pt(.55,a),pt(z,a-.42)])}
 }
 }
 g.restore();
}
function originPhase3Finish(g,c,R,u,col,kind,angle){
 if(c.char<8||c.char>=12||R<5||u>=1)return;
 const ch=c.char,k=c.k,r=Math.min(R,kind==='contact'?50:kind==='cue'?55:160),t=clamp(u,0,1),n=renderQuality==='low'?2:k===3?6:4,hot=fxTheme(ch)[1],w=Math.max(.8,Math.min(2.7,r*.025)),z=.32+.53*t;
 const pt=(v,a)=>[r*v*Math.cos(a),r*v*Math.sin(a)],edge=p=>{vfxLine(g,p,col,w*2);vfxLine(g,p,hot,w*.7)},arc=(v,a,b)=>arcContact(g,r*v,a,b,col,w);
 g.save();g.rotate(angle||0);g.globalAlpha*=kind==='field'?.48:Math.sin(Math.PI*clamp(t+.13,0,1))*(1-t);
 for(let j=0;j<n;j++){const a=j*TAU/n;
 if(ch===8){
  if(k===0)edge([pt(.14,a),pt(.48,a+.25),pt(.52,a-.21),pt(z,a)]);
  if(k===1){arc(.82-.4*t,a-.3,a+.3);edge([pt(.68,a),pt(.27,a+.14)])}
  if(k===2)edge([pt(.16,a),pt(.42,a-.23),pt(.61,a+.27),pt(z,a-.1)]);
  if(k===3){arc(.86,a-.37,a+.37);edge([pt(.22,a),pt(.5,a+.19),pt(.73,a-.18),pt(z,a)])}
 }else if(ch===9){
  if(k===0)edge([[-r*z,(j-(n-1)/2)*r*.16],[0,0],[r*z,(j-(n-1)/2)*r*.24]]);
  if(k===1){edge([pt(.46,a-.25),pt(.8,a),pt(.46,a+.25),pt(.46,a-.25)]);arc(.85,a-.17,a+.17)}
  if(k===2)edge([pt(.14,a),pt(.68,a),pt(.68,a+.35),pt(.16,a+.35)]);
  if(k===3){edge([pt(.25,a),pt(.85,a),pt(.85,a+TAU/n),pt(.25,a+TAU/n)]);arc(.57,a-.25,a+.25)}
 }else if(ch===10){
  if(k===0)edge([pt(.2,a-.32),pt(.53,a-.14),pt(z,a+.28)]);
  if(k===1){edge([pt(.18,a),pt(.48,a-.20),pt(.78-.36*t,a),pt(.48,a+.20),pt(.18,a)])}
  if(k===2){arc(.86-.42*t,a-.28,a+.28);edge([pt(.72,a),pt(.48,a+.12),pt(.14,a)])}
  if(k===3){arc(.85,a-.36,a+.36);edge([pt(.25,a),pt(.6,a-.2),pt(z,a),pt(.6,a+.2),pt(.25,a)])}
 }else{
  if(k===0)edge([pt(.29,a-.19),pt(.81,a),pt(.39,a+.27),pt(.29,a-.19)]);
  if(k===1)edge([pt(.4,a-.28),pt(.72,a-.28),pt(.82,a),pt(.72,a+.28),pt(.4,a+.28)]);
  if(k===2){edge([pt(.31,a-.24),pt(z,a-.24),pt(z,a+.24),pt(.31,a+.24)]);edge([pt(.33,a),pt(z,a)])}
  if(k===3){arc(.86,a-.25,a+.25);edge([pt(.20,a-.25),pt(.64,a),pt(.20,a+.25),pt(.20,a-.25)])}
 }
 }
 g.restore();
}
function originPhase4Finish(g,c,R,u,col,kind,angle){
 if(c.char<12||c.char>=16||R<5||u>=1)return;
 const ch=c.char,k=c.k,r=Math.min(R,kind==='contact'?50:kind==='cue'?55:160),t=clamp(u,0,1),n=renderQuality==='low'?2:k===3?6:4,hot=fxTheme(ch)[1],w=Math.max(.8,Math.min(2.7,r*.025)),z=.32+.53*t;
 const pt=(v,a)=>[r*v*Math.cos(a),r*v*Math.sin(a)],edge=p=>{vfxLine(g,p,col,w*2);vfxLine(g,p,hot,w*.7)},arc=(v,a,b)=>arcContact(g,r*v,a,b,col,w);
 g.save();g.rotate(angle||0);g.globalAlpha*=kind==='field'?.48:Math.sin(Math.PI*clamp(t+.13,0,1))*(1-t);
 for(let j=0;j<n;j++){const a=j*TAU/n;
 if(ch===12){
  if(k===0)edge([pt(.45,a),pt(z,a)]);
  if(k===1){arc(.82-.4*t,a-.18,a+.18);edge([pt(.72,a),pt(.42,a)])}
  if(k===2)edge([pt(.22,a-.24),pt(.58,a),pt(.22,a+.24)]);
  if(k===3){arc(.84,a-.2,a+.2);edge([pt(.34,a),pt(z,a)])}
 }else if(ch===13){
  if(k===0){edge([pt(.18,a-.09),pt(z,a-.09)]);edge([pt(.18,a+.09),pt(z,a+.09)])}
  if(k===1)edge([pt(.44,a-.28),pt(.78,a),pt(.44,a+.28),pt(.44,a-.28)]);
  if(k===2){edge([pt(.28,a-.30),pt(z,a),pt(.28,a+.30)])}
  if(k===3){arc(.86,a-.29,a+.29);edge([pt(.18,a-.14),pt(.54,a),pt(z,a+.14)])}
 }else if(ch===14){
  if(k===0)edge([pt(.17,a),pt(.48,a-.19),pt(z,a+.1)]);
  if(k===1){edge([pt(.42,a-.23),pt(.72,a),pt(.42,a+.23)]);arc(.81,a-.2,a+.2)}
  if(k===2)edge([pt(.2,a-.36),pt(.63,a),pt(.2,a+.36)]);
  if(k===3){arc(.75,a-.36,a+.36);edge([pt(.16,a),pt(.52,a-.21),pt(z,a+.13)])}
 }else{
  if(k===0){arc(z,a-.32,a+.32);edge([pt(.3,a),pt(.62,a+.14)])}
  if(k===1){arc(.78,a-.31,a+.31);edge([pt(.25,a),pt(.58,a+.25),pt(z,a)])}
  if(k===2){arc(.85-.48*t,a-.3,a+.3);edge([pt(.78,a),pt(.36,a)])}
  if(k===3){arc(.86-.28*t,a-.38,a+.38);edge([pt(.25,a),pt(.65,a+.2),pt(.85,a)])}
 }
 }
 g.restore();
}
function originPhase5Finish(g,c,R,u,col,kind,angle){
 if(c.char<16||c.char>=20||R<5||u>=1)return;
 const ch=c.char,k=c.k,r=Math.min(R,kind==='contact'?50:kind==='cue'?55:160),t=clamp(u,0,1),n=renderQuality==='low'?2:k===3?5:3,hot=fxTheme(ch)[1],w=Math.max(.8,Math.min(2.7,r*.025)),z=.32+.53*t;
 const pt=(v,a)=>[r*v*Math.cos(a),r*v*Math.sin(a)],edge=p=>{vfxLine(g,p,col,w*2);vfxLine(g,p,hot,w*.7)},arc=(v,a,b)=>arcContact(g,r*v,a,b,col,w);
 g.save();g.rotate(angle||0);g.globalAlpha*=kind==='field'?.48:Math.sin(Math.PI*clamp(t+.13,0,1))*(1-t);
 for(let j=0;j<n;j++){const a=j*TAU/n;
 if(ch===16){if(k===0){for(const d of [-.12,0,.12])edge([pt(.26,a+d),pt(z,a+d)])}else if(k===1){arc(.8-.38*t,a-.28,a+.28);edge([pt(.65,a),pt(.35,a)])}else if(k===2)edge([pt(.24,a-.25),pt(z,a),pt(.24,a+.25)]);else{arc(.82,a-.24,a+.24);edge([pt(.26,a),pt(.62,a+.12),pt(z,a-.12)])}}
 else if(ch===17){if(k===0){arc(.84,a-.45,a+.45);edge([pt(.55,a-.24),pt(z,a),pt(.61,a+.23)])}else if(k===1)edge([pt(.2,a),pt(.42,a+.13),pt(.62,a-.13),pt(z,a)]);else if(k===2){arc(.83-.35*t,a-.29,a+.29);edge([pt(.74,a),pt(.3,a)])}else{arc(.86,a-.4,a+.4);arc(.66,a-.25,a+.25)}}
 else if(ch===18){if(k===0){arc(z,a-.34,a+.34);arc(z*.62,a-.27,a+.27)}else if(k===1)edge([pt(.22,a),pt(.55,a-.22),pt(z,a),pt(.55,a+.22),pt(.22,a)]);else if(k===2){arc(.85-.4*t,a-.3,a+.3);arc(z,a-.3,a+.3)}else{arc(.86,a-.37,a+.37);arc(.62,a-.30,a+.30);edge([pt(.25,a),pt(.81,a)])}}
 else {if(k===0){edge([pt(.28,a-.12),pt(z,a-.12)]);edge([pt(.28,a+.12),pt(z,a+.12)])}else if(k===1){arc(.8-.35*t,a-.2,a+.2);edge([pt(.36,a-.15),pt(.55,a),pt(.36,a+.15)])}else if(k===2)edge([pt(.22,a-.24),pt(.68,a),pt(.22,a+.24)]);else{arc(.85,a-.2,a+.2);edge([pt(.16,a),pt(.56,a),pt(z,a+.14)])}}
 }
 g.restore();
}
function originPhase6Finish(g,c,R,u,col,kind,angle){
 if(c.char<20||c.char>=24||R<5||u>=1)return;
 const ch=c.char,k=c.k,r=Math.min(R,kind==='contact'?50:kind==='cue'?55:160),t=clamp(u,0,1),n=renderQuality==='low'?2:k===3?5:3,hot=fxTheme(ch)[1],w=Math.max(.8,Math.min(2.7,r*.025)),z=.32+.53*t;
 const pt=(v,a)=>[r*v*Math.cos(a),r*v*Math.sin(a)],edge=p=>{vfxLine(g,p,col,w*2);vfxLine(g,p,hot,w*.7)},arc=(v,a,b)=>arcContact(g,r*v,a,b,col,w);
 g.save();g.rotate(angle||0);g.globalAlpha*=kind==='field'?.48:Math.sin(Math.PI*clamp(t+.13,0,1))*(1-t);
 for(let j=0;j<n;j++){const a=j*TAU/n;
 if(ch===20){if(k===0){edge([pt(.15,a-.25),pt(z,a+.16)]);edge([pt(.15,a+.25),pt(z,a-.16)])}else if(k===1){edge([pt(.18,a),pt(.55,a-.26),pt(.84,a),pt(.55,a+.26),pt(.18,a)]);arc(.78,a-.17,a+.17)}else if(k===2){edge([pt(.18,a-.18),pt(.62,a),pt(.18,a+.18)]);arc(.85-.4*t,a-.28,a+.28)}else{edge([pt(.22,a),pt(.85,a),pt(.85,a+TAU/n),pt(.22,a+TAU/n)]);arc(.62,a-.23,a+.23)}}
 else if(ch===21){if(k===0){arc(.84,a-.42,a+.42);edge([pt(.5,a-.2),pt(z,a-.19),pt(z,a+.19),pt(.5,a+.2)])}else if(k===1){edge([pt(.22,a-.2),pt(.68,a-.2),pt(z,a),pt(.68,a+.2),pt(.22,a+.2)])}else if(k===2)edge([pt(.24,a-.26),pt(z,a),pt(.24,a+.26)]);else{arc(.86,a-.34,a+.34);edge([pt(.18,a),pt(.5,a-.18),pt(z,a+.12)])}}
 else if(ch===22){if(k===0)edge([pt(.10,a),pt(.38,a+.21),pt(.49,a-.16),pt(z,a)]);else if(k===1){edge([pt(.31,a-.24),pt(.72,a-.24),pt(.84,a),pt(.72,a+.24),pt(.31,a+.24)])}else if(k===2){edge([pt(.17,a),pt(.47,a-.16),pt(z,a+.12)]);arc(.75,a-.2,a+.2)}else{arc(.86,a-.30,a+.30);edge([pt(.08,a),pt(.39,a+.26),pt(.52,a-.21),pt(z,a)])}}
 else {if(k===0){edge([pt(.23,a-.24),pt(.58,a),pt(z,a+.24)]);arc(.75,a-.20,a+.20)}else if(k===1){arc(.82-.4*t,a-.24,a+.24);edge([pt(.63,a),pt(.25,a)])}else if(k===2){edge([pt(.18,a-.25),pt(.52,a),pt(z,a+.25)]);edge([pt(.18,a+.25),pt(.52,a),pt(z,a-.25)])}else{arc(.86,a-.36,a+.36);edge([pt(.23,a),pt(.6,a+.23),pt(.83,a)])}}
 }
 g.restore();
}
function originPhase7Finish(g,c,R,u,col,kind,angle){
 if(c.char<24||c.char>=28||R<5||u>=1)return;
 const ch=c.char,k=c.k,r=Math.min(R,kind==='contact'?48:kind==='cue'?55:160),t=clamp(u,0,1),n=renderQuality==='low'?2:k===3?5:3,hot=fxTheme(ch)[1],w=Math.max(.8,Math.min(2.6,r*.025)),z=.35+.48*t;
 const pt=(v,a)=>[r*v*Math.cos(a),r*v*Math.sin(a)],edge=p=>{vfxLine(g,p,col,w*1.8);vfxLine(g,p,hot,w*.65)},arc=(v,a,b)=>arcContact(g,r*v,a,b,col,w);
 g.save();g.rotate(angle||0);g.globalAlpha*=kind==='field'?.48:Math.sin(Math.PI*clamp(t+.14,0,1))*(1-t);
 for(let j=0;j<n;j++){const a=j*TAU/n;
 if(ch===24){if(k===0){edge([pt(.18,a-.22),pt(z,a),pt(.18,a+.22)]);arc(.81,a-.13,a+.13)}else if(k===1){edge([pt(.38,a-.3),pt(.78,a-.3),pt(.9,a),pt(.78,a+.3),pt(.38,a+.3)]);arc(.62,a-.2,a+.2)}else if(k===2){for(const h of [.35,.63])edge([pt(h,a-.22),pt(h+.16,a),pt(h,a+.22)])}else{edge([pt(.3,a),pt(.85,a),pt(.85,a+TAU/n),pt(.3,a+TAU/n)]);arc(.64,a-.25,a+.25)}}
 else if(ch===25){if(k===0){edge([pt(.12,a),pt(z,a)]);edge([pt(.56,a-.13),pt(.82,a),pt(.56,a+.13)])}else if(k===1){edge([pt(.83,a-.2),pt(.43,a),pt(.83,a+.2)]);arc(.9-.3*t,a-.2,a+.2)}else if(k===2){edge([pt(.14,a-.3),pt(z,a+.3)]);edge([pt(.14,a+.3),pt(z,a-.3)])}else{edge([pt(.2,a),pt(.86,a+TAU/n)]);edge([pt(.86,a),pt(.2,a+TAU/n)]);arc(.92,a-.18,a+.18)}}
 else if(ch===26){if(k===0){edge([pt(.18,a),pt(.46,a-.12),pt(z,a),pt(.46,a+.12),pt(.18,a)]);arc(.83,a-.2,a+.2)}else if(k===1){arc(.84,a-.36,a+.36);edge([pt(.54,a-.22),pt(.75,a),pt(.54,a+.22)])}else if(k===2){arc(.88-.4*t,a-.34,a+.34);edge([pt(.83,a-.26),pt(.39,a),pt(.83,a+.26)])}else{arc(.88,a-.3,a+.3);edge([pt(.1,a),pt(.4,a+.24),pt(.53,a-.2),pt(z,a)])}}
 else{if(k===0){edge([pt(.2,a-.25),pt(.53,a),pt(z,a+.25)]);arc(.82,a-.18,a+.18)}else if(k===1){edge([pt(.34,a-.25),pt(.8,a-.25),pt(.8,a+.25),pt(.34,a+.25),pt(.34,a-.25)]);arc(.93,a-.15,a+.15)}else if(k===2){arc(.52,a-.34,a+.34);arc(.82,a-.34,a+.34);edge([pt(.52,a),pt(.82,a)])}else{edge([pt(.35,a),pt(.85,a),pt(.85,a+TAU/n),pt(.35,a+TAU/n)]);arc(.62,a-.3,a+.3);arc(.93,a-.18,a+.18)}}
 }
 g.restore();
}
function originPhase8Finish(g,c,R,u,col,kind,angle){
 if(c.char<28||c.char>=32||R<5||u>=1)return;
 const ch=c.char,k=c.k,r=Math.min(R,kind==='contact'?48:kind==='cue'?55:160),t=clamp(u,0,1),n=renderQuality==='low'?2:k===3?6:3,hot=fxTheme(ch)[1],w=Math.max(.8,Math.min(2.6,r*.025)),z=.35+.48*t;
 const pt=(v,a)=>[r*v*Math.cos(a),r*v*Math.sin(a)],edge=p=>{vfxLine(g,p,col,w*1.8);vfxLine(g,p,hot,w*.65)},arc=(v,a,b)=>arcContact(g,r*v,a,b,col,w);
 g.save();g.rotate(angle||0);g.globalAlpha*=kind==='field'?.48:Math.sin(Math.PI*clamp(t+.14,0,1))*(1-t);
 for(let j=0;j<n;j++){const a=j*TAU/n;
 if(ch===28){if(k===0){edge([pt(.1,a),pt(z,a)]);edge([pt(.5,a-.17),pt(.74,a),pt(.5,a+.17)])}else if(k===1){edge([pt(.45,a-.3),pt(.83,a-.3),pt(.91,a),pt(.83,a+.3),pt(.45,a+.3)]);arc(.65,a-.2,a+.2)}else if(k===2){edge([pt(.18,a),pt(.52,a-.2),pt(z,a),pt(.52,a+.2),pt(.18,a)]);edge([pt(.52,a),pt(.84,a+.23)])}else{edge([pt(.15,a),pt(.86,a)]);for(const h of [.48,.74])edge([pt(h-.13,a-.22),pt(h,a),pt(h-.13,a+.22)])}}
 else if(ch===29){if(k===0){arc(z,a-.37,a+.37);arc(.86,a-.2,a+.2)}else if(k===1){edge([pt(.35,a-.3),pt(.8,a-.3),pt(.8,a+.3),pt(.35,a+.3),pt(.35,a-.3)])}else if(k===2){edge([pt(.2,a-.26),pt(z,a),pt(.2,a+.26)]);arc(.81,a-.2,a+.2)}else{arc(.9-.45*t,a-.4,a+.4);edge([pt(.84,a-.22),pt(.37,a),pt(.84,a+.22)])}}
 else if(ch===30){if(k===0){edge([pt(.16,a-.3),pt(.51,a-.1),pt(z,a+.24)])}else if(k===1){arc(.64,a-.45,a+.12);edge([pt(.3,a-.24),pt(.7,a+.13)])}else if(k===2){edge([pt(.15,a-.25),pt(z,a+.2)]);edge([pt(.26,a-.42),pt(z,a-.05)])}else{arc(.87,a-.42,a+.3);arc(.57,a-.24,a+.44);edge([pt(.18,a-.24),pt(z,a+.24)])}}
 else{if(k===0){edge([pt(.2,a),pt(.52,a-.22),pt(z,a),pt(.52,a+.22),pt(.2,a)])}else if(k===1){arc(.57,a-.32,a+.32);edge([pt(.4,a),pt(.8,a),pt(.6,a-.24),pt(.6,a+.24)])}else if(k===2){edge([pt(.36,a),pt(.72,a-.25),pt(.91,a),pt(.72,a+.25),pt(.36,a)]);arc(.86,a-.17,a+.17)}else{arc(.58,a-.36,a+.36);edge([pt(.35,a),pt(.73,a-.23),pt(.9,a),pt(.73,a+.23),pt(.35,a)])}}
 }g.restore();
}
function waveNineFinish(g,c,R,u,col,kind,angle){
 if(c.char<32||c.char>35||R<5||u>=1)return;const ch=c.char,k=c.k,v=c.variant??-1,low=renderQuality==='low',r=Math.min(R,kind==='contact'?44:kind==='cue'?60:155),n=low?3:k===3?7:4,t=clamp(u,0,1),w=Math.max(.9,Math.min(2.8,r*.025)),hot=fxTheme(ch)[1]||'#efffff',phase=(v+1)*.23,rev=v===5,heavy=v===4;
 const pt=(s,a)=>[Math.cos(a)*r*s,Math.sin(a)*r*s],edge=(ps)=>{vfxLine(g,ps,col,w*1.55);vfxLine(g,ps,hot,w*.55)},arc=(s,a,b)=>arcContact(g,r*s,a,b,col,w),shape=(a,s,h)=>[pt(s,a),pt(s+h,a-.15),pt(s+h,a+.15),pt(s,a)];
 g.save();g.rotate(angle||0);g.globalAlpha*=kind==='field'?.57:Math.sin(Math.PI*clamp(t+.13,0,1))*(1-t);
 for(let j=0;j<n;j++){const a=j*TAU/n+phase,z=.30+.53*t;
  if(ch===32){if(k===0){edge([pt(.12,a),pt(z,a),pt(z+.09,a+.09)]);if(v===0||v===4)edge(shape(a,.49,.25))}else if(k===1){arc(.44+.36*t,a-.29,a+.29);edge([pt(.52,a-.16),pt(.80,a),pt(.52,a+.16)])}else if(k===2){edge([pt(.25,a-.16),pt(.68,a-.16),pt(.82,a),pt(.68,a+.16)]);if(v===2||heavy)arc(.88,a-.14,a+.14)}else{edge([pt(.18,a),pt(.88,a)]);edge([pt(.62,a-.22),pt(.84,a),pt(.62,a+.22)])}}
  else if(ch===33){const outward=k===1&&(v===0||rev),s=outward?z:.90-.55*t;if(k===0||k===3){arc(z,a-.34,a+.34);edge([pt(.25,a),pt(.55,a+.16),pt(.83,a)])}else if(k===1){edge([pt(s,a-.22),pt(s+(outward?.13:-.13),a),pt(s,a+.22)]);arc(.86,a-.22,a+.22)}else{edge(shape(a,.4,.34));arc(.65,a-.25,a+.25)}}
  else if(ch===34){const d=.36+.43*t,xy=pt(d,a);g.save();g.translate(xy[0],xy[1]);g.rotate(a+Math.PI*.25+t*(rev?-1:1));const x=r*.075,y=r*.13;edge([[-x,-y],[x,-y],[x,y],[-x,y],[-x,-y]]);edge([[0,-y*.65],[x*.55,0],[0,y*.65],[-x*.55,0],[0,-y*.65]]);g.restore();if(k>=2)edge([pt(.18,a),pt(d,a)]);if(k===3)arc(.88,a-.18,a+.18)}
  else{if(k===0){edge([pt(.15,a),pt(.48,a-.12),pt(z,a)]);arc(z,a-.22,a+.22)}else if(k===1||k===2){edge([pt(.35,a),pt(.64,a-.17),pt(.82,a),pt(.64,a+.17),pt(.35,a)]);arc(.65,a-.21,a+.21)}else{arc(.55+.25*t,a-.27,a+.27);edge([pt(.35,a),pt(.72,a)]);edge([pt(.61,a-.12),pt(.61,a+.12)])}}
 }
 if(heavy&&!low){arc(.91,0,TAU);arc(.97,0,TAU)}if(rev){arc(.45,0,TAU)}g.restore()
}

function wave10Finish(g,c,R,u,col,kind,angle){
 if(R<5||u>=1)return;const ch=c.char,k=c.k,v=c.variant??-1,r=Math.min(R,kind==='contact'?45:kind==='cue'?65:160),hot=fxTheme(ch)[1],n=renderQuality==='low'?2:k===3?6:4,w=Math.max(.9,Math.min(3,r*.029)),t=clamp(u,0,1),z=.22+.65*t,pt=(s,a)=>[r*s*Math.cos(a),r*s*Math.sin(a)],edge=pts=>{vfxLine(g,pts,col,w*2);vfxLine(g,pts,hot,w*.62)},arc=(s,a,b)=>{g.beginPath();g.arc(0,0,Math.max(.1,r*s),a,b);g.strokeStyle=col;g.lineWidth=w;g.stroke()};
 g.save();g.rotate(angle||0);g.globalAlpha*=kind==='field'?.36:Math.sin(Math.PI*clamp(t+.12,0,1))*(1-t);
 for(let j=0;j<n;j++){const a=j*TAU/n+(v+1)*.12;
 if(ch===36){if(k===1||c.family==='guard'){edge([pt(.66,a-.27),pt(.86,a-.22),pt(.86,a+.22),pt(.66,a+.27)]);arc(.55,a-.28,a+.28)}else if(k===0){edge([pt(.16,a-.1),pt(z,a),pt(z-.16,a+.22)])}else{edge([pt(.22,a),pt(z*.68,a+.13),pt(z,a-.12),pt(.90,a+.04)]);if(k===3)arc(z,a-.38,a+.38)}}
 if(ch===37){if(c.family==='heal'||k===1){const p=pt(.78-.43*t,a),d=r*.07;edge([[p[0]-d,p[1]],[p[0]+d,p[1]]]);edge([[p[0],p[1]-d],[p[0],p[1]+d]]);arc(z,a-.20,a+.20)}else{edge([pt(.18,a),pt(z,a)]);if(k===2)edge([pt(z,a-.12),pt(z-.18,a),pt(z,a+.12)])}}
 if(ch===38){if(k===1||c.family==='guard'||c.family==='recall'){edge([pt(.46,a),pt(.70,a-.20),pt(.88,a),pt(.70,a+.20),pt(.46,a)]);arc(.56,a-.26,a+.26)}else if(k===2){edge([pt(.16,a-.12),pt(z*.6,a+.16),pt(z,a)])}else{edge([pt(.13,a),pt(z*.76,a-.09),pt(z,a)]);if(k===3)edge([pt(.28,a+.18),pt(z,a)])}}
 if(ch===39){if(c.family==='guard'||c.family==='recall'){edge([pt(.45,a-.18),pt(.74,a),pt(.45,a+.18)])}else if(k===1||k===3){edge([pt(.18,a+.18),pt(.50,a-.20),pt(z,a+.12)]);if(k===3)edge([pt(.18,a-.18),pt(.50,a+.20),pt(z,a-.12)])}else{edge([pt(.27,a-.32),pt(z,a),pt(.46,a+.26)]);arc(z,a-.36,a+.12)}}
 if(v===4)arc(.94,a-.12,a+.12);if(v===3)edge([pt(.30,a),pt(.40,a)]);if(v===6)arc(.70,a-.25,a+.25);
 }g.restore()
}
// A6 mutation-specific motifs and world-space infection links.
function originA11FX(g,clip,R,u,col,kind,angle){
 const key=clip.char+':'+clip.k+':'+clip.variant;if(!['4:3:1','5:3:1','6:3:0','7:3:0'].includes(key)||u>=1)return;
 const r=Math.min(R,120),w=Math.max(1,r*.035),hot='#fff1d5',L=(pts,c=col)=>angularLine(g,pts,c,w);
 g.save();g.globalAlpha*=Math.sin(Math.PI*clamp(u+.08,0,1));g.rotate(angle||0);
 if(key==='4:3:1'){for(const d of [-1,1])for(const s of [-1,1])L([[d*r*.8,s*r*.45],[d*r*.8,s*r*.8],[d*r*.45,s*r*.8]],hot);L([[-r*.24,0],[r*.24,0]]);L([[0,-r*.24],[0,r*.24]])}
 if(key==='5:3:1'){for(const d of [-1,1])L([[d*r*.15,-r*.56],[d*r*.70,-r*.42],[d*r*.70,r*.42],[d*r*.15,r*.56]],hot)}
 if(key==='6:3:0'){for(const f of [.38,.75]){g.beginPath();g.arc(0,0,r*f,0,TAU);g.strokeStyle=f===.38?hot:col;g.lineWidth=w*(f===.38?2:1);g.stroke()}}
 if(key==='7:3:0'){for(const d of [-1,1]){g.beginPath();g.arc(d*r*.32,0,r*.43,d<0?.6:Math.PI+.6,d<0?TAU-.6:Math.PI*3-.6);g.strokeStyle=d<0?col:hot;g.lineWidth=w;g.stroke()}}
 g.restore();
}
function originA6MutationFX(g,clip,R,u,col,kind,angle){
 const key=clip.char+':'+clip.k+':'+clip.variant;if(!['0:0:3','1:3:1','2:3:4','3:3:0'].includes(key)||u>=1)return;
 const e=Math.max(0,Math.sin(Math.PI*clamp(u+.08,0,1))),hot='#fff3d8',w=Math.max(1,R*.035);
 const line=(pts,c=col,k=w)=>angularLine(g,pts,c,k);
 const ring=(x,y,r,a=0,b=TAU,c=col)=>{g.beginPath();g.arc(x,y,r,a,b);g.strokeStyle=c;g.lineWidth=w;g.stroke()};
 g.save();g.globalAlpha*=e*.85;
 if(key==='0:0:3'){g.rotate(angle);for(let i=0;i<3;i++){const x=R*(-.6+i*.45);line([[x-R*.17,-R*.32],[x+R*.2,0],[x-R*.17,R*.32]],i===2?hot:col,w*1.5)}line([[0,-R*.48],[R*.68,0],[0,R*.48]],hot,w)}
 if(key==='1:3:1'){ring(0,0,R*.78);for(let i=0;i<8;i++){let a=i*TAU/8;line([[Math.cos(a)*R*.65,Math.sin(a)*R*.65],[Math.cos(a)*R*.8,Math.sin(a)*R*.8]])}line([[-R*.3,-R*.12],[-R*.3,R*.3],[R*.3,R*.3],[R*.3,-R*.12],[-R*.3,-R*.12]],hot);ring(0,-R*.12,R*.2,Math.PI,TAU,hot)}
 if(key==='2:3:4'){for(const d of [-1,1]){let x=d*R*.42;ring(x,0,R*.28);line([[x-R*.12,0],[x+R*.12,0]],hot,w*1.5);line([[x,-R*.12],[x,R*.12]],hot,w*1.5)}line([[-R*.13,0],[0,-R*.17],[R*.13,0]],col)}
 if(key==='3:3:0'){for(let i=0;i<3;i++){const a=angle+i*TAU/3,x=Math.cos(a)*R*.44,y=Math.sin(a)*R*.44;ring(x,y,R*.15);line([[0,0],[x,y]],col)}ring(0,0,R*.18,0,TAU,hot)}
 g.restore();
}
function originA6ChainSegment(g,x1,y1,x2,y2,u,col,quality){
 if(u>=1)return;const dx=x2-x1,dy=y2-y1,L=Math.hypot(dx,dy);if(L<.01)return;const nx=-dy/L,ny=dx/L,amp=Math.min(7,L*.12),n=quality==='low'?3:6,pts=[];
 for(let j=0;j<=n;j++){const t=j/n,k=j===0||j===n?0:Math.sin(j*2.4+u*5)*amp;pts.push([x1+dx*t+nx*k,y1+dy*t+ny*k])}
 g.save();g.globalAlpha*=Math.max(0,1-u);if(quality!=='low')angularLine(g,pts,col,5);angularLine(g,pts,col,1.6);for(let j=1;j<n;j++){const [x,y]=pts[j];g.beginPath();g.arc(x,y,1.8,0,TAU);g.fillStyle=col;g.fill()}g.restore();
}
function drawA6Chain(f,t){
 const from={x:f.ox,y:f.oy};if(!teamGroundSight(me,from)||!teamGroundSight(me,f))return;
 const a=screen(from.x,from.y),b=screen(f.x,f.y);originA6ChainSegment(ctx,a.x,a.y,b.x,b.y,1-t,(f.owner===me||sameTeam(me,f.owner))?'#9ddc91':'#e29b76',renderQuality);
}
function signatureEffect(g,clip,R,v,col,kind='impact',angle=0){
 const N=renderQuality==='low'?Math.max(2,Math.ceil(clip.count*.60)):clip.count,hot='#fff8e8',u=clamp(v,0,1),fade=1-u,thin=Math.max(1,Math.min(3,R*.032)),w=Math.max(1.8,Math.min(5,R*.058));
 const polar=(rad,a)=>[Math.cos(a)*rad,Math.sin(a)*rad],line=(pts,c=col,l=thin)=>angularLine(g,pts,c,l),env=fxEnvelope(u,kind,clip.k===3||clip.variant===4);
 const ray=(a,r0,r1,c=col,l=w)=>line([polar(R*r0,a),polar(R*r1,a)],c,l);
 const arc=(r,a,b,c=col,l=thin)=>{g.beginPath();g.arc(0,0,Math.max(.1,R*r),a,b);g.strokeStyle=c;g.lineWidth=l;g.lineCap='round';g.stroke()};
 const poly=(pts,c=col,alpha=.14)=>{g.save();g.globalAlpha*=alpha;g.fillStyle=c;g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath();g.fill();g.restore();line([...pts,pts[0]],c,thin)};
 const diamond=(x,y,sz,a=0)=>{g.save();g.translate(x,y);g.rotate(a);poly([[0,-sz],[sz*.6,0],[0,sz],[-sz*.6,0]],col,.30);line([[0,-sz],[0,sz]],hot,thin*.55);g.restore()};
 const radial=(fn)=>{for(let j=0;j<N;j++)fn(j,j*TAU/N+angle)};
 const bolt=(a,r0=.16,r1=.94)=>{let pts=[polar(R*r0,a),polar(R*(r0+r1)*.5,a+.18),polar(R*(r0+r1)*.66,a-.13),polar(R*r1,a)];line(pts,col,w*1.5);line(pts,hot,thin*.65)};
 const sweep=(a,span=.95)=>{g.save();g.rotate(a);let f=.68+.28*Math.min(1,u*4),h=.25+.17*span;poly([[R*.10,-R*.05],[R*.50*f,-R*h],[R*f,0],[R*.51*f,-R*h*.40],[R*.10,R*.09]],col,.48*fade+.10);line([[R*.18,-R*.06],[R*.50*f,-R*h*.72],[R*f,0]],hot,thin);g.restore()};
 if(kind==='impact'&&renderQuality!=='low'&&u<.82)combatTexture(g,clip.char,R,u,col,kind,angle,clip.k===3||clip.variant===4);
 if(clip.char<4&&clip.variant==null)originPhase1Finish(g,clip,R,u,col,kind,angle);else if(clip.char<8&&clip.variant==null)originPhase2Finish(g,clip,R,u,col,kind,angle);else if(clip.char<12&&clip.variant==null)originPhase3Finish(g,clip,R,u,col,kind,angle);else if(clip.char<16&&clip.variant==null)originPhase4Finish(g,clip,R,u,col,kind,angle);else if(clip.char<20&&clip.variant==null)originPhase5Finish(g,clip,R,u,col,kind,angle);else if(clip.char<24&&clip.variant==null)originPhase6Finish(g,clip,R,u,col,kind,angle);else if(clip.char<28&&clip.variant==null)originPhase7Finish(g,clip,R,u,col,kind,angle);else if(clip.char<36&&clip.variant==null)originPhase8Finish(g,clip,R,u,col,kind,angle);else{premiumSkillFinish(g,clip,R,u,col,kind,angle);if(clip.originMotion)originMutationFinish(g,clip,R,u,col,kind,angle)}
 if(clip.char>=32&&clip.char<36)waveNineFinish(g,clip,R,u,col,kind,angle);if(clip.char>=36)wave10Finish(g,clip,R,u,col,kind,angle);
 originA6MutationFX(g,clip,R,u,col,kind,angle);
 originA11FX(g,clip,R,u,col,kind,angle);
 signatureAccent(g,clip,R,u,col,kind,angle);
 drawSkillBeat(g,clip,R,u,col,kind,angle);
 g.save();g.globalAlpha*=env.form;
 switch(clip.motif){
 case 'threadShear':g.save();g.rotate(angle);for(const z of [-1,1])line([[-R*.85,z*R*.24],[0,0],[R*.85,-z*R*.24]],hot,w);g.restore();arc(.76,angle-.8,angle+.8,col,w);break;
 case 'resonantReply':for(const z of [-1,1]){g.save();g.translate(z*R*.38,0);arc(.28+u*.18,0,TAU,hot,w);g.restore()}line([[-R*.4,0],[0,-R*.3],[R*.4,0]],col,thin);break;
 case 'emergencyMagazine':g.save();g.rotate(angle);for(let j=0;j<6;j++){const x=R*(j-2.5)*.23;poly([[x-R*.07,-R*.35],[x+R*.07,-R*.35],[x+R*.07,R*.28],[x-R*.07,R*.28]],col,.35);line([[x,-R*.35],[x,-R*.15]],hot,w)}g.restore();break;
 case 'puppetEncore':for(const z of [-1,1]){diamond(z*R*.44,R*.2,R*.13,0);line([[0,-R*.65],[z*R*.44,R*.2]],hot,thin);arc(.18+u*.16,0,TAU,col,thin)}break;
 case 'steelEscort':radial((j,a)=>{g.save();g.rotate(a);poly([[R*.30,-R*.17],[R*.64,-R*.25],[R*.81,0],[R*.64,R*.25],[R*.30,R*.17]],col,.35);line([[R*.64,-R*.25],[R*.81,0],[R*.64,R*.25]],hot,w);g.restore()});break;
 case 'faultLock':g.save();g.rotate(angle);line([[-R*.88,R*.15],[-R*.28,-R*.16],[0,R*.22],[R*.32,-R*.2],[R*.88,R*.10]],hot,w);g.restore();arc(.5+u*.35,0,TAU,col,thin);break;
 case 'retainedPrism':for(const z of [-1,1]){diamond(z*R*.48,0,R*.18,0);line([[z*R*.48,0],[0,-R*.5],[0,R*.5]],hot,thin)}arc(.7,angle,angle+Math.PI,col,w);break;
 case 'reliefOrder':radial((j,a)=>{const [x,y]=polar(R*.55,a);g.save();g.translate(x,y);line([[-R*.1,0],[R*.1,0]],hot,w);line([[0,-R*.1],[0,R*.1]],hot,w);g.restore()});arc(.75,0,TAU,col,thin);break;
 case 'doublePole':for(const z of [-1,1]){g.save();g.translate(z*R*.32,0);for(let j=0;j<3;j++)bolt(j*TAU/3+angle,.1,.48);g.restore()}break;
 case 'trapReturn':radial((j,a)=>{ray(a,.85-.55*u,.96-.55*u,hot,w);diamond(...polar(R*(.80-.55*u),a),R*.08,a)});break;
 case 'bloodRupture':radial((j,a)=>{diamond(...polar(R*(.25+.65*u),a),R*.12,a);ray(a,.12,.70,col,thin)});arc(.42+.45*u,0,TAU,hot,w);break;
 case 'twinMirror':for(const z of [-1,1]){g.save();g.translate(z*R*.36,0);poly([[0,-R*.62],[R*.26,0],[0,R*.62],[-R*.26,0]],col,.32);line([[0,-R*.56],[0,R*.56]],hot,w);g.restore()}break;
 case 'executeSight':g.save();g.rotate(angle);line([[-R*.9,0],[R*.9,0]],hot,w);for(const z of [-1,1])line([[R*.44,z*R*.4],[R*.15,z*R*.4],[R*.15,z*R*.12]],col,w);g.restore();break;
 case 'railBridge':g.save();g.rotate(angle);for(const z of [-1,1])line([[-R*.85,z*R*.16],[0,z*R*.07],[R*.85,z*R*.16]],col,w);diamond(-R*.7,0,R*.14,0);diamond(R*.7,0,R*.14,0);g.restore();break;
 case 'fistFracture':radial((j,a)=>bolt(a,.10,.82));arc(.34+.3*u,0,TAU,hot,w);arc(.54+.4*u,0,TAU,col,thin);break;
 case 'twinOrbit':for(const z of [-1,1]){let x=z*R*.4*Math.cos(u*2),y=z*R*.4*Math.sin(u*2);vfxEllipse(g,x,y,R*.29,R*.20,col,w);diamond(x,y,R*.11,0)}break;
 case 'shotRupture':g.save();g.rotate(angle);for(let j=-2;j<=2;j++)ray(j*.19,.15,.85,hot,w);g.restore();radial((j,a)=>diamond(...polar(R*(.3+.5*u),a),R*.06,a));break;
 case 'duelSplit':for(const z of [-1,1]){g.save();g.rotate(angle+z*.48);poly([[-R*.78,-R*.10],[R*.18,-R*.22],[R*.88,R*.12],[0,R*.06]],col,.32);line([[-R*.78,-R*.10],[R*.18,-R*.22],[R*.88,R*.12]],hot,w);g.restore()}break;
 case 'timeBond':for(const z of [.42,.76]){arc(z,angle-u*2,angle+TAU*.8-u*2,col,w);for(let j=0;j<8;j++)ray(j*TAU/8,z*.88,z,hot,thin)}break;
 case 'lightBond':for(const z of [-1,1]){diamond(z*R*.4,0,R*.2,0);line([[z*R*.4,0],[0,-R*.55],[0,R*.55]],hot,thin)}break;
 case 'hostSpore':radial((j,a)=>{const x=polar(R*(.22+.66*u),a);line([[0,0],x],col,thin);vfxGlow(g,x[0],x[1],R*.13,col);vfxEllipse(g,x[0],x[1],R*.085,R*.055,hot,thin)});break;
 case 'multiLock':radial((j,a)=>{const x=polar(R*.65,a);g.save();g.translate(...x);g.rotate(a);line([[-R*.12,-R*.12],[0,-R*.12],[0,R*.12],[R*.12,R*.12]],hot,w);g.restore();ray(a,.16,.53,col,thin)});break;
 case 'repairPlate':radial((j,a)=>{g.save();g.rotate(a);poly([[R*.43,-R*.18],[R*.75,-R*.20],[R*.85,0],[R*.75,R*.20],[R*.43,R*.18]],col,.3);line([[R*.56,-R*.1],[R*.56,R*.1]],hot,w);g.restore()});break;
 case 'steamGate':radial((j,a)=>{arc(.30+.6*u,a-.21,a+.21,hot,w);ray(a,.18,.78,col,thin)});vfxGlow(g,0,0,R*.3*fade,col);break;
 case 'shadowCross':g.save();g.rotate(angle);for(const z of [-1,1]){poly([[-R*.85,z*R*.34],[R*.78,-z*R*.27],[R*.2,0]],col,.25);line([[-R*.85,z*R*.34],[R*.78,-z*R*.27]],hot,w)}g.restore();break;
 case 'cross':if(clip.id==='cairn_dash'){g.save();g.rotate(angle);poly([[-R*.75,-R*.29],[R*.87,0],[-R*.75,R*.29],[-R*.35,0]],col,.45);line([[-R*.71,0],[R*.86,0]],hot,w);for(const d of [-1,1])line([[-R*.84,d*R*.35],[-R*.14,d*R*.16]],col,thin);g.restore()}else{sweep(angle-.65);sweep(angle+1.02)}break;
 case 'plates':radial((j,a)=>{let p=polar(R*.65,a);g.save();g.translate(...p);g.rotate(a);poly([[-R*.11,-R*.21],[R*.12,-R*.18],[R*.17,R*.18],[-R*.11,R*.21]],col,.25);g.restore()});break;
 case 'slashes':if(clip.id==='cairn_dance'){for(let j=0;j<3;j++){let age=u*1.55-j*.23;if(age<0||age>1)continue;g.save();g.globalAlpha*=Math.sin(Math.PI*clamp(age,.06,.94));let a=angle+j*TAU/3+.22;g.rotate(a);poly([[-R*.75,-R*.31],[R*.14,-R*.48],[R*.82,R*.36],[-R*.10,-R*.12]],col,.42);line([[-R*.75,-R*.31],[R*.14,-R*.48],[R*.82,R*.36]],hot,w);g.restore()}}else for(let j=0;j<N;j++)sweep(angle+(j-1)*.78+u*.25,.75);break;
 case 'cracks':radial((j,a)=>bolt(a,.08,.70+.26*u));vfxGlow(g,0,0,R*.30*fade,col);break;
 case 'rewind':radial((j,a)=>{arc(.35+j*.13,a-u*2,a+.70-u*2,col,w);ray(a,.20,.47,hot,thin)});break;
 case 'clock':radial((j,a)=>ray(a,.72,.90,j%2?col:hot));arc(.64+u*.15,-Math.PI/2,-Math.PI/2+TAU*(kind==='field'?Math.max(.05,u):fade),hot,w);break;
 case 'echo':for(let j=0;j<N;j++){let x=(j-1)*R*.27;g.save();g.globalAlpha*=.35+.18*j;vfxEllipse(g,x,0,R*.30,R*.42,col,thin);g.restore()}break;
 case 'grid':for(let j=-2;j<=2;j++){let x=j*R*.27,y=Math.sqrt(Math.max(0,R*R-x*x))*.85;line([[x,-y],[x,y]],col,thin);line([[-y,x],[y,x]],col,thin)}arc(.88,angle,angle+Math.PI*1.6,hot,w);break;
 case 'rays':radial((j,a)=>{ray(a,.12,.55+.35*u,j%2?col:hot);diamond(...polar(R*.69,a),R*.065,a)});vfxGlow(g,0,0,R*.24*fade,col);break;
 case 'rise':radial((j,a)=>{let [x,y]=polar(R*(.72-.36*u),a);line([[x,y+R*.15],[x,y-R*.18]],col,w);diamond(x,y-R*.18,R*.055,a)});break;
 case 'mark':radial((j,a)=>{let [x,y]=polar(R*.72,a);g.save();g.translate(x,y);g.rotate(a);line([[-R*.14,-R*.11],[0,0],[-R*.14,R*.11]],hot,w);g.restore()});break;
 case 'pillar':radial((j,a)=>ray(a,.30,.94,hot,thin));vfxGlow(g,0,0,R*.34*fade,col);line([[0,R*.46],[0,-R*.92]],hot,w*2);break;
 case 'spores':radial((j,a)=>{let [x,y]=polar(R*(.28+.58*u),a);vfxEllipse(g,x,y,R*.08,R*.055,col,w);vfxGlow(g,x,y,R*.09*fade,col)});break;
 case 'membrane':radial((j,a)=>{arc(.72+.1*u,a,a+.75,col,w);diamond(...polar(R*.7,a+.38),R*.06,a)});break;
 case 'pools':radial((j,a)=>{let [x,y]=polar(R*.55,a);vfxEllipse(g,x,y,R*.22*(.8+.2*Math.sin(u*TAU+j)),R*.15,col,thin)});break;
 case 'cloud':radial((j,a)=>{let [x,y]=polar(R*(.22+.53*u),a);vfxGlow(g,x,y,R*.17*fade,col);arc(.60+.25*u,a,a+.5,col,w)});break;
 case 'reticle':radial((j,a)=>{ray(a,.61,.90,hot,w);ray(a,.30,.43,col,thin)});vfxGlow(g,0,0,R*.16*fade,col);break;
 case 'scan':for(let j=0;j<N;j++)arc(.35+j*.22,angle-u*TAU,angle-u*TAU+1.25,col,thin);break;
 case 'target':radial((j,a)=>{ray(a,.93,.60+u*.18,hot,w);diamond(...polar(R*.48,a),R*.045,a)});break;
 case 'lattice':radial((j,a)=>{line([polar(R*.86,a),polar(R*.86,a+TAU/N),[0,0]],col,thin)});vfxGlow(g,0,0,R*.22*fade,col);break;
 case 'shock':radial((j,a)=>ray(a,.40+.20*u,.86+.10*u,col,w));arc(.35+.61*u,0,TAU,hot,w);break;
 case 'assemble':radial((j,a)=>{let [x,y]=polar(R*(.80-.42*u),a);g.save();g.translate(x,y);g.rotate(a);poly([[-R*.12,-R*.09],[R*.12,-R*.09],[R*.12,R*.09],[-R*.12,R*.09]],col,.25);g.restore()});break;
 case 'debris':radial((j,a)=>diamond(...polar(R*(.35+.55*u),a),R*.08,a+u));break;
 case 'fortress':{let pts=Array.from({length:6},(_,i)=>polar(R*(.68+.15*u),i*TAU/6+angle));poly(pts,col,.18);radial((j,a)=>ray(a,.76,.95,hot,w));break}
 case 'ember':radial((j,a)=>diamond(...polar(R*(.25+.60*u),a),R*.08,a+.5));vfxGlow(g,0,0,R*.23*fade,col);break;
 case 'vent':radial((j,a)=>{ray(a,.42,.84,col,w);arc(.88,a-.12,a+.12,hot,thin)});break;
 case 'flames':radial((j,a)=>{let [x,y]=polar(R*.55,a);g.save();g.translate(x,y);g.rotate(a);poly([[-R*.13,R*.14],[0,-R*.26],[R*.10,.02],[R*.16,R*.13]],col,.35);g.restore()});break;
 case 'nova':vfxGlow(g,0,0,R*.48*fade,col);radial((j,a)=>{ray(a,.18,.95,hot,w);diamond(...polar(R*(.48+.4*u),a),R*.08,a)});arc(.37+.57*u,0,TAU,col,w);break;
 case 'crescent':sweep(angle+.5,.65);arc(.68,angle-.65,angle+.85,col,w);break;
 case 'veil':radial((j,a)=>{arc(.45+j*.09,a+u,a+u+.8,col,w)});break;
 case 'streak':for(let j=0;j<N;j++){let y=(j-(N-1)/2)*R*.15;g.save();g.rotate(angle);line([[-R*.82,y],[R*.28,y]],col,w);g.restore()}break;
 case 'eclipse':g.save();g.fillStyle='#171221';g.globalAlpha*=.45;g.beginPath();g.arc(0,0,R*.72,0,TAU);g.fill();g.restore();radial((j,a)=>arc(.82,a,a+.35,col,w));break;
 case 'fork':radial((j,a)=>bolt(a,.16,.92));break;
 case 'inflow':radial((j,a)=>bolt(a,.20,.85-.35*u));break;
 case 'chain':radial((j,a)=>bolt(a,.22,.80));break;
 case 'storm':radial((j,a)=>{bolt(a,.10,.97);ray(a,.82,.95,hot,thin)});vfxGlow(g,0,0,R*.30*fade,col);break;
 case 'thread':radial((j,a)=>{ray(a,.12,.88,col,thin);diamond(...polar(R*.76,a),R*.055,a)});break;
 case 'deploy':radial((j,a)=>{ray(a,.76,.40,hot,w);arc(.70,a-.14,a+.14,col,thin)});break;
 case 'detonate':radial((j,a)=>{ray(a,.20+.32*u,.90,col,w);arc(.55+.31*u,a,a+.23,hot,thin)});break;
 case 'net':radial((j,a)=>{line([polar(R*.72,a),polar(R*.72,a+TAU/N)],col,thin);ray(a,.32,.72,hot,thin)});break;
 case 'bloodcut':sweep(angle-.35,.8);radial((j,a)=>diamond(...polar(R*.78,a),R*.065,a));break;
 case 'crystal':radial((j,a)=>diamond(...polar(R*(.79-.44*u),a),R*.11,a));break;
 case 'drain':radial((j,a)=>{ray(a,.26,.85-.3*u,col,thin);diamond(...polar(R*(.70-.42*u),a),R*.08,a)});break;
 case 'moon':arc(.78,angle-.7,angle+Math.PI*1.65,col,w*1.5);radial((j,a)=>diamond(...polar(R*.68,a),R*.075,a));vfxGlow(g,0,0,R*.24*fade,col);break;
 case 'prism':radial((j,a)=>diamond(...polar(R*(.78-.40*u),a),R*.13,a));break;
 case 'facets':radial((j,a)=>{let pts=[polar(R*.62,a-.27),polar(R*.87,a),polar(R*.62,a+.27)];poly(pts,col,.22)});break;
 case 'reflect':radial((j,a)=>{diamond(...polar(R*.54,a),R*.15,a+u);ray(a,.65,.9,hot,thin)});break;
 case 'shatter':radial((j,a)=>{diamond(...polar(R*(.30+.56*u),a),R*.14,a+u);ray(a,.15,.55,hot,thin)});vfxGlow(g,0,0,R*.27*fade,col);break;
 case 'needle':ray(angle,.12,.92,hot,w);break;
 case 'focus':radial((j,a)=>ray(a,.52,.86,hot,thin));arc(.52,angle-.46,angle+.46,col,w);break;
 case 'escape':for(let j=0;j<N;j++){g.save();g.rotate(angle);let y=(j-1.5)*R*.16;line([[-R*.90,y],[-R*.18,y]],col,w);g.restore()}break;
 case 'wire':{g.save();g.rotate(angle);const length=R*(.48+.46*u);line([[-R*.4,0],[length,0]],col,w);for(let j=0;j<5;j++){const x=-R*.34+j*(length+R*.34)/5;vfxEllipse(g,x,0,R*.075,R*.035,j%2?hot:col,thin)}g.restore();break}
 case 'rings':for(let j=0;j<3;j++){const z=.28+j*.23+u*.10;arc(z,0,TAU,j%2?hot:col,w*(j===2?1:.65));}radial((j,a)=>ray(a,.65,.86,hot,thin));break;
 case 'rail':radial((j,a)=>ray(a,.20,.92,j%2?col:hot,w));vfxGlow(g,0,0,R*.33*fade,col);break;
 }
 g.restore();
}
// A8: faction shape and color are separate from the hero's own motif.
function originA8CueRelation(viewer,f){
 if(!viewer||!f.owner)return null;
 if(f.owner===viewer)return f.kind==='state'&&dist(f,f.owner)<.25?'self':'own';
 return sameTeam(viewer,f.owner)?'ally':'enemy';
}
function originA8CueBadge(g,relation,R,t){
 if(!relation||t<=0)return;
 const s=Math.max(5,Math.min(13,R*.27)),y=-Math.max(s*1.5,R*.55);
 const col=relation==='enemy'?'#ffac89':relation==='self'?'#fff2b9':'#a2e7df';
 g.save();g.globalAlpha*=Math.min(1,t*1.8);g.translate(0,y);g.beginPath();
 if(relation==='enemy'){g.moveTo(0,-s*.65);g.lineTo(s*.62,s*.45);g.lineTo(-s*.62,s*.45);g.closePath()}
 else if(relation==='self'){g.arc(0,0,s*.52,0,TAU)}
 else{g.moveTo(0,-s*.60);g.lineTo(s*.58,0);g.lineTo(0,s*.60);g.lineTo(-s*.58,0);g.closePath()}
 g.fillStyle='#14202d';g.fill();g.strokeStyle=col;g.lineWidth=1.6;g.stroke();g.restore();
}
function drawSkillCue(f,a,t){
 const clip=SKILL_BY_ID[f.skillVisual];if(!clip)return;
 if(f.kind==='state'&&f.owner!==me&&(!f.owner.alive||!sight(me,f.owner)))return;
 if(f.summonRef&&(!f.summonRef.alive||!summonVisible(me,f.summonRef)))return;
 ctx.save();ctx.translate(a.x,a.y);
 if(f.kind==='move'&&Number.isFinite(f.ox+f.oy)&&clip.family==='dash'){const dx=f.x-f.ox,dy=f.y-f.oy,d=Math.hypot(dx,dy),n=Math.min(4,Math.max(1,Math.ceil(d)));for(let j=0;j<n;j++){let k=(j+.5)/n,p={x:f.ox+dx*k,y:f.oy+dy*k};if(!groundSight(me,p))continue;const b=screen(p.x,p.y);ctx.save();ctx.translate(b.x-a.x,b.y-a.y);ctx.rotate(Math.atan2(dy,dx));ctx.globalAlpha*=.42*t;angularLine(ctx,[[-scale*.36,-scale*.16],[scale*.3,0],[-scale*.36,scale*.16]],f.c,1.5);ctx.restore()}}else signatureEffect(ctx,clip,Math.max(8,f.r*scale),1-t,f.c,'cue',f.angle||0);
 if(f.kind==='wall'){ctx.strokeStyle=f.c;ctx.lineWidth=2;ctx.strokeRect(-f.w*scale/2,-f.h*scale/2,f.w*scale,f.h*scale)}
 if(f.owner?.char<8&&['hit','state','move'].includes(f.kind))originA8CueBadge(ctx,originA8CueRelation(me,f),Math.max(8,f.r*scale),t);
 ctx.restore();
}
function drawSpell(f,a,t){
 const R=Math.max(2,f.r*scale),v=1-t,col=f.c,style=f.style;
 ctx.save();ctx.translate(a.x,a.y);ctx.globalAlpha*=Math.max(.05,t);
 // Exact ground radius remains visible independent of decorative motion.
 ctx.save();ctx.globalAlpha*=.55;vfxEllipse(ctx,0,0,R,R,(f.owner===me||sameTeam(me,f.owner))?'#a2e7df':'#ed9e88',1.3);ctx.restore();
 if(SKILL_BY_ID[f.skillVisual])signatureEffect(ctx,SKILL_BY_ID[f.skillVisual],R,v,col,'impact',f.angle||0);
 else if(f.selfCast){vfxWave(ctx,R,v,col,Math.max(2,characterRadius()*.12));vfxSparks(ctx,R,0,v,col,5);}
 else if(f.char===0||f.char===7||['slash','great','dagger'].includes(style)){vfxRibbon(ctx,f.angle||0,R*(.80+v*.18),0,Math.max(3,R*.16),col,v,f.k===3?1.55:1.15);}
 else if(f.char===8){for(let j=0;j<5;j++){let q=j*TAU/5+v*.2,x=Math.cos(q),y=Math.sin(q);let pts=[[x*R*.15,y*R*.15],[x*R*.45-y*R*.09,y*R*.45+x*R*.09],[x*R*.63+y*R*.11,y*R*.63-x*R*.11],[x*R*.95,y*R*.95]];vfxLine(ctx,pts,col,4);vfxLine(ctx,pts,'#f4ffff',1.2)}}
 else if(f.char===1||f.char===9||f.char===11){ctx.save();ctx.rotate(v*.45);let n=f.char===11?4:6;for(let j=0;j<n;j++){let q=j*TAU/n;ctx.save();ctx.rotate(q);vfxLine(ctx,[[R*.57,-R*.09],[R*.84,0],[R*.57,R*.09]],col,Math.max(2,R*.035));ctx.restore()}ctx.restore();vfxWave(ctx,R,v,col,3);}
 else{vfxWave(ctx,R,v,col,Math.max(2,Math.min(5,R*.055)));vfxSparks(ctx,R,0,v,col,f.k===3?9:6);vfxGlow(ctx,0,0,Math.min(26,R*.24)*t,col)}
 ctx.restore();
}
function drawSniperImpact(f,a,t){const r=characterRadius(),v=1-t;ctx.save();ctx.translate(a.x,a.y);if([12,13].includes(f.visualChar)){originContactAccent(ctx,f.visualChar,r*1.2,v,f.c,'shot',f.angle);ctx.restore();return}ctx.rotate(f.angle);vfxGlow(ctx,0,0,r*.65*t,f.c);for(let i=-2;i<=2;i++){const ang=i*.24,len=r*(.5+v*1.35),x=Math.cos(ang)*len,y=Math.sin(ang)*len;vfxLine(ctx,[[x*.48,y*.48],[x,y]],i===0?'#fff9e7':f.c,Math.max(1,2.8*t))}ctx.restore()}
// L5E END 1
// L5E BEGIN 2
function ballisticContactArt(g,id,R,u,col,hot,quality=renderQuality){
 const low=quality==='low',r=Math.min(52,R),z=clamp(u,0,1),fade=Math.pow(1-z,1.2),w=Math.max(.8,r*.045),L=(pts,c=col,l=w)=>angularLine(g,pts,c,l);
 g.save();g.globalAlpha*=fade;
 if(id===12){L([[-r*.45,0],[r*(.65+.24*z),0]],hot,w*1.7);for(const s of [-1,1])L([[r*.12,s*r*.12],[r*.63,s*r*.25]],col,w*.8)}
 else if(id===13){for(const s of [-1,1]){L([[-r*.42,s*r*.13],[r*.58,s*r*.13]],col,w*1.6);L([[r*.14,s*r*.13],[r*.73,s*r*.24]],hot,w*.7)}}
 else if(id===16){const n=low?3:5;for(let j=0;j<n;j++){const a=(j-(n-1)/2)*.25,len=r*(.48+.38*z);L([[len*.35*Math.cos(a),len*.35*Math.sin(a)],[len*Math.cos(a),len*Math.sin(a)]],j%2?col:hot,w*.9)}}
 else if(id===19){L([[-r*.20,0],[r*.48,0]],hot,w*1.3);L([[r*.10,-r*.12],[r*.28,0],[r*.10,r*.12]],col,w*.75)}
 else{const n=low?2:4;for(let j=0;j<n;j++){const a=(j-(n-1)/2)*.35,len=r*(.42+z*.44);L([[len*.42*Math.cos(a),len*.42*Math.sin(a)],[len*Math.cos(a),len*Math.sin(a)]],j%2?col:hot,w)}}
 g.restore()
}

// Short material-specific contact flash. Pure render path, no extra FX entities.
function materialContactFlash(g,clip,R,u,col,angle,quality=renderQuality){
 if(!clip||u<0||u>.52||!Number.isFinite(R+u+angle))return;
 const [theme,hot]=fxTheme(clip.char),r=Math.min(42,R),a=1-u/.52,reach=r*(.38+.52*u),w=Math.max(.8,Math.min(2.4,r*.06));
 const L=(p,c=hot,ww=w)=>angularLine(g,p,c,ww),P=(p)=>{g.beginPath();p.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath();g.fillStyle=col;g.fill()};
 g.save();g.rotate(angle);g.globalAlpha*=a*.78;
 if(theme==='cut'||theme==='shadow'){for(const side of [-1,1])L([[-reach*.75,side*reach*.45],[reach*.40,side*reach*.12],[reach,side*reach*.34]],hot,w)}
 else if(theme==='steel'){P([[-reach*.40,-reach*.44],[reach*.36,-reach*.44],[reach*.7,0],[reach*.36,reach*.44],[-reach*.4,reach*.44]]);L([[-reach*.4,-reach*.44],[reach*.36,-reach*.44],[reach*.7,0]],hot,w)}
 else if(theme==='heat'||theme==='electric'){L([[-reach*.8,reach*.18],[-reach*.25,-reach*.42],[reach*.08,reach*.12],[reach*.8,-reach*.27]],hot,w*1.4)}
 else if(theme==='ballistic'){L([[-reach*.25,0],[reach*.85,0]],hot,w*1.5);for(const side of [-1,1])L([[reach*.16,0],[reach*.57,side*reach*.28]],col,w)}
 else if(theme==='wire'||theme==='time'||theme==='optic'){for(const side of [-1,1])L([[-reach*.4,side*reach*.5],[0,side*reach*.24],[reach*.5,side*reach*.5]],hot,w)}
 else if(theme==='toxin'||theme==='blood'){for(const side of [-1,1]){vfxEllipse(g,side*reach*.42,0,reach*.20,reach*.14,hot,w);L([[side*reach*.1,0],[side*reach*.3,-reach*.22]],col,w)}}
 else{P([[0,-reach*.65],[reach*.60,0],[0,reach*.65],[-reach*.60,0]]);L([[0,-reach*.65],[reach*.60,0],[0,reach*.65]],hot,w)}
 if(quality!=='low'&&clip.k===3){for(const side of [-1,1])L([[reach*.5,side*reach*.55],[reach*.92,side*reach*.75]],col,w*.8)}
 g.restore()
}
function drawImpactVFX(f,a,t){
 const r=characterRadius(),R=Math.max(6,Math.min(r*1.2,f.r*scale)),v=1-clamp(t,0,1),q=fxBudget(),hot=fxTheme(f.hitChar)[1],angle=f.angle||0,clip=SKILL_BY_ID[f.skillVisual];
 ctx.save();ctx.translate(a.x,a.y);
 if(q.glow&&t>.67)vfxGlow(ctx,0,0,R*.48*t,f.c);if(renderQuality!=='low'&&f.chain>=3&&!f.shielded){ctx.save();ctx.globalAlpha*=t*.62;ctx.rotate(angle);const n=Math.min(5,f.chain),reach=R*(.55+v*.6);for(let j=0;j<n;j++){const a=(j-(n-1)/2)*.32;angularLine(ctx,[[Math.cos(a)*reach*.63,Math.sin(a)*reach*.63],[Math.cos(a)*reach,Math.sin(a)*reach]],hot,1.2)}ctx.restore()}if(f.chain>=2&&!f.shielded){const power=Math.min(1,(f.chain-1)/4);ctx.save();ctx.rotate(angle);ctx.globalAlpha*=.9*t;for(const d of [-1,1]){const reach=R*(.65+v*.55);angularLine(ctx,[[d*reach,-R*.38],[d*reach*.75,0],[d*reach,R*.38]],hot,1.2+power*1.4)}ctx.restore()}
 if(f.shielded||f.shieldBreak){ctx.save();ctx.rotate(angle);ctx.beginPath();ctx.arc(0,0,R*(.68+v*.25),Math.PI-.9,Math.PI+.9);ctx.strokeStyle='#bdefff';ctx.lineWidth=2.3;ctx.stroke();if(f.shieldBreak)for(let i=0;i<q.particles;i++){let a=i*TAU/q.particles;fxShard(ctx,Math.cos(a)*R*v,Math.sin(a)*R*v,R*.16,a,'#c6efff')}ctx.restore()}
 else if(!clip&&Number.isInteger(f.hitChar)&&f.hitChar>=0&&f.hitChar<32){originContactAccent(ctx,f.hitChar,R,v,f.c,'basic',angle)}
 else if(['slash','great','dagger'].includes(f.hitStyle)&&!clip){ctx.rotate(angle);vfxLine(ctx,[[-R*.64,R*.36],[R*.64,-R*.36]],hot,2.4);vfxLine(ctx,[[-R*.46,R*.52],[R*.45,-R*.25]],f.c,1.3)}
 else if(clip){materialContactFlash(ctx,clip,R,v,f.c,angle);if(clip.originMotion)originMutationFinish(ctx,clip,R,v,f.c,'contact',angle);else if(clip.char<4&&clip.variant==null)originPhase1Finish(ctx,clip,R,v,f.c,'contact',angle);else if(clip.char<8&&clip.variant==null)originPhase2Finish(ctx,clip,R,v,f.c,'contact',angle);else if(clip.char<12&&clip.variant==null)originPhase3Finish(ctx,clip,R,v,f.c,'contact',angle);else if(clip.char<16&&clip.variant==null)originPhase4Finish(ctx,clip,R,v,f.c,'contact',angle);else if(clip.char<20&&clip.variant==null)originPhase5Finish(ctx,clip,R,v,f.c,'contact',angle);else if(clip.char<24&&clip.variant==null)originPhase6Finish(ctx,clip,R,v,f.c,'contact',angle);else if(clip.char<28&&clip.variant==null)originPhase7Finish(ctx,clip,R,v,f.c,'contact',angle);else if(clip.char<36&&clip.variant==null)originPhase8Finish(ctx,clip,R,v,f.c,'contact',angle);else premiumSkillFinish(ctx,clip,R,v,f.c,'contact',angle);signatureAccent(ctx,clip,R*1.12,v,f.c,'impact',angle);ctx.rotate(angle);angularLine(ctx,[[-R*.40,-R*.11],[R*.48,0],[-R*.40,R*.11]],hot,2.1)}
 else if(f.hitChar!=null){ctx.rotate(angle);ballisticContactArt(ctx,f.hitChar,R,v,f.c,hot)}
 else vfxSparks(ctx,R,0,v,f.c,q.particles);
 ctx.restore();
}
// L5E END 2

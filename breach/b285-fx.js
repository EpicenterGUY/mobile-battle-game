'use strict';

// Combat and the lab use the same geometry and phase.
function drawB285Effect(ctx, f, ownTeam, low = false) {
 const match = /^(b257|b258|b259|b183)([A-Z][A-Za-z]+)$/.exec(f.style || '');
 if (!match) return false;
 const [, family, kind] = match;
 const medical = family === 'b257', ice = family === 'b258', blade = family === 'b259';
 const styles = medical ? ['Heal','Ward','Critical','Charge','Hit','Mark','Aid','Mixed','Toxin','Ult','Launch','Remote']
  : ice ? ['Launch','Hit','Charge','Shatter','Condense','Break','Vent','Ult','Warning']
  : blade ? ['Basic','Wide','Drive','DriveHit','Reverse','Escape','Zero','Echo','Brake','Mount','Dismount','Boost','Charge','Warning']
  : ['Sanctum','SanctumFirst'];
 if (!styles.includes(kind)) return false;

 const {r, angle = 0} = f;
 const a = f.art || {}, stage = a.stage || 1;
 const q = Math.max(0,Math.min(1,1-f.life/Math.max(.001,f.max)));
 const p = low ? .45+.4*q : .28+.72*q, z = r*p;
 const enemy = f.team !== ownTeam, edge = enemy ? '#ff9b8e' : '#9ce9ff';
 const aid = enemy ? '#f3b2b7' : '#8ef3c3', white = '#f3fcff';
 const ink = medical ? '#25374a' : ice ? '#29486c' : blade ? '#38294f' : '#254448';
 const color = medical ? '#84f1cf' : ice ? '#8fdbff' : blade ? '#c6a7ff' : '#9af1db';
 const tau = Math.PI*2;
 const line = (x,y,u,v,c,w) => {
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(u,v);
  ctx.strokeStyle=c;ctx.lineWidth=w;ctx.stroke();
 };
 const arc = (radius,start,end,c,w) => {
  ctx.beginPath();ctx.arc(0,0,radius,start,end);ctx.strokeStyle=c;ctx.lineWidth=w;ctx.stroke();
 };
 const shape = (points,fill,outline,w=2) => {
  ctx.beginPath();ctx.moveTo(...points[0]);
  for (const point of points.slice(1)) ctx.lineTo(...point);
  ctx.closePath();ctx.fillStyle=fill;ctx.fill();ctx.strokeStyle=outline;ctx.lineWidth=w;ctx.stroke();
 };
 const boundary = (half=Math.PI, support=false) => {
  const tint=support?aid:edge;
  ctx.setLineDash(support?[3,6]:enemy?[8,4]:[]);
  arc(r,-half,half,ink,4);arc(r,-half,half,tint,2);
  if (half < Math.PI) for (const d of [-1,1]) {
   line(0,0,r*Math.cos(half),d*r*Math.sin(half),tint,1.6);
  }
  ctx.setLineDash([]);
 };
 const radial = (count,phase,paint) => {
  for (let i=0;i<count;i++) {
   ctx.save();ctx.rotate(i*tau/count+phase);paint(i);ctx.restore();
  }
 };
 const cross = (x,y,s,c) => {
  line(x-s,y,x+s,y,ink,7);line(x,y-s,x,y+s,ink,7);
  line(x-s,y,x+s,y,c,3.5);line(x,y-s,x,y+s,white,2.6);
 };
 const label = (text,x=0,y=0,width=70) => {
  ctx.fillStyle='#20293a';ctx.fillRect(x-width/2,y-8,width,16);ctx.fillStyle=white;
  ctx.font='bold 10px system-ui';ctx.textAlign='center';ctx.fillText(text,x,y+3);
 };

 ctx.save();
 try {
  ctx.translate(f.x,f.y);ctx.lineJoin='round';ctx.lineCap='round';
  ctx.globalAlpha *= kind==='Warning' ? .90 : 1-.83*q;
  if (kind==='Charge') {
   const n=Math.min(3,a.n||0);
   for (let i=0;i<n;i++) {
    const x=(i-(n-1)/2)*12;
    shape([[x-4,-r],[x,-r-8],[x+4,-r],[x+4,-r+4],[x-4,-r+4]],ink,color,1.7);
    line(x-2,-r+1,x+2,-r+1,white,1.5);
   }
  } else if (medical) {
   if (kind==='Launch'||kind==='Hit'||kind==='Remote') {
    ctx.rotate(angle);
    if (kind==='Remote') {
     line(0,0,r,0,ink,6);
     ctx.setLineDash([5,7]);line(0,0,r,0,aid,2);ctx.setLineDash([]);
     const tip=r*Math.min(1,q*5);
     shape([[tip-12,-4],[tip,0],[tip-12,4],[tip-8,0]],ink,white,2.4);
     ctx.translate(r,0);
     for (const d of [-1,1]) arc(23,d*Math.PI/2-.42,d*Math.PI/2+.42,aid,3);
    } else if (kind==='Launch') {
     shape([[0,-4],[r*.58,-5],[r,0],[r*.58,5],[0,4]],ink,color,2.5);
     line(0,0,r*.82,0,white,2.4);
    } else for (const d of [-1,1]) {
     line(0,0,z*.84,d*z*.52,ink,7);line(z*.3,d*z*.12,z,d*z*.56,color,2.8);
    }
   } else if (kind==='Heal') {
    // Close the seam where the patient actually regained health.
    ctx.translate(0,-25);
    const seam=r*.8;
    const opening=5*(1-Math.min(1,q*3));
    for (const d of [-1,1]) {
     line(-seam,d*opening,seam,d*opening,ink,5);
     line(-seam,d*opening,seam,d*opening,aid,1.7);
    }
    const count=low?3:5;
    for (let i=0;i<count;i++) {
     if (q+.14<i*.055) break;
     const x=-seam+2*seam*i/(count-1);
     line(x-3,-6,x+3,6,ink,5.5);
     line(x-3,-6,x+3,6,white,low?3.3:2.6);
    }
    if (!low&&q<.42) {
     const x=-seam+2*seam*q/.42;
     shape([[x-3,-8],[x+6,-8],[x+9,-4],[x+3,-5]],ink,aid,1.6);
    }
   } else if (['Ward','Critical','Mark'].includes(kind)) {
    cross(0,0,kind==='Critical'?11:8,aid);
    for (const d of [-1,1]) {
     line(d*r*.62,-r*.50,d*r*.62,r*.50,aid,kind==='Critical'?4:2.5);
     line(d*r*.62,-r*.50,d*r*.33,-r*.72,white,2);
    }
   } else {
    const support=kind!=='Toxin', attack=kind!=='Aid';
    boundary(Math.PI,!attack);
    radial(low?(attack?4:2):6,kind==='Ult'?Math.PI/6:0,()=>{
     if (attack) {
      shape([[z*.35,-5],[z*.57,-10],[z*.89,0],[z*.57,10],[z*.35,5]],ink,'#ffadcd',3);
      line(z*.54,0,z*.80,0,white,2.5);
     }
     if (support) cross(z*(attack?.25:.70),0,5.5,aid);
    });
    if (kind==='Ult'||(kind==='Aid'&&a.count>1)) label(a.count>1?'구호 '+stage+'/'+a.count:'긴급 구호');
   }
  } else if (ice) {
   if (kind==='Launch'||kind==='Break'||(kind==='Hit'&&!a.shell)) {
    ctx.rotate(angle);
    shape([[0,-3],[z*.53,-8],[z,0],[z*.53,8],[0,3]],ink,color,2);
    line(z*.23,0,z*.84,0,white,2.7);
    if (kind!=='Launch') for (const d of [-1,1]) line(0,0,z*.58,d*z*.65,color,3);
   } else if (kind==='Warning') {
    const future=a.nextRadius;
    if (future>0&&future<r) {
     ctx.setLineDash([3,7]);arc(future,0,tau,edge,1.6);ctx.setLineDash([]);
    }
    boundary();
    arc(r-6,-Math.PI/2,-Math.PI/2+tau*q,white,4);
    radial(stage===1?4:stage===2?3:2,stage===2?Math.PI/6:0,()=>{
     const x=r*(.68+.13*q);
     shape([[x-11,-6],[x+2,0],[x-11,6],[x-7,0]],ink,edge,2.5);
    });
    label(a.sameRadius?'빙점 '+stage+'/'+a.count+' · 재결빙':'빙점 '+stage+'/'+(a.count||3),
          0,-r*.60,a.sameRadius?112:70);
   } else {
    boundary();
    const crystal = kind==='Condense' ? r*(.88-.5*q) : z;
    radial(low?3:6,(stage-1)*Math.PI/9,i=>{
     const sign=i%2===0?1:-1, tip=crystal*(stage===3?.91:1);
     shape([[crystal*.15,0],[crystal*.51,-sign*9],[tip,0],[crystal*.58,sign*14]],ink,color,3);
     line(crystal*.32,0,tip*.91,0,white,2.5);
     if (!low&&stage!==1) line(crystal*.58,sign*10,crystal*.81,sign*15,color,2);
    });
    if (kind==='Ult') label('빙점 '+stage+'/'+(a.count||3),0,-r*.24);
   }
  } else if (blade) {
   ctx.rotate(angle);
   if (['Drive','Brake','Mount','Dismount','Boost'].includes(kind)) {
    const reach = kind==='Drive'?z:z*.85;
    for (const d of [-1,1]) {
     shape([[-reach,d*12],[-reach*.2,d*16],[reach*.9,d*3],[reach*.15,d*5]],ink,color,2.5);
     line(-reach*.6,d*12,reach*.59,d*5,white,2);
    }
   } else {
    const full=kind==='Escape'||kind==='Zero', half=full?Math.PI:1.16;
    boundary(half);
    const bladeReach=kind==='Warning'?r*.86:z;
    const n=full?(low?4:7):(low?3:5);
    for (let i=0;i<n;i++) {
     const t=-half+(i+.5)*2*half/n;
     ctx.save();ctx.rotate(t);
     shape([[bladeReach*.38,-8],[bladeReach*.69,-13],[bladeReach,0],[bladeReach*.76,10]],ink,color,3);
     line(bladeReach*.55,-4,bladeReach*.92,0,white,2.8);ctx.restore();
    }
    if (kind==='Zero'){
     const inner=13+16*q;
     shape([[-inner,0],[0,-inner*.72],[inner,0],[0,inner*.72]],'#283641',white,2.6);
     line(-inner*.52,0,inner*.52,0,white,4);
     line(0,-inner*.42,0,inner*.42,color,3);
    }
    if (kind==='Warning'||kind==='Echo') {
     const hub=kind==='Warning'?12:12+8*q;
     shape([[hub,0],[0,-hub*.68],[-hub*.66,0],[0,hub*.68]],ink,color,2);
     line(-hub*.25,0,hub*.72,0,white,2.7);
    }
    if (kind==='Warning') arc(r*.93,-half,-half+2*half*q,white,3);
    if (kind==='Echo'||kind==='Warning'||(kind==='Zero'&&a.count)) label('참격 '+stage+'/'+(a.count||2),full?0:r*.5,full?22:0);
   }
  } else {
   boundary();
   radial(low?4:8,kind==='SanctumFirst'?0:Math.PI/8,()=>{
    shape([[z*.48,-6],[z*.77,-11],[z*.96,0],[z*.77,11],[z*.48,6]],ink,color,3);
    line(z*.64,0,z*.90,0,white,3);
   });
   if (kind==='SanctumFirst') cross(0,0,12,aid);
  }
 } finally {
  ctx.restore();
 }
 return true;
}

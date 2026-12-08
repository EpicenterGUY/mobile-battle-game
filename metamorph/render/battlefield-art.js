'use strict';
// L5G BEGIN ART
// Origin battlefield material atlas: 16 distinct static surfaces, deterministic seed, bounded canvas cache.
const FIELD_ART=[
['#596c76','#839ba4','#344c57','#acbfbe','snow','WINTER RESEARCH'],
['#46535e','#697e91','#293740','#95a9ba','stone','OBSERVATION ARRAY'],
['#56534e','#807466','#343537','#aa9580','rubble','URBAN REMAINS'],
['#45515b','#6f7d82','#29363d','#b7aa82','concrete','DEFENSE SECTOR'],
['#3c5045','#688264','#263d34','#a1ad87','forest','FOREST RESERVE'],
['#4a505e','#73868f','#2c3b49','#9aafc4','lab','MUTATION LAB'],
['#514c46','#826e56','#34393b','#c4a06b','metal','ASSEMBLY YARD'],
['#535448','#81836a','#303c3a','#c3aa68','power','POWER GRID'],
['#405956','#6d9290','#283d3c','#a4beb0','wet','FLOODED BASIN'],
['#4d584b','#829078','#36443b','#b0b89a','stone','SANCTUARY'],
['#54564e','#8a8f78','#313c40','#c4b080','plaza','CENTRAL NEXUS'],
['#574e46','#887965','#373b3b','#bfa88c','pave','MARKET DISTRICT'],
['#50535b','#7c7d89','#323941','#9ca5a6','grave','MEMORIAL GARDEN'],
['#414d59','#687b86','#28343e','#b0b6ab','rail','TRANSIT NETWORK'],
['#514c60','#7d6d91','#333347','#baa3ce','rift','SPATIAL FRACTURE'],
['#55494c','#817069','#35383a','#baa288','quarantine','BIO CONTAINMENT']];
// Cached region-specific road paint; no simulation geometry.
const FIELD_STENCILS=Object.freeze([[[[0,-0.9],[0,0.9]],[[-0.9,0],[0.9,0]],[[-0.6,-0.6],[0.6,0.6]],[[-0.6,0.6],[0.6,-0.6]]],[[[-0.9,0.6],[0,-0.9],[0.9,0.6],[-0.9,0.6]],[[0,-0.3],[0,0.6]]],[[[-0.9,-0.7],[-0.2,-0.7],[-0.2,0],[0.6,0],[0.6,0.8]],[[0.2,-0.7],[0.9,-0.7],[0.9,0]]],[[[-0.9,-0.6],[0,-0.9],[0.9,-0.6],[0.7,0.3],[0,0.9],[-0.7,0.3],[-0.9,-0.6]],[[0,-0.5],[0,0.4]]],[[[-0.8,0.6],[0,-0.9],[0.8,0.6]],[[0,-0.3],[0,0.9]],[[-0.5,0.2],[0.5,0.2]]],[[[-0.4,-0.9],[0.4,-0.9]],[[0,-0.9],[0,-0.2],[-0.8,0.7],[0.8,0.7],[0,-0.2]],[[-0.4,0.3],[0.4,0.3]]],[[[-0.9,0.6],[-0.9,-0.6],[-0.3,-0.1],[-0.3,-0.6],[0.3,-0.1],[0.3,-0.6],[0.9,-0.1],[0.9,0.6],[-0.9,0.6]]],[[[0.2,-0.9],[-0.6,0.1],[0,0.1],[-0.2,0.9],[0.7,-0.2],[0,-0.2],[0.2,-0.9]]],[[[-0.9,-0.4],[-0.5,-0.7],[0,-0.4],[0.5,-0.7],[0.9,-0.4]],[[-0.9,0.3],[-0.5,0.1],[0,0.3],[0.5,0.1],[0.9,0.3]]],[[[-0.9,-0.4],[0,-0.9],[0.9,-0.4]],[[-0.6,-0.3],[-0.6,0.6]],[[0,-0.3],[0,0.6]],[[0.6,-0.3],[0.6,0.6]],[[-0.9,0.8],[0.9,0.8]]],[[[0,-0.9],[0.9,0],[0,0.9],[-0.9,0],[0,-0.9]],[[-0.4,0],[0.4,0]],[[0,-0.4],[0,0.4]]],[[[-0.9,-0.5],[0.9,-0.5],[0.7,0],[-0.7,0],[-0.9,-0.5]],[[-0.6,0],[-0.6,0.8],[0.6,0.8],[0.6,0]]],[[[-0.6,0.8],[-0.6,-0.1],[0,-0.8],[0.6,-0.1],[0.6,0.8],[-0.6,0.8]],[[-0.3,0.1],[0.3,0.1]]],[[[-0.7,-0.9],[-0.7,0.9]],[[0.7,-0.9],[0.7,0.9]],[[-0.7,-0.5],[0.7,-0.5]],[[-0.7,0],[0.7,0]],[[-0.7,0.5],[0.7,0.5]]],[[[-0.9,-0.7],[-0.2,-0.1],[-0.5,0.2],[0.1,0.9]],[[0.5,-0.9],[0.2,-0.1],[0.9,0.4]]],[[[0,-0.9],[0.9,0.7],[-0.9,0.7],[0,-0.9]],[[0,-0.4],[0,0.1]],[[0,0.4],[0,0.5]]]]);
function paintFieldIdentity(g,z,q){const [,light,dark,trim]=FIELD_ART[z],stencil=FIELD_STENCILS[z];g.save();for(const t of ROAD_OFFSETS)for(const dir of [0,1]){g.save();if(dir){g.translate(REGION,0);g.rotate(Math.PI/2)}const span=t===SECTOR_CENTER?2.05:1.25;for(const x of [REGION*.34,REGION*.66]){g.save();g.translate(x,t);g.scale(span,span);artRect(g,-1.3,-1.13,2.6,2.26,dark+'48');for(const pts of stencil)artPath(g,pts,trim+'a0',.10);for(const side of [-1,1])artRect(g,side*1.13-.055,-.7,.11,1.4,light+'80');if(q!=='low'){artRect(g,-.46,-1.01,.92,.055,trim+'95');artRect(g,-.46,.95,.92,.055,trim+'95')}g.restore()}g.restore()}g.restore()}
function paintDoorSignal(g,width,trim){const h=width/2;for(const s of [-1,1]){artRect(g,-.34,s*(h-.25)-.11,.68,.22,'#16232c');artRect(g,-.27,s*(h-.25)-.065,.54,.13,trim);artPath(g,[[.30,s*(h-.72)],[0,s*(h-.46)],[-.30,s*(h-.72)]],trim+'b0',.09)}}
function paintCoverSignal(g,w,a,b){const long=a>=b,L=long?a:b,H=long?b:a;g.save();if(!long){g.translate(a,0);g.rotate(Math.PI/2)}const col=w.cover==='fence'?'#c0d0b5':w.cover==='low'?'#b9e1df':w.bastion?'#c2d9de':'#efc28a',span=Math.min(.9,L*.28),y=H*.5;g.lineCap='round';if(w.cover==='fence'){for(const s of [-1,1]){const x=L*.5+s*span*.45;artPath(g,[[x-span*.25,y-H*.23],[x+span*.25,y],[x-span*.25,y+H*.23]],col,.10)}}else if(w.cover==='low'){for(const s of [-1,1])artRect(g,L*.5-span,y+s*H*.25-.055,span*2,.11,col)}else{for(const s of [-1,1]){const x=L*.5+s*span*.52;artPath(g,[[x-span*.2,y-H*.19],[x+span*.2,y],[x-span*.2,y+H*.19]],col,.105);artPath(g,[[x+span*.2,y-H*.19],[x-span*.2,y],[x+span*.2,y+H*.19]],col,.105)}}g.restore()}
function hazardReadout(f,state,now){const hazard=f.kind==='electric'||f.kind==='toxic';if(!hazard)return {label:f.kind==='mist'?'국소 안개 · 시야 감소':'왜곡 지대',color:'#c0cbd8',hazard:false};const local=((now+f.offset)%f.period+f.period)%f.period,end=state==='active'?f.period:state==='warning'?f.period-3:f.period-6;return {label:(f.kind==='electric'?'전기':'오염')+' · '+(state==='active'?'위험':state==='warning'?'곧 활성':'대기')+' '+Math.max(0,Math.ceil(end-local))+'s',color:state==='active'?'#ffad96':state==='warning'?'#ffe0a0':'#b9c8b7',hazard:true}}
function drawLootMarker(g,a,kind,col,r){g.save();g.translate(a.x,a.y+r*.7);g.lineJoin='round';g.lineCap='round';const shape=kind==='obj'?[[0,-4],[5,0],[0,4],[-5,0],[0,-4]]:kind==='special'?[[-5,0],[-3,-3],[3,-3],[5,0],[3,3],[-3,3],[-5,0]]:kind==='high'?[[-5,2],[-5,-2],[5,-2],[5,2],[-5,2]]:kind==='drop'?[[-4,-3],[0,3],[4,-3]]:[[-3,0],[3,0]];g.beginPath();g.moveTo(shape[0][0],shape[0][1]);for(const [x,y] of shape.slice(1))g.lineTo(x,y);g.strokeStyle='#101820';g.lineWidth=4;g.stroke();g.strokeStyle=col;g.lineWidth=1.6;g.stroke();g.restore()}
const FIELD_CACHE=new Map(),FIELD_CACHE_LIMIT=6;
function fieldSeed(z){let x=(z+1)*2654435761>>>0;return ()=>{x^=x<<13;x^=x>>>17;x^=x<<5;return (x>>>0)/4294967296}}
function artPath(g,pts,col,width=.13,fill=null){g.beginPath();for(let i=0;i<pts.length;i++){let [x,y]=pts[i];i?g.lineTo(x,y):g.moveTo(x,y)}if(fill){g.closePath();g.fillStyle=fill;g.fill()}if(col){g.strokeStyle=col;g.lineWidth=width;g.stroke()}}
function artEllipse(g,x,y,rx,ry,fill,stroke=null,width=.12,angle=0){g.beginPath();g.ellipse(x,y,rx,ry,angle,0,TAU);if(fill){g.fillStyle=fill;g.fill()}if(stroke){g.strokeStyle=stroke;g.lineWidth=width;g.stroke()}}
function artRect(g,x,y,w,h,fill,stroke=null,width=.12){if(w<=0||h<=0)return;g.fillStyle=fill;g.fillRect(x,y,w,h);if(stroke){g.strokeStyle=stroke;g.lineWidth=width;g.strokeRect(x,y,w,h)}}
function paintFieldSurface(g,z,q){const [base,light,dark,trim,mat]=FIELD_ART[z],rand=fieldSeed(z),S=REGION,density=q==='high'?1.4:q==='low'?.45:1;g.save();g.fillStyle=base;g.fillRect(0,0,S,S);
 // Broad non-blocking weathering zones. A subdued gradient blends material patches.
 for(let i=0;i<Math.round(27*density);i++){let x=rand()*S,y=rand()*S,r=7+rand()*27,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,(i%2?light:dark)+'46');gr.addColorStop(1,(i%2?light:dark)+'00');g.fillStyle=gr;g.fillRect(x-r,y-r,r*2,r*2)}
 // Distinct floor seams, directional paving, and industrial slabs.
 if(['lab','metal','power','plaza','pave','concrete','rail','quarantine'].includes(mat)){let step=mat==='lab'?3:mat==='plaza'?8:mat==='pave'?3.2:mat==='rail'?8:5.5;g.strokeStyle=dark+'42';g.lineWidth=.11;g.beginPath();for(let a=0;a<S;a+=step){g.moveTo(a,0);g.lineTo(a,S)}for(let a=0;a<S;a+=step){g.moveTo(0,a);g.lineTo(S,a)}g.stroke();if(q!=='low'){g.strokeStyle=light+'20';g.lineWidth=.09;g.beginPath();for(let a=0;a<S;a+=step){g.moveTo(a+.18,0);g.lineTo(a+.18,S);g.moveTo(0,a+.18);g.lineTo(S,a+.18)}g.stroke()}}
 let count=Math.floor(430*density*SECTOR_SCALE*SECTOR_SCALE);for(let i=0;i<count;i++){let x=rand()*S,y=rand()*S,r=.35+rand()*1.5,a=rand()*TAU;g.save();g.translate(x,y);g.rotate(a);
 switch(mat){
 case 'snow':artPath(g,[[-r,0],[-r*.3,-r*.2],[r*.1,r*.1],[r,0]],light+'75',.10);if(i%5===0)artEllipse(g,0,0,r*.9,r*.28,light+'30');break;
 case 'stone':case 'rubble':case 'grave':artPath(g,[[-r,.1],[-r*.25,-r*.3],[r*.3,.15],[r,.25]],dark+'72',.12);if(i%4===0)artPath(g,[[0,0],[r*.45,r*.65]],dark+'55',.09);if(i%5===0)artRect(g,-r*.25,-.15,r*.55,.25,light+'52');break;
 case 'forest':artPath(g,[[-r*.6,.22],[0,-r*.6],[r*.2,.15]],light+'4d',.11);artEllipse(g,r*.6,.25,.22,.1,dark+'80');break;
 case 'wet':artPath(g,[[-r,0],[-r*.3,-.09],[r*.4,.05],[r,0]],light+'63',.10);if(i%6===0)artPath(g,[[0,0],[.1,-r],[.4,-r*.65]],trim+'66',.12);break;
 case 'rift':artPath(g,[[-r,0],[-r*.2,-r*.25],[.1,r*.45],[r,0]],trim+'53',.12);if(i%7===0)artPath(g,[[-.25,.1],[.05,-.4],[.4,.18]],null,.1,dark+'72');break;
 default:artRect(g,-r*.7,-.09,r*1.4,.18,i%2?light+'4c':dark+'70');if(i%9===0)artRect(g,-.12,-.12,.24,.24,trim+'70');break;
 }g.restore()}
 if(q!=='low'){for(let i=0;i<38;i++){let x=rand()*S,y=rand()*S,r=1+rand()*4; if(mat==='forest'||mat==='grave'){artEllipse(g,x,y,r,r*.6,dark+'35',null,.1,rand()*TAU);for(let j=0;j<3;j++)artPath(g,[[x+j*.35,y],[x+j*.35-.25,y-.5]],light+'60',.13)}else if(mat==='snow'||mat==='wet'){artEllipse(g,x,y,r,r*.35,light+'29',null,.1,rand()*TAU)}else{artPath(g,[[x-r,y],[x-.5,y-.35],[x+.6,y+.3],[x+r,y-.2]],dark+'62',.16);if(mat==='rift'||mat==='rubble')artPath(g,[[x+.6,y+.3],[x+.15,y+1.6]],light+'45',.13)}}}
 g.restore();
}
function paintFieldRoads(g,z,q){const [base,light,dark,trim,mat]=FIELD_ART[z],natural=[0,4,8,9,12,14].includes(z),rail=z===13;g.save();g.lineCap='butt';for(let t of ROAD_OFFSETS){let major=t===SECTOR_CENTER,w=major?5.8:3.5,edge=natural?dark+'65':dark+'c0',road=natural?light+'30':dark+'86';for(let dir=0;dir<2;dir++){g.save();if(dir){g.translate(REGION,0);g.rotate(Math.PI/2)}artRect(g,8,t-w/2-.38,REGION-16,w+.76,edge);artRect(g,8,t-w/2,REGION-16,w,road);if(!natural){artRect(g,8,t-w/2+.14,REGION-16,.16,light+'80');artRect(g,8,t+w/2-.3,REGION-16,.16,light+'65');if(rail){for(let dy of [-w*.29,w*.29]){artRect(g,8,t+dy,REGION-16,.18,trim+'a0')}if(q!=='low')for(let x=10;x<REGION-10;x+=1.9)artRect(g,x,t-w*.36,.22,w*.72,light+'62')}else if(major){g.strokeStyle=trim+'80';g.lineWidth=.12;g.setLineDash([1.5,2]);g.beginPath();g.moveTo(8,t);g.lineTo(REGION-8,t);g.stroke();g.setLineDash([]);if(q!=='low')for(let x of ROAD_OFFSETS.flatMap(t=>[t-5,t+5]))for(let k=0;k<5;k++)artRect(g,x+k*.65,t-w*.32,.32,w*.64,trim+'44')}}else if(z===8){for(let x=10;x<REGION-10;x+=1.8)artRect(g,x,t-w/2,.10,w,light+'38')}g.restore()}}g.restore()}
// Quarter-district survey plates: walkable floor, baked into the atlas.
function paintDistrictSigns(g,z,q){const [,light,dark,trim]=FIELD_ART[z],mode=FIELD_TACTICS[z][3],detail=q!=='low';g.save();
 for(let j=0;j<4;j++){const sx=j%2?1:-1,sy=j>=2?1:-1,x=SECTOR_CENTER+sx*27,y=SECTOR_CENTER+sy*10.8;g.save();g.translate(x,y);
  artPath(g,[[-3.6,-1.45],[2.9,-1.45],[3.6,-.7],[3.6,1.45],[-2.9,1.45],[-3.6,.7]],light+'85',.12,dark+'a0');
  artRect(g,-3.2,-1.11,.19,2.22,trim+'c0');g.save();g.translate(-1.75,0);g.scale(.9,.9);for(const pts of FIELD_STENCILS[z])artPath(g,pts,trim+'d0',.16);g.restore();
  g.fillStyle=light+'e0';g.textAlign='center';g.font='700 .62px system-ui';g.fillText(String(z+1).padStart(2,'0')+' / '+['A','B','C','D'][j],1.05,-.18);
  const type=FIELD_TACTICS[z][2][j];g.fillStyle=trim+'c0';g.font='600 .47px system-ui';g.fillText(type==='low'?'LOW':type==='fence'?'MESH':'BREAK',1.05,.6);
  if(detail){const d=mode==='parallel'?1:mode==='offset'?1.5:mode==='open'?2.1:1.3;for(const k of [-1,1])artPath(g,[[k*3.9,-.6],[k*(3.9+d),-.6],[k*(4.2+d),0]],trim+'55',.10)}
  g.restore();
 }g.restore();}
function fieldAtlas(z,q=renderQuality){const key=z+':'+q;if(FIELD_CACHE.has(key)){const v=FIELD_CACHE.get(key);FIELD_CACHE.delete(key);FIELD_CACHE.set(key,v);return v}const rate=(q==='high'?6:q==='low'?2.5:4)/SECTOR_SCALE,canvas=document.createElement('canvas');canvas.width=canvas.height=Math.ceil(REGION*rate);const g=canvas.getContext('2d');if(!g)return null;g.scale(canvas.width/REGION,canvas.height/REGION);paintFieldSurface(g,z,q);paintFieldRoads(g,z,q);paintFieldShoulders(g,z,q);paintFieldIdentity(g,z,q);paintDistrictSigns(g,z,q);FIELD_CACHE.set(key,canvas);while(FIELD_CACHE.size>FIELD_CACHE_LIMIT){const oldest=FIELD_CACHE.keys().next().value;FIELD_CACHE.delete(oldest)}return canvas}
function drawFieldAtlas(z,x,y){const art=fieldAtlas(z);if(art)ctx.drawImage(art,x,y,REGION,REGION);else{ctx.fillStyle=FIELD_ART[z][0];ctx.fillRect(x,y,REGION,REGION)}}
const AMBIENT_ART=[['snow','#bfcfd4'],['dust','#aab9c3'],['dust','#b5a48f'],['dust','#a9b4b4'],['leaf','#9caf84'],['glint','#a8b9d8'],['dust','#b5a081'],['glint','#d0bb83'],['ripple','#97b8b0'],['leaf','#b6c39f'],['glint','#cfbf8f'],['dust','#b8a28a'],['mist','#b1b6c0'],['dust','#a2b1b6'],['rift','#b9a5d1'],['dust','#c1a79e']];
function ambientHash(x,y){let v=Math.imul(x+11,73856093)^Math.imul(y+17,19349663);v=Math.imul(v^(v>>>16),0x45d9f3b);return ((v^(v>>>16))>>>0)/4294967296}
function drawAmbientGround(){if(labMode||renderQuality==='low')return;const t=visualTime(),cell=renderQuality==='high'?7:10,hw=view.w/scale/2,hh=view.h/scale/2,minX=Math.max(0,Math.floor((cam.x-hw-2)/cell)),maxX=Math.min(Math.floor(W/cell),Math.ceil((cam.x+hw+2)/cell)),minY=Math.max(0,Math.floor((cam.y-hh-2)/cell)),maxY=Math.min(Math.floor(W/cell),Math.ceil((cam.y+hh+2)/cell));let budget=renderQuality==='high'?75:34;ctx.save();for(let y=minY;y<=maxY&&budget>0;y++)for(let x=minX;x<=maxX&&budget>0;x++){let seed=ambientHash(x,y);if(seed<.30)continue;let px=x*cell+cell*(.2+.6*seed),py=y*cell+cell*(.18+.64*ambientHash(y,x)),z=region({x:clamp(px,0,W-.01),y:clamp(py,0,W-.01)}),[kind,col]=AMBIENT_ART[z],phase=(t*.25+seed*19)%1,fade=Math.sin(Math.PI*phase),dx=Math.sin(t*.42+seed*30)*.5,dy=(phase-.5)*2;if(kind==='ripple')artEllipse(ctx,px,py,.2+phase*.72,.08+phase*.24,null,col+'36',.055);else if(kind==='mist')artEllipse(ctx,px+dx,py,.85,.19,col+'12',null,.1,seed);else if(kind==='snow')artPath(ctx,[[px+dx,py+dy],[px+dx+.23,py+dy+.12]],col+'65',.075);else if(kind==='leaf'){ctx.save();ctx.translate(px+dx,py+dy);ctx.rotate(seed*TAU+t*.3);artEllipse(ctx,0,0,.17,.065,col+'66');ctx.restore()}else if(kind==='rift'){let r=.12+.06*fade;artPath(ctx,[[px+dx-r,py],[px+dx,py-r*1.5],[px+dx+r,py],[px+dx,py+r*1.5]],null,.1,col+'54')}else{ctx.globalAlpha=.40+.35*fade;artEllipse(ctx,px+dx,py+dy,.075,.075,col+'66');ctx.globalAlpha=1}budget--}ctx.restore()}
function drawZoneBoundary(){ctx.save();const r=Math.max(0,circle.r),t=visualTime();ctx.fillStyle='#8a263c44';ctx.beginPath();ctx.rect(0,0,W,W);ctx.arc(circle.x,circle.y,r,0,TAU,true);ctx.fill('evenodd');if(r>.01){if(renderQuality!=='low'){facilityArc(ctx,circle.x,circle.y,r,0,TAU,'#c77b8b24',.75);facilityArc(ctx,circle.x,circle.y,r,0,TAU,'#e58a972e',.40)}facilityArc(ctx,circle.x,circle.y,r,0,TAU,'#f18b91',.16);const d=dist(cam,circle),visible=Math.hypot(view.w/scale/2,view.h/scale/2)+2;if(renderQuality!=='low'&&Math.abs(d-r)<visible&&d>.01){const center=Math.atan2(cam.y-circle.y,cam.x-circle.x),span=Math.min(Math.PI,visible/Math.max(r,.2)*1.6),step=Math.max(.035,2.4/Math.max(r,.1));let start=Math.floor((center-span)/step)*step,limit=96;for(let a=start;a<=center+span&&limit-->0;a+=step){const x=circle.x+Math.cos(a)*r,y=circle.y+Math.sin(a)*r;if(!onScreen(x,y,1.2))continue;const ux=Math.cos(a),uy=Math.sin(a),len=.35+.14*Math.sin(t*1.2+a*12);artPath(ctx,[[x+ux*.08-uy*.18,y+uy*.08+ux*.18],[x+ux*len,y+uy*len],[x+ux*.08+uy*.18,y+uy*.08-ux*.18]],'#f1a1a4aa',.09)}}}if(nextCircle&&nextCircle.r>0){ctx.setLineDash([.85,.64]);facilityArc(ctx,nextCircle.x,nextCircle.y,nextCircle.r,0,TAU,'#a4d5f0aa',.12);ctx.setLineDash([])}ctx.restore()}
function landmarkArt(l){const z=l.z,[base,light,dark,trim,mat,code]=FIELD_ART[z];ctx.save();ctx.translate(l.x,l.y);let R=l.r,central=l.q===4,s=R/11;
ctx.scale(s,s);const rect=(x,y,w,h,fill,stroke=null)=>artRect(ctx,x,y,w,h,fill,stroke),ellipse=(x,y,rx,ry,fill,stroke=null)=>artEllipse(ctx,x,y,rx,ry,fill,stroke),path=(pts,col,width=.14,fill=null)=>artPath(ctx,pts,col,width,fill);
 // Decorative floor installations deliberately remain walkable. Keep facility access clear.
 ellipse(0,0,9.3,8.2,dark+'35',light+'55');ctx.lineWidth=.12;ctx.strokeStyle=trim+'74';ctx.setLineDash([.6,.5]);ctx.beginPath();ctx.arc(0,0,8.4,0,TAU);ctx.stroke();ctx.setLineDash([]);
 switch(z){
 case 0:for(let i=0;i<6;i++){let a=i*TAU/6;path([[Math.cos(a)*2,Math.sin(a)*2],[Math.cos(a+.1)*5,Math.sin(a+.1)*5],[Math.cos(a)*8,Math.sin(a)*8]],light+'a0',.14);path([[Math.cos(a+.1)*5,Math.sin(a+.1)*5],[Math.cos(a+.45)*6,Math.sin(a+.45)*6]],trim+'70',.10)}break;
 case 1:for(let i=0;i<8;i++){let a=i*TAU/8;ctx.save();ctx.rotate(a);rect(4.6,-.4,3,.8,dark+'bb',trim+'77');rect(6,-.22,1.2,.44,light+'99');ctx.restore()}ellipse(0,0,3.8,3.8,null,trim+'aa');break;
 case 2:for(let i=0;i<7;i++){let a=i*TAU/7;ctx.save();ctx.rotate(a);path([[5,-.65],[7.8,-.85],[8.4,.2],[6.4,.9]],light+'75',.12,dark+'80');path([[5.6,-.5],[6.4,.3],[7.8,.2]],trim+'66');ctx.restore()}break;
 case 3:for(let i=0;i<4;i++){ctx.save();ctx.rotate(i*TAU/4);rect(4.7,-2.3,3.1,4.6,dark+'9a',light+'88');for(let k=-2;k<=2;k++)rect(5.05,k*.8-.2,2.3,.25,trim+'88');ctx.restore()}break;
 case 4:for(let i=0;i<9;i++){let a=i*TAU/9,x=Math.cos(a)*7,y=Math.sin(a)*7;ellipse(x,y,1.3,.8,dark+'66');path([[x-.5,y+.3],[x,y-.6],[x+.35,y+.1]],light+'9a',.20)}break;
 case 5:for(let i=0;i<4;i++){ctx.save();ctx.rotate(i*TAU/4);rect(4.3,-2.2,3.8,4.4,dark+'b0',light+'99');rect(4.7,-1.6,3,3.2,light+'35');for(let j=-1;j<=1;j++)rect(5,j*.9-.1,2.3,.2,trim+'b0');ctx.restore()}break;
 case 6:for(let i=0;i<4;i++){ctx.save();ctx.rotate(i*TAU/4);rect(4.5,-2.5,3.8,5,dark+'b5',trim+'80');for(let j=0;j<7;j++)rect(4.8+j*.48,-2,.19,4,light+'75');ctx.restore()}break;
 case 7:for(let i=0;i<4;i++){ctx.save();ctx.rotate(i*TAU/4);rect(4.5,-2.2,3.3,4.4,dark+'aa',light+'88');for(let j=-1;j<=1;j++)ellipse(6.1,j*1.3,.65,.43,light+'60',trim+'a0');ctx.restore()}break;
 case 8:for(let i=0;i<8;i++){let a=i*TAU/8;ctx.save();ctx.rotate(a);rect(6,-.65,2.4,1.3,light+'42',trim+'8a');for(let j=0;j<3;j++)rect(6.2+j*.65,-.5,.13,1,dark+'90');ctx.restore()}break;
 case 9:for(let i=0;i<8;i++){let a=i*TAU/8;ctx.save();ctx.rotate(a);path([[5,0],[6,-1],[7.5,0],[6,1]],trim+'9a',.15,light+'35');ctx.restore()}ellipse(0,0,3.7,3.7,null,trim+'88');break;
 case 10:for(let i=0;i<4;i++){ctx.save();ctx.rotate(i*TAU/4);path([[3.5,-1.2],[7.8,-1.2],[8.6,0],[7.8,1.2],[3.5,1.2]],trim+'88',.14,dark+'a0');rect(5,-.18,2.6,.36,light+'8a');ctx.restore()}break;
 case 11:for(let i=-2;i<=2;i++)for(let sy of [-1,1]){let x=i*2.6,y=sy*6;rect(x-1,y-1,2,2,dark+'a0',trim+'8a');for(let j=-1;j<=1;j++)rect(x+j*.6-.15,y-.8,.3,1.6,light+'88')}break;
 case 12:for(let i=0;i<8;i++){let a=i*TAU/8;ctx.save();ctx.rotate(a);rect(5.3,-.65,2.5,1.3,dark+'66',light+'88');path([[5.5,0],[7.4,0]],trim+'88');ctx.restore()}break;
 case 13:for(let sy of [-1,1]){rect(-8,sy*5-.6,16,1.2,dark+'aa',light+'88');for(let j=-7;j<=7;j++)rect(j,sy*5-.48,.15,.96,trim+'8a')}break;
 case 14:for(let i=0;i<7;i++){let a=i*TAU/7;ctx.save();ctx.rotate(a);path([[4.8,-.6],[6.2,-1.25],[8,.2],[6.5,.95]],trim+'b0',.14,dark+'a0');path([[5.1,-.35],[6.2,.4],[7.5,.1]],light+'9a',.16);ctx.restore()}break;
 case 15:for(let i=0;i<4;i++){ctx.save();ctx.rotate(i*TAU/4);rect(4.7,-2.1,3.5,4.2,dark+'b0',trim+'88');for(let j=0;j<5;j++)path([[5+j*.52,-1.7],[5.55+j*.52,-.9]],trim+'ac',.23);rect(5,-.5,2.8,1.7,light+'50');ctx.restore()}break;
 }
 if(central){for(let j=0;j<4;j++){ctx.save();ctx.rotate(j*TAU/4);path([[6.7,-.48],[6.15,0],[6.7,.48]],trim+'c0',.18);path([[7.4,-.32],[7.0,0],[7.4,.32]],light+'85',.12);ctx.restore()}ctx.font='700 .76px system-ui';ctx.textAlign='center';ctx.fillStyle=trim+'c8';ctx.fillText(String(z+1).padStart(2,'0')+' / '+code,0,9.1)}ctx.restore();
}
// Landmark identity layer: flush floor inlays, no collision or navigation changes.
function paintLandmarkSignature(g,l,quality='standard'){
 const [base,light,dark,trim]=FIELD_ART[l.z],R=l.r/11,central=l.q===4,detail=quality!=='low';
 const L=(p,c=trim+'88',w=.13)=>artPath(g,p,c,w),P=(p,f,c=trim+'80')=>artPath(g,p,c,.12,f),E=(x,y,a,b,f,c)=>artEllipse(g,x,y,a,b,f,c,.12),B=(x,y,a,b,f,c)=>artRect(g,x,y,a,b,f,c,.1);
 g.save();g.translate(l.x,l.y);g.scale(R,R);
 // Quiet perimeter markings; avoid the central facility footprint and preserve routes.
 const motifs=[
  [[-1.2,0],[0,-.8],[1.2,0],[0,.8],[-1.2,0]], // ice
  [[-1.2,.65],[-.6,-.65],[0,.65],[.6,-.65],[1.2,.65]], // radar
  [[-1.25,-.5],[-.25,-.5],[-.25,.1],[.5,.1],[.5,.7],[1.25,.7]], // ruins
  [[-1.2,.65],[-1.2,-.65],[0,-.2],[1.2,-.65],[1.2,.65],[0,.25],[-1.2,.65]], // fort
  [[-1.2,.65],[0,-.8],[1.2,.65],[0,.15],[-1.2,.65]], // forest
  [[-1.2,0],[-.55,-.7],[.55,-.7],[1.2,0],[.55,.7],[-.55,.7],[-1.2,0]], // lab
  [[-1.2,.6],[-.7,-.6],[-.2,.6],[.3,-.6],[.8,.6],[1.2,-.6]], // factory
  [[-1.2,.4],[-.35,-.65],[.05,.05],[.5,-.65],[1.2,.4]], // grid
  [[-1.2,.2],[-.6,-.3],[0,.2],[.6,-.3],[1.2,.2]], // wetland
  [[-1.2,0],[0,-.75],[1.2,0],[0,.75],[-1.2,0],[0,0],[0,-.75]], // sanctuary
  [[-1.1,-.6],[1.1,-.6],[1.1,.6],[-1.1,.6],[-1.1,-.6],[0,0],[1.1,-.6]], // nexus
  [[-1.2,.65],[-1.2,-.4],[-.4,-.7],[.4,-.4],[1.2,-.7],[1.2,.65]], // market
  [[-1.2,.6],[-.6,.6],[-.6,-.6],[.6,-.6],[.6,.6],[1.2,.6]], // memorial
  [[-1.2,-.55],[1.2,-.55],[.65,0],[1.2,.55],[-1.2,.55]], // rail
  [[-1.2,.6],[-.35,-.7],[.35,.5],[1.2,-.6]], // fracture
  [[-1.2,.6],[-1.2,-.6],[0,-.6],[0,.6],[1.2,.6],[1.2,-.6]] // containment
 ];
 for(let j=0;j<4;j++){g.save();g.rotate(j*TAU/4);g.translate(0,-8.05);
   P([[-1.65,-.57],[1.65,-.57],[1.88,0],[1.65,.57],[-1.65,.57],[-1.88,0]],dark+'82',light+'85');
   L(motifs[l.z].map(([x,y])=>[x,y*.61]),trim+'cb',.17);
   if(detail){for(const side of [-1,1]){B(side*1.47-.08,-.1,.16,.2,light+'b0');L([[side*2.15,-.28],[side*2.8,-.28],[side*3.05,0]],trim+'75',.11)}}
   g.restore();
 }
 if(central&&detail){for(let j=0;j<4;j++){g.save();g.rotate((j+.5)*TAU/4);L([[-.42,-6.6],[0,-7.05],[.42,-6.6]],light+'99',.15);g.restore()}}
 paintLandmarkInlays(g,l.z,quality,central);
 g.restore();
}
function paintLandmarkInlays(g,z,quality,central){
 const [,light,dark,trim]=FIELD_ART[z],fine=quality!=='low';
 const L=(p,c=trim+'70',w=.12)=>artPath(g,p,c,w),E=(x,y,a,b,f,c)=>artEllipse(g,x,y,a,b,f,c,.10),B=(x,y,w,h,f,c)=>artRect(g,x,y,w,h,f,c,.08);
 // Corner inlays are intentionally low-contrast, clear of the facility centre.
 g.save();for(let j=0;j<4;j++){g.save();g.rotate((j+.5)*TAU/4);g.translate(0,-6.75);
 switch(z){
 case 0:L([[-.9,0],[0,-.42],[.9,0],[0,.42],[-.9,0]],light+'85');L([[0,-.42],[0,.42]]);break;
 case 1:E(0,0,.65,.65,null,trim+'80');L([[0,0],[.54,-.26]]);break;
 case 2:L([[-.82,.3],[-.3,-.2],[.12,.18],[.6,-.3]],light+'90',.18);break;
 case 3:for(let k=-1;k<=1;k++)B(k*.42-.10,-.33,.2,.66,trim+'74');break;
 case 4:L([[-.7,.22],[0,-.35],[.7,.22],[0,.08],[-.7,.22]],light+'78');break;
 case 5:B(-.65,-.35,1.3,.7,dark+'45',trim+'80');L([[-.36,0],[.36,0],[0,0],[0,-.24],[0,.24]]);break;
 case 6:for(let k=-1;k<=1;k++)L([[k*.38-.20,.28],[k*.38+.20,-.28]],trim+'90',.18);break;
 case 7:L([[-.75,.18],[-.25,-.3],[.12,.05],[.45,-.3],[.76,.16]],trim+'90',.16);break;
 case 8:for(let k=-1;k<=1;k++)E(k*.42,0,.27,.13,null,light+'75');break;
 case 9:L([[-.72,0],[0,-.5],[.72,0],[0,.5],[-.72,0]],trim+'80');E(0,0,.14,.14,light+'60');break;
 case 10:for(let k=1;k<=2;k++)L([[-.30*k,-.20*k],[.30*k,-.20*k],[.30*k,.20*k],[-.30*k,.20*k],[-.30*k,-.20*k]],trim+'80');break;
 case 11:for(let k=-1;k<=1;k++)B(k*.47-.19,-.27,.38,.54,dark+'50',light+'70');break;
 case 12:E(0,0,.62,.32,null,trim+'80');L([[-.30,0],[.30,0]]);break;
 case 13:for(const d of [-1,1])L([[-.75,d*.22],[.75,d*.22]],trim+'90');for(let k=-1;k<=1;k++)L([[k*.45,-.30],[k*.45,.30]],light+'62');break;
 case 14:L([[-.78,.14],[-.3,-.36],[.05,.18],[.4,-.2],[.78,.28]],trim+'a0',.16);break;
 case 15:for(let k=-1;k<=1;k++)L([[k*.45-.18,-.24],[k*.45+.18,.24]],trim+'9a',.16);break;
 }
 if(fine&&central){for(const d of [-1,1])B(d*.95-.065,-.065,.13,.13,light+'70')}
 g.restore()}g.restore();
}
// Origin art pass 2: floor decals do not imply physical obstacles.
const INTERIOR_ART=[
 ['snow','#9ebac6','thermal'],['stone','#92acc6','radar'],['rubble','#a6947d','repair'],['concrete','#b9b29a','armory'],
 ['forest','#9aaa7c','timber'],['lab','#83c1cb','sterile'],['metal','#c7a06b','assembly'],['power','#c7ba73','circuit'],
 ['wet','#8ab3a8','drain'],['stone','#aebd91','mosaic'],['plaza','#c4b48a','nexus'],['pave','#bd9c81','market'],
 ['grave','#aea5b3','memorial'],['rail','#9caab9','platform'],['rift','#b09aca','prism'],['quarantine','#c1a18d','containment']
];
function paintInteriorIdentity(g,b,q){
 const [mat,accent,motif]=INTERIOR_ART[b.z],dark=FIELD_ART[b.z][2],w=b.w,h=b.h,iw=w-3.2,ih=h-3.2;
 const R=(x,y,a,c,f,o)=>artRect(g,x,y,a,c,f,o,.085),L=(p,c,t=.11)=>artPath(g,p,c,t),E=(x,y,a,c,f,o)=>artEllipse(g,x,y,a,c,f,o,.11);
 g.save();g.beginPath();g.rect(-iw/2,-ih/2,iw,ih);g.clip();
 // Long quiet walkable strips, reserved crossing aisles and low contrast perimeter panels.
 R(-iw/2,-ih/2,iw,ih,dark+'36');R(-iw/2,-1.1,iw,2.2,accent+'15');R(-1.1,-ih/2,2.2,ih,accent+'15');
 for(const sy of [-1,1]){L([[-iw/2+.35,sy*(ih/2-.35)],[iw/2-.35,sy*(ih/2-.35)]],accent+'72');for(const sx of [-1,1]){const x=sx*(iw/2-1.1),y=sy*(ih/2-1.1);L([[x-sx*.8,y],[x,y],[x,y-sy*.8]],accent+'a0',.14)}}
 const rx=Math.min(2.8,iw*.22),ry=Math.min(2.5,ih*.22);
 switch(motif){
 case 'thermal':for(let k=-3;k<=3;k++)L([[-rx,k*.55],[rx,k*.55]],accent+'48');break;
 case 'radar':for(let n=1;n<=3;n++)E(0,0,rx*n/3,rx*n/3,null,accent+'59');L([[-rx,0],[rx,0],[0,0],[0,-rx]],accent+'70');break;
 case 'repair':for(let k=-2;k<=2;k++){L([[k*.8-.4,-ry],[k*.8+.35,-ry+.7]],accent+'65',.18);L([[k*.8-.4,ry-.7],[k*.8+.35,ry]],accent+'65',.18)}break;
 case 'armory':for(const sx of [-1,1])for(let k=-2;k<=2;k++)R(sx*rx-.24,k*.7-.12,.48,.24,accent+'60');break;
 case 'timber':for(let k=-2;k<=2;k++)L([[k*.7,-ry],[k*.7,ry]],accent+'45',.18);break;
 case 'sterile':R(-rx,-ry,rx*2,ry*2,accent+'18',accent+'72');R(-.3,-1.1,.6,2.2,accent+'66');R(-1.1,-.3,2.2,.6,accent+'66');break;
 case 'assembly':for(const sy of [-1,1]){R(-rx,sy*ry-.3,rx*2,.6,dark+'90',accent+'66');for(let k=-3;k<=3;k++)R(k*.7-.10,sy*ry-.22,.2,.44,accent+'a0')}break;
 case 'circuit':for(const sy of [-1,1])L([[-rx,sy*ry],[0,sy*ry],[0,sy*.8],[rx,sy*.8]],accent+'a0',.16);E(0,0,.5,.5,accent+'40',accent+'90');break;
 case 'drain':for(let k=-3;k<=3;k++)L([[-rx,k*.55],[rx,k*.55]],dark+'95',.17);L([[-rx,-ry],[rx,-ry],[rx,ry],[-rx,ry],[-rx,-ry]],accent+'88');break;
 case 'mosaic':for(let k=1;k<=3;k++){let r=rx*k/3;L([[0,-r],[r,0],[0,r],[-r,0],[0,-r]],accent+'60')}break;
 case 'nexus':for(let k=1;k<=3;k++)R(-rx*k/3,-ry*k/3,rx*2*k/3,ry*2*k/3,accent+'08',accent+'60');break;
 case 'market':for(let k=-2;k<=2;k++)R(k*.85-.3,-ry,.6,ry*2,accent+'24');break;
 case 'memorial':E(0,0,rx,ry,null,accent+'77');L([[-rx,0],[rx,0],[0,0],[0,-ry]],accent+'50');break;
 case 'platform':for(const sx of [-1,1]){L([[sx*rx,-ry],[sx*rx,ry]],accent+'a0',.15);for(let k=-3;k<=3;k++)R(sx*rx-.35,k*.6-.06,.7,.12,accent+'66')}break;
 case 'prism':for(let k=0;k<3;k++){let a=k*TAU/3;L([[0,0],[Math.cos(a)*rx,Math.sin(a)*ry]],accent+'a0',.16)}L([[rx,0],[-rx*.5,ry*.866],[-rx*.5,-ry*.866],[rx,0]],accent+'66');break;
 case 'containment':for(const sy of [-1,1])for(let k=-3;k<=3;k++)L([[k*.65-.2,sy*ry],[k*.65+.2,sy*(ry-.45)]],accent+'8a',.20);break;
 }
 if(q!=='low'){for(const sy of [-1,1])for(let x=-iw/2+1.6;x<iw/2-1.4;x+=2.8)R(x,sy*(ih/2-.58)-.08,.65,.16,accent+'53');}
 g.restore();
}
// Only real existing room collision rectangles are decorated as furniture.
function paintRoomFurniture(g,w,b,q){
 const [base,light,dark,trim]=FIELD_ART[b.z],a=w.w,h=w.h,motif=INTERIOR_ART[b.z][2],e=Math.min(.17,a*.1,h*.1);
 const R=(x,y,ww,hh,f,o)=>artRect(g,x,y,ww,hh,f,o,.08),L=(p,c,t=.1)=>artPath(g,p,c,t),E=(x,y,rx,ry,f,o)=>artEllipse(g,x,y,rx,ry,f,o,.08);
 g.save();g.translate(w.x,w.y);R(0,0,a,h,dark,light+'a0');R(e,e,a-2*e,h-2*e,base);R(e,e,a-2*e,.14,light);R(e,h-e-.13,a-2*e,.13,dark);
 if(['radar','sterile','circuit','prism','containment','thermal','nexus'].includes(motif)){
  R(a*.14,h*.18,a*.72,h*.42,'#192d36',trim+'aa');for(let i=0;i<3;i++)L([[a*.23+i*a*.17,h*.42],[a*.32+i*a*.17,h*.30]],trim+'a8');for(let i=0;i<4;i++)R(a*.18+i*a*.17,h*.72,a*.085,h*.10,i%2?trim:light);
 }else if(['timber','market','memorial','mosaic'].includes(motif)){
  R(a*.14,h*.18,a*.72,h*.64,base,trim+'8c');for(let i=1;i<4;i++)L([[a*i/4,h*.24],[a*i/4,h*.76]],dark+'a0');
 }else if(['assembly','platform','repair','armory'].includes(motif)){
  R(a*.12,h*.2,a*.76,h*.62,dark+'a0',trim+'aa');for(let i=1;i<5;i++)R(a*i/5-.06,h*.27,.12,h*.46,light+'a0');
 }else{for(let i=0;i<3;i++)E(a*(.22+.28*i),h*.5,a*.10,h*.22,trim+'80',dark)}
 // Inset bevel on actual solid furniture only, preserving its collision silhouette.
 const rim=Math.min(a,h)*.09;
 if(a> .7&&h>.7){L([[rim,h-rim],[a-rim,h-rim],[a-rim,rim]],'#101b24c0',Math.min(.13,rim));L([[rim,h-rim],[rim,rim],[a-rim,rim]],light+'b0',Math.min(.10,rim));
  if(q!=='low'){R(a*.16,h*.81,a*.68,h*.055,dark+'b0');R(a*.22,h*.82,a*.15,h*.032,trim+'b0')}}
 if(q!=='low')for(const x of [e+.08,a-e-.08])for(const y of [e+.08,h-e-.08])E(x,y,.055,.055,light,null);
 g.restore();
}
function paintFieldShoulders(g,z,q){
 const [,light,dark,trim,mat]=FIELD_ART[z],natural=[0,4,8,9,12,14].includes(z),rand=fieldSeed(z+29);
 g.save();for(const t of ROAD_OFFSETS)for(let dir=0;dir<2;dir++){g.save();if(dir){g.translate(REGION,0);g.rotate(Math.PI/2)}let w=t===SECTOR_CENTER?5.8:3.5;
  for(const sy of [-1,1]){const pts=[];for(let x=8;x<=REGION-8;x+=4){const y=t+sy*(w/2+.65+(natural?rand()*.42:.12));pts.push([x,y])}artPath(g,pts,natural?dark+'65':light+'45',.12);
   if(q!=='low')for(let x=13;x<REGION-13;x+=7){if(ROAD_OFFSETS.some(v=>Math.abs(x-v)<6))continue;const y=t+sy*(w/2+.52);if(natural){artPath(g,[[x-.6,y],[x,y+sy*.42],[x+.55,y]],light+'55',.10)}else{artRect(g,x-.45,y-.12,.9,.24,dark+'b0');artRect(g,x-.30,y-.05,.60,.10,trim+'76')}}
  }g.restore()}g.restore();
}
function rangeOutline(g,col,width){const dash=g.getLineDash();g.save();g.setLineDash([]);g.strokeStyle='#101a25d9';g.lineWidth=width+2;g.stroke();g.restore();g.setLineDash(dash);g.strokeStyle=col;g.lineWidth=width;g.stroke()}
function buildingArt(b){const [base,light,dark,trim,mat]=FIELD_ART[b.z],industrial=['metal','power','lab','rail','quarantine'].includes(mat);ctx.save();ctx.translate(b.cx,b.cy);let w=b.w,h=b.h;
 // All details remain floor paint; real walls/furniture are rendered separately.
 artRect(ctx,-w/2+1.2,-h/2+1.2,w-2.4,h-2.4,dark+'66');artRect(ctx,-w/2+1.45,-h/2+1.45,w-2.9,h-2.9,base+'aa',light+'80');
 let step=industrial?2.5:1.8;ctx.strokeStyle=light+'24';ctx.lineWidth=.08;ctx.beginPath();for(let x=-w/2+1.6;x<w/2-1.5;x+=step){ctx.moveTo(x,-h/2+1.6);ctx.lineTo(x,h/2-1.6)}for(let y=-h/2+1.6;y<h/2-1.5;y+=step){ctx.moveTo(-w/2+1.6,y);ctx.lineTo(w/2-1.6,y)}ctx.stroke();
 if(industrial){artRect(ctx,-w/2+1.45,-.8,w-2.9,1.6,trim+'16');artRect(ctx,-.8,-h/2+1.45,1.6,h-2.9,trim+'16');for(let sx of [-1,1])for(let sy of [-1,1]){let x=sx*(w/2-2),y=sy*(h/2-2);for(let i=0;i<3;i++)artRect(ctx,x-.55,y-.45+i*.36,1.1,.15,trim+'78')}}else{artRect(ctx,-w/2+2,-h/2+2,w-4,h-4,light+'10',trim+'44');artEllipse(ctx,0,0,Math.min(w,h)*.19,Math.min(w,h)*.19,null,trim+'44')}
 if(renderQuality!=='low'){for(let x of [-w/2+2.8,w/2-2.8])for(let y of [-h/2+2.8,h/2-2.8]){artRect(ctx,x-.45,y-.45,.9,.9,dark+'70',trim+'72');artRect(ctx,x-.18,y-.18,.36,.36,light+'88')}}
 paintInteriorIdentity(ctx,b,renderQuality);
 if(renderQuality!=='low'&&w>=8&&h>=8){ctx.save();const m=Math.min(w,h),n=Math.min(1.1,m*.085);for(const side of [-1,1]){const yy=side*(h/2-2.1);artPath(ctx,[[-n,yy-side*.22],[0,yy],[n,yy-side*.22]],trim+'68',.11);artRect(ctx,-n*.75,yy+side*.32-.055,n*1.5,.11,light+'55')}ctx.restore()}
 // Floor-level threshold/rail details, kept clear of actual door widths.
 ctx.save();ctx.beginPath();ctx.rect(-w/2+.1,-h/2+.1,w-.2,h-.2);ctx.clip();
 for(const d of b.doors||[]){const x=d.x-b.cx,y=d.y-b.cy,vertical=d.axis==='v',half=d.width/2;
  ctx.save();ctx.translate(x,y);if(!vertical)ctx.rotate(Math.PI/2);
  artRect(ctx,-.42,-half,.84,d.width,dark+'b0');artRect(ctx,-.30,-half,.60,d.width,light+'75');
  for(const side of [-1,1]){artRect(ctx,-.48,side*(half-.13)-.08,.96,.16,trim+'c0');if(renderQuality!=='low')artPath(ctx,[[side*.72,-.34],[side*.40,0],[side*.72,.34]],trim+'90',.11)}
  paintDoorSignal(ctx,d.width,trim);ctx.restore()
 }
 ctx.restore();ctx.fillStyle=trim+'d0';ctx.font='600 .65px system-ui';ctx.textAlign='center';ctx.fillText(String(b.z+1).padStart(2,'0')+' / '+b.layout.toUpperCase(),0,-h/2+2.7);ctx.restore();
}
function obstacleArt(w){const z=region({x:w.x+w.w/2,y:w.y+w.h/2}),[base,light,dark,trim,mat]=FIELD_ART[z],a=w.w,b=w.h;ctx.save();ctx.translate(w.x,w.y);let edge=Math.min(.42,a*.14,b*.14);artRect(ctx,0,0,a,b,dark,light+'88');artRect(ctx,edge,edge,a-2*edge,b-2*edge,base);artRect(ctx,edge,edge,a-2*edge,Math.min(edge,b*.16),light+'aa');artRect(ctx,a-edge,edge,edge,b-edge,dark+'bb');artRect(ctx,edge,b-edge,a-edge,edge,dark+'bb');
 if(renderQuality!=='low'&&a>1.15&&b>1.15){const inset=Math.min(.32,a*.20,b*.20);for(const sx of [inset,a-inset])for(const sy of [inset,b-inset]){artEllipse(ctx,sx,sy,.075,.075,dark,light+'90',.045)}if(['metal','power','lab','rail','quarantine'].includes(mat)){const ww=Math.min(a*.42,1.35),hh=Math.min(b*.18,.24);artRect(ctx,(a-ww)/2,b*.64,ww,hh,dark+'bb',trim+'66',.055)}}
 // Visible shape remains inside the exact collision rectangle; bevel and bolts indicate solid volume.
 if(a>.8&&b>.8){if(['snow','rubble','stone','rift','grave'].includes(mat)){artPath(ctx,[[edge,edge],[a*.55,edge],[a*.36,b*.55],[edge,b*.76]],null,.1,light+'66');artPath(ctx,[[a*.55,edge],[a*.36,b*.55],[a-edge,b-edge]],dark+'b0',.13);if(mat==='rift')artPath(ctx,[[a*.55,edge],[a*.36,b*.55],[a*.7,b*.7]],trim+'a0',.16)}else if(['forest','wet'].includes(mat)){for(let x=edge+.2;x<a-edge;x+=.8)artRect(ctx,x,edge+.1,.15,b-edge*2-.2,light+'75')}else{artRect(ctx,edge+.1,edge+.1,a-edge*2-.2,b-edge*2-.2,dark+'65',trim+'66');if(a>b){for(let x=edge+.4;x<a-edge;x+=.65)artRect(ctx,x,edge+.15,.13,b-2*edge-.3,light+'72')}else{for(let y=edge+.4;y<b-edge;y+=.65)artRect(ctx,edge+.15,y,a-2*edge-.3,.13,light+'72')}if(a>1.7&&b>1.7)artRect(ctx,a*.24,b*.23,a*.52,.19,trim+'bd')}}
 ctx.restore();
}
function coverArt(w){const z=region({x:w.x+w.w/2,y:w.y+w.h/2}),[base,light,dark,trim]=FIELD_ART[z],a=w.w,b=w.h;ctx.save();ctx.translate(w.x,w.y);if(w.cover==='fence'){// keep the fence visibly permeable
 const horizontal=a>b,L=horizontal?a:b;for(let i=.2;i<L;i+=1.1){if(horizontal)artRect(ctx,i,0,.17,b,light+'ba');else artRect(ctx,0,i,a,.17,light+'ba')}
 }else if(w.cover==='low'){const edge=Math.min(.16,a*.12,b*.12);artRect(ctx,edge,edge,a-2*edge,b-2*edge,base,light+'88');if(a>b){artRect(ctx,edge,edge,a-2*edge,.14,light);artRect(ctx,edge,b-edge-.13,a-2*edge,.13,dark+'a0')}else{artRect(ctx,edge,edge,.14,b-2*edge,light);artRect(ctx,a-edge-.13,edge,.13,b-2*edge,dark+'a0')}}
 else if(!w.bastion){const edge=Math.min(.22,a*.11,b*.11);artRect(ctx,edge,edge,a-2*edge,b-2*edge,'#66523e',trim+'aa');artRect(ctx,edge+.08,edge+.08,a-edge*2-.16,.19,'#c1a070');artRect(ctx,edge+.08,b-edge-.27,a-edge*2-.16,.19,'#302e2c');for(let k=1;k<4;k++)artRect(ctx,a*k/4-.055,edge+.3,.11,b-2*edge-.6,'#aa876155');artPath(ctx,[[edge+.1,edge+.1],[a-edge-.1,b-edge-.1]],'#d5ac77aa',.16);artPath(ctx,[[a-edge-.1,edge+.1],[edge+.1,b-edge-.1]],'#d5ac77aa',.16)}
 else{artRect(ctx,.12,.12,a-.24,b-.24,'#435961',sameTeam(me,w.owner)||w.owner===me?'#a8d8e4':'#d9ad98');if(a>b){for(let x=.35;x<a-.2;x+=.75)artRect(ctx,x,.22,.15,b-.44,'#8aa6ac')}else{for(let y=.35;y<b-.2;y+=.75)artRect(ctx,.22,y,a-.44,.15,'#8aa6ac')}}paintCoverSignal(ctx,w,a,b);ctx.restore()
}
function roomWallArt(w,b){const [,light,dark,trim]=FIELD_ART[b.z],a=w.w,h=w.h,edge=Math.min(.15,a*.12,h*.12);ctx.save();ctx.translate(w.x,w.y);artRect(ctx,0,0,a,h,dark,light+'aa');artRect(ctx,edge,edge,a-2*edge,h-2*edge,light+'70');if(a>=h){artRect(ctx,edge,edge,a-2*edge,.13,trim+'ba');artRect(ctx,edge,h-edge-.12,a-2*edge,.12,dark+'b0');if(renderQuality!=='low')for(let x=.8;x<a-.3;x+=2.3)artRect(ctx,x,edge,.1,h-edge*2,dark+'8a')}else{artRect(ctx,edge,edge,.13,h-2*edge,trim+'ba');artRect(ctx,a-edge-.12,edge,.12,h-2*edge,dark+'b0');if(renderQuality!=='low')for(let y=.8;y<h-.3;y+=2.3)artRect(ctx,edge,y,a-edge*2,.1,dark+'8a')}ctx.restore()}

// L5G END ART

'use strict';
// L5G BEGIN CACHE
// Origin static scene cache: per-object raster, bounded by pixel cost and per-frame creation.
const SCENE_CACHE=new Map(),MAP_BASE_CACHE=new Map();
const SCENE_PIXEL_LIMIT=2400000,SCENE_ENTRY_LIMIT=180;
let scenePixels=0,sceneBuildLeft=0,sceneHits=0,sceneMisses=0,sceneDraws=0,recentRenderCost=0;
function clearSceneCache(){SCENE_CACHE.clear();MAP_BASE_CACHE.clear();scenePixels=0;sceneHits=sceneMisses=sceneDraws=0}
function beginSceneCacheFrame(){sceneBuildLeft=renderQuality==='low'?1:renderQuality==='high'?4:3;if(document.body.dataset.touch==='true'&&recentRenderCost>10)sceneBuildLeft=recentRenderCost>17?0:1}
function sceneRate(){const px=scale*qualityScale(view.w,view.h,devicePixelRatio);return px<=9?8:px<=17?16:renderQuality==='low'?16:renderQuality==='high'?32:24}
function rectVisible(x,y,w,h,pad=0){return x+w+pad>=cam.x-view.w/scale/2&&x-pad<=cam.x+view.w/scale/2&&y+h+pad>=cam.y-view.h/scale/2&&y-pad<=cam.y+view.h/scale/2}
function visibleBinObjects(bins,pad=0){if(!bins)return null;const hw=view.w/scale/2+pad,hh=view.h/scale/2+pad,out=new Set();
 for(let y=clamp(Math.floor((cam.y-hh)/16),0,BINS-1);y<=clamp(Math.floor((cam.y+hh)/16),0,BINS-1);y++)
 for(let x=clamp(Math.floor((cam.x-hw)/16),0,BINS-1);x<=clamp(Math.floor((cam.x+hw)/16),0,BINS-1);x++)for(const v of bins[y*BINS+x])out.add(v);return out}
function cachedSceneObject(obj,paint,x,y,w,h){
 const rate=sceneRate(),key=renderQuality+':'+rate,old=SCENE_CACHE.get(obj);
 if(old&&old.key===key){SCENE_CACHE.delete(obj);SCENE_CACHE.set(obj,old);sceneHits++;ctx.drawImage(old.cv,x,y,w,h);return}
 sceneMisses++;const cw=Math.ceil(w*rate),ch=Math.ceil(h*rate),cost=cw*ch;
 // Large objects, first-entry churn and allocation failures use the original vector path.
 if(sceneBuildLeft<=0||cw>1024||ch>1024||cost>SCENE_PIXEL_LIMIT/3||cw<1||ch<1){paint(obj);return}
 sceneBuildLeft--;const cv=document.createElement('canvas');cv.width=cw;cv.height=ch;const gc=cv.getContext('2d');if(!gc){paint(obj);return}
 const original=ctx;try{ctx=gc;gc.scale(cw/w,ch/h);gc.translate(-x,-y);paint(obj)}finally{ctx=original}
 if(old){scenePixels-=old.cost;SCENE_CACHE.delete(obj)}
 while(SCENE_CACHE.size&&(scenePixels+cost>SCENE_PIXEL_LIMIT||SCENE_CACHE.size>=SCENE_ENTRY_LIMIT)){const k=SCENE_CACHE.keys().next().value;scenePixels-=SCENE_CACHE.get(k).cost;SCENE_CACHE.delete(k)}
 SCENE_CACHE.set(obj,{key,cv,cost});scenePixels+=cost;sceneDraws++;ctx.drawImage(cv,x,y,w,h)
}
function drawStaticRect(obj,paint,pad=1){cachedSceneObject(obj,paint,obj.x-pad,obj.y-pad,obj.w+2*pad,obj.h+2*pad)}
function drawStaticLandmark(l){const r=l.r+1;cachedSceneObject(l,drawLandmark,l.x-r,l.y-r,2*r,2*r)}
function drawStaticCanopy(t){const r=t.r*1.4+.3;cachedSceneObject(t,drawCanopy,t.x-r,t.y-r,2*r,2*r)}
function drawRoads(){for(let i=0;i<16;i++){let x=i%4*REGION,y=Math.floor(i/4)*REGION;if(!onScreen(x+SECTOR_CENTER,y+SECTOR_CENTER,SECTOR_CENTER+5))continue;let natural=[0,4,8,9,12,14].includes(i);for(let t of ROAD_OFFSETS){let major=t===SECTOR_CENTER;ctx.lineCap='butt';for(let pass=0;pass<2;pass++){ctx.strokeStyle=pass===0?'#19262b55':natural?'#b8b7a430':'#8f94923d';ctx.lineWidth=(major?5.5:3.2)+(pass===0?.8:0);ctx.beginPath();ctx.moveTo(x+8,y+t);ctx.lineTo(x+REGION-8,y+t);ctx.moveTo(x+t,y+8);ctx.lineTo(x+t,y+REGION-8);ctx.stroke()}if(major&&!natural){ctx.strokeStyle='#d0c7a14a';ctx.lineWidth=.09;ctx.setLineDash([1.2,1.8]);ctx.beginPath();ctx.moveTo(x+8,y+t);ctx.lineTo(x+REGION-8,y+t);ctx.moveTo(x+t,y+8);ctx.lineTo(x+t,y+REGION-8);ctx.stroke();ctx.setLineDash([])}}}}
function drawGate(g){const v=g.axis==='v',L=g.width,style=EDGE_STYLE[g.kind]||EDGE_STYLE.lab;ctx.save();ctx.translate(g.x,g.y);if(!v)ctx.rotate(Math.PI/2);
 artRect(ctx,-5,-L/2,10,L,'#494d4d',style[1]+'b0');artRect(ctx,-4.6,-L/2+.24,9.2,L-.48,style[0]);for(const sy of [-1,1]){artRect(ctx,-4.8,sy*(L/2-.4)-.15,9.6,.3,style[1]);for(let x=-4.4;x<4.5;x+=1.25)artRect(ctx,x,sy*(L/2-.72)-.10,.55,.20,'#d0c49a99')}
 if(g.kind==='water'){for(let x=-4;x<4.5;x+=.85)artRect(ctx,x,-L/2+.75,.12,L-1.5,'#a0b6b063')}
 else{const c=g.role==='주'?'#cfc08f':'#9ab5ad';for(const sx of [-1,1])artPath(ctx,[[sx*2.7,-.85],[sx*3.7,0],[sx*2.7,.85]],c+'bc',.16)}
 for(const sx of [-1,1]){const dest=sx<0?g.a:g.b,trim=FIELD_ART[dest][3];ctx.save();ctx.translate(sx*2.2,-L/2+1.05);artRect(ctx,-1.65,-.58,3.3,1.16,'#19262de0',trim+'b0',.10);ctx.fillStyle=trim;ctx.font='700 .62px system-ui';ctx.textAlign='center';ctx.fillText(String(dest+1).padStart(2,'0')+' '+(g.role==='주'?'M':g.role==='비상'?'E':'S'),0,.22);ctx.restore()}
 ctx.restore()}
function drawEdge(w){let [base,top]=EDGE_STYLE[w.kind]||['#32424d','#a0b9bf'];ctx.fillStyle=base;ctx.fillRect(w.x,w.y,w.w,w.h);ctx.strokeStyle=top;ctx.lineWidth=.28;ctx.strokeRect(w.x+.2,w.y+.2,w.w-.4,w.h-.4);ctx.fillStyle=top+'44';if(w.w>w.h){ctx.fillRect(w.x,w.y+.8,w.w,.8);ctx.fillRect(w.x,w.y+w.h-1.6,w.w,.8)}else{ctx.fillRect(w.x+.8,w.y,.8,w.h);ctx.fillRect(w.x+w.w-1.6,w.y,.8,w.h)}}
function drawGroundDetails(){let minX=Math.max(0,Math.floor((cam.x-view.w/scale/2-3)/3)),maxX=Math.min(W/3,Math.ceil((cam.x+view.w/scale/2+3)/3)),minY=Math.max(0,Math.floor((cam.y-view.h/scale/2-3)/3)),maxY=Math.min(W/3,Math.ceil((cam.y+view.h/scale/2+3)/3));for(let y=minY;y<maxY;y++)for(let x=minX;x<maxX;x++){let v=((x*73856093)^(y*19349663))>>>0,px=x*3+(v%19)/10,py=y*3+((v>>>7)%19)/10,z=region({x:px,y:py});ctx.fillStyle=v%3===0?'#c5d6ba20':'#15232a25';ctx.fillRect(px,py,.18+(v%7)*.1,.08+(v%4)*.07);if(v%4!==0)continue;ctx.lineWidth=.07;ctx.strokeStyle='#d1d5c525';ctx.beginPath();
if(z===0){ctx.moveTo(px-.8,py+.2);ctx.lineTo(px+.3,py);ctx.lineTo(px+1.05,py+.12)}
else if(z===8){ctx.moveTo(px-.7,py);ctx.quadraticCurveTo(px,py-.3,px+.8,py)}
else if(z===4||z===9||z===12){ctx.moveTo(px-.25,py+.1);ctx.lineTo(px,py-.45);ctx.lineTo(px+.13,py+.1);ctx.moveTo(px,py-.15);ctx.lineTo(px+.4,py-.36)}
else if(z===5||z===6||z===7||z===13){ctx.moveTo(px-.7,py-.7);ctx.lineTo(px+.7,py-.7);ctx.lineTo(px+.7,py+.7)}
else if(z===14){ctx.moveTo(px-.5,py+.6);ctx.lineTo(px+.1,py-.6);ctx.lineTo(px+.4,py+.2)}
else{ctx.moveTo(px-.55,py-.35);ctx.lineTo(px+.15,py+.1);ctx.lineTo(px+.65,py-.2)}
ctx.stroke()}}
function drawCanopy(t){let r=t.r,z=region(t),palette=({ice:['#465a5e','#728285','#9aaba9'],water:['#324b42','#4b6551','#70866b'],grave:['#363d3a','#505a4f','#72786b'],rift:['#443c50','#60546b','#827087']}[t.kind]||['#2d4033','#465d43','#6b805e']);ctx.save();ctx.translate(t.x,t.y);ctx.fillStyle='#101b1b55';ctx.beginPath();ctx.ellipse(r*.25,r*.27,r*1.03,r*.8,0,0,TAU);ctx.fill();let seed=((Math.floor(t.x*100)*73856093)^(Math.floor(t.y*100)*19349663))>>>0;for(let layer=0;layer<(r*sceneRate()<20?2:3);layer++){ctx.beginPath();let rr=r*(1-layer*.23);for(let j=0;j<12;j++){let a=j*TAU/12,variation=.79+(((seed>>>(j%20))&7)/7)*.21,x=Math.cos(a)*rr*variation-layer*r*.07,y=Math.sin(a)*rr*variation-layer*r*.07;j?ctx.lineTo(x,y):ctx.moveTo(x,y)}ctx.closePath();ctx.fillStyle=palette[layer];ctx.fill();if(layer===0){ctx.strokeStyle='#24312a8a';ctx.lineWidth=.07;ctx.stroke()}}if(renderQuality!=='low'&&r*sceneRate()>=20){const pale=palette[2],shade=palette[0];for(let j=0;j<5;j++){let a=j*TAU/5+(seed%37)*.07,x=Math.cos(a)*r*.55,y=Math.sin(a)*r*.55;artEllipse(ctx,x,y,r*.20,r*.13,pale+'6a',null,.1,a);artPath(ctx,[[x*.42,y*.42],[x,y]],shade+'a0',.07)}if(t.kind==='ice'||t.kind==='rift')artPath(ctx,[[-r*.45,-r*.2],[0,-r*.56],[r*.38,-r*.2]],pale+'b0',.10)}ctx.restore()}
function paintMapBase(g,cv,s){for(let i=0;i<16;i++){g.fillStyle=terrain[i];g.fillRect(i%4*REGION*s,Math.floor(i/4)*REGION*s,REGION*s,REGION*s);g.strokeStyle='#78858a55';g.strokeRect(i%4*REGION*s,Math.floor(i/4)*REGION*s,REGION*s,REGION*s);if(cv.width>=512){g.fillStyle='#e2edf1';g.font='11px system-ui';g.textAlign='center';g.fillText(zones[i],(i%4+.5)*REGION*s,(Math.floor(i/4)+.5)*REGION*s)}}
for(let b of buildings){g.fillStyle=b.mat[1]+'66';g.fillRect(b.x*s,b.y*s,b.w*s,b.h*s)}g.fillStyle='#101921';for(let w of walls)if(!w.destroyed&&!w.bastion&&w.cover!=='crate')g.fillRect(w.x*s,w.y*s,w.w*s,w.h*s);}
function drawMap(cv){let g=cv.getContext('2d'),s=cv.width/W;g.clearRect(0,0,cv.width,cv.height);const key=cv.width+'x'+cv.height;let base=MAP_BASE_CACHE.get(key);
 if(!base){base=document.createElement('canvas');base.width=cv.width;base.height=cv.height;let gc=base.getContext('2d');if(gc){paintMapBase(gc,base,s);if(MAP_BASE_CACHE.size>=2)MAP_BASE_CACHE.delete(MAP_BASE_CACHE.keys().next().value);MAP_BASE_CACHE.set(key,base)}else base=null}
 if(base)g.drawImage(base,0,0);else paintMapBase(g,cv,s);
 g.fillStyle='#101921';for(let w of walls)if(!w.destroyed&&(w.cover==='crate'||w.bastion)&&(!w.bastion||bastionWallVisible(me,w)))g.fillRect(w.x*s,w.y*s,w.w*s,w.h*s);
mapFog(g,s);for(let a of gates){g.fillStyle=a.role==='주'?'#e5d7a3':'#a7c2ab';let z=cv.width>=512?2.2:1.3;g.fillRect(a.x*s-z,a.y*s-z,z*2,z*2)}g.strokeStyle='#a4e8b9';g.lineWidth=2;g.beginPath();g.arc(circle.x*s,circle.y*s,circle.r*s,0,TAU);g.stroke();drawNextZone(g,s);for(let r of resources)if(r.kind==='obj'&&supplyAvailable(r)){g.fillStyle='#e9c674';g.save();g.translate(r.x*s,r.y*s);g.rotate(Math.PI/4);g.fillRect(-3,-3,6,6);g.restore()}
for(let p of players)if(p.alive&&(p===me||visibleSet().has(p.id))){g.fillStyle=p===me?VISUAL_COLORS.self:sameTeam(me,p)?'#85d7ff':VISUAL_COLORS.enemy;g.beginPath();g.arc(p.x*s,p.y*s,p===me?4:3,0,TAU);g.fill()}for(let q of summons)if(q.alive&&teamGroundSight(me,q)){g.fillStyle=q.owner===me||sameTeam(me,q.owner)?'#a4d1c3':'#e0a094';g.fillRect(q.x*s-2,q.y*s-2,4,4)}drawKnownTrapMap(g,s);drawFacilityMap(g,s);drawFieldEventMap(g,s);drawIntelMap(g,s);drawMapGoal(g,s);drawMapTeam(g,s);g.strokeStyle='#eaf3f5aa';g.strokeRect((cam.x-view.w/scale/2)*s,(cam.y-view.h/scale/2)*s,view.w/scale*s,view.h/scale*s)}
// L5G END CACHE

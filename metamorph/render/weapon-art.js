'use strict';
// L5 BEGIN WEAPON ART
// Arrow art shares exact shaft and head geometry between nocked and in-flight states.
function arrowArt(g,tip,length,c){
 const tail=tip-length,head=length*.18,fletch=length*.20;
 g.save();g.lineCap='butt';g.lineJoin='bevel';g.strokeStyle='#bec8ca';g.lineWidth=Math.max(.65,length*.055);g.beginPath();g.moveTo(tail,0);g.lineTo(tip-head*.72,0);g.stroke();
 g.fillStyle=c;g.beginPath();g.moveTo(tail,0);g.lineTo(tail-length*.025,-length*.11);g.lineTo(tail+fletch,-length*.045);g.lineTo(tail+fletch,0);g.lineTo(tail+fletch,length*.045);g.lineTo(tail-length*.025,length*.11);g.closePath();g.fill();
 g.fillStyle='#f5f2df';g.beginPath();g.moveTo(tip,0);g.lineTo(tip-head,-length*.09);g.lineTo(tip-head*.76,0);g.lineTo(tip-head,length*.09);g.closePath();g.fill();g.restore();
}
// Unique weapon models share the simulation anchors, never a common silhouette.
// Gun receiver/barrel stay opaque and full-width; asymmetric parts project
// continuously to the upper/lower side rather than flipping the entire image.
function wave10WeaponDetail(g,char,c,m,P,L,R,D){
 const dark='#202c38',steel='#aabdc7',hot='#f3fbff',q=clamp(m?.charge||0,0,1),v=clamp(m?.passive?.value||0,0,1),e=clamp(m?.special?.pulse||0,0,1);
 if(char===36){P([[-10,-3],[-7,-6],[-1,-7],[5,-8],[9,-5],[10,-2],[10,2],[9,5],[5,8],[-1,7],[-7,6],[-10,3]],dark);P([[-6,-5],[1,-6],[5,-5],[5,5],[1,6],[-6,5]],'#80584b');for(const d of [-1,1]){P([[0,d*4],[5,d*5],[9,d*4],[9,d*1.6],[3,d*2]],steel);L([[2,d*4],[7,d*3]],hot,.7);R(-6,d*4-.7,5,1.4,'#5d717c')}for(let j=0;j<3;j++){R(5,-3.5+j*3,4,1.5,'#713e34');R(5,-3.4+j*3,4*Math.max(.20,v,q),1.25,c,null)}D(-2,0,2.5,dark);D(-2,0,1.5,c);if(e>.01)for(const d of [-1,1])L([[5,d*6],[8+e*3,d*6],[10+e*4,d*2]],hot,1.1);return true}
 if(char===37){P([[-20,-3],[-15,-4],[-9,-2],[-7,-4],[5,-4],[10,-2],[23,-1.5],[25,-1],[25,1],[10,1.5],[5,4],[0,4],[-2,7],[-6,7],[-6,3],[-11,2],[-19,3]],dark);P([[-12,-2.5],[-6,-3.5],[6,-3.5],[9,-1.5],[5,3],[-10,3]],'#c4d9d7');R(-5,-2.3,8,3.9,'#193d42');R(-4,-1.6,6.5*(.30+.70*Math.max(v,q)),2.5,c,null);for(let x=-3;x<3;x+=2)L([[x,-1.4],[x,1]],hot,.4);R(8,-1.2,15,2.4,steel);R(23,-2,2,4,dark);R(-8,-6.5,9,2.3,dark);L([[-6,-5.4],[0,-5.4]],c,1);P([[-5,4],[-1,4],[-2,8],[-6,8]],'#5d7880');L([[10,-.6],[22,-.6]],hot,.6);return true}
 if(char===38){P([[-20,-3],[-13,-5],[-6,-3],[-4,-5],[4,-5],[10,-3],[24,-3],[25,-2],[25,2],[24,3],[10,3],[4,5],[-2,5],[-4,7],[-8,7],[-7,3],[-15,3],[-20,2]],dark);P([[-10,-2.5],[-5,-4],[6,-4],[10,0],[6,4],[-5,4]],'#586d9d');D(0,0,3.7,dark);D(0,0,2.7,c);D(0,0,1.25,hot);for(const d of [-1,1]){P([[5,d*2],[10,d*4],[23,d*4],[25,d*2],[23,d*1.6],[10,d*1.6]],steel);L([[9,d*2.6],[23,d*2.6]],c,1+q);for(let x=12;x<=21;x+=3)L([[x,d*1.8],[x,d*3.7]],dark,.8)}R(23,-1,2,2,'#283c59');L([[23,0],[25,0]],hot,1);return true}
 if(char===39){P([[-15,-1.8],[-4,-2],[-2,-1],[-2,1],[-4,2],[-15,1.8]],dark);for(let x=-13;x<-5;x+=2)L([[x,-1.6],[x+1,1.6]],'#927ca7',.7);P([[-4,-5],[-1,-2],[3,-3],[2,0],[3,3],[-1,2],[-4,5],[-6,0]],steel);P([[1,-4],[7,-5],[19,0],[12,3],[5,5],[1,3]],'#634875');P([[2,-3],[7,-4],[19,0],[8,-.2]],'#b18bd1');L([[2,-3],[7,-4],[19,0],[12,3]],hot,.9);L([[3,1],[9,1.6],[16,.6]],c,1.4);D(-1,0,1.5,c);if(e>.01)L([[4,-5],[10,-6-e*2],[19,0]],c,1.25);return true}return false
}
function uniqueWeaponArt(g,char,style,c,action,nocked,side,motion=null){
 const P=(pts,fill,stroke='#101923',w=1.05)=>{g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath();if(fill){g.fillStyle=fill;g.fill()}if(stroke){g.strokeStyle=stroke;g.lineWidth=w;g.stroke()}};
 const L=(pts,col,w=1.05)=>{g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.strokeStyle=col;g.lineWidth=w;g.stroke()};
 const R=(x,y,w,h,col,edge='#101923')=>P([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],col,edge);
 const D=(x,y,r,col,stroke='#101923')=>{g.beginPath();g.arc(x,y,r,0,TAU);g.fillStyle=col;g.fill();if(stroke){g.strokeStyle=stroke;g.lineWidth=.7;g.stroke()}};
 const hot='#edf6f3',steel='#c3d2d6',dark='#374956',metal='#788b96';
 const q=motion?.charge||0,kick=motion?.impact||0,trigger=motion?.active||false,passive=motion?.passive;
 if(char>=36&&char<=39){return wave10WeaponDetail(g,char,c,motion,P,L,R,D)}
 if(char===32){P([[-12,-3],[-6,-4],[1,-3],[3,-2],[3,3],[-5,3],[-8,5],[-12,3]],dark);R(-12,-2,4,4,metal);R(-8,3,3.6,6,metal);P([[-2,-5],[5,-6],[9,-4],[9,4],[5,6],[-2,5]],'#69543c');D(2,0,4,metal);D(2,0,2.8,dark);D(2,0,1.35,c);for(let j=0;j<3;j++){const y=-2.6+j*2.6;R(5,y-.65,9,1.3,steel);R(10,y-.55,1.4,1.1,dark)}R(12.7,-3.7,1.3,7.4,metal);R(-4,-4.7,4,1.6,steel);for(let j=0;j<4;j++)L([[.1,-3+j*1.8],[3,-3+j*1.8]],hot,.6);L([[-10,-1],[-6,-1]],c,.9);return true}
 if(char===33){R(-16,-1.65,34,3.3,metal);for(let j=0;j<6;j++)R(-14+j*1.8,-1.8,.75,3.6,dark);P([[10,-4],[13,-7],[19,-9],[23,-5],[23,5],[19,9],[13,7],[10,4]],dark);P([[13,-6],[18,-8],[22,-4],[22,4],[18,8],[13,6],[11,0]],metal);D(18,0,4.5+q*.9,dark);D(18,0,2.9+q*.8,c);D(18,0,1.25,hot);for(const d of [-1,1]){P([[12,d*3],[15,d*6.8],[20,d*7.2],[22,d*4.4],[19,d*3.4]],steel);L([[15,d*6.2],[19,d*6.5]],hot,.7)}return true}
 if(char===34){P([[-11,4],[-8,-3],[-3,-6],[2,-3],[1,7],[-10,9]],dark);for(let j=0;j<3;j++){const x=-8+j*3.1+q*j*1.6,y=-5+j*1.3-q*j*1.4;P([[x,y],[x+8,y-2],[x+11,y+6],[x+3,y+8]],j===2?'#65568b':'#34334f');L([[x+1,y+1],[x+7,y-.5],[x+9,y+5],[x+3,y+6]],j===2?c:metal,.65);P([[x+5,y+.2],[x+7,y+2.6],[x+5,y+5],[x+3,y+2.6]],j===2?hot:c,null);D(x+1.7,y+.4,.45,hot,null)}return true}
 if(char===35){R(-18,-1.3,31,2.6,metal);for(let j=0;j<4;j++)R(-11+j*1.7,-1.5,.8,3,dark);P([[9,-3],[13,-5],[16,-9],[19,-8],[23,0],[19,8],[16,9],[13,5],[9,3]],dark);for(const d of [-1,1]){P([[11,d*2],[16,d*7],[19,d*6],[21,d*1],[17,d*2],[15,d*4]],steel);L([[13,d*3],[16,d*6],[19,d*3]],c,1)}P([[15,0],[18,-3.8-q],[22,0],[18,3.8+q]],c);D(18,0,1.4,hot);R(-18,-1.8,3,3.6,dark);return true}
 const grip=(x,y)=>{D(x,y,.85,'#84949a');};
 const facet=(pts,col)=>P(pts,col,null);
 const proj=pts=>pts.map(([x,y])=>[x,y*side]),G=(pts,col)=>{
 // Reflect the entire polygon, not just its centre. At an edge-on angle
 // a narrow solid section remains, with no cross-fade or opacity pop.
 const cy=pts.reduce((n,p)=>n+p[1],0)/pts.length,fade=1-Math.abs(side);
 if(fade>.001){const xs=pts.map(p=>p[0]),lo=Math.min(...xs),hi=Math.max(...xs),y=cy*side,w=.85*fade;
 P([[lo,y-w],[hi,y-w],[hi,y+w],[lo,y+w]],col,null)}
 P(proj(pts),col);
 },GL=(pts,col,w)=>L(proj(pts),col,w);
 const gun=(receiver,stock,tip,finish)=>{
  G(stock,finish);G(receiver,finish);
  R(8,-1.85,tip-8,3.7,dark);L([[9,0],[tip-.8,0]],steel,.75);
  R(tip-2,-2.35,2,4.7,metal);L([[tip,-1.6],[tip,1.6]],'#99adb0',.65);
 };
 switch(char){
 case 0: // asymmetric split-edge sword
  R(-15,-1.8,10,3.6,dark);for(let k=0;k<3;k++)L([[-13+k*2,-1.5],[-12+k*2,1.5]],metal,.65);
  P([[-6,-5.7],[-3,-4.9],[-1,4.8],[-5,6.1]],metal);P([[-4,-3.6],[8,-4.6],[13,-3],[19,0],[8,3.4],[-4,2.9]],steel);facet([[-4,-3.6],[8,-4.6],[13,-3],[19,0],[1,-.7]],hot);L([[-3,.3],[3,-1],[7,.6],[11,-.7],[17,0]],c,1.15);P([[0,.2],[7,1.4],[15,.6],[8,2.6],[0,1.8]],'#697d87');L([[1,1.1],[7,2],[13,.9]],hot,.55);D(-4,-.3,1.25,c);if(trigger){L([[-3,-.6],[2+q*13,-1.0]],hot,.65+q*.55);R(-6,-2-q*.9,2,4+q*1.8,metal)}break;
 case 1: // thick brass chronicle with gear dial
  P([[-11,-7.5],[8,-8],[12,-5.8],[12,7.5],[-8,8.4],[-11,6]],'#6d5c48');R(-8,-5.7,17,11.5,'#34323c');R(-10,-6,2,12,'#ad9067');for(let k=0;k<3;k++)L([[9,-3+k*3],[11,-3+k*3]],'#d3c29b',.55);D(0,-.4,4.2,'#69593f');D(0,-.4,3,'#27323d');for(let k=0;k<8;k++){let a=k*TAU/8;L([[Math.cos(a)*3,Math.sin(a)*3-.4],[Math.cos(a)*2.4,Math.sin(a)*2.4-.4]],c,.65)}{const a=q*2.4+kick*.8;L([[Math.sin(a)*2.3,-.4-Math.cos(a)*2.3],[0,-.4],[Math.cos(a)*1.7,.5+Math.sin(a)*1.7]],hot,.9);if(trigger){for(let j=0;j<3;j++)P([[1+j*1.9,-5.5],[2+j*1.9,-5.5-q*1.25],[4+j*1.3,4.4],[2+j*1.9,5.2]],'#cab998',null)}}for(const x of [-7,7])for(const y of [-5,5]){D(x,y,.8,'#c9ae75');L([[x-1,y],[x+1,y]],hot,.45)}grip(-10,7);break;
 case 2: // ivory prism scepter
  // Tall ivory stem and a compact crown, no claw or ring.
  P([[-19,-1.45],[10,-1.2],[10,1.2],[-19,1.45]],'#d1dbd5');R(-12,-2.2,7,4.4,'#8ca5a0');L([[-17,-.5],[8,-.5]],hot,.6);
  P([[8,-2],[12,-4],[16,-3],[19,-2],[22,0],[19,2],[16,3],[12,4],[8,2]],'#dce8dc');P([[10,-2.4],[14,-5],[16,-2.5],[14,0]],'#b2c6bf');P([[10,2.4],[14,5],[16,2.5],[14,0]],'#b2c6bf');
  P([[15,-2.8],[22,0],[15,2.8],[13,0]],c);D(17,0,trigger?1.2+q:1,hot);if(trigger)for(const d of [-1,1]){P([[10,d*2],[14,d*(4+q*3)],[20,d*(2+q*2)],[16,d*1.3]],'#e4eee5');L([[14,d*(4+q*3)],[20,d*(2+q*2)]],c,1.2)}for(const x of [-15,-10,-6,5]){R(x,-1.65,1.0,3.3,'#798f8c');L([[x,-1],[x+.7,-1]],hot,.45)}L([[13,0],[16,-1.3],[20,0]],hot,.65);grip(-8,0);break;
 case 3: // chemical injector: twin pressure chambers, short barrel
  // Bulky short injector with a vertical canister rather than a rifle silhouette.
  G([[-12,-3],[-9,-5],[1,-5],[6,-3],[7,3],[1,5],[-12,4]],'#526e51');G([[-10,2],[-4,2],[-5,8],[-9,8]],dark);
  G([[-6,-5],[-5,-8],[4,-8],[6,-5],[3,-3],[-4,-3]],'#263a33');G([[-4,-7],[3,-7],[4,-5],[-4,-5]],'#a3c878');D(-.5,-5.8*side,1.4,c);
  R(5,-3,7,6,'#6d8569');R(11,-2,3,4,dark);L([[12,-1],[14,-1]],hot,.7);GL([[-8,0],[-3,0],[1,2],[5,2]],c,1.2);if(trigger){D(-.5,-5.8*side,1+q*.7,c);R(10,-2.2,3+q*3,4.4,metal);L([[10,0],[13+q*3,0]],hot,1.2)}for(const x of [-7,-3,1]){G([[x,-2],[x+1.7,-2],[x+1.7,.8],[x,.8]],'#243932');GL([[x+.3,-1.6],[x+.3+q,0]],c,.7)}R(7,-2.5,1.2,5,'#344b3d');grip(-7,5*side);break;
 case 4: // precision optical carbine: long rails and raised sensor
  // Slim skeletal carbine with a raised rangefinder and cut-out stock.
  G([[-14,-3],[-11,-4],[-7,-2],[-7,2],[-11,4],[-14,3]],'#6f8b9d');G([[-12,-1.6],[-10,-2],[-8,-.7],[-8,.7],[-10,2],[-12,1.6]],'#18242b');
  G([[-8,-2.7],[1,-3.2],[5,-2.4],[5,2.4],[-8,2.8]],'#a8bdc8');G([[-9,2],[-4,2],[-5,7],[-9,7]],dark);
  G([[-2,-3],[-2,-6.8],[4,-6.8],[7,-4.3],[4,-3]],'#516e84');D(4.6,-4.9*side,1.45,c);GL([[-1,-5.7],[3,-5.7]],hot,.7);
  R(5,-1.45,9,2.9,'#435963');R(12,-2,2,4,metal);L([[6,0],[14,0]],c,1.15);if(trigger)GL([[0,-5.7],[3+q,-5.7]],hot,1.2);G([[-3,-4.1],[-2,-4.8],[3,-4.8],[4,-4.1]],dark);for(let j=0;j<3;j++)R(-2+j*1.6,-4.6,.85,1.1,trigger&&j<=Math.floor(q*3)?hot:c,null);R(5,-2.1,1.1,4.2,steel);grip(-7,5*side);break;
 case 5: // six-sided layered shield
  P([[-12,-10],[-7,-14],[9,-14],[16,-8],[16,8],[9,14],[-7,14],[-12,10]],'#53636d');P([[-8,-9],[-3,-11],[8,-11],[13,-6],[13,6],[8,11],[-3,11],[-8,9]],'#89999d');P([[-5,-7],[6,-9],[10,-4],[10,4],[6,9],[-5,7]],dark);P([[0,-4],[5,-5],[8,0],[5,5],[0,4]],c);for(const y of [-9,9]){L([[-5,y],[5,y]],hot,.75);D(9,y*.75,1,metal)}if(trigger){for(const d of [-1,1])P([[-6,d*9],[7,d*9],[11,d*(9+q*2.4)],[-4,d*(10+q*2)]],steel);D(5,0,1.15+q*1.55,hot)}for(const d of [-1,1]){P([[-8,d*6],[-4,d*9],[2,d*9],[0,d*6]],dark);L([[-7,d*6],[-3,d*(7.1+q*.7)],[1,d*7]],trigger?hot:c,1.1)}grip(-9,0);break;
 case 6: // black forge blade with a segmented thermal channel
  R(-17,-2.1,11,4.2,'#302c2c');P([[-7,-6],[-3,-7],[-1,6],[-7,7]],'#74523e');
  P([[-4,-4],[1,-6],[8,-5.7],[15,-4.7],[23,0],[15,3],[6,4.6],[-4,4.6]],'#465159');facet([[1,-6],[8,-5.7],[15,-4.7],[23,0],[1,-.6]],'#a6b1b0');
  L([[0,-.5],[4,-2],[7,.2],[11,-1.3],[16,0],[20,0]],c,1.65);for(let i=0;i<3;i++)R(1+i*4,1.6,2,1.6,'#e6a65f',null);if(trigger)for(let i=0;i<4;i++)R(i*4,-.55,2.5,.7+q,hot,null);for(let j=0;j<3;j++){const x=1+j*4;P([[x,2.8],[x+2.6,2.8],[x+1.8,3.8],[x+.2,3.8]],dark);L([[x+.2,3.2],[x+1.8,3.2]],trigger?hot:c,.65+q*.5)}grip(-8,0);break;
 case 7: // hooked dagger
  R(-15,-1.65,11,3.3,'#414052');P([[-4,-3.5],[1,-4.6],[6,-3.3],[9,0],[2,.2],[-1,3.9],[-4,2.1]],'#a9a1b8');facet([[-4,-3.5],[1,-4.6],[6,-3.3],[9,0],[0,-1]],'#c3bdd4');L([[-3,.1],[2,-1.6],[6,-.6]],c,1);L([[-5,-3.2],[-5,3.4]],metal,1.5);if(trigger){P([[-4,-3.5],[2,-4.1],[2+q*5,-2.1],[-2,-1.4]],hot,null);L([[-5,-2-q],[-5,2+q]],c,1.4)}for(let j=0;j<3;j++)R(-13+j*2,-1.25,.85,2.5,metal);L([[-2,-2.8],[2,-3.4],[6,-2.3]],trigger?hot:c,.7+q*.5);break;
 case 8: // twin-prong electrode
  P([[-18,-1.7],[16,-1.7],[16,1.7],[-18,1.7]],'#647a83');R(-13,-2.1,9,4.2,dark);L([[-3,-.5],[14,-.5]],hot,.7);P([[14,-2],[17,-4.6],[23,-4.7],[27,0],[23,-1.1],[18,-1.4]],steel);P([[14,2],[17,4.6],[23,4.7],[27,0],[23,1.1],[18,1.4]],'#718a94');L([[17,-2],[20,-.8],[19,.9],[23,2]],c,1.1);if(trigger){for(const d of [-1,1])P([[15,d*2],[18,d*(4+q)],[23,d*3],[19,d*1.3]],hot);L([[15,-2],[18,1],[21,-1],[24,0]],hot,.65+q*.7)}break;
 case 9: // broad recurve silhouette; arrow travels along +X
  {const pull=clamp(action,0,1),draw=-6-6*pull,top=[-2-pull,-18+pull],bottom=[-2-pull,18-pull];
   for(const [d,tip] of [[-1,top],[1,bottom]]){
    P([[5,0],[8,d*4],[7,d*9],[3,d*14],[tip[0],tip[1]],[tip[0]-2,tip[1]-d*1.5],[.2,d*12],[3.6,d*8],[4,d*3]],'#aa8955');
    L([[6,d*3],[5.6,d*8],[1.7,d*13],tip],steel,1.25);D(tip[0],tip[1],1.5,dark);L([[5,d*4],[3.8,d*8]],c,1.2);
   }
   R(5,-2.9,4,5.8,dark);for(const d of [-1,1]){D(5.5,d*8,2.0,dark);D(5.5,d*8,.9,c);L([[5.5,d*8],[draw,0]],'#bca87e',.65)}L([top,[draw,0],bottom],'#f0e9d2',1.15);
   if(nocked)arrowArt(g,draw+25,25,c);break}
 case 27: { // asymmetric handheld relay controller
  P([[-7,-6],[4,-8],[13,-4],[15,0],[13,4],[4,8],[-7,6],[-10,0]],'#435c6d');R(-6,-4.5,8,9,dark);P([[3,-5],[10,-3],[12,0],[10,3],[3,5]],metal);for(const d of [-1,1]){P([[1,d*4],[5,d*(8+q*1.2)],[10,d*(7+q*1.2)],[11,d*4]],'#7295a8');L([[5,d*(7+q)],[9,d*(6+q)]],c,1.05)}R(-4,-2.8,5,5.6,'#182c40');for(let j=0;j<3;j++)R(-3+j*1.5,-1.7,.7,3.4,trigger?hot:c,null);D(11,0,1.6,dark);D(11,0,.75,c);break;}
 case 26: { // segmented iron flail, handle stays in hands when deployed
  const open=!!motion?.bellatDeployed,ext=trigger?q*1.6:0;R(-17,-2.1,24,4.2,'#423c46');R(-13,-3,6,6,steel);for(let j=0;j<3;j++)R(-5+j*3,-2.7,1.1,5.4,metal);P([[5,-3],[10,-4],[13,-2.5],[13,2.5],[10,4],[5,3]],'#6b6576');D(9,0,1.8,dark);D(9,0,.8,c);if(!open){for(let j=0;j<2;j++)R(11+j*2.2,-.85,2.1,1.7,metal);const x=20+ext;P([[x-4,-5],[x+1,-6],[x+5,-3],[x+5,3],[x+1,6],[x-4,5],[x-6,0]],'#716477');for(const d of [-1,1])P([[x-2,d*3],[x,d*6.5],[x+2,d*3]],steel);D(x,0,2.4,dark);D(x,0,1.2,c)}else{L([[10,0],[13,0],[15,1]],metal,1.4);if(trigger)D(9,0,1.1+q*.65,hot)}grip(-8,0);break;}
 case 25: {
 const pull=clamp(action,0,1),draw=-6-6*pull,top=[-2-pull,-18+pull],bottom=[-2-pull,18-pull];
 for(const [d,tip] of [[-1,top],[1,bottom]]){P([[6,0],[9,d*5],[6,d*10],[1,d*14],tip,[tip[0]-2,tip[1]-d*1.3],[-1,d*12],[4,d*8],[4,d*3]],'#54695d');L([[7,d*3],[6,d*8],[2,d*12],tip],steel,1.2);D(tip[0],tip[1],2,dark);D(tip[0],tip[1],.8,c);P([[3,d*6],[6,d*7],[4,d*10],[1,d*9]],metal);L([[5,d*5],[draw,0]],'#a9b9a1',.65)}
 R(5,-2.9,4,5.8,dark);D(7,0,1.2,c);L([top,[draw,0],bottom],'#e3f1d9',.95);if(nocked)arrowArt(g,draw+25,25,c);if(trigger)for(const d of [-1,1]){D(5,d*7,1.3,c);L([[5,d*7],[5+q,d*8]],hot,.8)}break;}
 case 10: // blood crystal suspended in a claw
  // Crescent blood staff, broad asymmetric hook holding a floating crystal.
  R(-19,-1.4,29,2.8,'#77505f');R(-12,-2.3,7,4.6,dark);L([[-4,-.6],[9,-.6]],'#d8a5b0',.65);
  P([[8,-1],[10,-5],[14,-7],[20,-6.6],[22,-3.8],[17,-4.7],[13,-3],[13,.8],[11,3]],'#9d7684');P([[10,1],[12,4],[17,6],[21,4],[18,3],[14,2]],'#513a47');L([[11,-5],[14,-7],[20,-6.6]],'#e1b5c0',.8);
  P([[16,-3.1],[22,0],[16,3.1],[13,0]],c);L([[16,-3.1],[18,0],[16,3.1]],'#ffe3e8',.8);if(trigger)D(17,0,.8+q*1.5,hot);grip(-8,0);break;
 case 11: // Handheld silver mirror: solid frame, reflective glass, diagonal handle.
  P([[-11,7],[-8,8],[-1,2],[-4,-1]],dark);
  L([[-10,7],[-3,1]],'#9fbac4',2.2);
  P([[-5,-5],[-1,-9],[6,-9],[11,-4],[11,4],[6,8],[-1,8],[-5,4]],'#b9d2dc');
  P([[-3,-4],[-.5,-6.7],[5,-6.7],[8.8,-3],[8.8,3],[5,5.8],[-.5,5.8],[-3,3]],'#528398');
  facet([[-3,-4],[-.5,-6.7],[5,-6.7],[8.8,-3],[1,3],[-3,3]],'#b9e0e8');
  L([[-1.9,1.5],[4.6,-5.4]],'#f0faff',1.25);
  L([[1.3,3.4],[7.2,-2.6]],'#e3f5fa',.65);
  L([[9,-3],[9,3]],hot,.85);
  if(trigger){L([[-.5,-5.8],[5,-5.8],[7.8,-2.7],[7.8,2.7],[5,4.8]],hot,.7+q*1.0);D(3,0,.9+q*1.1,c);for(const d of [-1,1])P([[8,d*2],[10+q*3,d*(2+q*3)],[12+q*3,d*.7],[9,d*.5]],'#b9d2dc')}
  grip(-10,7);break;
 case 18: // Open tuning fork: two distinct tines, crosspiece, vibration core.
 R(-15,-1.9,16,3.8,dark);R(-12,-3,5,6,metal);P([[-2,-4],[5,-5],[8,-3],[8,3],[5,5],[-2,4]],'#7b9899');for(const d of [-1,1]){P([[5,d*2],[10,d*6],[21,d*6],[22,d*4.6],[21,d*3],[11,d*3],[8,d*1]],steel);L([[9,d*4.5],[20,d*4.5]],c,1.25);R(18,d*4.5-.8,2,1.6,hot)}D(4,0,2.9,dark);D(4,0,1.7,c);if(trigger){for(const d of [-1,1])L([[10,d*5],[15,d*(5+q)],[21,d*5]],hot,1.4);D(4,0,1+q*1.4,hot)}grip(-10,0);break;
 case 17: // Curved sickle, compact shaft and segmented chain reel.
 R(-15,-1.8,18,3.6,dark);for(let i=0;i<4;i++)L([[-13+i*3,-1.5],[-12+i*3,1.5]],metal,.65);D(-4,0,3.6,'#665579');D(-4,0,2,c);P([[2,-2.4],[7,-5.8],[13,-7],[19,-4],[18,0],[13,3.8],[8,4.8],[13,1],[15,-2],[12,-3],[7,-2],[4,1]],steel);L([[7,-5],[13,-6],[18,-3.5],[17,0],[13,3]],hot,1);L([[3,-.4],[8,-3],[13,-4]],c,1.2);if(trigger){for(let i=0;i<4;i++){const x=-4+i*2.5,y=3+Math.sin(i*1.1)*q*2;D(x,y,.8,metal)}}grip(-10,0);break;
 case 24: // faceted signal lantern with a short forward emitter
  // Signal lantern: squared cage, luminous window and capped emitter.
  R(-18,-1.35,24,2.7,'#40594e');R(-12,-2.6,6,5.2,'#8baba0');R(4,-2,5,4,'#809e8d');
  P([[8,-6.5],[19,-6.5],[22,-4],[22,4],[19,6.5],[8,6.5],[6,3],[6,-3]],'#416253');R(9,-4.5,10,9,'#a2d6aa');R(10,-3.7,8,7.4,'#bdeac0');for(const x of [9,14,19])R(x-.65,-5.8,1.3,11.6,'#557667');
  R(7,-6.5,13,1.7,'#c7dcc2');R(7,4.8,13,1.7,'#c7dcc2');R(20,-3,2,6,'#e0eed9');if(trigger)D(19,0,1+q*1.4,hot);grip(-8,0);break;
 case 23: // asymmetric optical double-faced ring, shared +X launch anchor
  // Open triangular optical frame and a separate forward prism; not a fork or orb.
  R(-17,-1.5,14,3,'#344b5e');R(-13,-2.7,6,5.4,metal);P([[-3,-2.2],[4,-7.5],[16,-6.2],[21,0],[16,6.2],[4,7.5],[-3,2.2]],'#799fb2');P([[2,0],[6,-4.8],[14,-3.9],[18,0],[14,3.9],[6,4.8]],'#182b38');
  L([[4,-7.5],[16,-6.2],[21,0]],hot,1);P([[12,0],[17,-3.3],[22,0],[17,3.3]],c);L([[17,-3.3],[17,3.3]],'#e8faff',.85);if(trigger)D(20,0,1+q*1.5,hot);grip(-8,0);break;
 case 22: // copper shock hammer
  // Heavy industrial T-head. The rear shaft and two-handed grip stay fixed.
  R(-17,-2,29,4,'#202a32');R(-13,-3,7,6,metal);R(-3,-2.5,8,5,'#a4b1b6');R(0,-1.4,12,2.8,'#71858d');L([[1,-.7],[10,-.7]],hot,.7);
  R(9,-9.8,12,19.6,'#29343a');R(11,-8.6,8,17.2,'#657780');R(10,-9.8,12,3.3,'#899da2');R(10,6.5,12,3.3,'#899da2');
  P([[19,-9.7],[23,-8.4],[23,-5.5],[19,-5.5]],'#d4dadd');P([[19,5.5],[23,5.5],[23,8.4],[19,9.7]],'#d4dadd');R(18,-5.5,5,11,'#485960');R(20,-4.4,3,8.8,'#aab8ba');
  for(const d of [-1,1]){R(12,d*4.9-1.4,5,2.8,'#e0a04e');L([[12,d*4.9-1],[15,d*4.9+1]],'#202a32',.9);D(10.9,d*8,.65,hot,null)}
  R(12,-2.2,5,4.4,'#172128');R(13,-1.3,3.5,2.6,trigger?'#fff1c7':'#f2ae53');if(trigger){R(5-q*1.5,-1.1,4+q*1.5,2.2,hot,null);L([[21,-4],[21,4]],hot,1.3)}grip(-8,0);break;
 case 21: { // hinged axe with a visible telescoping shaft
 const form=clamp(motion?.baltheonForm||0,0,1),ext=6*form,h=1-.45*form;R(-17,-1.65,31+ext,3.3,'#504838');R(-10,-2.8,5,5.6,'#a58e63');R(0,-1.05,10+ext,2.1,'#c5a671');for(let i=0;i<3;i++)R(1+i*2.4,-1.9,1,3.8,metal);
 P([[7+ext,-1],[9+ext,-5*h],[13+ext,-9.5*h],[20+ext,-9.2*h],[23+ext,-6.8*h],[21+ext,-2*h],[15+ext,1.6*h],[11+ext,2.1*h]],'#849898');
 P([[13+ext,-9.5*h],[20+ext,-9.2*h],[23+ext,-6.8*h],[21+ext,-2*h],[19+ext,-4*h],[20.3+ext,-6.5*h],[14+ext,-7*h]],'#e0e9de');
 P([[9+ext,1],[14+ext,1],[16+ext,3.5*h],[12+ext,4.6*h],[9+ext,2.5*h]],'#7b684c');L([[10+ext,-2],[15+ext,-5*h],[19+ext,-5*h]],c,1.25);D(10+ext,0,1.8,'#a58e63');D(10+ext,0,.8,c);grip(-8,0);break;}
 case 20: // puppet control ring with visible crossed threads
 R(-13,3,6,7,dark);D(0,0,9,'#514357');D(0,0,6,'#202734');for(const d of [-1,1]){L([[-6,d*5],[6,-d*5]],c,1.35);D(d*6,d*5,1.3,hot)}D(0,0,2.5,c);if(trigger){D(0,0,1+q*2,hot);for(const d of [-1,1]){P([[3,d*5],[10+q*5,d*7],[13+q*5,d*3],[6,d*2]],metal);L([[5,d*4],[13+q*5,d*3]],c,1.2)}}grip(-10,7);break;
 case 19: // compact gold-trimmed sidearm, muzzle at +14
 G([[-8,-3.2],[5,-3.6],[10,-2.2],[14,-1.6],[14,1.6],[5,2.9],[-8,2.7]],'#566573');G([[-8,2],[-2,2],[-3,7],[-8,7]],dark);R(10,-2.1,4,4.2,metal);GL([[-6,-2],[10,-2]],c,1.15);D(-2,-.5,1.5,c);if(trigger)GL([[4-kick*1.5,-1],[11,-1]],hot,1.1);grip(-7,5*side);break;
 case 16: // Twin barrels, stock and pump.
 G([[-14,-3],[-10,-4],[-6,-3],[-6,3],[-11,5],[-14,4]],'#705745');G([[-8,-4],[5,-5],[9,-3],[9,3],[4,4],[-8,3]],'#a68a6d');for(const d of [-1,1]){R(5,d*1.65-1.4,9,2.8,dark);GL([[6,d*1.65],[13,d*1.65]],steel,.65)}R(12,-3.6,2,7.2,metal);R(7-kick*2,-4.2,3.5,8.4,'#80624c');for(let j=0;j<3;j++)GL([[7+j*.85-kick*2,-3],[7+j*.85-kick*2,3]],dark,.45);G([[-8,2],[-3,2],[-4,7],[-8,7]],dark);D(-1,-.3,2,c);if(trigger)D(-1,-.3,1+q*1.2,hot);grip(-7,5*side);break;
 case 15: // Orbit ring with a floating central sphere and short grip, no staff head.
  // Floating orb suspended between two separated curved orbital plates.
  R(-15,-1.5,10,3,'#51465f');R(-10,-2.6,5,5.2,metal);D(1,0,3.1,'#74648d');D(1,0,1.35,c);
  for(const d of [-1,1]){P([[6,d*2.5],[10,d*6.7],[16,d*7.6],[21,d*5.4],[22,d*3],[18,d*4.2],[13,d*4.9],[9,d*2.8]],'#897ab0');L([[10,d*6.7],[16,d*7.6],[21,d*5.4]],hot,.75)}
  D(16,0,4.5,'#5c477f');D(16,0,3.4,c);D(17,-1.2,1.25,hot);if(trigger)D(16,0,2+q*1.5,hot);grip(-8,0);break;
case 14: // Asymmetric percussion gauntlets: interlocking knuckle and piston plates.
 P([[-8,-6],[1,-8],[9,-5],[10,3],[5,8],[-8,6]],'#524b4b');R(-8,-4,6,8,metal);P([[-2,-5],[7,-6],[9,-2],[8,4],[-1,5]],'#bd8262');for(let j=0;j<3;j++)R(5,-4+j*3,4,2,'#d8c0a5');L([[-4,-3],[1,-3],[3,0],[1,3],[-4,3]],c,1.4);if(trigger)D(0,0,1+q*2,hot);break;
case 13: // Twin-rail capacitor cannon, shared grip and +X muzzle.
 G([[-18,-4],[-12,-5],[-8,-3],[-8,3],[-13,5],[-18,4]],dark);G([[-9,-5],[5,-6],[13,-3],[13,3],[5,6],[-9,5]],'#526e82');R(-5,-3,9,6,dark);D(-.5,0,2.6,c);D(-.5,0,1.2,hot);for(const d of [-1,1]){G([[7,d*2],[24,d*2],[25,d*3.5],[8,d*4]],metal);GL([[8,d*2.8],[24,d*2.8]],c,1.15)}R(21,-3.7,3,7.4,dark);GL([[10,0],[25,0]],hot,trigger?1.6:.55);grip(-5,3*side);break;
case 12: // octagonal long rifle, scope, stock, raised receiver and magazine
  gun([[-8,-3.7],[-3,-4.3],[7,-3.9],[14,-2.5],[14,2.5],[3,3.5],[-8,3.4]],[[-17,-3.6],[-13,-4.1],[-8,-2.3],[-8,2.3],[-13,3.9],[-17,3.3]],25,'#83916e');
  G([[-7,2],[-2,2],[-1,5],[-6,6]],dark);G([[-1,2],[3,2],[4,6],[0,6]],metal);
  G([[-8,-3],[-6,-7.8],[4,-7.8],[6,-5.9],[4,-4],[-7,-4]],'#31424a');D(4,-6.1*side,1.4,c);GL([[-5,-6.7],[2,-6.7]],hot,.65);
  R(12,-2.2,3,4.4,metal);GL([[16,-.65],[23,-.65]],hot,.65);GL([[-15,-1],[-10,-1]],'#aab69b',.7);if(trigger){const bolt=kick*4.2;G([[1-bolt,-2.6],[6.5-bolt,-2.6],[6.5-bolt,-.2],[1-bolt,-.2]],steel);GL([[-4,-6.7],[1+q*2,-6.7]],hot,1.05)}grip(-5,3*side);break;
 case 28:{G([[-12,-3],[-6,-4],[-3,-3],[-3,2],[-12,4]],dark);G([[-7,-3],[10,-4],[14,-2],[14,2],[8,3],[-7,3]],steel);G([[8,-2],[14,-2],[14,2],[8,2]],dark);G([[-2,-4],[7,-4],[7,-6],[-2,-6]],c);G([[-3,3],[2,3],[1,8],[-3,7]],metal);for(const x of [3,6,9])GL([[x,-2.4],[x,1.8]],c,.8);grip(-7,5);break}
 case 29:{P([[-9,-10],[3,-15],[15,-8],[17,6],[5,15],[-9,10]],dark);P([[-6,-8],[3,-12],[13,-6],[14,5],[4,12],[-6,8]],steel);for(const s of [-1,1])P([[-4,s*7],[5,s*10],[12,s*5],[4,s*3]],metal);D(4,0,4,dark);D(4,0,2,c);break}
 case 30:{G([[-13,-2],[-5,-2],[-5,2],[-13,2]],dark);G([[-6,-2],[11,-5],[16,-1],[5,0],[-6,2]],steel);G([[-6,2],[5,1],[14,4],[10,7],[-6,3]],metal);GL([[-2,-1],[11,-3]],c,.9);grip(-8,0);break}
 case 31:{P([[-18,-1.5],[9,-1.5],[9,1.5],[-18,1.5]],metal);for(let i=0;i<6;i++){const a=i*TAU/6,x=15+Math.cos(a)*5,y=Math.sin(a)*5;P([[15,0],[x-2,y],[x,y-2],[x+2,y],[x,y+2]],steel);D(x,y,1.1,c)}D(15,0,3,c);break}
 default:return false;
 }
 // Fine construction details inside existing weapon envelopes.
 switch(char){
 case 2:for(const x of [-17,-14,5])R(x,-1.25,1,2.5,'#b5d1c6',null);L([[12,-2],[14,-3],[16,-1.5]],hot,.65);break;
 case 3:for(let j=0;j<3;j++)GL([[-7+j*3,-2],[-6+j*3,2]],'#b7d19b',.8);GL([[7,-2],[7,2]],hot,.65);break;
 case 4:for(let j=0;j<3;j++)GL([[-5+j*3,-2.4],[-4+j*3,-2.4]],hot,.65);GL([[6,1],[12,1]],'#8dc9e9',.65);break;
 case 10:for(let j=0;j<3;j++)L([[-17+j*2,-.9],[-16+j*2,.9]],'#c27b94',.65);L([[10,-4],[13,-5.3],[16,-5.3]],hot,.65);break;
 case 16:GL([[-5,-2],[3,-2]],'#e4c6a0',.75);for(let j=0;j<3;j++)GL([[-5+j*2,-1],[-5+j*2,1]],dark,.65);break;
 case 19:for(let j=0;j<3;j++)GL([[-5+j*2,-2.4],[-4.5+j*2,0]],'#d3b180',.65);GL([[6,-1],[10,-1]],hot,.75);break;
 case 21:{const e=6*clamp(motion?.baltheonForm||0,0,1);L([[12+e,-1],[16+e,-3],[19+e,-3]],'#bbaa79',.85);D(13+e,0,.65,hot,null);break}
 case 22:for(const d of [-1,1]){L([[11,d*7.9],[17,d*7.9]],hot,.75);L([[19,d*3],[21,d*3]],c,.9)}break;
 case 23:L([[4,-5.4],[7,-6.2],[11,-5.7]],c,.9);L([[4,5.4],[7,6.2],[11,5.7]],hot,.7);break;
 case 24:for(const y of [-3.4,3.4])L([[10,y],[18,y]],hot,.75);D(14,0,.8,'#ecf8db',null);break;
 }
 // Independent internal mechanisms: charge/release signals, not hit geometry.
 if(trigger&&motion){
  const u=clamp(q,0,1),v=clamp(kick,0,1),stroke=hot,slide=motion.pre?u:v;
  switch(char){
   case 0:for(let j=0;j<3;j++){const x=1+j*4;L([[x,-2.5],[x+1.5*u,-1.7]],stroke,.65)}break;
   case 1:{const a=u*2.6+(motion.post?v*1.2:0);for(let j=0;j<3;j++){const b=a+j*TAU/3;L([[Math.cos(b)*1.8,Math.sin(b)*1.8-.4],[Math.cos(b)*2.8,Math.sin(b)*2.8-.4]],stroke,.7)}}break;
   case 2:for(const d of [-1,1])L([[11,d*2.1],[13+u*2,d*(3.2-u*.7)],[16,d*2.3]],stroke,.7);break;
   case 3:{const x=-4+u*4;G([[x,-6.7],[x+1.4,-6.7],[x+1.4,-5.4],[x,-5.4]],stroke);break}
   case 4:{const x=-1+u*4;GL([[x,-5.7],[x,-4.5]],stroke,1.1);break}
   case 5:for(const d of [-1,1]){R(-5+u*2,d*7-.45,3,.9,steel);L([[1,d*7],[4+u*2,d*7]],stroke,.8)}break;
   case 6:for(let j=0;j<4;j++){const x=j*4;R(x,1.6,1.7,.4+u*.9,stroke,null)}break;
   case 7:L([[-3,-2.5],[1+u*3,-2.8],[5+u*2,-1.4]],stroke,.8);break;
   case 8:for(const d of [-1,1])L([[17,d*3],[19+u*3,d*2.2],[23,d*1.7]],stroke,.85);break;
   case 9:for(const d of [-1,1]){const a=action*2.1;L([[5.5,d*8],[5.5+Math.cos(a)*1.4,d*8+Math.sin(a)*1.4]],stroke,.8)}break;
   case 10:for(const d of [-1,1])L([[14,d*1.5],[16+u*2,d*(2.5-u*.9)],[19,d*1.1]],stroke,.7);break;
   case 11:{const x=-1+u*5;L([[x-1.2,2.8],[x+2.2,-3.8]],stroke,1.2);break}
   case 12:{const x=3-v*3;G([[x,-2.7],[x+1.5,-2.7],[x+1.5,-1.4],[x,-1.4]],steel);break}
   case 13:for(const d of [-1,1]){const x=8+u*11;GL([[x,d*2.8],[x+3,d*2.8]],stroke,1.65)}break;
   case 14:for(let j=0;j<3;j++)R(5-v*1.2,-4+j*3,2.7,1.2,stroke,null);break;
   case 15:{const a=u*2.8;for(const d of [-1,1]){const x=16+d*Math.cos(a)*2,y=d*Math.sin(a)*2;D(x,y,.65,stroke,null)}}break;
   case 16:{const x=7-v*2;for(let j=0;j<3;j++)GL([[x+j*.85,-2.8],[x+j*.85,2.8]],stroke,.55);break}
   case 17:{const a=u*2.5+v*2;for(let j=0;j<3;j++){const b=a+j*TAU/3;L([[-4+Math.cos(b)*1.2,Math.sin(b)*1.2],[-4+Math.cos(b)*2.7,Math.sin(b)*2.7]],stroke,.7)}}break;
   case 18:for(const d of [-1,1])L([[11,d*4.5],[14+u*3,d*(4.5+v*.7)],[20,d*4.5]],stroke,1);break;
   case 19:{const x=-3-v*2;G([[x,-2.9],[x+5,-2.9],[x+5,-1.5],[x,-1.5]],steel);if(motion.reload)for(let j=0;j<3;j++)GL([[-6+j*1.2,3],[-6+j*1.2,5]],stroke,.65);break}
   case 20:{const a=u*1.5;for(const d of [-1,1])L([[-5,d*(4-a)],[0,0],[5,-d*(4-a)]],stroke,.9);break}
   case 21:{const ext=6*clamp(motion.baltheonForm||0,0,1);for(let j=0;j<3;j++)R(1+j*2.4+u*.4,-1.4,.65,2.8,stroke,null);D(10+ext,0,.65+v*.35,stroke,null);break}
   case 22:for(const d of [-1,1]){R(12-v*1.4,d*4.9-.65,3.5,1.3,steel,null);L([[17,d*4.9],[19,d*4.9]],stroke,.9)}break;
   case 23:{const a=u*2.8;for(const d of [-1,1])L([[6,d*3.8],[9+Math.cos(a)*2,d*(3.2+Math.sin(a)*.6)],[13,d*3.2]],stroke,.7);break}
   case 24:for(let j=0;j<3;j++){const x=10+j*3;R(x,-2.5+u*2.4,1.6,.55,stroke,null)}break;
  }
 }
 // Only paint inside the original weapon envelope; no grip or tip movement.
 if(passive&&passive.value>0){const v=passive.value,h=PASSIVE_PALETTE[passive.kind],full=passive.full?'#fff3d9':h;
  switch(char){
   case 0: L([[-3,-.6],[-3+18*v,-.6]],full,1.7);break;
   case 1: {const a=v*TAU-Math.PI/2;L([[0,-.4],[Math.cos(a)*2.6,Math.sin(a)*2.6-.4]],full,1.15);break}
   case 2: D(16,0,.8+1.8*v,full);break;
   case 3: for(let j=0;j<2;j++)D(-1+j*4,-5*side,1.15,full,null);break;
   case 4: GL([[-2,-6],[-2+5*v,-6]],full,1.3);break;
   case 5: for(let j=0;j<4;j++)if(v*4>j)R(-5+j*2.8,5,2,1.6,full);break;
   case 6: for(let j=0;j<5;j++)if(v*5>j)R(-2+j*4,-.65,2.5,1.3,full,null);break;
   case 7: L([[-3,-.65],[6,-.65]],full,1.45);break;
   case 8: for(let j=0;j<3;j++)if(v*3>j)R(14+j*3,-.65,2,1.3,full,null);break;
   case 9: for(let j=0;j<3;j++)if(v*3>j)D(6,(-1+j)*2.2,.85,full);break;
   case 10:D(17,0,.9+1.8*v,full);break;
   case 11:if(passive.kind==='record'){const cols=['#8ce5ff','#b4e3a8','#f0ca8d','#f0a9d2'];D(0,0,2.0,cols[passive.slot]);}else D(0,0,1.7,h);break;
   case 12:GL([[-5,-6.7],[2,-6.7]],full,1.4);break;case 13:GL([[7,-2.8],[7+17*v,-2.8]],full,1.5);GL([[7,2.8],[7+17*v,2.8]],full,1.5);break;
  }
 }
 return true;
}

// Solid centreline silhouette for the moment an asymmetrical weapon turns
// edge-on. It keeps the shaft/edge readable without a transparent cross-fade.
const WEAPON_EDGE_SECTIONS={
 slash:[[-15,-5,1.75],[-5,19,1.65]],great:[[-17,-5,1.95],[-5,23,2.75]],
 dagger:[[-15,-4,1.35],[-4,9,1.30]],thrust:[[-18,16,1.35],[16,27,1.55]],
 orb:[[-19,10,1.40],[10,22,2.65]],rune:[[-11,12,3.20]]
};
const UNIQUE_EDGE_SECTIONS={1:[[-11,12,3.2]],2:[[-19,8,1.15],[8,22,2.1]],6:[[-17,-4,1.7],[-4,23,2.25]],10:[[-19,8,1.25],[8,22,2.9]],11:[[-11,-4,1.5],[-5,11,2.55]],15:[[-15,5,1.3],[6,22,3.2]],18:[[-15,5,1.5],[5,22,1.8]],20:[[-13,-6,1.7],[-9,9,2.65]],22:[[-17,9,1.8],[9,23,4.1]],23:[[-17,-3,1.45],[-3,22,2.25]],24:[[-18,6,1.35],[6,22,3.3]]};
function weaponEdgeCore(g,style,side,c,char=-1,motion=null){
 const ext=char===21?6*clamp(motion?.baltheonForm||0,0,1):0;
 const parts=char===21?[[-17,8+ext,1.55],[8+ext,23+ext,1.9]]:UNIQUE_EDGE_SECTIONS[char]||WEAPON_EDGE_SECTIONS[style],fold=1-Math.abs(side);
 if(!parts||fold<.001)return;
 for(let i=0;i<parts.length;i++){const [a,b,h]=parts[i],w=h*fold;
  g.beginPath();g.moveTo(a,-w*.65);g.lineTo(b-(i===0?0:Math.min(2,(b-a)*.16)),-w);
  g.lineTo(b,0);g.lineTo(b-(i===0?0:Math.min(2,(b-a)*.16)),w);g.lineTo(a,w*.65);g.closePath();
  g.fillStyle=i===0?'#4b5961':'#9eabb0';g.fill();g.strokeStyle='#101923';g.lineWidth=.65;g.stroke();
 }
 const last=parts[parts.length-1];g.beginPath();g.moveTo(last[0]+1,0);g.lineTo(last[1]-.5,0);g.strokeStyle=c;g.lineWidth=Math.max(.55,fold);g.stroke();
}
// Origin firearm operation layer. Purely visual; never changes fire cadence or hit geometry.
const ORIGIN_GUN_CYCLES=Object.freeze({3:'injector',4:'sensor',12:'bolt',13:'capacitor',16:'pump',19:'sidearm',28:'coolant',32:'rotary',37:'biocell',38:'polarcoil'});
function waveGunReloadPose(p,pose){const c=pose.skillClip;if(!c||!/windup|release/i.test(pose.phase))return false;return p.char===32&&((c.k===1&&c.variant!==5&&c.variant!==6)||(c.k===0&&c.variant===5))||p.char===37&&c.k===1&&c.variant!==5&&c.variant!==6}
// V58: the same service envelope drives the hand and the moving weapon part.
function originServiceProgress(pose){const v=clamp(pose.age||0,0,1);return pose.phase==='reload'?v:/windup/i.test(pose.phase)?v*.5:.5+v*.5}
function originServiceLoad(t){const rise=(x,a,b)=>easeMotion(clamp((x-a)/(b-a),0,1));return rise(t,.08,.36)*(1-rise(t,.61,.94))}
function originServiceGrip(char,pose,style,draw){
 const rest=secondaryGrip(style,draw);if(char!==32&&char!==37)return rest;
 const v=originServiceLoad(originServiceProgress(pose)),target=char===32?[-1,7]:[-3,7];
 return [rest[0]+(target[0]-rest[0])*v,rest[1]+(target[1]-rest[1])*v];
}
function originGunCycle(char,pose,enabled=true,reload=false){
 const kind=ORIGIN_GUN_CYCLES[char];if(!kind||!enabled)return null;
 const v=clamp(pose.age||0,0,1),rising=(x,a,b)=>easeMotion(clamp((x-a)/(b-a),0,1));
 if(reload){
  const t=originServiceProgress(pose);
  return {kind,cycle:0,load:originServiceLoad(t),charge:0};
 }
 if(pose.family!=='shot')return null;
 if(/windup/i.test(pose.phase))return {kind,cycle:0,load:0,charge:rising(v,.12,.95)};
 if(!/release/i.test(pose.phase))return null;
 const start=kind==='bolt'?.20:kind==='pump'?.14:kind==='sidearm'?.015:.10;
 const peak=kind==='sidearm'?.13:kind==='injector'?.31:kind==='capacitor'?.40:.48;
 const end=kind==='sidearm'?.49:kind==='injector'?.75:.96;
 return {kind,cycle:rising(v,start,peak)*(1-rising(v,peak,end)),load:0,charge:0};
}
function drawOriginGunCycle(g,char,side,c,motion){
 const m=motion?.gunCycle;if(!m)return;
 const v=m.cycle,l=m.load,q=m.charge;if(v+l+q<.001)return;
 const poly=(pts,fill,edge='#16202a')=>{g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y*side):g.moveTo(x,y*side));g.closePath();g.fillStyle=fill;g.fill();if(edge){g.strokeStyle=edge;g.lineWidth=.65;g.stroke()}};
 const rect=(x,y,w,h,fill,edge)=>poly([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],fill,edge);
 const line=(pts,col,w=1)=>{g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y*side):g.moveTo(x,y*side));g.strokeStyle=col;g.lineWidth=w;g.stroke()};
 const light='#ecfaff',metal='#b9c9cf',dark='#26343f';
 g.save();
 switch(m.kind){
 case 'injector':rect(-5,-7.5-v*2,8,2.1,'#6d8b59');rect(-4,-7-v*2,6*(.25+.75*q),1.1,c,null);line([[2,-3],[5,-3],[7,-1]],light,.7+v*.6);break;
 case 'sensor':rect(-2,-6.8-v*1.8,6,1.8,metal);line([[-1,-5.9-v*1.8],[3,-5.9-v*1.8]],c,1);rect(1-v*3,-2.6,4,1.8,dark);break;
 case 'bolt':rect(-3,-2.9,10,2.2,dark);rect(1-v*6,-2.9,5.1,2.2,metal);line([[3-v*6,-2],[3-v*6,-5.8]],light,1.4);if(v>.45)rect(2,-5-v*3,2.7,1.2,'#c4a272');break;
 case 'capacitor':for(const d of [-1,1]){rect(7-v*3,d*2.7-.65,5,1.3,metal);line([[9,d*(3+v*1.4)],[21,d*(3+v*1.4)]],c,.65+q*1.2)}rect(-4,-1.2,6*(.15+.85*Math.max(q,1-v)),2.4,c,null);break;
 case 'pump':rect(7,-4.15,3.5,8.3,dark);rect(7-v*5,-4.2,3.5,8.4,'#a68a6d');for(let j=0;j<3;j++)line([[7.5+j*.9-v*5,-3],[7.5+j*.9-v*5,3]],dark,.7);break;
 case 'sidearm':if(v>0){rect(-7,-3.6,13,2.1,dark);rect(-7-v*3,-3.6,13,2.1,metal)}if(l>0){rect(-8,5,5,2,dark);rect(-7.7,5+l*7,4.3,4.2,metal);line([[-7,6+l*7],[-4.5,6+l*7]],c,1)}break;
 case 'rotary':{const turn=(v+q)*Math.PI*2;for(let j=0;j<3;j++){const y=Math.sin(turn+j*TAU/3)*2.3;rect(7,y-.55,7,1.1,metal)}rect(1,-5-q*1.2,5,1.8,c);if(l>0){rect(-3,3,7,3,dark);rect(-2,4+l*5,5,3.8,metal);line([[-1,5+l*5],[2,5+l*5]],c,1.2);line([[1,-5],[4,-7-l*2]],light,1.1)}break}
 case 'biocell':rect(-5,-2.4,8,4.2,dark);rect(-4-v*2,-2.1,6,3.6,c);line([[-3-v*2,-1],[1-v*2,-1]],light,.8);if(l>0){rect(-5,3.5,4,2,dark);rect(-5,4+l*3,4,3.2,metal);line([[-4.4,5+l*3],[-1.6,5+l*3]],c,1.1)}break;
 case 'polarcoil':for(const d of [-1,1]){line([[9,d*(2.6+v+q*1.2)],[23,d*(2.6+v+q*1.2)]],c,.7+q*1.5);rect(11-v*3,d*(3+q*1.2)-.7,3,1.4,metal);rect(19-v*2,d*(3+q*1.2)-.5,2.4,1,light)}break;
 case 'coolant':rect(-2,-6-v*4,9,2.5,dark);rect(-1.5,-5.5-v*4,8*(.25+.75*Math.max(q,1-v)),1.4,c,null);for(const x of [3,6,9])line([[x,-2.4-v],[x,1.8+v]],light,.65);break;
 }
 g.restore();
}
// Local weapon-part choreography. All values use normalized existing clips.
const ORIGIN_SPECIAL_MOTIONS=Object.freeze({
 0:['edge',.20,.08,.62],1:['pages',.70,.12,.72],2:['prism',.25,.20,.56],
 5:['shield',.16,.16,.12],6:['forge',.24,.08,.30],7:['hook',.30,.04,.66],
 8:['electrode',.20,.16,.20],9:['bow',0,0,0],10:['blood',-.45,.11,.55],
 11:['mirror',.58,.06,.40],14:['piston',0,0,0],15:['orbit',-.36,.13,.65],
 17:['reel',.35,.05,.78],18:['fork',.22,.10,.48],20:['threads',.47,.08,.70],
 21:['hinge',.24,.08,.20],22:['hammer',.14,.10,.18],23:['optic',-.50,.11,.54],
 24:['lantern',.30,.10,.38],25:['bow',0,0,0],26:['flail',.31,.09,.40],
 27:['relay',-.30,.14,.42],29:['gravity',.14,.20,.10],30:['twin',.30,.04,.72],
 31:['bloom',.42,.12,.60],33:['hammer',.21,.10,.30],34:['pages',.50,.08,.70],35:['prism',.37,.12,.52],36:['piston',0,0,0],39:['hook',.32,.08,.62]
});
function originSpecialPose(char,style,pose){
 const a=ORIGIN_SPECIAL_MOTIONS[char];if(!a||!pose||pose.phase==='idle'||pose.phase==='reload')return null;
 const pre=/windup/i.test(pose.phase),post=/release/i.test(pose.phase),guard=pose.phase==='guard';
 if(!pre&&!post&&!guard)return null;
 const v=clamp(pose.age||0,0,1),pulse=guard?.65:Math.sin(Math.PI*v)*(pre?.82:1),power=pre?easeMotion(v):post?1-easeMotion(v):.65;
 return {kind:a[0],turn:a[1],reach:a[2],free:a[3],pulse,power,pre,post,guard};
}
function drawOriginSpecial(g,style,c,motion,side=1){
 const m=motion?.special;if(!m||m.pulse<.001)return;
 const e=m.pulse,q=m.power,hot='#edf9ff',metal='#b8c7cb';
 const line=(pts,col,w=1)=>{g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y*side):g.moveTo(x,y*side));g.strokeStyle=col;g.lineWidth=w;g.stroke()};
 const poly=(pts,col,edge='#18242e')=>{g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y*side):g.moveTo(x,y*side));g.closePath();g.fillStyle=col;g.fill();if(edge){g.strokeStyle=edge;g.lineWidth=.7;g.stroke()}};
 const rect=(x,y,w,h,col)=>poly([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],col);
 const diamond=(x,y,r,col)=>poly([[x-r,y],[x,y-r],[x+r,y],[x,y+r]],col,null);
 const ring=(x,y,r,col,w=1)=>{g.beginPath();g.ellipse(x,y*side,r,Math.max(.2,r*Math.abs(side)),0,0,TAU);g.strokeStyle=col;g.lineWidth=w;g.stroke()};
 g.save();
 switch(m.kind){
 case 'edge':line([[-2,-1],[4,-1.6*e],[12,-.6],[18,0]],hot,1+e);break;
 case 'pages':for(const d of [-1,1])for(let j=0;j<3;j++){const y=d*(4+j*.7),x=-7+j*2;poly([[x,y],[x+9,y+d*e*(2+j)],[x+10,y-d*.5],[x+1,y-d*.6]],j===2?'#efdfb5':'#b9a783')}ring(0,0,3+e*2,c);break;
 case 'prism':for(const d of [-1,1])diamond(16,d*(3+2*e),1.1+e*.8,c);ring(17,0,2+e*3,hot);break;
 case 'shield':for(const d of [-1,1])poly([[-5,d*9],[7,d*9],[11,d*(9+2*e)],[-3,d*(10+2*e)]],metal);diamond(5,0,2+e*2,c);break;
 case 'forge':for(let j=0;j<5;j++)rect(-1+j*4,-.6,2,.8+1.5*e,j<q*5?hot:c);break;
 case 'hook':line([[-5,-3],[1,-2-e],[7,-.5]],hot,1.2+e*.6);break;
 case 'electrode':for(const d of [-1,1])line([[15,d*2],[19,d*(3+e)],[24,d*.7]],hot,1.1+e*.6);break;
 case 'bow':for(const d of [-1,1])line([[4,d*5],[2,d*(11-e*2)]],c,1.25+e);break;
 case 'blood':ring(17,0,3+e*2,c);for(const d of [-1,1])diamond(14+e*3,d*(4+e),1.4,c);break;
 case 'mirror':line([[-2,-5],[5,-5],[8,-2],[7,3],[2,6]],hot,1+e);line([[-1,3],[5,-3]],c,1.6);break;
 case 'piston':for(let j=0;j<3;j++)rect(5+e*2,-4+j*3,3,1.6,metal);break;
 case 'orbit':for(let j=0;j<3;j++){const a=j*TAU/3+e*2;diamond(16+Math.cos(a)*5,Math.sin(a)*5,1.2,c)}break;
 case 'reel':ring(-4,0,3.2,hot);for(let j=0;j<4;j++){let a=j*TAU/4+e*2;line([[-4,0],[-4+Math.cos(a)*3,Math.sin(a)*3]],c,.8)}break;
 case 'fork':for(const d of [-1,1])line([[10,d*4.5],[15,d*(4.5+e)],[21,d*4.5]],hot,1+e);break;
 case 'threads':for(const d of [-1,1])line([[-6,d*5],[0,Math.sin(e*2)*d*2],[6,-d*5]],hot,.8+e*.6);ring(0,0,3+e,c);break;
 case 'hinge':{const x=6*clamp(motion.baltheonForm||0,0,1);for(let j=0;j<3;j++)rect(1+j*2.5+x*.25,-1.5,.7,3,hot);diamond(10+x,0,1+e,c);break}
 case 'hammer':for(const d of [-1,1]){rect(12-e*2,d*4.9-1,3.5,2,metal);line([[16,d*4.9],[20,d*4.9]],hot,1+e)}break;
 case 'optic':for(const d of [-1,1])line([[5,d*5],[10,d*(5+e)],[17,d*4],[21,0]],hot,1+e*.5);break;
 case 'lantern':for(let j=0;j<3;j++)line([[10+j*4,-3],[10+j*4,3]],hot,.65+e);break;
 case 'flail':for(let j=0;j<3;j++)diamond(3+j*4,Math.sin(e*3+j)*2,1.2,metal);break;
 case 'relay':ring(0,0,4+e*2,c);for(let j=0;j<3;j++)diamond(-5+j*5,-5,1.1+e*.7,hot);break;
 case 'gravity':for(const d of [-1,1])line([[0,d*9],[7,d*(8+e*2)],[12,d*4]],hot,1+e);ring(4,0,3+e,c);break;
 case 'twin':for(const d of [-1,1])line([[-2,d],[5,d*(2+e)],[12,d*(3+e)]],hot,1+e*.6);break;
 case 'bloom':for(let j=0;j<6;j++){const a=j*TAU/6;diamond(15+Math.cos(a)*(4+2*e),Math.sin(a)*(4+2*e),1.2,c)}break;
 }
 g.restore();
}
function weaponArt(g,style,size,c,action=0,char=-1,nocked=true,side=1,motion=null){
 g.save();g.scale(size/32,size/32);g.lineJoin='round';g.lineCap='round';
 // The local +X direction is never mirrored. Only the perpendicular side is
 // projected, so the grip, tip and projectile transform remain identical.
 const projected=WEAPON_EDGE_SECTIONS[style]!=null&&style!=='arrow';
 if(style==='arrow')g.scale(1,side<0?-1:1);
 if(projected){weaponEdgeCore(g,style,side,c,char,motion);if(Math.abs(side)<1e-5){g.restore();return}g.scale(1,side)}

 if(ARMAMENTS[char]&&weapons[ARMAMENTS[char].family].style===style&&uniqueWeaponArt(g,char,style,c,action,nocked,side,motion)){if(isGun(style))drawOriginGunCycle(g,char,side,c,motion);else drawOriginSpecial(g,style,c,motion,projected||style==='arrow'?1:side);g.restore();return}
 const poly=(pts,fill,edge='#101923',w=.9)=>{g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath();if(fill){g.fillStyle=fill;g.fill()}if(edge){g.strokeStyle=edge;g.lineWidth=w;g.stroke()}};
 const line=(pts,color,w=1)=>{g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.strokeStyle=color;g.lineWidth=w;g.stroke()};
 const disk=(x,y,r,fill,edge='#101923')=>{g.beginPath();g.arc(x,y,r,0,TAU);g.fillStyle=fill;g.fill();if(edge){g.strokeStyle=edge;g.lineWidth=.8;g.stroke()}};
 const dark='#293740',steel='#a7b8be',edge='#edf3f1';
 switch(style){
 case 'slash':case 'great':case 'dagger':{
   const tip=WEAPON_TIP[style],root=style==='dagger'?-3:-5,w=style==='great'?5.3:style==='dagger'?3.2:3.4;
   poly([[-15,-2],[root,-2],[root,2],[-15,2]],dark);
   line([[-13,-.8],[-8,-.8]],'#687a80',1.15);
   poly([[root,-w],[tip-4,-w],[tip,0],[tip-7,w*.72],[root,w]],steel);
   poly([[root,-w],[tip-4,-w],[tip,0],[root,-.1]],'#dce5e5',null);
   line([[root,-w],[tip-4,-w],[tip,0]],edge,.9);
   poly([[root-2,-w-1.5],[root+1,-w-1.5],[root+1,w+1.5],[root-2,w+1.5]],dark);
   line([[root-1,-w],[root-1,w]],c,.9);break;
 }
 case 'thrust':poly([[-18,-1.7],[17,-1.7],[17,1.7],[-18,1.7]],dark);line([[-16,-.5],[14,-.5]],'#869ba1',1);line([[-13,0],[-7,0]],c,1.5);poly([[15,-3.8],[23,-3.8],[27,0],[19,3.8],[15,2]],steel);line([[16,-3.5],[23,-3.5],[27,0]],edge,.9);break;
 case 'orb':poly([[-19,-1.8],[10,-1.8],[10,1.8],[-19,1.8]],dark);line([[-14,-.5],[4,-.5]],'#8c9fa6',1);poly([[9,-5],[17,-5],[22,-2],[22,2],[17,5],[9,5]],'#465960');poly([[13,-2.6],[19,-2.6],[19,2.6],[13,2.6]],c);line([[10,-4],[17,-4]],edge,.75);break;
 case 'rune':poly([[-11,-8],[10,-8],[12,-6],[12,8],[-9,8],[-11,6]],'#33434c');poly([[-8,-5],[8,-5],[8,4],[-8,4]],'#202c34');line([[-6,-3],[5,-3],[5,0],[-2,0]],c,1.1);line([[-6,2],[1,2]],'#82989e',.8);line([[-8,6],[-3,6]],steel,.8);break;
 case 'sniper':poly([[-17,-4],[-9,-4],[-5,-2],[3,-3],[14,-3],[14,2],[3,2],[-1,4],[-6,4],[-8,1],[-17,1]],'#4f5d53');poly([[14,-1.8],[25,-1.8],[25,1.8],[14,1.8]],dark);poly([[-8,-8],[3,-8],[3,-5],[-8,-5]],'#26343c');line([[-6,-6],[1,-6]],c,.85);line([[4,-1.5],[12,-1.5]],'#b0bfba',.8);break;
 case 'bullet':poly([[-13,-4],[-6,-4],[-4,-6],[5,-6],[9,-3],[14,-3],[14,1],[4,1],[1,5],[-2,5],[-4,1],[-6,7],[-9,7],[-8,0],[-13,0]],'#53646d');poly([[-3,-8],[4,-8],[5,-6],[-3,-6]],dark);line([[0,-4],[7,-4]],c,1.2);break;
 case 'bash':poly([[-12,-11],[-9,-14],[10,-14],[15,-10],[16,10],[10,14],[-9,14],[-12,11]],'#53636d');poly([[-8,-10],[10,-10],[12,-7],[12,7],[10,10],[-8,10]],'#73858c');poly([[2,-8],[10,-8],[10,-3],[2,-3]],'#253740');line([[3,-6],[9,-6]],'#9fbac1',1);line([[-8,10],[9,10]],c,1.3);break;
 case 'arrow':{
   const pull=clamp(action,0,1),draw=-6-6*pull,top=[-2-pull,-18+pull],bottom=[-2-pull,18-pull];
   line([[7,0],[6,-6],top,[6,-10]],dark,3);line([[7,0],[6,6],bottom,[6,10]],dark,3);
   line([[6,-6],top],steel,1.2);line([[6,6],bottom],steel,1.2);
   disk(top[0],top[1],2.5,'#667b83');disk(bottom[0],bottom[1],2.5,'#667b83');
   line([top,[draw,0],bottom],'#d8e4e3',.8);if(nocked)arrowArt(g,draw+25,25,c);break;
 }
 case 'fist':poly([[-6,-5],[1,-6],[6,-3],[6,3],[1,6],[-6,5]],dark);line([[2,-3],[2,3]],c,1.2);break;
 }
 // Signature components within the shared family silhouette: do not move grip,
 // muzzle, bowstring, or collision anchors. Different core shapes, not badges.
 if(ARMAMENTS[char]&&weapons[ARMAMENTS[char].family].style===style){
 switch(char){
 case 0:line([[-2,-1],[7,-1],[12,0],[16,0]],c,1.1);line([[3,-2.3],[8,-2.3]],edge,.65);break;
 case 1:poly([[-6,-4],[-2,-4],[1,-1],[-2,2],[-6,2]],'#776b91');line([[-5,-3],[-3,-3],[-1,-1],[-3,1],[-5,1]],c,.9);line([[3,-3],[6,-3],[6,2]],'#f0d7b0',.8);break;
 case 2:poly([[12,-3],[16,-4],[20,0],[16,4],[12,3]],'#c7d8d6');poly([[14,-2],[19,0],[14,2]],c,null);break;
 case 3:poly([[-2,-5],[4,-5],[7,-3],[5,-1],[-2,-1]],'#435748');disk(1,-3,1.35,c,null);disk(4,-3,1.1,'#d1ed98',null);break;
 case 4:poly([[-3,-5],[6,-5],[8,-3],[6,-1],[-3,-1]],'#334951');line([[-1,-3],[5,-3]],c,1.3);line([[7,-2],[10,-2]],edge,.65);break;
 case 5:poly([[-5,-8],[1,-10],[8,-6],[8,4],[1,9],[-5,6]],'#485965');line([[-5,-7],[1,-9],[7,-5]],c,1.1);line([[7,3],[1,8],[-5,5]],c,1.1);break;
 case 6:poly([[-2,-3.4],[7,-3.4],[11,-1.2],[7,1.4],[-2,1.4]],'#665148');line([[-1,-1],[7,-1],[10,0]],c,1.6);line([[13,-2.7],[17,-2.7]],'#ffdf9d',.85);break;
 case 7:line([[-1,-1.8],[3,-1.8],[6,0]],c,1.0);line([[-1,1.6],[2,1.6]],'#726489',.8);break;
 case 8:line([[9,-.7],[14,-.7],[17,-2.2],[21,-2.2],[24,0]],c,1.1);line([[17,1.1],[22,.8]],'#e1fcff',.8);break;
 case 9:disk(1,-13,1.1,c,null);disk(1,13,1.1,c,null);line([[7,-3],[7,3]],c,1.3);break;
 case 10:poly([[12,-3],[17,-4],[21,0],[17,4],[12,3],[15,0]],'#854b60');poly([[16,-2.2],[19,0],[16,2.2],[13,0]],c,null);break;
 case 11:poly([[-6,-4],[6,-4],[7,0],[2,3],[-5,2]],'#4e6d79');line([[-5,-3],[6,-3],[2,2],[-5,-3]],c,.9);line([[2,2],[7,0]],edge,.7);break;
 case 12:line([[5,-1],[12,-1]],c,1.0);line([[16,-.8],[24,-.8]],'#e1e7ce',.65);disk(-3,-6,1.1,c,null);break;
 }
 }
 if(!isGun(style))drawOriginSpecial(g,style,c,motion,projected||style==='arrow'?1:side);
 g.restore();
}

// L5 END WEAPON ART

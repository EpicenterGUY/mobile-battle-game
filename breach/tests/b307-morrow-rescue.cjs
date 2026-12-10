// Run: node breach/tests/b307-morrow-rescue.cjs [--report]
// B307 Morrow rescue rework gate. Stage 1 reproduces line-of-sight and Q target defects.
const {runEngine}=require('./engine-harness.cjs');
const REPORT=process.argv.includes('--report');
const mock="\nconst noop=()=>{}, nodes=new Map(), grad={addColorStop:noop};\nconst cvStub=new Proxy({measureText:t=>({width:String(t).length*7}),createLinearGradient:()=>grad,createRadialGradient:()=>grad,createPattern:()=>null},{get:(o,k)=>k in o?o[k]:noop,set:(o,k,v)=>{o[k]=v;return true;}});\nfunction elem(id=''){return {id,style:{setProperty:noop,removeProperty:noop,getPropertyValue:()=>''},classList:{add:noop,remove:noop,toggle:noop,contains:()=>false},dataset:{},hidden:true,value:id==='arena'?'yard':id==='gear'?'sensor':'',width:960,height:411,innerHTML:'',textContent:'',addEventListener:noop,removeEventListener:noop,setAttribute:noop,removeAttribute:noop,appendChild:noop,querySelector:()=>elem(),querySelectorAll:()=>[],closest:()=>elem(),getContext:()=>cvStub,getBoundingClientRect:()=>({left:0,top:0,width:960,height:411}),focus:noop};}\nconst document={getElementById:id=>{if(!nodes.has(id))nodes.set(id,elem(id));return nodes.get(id)},querySelector:()=>elem(),querySelectorAll:()=>[],createElement:()=>elem(),addEventListener:noop,documentElement:elem(),body:elem(),hidden:false};\nconst localStorage={getItem:()=>null,setItem:noop},innerWidth=960,innerHeight=411,devicePixelRatio=2,window={},navigator={},location={protocol:'https:',hostname:'localhost'},addEventListener=noop,requestAnimationFrame=noop,matchMedia=()=>({matches:false,addEventListener:noop});\nlet B45_AUTO=true;\n";
const body=String.raw`
soundEnabled=false;deckMode='practice';selected=52;start();
const report={};let checks=0;const ok=(v,m)=>{if(!v)throw Error(m);checks++;};
function setup(face,x=2400){elapsed=50;resetTactics();walls=[];platforms=[{x:0,y:750,w:W}];shots=[];fx=[];heroFields.length=0;uid=0;me=make(52,0,x,true);const a=me;actors=[a];resetIdentity(a);a.protect=0;a.ground=true;a.y=a.py=750;a.vx=a.vy=0;a.face=a.moveFace=face;a.angle=face>0?0:Math.PI;a.ult=100;a.cool=[0,0,0,0,0];return a;}
function unit(a,dx,team,ratio=1,hero=3){const b=make(hero,team,a.x+dx);resetIdentity(b);b.y=b.py=750;b.protect=0;b.dummy=true;b.ground=true;b.vx=b.vy=0;b.hp=maxHP(b)*ratio;actors.push(b);return b;}
function wall(x){const w={id:walls.length+1,x,y:645,w:18,h:105,hp:999,max:999};walls.push(w);return w;}
function tick(t){for(let j=0;j<Math.round(t*120);j++){elapsed+=1/120;updateHeroFields(1/120);simulateShots(1/120);}}
const cast=(a,k,p)=>{a.qaCastPoint=p;a.cool[k]=0;if(k===2)a.ult=100;const r=skill(a,k);a.qaCastPoint=null;return r;};
// Stage 1 (reproduction). bodyContact() already requires clearLine to the nearest body point or the
// body center, so a full-height wall blocks S1/E/Q healing. Low cover leaves the upper body visible.
report.cover=[];report.qRetarget=[];
for(const face of [-1,1])for(const [label,h] of [['none',0],['low',40],['full',105]]){
 const row={face,cover:label};
 for(const k of [0,1,2]){
  const a=setup(face);if(h)walls.push({id:1,x:a.x+face*80-(face<0?18:0),y:750-h,w:18,h,hp:999,max:999});
  const b=unit(a,face*(k===2?170:150),0,.25);if(k===1)tenthGain(a);const old=b.hp;cast(a,k,{x:a.x+face*55,y:a.y-28});if(k===2)tick(.7);
  row['s'+k]=+(b.hp-old).toFixed(2);
 }
 report.cover.push(row);
 if(label==='full')ok(row.s0===0&&row.s1===0&&row.s2===0,'full wall blocks Morrow healing '+face);
 if(label==='none')ok(row.s0>0&&row.s1>0&&row.s2>0,'open control heals '+face);
}
// Q: the most critical ally at cast is pushed out of the zone before the 0.55s follow-up.
for(const face of [-1,1]){
 const a=setup(face),u=unit(a,face*120,0,.2),v=unit(a,face*200,0,.6);const uh=u.hp,vh=v.hp,first={u:0,v:0};cast(a,2,{x:a.x+face*150,y:a.y-28});tick(.05);first.u=+(u.hp-uh).toFixed(2);first.v=+(v.hp-vh).toFixed(2);
 const u1=u.hp,v1=v.hp;u.x=a.x+face*420;tick(.6);
 report.qRetarget.push({face,firstPulse:first,followCritical:+(u.hp-u1).toFixed(2),followOther:+(v.hp-v1).toFixed(2),
  failCue:fx.some(f=>/Fail|Lost/.test(f.style||f.type||''))});
}
return {checks,report};`;
const r=runEngine(mock,body);
console.log(JSON.stringify(r,null,1));

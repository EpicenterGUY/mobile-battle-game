function createQA(html){
 const noop=()=>{}, elements=new Map(), ctx=new Proxy({}, {get:(t,k)=>k==='measureText'?()=>({width:10}):noop,set:(t,k,v)=>(t[k]=v,true)});
 function el(id=''){if(elements.has(id))return elements.get(id);const e={value:({doctrine:'개척자',minor1:'0',minor2:'1',tacticSelect:'0',matchMode:'1',weapon:'검'})[id]||'',style:{setProperty:noop},dataset:{},classList:{add:noop,remove:noop,toggle:noop,contains:()=>false},hidden:true,children:[],add:noop,addEventListener:noop,removeEventListener:noop,append:noop,appendChild:noop,replaceChildren:noop,setAttribute:noop,removeAttribute:noop,querySelector:()=>el('generic'),querySelectorAll:()=>[],getContext:()=>ctx,getBoundingClientRect:()=>({width:960,height:540,left:0,top:0}),closest:()=>null};e.firstChild=e.lastChild=e.parentElement=e;elements.set(id,e);return e}
 const document={getElementById:el,body:el('body'),documentElement:el('root'),querySelector:()=>el('generic'),querySelectorAll:()=>[],createElement:()=>el('created'),addEventListener:noop,hidden:false};
 const window={addEventListener:noop,removeEventListener:noop,devicePixelRatio:1,innerWidth:960,innerHeight:540};
 const env={document,window,localStorage:{getItem:()=>null,setItem:noop},navigator:{onLine:true},location:{search:'',protocol:'file:'},requestAnimationFrame:noop,cancelAnimationFrame:noop,matchMedia:()=>({matches:false,addEventListener:noop}),performance:{now:()=>0},innerWidth:960,innerHeight:540,devicePixelRatio:1,addEventListener:noop,Option:function(){},URLSearchParams:function(){this.has=()=>false;this.get=()=>null},setTimeout:noop,clearTimeout:noop};
 const scripts=[...html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)].filter(m=>m[1].trim());
 if(scripts.length!==1)throw Error('unexpected script count');
 let code=scripts[0][1].replace("menu();loadoutDesc();bindSfx();bindImpactMotion();","");
 for(const asset of ['render/scene-cache.js','render/battlefield-art.js','render/projectile-art.js','render/aim-preview.js','render/skill-fx.js','render/mutation-clips.js','render/combat-fx.js','render/motion-clips.js','render/character-body.js','render/weapon-rig.js','render/weapon-art.js','data/equipment.js','data/mutations.js','data/roster.js','ui/hud.js','ui/combat-input.js','ui/joystick.js','core/math.js'])if(html.includes('<script src="./'+asset+'"></script>')){
  const fs=process.getBuiltinModule('node:fs'),path=process.getBuiltinModule('node:path');
  const roots=[path.join(process.cwd(),'metamorph'),process.cwd(),path.resolve(path.dirname(process.argv[1]||'.'),'..')];
  const file=roots.map(root=>path.join(root,asset)).find(file=>fs.existsSync(file));
  if(!file)throw Error('Origin module not found: '+asset+'; run from repository root');
  code=fs.readFileSync(file,'utf8')+'\n'+code;
 }
 return new Function(...Object.keys(env),code+"\n"+engine.toString()+"\nreturn engine();")(...Object.values(env));
}
function engine(){
 const cache=new Map();
 function run(config){
 const {left,right,levelA=1,levelB=levelA,distance=8,seconds=20,seed=1,hz=40,geometry='open',ultimate='cold'}=config;
 if(![40,120].includes(hz)||!Array.isArray(left)||!Array.isArray(right)||left.length!==right.length||![1,2,3].includes(left.length)||[...left,...right].some(i=>!Number.isInteger(i)||!C[i])||![levelA,levelB].every(x=>Number.isInteger(x)&&x>=1&&x<=10)||!['open','cover'].includes(geometry)||!['cold','ready'].includes(ultimate)||!Number.isFinite(seconds)||seconds<=0||seconds>120||!Number.isFinite(distance)||distance<2||distance>28)throw Error('invalid scenario');
 let state=seed>>>0||1;const prev=Math.random;Math.random=()=>{state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296};
 try{
 elapsed=0;motionClock=0;labMode=true;labPaused=false;labConfig={mode:'ai'};labTrial=null;labLedger=null;labComboRun=null;labContext=null;running=false;matchTeamSize=left.length;selected=left[0];rosterRotation=0;players=[];fx=[];shots=[];summons=[];summonUid=0;signals=[];tracks=[];logs=[];resources=[];uid=0;aiCounts={};fieldEvent=null;fieldEventHistory=[];nextObj=Infinity;phase=0;aim=-1;joyId=null;joyVec=null;attackPointer=null;buildings=[];landmarks=[];interiorBins=Array.from({length:16},()=>[]);gates=[];environmentFields=[];facilities=[];trees=[];
 walls=[{x:60,y:60,w:40,h:1,edge:true,kind:'stone'},{x:60,y:99,w:40,h:1,edge:true,kind:'stone'},{x:60,y:61,w:1,h:38,edge:true,kind:'stone'},{x:99,y:61,w:1,h:38,edge:true,kind:'stone'}];edgeWalls=[...walls];if(geometry==='cover')walls.push({x:79.4,y:75,w:1.2,h:3,cover:'low',kind:'stone'},{x:79.4,y:82,w:1.2,h:3,cover:'low',kind:'stone'});
 indexWalls();indexTrees();if(!cache.has(geometry)){buildNav();buildReachable();cache.set(geometry,{nav:nav.slice(),reachable:reachable.slice()})}nav=cache.get(geometry).nav.slice();reachable=cache.get(geometry).reachable.slice();circle={x:80,y:80,r:30};nextCircle={...circle};zonePlan=[];sectorGoal={x:80,y:80};visAt=-99;fogAt=-99;cameraImpulse=null;
 for(const [i,ch] of [...left,...right].entries()){const team=i<left.length?0:1,slot=i%left.length,p=make(i,{x:80+(team?1:-1)*distance/2,y:80+(slot-(left.length-1)/2)*3});p.char=ch;p.weapon=legalWeapon(ch);p.level=team?levelB:levelA;p.teamId=left.length>1?team:null;initAI(p);p.doctrine=doctrines[0];p.minors=validMinors(0,1);p.tacticId=0;p.parts=0;p.statCache=null;p.hp=stats(p).max;p.cd[3]=ultimate==='ready'?0:C[ch].cd[3];p.facing=team?Math.PI:0;players.push(p)}
 me=players[0];const max=players.map(p=>stats(p).max),steps=Math.round(seconds*hz);let firstKO=null;const oldOpponent=labOpponent;labOpponent=()=>{};
 try{for(let i=0;i<steps;i++){for(const p of players){p.px=p.x;p.py=p.y;if(!p.alive||p.cast||p.action||p.think>elapsed)continue;const e=aiThreat(p)||players.filter(q=>q.alive&&isEnemy(p,q)).sort((a,b)=>dist(p,a)-dist(p,b)||a.id-b.id)[0];if(e){p.think=elapsed+.22;fightAI(p,e)}}tick(1/hz);if(firstKO===null&&players.some(p=>!p.alive))firstKO=elapsed;if(players.every(p=>!p.alive||p.id<left.length)||players.every(p=>!p.alive||p.id>=left.length))break}}finally{labOpponent=oldOpponent}
 const rows=players.map((p,i)=>({char:p.char,name:C[p.char].name,level:p.level,hp:p.hp,max:max[i],shield:p.shield,damage:p.damage,casts:p.spell,hits:p.hit,kills:p.kills,alive:p.alive,support:p.teamSupport}));if(rows.some(p=>![p.hp,p.max,p.shield,p.damage,p.casts,p.hits].every(Number.isFinite)))throw Error('nonfinite');return {config,elapsed,firstKO,rows};
 }finally{Math.random=prev;running=false}
 }
 return {run,names:C.map(c=>c.name),step:STEP};
}
module.exports={createQA};
if(require.main===module){const fs=require('node:fs'),path=require('node:path'),qa=createQA(fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'));const config=process.argv[2]?JSON.parse(process.argv[2]):{left:[0],right:[5],seconds:20};console.log(JSON.stringify(qa.run(config),null,2));}

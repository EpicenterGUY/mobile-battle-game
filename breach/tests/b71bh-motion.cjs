const fs=require('node:fs');const path=require('node:path');
const html=fs.readFileSync(path.join(__dirname,'..','index.html'),'utf8');
const count=(()=>{const assert=(v,m)=>{if(!v)throw Error(m);count++;};let count=0;
const script=html.slice(html.indexOf('<script>')+8,html.lastIndexOf('</script>'));new Function(script);count++;
const fn=(name)=>{const start=script.indexOf('function '+name+'(');if(start<0)throw Error(name);const tail=script.slice(start);const line=tail.split('\n')[0];return line.endsWith('}')?line:tail.slice(0,tail.indexOf('\n}')+2);};
const shield=new Function('let elapsed=10;const b47Live=a=>a.hp>0;'+fn('b66nShield')+';return b66nShield;')();
const a={hero:54,hp:50,face:1,nShield:{hp:70,max:100,until:13,face:-1}};const q=a.nShield;
assert(shield(a)===q&&q.face===1,'forward');a.face=-1;assert(shield(a)===q&&q.face===-1&&q.hp===70&&q.until===13,'flip preserves resource');a.face=1;assert(shield(a).face===1,'flip back');q.hp=0;assert(shield(a)===null,'broken');q.hp=70;a.hp=0;assert(shield(a)===null,'dead');a.hp=50;q.until=10;assert(shield(a)===null,'expired');
const depth=new Function('const b66d1dPaired=()=>true,b437r3Depth=()=>0,bladeEase=x=>x,clamp=(x,l,h)=>Math.max(l,Math.min(h,x));'+fn('b472OffDepth')+';return b472OffDepth;')();
assert(depth({hero:3,guard:0,castTime:0,reload:0,flash:.07},{b66d1dRest:true})===1,'aegis rear depth during shot');assert(depth({hero:3,guard:1,castTime:0,reload:0},{})===0,'guard visible');
const gun=new Function('const HERO=Array.from({length:60},()=>({ammo:6})),clamp=(x,l,h)=>Math.max(l,Math.min(h,x));'+fn('b71bhGunArm')+';return b71bhGunArm;')();
for(const face of [-1,1]){const a={hero:55,flash:.07,attack:.1,shot:.3,castTime:0,reload:0,knock:0,dash:0};const rig={flip:face,front:{x:face*13,y:-24},rear:{x:face*8,y:-27},def:{front:[20,0]}};assert(gun(a,rig,0,-30).front===rig.front,'two handed grip');rig.def={};const p=gun(a,rig,0,-30);assert(p.front.x===-face*4&&p.front.y===-13,'single handed rest');a.reload=1;assert(gun(a,rig,0,-30)===null,'reload preserved');a.reload=0;a.hero=19;assert(gun(a,rig,0,-30)===null,'dual preserved');a.hero=3;assert(gun(a,rig,0,-30)===null,'shield preserved');}
const drawCalls=[];const art=new Function('drawCalls','let reduceMotion=false,visualDensity=0;const TAU=Math.PI*2,clamp=(x,l,h)=>Math.max(l,Math.min(h,x)),ctx={save(){},restore(){},translate(){},rotate(){},globalAlpha:1},line=(...a)=>drawCalls.push(a),poly=(...a)=>drawCalls.push(a),arcLine=(...a)=>drawCalls.push(a);'+fn('b71bhArt')+';return b71bhArt;')(drawCalls);
for(const [hero,style] of [[54,'nHammerArc'],[55,'nCorridorOpen'],[56,'nLedger'],[57,'nLayer'],[58,'sgFinish'],[58,'sgDash'],[58,'sgSmoke'],[59,'mlFire'],[59,'mlBrace']]){const old=drawCalls.length;art({hero,style,life:.2,max:.4,r:50,x:0,y:0,color:'#fff',angle:0});assert(drawCalls.length>old,style);}
assert(script.includes('j===4?1.65:3'),'narrow frontal blade');assert(script.includes('launch?.launchX??a.x'),'muzzle effect origin');assert(script.includes("if(a.hero===58){b437r4Main(a,rig,ink,!!previewRig,true);"),'katana before hand');return count;})();
console.log('B71bh: '+count+' isolated assertions passed');

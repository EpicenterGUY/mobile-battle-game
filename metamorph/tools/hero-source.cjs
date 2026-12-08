// Local bounded character lookup. Usage: node metamorph/tools/hero-source.cjs 카이른
'use strict';
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'..');
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
const assets=['data/roster.js','data/mutations.js','data/equipment.js'];
const ctx=vm.createContext(Object.create(null),{codeGeneration:{strings:false,wasm:false}});
for(const file of assets)vm.runInContext(read(file),ctx,{filename:file,timeout:2000});
const data=vm.runInContext('JSON.stringify({C,MUT,ARMAMENTS})',ctx,{timeout:2000});
const {C,MUT,ARMAMENTS}=JSON.parse(data);
const arg=process.argv[2];
if(!arg){console.error('Usage: node metamorph/tools/hero-source.cjs <exact Korean name or zero-based ID>');process.exit(2)}
const id=/^\d+$/.test(arg)?Number(arg):C.findIndex(c=>c.name===arg);
if(!Number.isInteger(id)||!C[id]){console.error('Unknown hero: '+arg);process.exit(2)}
const hero=C[id],arm=ARMAMENTS[id],keys=['Q','W','E','R'];
console.log('ID '+id+' | '+hero.name+' | '+arm.name+' ('+arm.family+')');
console.log('Initial registration; later runtime overrides may exist.');
for(let k=0;k<4;k++)console.log(keys[k]+' '+hero.skills[k]+' | '+MUT[id][k].map((v,i)=>i+':'+v[0]+' ['+v[2]+']').join(' / '));
const escape=s=>s.replace(/[.*+?^$(){}|[\]\\]/g,'\\$&');
const name=new RegExp(escape(hero.name));
const indexed=new RegExp('\\b(?:C|MUT|ADAPT|OVER|REVERSE|ARMAMENTS|SKILL_CLIPS|MUTATION_CLIPS|BASE_MOTIONS|AI_BUILDS)\\s*\\[\\s*'+id+'\\s*\\]|\\b(?:char|ch)\\s*===?\\s*'+id+'\\b');
for(const file of [...assets,'index.html','ui/hud.js','ui/combat-input.js','render/weapon-art.js','render/weapon-rig.js','render/character-body.js','render/motion-clips.js','render/combat-fx.js','render/mutation-clips.js','render/skill-fx.js','render/aim-preview.js','render/projectile-art.js','render/battlefield-art.js','render/scene-cache.js']){
 const lines=read(file).split(/\r?\n/);
 const hits=[];
 for(let i=0;i<lines.length;i++){
  const line=lines[i],m=name.exec(line)||indexed.exec(line);
  if(!m)continue;
  const at=m.index,start=Math.max(0,at-60);
  hits.push({line:i+1,excerpt:(start?'…':'')+line.slice(start,start+180)+(line.length>start+180?'…':'')});
 }
 console.log('\n'+file+' | '+hits.length+' direct hits (first 8; not exhaustive)');
 for(const h of hits.slice(0,8))console.log(h.line+': '+h.excerpt);
}
console.log('\nUse tools/source_slice.py --file PATH --lines START END for bounded inspection.');

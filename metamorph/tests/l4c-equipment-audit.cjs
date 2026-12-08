// L4c: compare original equipment registration and bounded hero lookup.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),{execFileSync}=require('node:child_process');
const root=path.resolve(__dirname,'..'),base='cecf2222b53116e94620feb39b0552797b5f657a';
const html=execFileSync('git',['show',base+':metamorph/index.html'],{cwd:root,encoding:'utf8',maxBuffer:8*1024*1024});
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
const a=html.indexOf('// One signature armament per character;'),b=html.indexOf('const PROC_RULES=',a);
assert.ok(a>=0&&b>a);
const run=src=>new Function(read('data/roster.js')+'\n'+read('data/mutations.js')+'\n'+src+'\nreturn {C,ARMAMENTS,weapons,cores,marks,FRAMES,UNIQUE_FRAMES,FRAME_LINKS,SYNERGIES:SYNERGIES.map(({name,bonus,desc,test})=>({name,bonus,desc,test:test.toString()}))};')();
const old=run(html.slice(a,b)),now=run(read('data/equipment.js'));assert.deepEqual(now,old);
assert.equal(now.ARMAMENTS.length,40);assert.equal(now.FRAMES.length,5);
for(const [i,h] of now.C.entries()){assert.ok(now.weapons[h.allowedWeapons[0]],h.name);assert.equal(h.armament.name,now.ARMAMENTS[i].name)}
const ids=now.UNIQUE_FRAMES.flat().map(f=>f.id);assert.equal(new Set(ids).size,ids.length);
const lookup=arg=>execFileSync(process.execPath,[path.join(root,'tools/hero-source.cjs'),arg],{encoding:'utf8',maxBuffer:128*1024});
for(const i of [0,4,19,39]){const out=lookup(String(i));assert.ok(out.startsWith('ID '+i+' | '+now.C[i].name));assert.ok(out.includes('data/roster.js'));assert.ok(out.includes('data/mutations.js'));assert.ok(out.length<18000);assert.equal(out,lookup(now.C[i].name))}
assert.throws(()=>lookup('999'),e=>e.status===2);
console.log('L4c: 40 armaments, '+Object.keys(now.weapons).length+' weapon families, '+ids.length+' unique frames, '+now.SYNERGIES.length+' synergies, bounded lookup PASS');

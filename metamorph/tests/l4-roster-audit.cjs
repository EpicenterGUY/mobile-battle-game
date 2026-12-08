// L4: compare roster registration (before later runtime patches) against L3c.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),{execFileSync}=require('node:child_process');
const root=path.resolve(__dirname,'..'),base='4215bad90982b085557cdfddb254eac3681aa217';
const html=execFileSync('git',['show',base+':metamorph/index.html'],{cwd:root,encoding:'utf8',maxBuffer:8*1024*1024});
const start=html.indexOf('const C=['),end=html.indexOf('const MUT=[',start);
assert.ok(start>=0&&end>start);
const src=fs.readFileSync(path.join(root,'data/roster.js'),'utf8');
const run=code=>new Function(code+'\nreturn {C,ORIGIN_NEW_HEROES,WAVE9,WAVE10,ENGAGE,TEAM_SKILL_TEXT,teamExamples:C.map((_,i)=>[0,1,2,3].map(k=>teamSkillText(i,k)))};')();
const a=run(html.slice(start,end)),b=run(src);
assert.deepEqual(b,a);
assert.equal(b.C.length,40);
assert.equal(new Set(b.C.map(c=>c.name)).size,40);
for(const c of b.C){
 assert.ok(typeof c.name==='string'&&c.name.length);
 assert.ok(Array.isArray(c.allowedWeapons)&&c.allowedWeapons.length>0);
 for(const k of ['skills','desc','cd'])assert.equal(c[k].length,4,c.name+': '+k);
 assert.ok(c.cd.every(v=>Number.isFinite(v)&&v>0),c.name+' cooldown');
}
assert.equal(b.WAVE9.length,4);assert.equal(b.WAVE10.length,4);
console.log('L4: exact initial roster/patch data comparison, 40 unique IDs by order, 160 QWER slots PASS');

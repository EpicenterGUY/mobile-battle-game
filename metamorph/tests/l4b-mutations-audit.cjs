// L4b: evaluate original and extracted registration without executing combat.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),{execFileSync}=require('node:child_process');
const root=path.resolve(__dirname,'..'),base='434bdb3822524f5a7ee960911703dc8d57847ea3';
const html=execFileSync('git',['show',base+':metamorph/index.html'],{cwd:root,encoding:'utf8',maxBuffer:8*1024*1024});
const roster=fs.readFileSync(path.join(root,'data/roster.js'),'utf8');
const bounds=[['const MUT=[','function overloadCostFraction('],['// Independent deployables:','let summons=[],summonUid=0;'],['const ADAPT_LABEL=','function orbisCount(']];
const parts=bounds.map(([a,b])=>{const i=html.indexOf(a),j=html.indexOf(b,i);assert.ok(i>=0&&j>i);return html.slice(i,j)});
const run=src=>new Function(roster+'\n'+src+'\nreturn {C,ORIGIN_NEW_HEROES,WAVE9,WAVE10,MUT,ADAPT,OVER,REVERSE,SUMMON_TYPES,SUMMON_SKILLS,ADAPT_LABEL,SINGULARITIES};')();
const a=run(parts.join('\n')),b=run(fs.readFileSync(path.join(root,'data/mutations.js'),'utf8'));
assert.deepEqual(b,a);
assert.equal(b.MUT.length,40);
let slots=0,variants=0,summons=0;
for(let ch=0;ch<40;ch++){
 assert.equal(b.MUT[ch].length,4);
 for(let k=0;k<4;k++){
  const row=b.MUT[ch][k];slots++;variants+=row.length;
  assert.equal(row.length,k===b.SUMMON_SKILLS[ch]?7:6);
  for(const v of row){assert.ok(typeof v[0]==='string'&&v[0].length);assert.ok(typeof v[2]==='string'&&v[2].length)}
  if(row[6]){assert.equal(row[6][2],'summon');assert.equal(row[6][3],ch);summons++}
 }
}
assert.equal(slots,160);assert.equal(summons,40);assert.equal(variants,1000);
console.log('L4b: exact registration comparison, '+slots+' slots, '+variants+' variants, '+summons+' summon slots PASS');

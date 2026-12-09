// L4b: evaluate original and extracted registration without executing combat.
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),{execFileSync}=require('node:child_process');
const root=path.resolve(__dirname,'..'),base='434bdb3822524f5a7ee960911703dc8d57847ea3';
const html=execFileSync('git',['show',base+':metamorph/index.html'],{cwd:root,encoding:'utf8',maxBuffer:8*1024*1024});
const roster=fs.readFileSync(path.join(root,'data/roster.js'),'utf8');
const bounds=[['const MUT=[','function overloadCostFraction('],['// Independent deployables:','let summons=[],summonUid=0;'],['const ADAPT_LABEL=','function orbisCount(']];
const parts=bounds.map(([a,b])=>{const i=html.indexOf(a),j=html.indexOf(b,i);assert.ok(i>=0&&j>i);return html.slice(i,j)});
const run=src=>new Function(roster+'\n'+src+'\nreturn {C,ORIGIN_NEW_HEROES,WAVE9,WAVE10,MUT,ADAPT,OVER,REVERSE,SUMMON_TYPES,SUMMON_SKILLS,ADAPT_LABEL,SINGULARITIES};')();
const a=run(parts.join('\n')),b=run(fs.readFileSync(path.join(root,'data/mutations.js'),'utf8'));
// A13 intentional delta: only these exact descriptions is allowed to differ.
assert.deepEqual(a.MUT[7][2][2],["잔영 교차","잔영을 소모해 적을 유인하는 폭발 · 잔영→지정점 14 이내 직선 경로 확보 시 폭1.6 경로 잔영 위력35% 피해·감속.8초, 잔영 폭발75%. 경로 불가 시 기존 폭발.","nemiaLure",4,1.2,0.85]);
const expected=structuredClone(a);
expected.MUT[7][2][2][1]="잔영과 지정점을 연결하는 교차 검격 · 잔영→지정점 2~14 직선 경로에 폭1.6 검격·감속1.2초. 참가자 적중 시 2초 이속+18%p. 경로 불가 시 잔영 보존.";
assert.deepEqual(a.MUT[4][1][2],["다중 관측망","다음 평타에 관측 추가 · 관측 평타 발동 시 대상 반경3.6 내 다른 적 참가자 관측1 및 추적3초.","orbisAim",125,5,2]);
expected.MUT[4][1][2][1]="다음 참가자 평타에만 강화 피해와 관측 연결 · 반경3.6 내 시야·직선 경로 확보 적 최대2명에게 관측1·추적3초·협공 표식. 연결 시 E CD1초 환급 및 1.5초 이속+12%p.";
assert.deepEqual(a.MUT[5][2][2],["전선 복구","구조력을 회복·정화로 전환 · 구조력30 이상 소비 시 반경5 내 아군 보호막 소비량×.8+증폭×.2 및 감속 해제.","bastionRepair",90,1.2,60]);
expected.MUT[5][2][2][1]="구조력을 자기 회복 또는 방벽 수리에 배분 · 8단위 내 접근 가능한 손상 자기 방벽에 구조력 회복분 우선 배분(회복분1당 방벽 HP2), 남은 회복분은 자기 회복. 구조력30 이상 소비 시 반경5 아군 보호막 소비량×.8+증폭×.2 및 감속 해제.";
assert.deepEqual(b,expected);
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
console.log('L4b: exact registration comparison with three explicit A13 description deltas, '+slots+' slots, '+variants+' variants, '+summons+' summon slots PASS');

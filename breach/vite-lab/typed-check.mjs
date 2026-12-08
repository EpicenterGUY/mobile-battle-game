import assert from 'node:assert/strict';
import vm from 'node:vm';
import { readFileSync } from 'node:fs';
const load = path => {
  const context = vm.createContext({});
  vm.runInContext(readFileSync(new URL(path, import.meta.url),'utf8'),context);
  return context;
};
const legacy=load('./typed/legacy-input-rules.fixture.js'), typed=load('./.typed/input-rules.js');
const canon=x=>JSON.stringify(x);
let samples=0;
function eq(name,args) {
  assert.equal(canon(typed[name](...args)),canon(legacy[name](...args)),name+' '+canon(args));
  samples++;
}
for(const code of ['', 'Space','KeyA','KeyZ','Digit0','Digit9','ArrowLeft','Keya','Numpad1',undefined])
 for(const key of [' ','A','ArrowLeft','1','',undefined]) eq('physicalKey',[{code,key}]);
for(const r of [true,false])for(const h of [true,false])eq('b126eAcceptKey',[r,h]);
for(const h of [[],[true],[false],[true,true],[true,false],[false,true]])eq('b126eCanResume',[h]);
for(const w of [360,800])for(const h of [650,800])eq('b66h4ResizeChanged',[{w:360,h:800},w,h]);
const rect=(left,top,width,height)=>({left,top,right:left+width,bottom:top+height});
for(const [left,right] of [[rect(10,10,40,40),rect(60,10,40,40)],[rect(60,10,40,40),rect(10,10,40,40)],[rect(10,10,40,40),rect(60,90,40,40)]])
 for(let x=-5;x<=120;x+=5)for(let y=0;y<=140;y+=10)for(const prev of [null,'a','d'])eq('b66MoveDirection',[x,y,left,right,prev]);
function transitions(api, sequence, initialKeyboard) {
 const removed=[], el=id=>({id,classList:{remove:name=>removed.push([id,name])}});
 const a=el('A'), b=el('B'), p=new Map(), keyboard=new Set(initialKeyboard), held=new Set(initialKeyboard), order=new Map(), actions=new Map([[9,{el:b}]]);
 const rows=[];let n=0;
 const snapshot=result=>rows.push([result,[...p].map(([id,v])=>[id,v.k,v.el.id,v.order]),[...keyboard],[...held],[...order],removed.slice()]);
 for(const [op,id,k] of sequence) {
  if(op==='set')snapshot(api.breachSetMove(id,k,id===1?a:b,p,keyboard,held,()=>++n));
  if(op==='release')snapshot(api.breachReleaseMove(id,p,keyboard,held));
  if(op==='key')snapshot(api.breachReleaseKeyboard(k,keyboard,order,p,held));
  if(op==='clear')snapshot(api.breachClearInputOwners(p,8,a,keyboard,order,actions).map(([i,e])=>[i,e.id]));
 }
 return rows;
}
for(const start of [[],['a'],['d'],['a','d']])
 for(const k of [null,'a','d']) {
  const seq=[['set',1,'a'],['set',2,'a'],['set',1,k],['key',0,'a'],['release',1],['set',2,'d'],['release',3],['clear',0],['release',2]];
  assert.equal(canon(transitions(typed,seq,start)),canon(transitions(legacy,seq,start)));
  samples++;
 }
console.log(JSON.stringify({inputPolicyParity:samples, runtimeReplacement:false}));

'use strict';
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const start=html.indexOf('function b71eDeposit('),end=html.indexOf('let b71={',start);
if(start<0||end<0)throw Error('missing final rules');
const {b71eDeposit,b71eStep,b71eResult}=vm.runInNewContext(html.slice(start,end)+';({b71eDeposit,b71eStep,b71eResult})');
function test(deposit,step,result){let n=0;const check=(x,msg)=>{if(!x)throw Error(msg);n++};const make=()=>({progress:[0,0],hold:[0,0],openAt:null,idle:0,winner:null});const near=(a,b)=>Math.abs(a-b)<1e-6;
for(let t=0;t<2;t++){const o=1-t;for(let p=0;p<=100;p++)for(const v of [10,15,25]){let a=[0,0];a[t]=p;a[o]=100;const d=deposit(a,t,v);check(d>=p&&d<=100&&d===Math.min(100,p+v+(p<=75?5:0)),"deposit");a[o]=99;check(deposit(a,t,v)===Math.min(100,p+v),"no bonus before gate");}
let st=make();step(st,[true,false],1,1);check(st.openAt===null,"locked");st.progress[t]=100;let presence=[false,false];presence[t]=true;step(st,presence,10,1);check(st.openAt===22&&st.hold[t]===0,"warning");step(st,presence,21,1);check(st.hold[t]===0,"warning hold");step(st,presence,22.5,1);check(near(st.hold[t],.5),"boundary");step(st,presence,32.5,10);check(near(st.hold[t],10.5),"gain");step(st,[true,true],42.5,10);check(near(st.hold[t],10.5),"contest freeze");let opp=[false,false];opp[o]=true;step(st,opp,46.5,4);check(near(st.hold[t],7.5)&&st.hold[o]===0,"unqualified denial");step(st,[false,false],54.5,8);check(near(st.hold[t],7.5),"idle grace");step(st,[false,false],58.5,4);check(near(st.hold[t],6.5),"idle decay");st.progress[o]=100;step(st,opp,68.5,10);check(near(st.hold[o],10)&&st.hold[t]===0,"takeover");check(result(st)===o,"timeout hold");step(st,opp,118.5,50);check(st.winner===o,"win");step(st,presence,200,80);check(st.winner===o&&st.hold[o]===60,"winner immutable");}
let st=make();check(result(st)===-1,"draw");st.progress=[30,20];check(result(st)===0,"early score");st.progress=[100,100];st.openAt=1;st.hold=[1,1+1e-10];check(result(st)===-1,"float tie");return n;}
console.log('B71e final rule checks:',test(b71eDeposit,b71eStep,b71eResult));

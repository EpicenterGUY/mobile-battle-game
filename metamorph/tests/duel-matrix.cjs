'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const {createQA}=require('./native-combat.cjs');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),qa=createQA(html);
const start=Number(process.argv[2]??0),count=Number(process.argv[3]??30),output=process.argv[4]||path.join(__dirname,'matrix-'+start+'.json');
const pairs=[];for(let a=0;a<qa.names.length;a++)for(let b=a+1;b<qa.names.length;b++)pairs.push([a,b]);
if(!Number.isInteger(start)||start<0||start>=pairs.length||!Number.isInteger(count)||count<1)throw Error('invalid chunk');
const rows=[],errors=[];
for(let i=start;i<Math.min(start+count,pairs.length);i++)for(const levelA of [1,5,10])for(const [a,b] of [pairs[i],[...pairs[i]].reverse()]){
 const c={left:[a],right:[b],levelA,seconds:30,hz:40,distance:8,seed:11,ultimate:'cold'};
 try{rows.push({pair:i,...qa.run(c)})}catch(e){errors.push({pair:i,config:c,error:String(e.stack||e)})}
}
const report={sourceSHA256:crypto.createHash('sha256').update(html).digest('hex'),pairCount:pairs.length,start,count:Math.min(count,pairs.length-start),scenarios:rows.length,errors,rows};
fs.writeFileSync(output,JSON.stringify(report,null,2));console.log(JSON.stringify({start,count:report.count,scenarios:rows.length,errors:errors.length,output}));if(errors.length)process.exitCode=1;

"use strict";
const $=id=>document.getElementById(id);
const sections={identity:"기본 정보",stats:"능력치",appearance:"외형",weapon:"무기·파지",motion:"모션",combat:"전투·스킬",effects:"이펙트·음향",ai:"AI",specials:"특수 기믹",evidence:"검수 기록"};
const labels={name:"영문 이름",localizedName:"한글 이름",role:"역할",difficulty:"난이도",health:"체력",moveSpeed:"이동 속도",magazine:"탄창",attackInterval:"공격 간격",reloadSeconds:"장전 시간",cooldowns:"쿨타임",growthProfile:"성장 프로필",grip:"파지 방식",anchors:"파지·발사 좌표",actions:"스킬 목록",visual:"시각 효과",sound:"음향",teamRule:"팀 구분 규칙",densityRule:"밀도 규칙",status:"승인 상태"};
let schema,order,draft,baseline,active,invalid=new Set(),generation=0;
const locked=new Set(["identity.id","identity.legacyIndex","evidence.status"]);
const status=message=>$("status").textContent=message;
function resolve(s){return s?.$ref?schema.$defs[s.$ref.split("/").pop()]:s||{}}
function ensureIdentity(data){
 if(!data||typeof data!=="object"||Array.isArray(data)||data.schemaVersion!==1)throw Error("schemaVersion 1 초안만 지원합니다.");
 if(Object.keys(data).some(k=>k!=="schemaVersion"&&!Object.hasOwn(sections,k))||Object.keys(sections).some(k=>!Object.hasOwn(data,k)))throw Error("필수 설계 분류를 확인하세요.");
 const id=data.identity?.id,slot=data.identity?.legacyIndex;
 if(typeof id!=="string"||!order.some(([i,h])=>h===id&&i===slot))throw Error("동결된 기존 70인 ID 및 슬롯과 일치해야 합니다.");
 if(data.evidence?.status!=="draft")throw Error("draft 상태만 편집할 수 있습니다.");
}
function equalJson(a,b){
 if(a===b)return true;
 if(a===null||b===null||typeof a!=="object"||typeof b!=="object")return false;
 if(Array.isArray(a)||Array.isArray(b))return Array.isArray(a)&&Array.isArray(b)&&a.length===b.length&&a.every((v,i)=>equalJson(v,b[i]));
 const keys=Object.keys(a);return keys.length===Object.keys(b).length&&keys.every(k=>Object.hasOwn(b,k)&&equalJson(a[k],b[k]));
}
function finiteJson(v){
 if(typeof v==="number"&&!Number.isFinite(v))throw Error("유한한 숫자만 입력할 수 있습니다.");
 if(v!==null&&typeof v==="object")Object.values(v).forEach(finiteJson);
 return v;
}
function compare(before,after,path=[]){
 const obj=v=>v!==null&&typeof v==="object"&&!Array.isArray(v);
 if(obj(before)&&obj(after)){
  const out=[];
  for(const k of [...new Set([...Object.keys(before),...Object.keys(after)])].sort()){
   if(!Object.hasOwn(before,k))out.push({path:[...path,k],beforePresent:false,afterPresent:true,after:after[k]});
   else if(!Object.hasOwn(after,k))out.push({path:[...path,k],beforePresent:true,afterPresent:false,before:before[k]});
   else out.push(...compare(before[k],after[k],[...path,k]));
  }
  return out;
 }
 if(equalJson(before,after))return [];
 return [{path,beforePresent:true,afterPresent:true,before,after}];
}
function changes(){
 const rows=baseline&&draft?compare(baseline,draft):[];
 $("changes").hidden=!draft;
 $("change-count").textContent=invalid.size?"잘못된 입력이 있어 비교가 잠겼습니다.":rows.length+"개 변경 항목 (배열은 전체 단위 비교)";
 $("change-list").replaceChildren();
 if(!invalid.size)for(const row of rows.slice(0,50)){
  const li=document.createElement("li");li.textContent=row.path.join(".");$("change-list").append(li);
 }
 if(!invalid.size&&rows.length>50){const li=document.createElement("li");li.textContent="나머지 "+(rows.length-50)+"개는 내보낸 변경안 참조";$("change-list").append(li)}
 $("proposal").disabled=!draft||invalid.size>0||!rows.length;
 return rows;
}
function downloadJson(data,name){
 const blob=new Blob([JSON.stringify(data,null,2)+"\n"],{type:"application/json"}),url=URL.createObjectURL(blob),a=document.createElement("a");
 a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
}
$("proposal").addEventListener("click",()=>{
 if(!draft||invalid.size)return;
 try{
  ensureIdentity(draft);const rows=changes();if(!rows.length)return;
  downloadJson({kind:"breach-design-proposal",version:1,hero:draft.identity.id,slot:draft.identity.legacyIndex,baseline:"imported local draft; not verified runtime",status:"review-only",changes:rows},draft.identity.id+"-change-proposal.json");
  status("검토용 변경안 내보내기 완료 · 원본과 전체 초안을 함께 검수하세요.");
 }catch(e){status("변경안 내보내기 실패: "+e.message)}
});
function sync(){ changes(); $("export").disabled=!draft||invalid.size>0; if(invalid.size)status("JSON 또는 숫자 입력 오류 "+invalid.size+"개. 수정 후 내보낼 수 있습니다."); else status("편집 가능 · 정식 스키마 및 품질 검수 미완료");}
function field(parent,key,value,s,path,container){
 s=resolve(s);const name=path.join(".");
 if(value!==null&&typeof value==="object"&&!Array.isArray(value)){
   const box=document.createElement("fieldset"),legend=document.createElement("legend");
   legend.textContent=labels[key]||key;box.append(legend);
   for(const k of Object.keys(value))field(value,k,value[k],s.properties?.[k],[...path,k],box);
   container.append(box);return;
 }
 const label=document.createElement("label"),caption=document.createElement("span");caption.textContent=labels[key]||key;label.append(caption);
 let control,parse;
 if(Array.isArray(s.enum)&&s.enum.every(x=>typeof x==="string")&&(value===null||typeof value==="string"&&s.enum.includes(value))){
   control=document.createElement("select");
   for(const item of [null,...s.enum]){const o=document.createElement("option");o.value=item??"";o.textContent=item??"미입력";control.append(o)}
   control.value=value??"";parse=()=>control.value||null;
 }else if((s.type==="number"||s.type==="integer")&&(value===null||typeof value==="number")){
   control=document.createElement("input");control.type="number";control.step=s.type==="integer"?"1":"any";control.value=value??"";
   parse=()=>{if(control.validity.badInput)throw Error("number");if(control.value==="")return null;const n=Number(control.value);if(!Number.isFinite(n)||(s.type==="integer"&&!Number.isInteger(n)))throw Error("number");return n};
 }else if(s.type==="string"&&(value===null||typeof value==="string")){
   control=document.createElement("textarea");control.value=value??"";control.placeholder="미입력";parse=()=>control.value===""?null:control.value;
 }else{
   control=document.createElement("textarea");control.className="json";control.value=JSON.stringify(value,null,2);parse=()=>finiteJson(JSON.parse(control.value));
 }
 control.setAttribute("data-field",name);control.disabled=locked.has(name);
 control.addEventListener("input",()=>{try{parent[key]=parse();invalid.delete(name);control.removeAttribute("aria-invalid")}catch{invalid.add(name);control.setAttribute("aria-invalid","true")}sync()});
 label.append(control);container.append(label);
}
function show(key){
 if(invalid.size){status("현재 분류의 입력 오류를 수정한 뒤 이동하세요.");return}
 active=key;$("heading").textContent=sections[key];$("panel").hidden=false;
 const root=$("fields");root.replaceChildren();
 field(draft,key,draft[key],schema.properties[key],[key],root);
 for(const btn of $("tabs").children)btn.setAttribute("aria-pressed",String(btn.dataset.key===key));
}
async function init(){
 try{
 const [s,r]=await Promise.all([fetch("../standards/hero.schema.json"),fetch("../standards/roster-order.json")]);
 if(!s.ok||!r.ok)throw Error("설계 규격을 읽을 수 없습니다.");
 schema=await s.json();order=(await r.json()).order;
 if(!Array.isArray(order)||order.length!==70||order.some(([i,id],n)=>i!==n||typeof id!=="string")||new Set(order.map(x=>x[1])).size!==70)throw Error("70인 슬롯 규격 오류");
 $("file").disabled=false;
 }catch(e){status("실행 환경 오류: "+e.message+" · 저장소 루트에서 로컬 HTTP 서버로 실행하세요.");}
}
$("file").disabled=true;
$("file").addEventListener("change",async()=>{
 const token=++generation,file=$("file").files[0];
 if(!file)return;
 $("file").value="";
 if(draft&&!confirm("현재 편집 내용을 새 파일로 교체할까요?")){$("file").value="";return}
 try{
 if(file.size>262144)throw Error("256KB 이하 JSON 파일만 허용합니다.");
 const data=finiteJson(JSON.parse(await file.text()));if(token!==generation)return;ensureIdentity(data);
 draft=data;baseline=structuredClone(data);invalid.clear();$("identity").textContent=draft.identity.localizedName+" · "+draft.identity.id+" · 슬롯 "+draft.identity.legacyIndex;
 $("tabs").replaceChildren();
 for(const [key,name] of Object.entries(sections)){const b=document.createElement("button");b.type="button";b.dataset.key=key;b.textContent=name;b.addEventListener("click",()=>show(key));$("tabs").append(b)}
 show("stats");sync();
 }catch(e){if(token===generation)status("가져오기 실패: "+e.message)}
});
$("export").addEventListener("click",()=>{
 if(!draft||invalid.size)return;
 try{ensureIdentity(draft);const blob=new Blob([JSON.stringify(draft,null,2)+"\n"],{type:"application/json"}),url=URL.createObjectURL(blob),a=document.createElement("a");a.href=url;a.download=draft.identity.id+"-design-draft.json";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);status("내보내기 완료 · hero_draft.py review로 재검사하세요.")}catch(e){status("내보내기 실패: "+e.message)}
});
init();

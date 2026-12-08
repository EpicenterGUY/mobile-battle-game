"use strict";
const $=id=>document.getElementById(id);
const fields={mobility:"기동성",impact:"공격 위력",difficulty:"조작 난이도",spectacle:"이펙트 화려함",complexity:"기믹 복잡성"};
let roster=[];
for(const [id,label] of Object.entries(fields)){
 const wrap=document.createElement("label"),title=document.createElement("span"),value=document.createElement("output"),input=document.createElement("input");
 title.textContent=label+" · ";value.textContent="AI에 맡김";title.append(value);
 input.type="range";input.min="0";input.max="10";input.value="0";input.id=id;
 input.addEventListener("input",()=>{value.textContent=input.value==="0"?"AI에 맡김":input.value+"/10";refresh()});
 wrap.append(title,input);$("sliders").append(wrap);
}
function request(){
 const found=roster.find(([slot,id])=>id===$("hero").value),concept=$("concept").value.trim();
 if(!found||!concept)return null;
 const preferences=Object.fromEntries(Object.keys(fields).map(k=>[k,Number($(k).value)||null]));
 return {kind:"breach-ai-design-brief",version:1,status:"review-only",target:{id:found[1],legacyIndex:found[0]},
 concept,role:$("role").value||null,appearance:$("appearance").value.trim()||null,combat:$("combat").value.trim()||null,preserve:$("preserve").value.trim()||null,preferences,
 instruction:"최신 main의 AI_RESUME.md, DEV_START.md, AGENTS.md와 관련 원본 코드를 읽고 기존 캐릭터의 강점을 보존하는 리워크 제안을 먼저 작성한다. 기획 선호도를 실제 수치로 직접 변환하지 않는다. 외형·파지·관절·모션·스킬 구성·변질·궁극기·FX·타격감·팀 가독성·밸런스를 검토하고 기존 12개 필수 기준과 이전 캐릭터 회귀 검수를 유지한다. 신규 등록·자동 구현·배포·품질 승인은 이 요청서로 허가되지 않는다."};
}
function refresh(){
 const r=request();$("save").disabled=!r;$("preview").textContent=r?JSON.stringify(r,null,2):"대상과 콘셉트를 입력하면 요청서가 표시됩니다.";
 $("status").textContent=r?"검토 요청서 준비됨 · AI에 파일을 전달하세요.":"대상 및 콘셉트 필수";
}
for(const id of ["hero","concept","role","appearance","combat","preserve"])$(id).addEventListener("input",refresh);
$("save").addEventListener("click",()=>{
 const r=request();if(!r)return;
 const url=URL.createObjectURL(new Blob([JSON.stringify(r,null,2)+"\n"],{type:"application/json"})),a=document.createElement("a");
 a.href=url;a.download=r.target.id+"-ai-brief.json";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
 $("status").textContent="다운로드 완료 · 실제 코드 변경은 별도 검토 필요";
});
(async()=>{try{
 const r=await fetch("../standards/roster-order.json");if(!r.ok)throw Error("로스터 조회 실패");
 const data=(await r.json()).order;
 if(!Array.isArray(data)||data.length!==70||data.some(([i,h],n)=>i!==n||typeof h!=="string")||new Set(data.map(x=>x[1])).size!==70)throw Error("로스터 규격 불일치");
 roster=data;for(const [slot,id] of roster){const o=document.createElement("option");o.value=id;o.textContent=String(slot+1).padStart(2,"0")+" · "+id;$("hero").append(o)}
 $("hero").disabled=false;refresh();
}catch(e){$("status").textContent=e.message+" · 로컬 HTTP 서버에서 실행하세요."}})();

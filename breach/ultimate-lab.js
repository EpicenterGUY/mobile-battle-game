'use strict';

const groups = [
 ['순차 직접타격','tempest shade reaper onyx inertia halberd pendulum rivet shigure tessen vark nox'],
 ['지점·지형 타격','rupture ignis chronos graven arclight barrage anchor tecton colossus ballast breaknot cairn banneret arcanum baryon glyph'],
 ['실탄·비행체','volt vantage ricochet caliber splinter parallax monolith quiver'],
 ['배치·공간 제어','polaris weaver orbit mantis updraft glacier trigon astraea'],
 ['교전 상태·반격','aegis vector rampart switchback fulcrum intercept sanguis'],
 ['아군 지원·네트워크','seraph aurora cantor vesper relaya lattice suture bloom vitalis morrow escrow'],
 ['소환·변신','forge mirage nexus popo'],
 ['실제 이동·층','talon kestrel meridian limen']
];
const byId=id=>document.getElementById(id);
const stage=byId('stage'), family=byId('family'), slider=byId('time');
const panels=[];
let frame=0, loop=null, clock=0, roster=[];

function makePanel(index) {
 const article=document.createElement('article'), header=document.createElement('header');
 const hero=document.createElement('select'), variant=document.createElement('select');
 const title=document.createElement('h2'), canvas=document.createElement('canvas'), stats=document.createElement('output');
 const iframe=document.createElement('iframe');
 hero.setAttribute('aria-label',`캐릭터 ${index+1}`);
 variant.setAttribute('aria-label',`궁극기 버전 ${index+1}`);
 variant.append(new Option('기본','base'),new Option('초월','ascend'));
 canvas.width=800;canvas.height=460;
 canvas.setAttribute('aria-label',`궁극기 전투 화면 ${index+1}`);
 header.append(hero,variant);article.append(header,title,canvas,stats);
 stage.append(article);
 let resolve;
 const ready=new Promise(callback=>{resolve=callback;});
 iframe.addEventListener('load',()=>resolve(iframe.contentWindow.ultimateStudy),{once:true});
 iframe.src='./index.html?ultimateStudy=1';
 document.body.append(iframe);
 return {hero,variant,title,canvas,stats,ready,api:null};
}

function options(ids,reselect=true) {
 const allowed=ids?new Set(ids.split(' ')):null;
 for(const p of panels){
  const current=p.hero.value;
  p.hero.replaceChildren(...roster.filter(h=>!allowed||allowed.has(h.id)).map(h=>new Option(h.hero,h.id)));
  if(reselect&&[...p.hero.options].some(o=>o.value===current))p.hero.value=current;
 }
}

function loadPanels() {
 for(const p of panels){
  const h=roster.find(h=>h.id===p.hero.value),ascend=p.variant.value==='ascend';
  p.title.textContent=ascend?h.ult+' · '+h.ascend:h.ult;
  p.api.reset(h.id,ascend,byId('quality').value,byId('team').value==='enemy');
 }
 frame=0;
}

function paint(next) {
 if(next<frame)loadPanels();
 for(const p of panels){
  const s=p.api.seek(next);
  p.canvas.getContext('2d').drawImage(p.api.paint(),0,0);
  p.stats.textContent=s.accepted
   ?`대상 피해 ${s.damage} · 아군 회복 ${s.healing} · 자기 체력 변화 ${s.selfHealing} · 수호 ${s.ward.toFixed(1)}초 · 가속 ${s.speed.toFixed(1)}초`
   :'현재 훈련 조건에서 시전 준비가 필요합니다.';
 }
 frame=next;slider.value=frame;
 byId('clock').textContent=(frame/120).toFixed(2)+'초';
}

function pause() {
 if(loop!==null)cancelAnimationFrame(loop);
 loop=null;byId('play').textContent='재생';
}

function play() {
 clock=performance.now()-frame*1000/120;
 byId('play').textContent='일시정지';
 const next=now=>{
  const target=Math.floor((now-clock)*.12);
  if(target>=1200){loadPanels();clock=now;}
  paint(target>=1200?0:Math.max(frame,target));
  loop=requestAnimationFrame(next);
 };
 loop=requestAnimationFrame(next);
}

async function open() {
 panels.push(makePanel(0),makePanel(1));
 for(const p of panels)p.api=await p.ready;
 if(panels.some(p=>!p.api))throw Error('전투 렌더러가 준비되지 않았습니다.');
 roster=panels[0].api.roster;
 for(const [i,[label]] of groups.entries())family.add(new Option(label,String(i)));
 options();
 const requested=(new URLSearchParams(location.search).get('pair')||'').split(',');
 const initial=requested.length===2&&requested.every(id=>roster.some(h=>h.id===id))?requested:['kestrel','barrage'];
 for(const [i,p] of panels.entries())p.hero.value=initial[i];
 const reset=()=>{pause();loadPanels();paint(0);};
 family.addEventListener('change',()=>{byId('pair').value='';options(groups[family.value]?.[1]);reset();});
 byId('pair').addEventListener('change',()=>{
  if(!byId('pair').value)return;
  const [a,b]=byId('pair').value.split(',');
  family.value='';options();
  panels[0].hero.value=a;panels[1].hero.value=b;
  panels[0].variant.value='base';panels[1].variant.value=a===b?'ascend':'base';reset();
 });
 for(const p of panels){p.hero.addEventListener('change',reset);p.variant.addEventListener('change',reset);}
 for(const id of ['quality','team'])byId(id).addEventListener('change',reset);
 byId('play').addEventListener('click',()=>loop===null?play():pause());
 byId('restart').addEventListener('click',reset);
 slider.addEventListener('input',()=>{pause();paint(Number(slider.value));});
 byId('filters').disabled=byId('controls').disabled=false;
 byId('status').textContent='';
 reset();
}
open().catch(error=>{pause();byId('status').textContent=error.message;});

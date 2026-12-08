'use strict';

const byId=id=>document.getElementById(id);
const panels=[];
const slider=byId('frame');
let frame=0,loop=null,start=0;

function panel(number){
 const article=document.createElement('article'),header=document.createElement('header');
 const hero=document.createElement('select'),label=document.createElement('label'),armor=document.createElement('input');
 const canvas=document.createElement('canvas'),stats=document.createElement('output'),engine=document.createElement('iframe');
 hero.setAttribute('aria-label',`캐릭터 ${number}`);
 armor.type='checkbox';label.append(armor,' 외골격');
 canvas.width=560;canvas.height=290;canvas.setAttribute('aria-label',`모션 화면 ${number}`);
 header.append(hero,label);article.append(header,canvas,stats);byId('stage').append(article);
 engine.hidden=true;engine.title=`모션 렌더러 ${number}`;
 const ready=new Promise(resolve=>{
  engine.addEventListener('load',()=>resolve(engine.contentWindow.motionStudy),{once:true});
 });
 engine.src='./index.html?motionStudy=1';
 document.body.append(engine);
 return {hero,label,armor,ctx:canvas.getContext('2d'),stats,ready,api:null};
}

function paint(next){
 for(const p of panels){
  const s=p.api.seek(next);
  p.ctx.drawImage(p.api.paint(byId('guides').checked),0,0);
  const position=`위치 ${s.x.toFixed(1)} px · 속도 ${s.vx.toFixed(1)} px/s`;
  p.stats.textContent=`${position} · ${s.ground?'접지':'공중'} · ${s.facing>0?'우향':'좌향'}`;
  p.stats.dataset.frame=String(s.frame);p.stats.dataset.armor=String(s.armor);
 }
 frame=next;slider.value=String(next);
 byId('clock').textContent=`${(frame/120).toFixed(2)}초 · ${frame}틱`;
}

function pause(){
 if(loop!==null)cancelAnimationFrame(loop);
 loop=null;byId('play').textContent='재생';
}

function play(){
 const length=panels[0].api.frameCount;
 start=performance.now()-frame*1000/120;
 byId('play').textContent='일시정지';
 function advance(now){
  const to=Math.min(length,Math.floor((now-start)*.12));
  if(to>=length){paint(0);start=now;}
  else if(to-frame>=4)paint(to);
  loop=requestAnimationFrame(advance);
 }
 loop=requestAnimationFrame(advance);
}

function reset(){
 pause();
 for(const p of panels){
  const id=p.hero.value,acceptsArmor=p.api.roster.find(h=>h.id===id).armor;
  p.label.hidden=!acceptsArmor;
  p.api.reset({id,armor:acceptsArmor&&p.armor.checked,scenario:byId('scenario').value,
   side:Number(byId('facing').value),fixed:byId('speed').value==='fixed',low:byId('low').checked});
 }
 paint(0);
}

async function open(){
 panels.push(panel(1),panel(2));
 for(const p of panels){
  p.api=await p.ready;
  if(!p.api)throw Error('게임 렌더러를 불러오지 못했습니다.');
  p.hero.replaceChildren(...p.api.roster.map(h=>new Option(h.name,h.id)));
  p.hero.addEventListener('change',reset);p.armor.addEventListener('change',reset);
 }
 panels[0].hero.value='forge';panels[0].armor.checked=true;panels[1].hero.value='aurora';
 for(const id of ['scenario','facing','speed','low'])byId(id).addEventListener('change',reset);
 byId('guides').addEventListener('change',()=>paint(frame));
 byId('play').addEventListener('click',()=>loop===null?play():pause());
 slider.addEventListener('input',()=>{pause();paint(Number(slider.value));});
 byId('back').addEventListener('click',()=>{pause();paint(Math.max(0,frame-1));});
 byId('next').addEventListener('click',()=>{pause();paint(Math.min(panels[0].api.frameCount,frame+1));});
 reset();
 byId('settings').disabled=byId('playback').disabled=false;
 byId('status').textContent='';
}

open().catch(error=>{pause();byId('status').textContent=error.message;});

"""Compare real engine control presentation and fresh offline module availability."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_quality import serve
from browser_regression import ROOT, select_hero
from browser_b293 import FREEZE_LOOP

PROBE = """() => {
 const rows=[];
 const sample=label=>{const s={label,sound:$('sound').textContent,pressed:$('sound').getAttribute('aria-pressed'),panel:$('settingsPanel').hidden,menu:$('menu').hidden,notice:$('settingNotice').textContent,opener:$('settingsOpen').textContent,tab:settingTab,capture:captureKey,orientation:settingOrientation,body:$('settingBody').innerHTML,values:Array.from($('settingBody').querySelectorAll('input'),x=>[x.id,x.dataset.setting||'',x.value,x.checked])};rows.push(s);return s;};
 const check=(v,label)=>{if(!v)throw Error(label);};
 const esc=()=>window.dispatchEvent(new KeyboardEvent('keydown',{code:'Escape',key:'Escape',bubbles:true,cancelable:true}));
 soundEnabled=false;syncSound();let s=sample('sound off');check(s.pressed==='false'&&s.sound==='효과음 OFF','off');
 soundEnabled=true;syncSound();s=sample('sound on');check(s.pressed==='true'&&s.sound==='효과음 ON','on');
 $('settingsOpen').click();s=sample('open settings');check(!s.panel&&s.menu&&s.notice===''&&s.tab==='touch','open');
 for(const orientation of ['portrait','landscape']){const button=$('settingBody').querySelector('[data-orientation="'+orientation+'"]');check(!!button,'orientation button');button.click();s=sample(orientation);check(s.orientation===orientation&&!!$('settingPreview'),'orientation preview');}
 const range=$('settingBody').querySelector('[data-setting]');check(!!range,'range');const key=range.dataset.setting;range.value=range.value===range.min?range.max:range.min;range.dispatchEvent(new Event('input',{bubbles:true}));s=sample('range input');check(controlSettings[settingOrientation][key]===Number(range.value)&&$('val_'+key).textContent.startsWith(range.value),'range state');
 $('settingsFree').click();s=sample('free layout');check(s.tab==='free'&&!!$('freePreview'),'free layout');
 $('freeEnable').click();s=sample('free enable');check(controlSettings[settingOrientation].free&&$('freeEnable').checked,'free enabled');
 const size=$('freeSize');size.value='80';size.dispatchEvent(new Event('input',{bubbles:true}));s=sample('free resize');check(size.nextElementSibling.textContent===size.value+'%'&&freePositions()[freeSelected].size===Number(size.value),'size result');
 $('settingBody').querySelector('[data-orientation="portrait"]').click();s=sample('free portrait');check(s.orientation==='portrait'&&!!$('freePreview'),'free portrait');
 freeSelected='jump';renderSettings();s=sample('free selected jump');check($('freePreview').querySelector('[data-free="jump"]').classList.contains('on'),'jump selected');
 $('settingsReset').click();s=sample('free reset');check(!controlSettings[settingOrientation].free&&!$('freeEnable').checked&&Number($('freeSize').value)===100,'free reset');
 $('settingBody').querySelector('[data-orientation="landscape"]').click();s=sample('free landscape');check(s.orientation==='landscape'&&!!$('freePreview'),'free landscape');
 $('settingsKeys').click();const bind=$('settingBody').querySelector('[data-bind]');check(!!bind,'key bind');bind.click();s=sample('capture');check(!!s.capture,'capture');
 esc();s=sample('escape cancels capture');check(!s.panel&&s.capture===null,'escape capture');
 esc();s=sample('escape closes');check(s.panel&&!s.menu&&s.opener==='⚙ 조작 설정','close saved');
 $('settingsOpen').click();const set=Storage.prototype.setItem;
 try{Storage.prototype.setItem=function(){throw new DOMException('test quota','QuotaExceededError');};$('settingsClose').click();s=sample('close denied');check(s.panel&&!s.menu&&s.opener==='⚙ 조작 설정 (저장 불가)','denied');}finally{Storage.prototype.setItem=set;}
 $('settingsOpen').click();$('settingsClose').click();s=sample('saved again');check(s.opener==='⚙ 조작 설정','recovery');
 return rows;
}"""

HUD_PROBE = """() => {
 const original=hudObjectives, rows=[];
 const sample=(label,seconds,objectives,messages)=>{
  elapsed=seconds;hudObjectives=()=>objectives;feed.splice(0,feed.length,...messages);
  updateHUD();
  const row={label,clock:$('clock').textContent,objectives:$('objectiveHUD').innerHTML,hidden:$('objectiveHUD').hidden,feed:$('feed').innerHTML};
  if(row.hidden!==(objectives.length===0))throw Error('HUD objective visibility');
  if($('objectiveHUD').children.length!==objectives.length||$('feed').children.length!==messages.length)throw Error('HUD child count');
  rows.push(row);
 };
 try{
  sample('empty',0,[],[]);
  sample('multi',65.8,[{owner:'0',label:'아군 → 12'},{owner:'contest',label:'경합'},{owner:'',label:'공성'}],[{color:'#ff0000',text:'첫 처치'},{color:'#00ff00',text:'지원'}]);
  sample('repeat',65.8,[{owner:'0',label:'아군 → 12'},{owner:'contest',label:'경합'},{owner:'',label:'공성'}],[{color:'#ff0000',text:'첫 처치'},{color:'#00ff00',text:'지원'}]);
  sample('clear',600,[],[]);
  if(rows[0].clock!=='00:00'||rows[1].clock!=='01:05'||rows[3].clock!=='10:00')throw Error('HUD clock');
  const vitals=(label,ratio,charge,capped)=>{
   if(capped)me.level=b71bCap(me);
   me.hp=maxHP(me)*ratio;me.ult=charge;me.xp=capped?0:Math.floor(xpNeed(me.level,me)/2);
   updateHUD();
   const hpRatio=clamp(me.hp/maxHP(me),0,1),panel=$('hp').closest('.status');
   const row={label,hp:$('hp').style.width,ult:$('ult').style.width,low:panel.classList.contains('lowHP'),critical:panel.classList.contains('criticalHP'),hpText:$('hpReadout').textContent,ultText:$('ultReadout').textContent,growth:$('growthFill').style.width,growthText:$('growthText').textContent};
   if(row.low!==(hpRatio<=.35)||row.critical!==(hpRatio<=.18))throw Error('HP threshold '+label);
   if(Math.abs(parseFloat(row.hp)-clamp(me.hp/maxHP(me)*100,0,100))>.001||parseFloat(row.ult)!==charge)throw Error('vital bars '+label);
   if(row.hpText!=='HP '+Math.max(0,Math.ceil(me.hp))+' / '+Math.ceil(maxHP(me))||row.ultText!==(ultReady(me)?'ULT · 사용 가능':'ULT '+ultStatus(me)))throw Error('vital readout '+label);
   if(capped?(row.growth!=='100%'||row.growthText!=='LV MAX'):(Math.abs(parseFloat(row.growth)-clamp(me.xp/xpNeed(me.level,me)*100,0,100))>.001||row.growthText!=='XP '+Math.floor(me.xp)+'/'+xpNeed(me.level,me)+' · '+b511Unlock(me)))throw Error('growth '+label);
   rows.push(row);
  };
  vitals('full HP',1,0,false);
  vitals('low HP',.35,42,false);
  vitals('critical HP',.18,99,false);
  vitals('zero HP',0,100,false);
  vitals('level cap',.7,100,true);

  const oldState=abilityState,oldReady=ultReady,oldMotion=reduceMotion,oldActor=ultReadyActor,oldWas=ultWasReady;
  const slots=['desktopSkill1','desktopSkill2','desktopUlt','desktopMob'], touch=['touchSkill1','touchSkill2','touchUlt','touchMob'], labels=['tc1','tc2','tcUlt','mobCD'];
  const buttons=(label,states,charge,motion,arrival)=>{
   abilityState=(_a,k)=>states[k];ultReady=()=>charge;reduceMotion=motion;
   syncAbilityState(me);
   const row={label,buttons:slots.map((d,k)=>[d,touch[k]].map(id=>{const b=$(id);return [b.dataset.state,b.style.getPropertyValue('--skill-tone'),b.classList.contains('ultArrival')];})),labels:slots.map((d,k)=>[$(labels[k]).textContent,$(d+'State').textContent])};
   for(let k=0;k<4;k++){
    const [s,v]=states[k],value=s==='ready'?(['연계','캔슬','폭발'].includes(v)?v:'준비'):v;
    if(row.buttons[k].some(b=>b[0]!==s||b[1]!==(k===2?'#e9c184':HERO[me.hero].color))||row.labels[k].some(t=>t!==value))throw Error('ability state '+label+' '+k);
   }
   if(row.buttons[2].some(b=>b[2]!==arrival))throw Error('ult arrival '+label);
   rows.push(row);
  };
  try{
   const base=[['ready',''],['cooldown','2s'],['charging','42%'],['locked','대기']];
   buttons('charging',base,false,false,false);
   const ready=[['ready','연계'],['ready','캔슬'],['ready','폭발'],['ready','']];
   buttons('arrival',ready,true,false,true);
   buttons('repeat ready',ready,true,false,true);
   buttons('reduced motion',ready,true,true,false);
   buttons('offline',Array.from({length:4},()=>['offline','—']),false,false,false);
   buttons('normal ready',Array.from({length:4},()=>['ready','READY']),true,false,true);
  }finally{abilityState=oldState;ultReady=oldReady;reduceMotion=oldMotion;ultReadyActor=oldActor;ultWasReady=oldWas;}

  const fireOld={ammo:b111Ammo,disarm:b66s2Left,wait:b493Wait,duration:reloadDuration,reach:b210ArrowReach,state:abilityState,ready:ultReady,actor:ultReadyActor,was:ultWasReady,held:touchAimHeld,auto:touchAutoAim,queued:fireQueued};
  const actorOld={hero:me.hero,hp:me.hp,dead:me.dead,eliminated:me.eliminated,ammo:me.ammo,reload:me.reload,b207DrawAt:me.b207DrawAt,b207Pending:me.b207Pending};
  const fireSample=(label,opts,expected,hint,fill)=>{
   Object.assign(me,actorOld,{hp:1,dead:0,eliminated:false,ammo:6,reload:0,b207DrawAt:null,b207Pending:null},opts.actor||{});
   b111Ammo=()=>opts.max??6;b66s2Left=(a,k)=>k==='disarm'&&opts.disarm?1:0;b493Wait=()=>opts.wait?1:0;reloadDuration=()=>1;b210ArrowReach=()=>320;
   abilityState=()=>['ready',''];ultReady=()=>false;touchAimHeld=!!opts.held;touchAutoAim=!!opts.auto;fireQueued=!!opts.queued;
   syncAbilityState(me);
   const f=$('fire'),row={label,fire:f.dataset.fireState,fill:f.style.getPropertyValue('--reload-fill'),hint:f.querySelector('.aimHint').textContent};
   if(row.fire!==expected||row.hint!==hint||row.fill!==fill)throw Error('fire HUD '+label+' '+JSON.stringify(row));
   me.hero=actorOld.hero;
   const v=hudAmmo(me);syncResourceHUD(me);
   const meter=$('ammoMeter'),button=$('touchReload');
   Object.assign(row,{hidden:meter.hidden,meter:meter.dataset.state,segments:Array.from(meter.children,x=>x.dataset.load),aria:meter.getAttribute('aria-label'),reload:button.dataset.state,reloadAria:button.getAttribute('aria-label')});
   if(row.hidden!==!v.max||row.meter!==v.state||JSON.stringify(row.segments)!==JSON.stringify(v.segments)||row.aria!==v.text||row.reloadAria!==v.text||row.reload!==(v.state==='notapplicable'?'notapplicable':v.state==='reload'?'cooldown':me.ammo===v.max?'locked':'ready'))throw Error('ammo HUD '+label);
   rows.push(row);
  };
  try{
   fireSample('full magazine',{},'ready','드래그 조준','0%');
   fireSample('reloading',{actor:{ammo:2,reload:.5}},'reload','0.5s 장전','50%');
   fireSample('empty',{actor:{ammo:0}},'empty','탄약 없음','0%');
   fireSample('disarm',{disarm:true},'locked','무장 해제','0%');
   fireSample('dead',{actor:{dead:2}},'offline','대기','0%');
   fireSample('no ammo weapon',{max:0,actor:{ammo:0}},'ready','드래그 조준','0%');
   fireSample('combo wait',{wait:true},'ready','연계 대기','0%');
   fireSample('automatic aim',{held:true,auto:true},'ready','자동 조준','0%');
   fireSample('manual aim',{held:true},'ready','수동 조준','0%');
   fireSample('queued',{queued:true},'ready','입력 대기','0%');
   fireSample('bow pending',{actor:{hero:15,b207Pending:.5}},'ready','50%\\n거리 320','0%');
  }finally{
   Object.assign(me,actorOld);b111Ammo=fireOld.ammo;b66s2Left=fireOld.disarm;b493Wait=fireOld.wait;reloadDuration=fireOld.duration;b210ArrowReach=fireOld.reach;abilityState=fireOld.state;ultReady=fireOld.ready;ultReadyActor=fireOld.actor;ultWasReady=fireOld.was;touchAimHeld=fireOld.held;touchAutoAim=fireOld.auto;fireQueued=fireOld.queued;
  }

  const oldStatus=hudStatus;
  const oldDecor={hp:me.hp,dead:me.dead,eliminated:me.eliminated,mutations:me.mutations,transcend:me.transcend,cool:me.cool,ult:me.ult,b56Window:me.b56Window};
  const chipSample=(label,opts,entries)=>{
   Object.assign(me,oldDecor,{hp:maxHP(me)*.75,dead:0,eliminated:false,mutations:[0,0],transcend:false,cool:[0,0,...oldDecor.cool.slice(2)],ult:0,b56Window:null},opts);
   hudStatus=(_a,limit)=>{if(limit!==4)throw Error('status limit');return entries;};
   updateHUD();
   const chips=$('statusChips'),row={label,stats:$('stats').textContent,html:chips.innerHTML,chips:Array.from(chips.children,x=>[x.dataset.tone,x.title,x.getAttribute('aria-label'),x.textContent,x.querySelector('b')?.getAttribute('aria-hidden')??null]),skills:[0,1].map(k=>{const m=$(k===0?'touchSkill1':'touchSkill2'),d=$(k===0?'desktopSkill1':'desktopSkill2');return [$(k===0?'s1':'s2').textContent,$(k===0?'ts1':'ts2').textContent,$(k===0?'c1':'c2').style.width,m.style.getPropertyValue('--cd'),m.classList.contains('cooling'),m.classList.contains('mutated'),d.classList.contains('mutated')];}),ult:['touchUlt','desktopUlt'].map(id=>{const b=$(id);return [$(id+'Name').textContent,b.classList.contains('ready'),b.classList.contains('mutated')];}),ultCD:$('touchUlt').style.getPropertyValue('--cd')};
   if(row.chips.length!==entries.length||row.chips.some((x,i)=>{const e=entries[i];return x[0]!==e.tone||x[1]!==String(e.detail||e.label)||x[2]!==String(e.detail||e.label)||x[3]!==((e.glyph?e.glyph+' ':'')+e.label)||x[4]!==(e.glyph?'true':null);}))throw Error('status chips '+label);
   if(chips.querySelector('img,script,em'))throw Error('unsafe status markup');
   const h=HERO[me.hero];
   for(let k=0;k<2;k++){const s=row.skills[k],name=me.mutations[k]?mutationData(me,k)[0]:h[k===0?'s1':'s2'],cd=clamp(me.cool[k]/nominalCooldown(me,k),0,1)*100;if(s[0]!==name||s[1]!==name||Math.abs(parseFloat(s[2])-cd)>.001||Math.abs(parseFloat(s[3])-cd)>.001||s[4]!==(me.cool[k]>0)||s[5]!==!!me.mutations[k]||s[6]!==!!me.mutations[k])throw Error('skill decor '+label+' '+k+' '+JSON.stringify(s));}
   const ultName=me.transcend?ASCEND[me.hero][0]:h.ult;
   if(row.ult.some(x=>x[0]!==ultName||x[1]!==ultReady(me)||x[2]!==me.transcend)||row.ultCD!==(100-me.ult)+'%')throw Error('ult decor '+label);
   if(me.eliminated?row.stats!=='최종 탈락':me.dead>0?row.stats!=='부활 '+hudTime(me.dead):!row.stats.startsWith(hudAmmo(me).text))throw Error('resource readout '+label);
   rows.push(row);
  };
  try{
   const danger={tone:'danger',glyph:'×',label:'무장 해제 1s',detail:'A<&"'},safe={tone:'safe',glyph:'◇',label:'보호 <img> &'},plain={tone:'neutral',label:'<em>상태</em>'};
   chipSample('base decorations',{},[]);
   chipSample('mixed statuses and cooldowns',{cool:[1.25,2.5,...oldDecor.cool.slice(2)],ult:50},[danger,safe,plain]);
   chipSample('mutation and transcend',{mutations:[1,2],transcend:true,ult:100},[safe]);
   chipSample('cleared statuses',{cool:[0,0,...oldDecor.cool.slice(2)],ult:0},[]);
   chipSample('respawning',{hp:0,dead:2},[]);
   chipSample('eliminated',{hp:0,dead:0,eliminated:true},[]);
  }finally{Object.assign(me,oldDecor);hudStatus=oldStatus;}

  const oldExtra={ammo:b111Ammo,extra:b54Extra,state:abilityState};
  const extraSample=(label,ammo,slots,states)=>{
   b111Ammo=()=>ammo;b54Extra=(_a,k)=>slots.includes(k)?{name:'추가 '+k,glyph:'M1 1L8 8'}:undefined;abilityState=(_a,k)=>states[k]||['offline','—'];
   b54HUD(me);
   const row={label,reload:$('touchReload').hidden,rack:$('extraRack').hidden,slots:[]};
   const reuse=!ammo&&slots.includes(4);
   if(row.reload!==reuse||row.rack!==!slots.some(k=>k!==4||!reuse))throw Error('extra rack '+label);
   for(const k of [4,5,6])for(const id of ['deskExtra'+k,'rackExtra'+k,...(k===4?['touchExtra4']:[])]){
    const b=$(id),show=slots.includes(k)&&(id==='touchExtra4'?reuse:id==='rackExtra4'?!reuse:true);
    if(b.hidden===show)throw Error('extra visibility '+label+' '+id);
    if(!show){row.slots.push([id,true]);continue;}
    const [s,v]=states[k],value=s==='ready'?(v||'준비'):v;
    const x=[id,false,b.dataset.state,b.style.getPropertyValue('--skill-tone'),b.querySelector('.extraName').textContent,b.querySelector('small').textContent,b.getAttribute('aria-label'),b.querySelector('.skillGlyph,.deskGlyph').innerHTML];
    if(x[2]!==s||x[3]!==HERO[me.hero].color||x[4]!=='추가 '+k||x[5]!==value||x[6]!=='추가 '+k+' '+value||!x[7])throw Error('extra DOM '+label+' '+id);
    row.slots.push(x);
   }
   rows.push(row);
  };
  try{
   const states={4:['ready',''],5:['cooldown','3s'],6:['locked','대기']};
   extraSample('no additional skills',6,[],states);
   extraSample('armed extra rack',6,[4,5,6],states);
   extraSample('unarmed reuse',0,[4],states);
   extraSample('unarmed mixed rack',0,[4,5,6],states);
   extraSample('extra cleared',6,[],states);
  }finally{b111Ammo=oldExtra.ammo;b54Extra=oldExtra.extra;abilityState=oldExtra.state;}
  const oldAux={mobCD:me.mobCD,reload:me.reload,device:nearbyDevice};
  const auxSample=(label,cd,reload,device)=>{
   me.mobCD=cd;me.reload=reload;nearbyDevice=()=>device;
   updateHUD();
   const row={label,supply:[$('desktopSupply').textContent,$('touchSupply').textContent],names:[$('mobName').textContent,$('desktopMobName').textContent],mobState:$('mobCD').textContent,mobCooling:$('touchMob').classList.contains('cooling'),ultCooling:$('touchUlt').classList.contains('cooling'),reloading:$('fire').classList.contains('reloading'),fill:$('touchMob').style.getPropertyValue('--cd'),resource:$('stats').textContent};
   if(row.supply.some(x=>x!==(device?DEVICE_LABEL[device.type]:'보급'))||row.names.some(x=>x!==auxData(me)[0])||row.mobCooling!==(cd>0)||row.ultCooling===ultReady(me)||row.reloading!==(reload>0)||Math.abs(parseFloat(row.fill)-clamp(cd/mobilityCD(me),0,1)*100)>.001)throw Error('aux DOM '+label);
   rows.push(row);
  };
  try{
   auxSample('aux ready',0,0,null);
   auxSample('aux cooldown and reload',2.5,.5,{type:Object.keys(DEVICE_LABEL)[0]});
   auxSample('aux recovered',0,0,null);
  }finally{me.mobCD=oldAux.mobCD;me.reload=oldAux.reload;nearbyDevice=oldAux.device;}
  const oldRecastReady=b56Ready;
  const recastSample=(label,slot,window,ready)=>{
   const rule=Object.entries(B56_RULES).find(([,d])=>d.slot===slot);
   if(!rule)throw Error('missing recast slot '+slot);
   const [hero,d]=rule;
   const names=slot===0?['s1','ts1']:['s2','ts2'],buttons=slot===0?['touchSkill1','desktopSkill1']:['touchSkill2','desktopSkill2'],bar=$(slot===0?'c1':'c2');
   for(const id of names)$(id).textContent='baseline';
   for(const id of buttons){$(id).classList.add('cooling');$(id).style.setProperty('--cd','42%');$(id).dataset.state='cooldown';}
   bar.style.width='42%';
   b56Ready=()=>ready;
   b56HUD({hero:Number(hero),b56Window:window?{slot}:null});
   const active=window&&ready,row={label,names:names.map(id=>$(id).textContent),buttons:buttons.map(id=>[$(id).classList.contains('cooling'),$(id).style.getPropertyValue('--cd'),$(id).dataset.state]),bar:bar.style.width};
   if(row.names.some(x=>x!==(active?d.name:'baseline'))||row.buttons.some(x=>x[0]===active||x[1]!==(active?'0%':'42%')||x[2]!==(active?'ready':'cooldown'))||row.bar!==(active?'0%':'42%'))throw Error('recast DOM '+label);
   rows.push(row);
  };
  try{
   recastSample('recast no window',0,false,true);
   recastSample('recast not ready',0,true,false);
   recastSample('recast first slot',0,true,true);
   recastSample('recast second slot',1,true,true);
  }finally{b56Ready=oldRecastReady;updateHUD();}
  const gearOld={gear:me.gear,gearCD:me.gearCD,items:me.items,level:me.level,b71Growth:me.b71Growth,hp:me.hp,dead:me.dead,proc:B442_PROCS.get(me),wait:b67c3Wait,mode,training:me.b83Training,meter:me.b83Meter,target:me.b124wTargetLabel};
  const gearSample=(label,gear,cd,level,equipped,proc,wait)=>{
   Object.assign(me,{gear,gearCD:cd,level,b71Growth:true,items:equipped?[equipped.id]:[],hp:1,dead:0});
   if(proc)B442_PROCS.set(me,{byId:{[equipped.id]:{at:elapsed,kind:'attack'}},byKind:{attack:{at:elapsed,ids:[equipped.id]}},last:elapsed});else B442_PROCS.delete(me);
   b67c3Wait=()=>wait;
   updateHUD();
   const slots=$('b442Slots'),notice=$('b442Notice'),row={label,gear:[$('gearHUD').textContent,$('touchGear').textContent],slots:slots.innerHTML,notice:notice.innerHTML};
   const expected=cd>0?Math.ceil(cd)+'s':gear==='smoke'?'연막':'정찰';
   if(row.gear.some(x=>x!==expected)||slots.children.length!==6||slots.querySelectorAll('.empty[title]').length!==(level<9?2:level<12?1:0)||!!slots.querySelector('.proc')!==proc||!!slots.querySelector('.cooling')!==(!!equipped&&wait>0)||!!notice.textContent!==proc)throw Error('gear HUD '+label);
   rows.push(row);
  };
  const trainingSample=(label,practice,preset,meter,target,expected)=>{
   mode=practice?'practice':'survival';me.b83Training=preset;me.b83Meter=meter;me.b124wTargetLabel=target;
   b83HUD(me);const e=$('b83Meter'),row={label,hidden:e.hidden,text:e.textContent};
   if(row.hidden===practice||(practice&&row.text!==expected))throw Error('training HUD '+label+' '+JSON.stringify(row));
   rows.push(row);
  };
  try{
   const item=[...B44E_BY_ID.values()].find(d=>d.proc);
   if(!item)throw Error('missing gear item');
   gearSample('gear locked and smoke','smoke',0,1,null,false,0);
   gearSample('gear scan and unlock','scan',0,9,item,false,0);
   gearSample('gear proc and cooldown','smoke',2.2,12,item,true,2);
   gearSample('gear cleared','scan',0,12,null,false,0);
   trainingSample('training empty',true,'base',null,null,'기본 · 표적 LV1 · 5초 DPS 0.0 · 누적 0 · 콤보 0');
   trainingSample('training rolling DPS',true,'stage6',{samples:[{t:elapsed-6,n:999},{t:elapsed-1,n:50}],total:100,combo:3},'표적 LV6','LV6 궁 해금 · 표적 LV6 · 5초 DPS 10.0 · 누적 100 · 콤보 3');
   trainingSample('training hidden',false,'base',null,null,'');
  }finally{
   Object.assign(me,{gear:gearOld.gear,gearCD:gearOld.gearCD,items:gearOld.items,level:gearOld.level,b71Growth:gearOld.b71Growth,hp:gearOld.hp,dead:gearOld.dead,b83Training:gearOld.training,b83Meter:gearOld.meter,b124wTargetLabel:gearOld.target});
   if(gearOld.proc)B442_PROCS.set(me,gearOld.proc);else B442_PROCS.delete(me);
   b67c3Wait=gearOld.wait;mode=gearOld.mode;updateHUD();
  }
  return rows;
 }finally{hudObjectives=original;}
}"""

def collect(browser, root):
    rows=[]
    with serve(root) as url:
        for name,width,height,touch in [('desktop',1280,720,False),('fold-cover',360,800,True),('fold-inner',800,650,True)]:
            with browser.new_context(viewport={'width':width,'height':height},has_touch=touch,service_workers='block') as context:
                page=context.new_page()
                errors=[]
                page.on('pageerror',lambda e:errors.append(str(e)))
                page.add_init_script(FREEZE_LOOP)
                page.add_init_script('window.qaManualFrames=true')
                page.goto(url+'index.html')
                page.wait_for_function("typeof syncSound==='function' && typeof $('settingsOpen').onclick==='function'")
                result=page.evaluate(PROBE)
                assert len(result)==18,(name,result)
                assert not errors,(name,errors)
                select_hero(page,0)
                hud=page.evaluate(HUD_PROBE)
                assert len(hud)==51,(name,hud)
                assert not errors,(name,errors)
                rows.append(dict(name=name,checkpoints=result,hud=hud))
    return rows

def offline(browser):
    with serve(ROOT) as url,browser.new_context() as context:
        page=context.new_page()
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        doc=url+'index.html'
        page.goto(doc)
        page.wait_for_function("""async () => {
          const r=await navigator.serviceWorker.ready;
          if(!r.active||!navigator.serviceWorker.controller)return false;
          for(const k of await caches.keys()){
            const c=await caches.open(k);
            if(await c.match(new URL('index.html',location.href)) &&
               await c.match(new URL('ui/control-view.js',location.href)) &&
               await c.match(new URL('ui/hud-match-view.js',location.href)) &&
               await c.match(new URL('ui/hud-combat-view.js',location.href)))return true;
          }
          return false;
        }""")
        context.set_offline(True)
        response=page.reload()
        assert response and response.ok and response.from_service_worker
        assert page.evaluate("typeof breachShowSettings==='function' && typeof breachHUDVitals==='function' && typeof breachHUDGrowth==='function' && typeof breachHUDAbilityButtons==='function' && typeof breachHUDFire==='function' && typeof breachHUDAmmo==='function' && typeof breachHUDStatusHTML==='function' && typeof breachHUDSkillDecorations==='function' && typeof breachHUDResourceText==='function' && typeof breachHUDAux==='function' && typeof breachHUDExtraSlot==='function' && typeof breachHUDRecast==='function' && typeof breachHUDGear==='function' && typeof breachHUDLockedGearSlot==='function' && typeof breachHUDGearSlot==='function' && typeof breachHUDGearNoticeHTML==='function' && typeof breachHUDTrainingText==='function'")
        assert len(page.evaluate(PROBE))==18
        assert not errors,errors

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--reference',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path='/usr/bin/chromium')
        old,new=collect(browser,a.reference),collect(browser,ROOT)
        assert old==new,'control DOM presentation changed'
        offline(browser)
        browser.close()
    a.out.write_text(json.dumps(new,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('54 control and 153 HUD DOM checkpoints identical; fresh offline control and both HUD modules passed. No installed migration or hardware claim.')

if __name__=='__main__':
    main()

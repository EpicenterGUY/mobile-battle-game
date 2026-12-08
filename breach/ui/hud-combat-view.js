// Skill button presentation only; readiness queries and arrival history stay in the engine.
function breachHUDAbilityButtons($,a,abilityState,HERO,ready,flash,reduceMotion){
 for(const [k,m,d,label] of [[0,'touchSkill1','desktopSkill1','tc1'],[1,'touchSkill2','desktopSkill2','tc2'],[2,'touchUlt','desktopUlt','tcUlt'],[3,'touchMob','desktopMob','mobCD']]){
  const [state,value]=abilityState(a,k),tone=k===2?'#e9c184':HERO[a.hero].color;
  for(const id of [m,d]){const b=$(id);if(b.dataset.state!==state)b.dataset.state=state;if(b.style.getPropertyValue('--skill-tone')!==tone)b.style.setProperty('--skill-tone',tone);if(k===2){if(!ready||reduceMotion)b.classList.remove('ultArrival');else if(flash)b.classList.add('ultArrival');}}
  const v=state==='ready'?(value==='연계'||value==='캔슬'||value==='폭발'?value:'준비'):value;$(label).textContent=v;$(d+'State').textContent=v;
 }
}

// Attack and ammunition DOM only; engine retains fire-state, ammo and reload calculation.
function breachHUDFire(f,a,fs,clamp,reloadDuration,b207Charge,b210ArrowReach,b493Wait,touchAimHeld,touchAutoAim,fireQueued){
 f.dataset.fireState=fs;f.style.setProperty('--reload-fill',(fs==='reload'?clamp(a.reload/Math.max(.01,reloadDuration(a)),0,1)*100:0)+'%');const hint=f.querySelector('.aimHint');hint.textContent=a.hero===15&&(a.b207DrawAt!=null||a.b207Pending!=null)?Math.round((a.b207Pending??b207Charge(a))*100)+'%\n거리 '+b210ArrowReach(a):fs==='reload'?a.reload.toFixed(1)+(a.hero===15?'s 보충':'s 장전'):fs==='empty'?'탄약 없음':fs==='offline'?'대기':fs==='locked'?'무장 해제':b493Wait(a)>0?'연계 대기':touchAimHeld?(touchAutoAim?'자동 조준':'수동 조준'):fireQueued?'입력 대기':'드래그 조준';
}
function breachHUDAmmo($,setMarkup,a,v){const meter=$('ammoMeter');meter.hidden=!v.max;meter.dataset.state=v.state;setMarkup('ammoMeter',v.segments.map(k=>'<i data-load="'+k+'"></i>').join(''));meter.setAttribute('aria-label',v.text);const button=$('touchReload');if(button){button.dataset.state=v.state==='notapplicable'?'notapplicable':v.state==='reload'?'cooldown':a.ammo===v.max?'locked':'ready';button.setAttribute('aria-label',v.text);}
}

// Status chips format escaped engine-selected entries; no effect or priority decisions.
function breachHUDStatusHTML(entries,b65StatusEscape){return entries.map(x=>'<span data-tone="'+x.tone+'" title="'+b65StatusEscape(x.detail||x.label)+'" aria-label="'+b65StatusEscape(x.detail||x.label)+'">'+(x.glyph?'<b aria-hidden="true">'+x.glyph+'</b> ':'')+b65StatusEscape(x.label)+'</span>').join('');}

// Base skill decoration only; recast overrides, readiness, cooldowns and mutations stay engine-owned.
function breachHUDSkillDecorations($,me,h,clamp,nominalCooldown,mutationData,ASCEND,ultReady){$('c1').style.width=clamp(me.cool[0]/nominalCooldown(me,0),0,1)*100+'%';$('c2').style.width=clamp(me.cool[1]/nominalCooldown(me,1),0,1)*100+'%';$('s1').textContent=me.mutations[0]?mutationData(me,0)[0]:h.s1;$('s2').textContent=me.mutations[1]?mutationData(me,1)[0]:h.s2;$('ts1').textContent=$('s1').textContent;$('ts2').textContent=$('s2').textContent;$('desktopUltName').textContent=$('touchUltName').textContent=me.transcend?ASCEND[me.hero][0]:h.ult;for(let k=0;k<2;k++){const b=$(k===0?'touchSkill1':'touchSkill2'),cd=me.cool[k];$(k===0?'tc1':'tc2').textContent=cd>0?Math.ceil(cd)+'s':'';b.style.setProperty('--cd',clamp(cd/nominalCooldown(me,k),0,1)*100+'%');b.classList.toggle('cooling',cd>0);b.classList.toggle('mutated',!!me.mutations[k]);$(k===0?'desktopSkill1':'desktopSkill2').classList.toggle('mutated',!!me.mutations[k]);}const u=$('touchUlt');u.classList.toggle('ready',ultReady(me));$('desktopUlt').classList.toggle('ready',ultReady(me));$('desktopUlt').classList.toggle('mutated',me.transcend);u.classList.toggle('mutated',me.transcend);u.style.setProperty('--cd',(100-me.ult)+'%');$('tcUlt').textContent=ultReady(me)?'READY':Math.floor(me.ult)+'%';return u;}

// Resource readout only; live text is lazy to retain engine query order and death precedence.
function breachHUDResourceText($,a,hudTime,liveText){$('stats').textContent=a.eliminated?'최종 탈락':a.dead>0?'부활 '+hudTime(a.dead):liveText();}

// Auxiliary and supply presentation; engine retains device eligibility, movement and cooldown logic.
function breachHUDAux($,me,u,device,DEVICE_LABEL,auxData,ultReady,clamp,mobilityCD){$('desktopSupply').textContent=$('touchSupply').textContent=device?DEVICE_LABEL[device.type]:'보급';$('mobName').textContent=auxData(me)[0];$('desktopMobName').textContent=auxData(me)[0];$('mobCD').textContent=me.mobCD>0?Math.ceil(me.mobCD)+'s':'READY';$('touchMob').classList.toggle('cooling',me.mobCD>0);u.classList.toggle('cooling',!ultReady(me));$('fire').classList.toggle('reloading',me.reload>0);$('touchMob').style.setProperty('--cd',clamp(me.mobCD/mobilityCD(me),0,1)*100+'%');}

// Additional skill slot DOM; engine retains availability, state and contextual action names.
function breachHUDExtraSlot($,a,k,d,state,reuse,HERO,b54Glyph,extraName){let rack=false;for(const id of ['deskExtra'+k,'rackExtra'+k,...(k===4?['touchExtra4']:[])]){const b=$(id),show=!!d&&(id==='touchExtra4'?reuse:id==='rackExtra4'?!reuse:true);b.hidden=!show;if(!show)continue;if(id.startsWith('rack'))rack=true;b.dataset.state=state[0];b.style.setProperty('--skill-tone',HERO[a.hero].color);const g=b.querySelector('.skillGlyph,.deskGlyph');if(g._b54!==a.hero+':'+k){g.innerHTML=b54Glyph(d);g._b54=a.hero+':'+k;}b.querySelector('.extraName').textContent=extraName();const v=state[0]==='ready'?(state[1]||'준비'):state[1];b.querySelector('small').textContent=v;b.setAttribute('aria-label',d.name+' '+v);}return rack;}
function breachHUDRecast($,d,k){const ids=k===0?['s1','ts1','touchSkill1','desktopSkill1']:['s2','ts2','touchSkill2','desktopSkill2'];$(ids[0]).textContent=$(ids[1]).textContent=d.name;for(const id of ids.slice(2)){$(id).classList.remove('cooling');$(id).style.setProperty('--cd','0%');$(id).dataset.state='ready';}$(k===0?'c1':'c2').style.width='0%';}


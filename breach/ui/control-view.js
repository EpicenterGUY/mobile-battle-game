// DOM presentation only; callers retain input, audio and persistence ownership.
function breachRenderSoundButton($,soundEnabled){$('sound').textContent='효과음 '+(soundEnabled?'ON':'OFF');$('sound').setAttribute('aria-pressed',String(soundEnabled));}
function breachShowSettings($){$('settingsPanel').hidden=false;$('menu').hidden=true;$('settingNotice').textContent='';}
function breachHideSettings($,saved){$('settingsPanel').hidden=true;$('menu').hidden=false;$('settingsOpen').textContent=saved?'⚙ 조작 설정':'⚙ 조작 설정 (저장 불가)';}

// Settings markup has no input or storage side effects; preview and free layout remain engine-owned.
function breachRenderSettingsTabs($,settingTab){$('settingsTouch').classList.toggle('on',settingTab==='touch');$('settingsKeys').classList.toggle('on',settingTab==='keys');$('settingsFree').classList.toggle('on',settingTab==='free');}
function breachTouchSettingsHTML(settingOrientation,t,CONTROL_FIELDS){return '<div class="settingTabs"><button data-orientation="portrait" class="'+(settingOrientation==='portrait'?'on':'')+'">세로</button><button data-orientation="landscape" class="'+(settingOrientation==='landscape'?'on':'')+'">가로</button></div><div class="settingPreview" id="settingPreview"><div class="ghostMove" id="previewMove"><i>G</i><i>F</i><i>1</i><i>X</i><i>◀</i><i>▶</i></div><div class="ghostCombat" id="previewCombat"><i>2</i><i>Q</i><i>R</i><i class="ghostFire">◎</i><i class="ghostJump">↑</i><i class="ghostDrop">↓</i></div></div><p class="sub">왼손 이동·S1·보조 스킬 / 오른손 공격·S2·궁극기·점프·하강을 별도로 조절한다. 기존 자유 배치는 유지하며 초기화하면 새 기본 배치를 사용한다. 안쪽 값이 커지면 화면 중앙으로 이동한다. 좁은 화면에서는 겹치지 않도록 제한된다.</p>'+CONTROL_FIELDS.map(([k,label,min,max,unit])=>'<label class="settingLine">'+label+'<input type="range" data-setting="'+k+'" min="'+min+'" max="'+max+'" value="'+t[k]+'"><output id="val_'+k+'">'+t[k]+unit+'</output></label>').join('');}
function breachKeySettingsHTML(KEY_DEFAULT,KEY_NAMES,captureKey,keys){return '<p class="sub">변경할 동작을 누른 뒤 새 키를 입력한다. 이미 사용 중인 키는 서로 교환된다. 기본값은 W 점프 / SPACE 보조 / SHIFT·E·Q 기술 / Z·X·C 추가 기술. 초기화하면 이 배치로 돌아간다. ESC는 메뉴, 마우스 왼쪽은 공격으로 고정된다.</p><div class="keyGrid">'+Object.keys(KEY_DEFAULT).map(k=>'<button data-bind="'+k+'" class="'+(captureKey===k?'capture':'')+'">'+KEY_NAMES[k]+'<b>'+(captureKey===k?'입력 대기':keys[k].toUpperCase())+'</b></button>').join('')+'</div>';}

// Free-layout preview markup; geometry and state are owned by the caller.
function breachFreeSettingsHTML(o,t,p,w,h,FREE_NAMES,freeSelected,buttonRect){return '<div class="settingTabs"><button data-orientation="portrait" class="'+(o==='portrait'?'on':'')+'">세로</button><button data-orientation="landscape" class="'+(o==='landscape'?'on':'')+'">가로</button></div><label class="sub"><input id="freeEnable" type="checkbox" '+(t.free?'checked':'')+'> 개별 배치 사용</label><div id="freePreview" class="freePreview" style="aspect-ratio:'+w+'/'+h+'">'+Object.keys(FREE_NAMES).map(k=>{const r=buttonRect(k,p[k],w,h,o);return '<button data-free="'+k+'" class="'+(k===freeSelected?'on':'')+'" style="left:'+r.x/w*100+'%;top:'+r.y/h*100+'%;width:'+r.w/w*100+'%;height:'+r.h/h*100+'%">'+FREE_NAMES[k]+'</button>';}).join('')+'</div><label class="settingLine">'+FREE_NAMES[freeSelected]+' 크기<input id="freeSize" type="range" min="80" max="125" value="'+p[freeSelected].size+'"><output>'+p[freeSelected].size+'%</output></label><p class="sub">버튼을 끌어 옮기고 선택한 버튼의 크기를 조절한다. 다른 버튼과 겹치면 변경을 거부한다. 가로·세로 별도 저장. 특수한 화면 비율에서 겹칠 경우 기본 묶음 배치로 돌아간다.</p>';}

// HUD formatting only; objective selection, timer arithmetic and feed state remain engine-owned.
function breachHUDObjectivesHTML(objectives){return objectives.map(o=>'<span class="objChip" data-owner="'+o.owner+'">'+o.label+'</span>').join('');}
function breachHUDClockText(t){return String(Math.floor(t/60)).padStart(2,'0')+':'+String(t%60).padStart(2,'0');}
function breachHUDFeedHTML(feed){return feed.map(f=>'<div style="color:'+f.color+'">'+f.text+'</div>').join('');}

// Vitals and growth presentation; caller supplies engine queries without transferring state ownership.
function breachHUDVitals($,me,maxHP,clamp,ultReady,ultStatus){$('hp').style.width=clamp(me.hp/maxHP(me)*100,0,100)+'%';$('ult').style.width=me.ult+'%';const hpRatio=clamp(me.hp/maxHP(me),0,1),statusPanel=$('hp').closest('.status');statusPanel?.classList.toggle('lowHP',hpRatio<=.35);statusPanel?.classList.toggle('criticalHP',hpRatio<=.18);$('hpReadout').textContent='HP '+Math.max(0,Math.ceil(me.hp))+' / '+Math.ceil(maxHP(me));$('ultReadout').textContent=ultReady(me)?'ULT · 사용 가능':'ULT '+ultStatus(me);}
function breachHUDGrowth($,me,b71bCap,clamp,xpNeed,b511Unlock){$('growthFill').style.width=(me.level>=b71bCap(me)?100:clamp(me.xp/xpNeed(me.level,me)*100,0,100))+'%';$('growthText').textContent=me.level>=b71bCap(me)?'LV MAX':'XP '+Math.floor(me.xp)+'/'+xpNeed(me.level,me)+' · '+b511Unlock(me);}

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

// HUD formatting only; objective selection, timer arithmetic and feed state remain engine-owned.
function breachHUDObjectivesHTML(objectives){return objectives.map(o=>'<span class="objChip" data-owner="'+o.owner+'">'+o.label+'</span>').join('');}
function breachHUDClockText(t){return String(Math.floor(t/60)).padStart(2,'0')+':'+String(t%60).padStart(2,'0');}
function breachHUDFeedHTML(feed){return feed.map(f=>'<div style="color:'+f.color+'">'+f.text+'</div>').join('');}

// Vitals and growth presentation; caller supplies engine queries without transferring state ownership.
function breachHUDVitals($,me,maxHP,clamp,ultReady,ultStatus){$('hp').style.width=clamp(me.hp/maxHP(me)*100,0,100)+'%';$('ult').style.width=me.ult+'%';const hpRatio=clamp(me.hp/maxHP(me),0,1),statusPanel=$('hp').closest('.status');statusPanel?.classList.toggle('lowHP',hpRatio<=.35);statusPanel?.classList.toggle('criticalHP',hpRatio<=.18);$('hpReadout').textContent='HP '+Math.max(0,Math.ceil(me.hp))+' / '+Math.ceil(maxHP(me));$('ultReadout').textContent=ultReady(me)?'ULT · 사용 가능':'ULT '+ultStatus(me);}
function breachHUDGrowth($,me,b71bCap,clamp,xpNeed,b511Unlock){$('growthFill').style.width=(me.level>=b71bCap(me)?100:clamp(me.xp/xpNeed(me.level,me)*100,0,100))+'%';$('growthText').textContent=me.level>=b71bCap(me)?'LV MAX':'XP '+Math.floor(me.xp)+'/'+xpNeed(me.level,me)+' · '+b511Unlock(me);}

// Equipment HUD formatting only; inventory, cooldown and proc selection stay engine-owned.
function breachHUDGear($,me){$('gearHUD').textContent=$('touchGear').textContent=me.gearCD>0?Math.ceil(me.gearCD)+'s':me.gear==='smoke'?'연막':'정찰';}
function breachHUDLockedGearSlot(i){return '<span class="b442Slot empty" title="LV '+(i===4?9:12)+' 해금">🔒</span>';}
function breachHUDGearSlot(a,d,p,wait,active,B442_COLOURS,B44E_COLORS,B442_LABELS,b71cTier,b44eIcon){return d?'<span class="b442Slot'+(active?' proc':'')+(wait?' cooling':'')+'" style="--proc:'+(active?B442_COLOURS[p.kind]:B44E_COLORS[d.cat])+'" title="'+d.name+(d.ascGear?' · 성장 '+(b71cTier(a)+1)+'/3':'')+(active?' · '+B442_LABELS[p.kind]:'')+(wait?' · '+wait+'초':'')+'" aria-label="'+d.name+(active?' 발동':'')+'">'+b44eIcon(d)+(wait?'<small class="b67c3Cd">'+wait+'</small>':'')+'</span>':'<span class="b442Slot empty" aria-label="빈 장비 슬롯">+</span>';}
function breachHUDGearNoticeHTML(live,B442_COLOURS,B442_LABELS,B44E_BY_ID){return live?'<span style="color:'+B442_COLOURS[live[0]]+'">'+B442_LABELS[live[0]]+' · '+live[1].ids.map(id=>B44E_BY_ID.get(id).name).join(' + ')+'</span>':'';}
// The engine owns practice visibility and DPS sample selection; this only formats the readout.
function breachHUDTrainingText(e,a,z,dps){const label={base:'기본',opening:'초월전 초반',stage4:'LV4 초기 성장',stage5:'LV5 초기 성장',stage6:'LV6 궁 해금',stage9:'LV9 중반',stage10:'LV10 중후반',stage12:'LV12 고유 진화',recommended:'추천',full:'최종',custom:'자유'}[a.b83Training]||'훈련';e.textContent=label+' · '+(a.b124wTargetLabel||'표적 LV1')+' · 5초 DPS '+dps.toFixed(1)+' · 누적 '+Math.round(z?.total||0)+' · 콤보 '+Math.round(z?.combo||0);}

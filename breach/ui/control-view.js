// DOM presentation only; callers retain input, audio and persistence ownership.
function breachRenderSoundButton($,soundEnabled){$('sound').textContent='효과음 '+(soundEnabled?'ON':'OFF');$('sound').setAttribute('aria-pressed',String(soundEnabled));}
function breachShowSettings($){$('settingsPanel').hidden=false;$('menu').hidden=true;$('settingNotice').textContent='';}
function breachHideSettings($,saved){$('settingsPanel').hidden=true;$('menu').hidden=false;$('settingsOpen').textContent=saved?'⚙ 조작 설정':'⚙ 조작 설정 (저장 불가)';}

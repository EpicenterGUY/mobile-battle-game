'use strict';
// Scheduling only: the engine owns audio unlock, volume preference and voice count.
const breachToneArt = {
 schedule(audio,sfxGain,freq,end,dur,vol,type,delay,onStart,onEnd){
  const t=audio.currentTime+delay,osc=audio.createOscillator(),g=audio.createGain();
  osc.type=type;
  osc.frequency.setValueAtTime(freq,t);
  osc.frequency.exponentialRampToValueAtTime(Math.max(20,end),t+dur);
  g.gain.setValueAtTime(Math.max(.001,vol),t);
  g.gain.exponentialRampToValueAtTime(.001,t+dur);
  osc.connect(g);g.connect(sfxGain);
  osc.start(t);osc.stop(t+dur+.01);
  onStart();
  osc.onended=()=>{onEnd();osc.disconnect();g.disconnect();};
 }
};

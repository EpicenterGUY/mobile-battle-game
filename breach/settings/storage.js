'use strict';
// Keep storage access lazy: browser privacy settings may deny even reading localStorage.
// Callers retain their existing defaults, JSON conversion, error handling and state ownership.
const breachStorage=(()=>{
 const keys=Object.freeze({
  reduced:'breach.reduced',sfx:'breach.sfx',lobby:'breach.lobby.v1',
  controls:'breach.controls.v1',lab:'breach.lab.v1',endpoint:'breach.net.endpoint'
 });
 return Object.freeze({
  keys,
  read:key=>localStorage.getItem(key),
  write:(key,value)=>localStorage.setItem(key,value)
 });
})();

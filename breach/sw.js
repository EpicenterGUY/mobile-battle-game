'use strict';
const BUILD='B313';
const CACHE='breach-offline-v313-'+BUILD.toLowerCase();
const SCOPE=new URL(self.registration.scope);
const resources=['','index.html','manual.html','manifest.webmanifest','icon-192.svg','icon-512.svg','b284-fx.js','fx-lab.html','fx-b284.html','fx-b285.html','b285-fx.js','fx-b286.html','b286-fx.js','fx-b287.html','b287-fx.js','fx-b288.html','b288-fx.js','fx-b289.html','b289-fx.js','b289-switchback.js','fx-b290.html','b290-fx.js','fx-b291.html','b291-fx.js','b292-fx.js','fx-b292.html','fx-b293.html','b293-fx.js','b294-fx.js','effects/follow-art-dispatch.js','effects/team-cues.js','effects/contact-cues.js','audio/tone-scheduler.js','settings/storage.js','input/rules.js','ui/control-view.js','ui/hud-match-view.js','ui/hud-combat-view.js','ui/release-notes.js','fx-b294.html','ultimate-lab.html','ultimate-lab.js','motion-lab.html','motion-lab.js'];
const urls=resources.map(p=>new URL(p||'./',SCOPE).href);
const isGame=u=>u.origin===SCOPE.origin&&u.pathname.startsWith(SCOPE.pathname)&&resources.includes(u.pathname.slice(SCOPE.pathname.length));
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(urls.map(u=>new Request(u,{cache:'reload'}))))));
self.addEventListener('message',e=>{if(e.data?.type==='BREACH_SKIP_WAITING')e.waitUntil(self.skipWaiting());});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(names=>Promise.all(names.filter(n=>n.startsWith('breach-offline-')&&n!==CACHE).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
 const req=e.request,u=new URL(req.url);if(req.method!=='GET'||!isGame(u))return;
 // The page already fetches buildCheck with no-store. Its network may
 // recover before the worker's, so let the browser go directly to network.
 if(u.searchParams.has('buildCheck'))return;
 u.search='';u.hash='';const key=u.href,game=key===urls[0]||key===urls[1];
 e.respondWith((async()=>{const c=await caches.open(CACHE);try{
  const r=await fetch(req,game?{cache:'no-store'}:{});
  if(r.ok&&r.type!=='opaque'){try{await c.put(key,r.clone());}catch{}}
  return r;
 }catch(err){const saved=await c.match(key)||(game?await c.match(urls[1]):null);if(saved)return saved;
  return new Response('BREACH: offline resource unavailable',{status:503,headers:{'Content-Type':'text/plain; charset=utf-8','X-Breach-Offline':'1'}});
 }})());
});

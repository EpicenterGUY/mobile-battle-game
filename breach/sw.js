'use strict';
const CACHE='breach-offline-v155-b73d-extra';
const SCOPE=new URL(self.registration.scope);
const urls=['./','index.html','manual.html','manifest.webmanifest','icon-192.svg','icon-512.svg'].map(p=>new URL(p,SCOPE).href);
const isGame=u=>u.origin===SCOPE.origin&&u.pathname.startsWith(SCOPE.pathname)&&['','index.html','manual.html','manifest.webmanifest','icon-192.svg','icon-512.svg'].includes(u.pathname.slice(SCOPE.pathname.length));
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(urls))));
self.addEventListener('message',e=>{if(e.data?.type==='BREACH_SKIP_WAITING')e.waitUntil(self.skipWaiting());});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(names=>Promise.all(names.filter(n=>n.startsWith('breach-offline-')&&n!==CACHE).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const req=e.request,u=new URL(req.url);if(req.method!=='GET'||!isGame(u))return;u.search='';u.hash='';const key=u.href;e.respondWith((async()=>{const c=await caches.open(CACHE);try{const r=await fetch(req);if(r.ok&&r.type!=='opaque')await c.put(key,r.clone());return r;}catch(err){const saved=await c.match(key);if(saved)return saved;if(req.mode==='navigate'&&(key===urls[0]||key===urls[1])){const fallback=await c.match(urls[1]);if(fallback)return fallback;}return new Response('BREACH: offline resource unavailable',{status:503,headers:{'Content-Type':'text/plain; charset=utf-8'}});}})());});

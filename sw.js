/* Ibom Air: keeps the boarding pass and core files available offline.
   Network first, so a new deploy always shows; saved copies are only a fallback. */
const V='ibom-v7';
const CORE=['/check-in/boarding-pass','/offline','/assets/img/logo.png','/assets/img/logo-light.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);if(u.origin!==location.origin)return;
  if(u.pathname.startsWith('/assets/')){
    e.respondWith(fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(V).then(c=>c.put(r,cp))}return res}).catch(()=>caches.match(r,{ignoreSearch:false}).then(m=>m||caches.match(r,{ignoreSearch:true}))));return}
  if(r.mode==='navigate'){e.respondWith(fetch(r).then(res=>{if(u.pathname==='/check-in/boarding-pass'){const cp=res.clone();caches.open(V).then(c=>c.put(u.pathname,cp))}return res}).catch(()=>caches.match(u.pathname).then(m=>m||caches.match('/offline'))))}
});

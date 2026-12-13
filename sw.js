/* Ibom Air concept — keeps the boarding pass and core assets available offline */
const V='ibom-concept-v1';
const CORE=['/check-in/boarding-pass','/assets/css/site.css','/assets/js/site.js','/assets/js/flow.js','/assets/img/logo.png','/assets/img/logo-light.png','/offline'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);if(u.origin!==location.origin)return;
  if(u.pathname.startsWith('/assets/')){e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{const cp=res.clone();caches.open(V).then(c=>c.put(r,cp));return res})));return}
  if(r.mode==='navigate'){e.respondWith(fetch(r).then(res=>{if(u.pathname==='/check-in/boarding-pass'){const cp=res.clone();caches.open(V).then(c=>c.put(u.pathname,cp))}return res}).catch(()=>caches.match(u.pathname).then(m=>m||caches.match('/offline'))))}
});

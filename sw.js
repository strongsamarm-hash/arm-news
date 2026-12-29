// Aumente a versão a cada mudança no app (não é preciso a cada edição).
const V='armnews-app-v1',N='armnews-edicoes';
const BASE=['./','index.html','manifest.webmanifest','icons/icon-192.png','icons/icon-512.png',...['lf400','lf600','lf700','lf900','nr400','nr700'].map(f=>`fontes/${f}.woff2`)];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(BASE.map(u=>new Request(u,{cache:'reload'}))))));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('armnews-app-')&&n!==V).map(n=>caches.delete(n)))).then(()=>clients.claim())));
self.addEventListener('message',e=>{if(e.data==='ativar')self.skipWaiting()});
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.origin!==location.origin||!u.href.startsWith(self.registration.scope))return;
  if(u.pathname.includes('/edicoes/')){
    // rede primeiro; sem rede, a cópia guardada
    e.respondWith((async()=>{const c=await caches.open(N);
      try{const r=await fetch(e.request,{signal:AbortSignal.timeout(8000)});if(r.ok)await c.put(u.pathname,r.clone());return r}
      catch{return await c.match(u.pathname)||Response.error()}})());return}
  e.respondWith((async()=>{const c=await caches.open(V);
    return await c.match(e.request.mode==='navigate'?'index.html':e.request,{ignoreSearch:true})||fetch(e.request)})());
});

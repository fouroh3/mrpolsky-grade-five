/* Network first for pages. Only the offline page, its styles and one icon are cached; no lessons, ads or analytics. */
const CACHE="g5-shell-c46108f0",PRE=["offline.html", "assets/icons/icon-192.png", "assets/site.css", "assets/design-system.css", "assets/subject-navigation.css", "assets/grade5.css", "assets/search.css"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>Promise.all(PRE.map(u=>c.add(new Request(u,{cache:'reload'})).catch(()=>{})))));self.skipWaiting();});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('g5-shell-')&&x!==CACHE).map(x=>caches.delete(x)))).then(()=>self.clients.claim()));});
self.addEventListener('fetch',e=>{const r=e.request;if(new URL(r.url).origin!==self.location.origin)return;
 if(r.mode==='navigate'){e.respondWith(fetch(r).catch(()=>caches.match('offline.html',{ignoreSearch:true})));return;}
 if(r.destination==='style'||r.destination==='font'||r.destination==='image'){e.respondWith(fetch(r).catch(()=>caches.match(r,{ignoreSearch:true})));}});

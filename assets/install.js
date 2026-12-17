/* Add to Home Screen: uses the browser's install prompt when it offers one, otherwise shows steps for each device. */
(()=>{
 /* Offline fallback: a tiny service worker on the live host only (never on the review preview). */
 const me=document.currentScript&&document.currentScript.src;
 if(me&&'serviceWorker'in navigator&&['gradefive.mrpolsky.com','localhost','127.0.0.1'].includes(location.hostname))
  navigator.serviceWorker.register(new URL('../sw.js',me).href).catch(()=>{});
 const btn=document.querySelector('[data-install]'),dlg=document.getElementById('install-dialog');
 if(!btn||!dlg)return;
 if(matchMedia('(display-mode: standalone)').matches||navigator.standalone)return;
 const go=dlg.querySelector('[data-install-prompt]');let deferred=null;
 const ua=navigator.userAgent,ios=/iPhone|iPad|iPod/.test(ua)||(/Macintosh/.test(ua)&&navigator.maxTouchPoints>1);
 const os=ios?'ios':/Android/.test(ua)?'android':'desktop';
 dlg.querySelectorAll('details').forEach(d=>{d.open=d.dataset.os===os;});
 btn.hidden=false;
 addEventListener('beforeinstallprompt',e=>{e.preventDefault();deferred=e;go.hidden=false;});
 addEventListener('appinstalled',()=>{btn.hidden=true;if(dlg.open)dlg.close();});
 go.addEventListener('click',async()=>{if(!deferred)return;deferred.prompt();await deferred.userChoice.catch(()=>{});deferred=null;go.hidden=true;dlg.close();});
 btn.addEventListener('click',()=>{if(dlg.showModal)dlg.showModal();else dlg.setAttribute('open','');});
 dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close();});
})();

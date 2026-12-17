/* Manual placements only. Private previews never request advertisements. */
(()=>{
 if(location.hostname!=='gradefive.mrpolsky.com')return;
 const slots=[...document.querySelectorAll('.advertising-break .adsbygoogle')];
 if(!slots.length)return;
 let loaded=false;
 function load(){
  if(loaded)return;loaded=true;
  const s=document.createElement('script');s.async=true;
  s.crossOrigin='anonymous';s.src='https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1733322131653865';
  document.head.append(s);
 }
 function request(slot){
  if(!slot.getClientRects().length)return;
  if(slot.dataset.requested)return;
  slot.dataset.requested='true';load();
  (window.adsbygoogle=window.adsbygoogle||[]).push({});
 }
 if('IntersectionObserver'in window){
  const observer=new IntersectionObserver(entries=>entries.forEach(e=>{
   if(e.isIntersecting){request(e.target);observer.unobserve(e.target);}
  }),{rootMargin:'300px 0px'});
  slots.forEach(s=>observer.observe(s));
 }else{
  slots.forEach(request);
  window.addEventListener('resize',()=>slots.forEach(request),{passive:true});
 }
})();

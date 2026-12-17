/* Existing GA4 property, public canonical host only. Never read student form values. */
(()=>{
 if(location.hostname!=='gradefive.mrpolsky.com')return;
 const id=document.currentScript?.dataset.measurementId;if(!/^G-[A-Z0-9]+$/.test(id||''))return;
 const clean=value=>{if(!value)return '';try{const u=new URL(value,location.href);return u.origin+u.pathname;}catch{return '';}};
 window.dataLayer=window.dataLayer||[];
 window.gtag=window.gtag||function(){window.dataLayer.push(arguments);};
 window.gtag('js',new Date());
 window.gtag('config',id,{allow_google_signals:false,allow_ad_personalization_signals:false,page_location:clean(location.href),page_referrer:clean(document.referrer)});
 const script=document.createElement('script');script.async=true;script.src='https://www.googletagmanager.com/gtag/js?id='+encodeURIComponent(id);document.head.append(script);
 document.addEventListener('click',event=>{
  const a=event.target.closest('a[href]');if(!a||a.closest('.advertising-break'))return;
  let url;try{url=new URL(a.href,location.href);}catch{return;}
  if(!['http:','https:'].includes(url.protocol))return;
  // This explicit event contains only a destination path; no answers, names or query strings.
  const type=/\.pdf$/i.test(url.pathname)?'class_resource':url.origin===location.origin?'site_navigation':'external_resource';
  window.gtag('event','select_content',{content_type:type,item_id:url.origin+url.pathname});
 });
})();

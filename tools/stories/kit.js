(function(){
function syncTheme(){if(/[?&]dark=1/.test(location.search)){document.documentElement.classList.add('dark');return}var d=false;try{d=parent!==window?parent.document.documentElement.classList.contains('dark'):(localStorage.getItem('polsky-theme')==='dark'||(matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches))}catch(e){}document.documentElement.classList.toggle('dark',d)}
syncTheme();try{if(parent!==window)new MutationObserver(syncTheme).observe(parent.document.documentElement,{attributes:true})}catch(e){}
var R=Math.PI/180,p1=49,p2=77,n=Math.log(Math.cos(p1*R)/Math.cos(p2*R))/Math.log(Math.tan(Math.PI/4+p2*R/2)/Math.tan(Math.PI/4+p1*R/2));
var F=Math.cos(p1*R)*Math.pow(Math.tan(Math.PI/4+p1*R/2),n)/n;
function rho(lat){return F/Math.pow(Math.tan(Math.PI/4+lat*R/2),n)}
window.G5={
 px:function(lon,lat){var r=rho(lat),r0=rho(62),X=r*Math.sin(n*R*(lon+96)),Y=r0-r*Math.cos(n*R*(lon+96));return [1194.5*X+426.35,451.38-1194.5*Y]},
 $:function(i){return document.getElementById(i)},
 NS:'http://www.w3.org/2000/svg',
 drawMap:function(svg,only){var g=document.createElementNS(G5.NS,'g');g.id='land';var h='';
  for(var k in MAP.provinces){if(only&&only.indexOf(k)<0)continue;h+='<path class="prov" id="p-'+k+'" d="'+MAP.provinces[k]+'" fill-rule="evenodd"/>'}
  h+='<path class="lake" d="'+MAP.lakes+'" fill-rule="evenodd"/>';g.innerHTML=h;svg.appendChild(g);return g},
 el:function(tag,attrs,parent){var e=document.createElementNS(G5.NS,tag);for(var a in attrs)e.setAttribute(a,attrs[a]);if(parent)parent.appendChild(e);return e}
};
})();

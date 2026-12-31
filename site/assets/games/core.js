/* Shared helpers for the Grade 5 games: question banks, theme sync, sound, best scores.
   Questions come from the lessons' own quick checks (built by scripts/games.py). */
(function(){
var C=window.GameCore={};
C.$=function(i){return document.getElementById(i)};
C.rand=function(n){return Math.floor(Math.random()*n)};
C.shuffle=function(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=C.rand(i+1),t=a[i];a[i]=a[j];a[j]=t}return a};
C.esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
C.params=function(){var p={};location.search.replace(/^\?/,'').split('&').forEach(function(x){var k=x.split('=');if(k[0])p[k[0]]=decodeURIComponent(k[1]||'')});return p};
C.reduced=function(){return window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches};
C.syncTheme=function(){var d=false;try{d=parent!==window?parent.document.documentElement.classList.contains('dark'):(localStorage.getItem('polsky-theme')==='dark'||(matchMedia('(prefers-color-scheme: dark)').matches&&localStorage.getItem('polsky-theme')!=='light'))}catch(e){}
 document.documentElement.classList.toggle('dark',d)};
C.syncTheme();try{if(parent!==window)new MutationObserver(C.syncTheme).observe(parent.document.documentElement,{attributes:true})}catch(e){}
/* Load banks for ?u=id1,id2. Each question: {l:lesson, q, c:[shuffled choices], a:index, x:explain, u:unitTitle}. */
C.load=function(ids){
 var base=new URL('../../assets/games/',document.baseURI).href;
 if(!ids.length)return fetch(base+'index.json').then(function(r){return r.json()}).then(function(ix){return ix.length?C.load(ix.map(function(i){return i.id})):[]}).catch(function(){return []});   /* opened without a unit: use them all */
 return Promise.all(ids.map(function(id){return fetch(base+id+'.json').then(function(r){if(!r.ok)throw 0;return r.json()}).catch(function(){return null})})).then(function(bs){
  var out=[];bs.forEach(function(b){if(!b)return;b.q.forEach(function(r){out.push({l:r[0],q:r[1],o:r[2],a:r[3],x:r[4],u:b.title,acc:b.accent,h:r[5]||0})})});return out})};
C.prep=function(q){var idx=C.shuffle(q.o.map(function(_,i){return i}));return {l:q.l,q:q.q,u:q.u,x:q.x,h:q.h,c:idx.map(function(i){return q.o[i]}),a:idx.indexOf(q.a)}};
C.ids=function(){var u=C.params().u||'';return u.split(',').filter(Boolean)};
/* Best scores, per game and question set, on this device only. */
C.best=function(game,v){var k='g5-game-best:'+game+':'+(C.params().u||'');var o=0;try{o=+localStorage.getItem(k)||0;if(v!=null&&v>o){localStorage.setItem(k,v);return {best:v,isNew:true}}}catch(e){}return {best:o,isNew:false}};
/* Small WebAudio sounds. Off until the player turns them on, so a class stays quiet. */
var ac=null,muted=true;try{muted=localStorage.getItem('g5-game-sound')!=='on'}catch(e){}
C.sound=function(){return !muted};
C.setSound=function(on){muted=!on;try{localStorage.setItem('g5-game-sound',on?'on':'off')}catch(e){}};
C.beep=function(f,d,t,v){if(muted)return;try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();var o=ac.createOscillator(),g=ac.createGain();o.type=t||'sine';o.frequency.value=f;g.gain.value=v||.06;o.connect(g);g.connect(ac.destination);var n=ac.currentTime;g.gain.setValueAtTime(v||.06,n);g.gain.exponentialRampToValueAtTime(.0001,n+d);o.start(n);o.stop(n+d)}catch(e){}};
C.good=function(){C.beep(660,.1,'triangle');setTimeout(function(){C.beep(990,.16,'triangle')},90)};
C.bad=function(){C.beep(180,.25,'sawtooth',.05)};
/* Confetti burst, skipped for reduced motion. */
C.confetti=function(host){if(C.reduced())return;var cv=document.createElement('canvas');cv.className='confetti';cv.setAttribute('aria-hidden','true');(host||document.body).appendChild(cv);var w=cv.width=cv.offsetWidth,h=cv.height=cv.offsetHeight,x=cv.getContext('2d'),cs=['#fbbf24','#34d399','#60a5fa','#f472b6','#a78bfa','#fb7185'];
 var p=[];for(var i=0;i<110;i++)p.push({x:w/2,y:h*.45,vx:(Math.random()-.5)*14,vy:-Math.random()*13-3,s:5+Math.random()*6,c:cs[i%6],r:Math.random()*6});
 var t=0;(function f(){x.clearRect(0,0,w,h);p.forEach(function(q){q.vy+=.42;q.x+=q.vx;q.y+=q.vy;q.r+=.2;x.save();x.translate(q.x,q.y);x.rotate(q.r);x.fillStyle=q.c;x.fillRect(-q.s/2,-q.s/4,q.s,q.s/2);x.restore()});if(++t<120)requestAnimationFrame(f);else cv.remove()})()};
C.fatal=function(el,msg){el.innerHTML='<div class="gc-card"><h2>Hmm, the questions did not load</h2><p>'+C.esc(msg||'Check your connection and try again.')+'</p><a class="gc-btn" href="../../games/index.html">Back to Games</a></div>'};
})();

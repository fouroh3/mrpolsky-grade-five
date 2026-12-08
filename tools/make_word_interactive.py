"""Write site/interactives/word-lab/index.html (modes: build, origins, shades)."""
import os
src = open(os.path.join(os.path.dirname(__file__), '..', 'site', 'interactives', 'purpose-sorter', 'index.html'), encoding='utf-8').read()
head = src.split('<body>')[0].replace('Purpose Sorter: inform, persuade or entertain?', 'Word Lab').replace('</style>', '''
.tabs{display:flex;gap:6px;flex-wrap:wrap}.tabs button[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:#fff}.dark .tabs button[aria-pressed="true"]{color:#06142e}
.sel{display:flex;gap:6px;flex-wrap:wrap}.sel .chip{min-height:40px;font-size:14px}.sel .chip[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:#fff}.dark .sel .chip[aria-pressed="true"]{color:#06142e}
.big{font-size:30px;font-weight:800;text-align:center;padding:10px;border-radius:14px;background:var(--paper);border:1px solid var(--line);word-break:break-word}.big small{display:block;font-size:14px;font-weight:600;color:var(--muted)}
.found{display:flex;gap:5px;flex-wrap:wrap}.found span{background:var(--ok-soft);border:1px solid var(--ok);border-radius:999px;padding:3px 10px;font-size:13px;font-weight:700}
.lad{display:flex;gap:7px;flex-wrap:wrap}.lad .chip{min-height:46px;font-size:16px}.slots{display:grid;gap:5px}.slots div{border:2px dashed var(--line);border-radius:10px;min-height:40px;padding:8px 11px;font-size:15px;font-weight:700}.slots div.f{border-style:solid;border-color:var(--ok);background:var(--ok-soft)}
</style>''')
body = r'''<body>
<div class="app"><div class="top"><h1>Word Lab</h1><div class="tabs" role="group" aria-label="Choose an activity"><button class="btn" data-t="build" aria-pressed="false" type="button">Word Builder</button><button class="btn" data-t="origins" aria-pressed="false" type="button">Word Origins</button><button class="btn" data-t="shades" aria-pressed="false" type="button">Shades of Meaning</button></div></div>
<div class="main" style="grid-template-columns:1fr"><div class="box" id="stage"></div></div>
<div class="fb" id="fb" role="status" aria-live="polite"></div></div>
<script>
(function(){function apply(d){document.documentElement.classList.toggle('dark',!!d)}
 try{const pd=parent.document.documentElement;apply(pd.classList.contains('dark'));new MutationObserver(()=>apply(pd.classList.contains('dark'))).observe(pd,{attributes:true,attributeFilter:['class']})}
 catch(e){const m=matchMedia('(prefers-color-scheme: dark)');apply(m.matches)}})();
const $=(s,r=document)=>r.querySelector(s);const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const fb=$('#fb');function say(t,c){fb.className='fb '+(c||'');fb.textContent=t}
let tab=new URLSearchParams(location.search).get('mode');if(!['build','origins','shades'].includes(tab))tab='build';
/* ---------- Word Builder ---------- */
const PRE=[['','no prefix'],['re','again or back'],['trans','across'],['ex','out'],['im','in'],['pre','before'],['circum','around'],['un','not']];
const BASE=['port','form','dict','navigate','happy','play','view','joy','danger','move','enjoy','president'];
const SUF=[['','no suffix'],['ous','full of'],['ment','act or result'],['ial','relating to']];
const W={'re|port|':['report','carry back (bring back news)'],'trans|port|':['transport','carry across'],'ex|port|':['export','carry out'],'im|port|':['import','carry in'],'re|form|':['reform','form again, make better'],'trans|form|':['transform','change the form of something'],'pre|dict|':['predict','say before it happens'],'circum|navigate|':['circumnavigate','sail all the way around'],'un|happy|':['unhappy','not happy'],'re|play|':['replay','play again'],'pre|view|':['preview','view before'],'|joy|ous':['joyous','full of joy'],'|danger|ous':['dangerous','full of danger'],'|move|ment':['movement','the act of moving'],'|enjoy|ment':['enjoyment','the result of enjoying'],'|president|ial':['presidential','relating to a president']};
const bs={p:0,b:0,s:0,found:{}};
function build(){const st=$('#stage');st.innerHTML='<h2>Build a word from its parts</h2><div><label class="l" style="font-size:12px;font-weight:700;color:var(--muted)">PREFIX (goes first)</label><div class="sel" id="sp"></div></div><div><label style="font-size:12px;font-weight:700;color:var(--muted)">BASE OR ROOT</label><div class="sel" id="sb"></div></div><div><label style="font-size:12px;font-weight:700;color:var(--muted)">SUFFIX (goes last)</label><div class="sel" id="ss"></div></div><div class="big" id="out"></div><div><b id="cnt"></b><div class="found" id="fnd"></div></div>';
 const mk=(id,arr,k,lab)=>{$(id).innerHTML=arr.map((a,i)=>'<button type="button" class="chip" data-i="'+i+'" aria-pressed="'+(bs[k]===i)+'">'+esc(lab(a))+'</button>').join('');$(id).onclick=e=>{const b=e.target.closest('button');if(!b)return;bs[k]=+b.dataset.i;build()}};
 mk('#sp',PRE,'p',a=>a?a[0]+'-':'none');$('#sp').querySelectorAll('button')[0].textContent='none';mk('#sb',BASE,'b',a=>a);mk('#ss',SUF,'s',a=>a[0]?'-'+a[0]:'none');
 $('#sp').querySelectorAll('button')[0].textContent='none';$('#ss').querySelectorAll('button')[0].textContent='none';
 const key=PRE[bs.p][0]+'|'+BASE[bs.b]+'|'+SUF[bs.s][0],w=W[key];
 if(w){bs.found[key]=1;$('#out').innerHTML=esc(w[0])+'<small>'+esc(w[1])+'</small>';say('That is a real word! '+PRE[bs.p][1]+(SUF[bs.s][0]?' + '+SUF[bs.s][1]:'')+'. Find them all.','ok')}
 else{$('#out').innerHTML=esc((PRE[bs.p][0]?PRE[bs.p][0]+'-':'')+BASE[bs.b]+(SUF[bs.s][0]?'-'+SUF[bs.s][0]:''))+'<small>not a word yet. Try another part.</small>';say('Not every mix makes a word. Change one part at a time and watch what happens.','')}
 const n=Object.keys(bs.found).length;$('#cnt').textContent='Words found: '+n+' of '+Object.keys(W).length;$('#fnd').innerHTML=Object.keys(bs.found).map(k=>'<span>'+esc(W[k][0])+'</span>').join('');
 if(n===Object.keys(W).length)say('You found all '+n+' words! Prefixes and suffixes change a word’s meaning or job.','ok')}
/* ---------- Word Origins ---------- */
const LANGS=['Inuktitut','an Algonquian language','Japanese','Persian','Venetian (Italian)','Greek','Taíno (Caribbean)'];
const OR=[['kayak','Inuktitut','From the Inuktitut word qajaq, the hunting boat of the Inuit.'],['moose','an Algonquian language','Borrowed into English in the 1600s from an Algonquian language of eastern North America.'],['toboggan','an Algonquian language','Probably from Mi’kmaq or Abenaki words for a sled. French Canadians shaped it into tabaganne.'],['tsunami','Japanese','From the Japanese words for harbour wave.'],['pyjamas','Persian','From Persian words for leg and clothing, which came into English through Hindustani.'],['quarantine','Venetian (Italian)','From the Venetian word for “forty days”, the time ships waited before landing.'],['thesaurus','Greek','From a Greek word for treasure or storehouse. A thesaurus is a treasure chest of words.'],['canoe','Taíno (Caribbean)','Probably from a Caribbean word recorded by Columbus’s crew; the Taíno word kanawa is the likely source.']];
let oi=0,ok=0,od=false;
function origins(){const st=$('#stage');if(oi>=OR.length){st.innerHTML='<h2>Finished</h2><div class="big">'+ok+' out of '+OR.length+'<small>Words travel with the people who use them.</small></div><div class="row"><button class="btn primary" id="rs" type="button">Play again</button></div>';$('#rs').onclick=()=>{oi=0;ok=0;origins()};say('Languages borrow from each other all the time.','ok');return}
 const o=OR[oi];const opts=[o[1]];LANGS.filter(l=>l!==o[1]).sort(()=>Math.random()-.5).slice(0,3).forEach(l=>opts.push(l));opts.sort(()=>Math.random()-.5);od=false;
 st.innerHTML='<h2>Word '+(oi+1)+' of '+OR.length+'</h2><div class="big">'+esc(o[0])+'<small>Which language did this word come from?</small></div><div class="opts" style="grid-template-columns:1fr 1fr">'+opts.map(l=>'<button class="btn" data-l="'+esc(l)+'" type="button">'+esc(l)+'</button>').join('')+'</div><div class="row"><button class="btn primary" id="nx" type="button" hidden>Next word</button></div>';
 say('Take a guess. You will learn the story either way.','');
 st.querySelectorAll('[data-l]').forEach(b=>b.onclick=()=>{if(od)return;od=true;const g=b.dataset.l===o[1];if(g)ok++;b.classList.add(g?'right':'wrong');st.querySelectorAll('[data-l]').forEach(x=>{if(x.dataset.l===o[1])x.classList.add('right');x.disabled=true});say((g?'Yes! ':'Not quite. ')+o[2],g?'ok':'bad');$('#nx').hidden=false});
 $('#nx').onclick=()=>{oi++;origins()}}
/* ---------- Shades of Meaning ---------- */
const LAD=[['temperature',['chilly','cold','freezing','frozen']],['size',['big','large','huge','gigantic']],['feeling',['unhappy','sad','miserable','heartbroken']],['tired',['sleepy','tired','worn out','exhausted']],['speed',['slow','steady','quick','speedy','lightning-fast']]];
let li=0,pick=[],shuf=[];
function shades(){const st=$('#stage');if(li>=LAD.length){st.innerHTML='<h2>Finished</h2><div class="big">You ordered all '+LAD.length+' ladders<small>Choosing the exact word makes your writing stronger.</small></div><div class="row"><button class="btn primary" id="rs" type="button">Play again</button></div>';$('#rs').onclick=()=>{li=0;shades()};say('A thesaurus lists synonyms, but you decide which shade fits.','ok');return}
 const L=LAD[li];if(!shuf.length||pick.length===0&&shuf._i!==li){shuf=L[1].slice().sort(()=>Math.random()-.5);shuf._i=li}
 st.innerHTML='<h2>Ladder '+(li+1)+' of '+LAD.length+': '+esc(L[0])+'</h2><p style="margin:0">Tap the words from the <b>weakest</b> to the <b>strongest</b>.</p><div class="lad">'+shuf.map(w=>'<button class="chip" type="button" data-w="'+esc(w)+'"'+(pick.includes(w)?' disabled':'')+'>'+esc(w)+'</button>').join('')+'</div><div class="slots">'+L[1].map((w,i)=>'<div class="'+(pick[i]?'f':'')+'">'+(pick[i]?esc(pick[i]):(i===0?'weakest':i===L[1].length-1?'strongest':'…'))+'</div>').join('')+'</div><div class="row"><button class="btn" id="rt" type="button">Reset</button></div>';
 say('Which word is the mildest?','');
 st.querySelectorAll('[data-w]').forEach(b=>b.onclick=()=>{const w=b.dataset.w,n=pick.length;if(L[1][n]===w){pick.push(w);if(pick.length===L[1].length){say('Perfect order! '+L[1].join(' → '),'ok');shades_done()}else{shades();say('Yes! Next one.','ok')}}else{say('Hmm, is there a milder word? Look again at how strong “'+w+'” feels.','bad')}});
 $('#rt').onclick=()=>{pick=[];shades()};}
function shades_done(){const st=$('#stage');st.querySelectorAll('[data-w]').forEach(b=>b.disabled=true);const s=document.createElement('button');s.className='btn primary';s.type='button';s.textContent='Next ladder';s.onclick=()=>{li++;pick=[];shuf=[];shades()};st.querySelector('.row').appendChild(s);st.querySelectorAll('.slots div').forEach((d,i)=>{d.className='f';d.textContent=LAD[li][1][i]})}
function go(){document.querySelectorAll('[data-t]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===tab));({build,origins,shades})[tab]();if(tab==='build'&&!Object.keys(bs.found).length)say('Pick a prefix, a base and a suffix. Can you find all 16 words?','')}
document.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{tab=b.dataset.t;go()});go();
</script>
</body>
</html>
'''
d = os.path.join(os.path.dirname(__file__), '..', 'site', 'interactives', 'word-lab'); os.makedirs(d, exist_ok=True)
open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(head + body)
print('word-lab written')

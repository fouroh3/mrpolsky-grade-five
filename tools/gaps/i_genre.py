from ibase import write
CSS = r'''
input[type=range]{width:100%;accent-color:var(--a)}
select,input[type=text]{font:inherit;color:var(--ink);background:var(--paper);border:1.5px solid var(--line);border-radius:10px;padding:8px 10px;min-height:44px;max-width:100%}
.big{font:700 clamp(16px,2.6vw,20px)/1.4 Manrope,"DM Sans",sans-serif}
.stamp{display:inline-block;padding:3px 12px;border:3px solid var(--bad);color:var(--bad);border-radius:8px;font:800 14px Manrope,sans-serif;transform:rotate(-3deg);letter-spacing:.06em}
.stamp.ok{border-color:var(--ok);color:var(--ok)}
.ing{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}.ing span{padding:3px 10px;border-radius:99px;border:1.5px dashed var(--line);font-size:13px;font-weight:700;color:var(--muted)}.ing span.on{border-style:solid;border-color:var(--ok);color:var(--ok);background:color-mix(in srgb,var(--ok) 10%,var(--paper))}
.sky{background:radial-gradient(circle at 80% 20%,#8b5cf6 0,transparent 40%),linear-gradient(160deg,#0f172a,#1e1b4b 60%,#312e81);color:#e0e7ff;border-radius:14px;padding:12px 14px}
.sky h2{color:#fff}.sky .hint{color:#c7d2fe}.sky .btn{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.25);color:#e0e7ff}.sky .btn[aria-pressed=true]{background:#8b5cf6;border-color:#c4b5fd;color:#fff}
.sky .out{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.2);border-radius:12px;padding:10px 12px;margin-top:8px}
.script{background:#fffdf5;color:#27200f;border:1px solid #e6dcc0;border-radius:6px;padding:10px 14px;font:15px/1.5 "Courier New",Courier,monospace;box-shadow:inset 0 0 0 1px #fff,0 6px 14px rgba(0,0,0,.12)}
html.dark .script{background:#2a2517;color:#f3ead0;border-color:#5a4d2a}
.ln{padding:3px 6px;border-radius:6px;border-left:5px solid transparent}.ln b{text-transform:uppercase;letter-spacing:.04em}.ln i{color:#8a6a1f}html.dark .ln i{color:#e8c872}
.ln.cur{background:rgba(250,204,21,.28);border-left-color:#eab308}.ln.mine{background:rgba(59,130,246,.15)}.ln.dim{opacity:.5}
.mock{display:grid;grid-template-columns:2fr 1fr;gap:8px;background:#fbfaf6;color:#1b2a1b;border-radius:10px;padding:10px;border:1px solid #d9d4c3;font-family:Georgia,serif}
html.dark .mock{background:#1b2519;color:#e4eed7;border-color:#41533b}
.mock h3{margin:0;font:800 20px Georgia,serif}.mock .hot{display:block;cursor:pointer;border-radius:6px;padding:3px 6px;border:2px dashed transparent;text-align:left;background:none;font:inherit;color:inherit;width:100%}
.mock .hot:hover,.mock .hot:focus-visible{border-color:var(--a)}.mock .hot.got{border-color:var(--ok);border-style:solid;background:color-mix(in srgb,var(--ok) 10%,transparent)}.mock .hot.tgt{border-color:var(--bad)}
.badge{display:inline-grid;place-items:center;width:20px;height:20px;border-radius:50%;background:var(--a);color:var(--on);font:700 12px "DM Sans",sans-serif;margin-right:4px;vertical-align:middle}
.cap{font:italic 13px Georgia,serif;color:#5a6b50}html.dark .cap{color:#b5c8a8}
@media(max-width:640px){.bar p{display:none}}
@media(max-width:560px){.script{font-size:12px;line-height:1.28;padding:5px 7px}.ln{padding:1px 4px}.panel:has(.script)>.hint{display:none}.panel:has(.script) .btn{min-height:32px;font-size:12px;padding:2px 8px}.mock{grid-template-columns:1.5fr 1fr;padding:6px;gap:4px;font-size:12px}.mock h3{font-size:15px}.mock .hot{padding:2px 3px;font-size:12px}.mock b{font-size:12px!important}.badge{width:16px;height:16px;font-size:10px;margin-right:2px}.cap{font-size:11px}.mock .hot span[style]{font-size:11px!important}}
'''
JS = r'''
var HERO=[
 'The lumberjack was strong.',
 'The lumberjack was the strongest worker in camp.',
 'He could carry a whole log under each arm and still wave.',
 'He could carry a hundred logs at once, and he whistled the whole way.',
 'When he sneezed, a forest fell down, and he used the logs to build a bridge before lunch.',
 'He was so strong that when he stomped his boot, it carved a lake, and the lake is still there today.'];
var FACTS=[{f:'Light from the Sun takes about eight minutes to reach Earth.',w:['What if the Sun’s light stopped for eight minutes, and everyone on Earth had to find out why?','What if a signal from far away took years to reach the person who needed it?']},
 {f:'Gravity on Mars is about 38 percent of Earth’s gravity.',w:['What if kids born on Mars grew taller and could never visit Earth?','What if the first Mars sports league used the lighter gravity?']},
 {f:'Sound cannot travel through the empty vacuum of space.',w:['What if a crew could only talk by touching helmets?','What if a spaceship had a secret way to hear in silence?']},
 {f:'Octopuses have three hearts and blue blood.',w:['What if a deep-sea explorer met a species with three hearts that could talk?','What if an ocean city copied octopus tricks to survive?']}];
var SET=['on a colony ship','inside an ocean base','on a space station','in a city of the future'];
var REAL=[{s:'Mars has less gravity than Earth.',r:1,why:'Real. About 38 percent of Earth’s.'},{s:'People can breathe on Mars without help.',r:0,why:'Imagined. The air on Mars is almost all carbon dioxide and very thin.'},
 {s:'Robots called rovers explore Mars today.',r:1,why:'Real. Rovers like Perseverance have explored Mars.'},{s:'Aliens live under the surface of Mars.',r:0,why:'Imagined. No life has been found there so far.'},
 {s:'A spaceship can travel faster than light.',r:0,why:'Imagined. As far as scientists know, nothing can.'},{s:'Astronauts live aboard the International Space Station.',r:1,why:'Real. People live and work there.'}];
var SCRIPT=[['N','(Evening. A garden. ZARA kneels by a seed tray. ROBO-PUP sniffs the soil.)'],['Z','Look! Something is growing.'],['R','(wagging, whirring) Beep! Growing is my favourite sound.'],['Z','(shocked) Robo-pup, plants do not make sounds.'],['R','(proudly) Yes they do. Listen closely.'],['N','(A tiny chime plays from the seed tray.)'],['Z','(whispering) It is singing.'],['R','(dancing) Told you!']];
var ROLES={N:{n:'Narrator',c:'#7c3aed'},Z:{n:'Zara',c:'#0f766e'},R:{n:'Robo-pup',c:'#d97706'}};
var FEATS=[{k:'title',n:'Title',t:'Tells you the topic in a few words.'},{k:'head',n:'Heading',t:'Splits the text into parts and tells you what each part is about.'},{k:'bold',n:'Bold word',t:'A key term. It is usually explained in the text or in a glossary.'},{k:'img',n:'Photo or diagram',t:'Shows something that is hard to say in words.'},{k:'cap',n:'Caption',t:'A line under a picture that explains it.'},{k:'side',n:'Sidebar',t:'A box with extra facts that are not in the main text.'},{k:'gloss',n:'Glossary',t:'A mini dictionary for the hard words in the text.'},{k:'map',n:'Map or labels',t:'Shows where something is, or names the parts.'}];
var VIEWS={};
VIEWS.tall=function(m){var lv=0,hero='Pecos the rancher',adj='tall',res='she used the clouds for a hat',made='';
 function draw(){var h='<div class="panel"><h2>The tall tale stretcher</h2><p class="hint">Slide to stretch the exaggeration. A tall tale is a funny story with a larger-than-life hero and impossible, over-the-top details.</p>';
  h+='<label class="hint" for="lv">Exaggeration level: <b id="lvn">'+lv+'</b> of 5</label><input id="lv" type="range" min="0" max="5" value="'+lv+'" aria-describedby="out"><p class="big" id="out" style="margin:8px 0;min-height:3.9em"></p><div class="row"><span id="stamp"></span></div><div class="ing" id="ing"></div>';
  h+='<h2 style="margin-top:12px">Now stretch your own</h2><div class="row"><span>My hero</span><input type="text" id="hn" value="'+esc(hero)+'" aria-label="Your hero" size="16"><span>was so</span><input type="text" id="ad" value="'+esc(adj)+'" aria-label="Adjective" size="8"><span>that</span><input type="text" id="rs" value="'+esc(res)+'" aria-label="The impossible result" size="26"></div><p class="big" id="mine" style="margin-top:8px"></p></div>';m.innerHTML=h;
  $('lv').oninput=function(){lv=+this.value;show()};['hn','ad','rs'].forEach(function(i){$(i).oninput=function(){hero=$('hn').value;adj=$('ad').value;res=$('rs').value;mine()}});show();mine()}
 function show(){$('lvn').textContent=lv;$('out').textContent=HERO[lv];var tall=lv>=3;$('stamp').innerHTML=tall?'<span class="stamp ok">TALL TALE!</span>':'<span class="stamp">TOO BELIEVABLE</span>';
  var ing=[['Larger-than-life hero',lv>=1],['Exaggeration',lv>=2],['Impossible feat',lv>=3],['Funny and over the top',lv>=4],['Explains how something came to be',lv>=5]];$('ing').innerHTML=ing.map(function(x){return '<span class="'+(x[1]?'on':'')+'">'+(x[1]?'✓ ':'')+x[0]+'</span>'}).join('');say(HERO[lv])}
 function mine(){$('mine').textContent=hero+' was so '+adj+' that '+res+'.'}
 draw();};
VIEWS.scifi=function(m){var fi=0,wi=0,si=0,ri=0,sc=0,ans=false;
 function draw(){var F=FACTS[fi];var h='<div class="sky"><h2>The what-if machine</h2><p class="hint">Great science fiction starts with something real, then asks “What if…?” Pick a real fact, a twist and a setting.</p><div class="row" role="group" aria-label="Real fact">';
  FACTS.forEach(function(x,i){h+='<button class="btn" data-f="'+i+'" aria-pressed="'+(i===fi)+'">Fact '+(i+1)+'</button>'});h+='</div><div class="out"><b>Real science:</b> '+esc(F.f)+'</div><div class="row" style="margin-top:8px">';
  F.w.forEach(function(x,i){h+='<button class="btn" data-w="'+i+'" aria-pressed="'+(i===wi)+'">Twist '+(i+1)+'</button>'});SET.forEach(function(x,i){h+='<button class="btn" data-s="'+i+'" aria-pressed="'+(i===si)+'">'+esc(x)+'</button>'});
  h+='</div><div class="out"><b>Your story starter:</b> '+esc(F.w[wi])+' It happens '+esc(SET[si])+'.</div></div>';
  h+='<div class="panel" style="margin-top:8px"><h2>Real science or imagined?</h2><p class="hint" id="rs"></p><div class="row" id="ra"></div><div id="rf"></div></div>';m.innerHTML=h;
  Array.prototype.forEach.call(m.querySelectorAll('[data-f]'),function(b){b.onclick=function(){fi=+b.dataset.f;wi=0;draw()}});Array.prototype.forEach.call(m.querySelectorAll('[data-w]'),function(b){b.onclick=function(){wi=+b.dataset.w;draw()}});Array.prototype.forEach.call(m.querySelectorAll('[data-s]'),function(b){b.onclick=function(){si=+b.dataset.s;draw()}});sort()}
 function sort(){if(ri>=REAL.length){$('rs').textContent='';$('ra').innerHTML='';$('rf').innerHTML='<div class="fb"><b>'+sc+' of '+REAL.length+'.</b> Sci-fi blends real science with imagination. Writers keep what is real and stretch the rest.</div><button class="btn" id="rr" style="margin-top:6px">Play again</button>';$('rr').onclick=function(){ri=0;sc=0;sort()};return}
  var R=REAL[ri];ans=false;$('rf').innerHTML='';$('rs').innerHTML='Statement '+(ri+1)+' of '+REAL.length+': <b>'+esc(R.s)+'</b>';$('ra').innerHTML='<button class="btn" data-a="1">Real science</button><button class="btn" data-a="0">Imagined</button>';
  Array.prototype.forEach.call($('ra').children,function(b){b.onclick=function(){if(ans)return;ans=true;var ok=+b.dataset.a===R.r;if(ok)sc++;b.classList.add(ok?'good':'wrong');$('rf').innerHTML='<div class="fb'+(ok?'':' no')+'">'+esc(R.why)+'</div><button class="btn" id="nx" style="margin-top:6px">Next →</button>';$('nx').onclick=function(){ri++;sort()}}})}
 draw();};
VIEWS.script=function(m){var me='Z',cur=-1,dirs=false;
 function draw(){var h='<div class="panel"><h2>Readers’ theatre</h2><p class="hint">A script has speaker names, dialogue and stage directions in (parentheses). Pick your part, then read the scene one line at a time.</p><div class="row" role="group" aria-label="Pick your part">';
  Object.keys(ROLES).forEach(function(k){h+='<button class="btn" data-r="'+k+'" aria-pressed="'+(k===me)+'" style="border-left:6px solid '+ROLES[k].c+'">I am '+ROLES[k].n+'</button>'});
  h+='<button class="btn" id="td" aria-pressed="'+dirs+'">Show stage directions only</button></div><div class="script" style="margin-top:8px" id="sc">';
  SCRIPT.forEach(function(l,i){var mine=l[0]===me;var d=/^\(.*\)$/.test(l[1]);var txt=l[1].replace(/\(([^)]*)\)/g,'<i>($1)</i>');
   h+='<div class="ln'+(i===cur?' cur':'')+(mine?' mine':'')+(cur>=0&&!mine&&i!==cur?' dim':'')+'" style="'+(dirs&&!/\(/.test(l[1])?'opacity:.25':'')+'"><b style="color:'+ROLES[l[0]].c+'">'+ROLES[l[0]].n+':</b> '+txt+'</div>'});
  h+='</div><div class="row" style="margin-top:8px"><button class="btn pri" id="nx">'+(cur<0?'Start the scene':cur>=SCRIPT.length-1?'Read again':'Next line →')+'</button><span class="hint" id="cue" style="margin:0"></span></div></div>';m.innerHTML=h;
  Array.prototype.forEach.call(m.querySelectorAll('[data-r]'),function(b){b.onclick=function(){me=b.dataset.r;cur=-1;draw()}});$('td').onclick=function(){dirs=!dirs;draw()};
  $('nx').onclick=function(){cur=cur>=SCRIPT.length-1?0:cur+1;draw()};
  if(cur>=0){var l=SCRIPT[cur];var nextMine=SCRIPT.slice(cur+1).findIndex(function(x){return x[0]===me});$('cue').textContent=l[0]===me?'Your turn! Read it out loud with feeling.':nextMine===0?'Get ready. You are next. The line you just read is your cue.':'Follow along and listen for your cue.';say($('cue').textContent)}}
 draw();};
VIEWS.features=function(m){var got={},tgt=-1,sc=0,tries=0;
 function draw(){var ob=function(k,i,inner){return '<button class="hot'+(got[k]?' got':'')+'" data-k="'+k+'"><span class="badge">'+(i+1)+'</span>'+inner+'</button>'};
  var h='<div class="panel"><div class="row" style="justify-content:space-between"><h2>Text features: tap each one</h2><span class="chip">'+Object.keys(got).length+' of '+FEATS.length+' found</span></div><div class="mock"><div>'+ob('title',0,'<h3 style="display:inline">Beavers: Wetland Engineers</h3>')+ob('head',1,'<b style="font-size:16px">How beavers build a dam</b>')+
   ob('bold',2,'<span>Beavers cut down trees and use branches to build a <b>lodge</b> where the family sleeps. The dam slows the stream so the water gets deeper.</span>')+ob('side',5,'<span style="display:block;border:2px solid #8aa37a;border-radius:6px;padding:4px 8px;font-size:13px">Did you know? A beaver’s teeth never stop growing.</span>')+'</div><div>'+
   ob('img',3,'<svg viewBox="0 0 140 70" width="100%" role="img" aria-label="Drawn beaver dam" style="display:block"><rect width="140" height="70" fill="#a7d3e8"/><path d="M0 52q35-14 70 0t70 0V70H0z" fill="#3b82a0"/><path d="M26 52l16-22 18 22zM64 50l14-16 12 16z" fill="#7c4a22"/><path d="M26 52h64" stroke="#4a2a12" stroke-width="3"/></svg>')+ob('cap',4,'<span class="cap">A beaver lodge in the middle of a pond. (drawn)</span>')+ob('map',7,'<span style="font-size:13px">Labels: <b>lodge</b> · <b>dam</b> · <b>pond</b></span>')+ob('gloss',6,'<span style="font-size:13px"><b>Glossary</b><br><b>lodge</b>: a beaver’s home</span>')+'</div></div><div id="info" style="margin-top:8px"></div>'+
   '<div class="row" style="margin-top:8px"><button class="btn pri" id="gm">Play: find the feature</button><span class="hint" id="gq" style="margin:0"></span></div></div>';m.innerHTML=h;
  Array.prototype.forEach.call(m.querySelectorAll('.hot'),function(b){b.onclick=function(){var k=b.dataset.k;if(tgt>=0){tries++;if(FEATS[tgt].k===k){sc++;got[k]=1;next()}else{$('gq').textContent='That is the '+FEATS.filter(function(f){return f.k===k})[0].n.toLowerCase()+'. Look again for the '+FEATS[tgt].n.toLowerCase()+'.'}return}
    got[k]=1;var f=FEATS.filter(function(f){return f.k===k})[0];draw();$('info').innerHTML='<div class="fb"><b>'+f.n+'.</b> '+f.t+'</div>';say(f.n+'. '+f.t)}});
  $('gm').onclick=function(){got={};tgt=0;sc=0;tries=0;draw();ask()};if(tgt>=0)ask();}
 function ask(){$('gq').innerHTML='Tap the <b>'+FEATS[tgt].n.toLowerCase()+'</b>. ('+(tgt+1)+' of '+FEATS.length+')'}
 function next(){tgt++;if(tgt>=FEATS.length){tgt=-1;draw();$('info').innerHTML='<div class="fb"><b>'+sc+' of '+FEATS.length+' found, in '+tries+' taps.</b> Text features are a map of the page. Check them before you read, so you know what to expect.</div>';return}draw();ask()}
 draw();};
'''
write('genre-workshop', 'The genre workshop', 'The genre workshop', 'Stretch a tall tale. Ask “what if?”. Perform a script. Read a page like a map.',
      [['tall','Tall tales'],['scifi','Science fiction'],['script','Scripts'],['features','Text features']], CSS, JS, a='#7c3aed', a2='#3b0764', da='#c4b5fd', da2='#5b21b6')

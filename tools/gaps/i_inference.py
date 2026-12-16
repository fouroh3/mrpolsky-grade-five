from ibase import write
CSS = r'''
.stage{border-radius:12px;overflow:hidden}.scene{width:100%;height:auto;max-height:42vh;display:block;margin:0 auto}
.hot{cursor:pointer}.hot:focus-visible{outline:none}.hot:focus-visible .ring,.hot:hover .ring{stroke:#fde047;stroke-width:4}
.ring{fill:rgba(255,255,255,.001);stroke:rgba(255,255,255,.55);stroke-width:2.5;stroke-dasharray:6 5}
.hot.got .ring{stroke:#fde047;stroke-dasharray:none;fill:rgba(253,224,71,.16)}
.notes{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}
.note{background:#fff7c2;color:#3b3200;padding:6px 10px;border-radius:4px 10px 4px 10px;font-size:13.5px;box-shadow:0 2px 0 rgba(0,0,0,.15);transform:rotate(-.6deg)}
html.dark .note{background:#5a4c10;color:#fff3b0}
.sent{display:inline;padding:2px 3px;border-radius:5px;border:2px solid transparent;background:none;text-align:left;font:inherit;line-height:1.9;cursor:pointer}
.sent:hover{background:var(--soft)}.sent[aria-pressed=true]{background:color-mix(in srgb,var(--a) 22%,var(--paper));border-color:var(--a)}
.sent.ans{border-color:var(--ok)}.sent.miss{border-color:var(--bad);border-style:dashed}
.lensrow{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.lens{padding:10px;border-radius:12px;border:2px solid var(--line);background:var(--paper);text-align:left}.lens[aria-pressed=true]{border-color:var(--a);background:var(--soft)}
.face{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;font-weight:800;color:#fff;margin-bottom:4px}
.scale{display:flex;gap:6px;margin-top:6px}.scale .btn{flex:1;min-height:40px;text-align:center;padding:4px}
@media(max-width:600px){.lens small{display:none}.lens{padding:8px 6px;text-align:center}.bar p{display:none}.scene{max-height:28vh}h2{font-size:15px}}
'''
JS = r'''
var SCENES=[
{t:'Rainy morning',sky:['#3b4f7a','#6f86b3'],q:'What probably happened this morning?',
 clues:[{x:90,y:150,w:120,h:150,n:'The umbrella is dripping a puddle onto the floor.',d:'<path d="M60 70a60 60 0 0 1 120 0z" fill="#f43f5e"/><path d="M120 70v80a14 14 0 0 1-28 0" fill="none" stroke="#e2e8f0" stroke-width="7"/><ellipse cx="110" cy="168" rx="52" ry="10" fill="#7dd3fc" opacity=".7"/>'},
 {x:290,y:200,w:120,h:100,n:'Two boots are caked with mud and sit by the door.',d:'<path d="M20 20h30v50h40v22H20z" fill="#92400e"/><path d="M62 24h30v46h28v22H62z" fill="#a8531a"/><path d="M26 76q12 -6 22 0 M70 76q14 -6 26 0" stroke="#451a03" stroke-width="5" fill="none"/>'},
 {x:480,y:160,w:110,h:130,n:'A lunchbox is open on the table, and it is empty.',d:'<rect x="10" y="40" width="90" height="62" rx="10" fill="#2dd4bf"/><rect x="10" y="40" width="90" height="16" rx="8" fill="#14b8a6"/><path d="M34 40v-14h42v14" fill="none" stroke="#0f766e" stroke-width="6"/><rect x="28" y="70" width="54" height="14" rx="6" fill="#134e4a" opacity=".5"/>'},
 {x:640,y:150,w:90,h:140,n:'The clock on the wall says 3:45.',d:'<circle cx="45" cy="55" r="42" fill="#f8fafc" stroke="#475569" stroke-width="6"/><path d="M45 55V28M45 55l22 14" stroke="#1e293b" stroke-width="6" stroke-linecap="round"/>'}],
 opts:[{t:'Someone came home from school in the rain after walking through mud.',k:2,why:'Wet umbrella, muddy boots, an empty lunchbox and a 3:45 clock all fit this. Four clues point the same way.'},
 {t:'Someone is about to leave for school.',k:1,why:'The clock says 3:45, which is after school. This does not fit all the clues.'},
 {t:'It is a sunny day and nobody went outside.',k:0,why:'A dripping umbrella and muddy boots do not fit a sunny, indoor day.'}]},
{t:'After the game',sky:['#14532d','#3f8f5a'],q:'What can you infer about the soccer game?',
 clues:[{x:90,y:190,w:130,h:100,n:'The cleats are covered in grass stains.',d:'<path d="M10 30h34l6 24h56v26H10z" fill="#f8fafc" stroke="#334155" stroke-width="4"/><path d="M18 82v10M44 82v10M78 82v10M100 82v10" stroke="#334155" stroke-width="6"/><path d="M12 74h96" stroke="#22c55e" stroke-width="10" opacity=".7"/>'},
 {x:290,y:150,w:100,h:150,n:'A gold medal hangs from a hook. The ribbon says FINALS.',d:'<path d="M32 0l20 50M72 0L52 50" stroke="#dc2626" stroke-width="12"/><circle cx="52" cy="78" r="30" fill="#fbbf24" stroke="#b45309" stroke-width="5"/><path d="M52 62l6 12 13 2-10 9 3 13-12-7-12 7 3-13-10-9 13-2z" fill="#b45309"/>'},
 {x:470,y:210,w:80,h:90,n:'The water bottle is empty and the cap is off.',d:'<rect x="22" y="14" width="40" height="76" rx="12" fill="#93c5fd" opacity=".75" stroke="#1d4ed8" stroke-width="4"/><rect x="30" y="2" width="24" height="14" rx="4" fill="#1d4ed8"/>'},
 {x:610,y:170,w:120,h:120,n:'An ice pack sits on a chair next to a sore-looking knee brace.',d:'<rect x="10" y="30" width="70" height="46" rx="10" fill="#38bdf8"/><path d="M20 44h50M20 56h50" stroke="#e0f2fe" stroke-width="4"/><path d="M92 20q22 24 0 60" fill="none" stroke="#d97706" stroke-width="12" stroke-linecap="round"/>'}],
 opts:[{t:'The player played hard in an important game and their team probably won.',k:2,why:'The medal says FINALS and the grass stains, empty bottle and ice pack show hard play. A medal suggests they won or placed. It is a strong inference, not a certain fact.'},
 {t:'The player is the team coach.',k:0,why:'Nothing in the clues says anything about a coach. This is a guess with no proof.'},
 {t:'The game was cancelled before it started.',k:0,why:'Grass stains and a medal do not fit a cancelled game.'}]},
{t:'The quiet room',sky:['#312e81','#6366f1'],q:'What is this person getting ready for?',
 clues:[{x:90,y:140,w:110,h:150,n:'The desk lamp is still on, and it is dark outside.',d:'<path d="M20 90l40 -50 30 18" stroke="#fde68a" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M80 34l34 -20 14 26-34 20z" fill="#fbbf24"/><path d="M30 100h60" stroke="#475569" stroke-width="10" stroke-linecap="round"/><path d="M96 70l30 60-70 0z" fill="#fde68a" opacity=".25"/>'},
 {x:290,y:200,w:130,h:90,n:'Index cards with dates and names are stacked in tidy piles.',d:'<rect x="6" y="40" width="64" height="40" rx="4" fill="#f8fafc" transform="rotate(-6 38 60)"/><rect x="40" y="30" width="64" height="40" rx="4" fill="#fef9c3" transform="rotate(5 70 50)"/><path d="M48 44h40M48 54h30" stroke="#64748b" stroke-width="3"/>'},
 {x:480,y:170,w:110,h:120,n:'A mug of cocoa has a thick skin on top. It went cold.',d:'<path d="M14 30h62v46a20 20 0 0 1-20 20H34a20 20 0 0 1-20-20z" fill="#e2e8f0"/><path d="M76 40h12a12 12 0 0 1 0 28H76" fill="none" stroke="#e2e8f0" stroke-width="7"/><ellipse cx="45" cy="34" rx="29" ry="7" fill="#78350f"/>'},
 {x:640,y:150,w:100,h:150,n:'A sticky note on the wall says: Quiz Friday! Ancient Egypt.',d:'<rect x="10" y="20" width="84" height="84" fill="#fde047" transform="rotate(-4 52 62)"/><path d="M26 48h50M26 62h42M26 76h48" stroke="#854d0e" stroke-width="4" transform="rotate(-4 52 62)"/>'}],
 opts:[{t:'The student is studying late for a quiz about Ancient Egypt.',k:2,why:'The note names the quiz, the cards hold dates and names, the lamp is on in the dark and the cocoa went cold. They have been working a while.'},
 {t:'The student is sleeping.',k:0,why:'A lamp on, cards sorted and a note about a quiz do not fit sleeping.'},
 {t:'The student is baking a cake.',k:0,why:'There is nothing about baking in the clues.'}]}
];
var PASS=[
{t:'Lightning bugs',claim:'Fireflies use their light to talk to each other.',txt:['Fireflies are beetles that make their own light.','In summer, males fly low and flash a pattern of light.','A female on the ground answers with her own flash a few seconds later.','Fireflies are often seen near fields and streams.','Each kind of firefly has its own flash pattern, so they find the right partner.','Many kids catch them in jars.'],ans:[1,2,4]},
{t:'The new bike lane',claim:'The bike lane made the street safer.',txt:['The city painted a bike lane on Pine Street last spring.','Before the lane, there were nine bike crashes on Pine Street in one year.','After the lane, there were two crashes in the next year.','The lane is painted bright green.','Drivers now slow down because cyclists have a clear space.','Some people like to bike for fun on weekends.'],ans:[1,2,4]},
{t:'The mystery of the cold lunchroom',claim:'The heater in the lunchroom is broken.',txt:['The lunchroom is the biggest room in the school.','Students wear their coats at lunch.','The thermometer on the wall reads 12 degrees.','Pizza is served every Friday.','The custodian said the heater makes no sound and the vent blows cold air.','A mural covers one wall.'],ans:[1,2,4]}];
var VIEW={t:'The lost mitten',ev:'On Monday at recess, Sam’s red mitten went missing from the cubbies. By afternoon, the class was upset. Here is the story from three people.',
 lens:[{n:'Sam',c:'#dc2626',says:'It was my favourite pair. Grandma knitted them. I am sure someone took one on purpose, and I feel awful.',feels:'upset and suspicious',know:'how much the mitten matters',miss:'that he left it on the floor of the cubby area'},
 {n:'Mia',c:'#2563eb',says:'I saw a red mitten on the floor by the door and moved it onto the bench so nobody would step on it. Now everyone is acting like I did something wrong.',feels:'worried and defensive',know:'she moved a mitten to help',miss:'that Sam has been looking for it'},
 {n:'Ms. Ko',c:'#0f766e',says:'I saw the mitten on the bench at lunch and put it in the lost-and-found bin. I have not heard anyone ask about it yet.',feels:'calm, busy',know:'the mitten is in the bin',miss:'that anyone is upset'}],
 q:[{s:'“It was on the floor, so I moved it to keep it safe.”',a:1},{s:'“Someone took it on purpose!”',a:0},{s:'“It is in the lost-and-found.”',a:2}]};
var JUDGE={claim:'Our school should have a longer lunch recess.',cards:[
{t:'Last year, a class survey found 24 of 28 students said they ate lunch too fast to finish.',s:2,why:'Numbers from a real survey of the people affected. Strong and relevant.'},
{t:'Studies of schools say kids who get more time to play often focus better afterwards.',s:2,why:'Research about a similar situation. Strong, as long as it names who did the study.'},
{t:'My cousin’s school has two hours for lunch.',s:0,why:'One example from one place. It does not show it would work here.'},
{t:'Everyone wants it, so it must be a great idea.',s:0,why:'“Everyone” is a loose claim with no proof. Wanting something is not evidence.'},
{t:'The lunchroom supervisor said 10 more minutes would still fit in the daily schedule.',s:1,why:'Useful, because it shows a longer recess is possible. It does not prove students would benefit.'},
{t:'Recess is the best part of the day.',s:0,why:'An opinion. It is a feeling, not proof.'}]};
var VIEWS={};
VIEWS.infer=function(m){var si=+qs.get('scene')||0;if(si>=SCENES.length)si=0;var got={},done=false;
 function draw(){var S=SCENES[si];var h='<div class="panel"><div class="row" style="justify-content:space-between"><h2>'+esc(S.t)+': tap the clues</h2><span class="chip" id="cnt">0 of '+S.clues.length+' clues</span></div>';
  h+='<div class="stage" style="background:linear-gradient(transparent 85%,rgba(0,0,0,.28) 85%),linear-gradient('+S.sky[0]+','+S.sky[1]+')"><svg class="scene" viewBox="0 0 800 340" role="group" aria-label="Scene with four clues. Each clue is a button."><defs><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="'+S.sky[0]+'"/><stop offset="1" stop-color="'+S.sky[1]+'"/></linearGradient></defs><rect width="800" height="340" fill="url(#sg)"/><rect y="290" width="800" height="50" fill="#000" opacity=".28"/><rect y="286" width="800" height="5" fill="#fff" opacity=".12"/>';
  S.clues.forEach(function(c,i){h+='<g class="hot" tabindex="0" role="button" aria-label="Clue '+(i+1)+(got[i]?' found: '+esc(c.n):': tap to look')+'" data-i="'+i+'" transform="translate('+c.x+','+(c.y-60)+')"><g transform="scale(1.1)">'+c.d+'</g><rect class="ring" rx="14"/></g>'});
  h+='</svg></div><div class="notes" id="notes" aria-live="polite"></div><div id="ask" style="display:none"><h2>'+esc(S.q)+'</h2><p class="hint">Pick the inference that the most clues support.</p><div class="grid" id="opts"></div></div><div id="fb"></div><div class="row" style="margin-top:8px"><button class="btn" id="next" style="display:none">Next scene →</button></div></div>';
  m.innerHTML=h;
  Array.prototype.forEach.call(m.querySelectorAll('.hot'),function(g){function take(){var i=+g.dataset.i;if(got[i])return;got[i]=1;g.classList.add('got');g.setAttribute('aria-label','Clue '+(i+1)+' found: '+S.clues[i].n);notes();say('Clue found: '+S.clues[i].n)}g.onclick=take;g.onkeydown=function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();take()}}});
  Array.prototype.forEach.call(m.querySelectorAll('.hot'),function(g){var b=g.firstChild.getBBox(),r=g.querySelector('.ring'),k=1.1;r.setAttribute('x',b.x*k-8);r.setAttribute('y',b.y*k-8);r.setAttribute('width',b.width*k+16);r.setAttribute('height',b.height*k+16)});
  notes();}
 function notes(){var S=SCENES[si],n=Object.keys(got).length;$('cnt').textContent=n+' of '+S.clues.length+' clues';$('notes').innerHTML=Object.keys(got).map(function(i){return '<span class="note">'+esc(S.clues[i].n)+'</span>'}).join('');
  if(n>=2&&!done){$('ask').style.display='block';var h='';var order=[0,1,2].map(function(i){return (i+si+1)%3});order.forEach(function(i){h+='<button class="btn" data-o="'+i+'">'+esc(S.opts[i].t)+'</button>'});$('opts').innerHTML=h;
   Array.prototype.forEach.call($('opts').children,function(b){b.onclick=function(){if(done)return;done=true;var o=S.opts[+b.dataset.o];b.classList.add(o.k===2?'good':'wrong');var all=Object.keys(got).length<S.clues.length;
    $('fb').innerHTML='<div class="fb'+(o.k===2?'':o.k===1?' mid':' no')+'"><b>'+(o.k===2?'Strong inference. ':o.k===1?'Possible, but weak. ':'Not supported. ')+'</b>'+esc(o.why)+(all&&o.k===2?' You found it with only '+Object.keys(got).length+' of '+S.clues.length+' clues. More clues make an inference stronger.':'')+'</div>';
    $('next').style.display='';$('next').textContent=si<SCENES.length-1?'Next scene →':'Play again';say(o.k===2?'Strong inference':'Not the best inference')}});}}
  m.onclick=function(e){if(e.target.id==='next'){si=(si+1)%SCENES.length;got={};done=false;draw()}};
 draw();};
VIEWS.proof=function(m){var pi=0,sel={},checked=false;
 function draw(){var P=PASS[pi];sel={};checked=false;var h='<div class="panel"><div class="row" style="justify-content:space-between"><h2>Prove it: '+esc(P.t)+'</h2><span class="chip">'+(pi+1)+' of '+PASS.length+'</span></div><p class="hint">Claim: <b>“'+esc(P.claim)+'”</b><br>Tap the sentences that give <b>proof</b>. Choose exactly three.</p><p style="margin:6px 0">';
  P.txt.forEach(function(s,i){h+='<button class="sent" data-i="'+i+'" aria-pressed="false">'+esc(s)+'</button> '});
  h+='</p><div class="row"><button class="btn pri" id="chk">Check my proof</button><span class="chip" id="pc">0 chosen</span></div><div id="fb"></div></div>';m.innerHTML=h;
  Array.prototype.forEach.call(m.querySelectorAll('.sent'),function(b){b.onclick=function(){if(checked)return;var i=+b.dataset.i;if(sel[i]){delete sel[i]}else sel[i]=1;b.setAttribute('aria-pressed',!!sel[i]);$('pc').textContent=Object.keys(sel).length+' chosen'}});
  $('chk').onclick=function(){if(checked){pi=(pi+1)%PASS.length;draw();return}var n=Object.keys(sel).length;if(n!==3){$('fb').innerHTML='<div class="fb mid">Pick exactly three sentences first. You picked '+n+'.</div>';return}
   checked=true;var good=0;Array.prototype.forEach.call(m.querySelectorAll('.sent'),function(b){var i=+b.dataset.i,isA=P.ans.indexOf(i)>=0;if(sel[i]&&isA){good++;b.classList.add('ans')}if(!sel[i]&&isA)b.classList.add('miss')});
   $('fb').innerHTML='<div class="fb'+(good===3?'':' mid')+'"><b>'+good+' of 3 proof sentences.</b> '+(good===3?'Each one is a clue you can point to. The other sentences are true or interesting, but they do not prove the claim.':'Green outlines are proof you picked. Dashed red outlines are proof you missed. Ask: does this sentence give a reason the claim is true?')+'</div>';
   $('chk').textContent=pi<PASS.length-1?'Next passage →':'Start over';say(good+' of 3')}}
 draw();};
VIEWS.view=function(m){var cur=-1,qi=0,sc=0;
 function draw(){var h='<div class="panel"><h2>'+esc(VIEW.t)+': one event, three points of view</h2><p class="hint">'+esc(VIEW.ev)+'</p><div class="lensrow">';
  VIEW.lens.forEach(function(l,i){h+='<button class="lens" data-i="'+i+'" aria-pressed="'+(cur===i)+'"><div class="face" style="background:'+l.c+'">'+esc(l.n[0])+'</div><b>'+esc(l.n)+'</b><br><br><small style="color:var(--muted);font-size:13px">Tap to hear '+esc(l.n)+'</small></button>'});h+='</div><div id="det" style="margin-top:8px">';
  if(cur>=0){var l=VIEW.lens[cur];h+='<div class="fb" style="border-color:'+l.c+'"><b>'+esc(l.n)+' says:</b> “'+esc(l.says)+'”<br><b>Feels:</b> '+esc(l.feels)+'. <b>Knows:</b> '+esc(l.know)+'. <b>Does not know:</b> '+esc(l.miss)+'.</div>'}else h+='<p class="hint">Tap each person. Notice what each one knows and what each one misses.</p>';
  h+='</div><h2 style="margin-top:10px">Who would say it?</h2><p class="hint" id="qq"></p><div class="row" id="qa"></div><div id="qf"></div></div>';m.innerHTML=h;
  Array.prototype.forEach.call(m.querySelectorAll('.lens'),function(b){b.onclick=function(){cur=+b.dataset.i;draw();say(VIEW.lens[cur].n+' says: '+VIEW.lens[cur].says)}});quiz()}
 function quiz(){if(qi>=VIEW.q.length){$('qq').textContent='';$('qa').innerHTML='';$('qf').innerHTML='<div class="fb"><b>'+sc+' of '+VIEW.q.length+'.</b> Same event, different information and different feelings. A point of view is the position someone sees an event from. It is shaped by what they know.</div>';return}
  var Q=VIEW.q[qi];$('qq').innerHTML='Line '+(qi+1)+': <b>'+esc(Q.s)+'</b>';$('qa').innerHTML=VIEW.lens.map(function(l,i){return '<button class="btn" data-a="'+i+'">'+esc(l.n)+'</button>'}).join('');
  Array.prototype.forEach.call($('qa').children,function(b){b.onclick=function(){var ok=+b.dataset.a===Q.a;if(ok)sc++;$('qf').innerHTML='<div class="fb'+(ok?'':' no')+'">'+(ok?'Yes. ':'Not quite. It was '+esc(VIEW.lens[Q.a].n)+'. ')+'</div>';qi++;setTimeout(quiz,900)}})}
 draw();};
VIEWS.judge=function(m){var r={},ci=0;
 function draw(){var c=JUDGE.cards[ci],tot=0,max=JUDGE.cards.reduce(function(a,x){return a+x.s},0);JUDGE.cards.forEach(function(x,i){if(r[i]!=null)tot+=x.s});
  var h='<div class="panel"><div class="row" style="justify-content:space-between"><h2>How strong is the evidence?</h2><span class="chip">Evidence '+(ci+1)+' of '+JUDGE.cards.length+'</span></div><p class="hint">Claim: <b>“'+esc(JUDGE.claim)+'”</b></p>';
  h+='<div class="panel" style="background:var(--soft)"><div style="font-size:16px">'+esc(c.t)+'</div><div class="scale" role="group" aria-label="Rate this evidence">'+['Weak','Okay','Strong'].map(function(l,k){return '<button class="btn" data-k="'+k+'" aria-pressed="'+(r[ci]===k)+'">'+l+'</button>'}).join('')+'</div></div><div id="w"></div>';
  h+='<div class="row" style="margin-top:8px"><button class="btn" id="pv"'+(ci?'':' disabled')+'>← Back</button><button class="btn pri" id="nx"'+(r[ci]==null?' disabled':'')+'>'+(ci<JUDGE.cards.length-1?'Next evidence →':'Start over')+'</button><span class="chip">Score '+tot+' of '+max+'</span><div class="meter" style="flex:1;min-width:80px"><i style="width:'+Math.round(tot/max*100)+'%"></i></div></div></div>';m.innerHTML=h;
  if(r[ci]!=null)show();
  Array.prototype.forEach.call(m.querySelectorAll('.scale .btn'),function(b){b.onclick=function(){r[ci]=+b.dataset.k;draw();say('Rated')}});
  $('pv').onclick=function(){ci--;draw()};$('nx').onclick=function(){if(ci<JUDGE.cards.length-1){ci++}else{r={};ci=0}draw()}}
 function show(){var c=JUDGE.cards[ci],k=r[ci];$('w').innerHTML='<div class="fb'+(k===c.s?'':' mid')+'" style="margin-top:6px">'+(k===c.s?'<b>Good call.</b> ':'<b>A second look:</b> this one is '+['weak','okay','strong'][c.s]+'. ')+esc(c.why)+'</div>'+(ci===JUDGE.cards.length-1?'<div class="fb" style="margin-top:6px"><b>Verdict:</b> two pieces are strong, one is okay, and three are opinions or single examples. A strong argument leans on facts, numbers and reasons that fit this exact claim.</div>':'')}
 draw();};
'''
write('inference-lab', 'The inference lab', 'The inference lab', 'Gather clues. Prove it. See every side. Judge the evidence.',
      [['infer','Infer'],['proof','Prove it'],['view','Points of view'],['judge','Judge evidence']], CSS, JS, a='#4f46e5', a2='#1e1b4b', da='#a5b4fc', da2='#3730a3')

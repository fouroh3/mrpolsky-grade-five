from ibase import write
CSS = r'''
.cols2{display:grid;grid-template-columns:1.4fr 1fr;gap:10px}
.vis{border-radius:12px;overflow:hidden;border:1px solid var(--line);background:#111}
.vis svg{display:block;width:100%;height:44vh;margin:0 auto}
input[type=range]{width:100%;accent-color:var(--a)}
.sl{display:grid;grid-template-columns:92px 1fr 40px;gap:8px;align-items:center;margin:3px 0;font-size:13.5px}
.sw{display:flex;gap:4px;margin-top:6px}.sw i{flex:1;height:26px;border-radius:6px;border:1px solid rgba(0,0,0,.2)}
canvas{width:100%;height:auto;max-height:42vh;border-radius:12px;background:#fffdf7;border:1px solid var(--line);touch-action:none;display:block}
html.dark canvas{background:#1d2335}
.seq{display:grid;gap:5px}.srow{display:grid;grid-template-columns:62px repeat(var(--n),1fr);gap:4px;align-items:center}
.srow span{font-size:12.5px;font-weight:700}
.cell{min-height:40px;border-radius:8px;border:1.5px solid var(--line);background:var(--paper)}
.cell[aria-pressed=true]{background:var(--c);border-color:var(--c)}
.cell.now{outline:3px solid #facc15;outline-offset:1px}
.cell.q{background-image:linear-gradient(rgba(0,0,0,.06),rgba(0,0,0,.06))}
.cnt{display:grid;grid-template-columns:62px repeat(var(--n),1fr);gap:4px;font-size:12px;text-align:center;color:var(--muted)}
.cnt b{color:var(--ink)}
.stage{background:linear-gradient(transparent 84%,rgba(0,0,0,.35) 84%),linear-gradient(#3b2d57,#1f1634);border-radius:12px;padding:6px}
.fig{cursor:pointer}.fig:focus-visible .hl,.fig:hover .hl{stroke:#fde047;stroke-width:3}.hl{fill:rgba(255,255,255,.001);stroke:transparent}
@media(max-width:700px){.cols2{grid-template-columns:1fr}.bar p{display:none}.vis svg{height:26vh}canvas{max-height:30vh}.sl{grid-template-columns:76px 1fr 34px}}
'''
JS = r'''
var MOODS={calm:{n:'Calm',p:['#cfe8f2','#f6e9c9','#9fc6c7','#6aa6a5','#3f8d99'],t:'Cool blues and greens with soft light feel quiet and still.'},
 joyful:{n:'Joyful',p:['#8fd3ff','#ffd54a','#ffb74a','#7bd35e','#43b7e8'],t:'Warm yellows beside bright blues and greens feel cheerful and full of energy.'},
 angry:{n:'Angry',p:['#4a1114','#ff5a1f','#8a1c1c','#3b0d0d','#a31d1d'],t:'Hot reds and oranges against dark values feel tense and loud.'},
 spooky:{n:'Spooky',p:['#1c1633','#d9d9ee','#33295a','#1c1738','#2a3a5a'],t:'Dark purples with one pale, cold light feel mysterious.'},
 lonely:{n:'Lonely',p:['#bdc7d3','#e8ebef','#8c97a8','#6b7686','#7d8da3'],t:'Grey-blue colours with little contrast feel empty and quiet.'}};
var LINES={smooth:{n:'Smooth curve',f:'calm, flowing, gentle'},jagged:{n:'Jagged',f:'sharp, tense, excited'},wavy:{n:'Wavy',f:'playful, like water or wind'},dotted:{n:'Dotted',f:'light, quick, quiet'},thick:{n:'Thick and heavy',f:'strong, serious, bold'}};
var FIG_EM={happy:{n:'Happy',m:'M-6 -26q6 6 12 0'},scared:{n:'Scared',m:'M-5 -24a5 5 0 1 0 10 0a5 5 0 1 0 -10 0'},angry:{n:'Angry',m:'M-6 -22q6 -5 12 0'},proud:{n:'Proud',m:'M-5 -25q5 5 10 0'}};
var LV={high:{n:'High',y:0},mid:{n:'Medium',y:22},low:{n:'Low',y:48}};
var SCEN=['The storm arrives at the farm.','The team hears the winning score.','A surprise visitor knocks at the door.'];
var VIEWS={};
VIEWS.mood=function(m){var mood='calm',hue=0,sat=100,bri=100;
 function draw(){var M=MOODS[mood],p=M.p;var h='<div class="cols2"><div class="vis"><svg viewBox="0 0 400 240" preserveAspectRatio="xMidYMid slice" id="ls" role="img" aria-label="A drawn landscape that changes colour with the mood" style="filter:hue-rotate('+hue+'deg) saturate('+sat+'%) brightness('+bri+'%)"><rect width="400" height="240" fill="'+p[0]+'"/><circle cx="300" cy="64" r="34" fill="'+p[1]+'"/><path d="M0 150q60 -70 130 -20t120 -10q80 -60 150 10v110H0z" fill="'+p[2]+'"/><path d="M0 190q90 -50 180 -6t220 -12v68H0z" fill="'+p[3]+'"/><path d="M0 214q100 -22 200 0t200 -4v30H0z" fill="'+p[4]+'"/><path d="M60 200l10 -34l10 34zM96 204l8 -26l8 26z" fill="'+p[3]+'" stroke="rgba(0,0,0,.25)" stroke-width="2"/></svg></div><div class="panel"><h2>Colour and mood</h2><p class="hint">Pick a mood. Then change the hue, colourfulness and brightness.</p><div class="row" role="group" aria-label="Mood">';
  Object.keys(MOODS).forEach(function(k){h+='<button class="btn" data-k="'+k+'" aria-pressed="'+(k===mood)+'" style="min-height:40px;padding:4px 10px">'+MOODS[k].n+'</button>'});
  h+='</div><div class="sl"><label for="hu">Hue shift</label><input type="range" id="hu" min="-180" max="180" value="'+hue+'"><span>'+hue+'°</span></div><div class="sl"><label for="sa">Colourful</label><input type="range" id="sa" min="0" max="220" value="'+sat+'"><span>'+sat+'%</span></div><div class="sl"><label for="br">Bright</label><input type="range" id="br" min="40" max="160" value="'+bri+'"><span>'+bri+'%</span></div><div class="sw" aria-hidden="true">'+p.map(function(c){return '<i style="background:'+c+'"></i>'}).join('')+'</div><div class="fb" style="margin-top:8px"><b>'+M.n+':</b> '+M.t+'</div></div></div>';m.innerHTML=h;
  Array.prototype.forEach.call(m.querySelectorAll('[data-k]'),function(b){b.onclick=function(){mood=b.dataset.k;hue=0;sat=100;bri=100;draw();say(MOODS[mood].n+' mood. '+MOODS[mood].t)}});
  [['hu',function(v){hue=v}],['sa',function(v){sat=v}],['br',function(v){bri=v}]].forEach(function(x){$(x[0]).oninput=function(){x[1](+this.value);$('ls').style.filter='hue-rotate('+hue+'deg) saturate('+sat+'%) brightness('+bri+'%)';this.parentNode.lastChild.textContent=this.value+(x[0]==='hu'?'°':'%')}})}
 draw();};
VIEWS.line=function(m){var kind='smooth',cv,cx;
 m.innerHTML='<div class="panel"><h2>Lines say things</h2><p class="hint">Choose a kind of line and draw. Pointer, finger or the “Draw a sample” button.</p><div class="row" role="group" aria-label="Line type" id="lt"></div><canvas id="cv" width="800" height="360" aria-label="Drawing area"></canvas><div class="row" style="margin-top:6px"><button class="btn" id="smp">Draw a sample</button><button class="btn" id="clr">Clear</button><span class="fb" id="ft" style="flex:1;margin:0"></span></div></div>';
 var lt=$('lt');function tabs(){lt.innerHTML=Object.keys(LINES).map(function(k){return '<button class="btn" data-k="'+k+'" aria-pressed="'+(k===kind)+'" style="min-height:40px;padding:4px 10px">'+LINES[k].n+'</button>'}).join('');Array.prototype.forEach.call(lt.children,function(b){b.onclick=function(){kind=b.dataset.k;tabs();ft()}});}
 function ft(){$('ft').innerHTML='<b>'+LINES[kind].n+'</b> lines feel '+LINES[kind].f+'.'}
 tabs();ft();cv=$('cv');cx=cv.getContext('2d');var col=function(){return document.documentElement.classList.contains('dark')?'#e0e7ff':'#1e1b4b'};
 function stroke(pts){if(pts.length<2)return;cx.strokeStyle=col();cx.fillStyle=col();cx.lineCap='round';cx.lineJoin='round';
  if(kind==='dotted'){pts.forEach(function(p,i){if(i%3===0){cx.beginPath();cx.arc(p[0],p[1],4,0,7);cx.fill()}});return}
  cx.lineWidth=kind==='thick'?16:kind==='jagged'?3:4;cx.beginPath();
  var q=pts;if(kind==='jagged')q=pts.filter(function(_,i){return i%4===0}).map(function(p,i){return [p[0]+(i%2?9:-9),p[1]+(i%2?-9:9)]});
  if(kind==='wavy')q=pts.map(function(p,i){return [p[0],p[1]+Math.sin(i/2.2)*9]});
  q.forEach(function(p,i){i?cx.lineTo(p[0],p[1]):cx.moveTo(p[0],p[1])});cx.stroke()}
 var pts=[],down=false;function pos(e){var r=cv.getBoundingClientRect();return [(e.clientX-r.left)*cv.width/r.width,(e.clientY-r.top)*cv.height/r.height]}
 cv.onpointerdown=function(e){down=true;cv.setPointerCapture(e.pointerId);pts=[pos(e)]};cv.onpointermove=function(e){if(!down)return;var p=pos(e);pts.push(p);if(pts.length>1&&(kind==='smooth'||kind==='thick')){cx.strokeStyle=col();cx.lineWidth=kind==='thick'?16:4;cx.lineCap='round';cx.beginPath();var a=pts[pts.length-2];cx.moveTo(a[0],a[1]);cx.lineTo(p[0],p[1]);cx.stroke()}};
 cv.onpointerup=function(){if(!down)return;down=false;if(kind!=='smooth'&&kind!=='thick'){stroke(pts)}pts=[]};
 $('clr').onclick=function(){cx.clearRect(0,0,800,360)};$('smp').onclick=function(){var s=[];for(var i=0;i<=60;i++)s.push([60+i*11,70+Math.random()*220*.5+Math.sin(i/6)*40+ (Math.random()*120)]);var y0=40+Math.random()*200;s=[];for(var i=0;i<=60;i++)s.push([60+i*11,y0+Math.sin(i/5)*50]);if(kind==='smooth'||kind==='thick'){cx.strokeStyle=col();cx.lineWidth=kind==='thick'?16:4;cx.lineCap='round';cx.beginPath();s.forEach(function(p,i){i?cx.lineTo(p[0],p[1]):cx.moveTo(p[0],p[1])});cx.stroke()}else stroke(s);say(LINES[kind].n+' line drawn')};};
VIEWS.beat=function(m){var AC=null,steps=8,playing=false,t=null,cur=-1,bpm=100,meter=4;var ROWS=[['Drum','#dc2626',90],['Clap','#d97706',0],['Shaker','#0f766e',0],['Bell','#7c3aed',660]];var grid=ROWS.map(function(){return []});
 function pre(name){var a=[[1,0,0,0,1,0,0,0],[0,0,1,0,0,0,1,0],[1,1,1,1,1,1,1,1],[0,0,0,0,0,0,0,0]];if(name==='march'){grid[0]=[1,0,1,0,1,0,1,0];grid[1]=[0,0,0,0,0,0,0,0];grid[2]=[1,1,1,1,1,1,1,1];grid[3]=[0,0,0,0,0,0,0,0]}else if(name==='rock'){grid[0]=[1,0,0,0,1,0,0,0];grid[1]=[0,0,1,0,0,0,1,0];grid[2]=[1,1,1,1,1,1,1,1];grid[3]=[0,0,0,0,0,0,0,1]}else if(name==='clear'){grid=ROWS.map(function(){return []})}draw()}
 function tone(r,when){if(!AC)return;var o=AC.currentTime;var g=AC.createGain();g.connect(AC.destination);if(r===0){var s=AC.createOscillator();s.frequency.setValueAtTime(150,o);s.frequency.exponentialRampToValueAtTime(45,o+.15);g.gain.setValueAtTime(.8,o);g.gain.exponentialRampToValueAtTime(.001,o+.2);s.connect(g);s.start(o);s.stop(o+.22)}
  else if(r===3){var b=AC.createOscillator();b.type='sine';b.frequency.value=880;g.gain.setValueAtTime(.3,o);g.gain.exponentialRampToValueAtTime(.001,o+.4);b.connect(g);b.start(o);b.stop(o+.42)}
  else{var len=AC.sampleRate*.08,buf=AC.createBuffer(1,len,AC.sampleRate),d=buf.getChannelData(0);for(var i=0;i<len;i++)d[i]=Math.random()*2-1;var n=AC.createBufferSource();n.buffer=buf;var f=AC.createBiquadFilter();f.type='highpass';f.frequency.value=r===1?1200:5000;g.gain.setValueAtTime(r===1?.6:.25,o);g.gain.exponentialRampToValueAtTime(.001,o+(r===1?.12:.07));n.connect(f);f.connect(g);n.start(o)}}
 function tick(){cur=(cur+1)%steps;ROWS.forEach(function(_,r){if(grid[r][cur])tone(r)});paint()}
 function paint(){Array.prototype.forEach.call(m.querySelectorAll('.cell'),function(c){c.classList.toggle('now',+c.dataset.s===cur)})}
 function play(){if(playing){clearInterval(t);playing=false;cur=-1;draw();return}try{AC=AC||new (window.AudioContext||window.webkitAudioContext)()}catch(e){}if(AC&&AC.resume)AC.resume();playing=true;cur=-1;tick();t=setInterval(tick,60000/bpm/2);draw()}
 function draw(){steps=meter*2;var h='<div class="panel"><div class="row" style="justify-content:space-between"><h2>Rhythm lab</h2><div class="row"><button class="btn pri" id="pl" aria-pressed="'+playing+'" style="min-width:96px">'+(playing?'■ Stop':'▶ Play')+'</button></div></div><p class="hint">Tap squares to build a pattern. A steady beat is the pulse you can tap your foot to. A rhythm is the pattern of long and short sounds on top.</p><div class="seq" style="--n:'+steps+'">';
  ROWS.forEach(function(R,r){h+='<div class="srow" style="--c:'+R[1]+'"><span>'+R[0]+'</span>';for(var s=0;s<steps;s++)h+='<button class="cell'+(s%2===0?' q':'')+(s===cur?' now':'')+'" data-r="'+r+'" data-s="'+s+'" aria-pressed="'+!!grid[r][s]+'" aria-label="'+R[0]+', step '+(s+1)+'"></button>';h+='</div>'});
  h+='<div class="cnt"><span></span>';for(var s=0;s<steps;s++)h+=s%2===0?'<b>'+(s/2+1)+'</b>':'<span>&amp;</span>';
  h+='</div></div><div class="row" style="margin-top:8px"><label class="hint" style="margin:0">Tempo <b id="bv">'+bpm+'</b> beats per minute <input type="range" id="bp" min="60" max="160" value="'+bpm+'" style="width:140px;vertical-align:middle"></label><button class="btn" data-m="4" aria-pressed="'+(meter===4)+'" style="min-height:40px">4 beats</button><button class="btn" data-m="3" aria-pressed="'+(meter===3)+'" style="min-height:40px">3 beats</button><button class="btn" data-p="march" style="min-height:40px">March</button><button class="btn" data-p="rock" style="min-height:40px">Rock</button><button class="btn" data-p="clear" style="min-height:40px">Clear</button></div></div>';m.innerHTML=h;
  $('pl').onclick=play;$('bp').oninput=function(){bpm=+this.value;$('bv').textContent=bpm;if(playing){clearInterval(t);t=setInterval(tick,60000/bpm/2)}};
  Array.prototype.forEach.call(m.querySelectorAll('.cell'),function(c){c.onclick=function(){var r=+c.dataset.r,s=+c.dataset.s;grid[r][s]=grid[r][s]?0:1;c.setAttribute('aria-pressed',!!grid[r][s]);if(!playing){try{AC=AC||new (window.AudioContext||window.webkitAudioContext)();if(grid[r][s])tone(r)}catch(e){}}}});
  Array.prototype.forEach.call(m.querySelectorAll('[data-m]'),function(b){b.onclick=function(){meter=+b.dataset.m;grid=ROWS.map(function(){return []});if(playing)play();else draw()}});Array.prototype.forEach.call(m.querySelectorAll('[data-p]'),function(b){b.onclick=function(){if(meter!==4){meter=4}pre(b.dataset.p)}})}
 VIEWS._stop=function(){clearInterval(t);playing=false};draw();};
VIEWS.freeze=function(m){var sc=0,F=[{l:'high',e:'happy'},{l:'mid',e:'scared'},{l:'low',e:'angry'}];F[0].e='proud';
 function fig(f,i){var x=70+i*130,y=20+LV[f.l].y;var arms=f.e==='proud'||f.e==='happy'?'M0 -4L-20 -22M0 -4L20 -22':f.e==='scared'?'M0 -6L-8 -28M0 -6L8 -28':'M0 -6L-16 6M0 -6L16 6';
  var body=f.l==='low'?'M0 0v16M0 16l-16 12M0 16l16 12':f.l==='mid'?'M0 0v24l-12 22M0 24l12 22':'M0 0v32l-12 34M0 32l12 34';
  return '<g class="fig" tabindex="0" role="button" aria-label="Figure '+(i+1)+': '+LV[f.l].n+' level, '+FIG_EM[f.e].n+'. Press Enter to change." data-i="'+i+'" transform="translate('+x+','+(y+60)+')"><rect class="hl" x="-34" y="-62" width="68" height="150" rx="14"/><circle cx="0" cy="-32" r="16" fill="#f3c9a3" stroke="#222" stroke-width="2"/><path d="'+FIG_EM[f.e].m.replace(/-26/g,'-28').replace(/-24/g,'-28').replace(/-22/g,'-26').replace(/-25/g,'-28')+'" fill="none" stroke="#222" stroke-width="2.5" stroke-linecap="round"/><circle cx="-5" cy="-37" r="2" fill="#222"/><circle cx="5" cy="-37" r="2" fill="#222"/><path d="'+body+'" stroke="#fde68a" stroke-width="7" stroke-linecap="round" fill="none"/><path d="'+arms+'" stroke="#fde68a" stroke-width="6" stroke-linecap="round" fill="none"/></g>'}
 function draw(){var h='<div class="panel"><div class="row" style="justify-content:space-between"><h2>Freeze frame planner</h2><button class="btn" id="sn" style="min-height:40px">New scene</button></div><p class="hint">Scene: <b>“'+SCEN[sc]+'”</b> A tableau is a frozen picture made by actors. Tap a figure to change its <b>level</b>. Tap it again to change its <b>feeling</b>. Use different levels so the picture is interesting.</p><div class="stage"><svg viewBox="0 0 400 190" role="group" aria-label="Stage with three figures" style="display:block;width:100%;max-height:34vh">'+F.map(fig).join('')+'</svg></div><div class="row" id="rep" style="margin-top:6px"></div><div id="fb"></div></div>';m.innerHTML=h;
  Array.prototype.forEach.call(m.querySelectorAll('.fig'),function(g){function ch(){var f=F[+g.dataset.i];var ks=Object.keys(LV),es=Object.keys(FIG_EM);if(f.__t){f.l=ks[(ks.indexOf(f.l)+1)%3]}else f.e=es[(es.indexOf(f.e)+1)%4];f.__t=!f.__t;draw();say('Figure '+(+g.dataset.i+1)+' '+LV[f.l].n+' level, '+FIG_EM[f.e].n);m.querySelector('[data-i="'+g.dataset.i+'"]').focus()}g.onclick=ch;g.onkeydown=function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();ch()}}});
  $('sn').onclick=function(){sc=(sc+1)%SCEN.length;draw()};
  var lv={},em={};F.forEach(function(f){lv[f.l]=1;em[f.e]=1});var nl=Object.keys(lv).length,ne=Object.keys(em).length;
  $('rep').innerHTML='<span class="chip">Levels used: '+nl+' of 3</span><span class="chip">Different feelings: '+ne+' of 3</span>';
  $('fb').innerHTML='<div class="fb'+(nl===3&&ne>=2?'':' mid')+'">'+(nl===3&&ne>=2?'<b>Strong tableau.</b> High, medium and low levels guide the audience’s eye, and different feelings tell a story. Hold still for five seconds!':nl<3?'Try using all three levels: high, medium and low. Variety helps the audience see the story.':'Show at least two different feelings so the picture tells more than one idea.')+'</div>'}
 draw();};
'''
write('art-studio', 'The art and drama studio', 'The art and drama studio', 'Paint a mood, draw with feeling, build a beat and strike a pose.',
      [['mood','Colour'],['line','Line'],['beat','Rhythm'],['freeze','Freeze frame']], CSS, JS, a='#db2777', a2='#581c87', da='#f9a8d4', da2='#86198f')

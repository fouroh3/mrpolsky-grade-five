from ibase import write
CSS = r'''
.foods{display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:6px}
.food{display:flex;align-items:center;gap:6px;padding:4px 8px;min-height:44px;font-size:13.5px;line-height:1.15;text-align:left}
.food i{font-style:normal;font-size:22px}
.plate{display:block;margin:0 auto;max-width:100%}
.gbar{display:grid;grid-template-columns:92px 1fr 44px;gap:6px;align-items:center;font-size:13px;margin:3px 0}
.gbar .meter{height:12px;position:relative}.gbar .meter b{position:absolute;top:-3px;bottom:-3px;width:3px;background:var(--ink);opacity:.55}
.cols2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.bucket{min-height:72px;border:2px dashed var(--line);border-radius:12px;padding:8px}
.bucket h3{margin:0 0 4px;font:800 14px Manrope,sans-serif}
.card{padding:8px 10px;border-radius:10px;border:1.5px solid var(--line);background:var(--paper);text-align:left;font-size:14px}
.card:focus-visible{outline:3px solid var(--a)}
.flip{min-height:96px;text-align:left;padding:10px 12px;border-radius:14px;border:2px solid var(--line);background:var(--paper);position:relative}
.flip[aria-pressed=true]{background:color-mix(in srgb,var(--a) 12%,var(--paper));border-color:var(--a)}
.flip b{display:block;margin-bottom:2px}
.sl{display:grid;grid-template-columns:130px 1fr 70px;gap:8px;align-items:center;margin:4px 0}
input[type=range]{width:100%;accent-color:var(--a)}
.legend{display:flex;gap:10px;flex-wrap:wrap;font-size:13px}.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:4px;vertical-align:-1px}
@media(max-width:640px){.cols2{grid-template-columns:1fr}.sl{grid-template-columns:1fr 60px}.sl label{grid-column:1/-1}.bar p{display:none}.gbar{grid-template-columns:76px 1fr 38px}}
'''
JS = r'''
var G={v:{n:'Vegetables and fruits',c:'#16a34a',t:50},g:{n:'Whole grains',c:'#d97706',t:25},p:{n:'Protein foods',c:'#dc2626',t:25},o:{n:'Treats',c:'#8b5cf6',t:0}};
var FOODS=[['🥦','Broccoli','v'],['🍎','Apple','v'],['🥕','Carrots','v'],['🍓','Berries','v'],['🍞','Whole-wheat bread','g'],['🥣','Oatmeal','g'],['🍚','Brown rice','g'],['🍝','Whole-grain pasta','g'],['🥚','Eggs','p'],['🫘','Lentils','p'],['🐟','Fish','p'],['🍗','Chicken','p'],['🍟','Fries','o'],['🍬','Candy','o'],['🥤','Soda','o'],['🍩','Donut','o']];
var WHY=[['I like how my body feels after I run.',1],['My friend invited me to join the team.',0],['I want to beat my own record.',1],['My teacher gives a sticker for every lap.',0],['I enjoy being outside.',1],['My parents said I would get dessert if I play.',0],['Practising makes me proud of getting better.',1],['The class is having a contest.',0]];
var LISTEN=[{s:'Your friend says: “Nobody asked me to join their group at recess today.”',o:[{t:'“That’s no big deal. Just play with someone else.”',k:0,w:'This brushes the feeling aside. It does not show you heard them.'},{t:'“That sounds really hard. Do you want to tell me more?”',k:2,w:'You named the feeling and invited them to talk. That is active listening.'},{t:'“Happened to me once too. Let me tell you the whole story…”',k:1,w:'Sharing can help, but now the talk is about you. Listen first.'}]},
 {s:'Your classmate says: “I think we should do the poster about wolves.” You wanted frogs.',o:[{t:'“Wolves? That’s a dumb idea.”',k:0,w:'This shuts them down. Respect means hearing the idea before judging it.'},{t:'“So you like wolves because…? Tell me why. Then I will share my idea.”',k:2,w:'You asked and listened first. Now you can find a plan that works for both.'},{t:'“Fine, whatever.”',k:1,w:'You avoided a fight but also kept your idea silent. Try sharing it kindly.'}]}];
var RESP=[{s:'A classmate does not want a hug at the end of the party.',o:[{t:'Respect it and offer a wave or a high five.',k:2,w:'A “no” from someone about their own body is always respected. You can offer another friendly choice.'},{t:'Hug them anyway. It is friendly.',k:0,w:'Friendly is good, but it never beats someone saying no.'}]},
 {s:'A friend says, “Stop, that tickles too much!” while you are playing.',o:[{t:'Stop right away and check they are okay.',k:2,w:'When someone says stop, you stop. Playing is only fun when everyone is enjoying it.'},{t:'Keep going. They are laughing.',k:0,w:'Laughing does not always mean yes. Stop when you are asked.'}]},
 {s:'You want to post a photo of a friend online.',o:[{t:'Ask them first, and delete it if they say no.',k:2,w:'It is their face and their say. Asking shows respect.'},{t:'Post it. It is a nice photo.',k:0,w:'Their permission matters even for a nice photo.'}]},
 {s:'You say “no thanks” to a game and a friend keeps asking.',o:[{t:'Say “No” again, calmly, and walk away or find a trusted adult if they will not stop.',k:2,w:'You are allowed to say no and be taken seriously. Tell a trusted adult if it keeps happening.'},{t:'Say yes so they stop asking.',k:0,w:'You should not have to give in. Your “no” counts.'}]}];
var GROW=[['Washing up','Your body makes more sweat and oil as you grow. Wash your body and face every day, wash your hair often and use deodorant if you want.'],['Sleep','Growing bodies need sleep. Kids aged 5 to 13 need about 9 to 11 hours a night.'],['Fuel','Eat a variety of foods and drink water. Your body is building bones and muscles.'],['Feelings','Mood can go up and down. Move, talk, draw or rest. Tell a trusted adult if big feelings stay.'],['Everyone is different','Bodies change at different times. Being earlier or later than a friend is normal. Be kind. Never tease.'],['Trusted adults','Pick a parent, caregiver, teacher or school nurse you can ask. Every question is a good question.']];
var VIEWS={};
VIEWS.plate=function(m){var pl=[];
 function sum(){var c={v:0,g:0,p:0,o:0};pl.forEach(function(i){c[FOODS[i][2]]++});return c}
 function draw(){var c=sum(),n=pl.length||1;var h='<div class="cols2"><div class="panel"><h2>Build your plate</h2><p class="hint">Tap foods to add them (up to 8). Tap again to remove. Canada’s Food Guide suggests half vegetables and fruits, a quarter whole grains and a quarter protein.</p><div class="foods">';
  FOODS.forEach(function(f,i){var on=pl.indexOf(i)>=0;h+='<button class="btn food" data-i="'+i+'" aria-pressed="'+on+'"><i aria-hidden="true">'+f[0]+'</i>'+f[1]+'</button>'});
  h+='</div></div><div class="panel"><h2>Your plate</h2>'+svg(c)+'<div id="bars"></div><div id="msg"></div></div></div>';m.innerHTML=h;
  Array.prototype.forEach.call(m.querySelectorAll('.food'),function(b){b.onclick=function(){var i=+b.dataset.i,k=pl.indexOf(i);if(k>=0)pl.splice(k,1);else if(pl.length<8)pl.push(i);draw();say(pl.length+' foods on the plate')}});
  var bars='';['v','g','p','o'].forEach(function(k){var pct=Math.round(c[k]/n*100);bars+='<div class="gbar"><span>'+G[k].n+'</span><div class="meter"><i style="width:'+(pl.length?pct:0)+'%;background:'+G[k].c+'"></i>'+(G[k].t?'<b style="left:'+G[k].t+'%" title="goal"></b>':'')+'</div><span>'+(pl.length?pct:0)+'%</span></div>'});$('bars').innerHTML=bars;
  var msg='Add foods to see your balance.';if(pl.length>=4){var pv=c.v/n,pg=c.g/n,pp=c.p/n,po=c.o/n;msg=po>.25?'Treats are fine sometimes, but they are not fuel for your body. Swap one for a vegetable or fruit.':pv>=.4&&pg>=.15&&pp>=.15?'Great balance. This plate looks like the Food Guide. Water goes great with it.':pv<.4?'Try adding more vegetables or fruits. They should fill about half the plate.':pg<.15?'Add a whole grain, like oatmeal or brown rice.':'Add a protein food, like eggs, lentils or fish.'}
  $('msg').innerHTML='<div class="fb'+(pl.length>=4&&/Great/.test(msg)?'':' mid')+'">'+msg+'</div>'}
 function svg(c){var tot=pl.length,cx=90,cy=90,r=78,a0=-Math.PI/2,s='<svg class="plate" viewBox="0 0 180 180" width="170" height="170" role="img" aria-label="Plate showing your foods by group"><circle cx="90" cy="90" r="86" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="3"/>';
  if(!tot)s+='<circle cx="90" cy="90" r="72" fill="none" stroke="#94a3b8" stroke-dasharray="5 5"/><path d="M90 18v144M18 90h72" stroke="#94a3b8" stroke-dasharray="5 5"/>';
  else ['v','g','p','o'].forEach(function(k){var f=c[k]/tot;if(!f)return;var a1=a0+f*2*Math.PI;if(f>=.999)s+='<circle cx="90" cy="90" r="'+r+'" fill="'+G[k].c+'"/>';else s+='<path d="M90 90L'+(cx+r*Math.cos(a0)).toFixed(1)+' '+(cy+r*Math.sin(a0)).toFixed(1)+'A'+r+' '+r+' 0 '+(f>.5?1:0)+' 1 '+(cx+r*Math.cos(a1)).toFixed(1)+' '+(cy+r*Math.sin(a1)).toFixed(1)+'Z" fill="'+G[k].c+'" stroke="#fff" stroke-width="2"/>';a0=a1});
  return s+'</svg>'}
 draw();};
VIEWS.why=function(m){var cards=WHY.map(function(w,i){return {t:w[0],a:w[1],i:i,b:null}}),sel=null;
 function draw(){var left=cards.filter(function(c){return c.b===null});var h='<div class="panel"><h2>Where does your motivation come from?</h2><p class="hint"><b>Internal</b> motivation comes from inside you, like joy or pride. <b>External</b> motivation comes from outside, like rewards, contests or other people. Tap a card, then tap a bucket.</p><div class="row" id="pool" style="min-height:48px">';
  left.forEach(function(c){h+='<button class="card" data-i="'+c.i+'" aria-pressed="'+(sel===c.i)+'" style="'+(sel===c.i?'border-color:var(--a);background:var(--soft)':'')+'">'+esc(c.t)+'</button>'});h+='</div><div class="cols2" style="margin-top:8px"><div class="bucket" data-b="1" tabindex="0" role="button" aria-label="Put the selected card in From inside me"><h3>⭐ From inside me</h3>';
  cards.filter(function(c){return c.b===1}).forEach(function(c){h+='<div class="'+(c.a===1?'chip':'chip')+'" style="margin:2px;'+(c.a===1?'background:color-mix(in srgb,var(--ok) 20%,var(--paper))':'background:color-mix(in srgb,var(--bad) 18%,var(--paper))')+'">'+esc(c.t)+(c.a===1?'':' ✗')+'</div>'});
  h+='</div><div class="bucket" data-b="0" tabindex="0" role="button" aria-label="Put the selected card in From outside me"><h3>🎁 From outside me</h3>';cards.filter(function(c){return c.b===0}).forEach(function(c){h+='<div class="chip" style="margin:2px;'+(c.a===0?'background:color-mix(in srgb,var(--ok) 20%,var(--paper))':'background:color-mix(in srgb,var(--bad) 18%,var(--paper))')+'">'+esc(c.t)+(c.a===0?'':' ✗')+'</div>'});h+='</div></div><div id="fb"></div></div>';m.innerHTML=h;
  Array.prototype.forEach.call(m.querySelectorAll('.card'),function(b){b.onclick=function(){sel=+b.dataset.i;draw()}});
  Array.prototype.forEach.call(m.querySelectorAll('.bucket'),function(b){function put(){if(sel===null)return;var c=cards[sel];c.b=+b.dataset.b;sel=null;draw();say(c.b===c.a?'Correct':'Try again')}b.onclick=put;b.onkeydown=function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();put()}}});
  if(!left.length){var ok=cards.filter(function(c){return c.a===c.b}).length;$('fb').innerHTML='<div class="fb'+(ok===cards.length?'':' mid')+'"><b>'+ok+' of '+cards.length+'.</b> Both kinds of motivation work. Rewards can get you started, but activities you enjoy for their own sake are the ones you keep doing. Cards with ✗ are in the other bucket.</div>'}}
 draw();};
function convo(list,title,hint){return function(m){var i=0,sc=0,done=false;
 function draw(){if(i>=list.length){m.innerHTML='<div class="panel"><h2>'+title+'</h2><div class="fb"><b>'+sc+' of '+list.length+' best choices.</b> Listening and respect take practice. The strongest responses show you heard the person, ask before assuming and honour a “no”.</div><button class="btn pri" id="ag" style="margin-top:8px">Try again</button></div>';$('ag').onclick=function(){i=0;sc=0;draw()};return}
  var S=list[i];done=false;var h='<div class="panel"><div class="row" style="justify-content:space-between"><h2>'+title+'</h2><span class="chip">'+(i+1)+' of '+list.length+'</span></div><p class="hint">'+hint+'</p><div class="panel" style="background:var(--soft);margin:6px 0"><b>'+esc(S.s)+'</b></div><div class="grid">';
  S.o.forEach(function(o,k){h+='<button class="btn" data-k="'+k+'">'+esc(o.t)+'</button>'});h+='</div><div id="fb"></div></div>';m.innerHTML=h;
  Array.prototype.forEach.call(m.querySelectorAll('.grid .btn'),function(b){b.onclick=function(){if(done)return;done=true;var o=S.o[+b.dataset.k];if(o.k===2)sc++;b.classList.add(o.k===2?'good':'wrong');$('fb').innerHTML='<div class="fb'+(o.k===2?'':o.k===1?' mid':' no')+'">'+esc(o.w)+'</div><button class="btn pri" id="nx" style="margin-top:6px">Next →</button>';$('nx').onclick=function(){i++;draw()}}})}
 draw()}}
VIEWS.listen=convo(LISTEN,'Listen like you mean it','Pick the reply that shows you heard the other person.');
VIEWS.respect=convo(RESP,'Respect and consent','Consent means a person agrees freely. Pick the respectful choice.');
VIEWS.habits=function(m){var v={sl:10,ac:60,sc:2};
 function draw(){var school=7;var oth=24-v.sl-v.ac/60-v.sc-school;var h='<div class="cols2"><div class="panel"><h2>Your 24 hours</h2><p class="hint">Move the sliders. Canada’s 24-hour movement guidelines for ages 5 to 13 suggest 9 to 11 hours of sleep, at least 60 minutes of hard-breathing activity, and no more than 2 hours of recreational screen time.</p>';
  h+=sl('sl','Sleep','hours',7,13,.5,v.sl,'h')+sl('ac','Active play','minutes',0,180,5,v.ac,'min')+sl('sc','Screen time for fun','hours',0,6,.5,v.sc,'h')+'<p class="hint">School and chores are set to about 7 hours.</p></div><div class="panel"><div id="ring"></div><div class="legend" id="lg"></div><div id="msg"></div></div></div>';m.innerHTML=h;
  ['sl','ac','sc'].forEach(function(k){$(k).oninput=function(){v[k]=+this.value;draw();$(k).focus()}});
  var seg=[['Sleep',v.sl,'#6366f1'],['Active',v.ac/60,'#16a34a'],['Screens',v.sc,'#f59e0b'],['School and chores',school,'#94a3b8'],['Everything else',Math.max(0,oth),'#e2e8f0']];var a=-Math.PI/2,s='<svg viewBox="0 0 200 200" width="190" height="190" role="img" aria-label="24 hour ring chart" style="display:block;margin:auto">';
  seg.forEach(function(x){var f=x[1]/24;if(f<=0)return;var a1=a+f*2*Math.PI,r=86,ri=52;function P(rr,t){return (100+rr*Math.cos(t)).toFixed(1)+' '+(100+rr*Math.sin(t)).toFixed(1)}
   s+='<path d="M'+P(r,a)+'A'+r+' '+r+' 0 '+(f>.5?1:0)+' 1 '+P(r,a1-.0001)+'L'+P(ri,a1-.0001)+'A'+ri+' '+ri+' 0 '+(f>.5?1:0)+' 0 '+P(ri,a)+'Z" fill="'+x[2]+'" stroke="#fff" stroke-width="1.5"/>';a=a1});
  s+='<text x="100" y="98" text-anchor="middle" font-size="22" font-weight="800" fill="currentColor">24</text><text x="100" y="116" text-anchor="middle" font-size="11" fill="currentColor">hours</text></svg>';$('ring').innerHTML=s;
  $('lg').innerHTML=seg.map(function(x){return '<span><i style="background:'+x[2]+'"></i>'+x[0]+' '+(Math.round(x[1]*10)/10)+'h</span>'}).join('');
  var msgs=[];if(oth<0)msgs.push('<div class="fb no">That adds up to more than 24 hours. Lower a slider.</div>');else{msgs.push(v.sl>=9&&v.sl<=11?'<div class="fb">Sleep: right in the 9 to 11 hour range.</div>':'<div class="fb mid">Sleep: the guideline for this age is 9 to 11 hours.</div>');msgs.push(v.ac>=60?'<div class="fb">Active play: 60 minutes or more. Nice.</div>':'<div class="fb mid">Active play: aim for at least 60 minutes a day.</div>');msgs.push(v.sc<=2?'<div class="fb">Screens: within 2 hours for fun.</div>':'<div class="fb mid">Screens: the guideline is no more than 2 hours for fun.</div>')}$('msg').innerHTML=msgs.join('')}
 function sl(id,l,u,mn,mx,st,val,sx){return '<div class="sl"><label for="'+id+'"><b>'+l+'</b></label><input type="range" id="'+id+'" min="'+mn+'" max="'+mx+'" step="'+st+'" value="'+val+'"><span>'+val+' '+sx+'</span></div>'}
 draw();};
VIEWS.grow=function(m){var open={};
 function draw(){var h='<div class="panel"><h2>Growing and changing: healthy habits</h2><p class="hint">Everybody’s body changes as they grow up. Tap a card to open it. These are positive health practices that help.</p><div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(210px,1fr))">';
  GROW.forEach(function(g,i){h+='<button class="flip" data-i="'+i+'" aria-pressed="'+!!open[i]+'"><b>'+g[0]+'</b>'+(open[i]?esc(g[1]):'<span style="color:var(--muted)">Tap to open</span>')+'</button>'});h+='</div><p class="hint" style="margin-top:8px">'+Object.keys(open).length+' of '+GROW.length+' opened. Questions about your body are always okay to ask a trusted adult.</p></div>';m.innerHTML=h;
  Array.prototype.forEach.call(m.querySelectorAll('.flip'),function(b){b.onclick=function(){var i=+b.dataset.i;open[i]=!open[i];draw();m.querySelector('[data-i="'+i+'"]').focus()}})}
 draw();};
'''
write('wellness-lab', 'The wellness lab', 'The wellness lab', 'Fuel up, find your why, listen, respect and keep a healthy routine.',
      [['plate','Plate'],['why','Motivation'],['habits','Habits'],['listen','Listening'],['respect','Respect'],['grow','Growing']], CSS, JS, a='#059669', a2='#064e3b', da='#6ee7b7', da2='#065f46')

"""Writes the four interactives for the Inform, Persuade and Present unit."""
import os
root = os.path.join(os.path.dirname(__file__), '..', 'site', 'interactives')
HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>%(title)s</title>
<style>
:root{--ink:#102640;--muted:#5b6b80;--line:#dbe4f0;--soft:#f2f6fb;--card:#fff;--page:#fff;--accent:#1d4ed8;--accent-soft:#dbeafe;--ok:#15803d;--ok-soft:#dcfce7;--bad:#b45309;--bad-soft:#fef3c7;--paper:#fffdf5}
.dark{--ink:#e8eef7;--muted:#a9b6c8;--line:#263a55;--soft:#0f1d31;--card:#13233a;--page:#0b1a2e;--accent:#60a5fa;--accent-soft:#12284a;--ok:#4ade80;--ok-soft:#12301f;--bad:#fbbf24;--bad-soft:#3a2a0a;--paper:#17263d}
*{box-sizing:border-box}
html,body{margin:0;height:100%%;background:var(--page);color:var(--ink);font:15px/1.4 Manrope,system-ui,-apple-system,"Segoe UI",sans-serif;overflow:hidden}
button,input,textarea,select{font:inherit;color:inherit}button{cursor:pointer}
:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.app{height:100%%;display:grid;grid-template-rows:auto minmax(0,1fr) auto;gap:8px;padding:10px}
.top{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.top h1{font-size:16px;margin:0 auto 0 0}
.pill{border:1px solid var(--line);border-radius:999px;padding:4px 11px;font-weight:700;font-size:13px;background:var(--soft)}
.main{min-height:0;overflow:auto;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px;align-content:start}
.box{border:1px solid var(--line);border-radius:14px;background:var(--card);padding:11px;display:flex;flex-direction:column;gap:8px;min-width:0}
.box h2{margin:0;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.btn{min-height:42px;border:1px solid var(--line);border-radius:10px;background:var(--card);padding:6px 13px;font-weight:700;font-size:14px}
.btn.primary{background:var(--accent);border-color:var(--accent);color:#fff}.dark .btn.primary{color:#06142e}
.btn:disabled{opacity:.55;cursor:default}
.row{display:flex;gap:7px;flex-wrap:wrap;align-items:center}
.fb{border-radius:12px;padding:8px 11px;font-size:13.5px;background:var(--soft);border:1px solid var(--line);min-height:40px}
.fb.ok{background:var(--ok-soft);border-color:var(--ok)}.fb.bad{background:var(--bad-soft);border-color:var(--bad)}
input[type=text],textarea,select{width:100%%;min-height:40px;border:1px solid var(--line);border-radius:10px;background:var(--paper);padding:6px 10px;font-size:15px}
textarea{resize:vertical;line-height:1.45}
.paper{background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:12px 14px;font-size:15.5px;line-height:1.6;overflow:auto}
.paper h3{margin:8px 0 2px;font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--accent)}.paper h3:first-child{margin-top:0}.paper p{margin:0 0 4px}
.checks{display:grid;gap:4px;font-size:13.5px}.checks div{display:flex;gap:7px;align-items:flex-start}
.checks i{flex:none;width:18px;height:18px;border-radius:50%%;border:2px solid var(--line);display:inline-block;margin-top:1px;font-style:normal;font-size:11px;line-height:14px;text-align:center}
.checks .on i{background:var(--ok);border-color:var(--ok);color:#fff}
.chip{border:1px solid var(--line);border-radius:999px;background:var(--soft);padding:5px 11px;font-size:13px;font-weight:600;min-height:34px}
.sr{position:absolute;left:-9999px}
@media (max-width:640px){.main{grid-template-columns:1fr}}
%(css)s
</style>
</head>
<body>
%(body)s
<script>
(function(){function apply(d){document.documentElement.classList.toggle('dark',!!d)}
 try{const pd=parent.document.documentElement;apply(pd.classList.contains('dark'));new MutationObserver(()=>apply(pd.classList.contains('dark'))).observe(pd,{attributes:true,attributeFilter:['class']})}
 catch(e){const m=matchMedia('(prefers-color-scheme: dark)');apply(m.matches)}})();
const $=(s,r=document)=>r.querySelector(s);const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
%(js)s
</script>
</body>
</html>
'''
def write(name, title, css, body, js):
    os.makedirs(os.path.join(root, name), exist_ok=True)
    open(os.path.join(root, name, 'index.html'), 'w', encoding='utf-8').write(HEAD % dict(title=title, css=css, body=body, js=js))

# ---------------- purpose sorter ----------------
write('purpose-sorter', 'Purpose Sorter: inform, persuade or entertain?',
 '.q{font-size:18px;line-height:1.5;font-weight:600;padding:14px;border-radius:14px;background:var(--paper);border:1px solid var(--line)}.opts{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.opts .btn{min-height:54px}.opts .btn.right{background:var(--ok-soft);border-color:var(--ok)}.opts .btn.wrong{background:var(--bad-soft);border-color:var(--bad)}.bar{height:8px;border-radius:5px;background:var(--line);overflow:hidden}.bar i{display:block;height:100%;background:var(--accent);transition:width .3s}@media (max-width:420px){.opts{grid-template-columns:1fr}.opts .btn{min-height:46px}}',
 '''<div class="app"><div class="top"><h1>Purpose Sorter</h1><span class="pill" id="score">0 / 0</span><button class="btn" id="again" type="button">Start over</button></div>
<div class="main" style="grid-template-columns:1fr"><div class="box"><div class="bar" aria-hidden="true"><i id="bar" style="width:0"></i></div><h2 id="cnt">Text 1 of 12</h2><div class="q" id="q" aria-live="polite"></div>
<div class="opts" role="group" aria-label="Choose the main purpose"><button class="btn" data-a="inform" type="button">Inform<br><small>teach or explain</small></button><button class="btn" data-a="persuade" type="button">Persuade<br><small>change your mind</small></button><button class="btn" data-a="entertain" type="button">Entertain<br><small>be fun or tell a story</small></button></div>
<div class="row"><button class="btn primary" id="next" type="button" hidden>Next text</button></div></div></div>
<div class="fb" id="fb" role="status" aria-live="polite">Read the text. What is the writer mainly trying to do?</div></div>''',
 '''const T=[
["Beavers build dams with branches and mud to make ponds.","inform","It gives a fact about how beavers live. It teaches."],
["Every school should have a garden. Gardens teach kids where food comes from, and they make recess better!","persuade","“Should” and “better” show an opinion. The writer wants you to agree."],
["The dragon sneezed, and the whole village turned the colour of tangerines.","entertain","It is an imaginary story meant to be fun."],
["To make a paper airplane, fold the sheet in half the long way, then open it.","inform","It explains how to do something."],
["You will love Frosty Bites! Buy two and your whole family will be happier.","persuade","It is an ad. It wants you to buy something."],
["Knock, knock. Who is there? Boo. Boo who? Do not cry, it is only a joke!","entertain","A joke is meant to make you laugh."],
["Our class collected cans for the food bank last week, and the bin is now full.","inform","It reports what happened, like a news story."],
["Homework should be shorter. Tired kids cannot learn well.","persuade","It states a position and gives a reason. That is an opinion piece."],
["Maya tiptoed down the hall, holding her breath. Something in the attic was humming.","entertain","It builds suspense in a story."],
["Lakes freeze from the top down because ice is lighter than water.","inform","It explains why something happens."],
["Please vote yes for the new park. Our kids deserve a safe place to play!","persuade","It asks you to do something and gives a reason."],
["The giant slid down the rainbow and landed in a bowl of porridge.","entertain","A silly imaginary scene, written for fun."]];
let i=0,ok=0,done=false;const q=$('#q'),fb=$('#fb'),nx=$('#next');
function show(){done=false;const t=T[i];q.textContent=t[0];$('#cnt').textContent='Text '+(i+1)+' of '+T.length;$('#bar').style.width=(i/T.length*100)+'%';nx.hidden=true;document.querySelectorAll('[data-a]').forEach(b=>{b.className='btn';b.disabled=false});fb.className='fb';fb.textContent='Read the text. What is the writer mainly trying to do?'}
document.querySelectorAll('[data-a]').forEach(b=>b.onclick=()=>{if(done)return;done=true;const t=T[i],good=b.dataset.a===t[1];if(good)ok++;b.classList.add(good?'right':'wrong');if(!good)document.querySelector('[data-a="'+t[1]+'"]').classList.add('right');document.querySelectorAll('[data-a]').forEach(x=>x.disabled=true);
 fb.className='fb '+(good?'ok':'bad');fb.textContent=(good?'Yes! ':'Not quite. It is mainly to '+t[1]+'. ')+t[2];$('#score').textContent=ok+' / '+(i+1);nx.hidden=false;nx.textContent=i<T.length-1?'Next text':'See my score'});
nx.onclick=()=>{if(i<T.length-1){i++;show()}else{$('#bar').style.width='100%';q.textContent='You got '+ok+' out of '+T.length+'.';nx.hidden=true;fb.className='fb '+(ok>=10?'ok':'');fb.textContent=ok>=10?'Excellent! Remember, many texts have more than one purpose, but one is usually the main one.':'Good try. Remember: inform = facts and how-to, persuade = opinions and “should”, entertain = stories and jokes. Try again!';$('#cnt').textContent='Finished';document.querySelectorAll('[data-a]').forEach(b=>b.disabled=true)}};
$('#again').onclick=()=>{i=0;ok=0;$('#score').textContent='0 / 0';show()};show();''')

# ---------------- source detective ----------------
write('source-detective', 'Source Detective: can you trust it?',
 '.file{display:grid;gap:5px}.clue{border:1px dashed var(--line);border-radius:10px;padding:6px 10px;font-size:14px;background:var(--soft)}.clue b{display:block;font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}.clue.hid{cursor:pointer;color:var(--muted)}.picks{display:grid;grid-template-columns:repeat(3,1fr);gap:7px}.picks .btn.right{background:var(--ok-soft);border-color:var(--ok)}.picks .btn.wrong{background:var(--bad-soft);border-color:var(--bad)}.q2{font-weight:700;font-size:16px}@media (max-width:420px){.picks{grid-template-columns:1fr}}',
 '''<div class="app"><div class="top"><h1>Source Detective</h1><span class="pill" id="score">0 correct</span><button class="btn" id="again" type="button">Start over</button></div>
<div class="main" style="grid-template-columns:1fr"><div class="box"><h2 id="cnt">Source 1 of 6</h2><div class="q2">Research question: Why do monarch butterflies fly south for the winter?</div><div class="file" id="file"></div>
<div class="picks" role="group" aria-label="Your decision"><button class="btn" data-a="use" type="button">Use it</button><button class="btn" data-a="check" type="button">Double-check it</button><button class="btn" data-a="skip" type="button">Skip it</button></div>
<div class="row"><button class="btn primary" id="next" type="button" hidden>Next source</button></div></div></div>
<div class="fb" id="fb" role="status" aria-live="polite">Tap each clue to open the file. Then decide: use it, double-check it, or skip it.</div></div>''',
 '''const S=[
["A science page from a national park website","Written by a named park biologist","Updated this year","Lists the research it comes from","Agrees with other trusted sources","use","A named expert, recent, with evidence and agreement. Great source."],
["A blog called ButterflyBuzz","No author name","No date","No sources, and it sells butterfly gear","Different from other sources","skip","No author, no date, no evidence, and it wants to sell you something. Skip it."],
["A video by a kid who loves butterflies","Made by a Grade 6 student","Two years ago","Says “I read it somewhere” but names no sources","Mostly matches, with a few strange claims","check","It might be right, but there is no proof. Use it only to find ideas, then double-check facts in better sources."],
["A children’s encyclopedia article","Author named, checked by editors","Updated recently","Includes a list of sources","Agrees with other trusted sources","use","Named author, editors and sources. A solid choice."],
["A social media post with lots of capital letters and exclamation marks","Anonymous account","Posted yesterday","No evidence at all","Different from every other source","skip","Anonymous, no evidence and it disagrees with everyone else. Skip it."],
["An interview with a local butterfly researcher","A person who studies monarchs for a living","Last month","Answers from their own observations and data","Agrees with other trusted sources","use","A person with direct knowledge is a strong primary source. Remember to ask permission and say where you got it."]];
let i=0,ok=0,done=false;const fb=$('#fb'),nx=$('#next');const labs=['Who made it?','When?','Evidence','Do other sources agree?'];
function show(){done=false;const s=S[i];$('#cnt').textContent='Source '+(i+1)+' of '+S.length;$('#file').innerHTML='<div class="clue"><b>The source</b>'+esc(s[0])+'</div>'+labs.map((l,k)=>`<div class="clue hid" tabindex="0" role="button" data-k="${k}"><b>${l}</b><span>Tap to reveal</span></div>`).join('');
 document.querySelectorAll('.clue.hid').forEach(c=>{const open=()=>{c.classList.remove('hid');c.querySelector('span').textContent=s[1+(+c.dataset.k)]};c.onclick=open;c.onkeydown=e=>{if(e.key==='Enter'||e.key===' ')open()}});
 nx.hidden=true;document.querySelectorAll('[data-a]').forEach(b=>{b.className='btn';b.disabled=false});fb.className='fb';fb.textContent='Open the clues, then decide.'}
document.querySelectorAll('[data-a]').forEach(b=>b.onclick=()=>{if(done)return;const s=S[i];if(document.querySelectorAll('.clue.hid').length){fb.className='fb bad';fb.textContent='A good detective checks every clue first. Tap the grey boxes.';return}
 done=true;const good=b.dataset.a===s[5];if(good)ok++;b.classList.add(good?'right':'wrong');if(!good)document.querySelector('[data-a="'+s[5]+'"]').classList.add('right');document.querySelectorAll('[data-a]').forEach(x=>x.disabled=true);
 fb.className='fb '+(good?'ok':'bad');fb.textContent=(good?'Yes! ':'The best choice was “'+({use:'Use it',check:'Double-check it',skip:'Skip it'})[s[5]]+'”. ')+s[6];$('#score').textContent=ok+' correct';nx.hidden=false;nx.textContent=i<S.length-1?'Next source':'See my score'});
nx.onclick=()=>{if(i<S.length-1){i++;show()}else{$('#cnt').textContent='Finished';$('#file').innerHTML='<div class="clue"><b>Your score</b>'+ok+' out of '+S.length+'</div>';nx.hidden=true;document.querySelectorAll('[data-a]').forEach(b=>b.disabled=true);fb.className='fb '+(ok>=5?'ok':'');fb.textContent=ok>=5?'Great detective work! Ask: who made it, when, what is the evidence, and do others agree?':'Keep practising. Check four things: who made it, when, evidence, and whether other sources agree.'}};
$('#again').onclick=()=>{i=0;ok=0;$('#score').textContent='0 correct';show()};show();''')

# ---------------- argument / report builder ----------------
CSSAB = '.mode{display:flex;gap:6px}.mode button[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:#fff}.dark .mode button[aria-pressed="true"]{color:#06142e}label.l{font-size:12px;font-weight:700;color:var(--muted);letter-spacing:.04em;text-transform:uppercase}.fld{display:grid;gap:3px}'
write('argument-builder', 'Writing Builder: inform or persuade',
 CSSAB,
 '''<div class="app"><div class="top"><h1>Writing Builder</h1><div class="mode" role="group" aria-label="Kind of writing"><button class="btn" data-m="inform" aria-pressed="false" type="button">Inform</button><button class="btn" data-m="persuade" aria-pressed="false" type="button">Persuade</button></div></div>
<div class="main"><div class="box" id="form"></div><div class="box"><h2>Your draft takes shape</h2><div class="paper" id="out"></div><div class="checks" id="ck"></div><div class="row"><button class="btn primary" id="copy" type="button">Copy my draft</button></div></div></div>
<div class="fb" id="fb" role="status" aria-live="polite"></div></div>''',
 '''const words=t=>((t||'').match(/\\S+/g)||[]).length;const has=(t,re)=>re.test(t);
const M={
inform:{fields:[['topic','Topic','text','e.g. Beavers'],['hook','Hook: an interesting first sentence','text','e.g. A beaver can change a whole landscape.'],['main','Main idea: what will your report explain?','text','e.g. Beavers are builders that change their habitat.'],['s1','Subtopic 1 (one word or phrase)','text','e.g. Dams'],['f1','Two facts about subtopic 1','area','Write in your own words.'],['s2','Subtopic 2','text','e.g. Lodges'],['f2','Two facts about subtopic 2','area',''],['s3','Subtopic 3 (optional)','text','e.g. Food'],['f3','Facts about subtopic 3','area',''],['end','Conclusion: what should readers remember?','area','']],
 build(v){const p=[];p.push(['Introduction',[v.hook,v.main].filter(Boolean).join(' ')]);[['s1','f1','One important part of '+(v.topic||'the topic')+' is '],['s2','f2','Another important part is '],['s3','f3','Finally, readers should know about ']].forEach(([s,f,lead])=>{if(v[s]||v[f])p.push([v[s]||'Details',(v[s]?lead+v[s].toLowerCase()+'. ':'')+(v[f]||'')])});p.push(['Conclusion',v.end?('In conclusion, '+v.end.replace(/^in conclusion,?\\s*/i,'')):''] );return p},
 checks:v=>[['A hook that makes readers curious',words(v.hook)>5],['A clear main idea',words(v.main)>6],['At least two subtopics with facts',[1,2,3].filter(n=>words(v['s'+n]||'')>0&&words(v['f'+n]||'')>5).length>=2],['Facts in my own words (not copied)',true],['A conclusion that ends the report',words(v.end)>6]]},
persuade:{fields:[['topic','Topic','text','e.g. School gardens'],['pos','My position: what do I believe?','text','e.g. Every school should have a garden.'],['r1','Reason 1','text','e.g. Gardens teach kids where food comes from.'],['e1','Evidence for reason 1 (a fact, example or number)','area','e.g. In one study...'],['r2','Reason 2','text',''],['e2','Evidence for reason 2','area',''],['ctr','Counterpoint: what might someone say against it?','text','e.g. Some people say gardens cost too much.'],['rep','My reply to the counterpoint','text','e.g. But a garden can start with seeds and old buckets.'],['end','Conclusion: what should readers do?','area','e.g. Let us plant a garden this spring.']],
 build(v){const p=[];p.push(['Introduction',[v.topic?('Let us talk about '+v.topic.toLowerCase()+'.'):'',v.pos].filter(Boolean).join(' ')]);if(v.r1||v.e1)p.push(['First reason','First, '+(v.r1||'')+' '+(v.e1||'')]);if(v.r2||v.e2)p.push(['Second reason','Second, '+(v.r2||'')+' '+(v.e2||'')]);if(v.ctr||v.rep)p.push(['Other side',(v.ctr||'')+' '+(v.rep||'')]);p.push(['Conclusion',v.end?('In conclusion, '+v.end.replace(/^in conclusion,?\\s*/i,'')):'']);return p},
 checks:v=>[['A clear position',words(v.pos)>4],['At least two reasons',words(v.r1)>3&&words(v.r2)>3],['Evidence for each reason',words(v.e1)>4&&words(v.e2)>4],['A counterpoint and a reply',words(v.ctr)>4&&words(v.rep)>4],['A conclusion that tells readers what to do',words(v.end)>5]]}};
let mode=new URLSearchParams(location.search).get('mode')==='persuade'?'persuade':'inform';const vals={inform:{},persuade:{}};
try{Object.assign(vals,JSON.parse(localStorage.getItem('wb-vals')||'{}'))}catch(e){}
function render(){document.querySelectorAll('[data-m]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===mode));const m=M[mode],v=vals[mode];
 $('#form').innerHTML='<h2>'+(mode==='inform'?'Plan your report':'Plan your argument')+'</h2>'+m.fields.map(([k,l,t,ph])=>`<div class="fld"><label class="l" for="f-${k}">${l}</label>${t==='text'?`<input type="text" id="f-${k}" placeholder="${esc(ph)}">`:`<textarea id="f-${k}" rows="2" placeholder="${esc(ph)}"></textarea>`}</div>`).join('');
 m.fields.forEach(([k])=>{const el=$('#f-'+k);el.value=v[k]||'';el.addEventListener('input',()=>{v[k]=el.value;try{localStorage.setItem('wb-vals',JSON.stringify(vals))}catch(e){}draw()})});draw()}
function draw(){const m=M[mode],v=vals[mode];$('#out').innerHTML=m.build(v).map(([h,t])=>`<h3>${esc(h)}</h3><p>${t.trim()?esc(t.trim()):'<span style="color:var(--muted)">…</span>'}</p>`).join('');
 const ck=m.checks(v);$('#ck').innerHTML=ck.map(([l,ok])=>`<div class="${ok?'on':''}"><i aria-hidden="true">${ok?'✓':''}</i><span>${l}</span></div>`).join('');const n=ck.filter(c=>c[1]).length;const fb=$('#fb');
 fb.className='fb'+(n===ck.length?' ok':'');fb.textContent=n===ck.length?'Every part is here! Now revise: read it aloud, add transitions and check your spelling.':n+' of '+ck.length+' parts so far. Look at the unchecked boxes for what to add next.'}
document.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{mode=b.dataset.m;render()});
$('#copy').onclick=async()=>{const t=M[mode].build(vals[mode]).map(([h,x])=>h+'\\n'+x.trim()).join('\\n\\n');try{await navigator.clipboard.writeText(t);$('#fb').className='fb ok';$('#fb').textContent='Copied! Paste it into your document and keep revising.'}catch(e){$('#fb').textContent='Your browser blocked copying. Select the draft text and copy it.'}};
render();''')

# ---------------- voice lab ----------------
write('voice-lab', 'Voice Lab: pace, pitch and volume',
 '.sl{display:grid;grid-template-columns:90px 1fr 70px;gap:8px;align-items:center;font-size:14px}.sl output{font-weight:800;color:var(--accent);text-align:right}input[type=range]{width:100%;accent-color:var(--accent);min-height:30px}.scn{border:1px solid var(--line);border-radius:12px;padding:8px 10px;background:var(--soft)}.scn b{display:block}.tabs{display:flex;gap:6px;flex-wrap:wrap}.tabs button[aria-selected="true"]{background:var(--accent);border-color:var(--accent);color:#fff}.dark .tabs button[aria-selected="true"]{color:#06142e}',
 '''<div class="app"><div class="top"><h1>Voice Lab</h1><div class="tabs" role="tablist" aria-label="Choose an activity"><button class="btn" role="tab" id="t1" type="button">Play with it</button><button class="btn" role="tab" id="t2" type="button">Match the moment</button></div></div>
<div class="main"><div class="box"><h2>Your sentence</h2><select id="sent" aria-label="Choose a sentence"></select><div class="sl"><label for="pace">Pace</label><input type="range" id="pace" min="0.5" max="1.6" step="0.1" value="1"><output id="pv"></output></div><div class="sl"><label for="pitch">Pitch</label><input type="range" id="pitch" min="0.5" max="1.8" step="0.1" value="1"><output id="pitv"></output></div><div class="sl"><label for="vol">Volume</label><input type="range" id="vol" min="0.2" max="1" step="0.1" value="0.8"><output id="vv"></output></div>
<div class="row"><button class="btn primary" id="play" type="button">▶ Hear it</button><button class="btn" id="stop" type="button">■ Stop</button></div><p id="nov" style="margin:0;font-size:12.5px;color:var(--muted)" hidden>This device has no voice to play. Say the sentence out loud yourself with the settings as a guide.</p></div>
<div class="box" id="right"></div></div><div class="fb" id="fb" role="status" aria-live="polite"></div></div>''',
 '''const SENT=["We won the championship!","I have something to tell you.","Please walk, do not run.","The test starts in five minutes.","Welcome to our class presentation."];
const SC=[["Telling a secret to a friend",{pace:.8,pitch:.9,vol:.3},"Slow, low and soft keeps a secret between you."],["Announcing the winner on stage",{pace:1,pitch:1.4,vol:1},"A bit higher and louder shows excitement and reaches the whole room."],["Calming a scared friend",{pace:.7,pitch:.8,vol:.5},"Slow, gentle and low sounds safe."],["Giving a warning in a loud gym",{pace:1.1,pitch:1.2,vol:1},"Loud and clear, a little quicker, so everyone hears and listens."]];
const sel=$('#sent');SENT.forEach(s=>{const o=document.createElement('option');o.textContent=s;sel.append(o)});
const syn=window.speechSynthesis;if(!syn||!window.SpeechSynthesisUtterance)$('#nov').hidden=false;
const g=id=>+$('#'+id).value;function labels(){$('#pv').textContent=g('pace')<.8?'slow':g('pace')>1.2?'fast':'steady';$('#pitv').textContent=g('pitch')<.9?'low':g('pitch')>1.3?'high':'middle';$('#vv').textContent=g('vol')<.5?'soft':g('vol')>.85?'loud':'medium'}
['pace','pitch','vol'].forEach(id=>$('#'+id).addEventListener('input',labels));labels();
function speak(txt){if(!syn||!window.SpeechSynthesisUtterance)return;syn.cancel();const u=new SpeechSynthesisUtterance(txt);u.rate=g('pace');u.pitch=g('pitch');u.volume=g('vol');u.lang='en-CA';syn.speak(u)}
$('#play').onclick=()=>{speak(sel.value);$('#fb').className='fb';$('#fb').textContent='Same words, new feeling? Change one slider and play it again. Paraverbal language is how you say it: pace, pitch, volume and tone.'};
$('#stop').onclick=()=>syn&&syn.cancel();
function pane(n){$('#t1').setAttribute('aria-selected',n===1);$('#t2').setAttribute('aria-selected',n===2);
 if(n===1){$('#right').innerHTML='<h2>Body language check</h2><div class="checks" id="bl"></div><p style="margin:0;font-size:13px;color:var(--muted)">Stand up and say your sentence. Then tick what you did.</p>';const L=['Stood tall with feet steady','Looked at my audience (or a spot at the back)','Used one hand gesture that matched my words','Let my face show the feeling','Took a breath before I started'];$('#bl').innerHTML=L.map((l,i)=>`<label style="display:flex;gap:8px;align-items:flex-start;min-height:34px"><input type="checkbox" data-b="${i}" style="margin-top:3px"><span>${l}</span></label>`).join('');
  document.querySelectorAll('[data-b]').forEach(c=>c.onchange=()=>{const n=document.querySelectorAll('[data-b]:checked').length;$('#fb').className='fb'+(n===5?' ok':'');$('#fb').textContent=n===5?'You used your voice, your body and your words together. That is a strong delivery.':n+' of 5 body-language moves. Non-verbal language is part of the message.'})}
 else{let k=0,ok=0;const draw=()=>{const s=SC[k];$('#right').innerHTML=`<h2>Moment ${k+1} of ${SC.length}</h2><div class="scn"><b>${esc(s[0])}</b>Set the sliders to match, then press check.</div><div class="row"><button class="btn primary" id="chk" type="button">Check my settings</button><button class="btn" id="nxt" type="button" hidden>Next moment</button></div>`;$('#chk').onclick=()=>{const t=s[1];const dp=Math.abs(g('pace')-t.pace)<=.25,dt=Math.abs(g('pitch')-t.pitch)<=.3,dv=Math.abs(g('vol')-t.vol)<=.25;const n=(dp?1:0)+(dt?1:0)+(dv?1:0);speak(sel.value);if(n===3)ok++;$('#fb').className='fb '+(n===3?'ok':'bad');$('#fb').textContent=(n===3?'Great match! ':n+' of 3 sliders fit. Pace '+(dp?'✓':'✗')+', pitch '+(dt?'✓':'✗')+', volume '+(dv?'✓':'✗')+'. ')+s[2];$('#nxt').hidden=false;$('#nxt').textContent=k<SC.length-1?'Next moment':'Finish';$('#chk').disabled=true};
  $('#nxt').onclick=()=>{if(k<SC.length-1){k++;draw()}else{$('#right').innerHTML=`<h2>Finished</h2><div class="scn"><b>${ok} of ${SC.length} perfect matches</b>Real speakers change their voice for the audience, the purpose and the space.</div>`;$('#fb').className='fb';$('#fb').textContent='Try the first tab again with a different sentence.'}}};draw()}}
$('#t1').onclick=()=>pane(1);$('#t2').onclick=()=>pane(2);pane(1);$('#fb').textContent='Pick a sentence and change the sliders. Then try Match the moment.';''')
print('inform interactives written')

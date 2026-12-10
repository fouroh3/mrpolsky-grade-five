"""site/interactives/grammar-fixer/index.html: choose-the-best-answer drills (modes: pronouns, joiners, punctuation, adverbs)."""
import os
src = open(os.path.join(os.path.dirname(__file__), '..', 'site', 'interactives', 'purpose-sorter', 'index.html'), encoding='utf-8').read()
head = src.split('<body>')[0].replace('Purpose Sorter: inform, persuade or entertain?', 'Grammar Fixer').replace('</style>', '.tabs{display:flex;gap:6px;flex-wrap:wrap}.tabs button[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:#fff}.dark .tabs button[aria-pressed="true"]{color:#06142e}.app{grid-template-rows:auto auto minmax(0,1fr) auto}.main{align-content:stretch!important;grid-template-rows:minmax(0,1fr)}.box{height:100%}.box .q{flex:1;display:flex;align-items:center;font-size:clamp(19px,3.4vw,26px);padding:18px 20px}.hint{margin:2px 0 -2px;font-weight:700;font-size:14px;color:var(--muted)}.opts{flex:none}.opts .btn{min-height:60px;font-size:17px}.fb:empty{display:none}.row{margin-top:2px}.opts.two{grid-template-columns:1fr 1fr}.opts.three{grid-template-columns:repeat(3,1fr)}@media (max-width:420px){.opts.three{grid-template-columns:1fr}}\n</style>')
body = r'''<body>
<div class="app"><div class="top"><h1>Grammar Fixer</h1><span class="pill" id="score">Score: 0</span></div>
<div class="tabs" role="group" aria-label="Choose a drill"><button class="btn" data-t="pronouns" aria-pressed="false" type="button">Pronouns</button><button class="btn" data-t="joiners" aria-pressed="false" type="button">Joiners</button><button class="btn" data-t="adverbs" aria-pressed="false" type="button">Adverbs</button><button class="btn" data-t="punctuation" aria-pressed="false" type="button">( ) and abbreviations</button></div>
<div class="main" style="grid-template-columns:1fr"><div class="box"><div class="bar" aria-hidden="true"><i id="bar" style="width:0"></i></div><h2 id="cnt"></h2><div class="q" id="q" aria-live="polite"></div><p class="hint" id="hint">Choose the best answer.</p><div class="opts" id="opts" role="group" aria-label="Choose the best answer"></div><div class="row"><button class="btn primary" id="next" type="button" hidden>Next</button><button class="btn" id="again" type="button">Start over</button></div></div></div>
<div class="fb" id="fb" role="status" aria-live="polite"></div></div>
<script>
(function(){function apply(d){document.documentElement.classList.toggle('dark',!!d)}
 try{const pd=parent.document.documentElement;apply(pd.classList.contains('dark'));new MutationObserver(()=>apply(pd.classList.contains('dark'))).observe(pd,{attributes:true,attributeFilter:['class']})}
 catch(e){const m=matchMedia('(prefers-color-scheme: dark)');apply(m.matches)}})();
const $=(s,r=document)=>r.querySelector(s);const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
/* [sentence with ___, [options], answerIndex, explanation] */
const D={
pronouns:[
["Maya and ___ went to the library.",["I","me"],0,"Cover up Maya and. Would you say “went to the library” after me? No: “I went”. I is a subject pronoun."],
["The teacher gave the book to Sam and ___.",["I","me"],1,"Cover up Sam and: “gave the book to me”. Me is an object pronoun, after the verb or a word like to."],
["___ are my best friends.",["They","Them"],0,"They is a subject pronoun. It does the action or is the subject."],
["Dad drove ___ to practice.",["we","us"],1,"Us is an object pronoun. Dad drove us."],
["Ana lost her backpack, so ___ looked everywhere.",["she","her"],0,"She is the subject of looked. It matches Ana, so noun and pronoun agree."],
["The boys finished ___ lunch early.",["his","their"],1,"Boys is plural, so the pronoun must be plural: their."],
["Please sit with Jo and ___.",["he","him"],1,"Sit with him. Him is an object pronoun after with."],
["My sister said ___ is tired.",["she","her"],0,"She is the subject of is. It matches sister, so noun and pronoun agree."]],
joiners:[
["I wanted to play outside, ___ it was raining.",["but","so"],0,"But joins two ideas that contrast."],
["We were hungry, ___ we made sandwiches.",["but","so"],1,"So shows a result: hungry, therefore we made sandwiches."],
["You can have soup ___ salad.",["or","and"],0,"Or shows a choice."],
["___ the bell rang, everyone ran out.",["After","But"],0,"After is a subordinating conjunction. It starts a time clue and needs a comma before the main part."],
["I will go to the park ___ it stops raining.",["when","or"],0,"When shows time and joins a clue to the main idea."],
["She studied hard ___ she wanted to pass.",["because","so"],0,"Because gives the reason."],
["He is tall, ___ his brother is short.",["and","but"],1,"But shows the contrast."],
["I like cats ___ dogs.",["and","because"],0,"And adds an equal idea."]],
adverbs:[
["The dog ___ barked at the mail carrier.",["loudly","loud"],0,"Loudly is an adverb. It tells how the dog barked."],
["___, she opened the box.",["Carefully","Careful"],0,"An adverb can start a sentence. Put a comma after it."],
["He ran ___ to catch the bus.",["quickly","quick"],0,"Quickly tells how he ran."],
["Which sentence is stronger?",["She walked slowly.","She crept."],1,"A strong verb can do the job of a verb and an adverb. Crept shows slow and careful."],
["They arrived ___ for the show.",["early","earliest"],0,"Early tells when. Adverbs can tell when, where, how or how much."],
["Which sentence has an adverb that tells WHEN?",["We will leave soon.","We will leave quietly."],0,"Soon tells when. Quietly tells how."],
["The word “very” in “very tired” is…",["an adverb","a noun"],0,"Very tells how much. It is an adverb."],
["She sings ___ than her sister.",["better","more good"],0,"Better is the comparison of well. Do not say more good."]],
punctuation:[
["Which uses parentheses correctly?",["Our teacher (Mr. Polsky) is kind.","Our (teacher) Mr. Polsky is kind."],0,"Parentheses add extra information that could be removed."],
["The words inside parentheses…",["add extra information","are the most important part","must be a whole question","replace a comma"],0,"The sentence should still make sense without them."],
["Which is the correct abbreviation for Doctor?",["Dr.","Doc"],0,"Dr. is the standard short form, with a period."],
["Which is the correct short form of Mister?",["Mr.","Mstr"],0,"Mr. keeps the first and last letters with a period."],
["Which short form do we write for Alberta in an address?",["AB","Alb"],0,"AB is the Canada Post code for Alberta."],
["“It was late (very late), so we left.” The parentheses hold…",["an extra detail","the subject","a question","a quote"],0,"The detail adds emphasis and can be removed."],
["Commas, dashes and parentheses can all set off…",["extra information","only questions","only names","only numbers"],0,"All three can set off extra details. Parentheses are the quietest."],
["Where does the period go for “Please read it (now).”?",["after the closing parenthesis","inside the parentheses"],0,"When the parentheses are part of a bigger sentence, the period comes after."]]};
let t=new URLSearchParams(location.search).get('mode');if(!D[t])t='pronouns';let i=0,ok=0,done=false;
const q=$('#q'),fb=$('#fb'),nx=$('#next');
function show(){const L=D[t];document.querySelectorAll('[data-t]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===t));
 if(i>=L.length){q.textContent='You got '+ok+' out of '+L.length+'.';$('#opts').innerHTML='';$('#cnt').textContent='Finished';$('#bar').style.width='100%';$('#hint').hidden=true;nx.hidden=true;fb.className='fb '+(ok>=L.length-1?'ok':'');fb.textContent=ok>=L.length-1?'Excellent!':'Good try. Read each explanation, then start over.';return}
 done=false;$('#hint').hidden=false;const it=L[i];q.textContent=it[0];$('#cnt').textContent='Question '+(i+1)+' of '+L.length;$('#bar').style.width=(i/L.length*100)+'%';
 const o=$('#opts');o.className='opts'+(it[1].length===2?' two':it[1].length===3?' three':' two');o.innerHTML=it[1].map((x,k)=>'<button class="btn" data-k="'+k+'" type="button">'+esc(x)+'</button>').join('');nx.hidden=true;fb.className='fb';fb.textContent='';
 o.querySelectorAll('button').forEach(b=>b.onclick=()=>{if(done)return;done=true;const g=+b.dataset.k===it[2];if(g)ok++;b.classList.add(g?'right':'wrong');o.querySelectorAll('button')[it[2]].classList.add('right');o.querySelectorAll('button').forEach(x=>x.disabled=true);fb.className='fb '+(g?'ok':'bad');fb.textContent=(g?'Yes! ':'Not quite. ')+it[3];$('#score').textContent='Score: '+ok+' of '+(i+1);nx.hidden=false;nx.textContent=i<L.length-1?'Next':'See my score'})}
nx.onclick=()=>{i++;show()};
function reset(){i=0;ok=0;$('#score').textContent='Score: 0';show()}
$('#again').onclick=reset;document.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{t=b.dataset.t;reset()});show();
</script>
</body>
</html>
'''
d = os.path.join(os.path.dirname(__file__), '..', 'site', 'interactives', 'grammar-fixer'); os.makedirs(d, exist_ok=True)
open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(head + body)
print('grammar-fixer written')

/* Shared Math-lab skin: icon + colour per lab, score chips, and a small celebration on every right answer. */
(function(){
var T={
'column-lab':['🧮','#1464ed','#0891b2'],'area-model':['🟦','#1464ed','#7c3aed'],'division-lab':['➗','#7c3aed','#db2777'],'fact-frenzy':['⚡','#ea580c','#db2777'],
'decimal-lab':['🎯','#0f766e','#1464ed'],'shift-lab':['↔️','#7c3aed','#1464ed'],'decimal-times':['✖️','#0891b2','#0f766e'],'shop-lab':['🛒','#ea580c','#ca8a04'],
'fraction-lab':['🍕','#db2777','#ea580c'],'equivalent-lab':['🟰','#0f766e','#1464ed'],'mixed-lab':['🥧','#7c3aed','#db2777'],'compare-lab':['⚖️','#1464ed','#7c3aed'],'fraction-add-lab':['➕','#0891b2','#1464ed'],
'polygon-lab':['⬡','#0f766e','#0891b2'],'triangle-lab':['🔺','#db2777','#7c3aed'],'protractor-lab':['📐','#ea580c','#ca8a04'],'net-lab':['📦','#7c3aed','#1464ed'],'shape-lab':['🔷','#1464ed','#0891b2'],
'prism-lab':['🧊','#0891b2','#7c3aed'],'capacity-lab':['🥤','#0f766e','#1464ed'],'transform-lab':['🔄','#7c3aed','#db2777'],'likelihood-lab':['🎲','#db2777','#7c3aed'],'chance-lab':['🎰','#ea580c','#db2777'],
'graph-lab':['📊','#1464ed','#7c3aed'],'bracket-lab':['🏆','#ca8a04','#ea580c'],'factor-lab':['🔢','#0f766e','#7c3aed'],'order-lab':['🧮','#334155','#0f766e'],'equation-lab':['⚖️','#b45309','#7c4a1d'],'pattern-lab':['🔶','#0d9488','#ea580c'],'ratio-lab':['🎨','#e11d48','#2563eb'],'grid-lab':['🗺️','#b45309','#dc2626'],'mirror-lab':['🪞','#7c3aed','#ec4899'],'plot-lab':['📝','#0369a1','#0ea5e9']};
var name=(location.pathname.match(/interactives\/([^\/]+)\//)||[])[1],t=T[name]||['✨','#1464ed','#7c3aed'];
var h=document.documentElement;h.classList.add('ml');if(name==='graph-lab')h.classList.add('ml-nozoom');h.style.setProperty('--ml-a',t[1]);h.style.setProperty('--ml-b',t[2]);

var FAM={chalk:['column-lab','division-lab','decimal-lab','shift-lab','decimal-times'],bakery:['fraction-lab','equivalent-lab','mixed-lab','compare-lab','fraction-add-lab'],receipt:['shop-lab'],
 blueprint:['polygon-lab','triangle-lab','protractor-lab','shape-lab','area-model'],workshop:['net-lab','prism-lab','capacity-lab','transform-lab'],gameshow:['likelihood-lab','chance-lab','fact-frenzy'],arena:['bracket-lab'],garden:['factor-lab'],calc:['order-lab'],scale:['equation-lab'],grid:['pattern-lab'],paint:['ratio-lab'],treasure:['grid-lab'],glass:['mirror-lab'],notebook:['plot-lab'],newsroom:['graph-lab']};
var TAG={'column-lab':'Chalk talk: work it out one column at a time.','division-lab':'At the board: divide, multiply, subtract, bring down.','decimal-lab':'Line up the points, then add or subtract.','shift-lab':'Watch every digit slide along the place-value chart.','decimal-times':'Think in tenths and hundredths, step by step.',
 'fraction-lab':'Order up! Slice the pizza into equal parts.','equivalent-lab':'Same amount of pie, different-sized slices.','mixed-lab':'Whole pies and leftover slices.','compare-lab':'Which slice is bigger? Compare the pieces.','fraction-add-lab':'Put the slices together.',
 'shop-lab':'Today’s receipt: add it up before the cashier does.','polygon-lab':'Drawing board: name every shape you can find.','triangle-lab':'Drafting table: what triangles can you build?','protractor-lab':'Measure it exactly, from the zero line.','shape-lab':'Blueprint check: sides, corners, and names.','transform-lab':'Workshop: slide, flip and turn the shape onto the target.','area-model':'Floor plan: split the rectangle, then add the parts.',
 'net-lab':'Workshop: will the flat pattern fold into a box?','prism-lab':'Workshop: stack cubes to fill the box.','capacity-lab':'Lab bench: how much will the tank hold?','likelihood-lab':'Place your bet: how likely is it?','chance-lab':'Spin it, draw it, and watch the chances.','fact-frenzy':'Round one: 60 seconds on the clock!','bracket-lab':'Game night: pick a champion and play the bracket.','factor-lab':'Number garden: find every factor.','equation-lab':'Brass scale: whatever you do to one side, do to the other.','plot-lab':'Field notebook: tally it, plot it, then read the story.','mirror-lab':'Stained-glass studio: fold it, mirror it, turn it.','grid-lab':'Treasure map: across first, then up.','ratio-lab':'Paint studio: compare the drops, then think out of 100.','pattern-lab':'Graph paper: spot the rule, then predict any term.','order-lab':'Calculator desk: brackets first, then × ÷, then + −.'};
var fam=null;for(var f in FAM)if(FAM[f].indexOf(name)>-1)fam=f;
if(fam){h.dataset.theme=fam;var fl={chalk:'Patrick+Hand',bakery:'Fredoka:wght@500;600',receipt:'Courier+Prime:wght@400;700&family=Fredoka:wght@500;600',blueprint:'Share+Tech+Mono',workshop:'Fredoka:wght@500;600',gameshow:'Fredoka:wght@500;600',arena:'Oswald:wght@500;700',calc:'Share+Tech+Mono',scale:'Fredoka:wght@500;600',grid:'Kalam:wght@400;700',paint:'Fredoka:wght@500;600',treasure:'Pirata+One',glass:'Fredoka:wght@500;600',notebook:'Indie+Flower',newsroom:'Playfair+Display:wght@700;900&family=Special+Elite'}[fam];
 if(fl){var lk=document.createElement('link');lk.rel='stylesheet';lk.href='https://fonts.googleapis.com/css2?family='+fl+'&display=swap';document.head.appendChild(lk)}
 var th=document.createElement('link');th.rel='stylesheet';th.href=document.currentScript?document.currentScript.src.replace('math-lab-skin.js','math-lab-themes.css'):'../../assets/math-lab-themes.css';document.head.appendChild(th)}
function init(){
 var top=document.querySelector('.top'),h1=top&&top.querySelector('h1');if(!h1)return;
 if(!h1.querySelector('.ml-ic')){var ic=document.createElement('span');ic.className='ml-ic';ic.setAttribute('aria-hidden','true');ic.textContent=t[0];h1.insertBefore(ic,h1.firstChild)}
 if(TAG[name]&&!top.querySelector('.ml-tag')){var tg=document.createElement('p');tg.className='ml-tag';tg.textContent=TAG[name];top.appendChild(tg)}
 var sc=document.createElement('div');sc.className='ml-score';sc.setAttribute('aria-live','polite');top.appendChild(sc);
 var right=0,streak=0,seen=new WeakSet(),last=0;
 function draw(){sc.innerHTML=right?'<span>⭐ '+right+'</span>'+(streak>=3?'<span class="hot">🔥 '+streak+' in a row</span>':''):''}
 function burst(el){var r=el.getBoundingClientRect(),x=r.left+Math.min(r.width,200)/2,y=r.top+10,E=['⭐','✨','🎉','💫'];
  for(var i=0;i<10;i++){var b=document.createElement('span');b.className='ml-burst';b.textContent=E[i%4];b.style.left=x+'px';b.style.top=y+'px';
   b.style.setProperty('--dx',(Math.random()*240-120)+'px');b.style.setProperty('--dy',(-30-Math.random()*90)+'px');b.style.setProperty('--r',(Math.random()*120-60)+'deg');document.body.appendChild(b);setTimeout(function(n){n.remove()}.bind(null,b),950)}}
 function scan(){
  document.querySelectorAll('.good,.bad').forEach(function(n){
   if(seen.has(n)||n.closest('.top'))return;
   if(!(n.textContent||'').trim()&&!n.querySelector('*'))return;
   seen.add(n);
   if(n.classList.contains('good')){last=Date.now();right++;streak++;draw();burst(n)}else{streak=0;draw()}
  });
  document.querySelectorAll('[role=status]').forEach(function(n){var tx=(n.textContent||'').trim();if(!tx||n.__ml===tx)return;n.__ml=tx;
   if(/^(Yes|Correct|Right|Nice|Great|Exactly|Perfect|Well done)/i.test(tx)){if(Date.now()-last>800){right++;streak++;draw();burst(n)}}else if(/^(Not quite|Close|Check|Try|Hmm|No)/i.test(tx)){streak=0;draw()}});}
 new MutationObserver(scan).observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:['class']});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();

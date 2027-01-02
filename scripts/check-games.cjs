/* Games: rules tests plus checks on every built question bank. Run after scripts/build.py. */
const fs=require('fs'),path=require('path'),assert=require('assert');
const root=path.join(__dirname,'..'),D=path.join(root,'dist');
const rules=(g,name)=>{const s=fs.readFileSync(path.join(root,'site/interactives',g,'index.html'),'utf8');const a=s.indexOf('/* ---- '),b=s.indexOf('window.'+name);assert(a>0&&b>a,g+': rules block missing');const from=s.slice(0,b).lastIndexOf('/* ---- ');
 const w={};new Function('window','G',s.slice(from,s.indexOf(';',b)+1).replace(/^\/\*[\s\S]*?\*\//,''))(w,{shuffle:a=>a.slice()});return w[name]};
const C=rules('game-coast-to-coast','CoastRules');
assert.equal(C.points(0,0),100);assert.equal(C.points(5,1),250);assert.equal(C.points(99,9),250);
for(const n of [3,4]){const x=C.lanes(n,11);assert.equal(x.length,n);assert.equal(x.reduce((a,b)=>a+b),0);x.forEach((v,i)=>{assert.equal(C.nearest(v,x),i);assert.equal(C.nearest(v+5,x),i)})}
const R=rules('game-river-race','RiverRules');
assert.deepEqual(R.round([0,0],[true,false],false,10),[1,0]);
assert.deepEqual(R.round([3,3],[true,false],true,10),[5,2],'white water: +2 / -1');
assert.deepEqual(R.round([0,3],[true,true],false,10),[2,4],'last canoe gets an extra stroke');
assert.deepEqual(R.round([0,1],[false,true],true,10),[0,3],'never below the start');
assert.deepEqual(R.round([9,9],[true,true],true,10),[10,10],'stops at the finish');
assert.deepEqual([1,2,3,4,5,8].map(R.isWhite),[false,false,false,true,false,true]);
assert.equal(C.due([{at:5},{at:3}],3),1,'a missed question comes back when it is due');assert.equal(C.due([{at:5}],4),-1);assert.equal(C.due([],9),-1);
const S=rules('game-badlands-dig','DigRules'),same=a=>a.slice();
assert.deepEqual(S.pay(3,1,[true,true,false],400),[200,400,0]);assert.deepEqual(S.pay(2,0,[false,true],100),[0,50]);assert(S.opens([false,true])&&!S.opens([false,false]));assert.deepEqual(S.best([3,9,9]),[1,2]);assert(S.DAY>=20,'the day is long enough to open every rock');
const B=rules('game-bridge-crew','BridgeRules');{let seed=7,n=0;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
 // read a written length back and compare it with the marks, using whole-number arithmetic only
 const worth=(l,marks,D)=>l.t==='d'?Math.round(+l.v*1000)*D===marks*1000:(l.w*l.d+l.n)*D===marks*l.d;
 for(const kind of ['frac','dec','mix'])for(let tier=1;tier<=5;tier++)for(let i=0;i<400;i++){const q=B.make(kind,tier,rnd),at=kind+tier+' '+JSON.stringify(q);assert(q,at);n++;
  assert.equal(q.placed.reduce((a,b)=>a+b,0)+q.k*q.ans,q.total,at);assert(q.ans>0&&q.ans<2*q.D&&q.total<=2*q.D,at);assert(worth(q.lt,q.total,q.D),'gap label '+at);q.placed.forEach((p,j)=>assert(worth(q.lp[j],p,q.D),'beam label '+at));assert(q.D<=20,at);
  const rd=B.red(q.ans,q.D);assert(worth(rd,q.ans,q.D),at);if(kind==='mix')assert(q.D%4===0&&q.lt.t==='d',at)}
 assert.deepEqual([0,1,2,9].map(B.gold),[3,2,1,1]);assert.equal(B.plan('both',10).length,10);assert.equal(B.plan('frac',8).length,8);assert(n===6000)}
const W=rules('game-wetland-keeper','MarshRules');{const ids=Object.keys(W.SP);let seed=11,n=0;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
 ids.forEach(i=>W.SP[i].e.forEach(f=>assert(W.SP[f],i+' eats unknown '+f)));
 for(let g=0;g<600;g++){let st={w:3,on:[],strip:false,gold:false},used=[];for(let i=0;i<10;i++){const ev=W.choose(st,i,used,true,rnd);assert(W.EV[ev],'event');
  for(let k=0;k<2;k++){const a=['up','down','strip','net',...ids].filter(j=>W.job(st,j)),j=a[Math.floor(rnd()*a.length)],r=W.job(st,j);if(!r.left){st={w:r.w,on:r.on,strip:r.strip,gold:r.gold};if(ids.includes(j))assert(st.on.includes(j))}else assert(!r.on.includes(j))}
  const h=W.happen(st,ev),gone=h.lost.map(l=>l.id);n++;assert.equal(new Set(gone).size,gone.length);assert.deepEqual([...gone,...h.st.on].sort(),[...st.on].sort());
  // whoever is left really can live here, and nobody was removed who still had food, water and no direct hit
  h.st.on.forEach(x=>assert(W.stays(h.st,x),x+' should have gone after '+ev));h.lost.filter(l=>l.why==='food').forEach(l=>assert(W.SP[l.id].e.length&&!W.foods(h.st,l.id).length));
  assert.equal(W.mark(gone,h.lost),3);if(gone.length)assert.equal(W.mark([],h.lost),0);st=h.st;used.push(ev)}}assert(n===6000)}
const Q=rules('game-silk-road-caravan','SilkRules');{let seed=5;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647,gi=Object.keys(Q.GOODS);
 for(let i=0;i<8;i++)for(const a of Q.WEST[i])for(const b of Q.WEST[i+1])assert(Q.road(a,b),'no road '+a+' '+b);
 Object.values(Q.TOWN).forEach(t=>t.sell.forEach(g=>assert(Q.GOODS[g])));
 // silk only gains going west, jade, horses and glass only going east (as in the Roads of Trade lesson)
 for(let c=1;c<=8;c++)assert(Q.price('silk',c)>Q.price('silk',c-1));for(const g of ['jade','horses','glass'])for(let c=0;c<Q.GOODS[g].s;c++)assert(Q.price(g,c)>Q.price(g,c+1));
 for(let d=1;d<40;d++){const w=Q.water(d);assert(w*4>=d&&(w-1)*4<d);assert.equal(Q.trip({silk:5},w,d,false,false,3).lost.length,0);assert.equal(Q.trip({silk:5},w-1,d,false,false,3).lost.length,2);assert.equal(Q.trip({silk:5},w,d,true,true,3).lost.length,0);assert.equal(Q.trip({},0,d,true,false,3).lost.length,0)}
 for(let i=0;i<500;i++){const d=Q.deal(rnd,[],i%2===0,[]);assert(d&&d.o.length===3);const g=d.o.map(o=>o.gain).sort((a,b)=>b-a);assert(g[0]>g[1]+1&&g[1]>g[2],'one clear best');assert.equal(Q.TOWN[d.b].c>Q.TOWN[d.a].c,i%2===0);d.o.forEach(o=>assert.equal(o.gain,Q.price(o.g,Q.TOWN[d.b].c)-Q.price(o.g,Q.TOWN[d.a].c)));
  const best=d.o.findIndex(o=>o.gain===g[0]);assert.equal(Q.earn(d,[best])[0],g[0]);assert(Q.earn(d,[best,best])[0]<g[0])}}
const idx=JSON.parse(fs.readFileSync(path.join(D,'assets/games/index.json')));let total=0;
const subj=new Set(idx.map(i=>i.subject));for(const s of ['math','social','science','la'])assert(subj.has(s),'no games questions for '+s);
for(const i of idx){const b=JSON.parse(fs.readFileSync(path.join(D,'assets/games',i.id+'.json')));assert.equal(b.q.length,i.n);total+=i.n;let short=0;
 for(const [l,q,c,a,x,h] of b.q){const at=i.id+': '+q;assert(l&&q,at);assert(c.length>=3&&c.length<=4,at+' needs 3 or 4 choices');assert(new Set(c.map(s=>s.trim())).size===c.length,at+' repeats a choice');assert(Number.isInteger(a)&&a>=0&&a<c.length,at+' bad answer');assert(!/^Think harder/.test(q),at);assert(h===0||h===1,at);if(q.length<=110&&c.every(s=>s.length<=30))short++}
 assert(short>=8,i.id+': only '+short+' short questions for Coast to Coast');
 const bd=S.board(b.q.map(([l,q,o,a,x,h])=>({l,q,o,a,x,h,u:b.title})),same),used=bd.flatMap(c=>c.q.map(q=>q.q+q.o[q.a]));
 assert(bd.length===5&&bd.every(c=>c.q.length===4),i.id+': too few questions for a Badlands Dig board');assert.equal(new Set(used).size,20,i.id+': a Badlands Dig board repeats a question')}
const PR=rules('game-stop-the-press','PressRules');{const kinds=new Set();for(const st of PR.STORIES){const p=PR.parse(st);assert.equal(st.heads.length,3,st.id);assert(st.heads[0].length<=34&&st.heads[1].length<=34&&st.heads[2].length>=75,st.id+' headline lengths');
 assert.equal(p.s.filter(s=>s.x).length,1,st.id+': one sentence to cut');assert(p.n>=7&&p.n<=8,st.id+': '+p.n+' mistakes');const seen=[];
 p.s.forEach(s=>{assert(s.k.length>2);s.k.forEach(t=>{if(!t.bad){assert(!/[{}|~]/.test(t.x),st.id+' '+t.x);return}seen.push(t.e);kinds.add(t.kind);assert(!s.x,'no mistakes in the sentence that gets cut');assert.equal(new Set([t.bad,t.good,t.alt]).size,3,st.id+' '+t.bad);assert(t.why.length>15)})});
 assert.deepEqual([...seen],seen.map((_,i)=>i));assert.equal(PR.sales(p.n,p.n,true,true),p.n*100+400);assert(PR.sales(p.n-1,p.n,true,true)<PR.sales(p.n,p.n,true,true))}
 assert(kinds.size>=12,'kinds of mistakes: '+kinds.size)}
const PA=rules('game-party-planner','PartyRules');{let seed=9;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
 for(const p of PA.PARTIES){assert.equal(Object.values(p.w).reduce((a,b)=>a+b),p.g,p.name+' wishes');let lo=99,hi=0;for(let k=0;k<200;k++){const q=PA.vary(p,rnd),ev=q.e||undefined,g=p.g+(ev&&ev.t==='guests'?ev.n:0),b=PA.best(q,ev);lo=Math.min(lo,b/g);hi=Math.max(hi,b/g);
   // no random cart that keeps the savings may beat the best plan
   for(let j=0;j<60;j++){const c={};PA.CATS.forEach(x=>c[x]=(q.o[x]||[]).map(()=>Math.floor(rnd()*3)));if(PA.money(q)-PA.spent(q,c)-PA.pay(ev)>=q.keep)assert(PA.tally(q,c,ev).happy<=b,p.name+' best plan beaten')}}
  assert(lo>=.75,p.name+': only '+lo+' can be happy');if(process.env.V)console.log(p.name,lo.toFixed(2),hi.toFixed(2))}
 const o=PA.PARTIES[0];assert.equal(PA.spent(o,{food:[1,0]},{food:[2,0]}),24-6,'returns give half back');const v=PA.PARTIES[2];assert.equal(PA.tally(v,{food:[4,0,0,0],drink:[9],dance:[9],game:[9],craft:[9]}).food,16,'guests who eat no meat need other food');
 for(const p of PA.CLASS){assert.equal(Object.values(p.w).reduce((a,b)=>a+b),p.g);for(const ev of PA.CEV){const r=[];for(let i=0;i<1024;i++){const k={};PA.CATS.forEach((c,j)=>k[c]=Math.floor(i/4**j)%4);for(const y of [false,true]){const t=PA.classTally(p,k,ev,y);if(t.left>=0)r.push([t.score,i])}}r.sort((a,b)=>b[0]-a[0]);const top=r[0][0],n=new Set(r.filter(x=>x[0]>=top-3).map(x=>x[1])).size;assert(top>=p.g*.75&&n>=4,p.name+': needs several good plans');if(process.env.V)console.log(p.name,ev.t,'best',top,'plans within 3:',n)}}}
/* second set: Blackout, Sky Fleet, Lighthouse Keeper, Rescue Robot, Word Forge, Confederation Table */
const seeded=seed=>()=>(seed=(seed*16807)%2147483647)/2147483647;
const GR=rules('game-blackout','GridRules');{const L=GR.LEVELS;assert.equal(L.length,9);
 L.forEach(l=>{const con=Object.keys(GR.MATS).filter(m=>GR.MATS[m].con&&(l.mats||[]).includes(m)),mat={};l.comps.filter(c=>c.t==='gap').forEach((c,i)=>{assert(con.length,l.n);mat[c.id]=con[i%con.length]});
  const wires=l.sol.split(' ').concat(l.lock||[]);wires.forEach(w=>{const [a,b]=w.split('-');assert((l.lock||[]).includes(w)||GR.open(l,a,b),l.n+': no wire can go at '+w)});
  const ok=(src,m)=>{const t=GR.trial(l,{wires,mat:m,src});return t.length===l.tests.length&&t.every(x=>x.ok)};assert(ok(l.pick&&l.pick.ok[0],mat),l.n+': the solution fails');
  if(l.pick)l.pick.o.filter(o=>!l.pick.ok.includes(o)).forEach(o=>{assert(!ok(o,mat),l.n+' '+o);assert(l.pick.why[o],l.n+' '+o)});
  if(Object.keys(mat).length){const bad={};Object.keys(mat).forEach(k=>bad[k]='wood');assert(!ok(l.pick&&l.pick.ok[0],bad),l.n+': wood lets current through')}});
 // series is dimmer than parallel, and a bare loop is a short circuit
 const src={id:'src',t:'src',a:'01',b:'02'},b=(id,a,c)=>({id,t:'bld',a,b:c});
 assert.equal(GR.solve({wires:['01-02'],comps:[src]}).short,true);const se=GR.solve({wires:['01-11','12-02'],comps:[src,b('x','11','21'),b('y','21','12')]});assert.equal(GR.glow(se.lit.x),'dim');assert(Math.abs(se.lit.x-se.lit.y)<1e-6);
 const rnd=seeded(11);for(let h=0;h<3;h++)for(let i=0;i<40;i++){const t=GR.street(h,rnd);assert(t&&t.cuts.length===3,'street '+h);t.cuts.forEach(c=>{const lit=GR.solve({wires:t.wires.filter(w=>w!==c.k),comps:t.comps}).lit;assert.deepEqual([...c.on].sort(),t.ids.filter(k=>GR.glow(lit[k])!=='dark').sort())})}}
const SK=rules('game-sky-fleet','SkyRules');{assert.equal(SK.JOBS.length,8);
 for(const j of SK.JOBS){let win=0,all=0;if(j.k==='plane'){for(let w=0;w<3;w++)for(let e=0;e<3;e++)for(let n=0;n<3;n++)for(let f=0;f<(j.fl?3:1);f++){const p={w,e,n,c:j.c,fl:j.fl,f};all++;if(j.fl&&SK.mass(p)>SK.FLOAT[f].h)continue;if(SK.fly(p,j).end==='home')win++}}
  else for(let w=0;w<3;w++)for(let s=0;s<3;s++){all++;if(SK.sail({w,s,c:j.need[2]},j).end==='home')win++}
  assert(win>0&&win<all,j.n+': '+win+' of '+all+' designs work')}
 for(const r of SK.RACES){const b=SK.best(r);assert(b&&b.c>=3,r.n+' best '+JSON.stringify(b))}
 assert.deepEqual(SK.rank([5,0,7,5,2]),[2,0,3,2,1]);
 // more weight sits lower, more speed gives more lift, thin air gives less
 assert(SK.afloat({w:1,s:1,c:8}).draft>SK.afloat({w:1,s:1,c:3}).draft);const p={w:1,e:1,n:1,c:2};assert(Math.abs(SK.forces(p,80,5,1,true).L/SK.forces(p,40,5,1,true).L-4)<1e-9);assert(SK.vlift(p,.8)>SK.vlift(p,1))}
const LR=rules('game-lighthouse','LightRules');{assert.equal(LR.NIGHTS.length,8);for(const n of LR.NIGHTS)for(const c of n.calls){const a=LR.answer(c);assert(LR.check(c,a).ok,n.n+' '+c.q);
   if(typeof a==='number'){assert(a>=0&&a<=180);if(a!==90)assert(LR.check(c,180-a).why.includes('other scale'));const said=/(\d+)°/.exec(c.q);if(said)assert.equal(c.left?180-a:a,+said[1],c.q)}
   else{assert(a[0]>=0&&a[0]<=10&&a[1]>=0&&a[1]<=6,c.q);if(c.t==='put')assert(c.q.includes(LR.pair(a)),c.q)}
   if(c.t==='tow'){const k=LR.towable(c);assert(k>0&&k<=c.max,c.q);if(c.max>1)assert(k>1,c.q+' is too easy')}}
 const rnd=seeded(7);for(let k=0;k<8;k++)for(let i=0;i<200;i++){const c=LR.round(k,rnd),a=LR.answer(c);if(typeof a==='number')assert(a>0&&a<180);else assert(a[0]>=0&&a[0]<=10&&a[1]>=0&&a[1]<=6,'round '+k);const given=typeof a==='number'&&c.left?180-a:a;assert.equal(LR.points(c,given),c.dbl?6:3);assert.equal(LR.points(c,null),0)}}
const RR=rules('game-rescue-robot','RobotRules');{assert.equal(RR.CAVES.length,12);for(const c of RR.CAVES){const m=RR.parse(c);assert(RR.run(m,c.sol).end.ok,c.n);if(c.max)assert(RR.size(c.sol)<=c.max,c.n+' block limit');if(c.bug)assert(!RR.run(m,c.bug).end.ok,c.n+': the bug does nothing')}
 const rnd=seeded(21);for(let k=0;k<8;k++)for(let i=0;i<25;i++){const o=RR.round(k,rnd);assert(o,'robot round '+k);assert.equal(RR.points(o,o.a),o.dbl?6:3);assert.equal(RR.points(o,''),0);if(o.k==='where')assert.deepEqual(RR.untile(o.a),o.end)}}
const WF=rules('game-word-forge','ForgeRules');{const all=[...WF.DAYS.flatMap(d=>d.o.map(o=>[d,o])),...Object.values(WF.CLASS).flat().map(o=>[null,o])];assert.equal(WF.DAYS.length,8);
 for(const [d,o] of all){assert.equal(WF.make(o),o.word,'spelling of '+o.word);assert(!o.q.toLowerCase().includes(o.word),o.word+' is given away');assert(o.mean);if(d){assert(o.parts.every(p=>d.pool.includes(p)),o.word+' parts');
   if(d.set){assert.equal(o.t.length,o.parts.length-1-o.base);let s=o.parts.slice(0,o.base+1).join('');o.t.forEach((t,k)=>{const c=WF.tools(s,d.set);assert(c.includes(t)&&c.length>1,o.word+' tools');s=WF.weld(s,o.parts[o.base+1+k],t)})}}}
 assert.equal(new Set(WF.MASTER.words).size,WF.MASTER.words.length)}
const TR=rules('game-confederation','TableRules');{const every=(d,p=[])=>p.length===d.cl.length?[p]:d.cl[p.length].o.flatMap((_,k)=>every(d,[...p,k]));assert.equal(TR.DEALS.length,8);
 for(const d of TR.DEALS){d.cl.forEach(c=>{assert.equal(c.o.filter(o=>o.real).length,1,d.name+' '+c.s);c.o.forEach(o=>assert.equal(o.v.length,d.seats.length,d.name+' '+o.t))});d.seats.forEach(k=>assert(TR.SEATS[k]&&d.says[k].length===2,d.name+' '+k));
  // what really happened has to work, and most deals have to fail
  assert(TR.vote(d,TR.history(d)).ok,d.name+': the real deal fails');const a=every(d),w=a.filter(p=>TR.vote(d,p).ok).length;assert(w<=a.length*.26,d.name+': '+w+' of '+a.length+' deals work')}
 const c=TR.CLASS;for(let n=2;n<=6;n++){const d={...c,seats:c.seats.slice(0,n),need:n};assert(every(d).some(p=>TR.vote(d,p).ok),n+' colonies can never all join')}
 assert.equal(TR.count([0,1,1,2],3),1);assert.equal(TR.count([0,1],3),-1);assert.deepEqual(TR.final([3,-1,1,0]),[7,0,5,0])}
const hub=fs.readFileSync(path.join(D,'games/index.html'),'utf8');for(const g of ['game-coast-to-coast','game-river-race','game-badlands-dig','game-bridge-crew','game-wetland-keeper','game-silk-road-caravan','game-stop-the-press','game-party-planner','game-blackout','game-sky-fleet','game-lighthouse','game-rescue-robot','game-word-forge','game-confederation']){assert(hub.includes('interactives/'+g+'/index.html'),g);assert(fs.existsSync(path.join(D,'assets/games/img',g+'.jpg')),g+' picture')}
/* lesson call-outs: every lesson in content/lesson-games.json shows its link, and the game is there */
const LG=JSON.parse(fs.readFileSync(path.join(__dirname,'../content/lesson-games.json')));for(const [f,c] of Object.entries(LG)){const h=fs.readFileSync(path.join(D,f),'utf8');assert(h.includes('class="game-call"')&&h.includes('interactives/'+c.game+'/index.html'),f+': no game call-out');assert(fs.existsSync(path.join(D,'interactives',c.game,'index.html')),c.game);if(c.u)assert(idx.some(i=>i.id===c.u),f+': no questions for '+c.u)}
console.log(`Games OK: rules, ${total} questions in ${idx.length} units, all four subjects`);

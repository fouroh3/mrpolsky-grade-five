/* Grade 5 assessment: unit checkpoints, "I can" self-checks, hub status and the "Keep it fresh" spaced review card.
   Everything is saved on this device only (localStorage). No login, nothing is sent anywhere.
   Keys: g5-checkpoint (best and last result per unit), g5-selfcheck (goal ratings), g5-retrieval-v1 (spaced review boxes per question). */
(() => {
'use strict';
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const store = { get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* private mode */ } } };
const mk = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const keyOf = p => p.replace(/index\.html$/, '').replace(/\.html$/, '');
const ROOT = document.querySelector('meta[name="site-root"]')?.content || '';
const CPKEY = 'g5-checkpoint', FKEY = 'g5-retrieval-v1', SKEY = 'g5-selfcheck';
const stars = (s, t) => (s / t >= 0.9 ? 3 : s / t >= 0.7 ? 2 : 1);
const starStr = n => '★'.repeat(n) + '☆'.repeat(3 - n);
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const LETTER = 'ABCDEFGH';
const banks = new Map();
const loadBank = url => { if (!banks.has(url)) banks.set(url, fetch(url).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })); return banks.get(url); };

/* ---------- spaced review boxes (shared by the checkpoint and the lesson card) ---------- */
const DAYS = [0, 1, 3, 7, 21], DAY = 864e5;
function record(id, ok) {
  const all = store.get(FKEY, {}), r = all[id] || { box: 0, due: 0, seen: 0, right: 0 };
  r.seen++; if (ok) r.right++;
  r.box = ok ? Math.min(4, r.box + 1) : 0;
  r.due = Date.now() + DAYS[r.box] * DAY;
  all[id] = r; store.set(FKEY, all);
}
// Shuffled choices, but keep "all of the above" style choices in order.
const order = it => { const idx = it.c.map((_, i) => i); return /\b(all|both|none) of (the|these)\b/i.test(it.c.join(' ')) ? idx : shuffle(idx); };
function question(it, { onAnswer, retryOnce = false }) {
  const wrap = mk('div', 'cp-q');
  const h = mk('h3', 'cp-question', it.q); h.tabIndex = -1;
  const box = mk('div', 'cp-choices'); box.setAttribute('role', 'group'); box.setAttribute('aria-label', 'Answer choices');
  const fb = mk('div', 'cp-feedback'); fb.setAttribute('role', 'status'); fb.setAttribute('aria-live', 'polite');
  let done = false;
  order(it).forEach(i => {
    const b = mk('button', '', it.c[i]); b.type = 'button';
    b.addEventListener('click', () => {
      if (done) return; done = true;
      const ok = i === it.a;
      $$('button', box).forEach(x => { x.disabled = true; });
      b.classList.add(ok ? 'is-right' : 'is-wrong');
      if (!ok) { const right = $$('button', box).find(x => x.textContent === it.c[it.a]); right?.classList.add('is-right'); }
      fb.textContent = ok ? `✓ Correct! ${it.e}` : `✗ Not this time. ${it.f[i] ? it.f[i] + ' ' : ''}The answer is: ${it.c[it.a]}. ${it.e}`;
      fb.dataset.ok = ok ? '1' : '0';
      onAnswer(ok);
    });
    box.append(b);
  });
  wrap.append(h, box, fb);
  return wrap;
}

/* ---------- hub card: where am I? ---------- */
$$('[data-cp-hub]').forEach(sec => {
  const r = store.get(CPKEY, {})[keyOf(sec.dataset.cpHub)], out = $('.cp-hub-status', sec);
  if (!r || !r.best) { out.textContent = 'You have not tried this one yet. It takes about ten minutes.'; return; }
  const b = r.best;
  out.innerHTML = '';
  out.append(mk('strong', '', `Your best: ${b.score} out of ${b.total} ${starStr(stars(b.score, b.total))}`));
  if (r.last && r.last.missed && r.last.missed.length) out.append(document.createTextNode(` · Last time, ${r.last.missed.length} lesson${r.last.missed.length === 1 ? '' : 's'} to look at again.`));
  sec.classList.add('is-tried');
});

/* ---------- "I can" self-check ---------- */
$$('[data-selfcheck]').forEach(sec => {
  const uid = sec.dataset.selfcheck, all = store.get(SKEY, {}), mine = all[uid] || {};
  $$('li[data-goal]', sec).forEach(li => {
    const n = li.dataset.goal, btns = $$('button[data-rate]', li);
    const paint = () => btns.forEach(b => { const on = String(mine[n]) === b.dataset.rate; b.setAttribute('aria-pressed', on); b.classList.toggle('on', on); });
    btns.forEach(b => b.addEventListener('click', () => { mine[n] = +b.dataset.rate; all[uid] = mine; store.set(SKEY, all); paint(); }));
    paint();
  });
});

/* ---------- print ---------- */
$$('[data-print]').forEach(b => b.addEventListener('click', () => window.print()));

/* ---------- the checkpoint ---------- */
$$('[data-checkpoint]').forEach(async sec => {
  const cfg = JSON.parse(sec.dataset.checkpoint), stage = $('.cp-stage', sec);
  let bank;
  try { bank = await loadBank(cfg.bank); } catch { stage.replaceChildren(mk('p', 'cp-fallback', 'The checkpoint could not load. Check your connection, or print the paper copy below.')); return; }
  const byId = new Map(bank.items.map(i => [i.id, i])), N = cfg.paper.length, key = keyOf(cfg.path);
  const saved = () => store.get(CPKEY, {})[key] || { attempts: 0, lastIds: [] };

  function randomSet(avoid) {
    const core = bank.lessons.map((l, g) => (l.x ? -2 : g)).filter(g => g >= 0 && bank.items.some(i => i.g === g));
    const groups = core.length > N ? (() => { const off = Math.random(), out = []; for (let k = 0; k < N; k++) out.push(core[Math.min(core.length - 1, Math.floor((k + off) * core.length / N))]); return [...new Set(out)]; })() : core;
    const pools = new Map(groups.map(g => [g, shuffle(bank.items.filter(i => i.g === g)).sort((a, b) => (avoid.has(a.id) - avoid.has(b.id)) || ((a.s !== 'p') - (b.s !== 'p')))]));
    const out = [];
    for (let r = 0; out.length < N && r < 6; r++) groups.forEach(g => { const p = pools.get(g); if (out.length < N && p[r]) out.push(p[r]); });
    if (out.length < N) shuffle(bank.items.filter(i => i.g === -1 && !out.includes(i))).slice(0, N - out.length).forEach(i => out.push(i));
    return out.slice(0, N);
  }
  function start() {
    const s = saved();
    const set = s.attempts === 0 ? cfg.paper.map(id => byId.get(id)).filter(Boolean) : randomSet(new Set(s.lastIds));
    run(set);
  }
  function run(set) {
    let n = 0; const results = [];
    const bar = mk('div', 'cp-progress'); bar.setAttribute('role', 'progressbar'); bar.setAttribute('aria-valuemin', 0); bar.setAttribute('aria-valuemax', set.length);
    const fill = mk('span'); bar.append(fill);
    const count = mk('p', 'cp-count');
    const holder = mk('div', 'cp-holder'), next = mk('button', 'primary cp-next', 'Next question →'); next.type = 'button'; next.hidden = true;
    stage.replaceChildren(count, bar, holder, next);
    function show() {
      const it = set[n];
      count.textContent = `Question ${n + 1} of ${set.length}`;
      bar.setAttribute('aria-valuenow', n); fill.style.width = `${(n / set.length) * 100}%`;
      next.hidden = true;
      holder.replaceChildren(question(it, { onAnswer: ok => {
        results.push({ it, ok }); record(it.id, ok);
        next.textContent = n + 1 < set.length ? 'Next question →' : 'See my results →'; next.hidden = false; next.focus();
      } }));
      holder.querySelector('.cp-question').focus({ preventScroll: true });
      if (n > 0 && !reduce) holder.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    }
    next.addEventListener('click', () => { n++; n < set.length ? show() : finish(set, results); });
    show();
  }
  function finish(set, results) {
    const score = results.filter(r => r.ok).length, total = results.length;
    const missedG = [...new Set(results.filter(r => !r.ok).map(r => r.it.g))];
    const all = store.get(CPKEY, {}), prev = all[key] || { attempts: 0 };
    const rec = { attempts: prev.attempts + 1, lastIds: set.map(i => i.id), last: { score, total, at: Date.now(), missed: missedG },
      best: (!prev.best || score / total >= prev.best.score / prev.best.total) ? { score, total, at: Date.now() } : prev.best };
    all[key] = rec; store.set(CPKEY, all);
    const n = stars(score, total);
    const box = mk('div', 'cp-result');
    const top = mk('div', 'cp-score'); top.append(mk('span', 'cp-big', `${score}/${total}`), mk('span', 'cp-stars', starStr(n)));
    top.lastChild.setAttribute('aria-label', `${n} out of 3 stars`);
    box.append(top, mk('p', 'cp-msg', n === 3 ? 'Excellent! You know this unit well.' : n === 2 ? 'Strong work. A little more time on the lessons below and you will have it.' : 'A good start. The lessons below will help. Then try a fresh set.'));
    const byG = new Map(); results.forEach(r => { const o = byG.get(r.it.g) || { ok: 0, bad: 0 }; r.ok ? o.ok++ : o.bad++; byG.set(r.it.g, o); });
    const list = mk('ul', 'cp-lessons'); list.setAttribute('aria-label', 'Results by lesson');
    [...byG.entries()].sort((a, b) => a[0] - b[0]).forEach(([g, o]) => {
      const li = mk('li', o.bad ? 'again' : 'good');
      const l = g >= 0 ? bank.lessons[g] : { t: 'Unit mixed review', p: cfg.path + '#review' };
      const a = mk('a', '', l.t); a.href = ROOT + l.p;
      li.append(mk('span', 'cp-mark', o.bad ? '↺' : '✓'), a, mk('small', '', o.bad ? ` ${o.bad} to look at again` : ' all correct'));
      list.append(li);
    });
    box.append(mk('h3', '', 'Lesson by lesson'), list);
    const row = mk('div', 'cp-actions');
    const again = mk('button', 'primary', 'Try a fresh set of questions'); again.type = 'button'; again.addEventListener('click', () => { start(); sec.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); });
    const show = mk('a', 'text-button', 'Now show it ↓'); show.href = '#show-it';
    row.append(again, show); box.append(row, mk('small', 'cp-saved', 'Your results are saved on this device only. Questions you missed will come back in the “Keep it fresh” review in the lessons.'));
    stage.replaceChildren(box);
    box.setAttribute('tabindex', '-1'); box.focus({ preventScroll: true });
    if (!reduce) box.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
  }
  start();
});

/* ---------- "Keep it fresh": spaced review in lessons ---------- */
$$('[data-retrieve]').forEach(async sec => {
  const cfg = JSON.parse(sec.dataset.retrieve), body = $('.cp-fresh-body', sec);
  let bank;
  try { bank = await loadBank(cfg.bank); } catch { sec.hidden = true; return; }
  const cur = bank.lessons.findIndex(l => l.p === cfg.lesson);
  const pool = bank.items.filter(i => i.g === -1 ? false : i.g <= cur && i.g >= 0 && !(bank.lessons[i.g].x && i.g !== cur));
  if (cur < 0 || pool.length < 4) { sec.hidden = true; return; }
  const SETLEN = 5;

  function choose() {
    const recs = store.get(FKEY, {}), now = Date.now();
    const scored = pool.map(i => {
      const r = recs[i.id], here = i.g === cur;
      let s;
      if (!r) s = (here ? 100 : 40) + (i.s === 'p' ? 3 : 0);
      else if (r.box === 0) s = 120;
      else if (r.due <= now) s = 80 + (here ? 10 : 0) + Math.min(20, (now - r.due) / DAY);
      else s = 5;
      return { i, s: s + Math.random() * 8 };
    }).sort((a, b) => b.s - a.s);
    const out = [];
    scored.forEach(x => { if (out.length < SETLEN && !(x.i.g === cur && out.filter(o => o.g === cur).length >= 3 && scored.some(y => y.i.g < cur && !out.includes(y.i) && y.s >= 40))) out.push(x.i); });
    scored.forEach(x => { if (out.length < SETLEN && !out.includes(x.i)) out.push(x.i); });
    return out.slice(0, SETLEN).sort((a, b) => a.g - b.g);
  }
  function mastered() { const recs = store.get(FKEY, {}); return pool.filter(i => recs[i.id] && recs[i.id].box >= 3).length; }
  function meter() {
    const m = mastered(), wrap = mk('div', 'cp-meter');
    const bar = mk('div', 'cp-progress'); bar.setAttribute('role', 'progressbar'); bar.setAttribute('aria-valuemin', 0); bar.setAttribute('aria-valuemax', pool.length); bar.setAttribute('aria-valuenow', m); bar.setAttribute('aria-label', 'Questions you know well');
    const f = mk('span'); f.style.width = `${(m / pool.length) * 100}%`; bar.append(f);
    wrap.append(mk('small', '', `You know ${m} of ${pool.length} questions from this lesson and the ones before it, well enough that they come back less often.`), bar);
    return wrap;
  }
  function run() {
    const set = choose(); let n = 0, right = 0;
    const count = mk('p', 'cp-count'), holder = mk('div', 'cp-holder'), next = mk('button', 'primary cp-next', 'Next →'); next.type = 'button'; next.hidden = true;
    body.replaceChildren(count, holder, next);
    function show() {
      const it = set[n];
      const from = it.g === cur ? 'From this lesson' : `From earlier: ${bank.lessons[it.g].t}`;
      count.textContent = `${n + 1} of ${set.length} · ${from}`;
      next.hidden = true;
      holder.replaceChildren(question(it, { onAnswer: ok => { record(it.id, ok); if (ok) right++; next.textContent = n + 1 < set.length ? 'Next →' : 'Finish'; next.hidden = false; next.focus(); } }));
    }
    next.addEventListener('click', () => { n++; n < set.length ? show() : done(); });
    function done() {
      const box = mk('div', 'cp-result'); box.tabIndex = -1;
      box.append(mk('p', 'cp-msg', right === set.length ? `All ${set.length} right! Those will come back later.` : `${right} of ${set.length} right the first time. The ones you missed will come back soon.`), meter());
      const again = mk('button', 'primary', 'Another set'); again.type = 'button'; again.addEventListener('click', run);
      box.append(again);
      body.replaceChildren(box); box.focus({ preventScroll: true });
    }
    show();
  }
  run();
});
})();

/* Site search. Free, static and in the browser: reads search-index.json (titles, headings, words, people,
   interactives) and search-text.json (lesson text for snippets). Forgiving: ignores plurals and accents,
   matches word starts, forgives small typos and suggests "Did you mean...". Nothing typed is ever sent anywhere. */
'use strict';
(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const ROOT = document.querySelector('meta[name="site-root"]')?.content || '';
const dialog = $('#search-dialog'); if (!dialog) return;
const input = $('#sx-q'), list = $('#sx-results'), note = $('#sx-note'), chipsBox = $('#sx-chips'), body = $('.sx-body', dialog);
const SUBJECTS = ['All', 'Math', 'Social Studies', 'Science', 'Language Arts'], SHORT = {'Social Studies': 'Social'};
const ICON = {Lesson: '📘', Unit: '🗂️', Word: 'Aa', Person: '💬', Activity: '🎮', Page: '📄', Subject: '🗂️'};
const LABEL = {Lesson: 'Lesson', Unit: 'Unit', Word: 'Word', Person: 'Meet', Activity: 'Try it', Page: 'Page', Subject: 'Subject'};
const TRY = ['Regions of Canada', 'fractions', 'Hatchet', 'Ancient Egypt', 'treaties', 'grammar', 'matter', 'place value'];
let data, texts, vocab, subject = 'All', shown = 8, last = [], loading;

const store = {get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} }};
const norm = s => (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[’']/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
const stem = w => w.length > 4 && w.endsWith('ies') ? w.slice(0, -3) + 'y' : w.length > 3 && w.endsWith('s') && !w.endsWith('ss') ? w.slice(0, -1) : w;
const STOP = new Set('a an the of to and in on for is are was be do does did how what why who where when can i me my we you it this that with about'.split(' '));
const toks = (s, keep) => { const all = norm(s).split(' ').filter(Boolean), t = keep ? all : all.filter(w => !STOP.has(w)); return (t.length ? t : all).map(stem); };
function dist(a, b, max) {            // edit distance (a swap of two letters counts as one), early exit
  if (Math.abs(a.length - b.length) > max) return max + 1;
  let p2 = null, prev = Array.from({length: b.length + 1}, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    const cur = [i]; let min = i;
    for (let j = 1; j <= b.length; j++) {
      cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      if (p2 && i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) cur[j] = Math.min(cur[j], p2[j - 2] + 1);
      min = Math.min(min, cur[j]);
    }
    if (min > max) return max + 1; p2 = prev; prev = cur;
  }
  return prev[b.length];
}
/* how well does query word q match any word in set (a Set of stems)? 1 exact, .8 starts-with, .55 typo, 0 none */
function fit(q, set) {
  if (set.has(q)) return 1;
  let best = 0; const max = q.length >= 6 ? 2 : q.length >= 4 ? 1 : 0;
  for (const w of set) {
    if (q.length >= 2 && w.startsWith(q)) { best = Math.max(best, .8); continue; }
    if (max && w[0] === q[0] && dist(q, w, max) <= max) best = Math.max(best, .55);
  }
  return best;
}
const load = () => loading ??= fetch(ROOT + 'search-index.json').then(r => { if (!r.ok) throw 0; return r.json(); }).then(d => {
  data = d; vocab = new Set();
  for (const x of d) {
    x.T = new Set(toks(x.t)); x.D = new Set(toks(x.d)); x.U = new Set(toks((x.u || '') + ' ' + (x.s || '')));
    x.H = new Set(toks((x.h || []).map(h => h[1]).join(' '))); x.pT = new Set(toks(x.pt || ''));
    for (const w of x.T) if (w.length > 3) vocab.add(w);
  }
  fetch(ROOT + 'search-text.json').then(r => r.json()).then(t => { texts = t; for (const x of data) if (t[x.p]) x.X = new Set(toks(t[x.p])); if (input.value) run(); }).catch(() => {});
});

function scoreOf(x, qs) {
  let total = 0, hit = 0, hh = 0, minq = 1;
  for (const q of qs) {
    const f = [[fit(q, x.T), x.k === 'Word' || x.k === 'Person' ? 14 : 10], [fit(q, x.pT), 2], [fit(q, x.U), 3], [fit(q, x.H), 5], [fit(q, x.D), 3], [x.X ? fit(q, x.X) : 0, 1.4]];
    let best = 0, via = -1, bq = 0;
    f.forEach(([m, w], i) => { if (m * w > best) { best = m * w; via = i; } if (m > bq) bq = m; });
    if (!best) continue;
    hit++; total += best; minq = Math.min(minq, bq); if (via === 3) hh++;
  }
  return {total, hit, hh, minq};
}
function search(raw) {
  const qs = toks(raw); if (!qs.length) return [];
  let out = [];
  for (const x of data) {
    if (subject !== 'All' && x.s !== subject && x.k !== 'Page') continue;
    if (subject !== 'All' && x.k === 'Page') continue;
    const r = scoreOf(x, qs); if (r.hit < qs.length) continue;
    let s = r.total + (x.k === 'Unit' ? 5 : x.k === 'Lesson' ? 3 : x.k === 'Subject' ? 4 : 0);
    const nt = norm(x.t), nq = norm(raw);
    if (nt === nq) s += 14; else if (nt.startsWith(nq)) s += 6; else if (nt.includes(nq)) s += 3;
    out.push({x, s, hh: r.hh, minq: r.minq});
  }
  // If anything matches every word properly, leave out the loose typo matches.
  if (out.some(o => o.minq >= .8)) out = out.filter(o => o.minq >= .8);
  out.sort((a, b) => b.s - a.s);
  // A word or person row that sits on a lesson we already list adds little, so push those down a little.
  return out;
}
function suggest(raw) {
  const qs = norm(raw).split(' ').filter(w => w.length > 3); let fixed = false;
  const words = norm(raw).split(' ').map(w => {
    if (w.length < 4 || vocab.has(stem(w))) return w;
    let best = null, bd = 9; const max = w.length >= 6 ? 2 : 1;
    for (const v of vocab) { const d = dist(stem(w), v, max); if (d <= max && d < bd) { bd = d; best = v; } }
    if (best) { fixed = true; return best; } return w;
  });
  return fixed ? words.join(' ') : '';
}
const esc = s => s.replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
function mark(text, qs) {
  if (!qs.length) return esc(text);
  const re = new RegExp('(^|[^\\p{L}\\p{N}])((?:' + qs.map(q => q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).sort((a, b) => b.length - a.length).join('|') + ')[\\p{L}\\p{N}]*)', 'giu');
  return esc(text).replace(re, '$1<mark>$2</mark>');
}
function snippet(x, qs, raw) {
  if (x.k === 'Word' || x.k === 'Person' || x.k === 'Activity') return x.d;
  const t = texts?.[x.p]; const dflt = x.d;
  if (!t) return dflt;
  const low = t.toLowerCase(); let at = -1;
  for (const q of qs) { const i = low.indexOf(q.slice(0, Math.max(3, q.length - 1))); if (i >= 0 && (at < 0 || i < at)) at = i; }
  if (at < 0) return dflt;
  const a = Math.max(0, at - 50); let s = t.slice(a, a + 150);
  if (a > 0) s = '…' + s.replace(/^\S*\s/, ''); if (a + 150 < t.length) s = s.replace(/\s\S*$/, '') + '…';
  return s;
}
function row(r, qs, raw) {
  const x = r.x, sec = r.hh && x.h ? x.h.find(h => qs.some(q => norm(h[1]).includes(q.slice(0, 4)))) : null;
  const href = ROOT + (sec && sec[0] && !x.p.includes('#') ? x.p + '#' + sec[0] : x.p);
  const where = [x.s, x.u && x.u !== x.t ? x.u : '', x.k === 'Lesson' || x.k === 'Unit' ? '' : x.pt].filter(Boolean).join(' › ');
  const snip = sec ? 'In “' + sec[1] + '”' : snippet(x, qs, raw);
  const li = document.createElement('li'); li.className = 'sx-item sx-k-' + x.k;
  li.innerHTML = `<a href="${esc(href)}"><span class="sx-ico" aria-hidden="true">${ICON[x.k] || '📄'}</span><span class="sx-title">${mark(x.t, qs)}</span>`
    + `<span class="sx-where"><b>${LABEL[x.k] || ''}</b>${esc(where)}</span><span class="sx-snip">${mark(snip || '', qs)}</span></a>`;
  li.firstChild.addEventListener('click', e => {
    remember(raw);
    // A result on the page you are already reading would otherwise do nothing behind the open sheet: close it and scroll there.
    const u = new URL(e.currentTarget.href, location.href);
    if (u.pathname === location.pathname && u.search === location.search) {
      e.preventDefault(); dialog.close();
      const t = u.hash && document.getElementById(decodeURIComponent(u.hash.slice(1)));
      if (u.hash) history.replaceState(null, '', u.hash);
      if (t) { let d = t; while (d) { if (d.tagName === 'DETAILS') d.open = true; d = d.parentElement; } setTimeout(() => t.scrollIntoView({block: 'start'}), 30); }
      else window.scrollTo({top: 0, behavior: 'smooth'});
    }
  });
  return li;
}
function remember(q) { q = q.trim(); if (q.length < 2) return; store.set('g5-recent-search', [q, ...store.get('g5-recent-search', []).filter(r => r !== q)].slice(0, 5)); }
function try_(label, items) {
  const wrap = document.createElement('div'); wrap.innerHTML = `<p class="sx-h">${label}</p><div class="sx-try"></div>`;
  items.forEach(t => { const b = document.createElement('button'); b.type = 'button'; b.textContent = t; b.addEventListener('click', () => { input.value = t; run(); input.focus(); }); $('.sx-try', wrap).append(b); });
  return wrap;
}
function home() {
  list.replaceChildren(); note.innerHTML = ''; $('.sx-clear').hidden = true;
  const rec = store.get('g5-recent-search', []);
  if (rec.length) list.append(try_('Recent searches', rec));
  list.append(try_('Try searching for', TRY));
  const w = document.createElement('div'); w.innerHTML = '<p class="sx-h">Or browse</p><div class="sx-try"></div>';
  [['Math', 'math.html'], ['Social Studies', 'social-studies.html'], ['Science', 'science.html'], ['Language Arts', 'languagearts.html'], ['Start here', 'start-here.html'], ['Parents and teachers', 'grown-ups.html']]
    .forEach(([t, h]) => { const a = document.createElement('a'); a.href = ROOT + h; a.textContent = t; $('.sx-try', w).append(a); });
  list.append(w);
}
async function run() {
  const raw = input.value; $('.sx-clear').hidden = !raw;
  if (!raw.trim()) { shown = 8; return home(); }
  try { await load(); } catch { list.replaceChildren(); note.textContent = 'Search could not load. Use the menu to browse instead.'; return; }
  const qs = toks(raw); const res = search(raw); last = res;
  list.replaceChildren(); note.replaceChildren();
  const fix = res.length < 3 ? suggest(raw) : '';
  if (fix && fix !== norm(raw)) { note.append('Did you mean '); const b = document.createElement('button'); b.textContent = fix; b.type = 'button'; b.onclick = () => { input.value = fix; run(); }; note.append(b, '?'); }
  else note.textContent = res.length ? `${res.length} ${res.length === 1 ? 'result' : 'results'}` + (subject !== 'All' ? ' in ' + subject : '') : '';
  if (!res.length) {
    const p = document.createElement('p'); p.className = 'sx-note'; p.textContent = 'Nothing found yet. Try a shorter or simpler word, or pick one of these.'; list.append(p, try_('Try searching for', TRY.slice(0, 5)));
    return;
  }
  const ul = document.createElement('ul'); ul.className = 'sx-list'; res.slice(0, shown).forEach(r => ul.append(row(r, qs, raw))); list.append(ul);
  if (res.length > shown) { const m = document.createElement('button'); m.className = 'sx-more'; m.type = 'button'; m.textContent = `Show ${Math.min(10, res.length - shown)} more`; m.onclick = () => { shown += 10; run(); }; list.append(m); }
}
/* chips */
SUBJECTS.forEach(s => { const b = document.createElement('button'); b.type = 'button'; b.className = 'sx-chip'; b.textContent = SHORT[s] || s; b.setAttribute('aria-pressed', String(s === subject));
  b.addEventListener('click', () => { subject = s; shown = 8; $$('.sx-chip').forEach(c => c.setAttribute('aria-pressed', String(c === b))); run(); input.focus(); }); chipsBox.append(b); });
function open(q) { if (!dialog.open) dialog.showModal(); input.value = q || ''; shown = 8; run(); input.focus(); input.select(); load().catch(() => {}); }
$$('[data-open-search]').forEach(b => b.addEventListener('click', () => open()));
$('.sx-close', dialog).addEventListener('click', () => dialog.close());
$('.sx-clear', dialog).addEventListener('click', () => { input.value = ''; shown = 8; run(); input.focus(); });
dialog.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
let t; input.addEventListener('input', () => { clearTimeout(t); t = setTimeout(() => { shown = 8; run(); }, 90); });
$('#sx-form').addEventListener('submit', e => { e.preventDefault(); $('.sx-item a', list)?.click(); });
dialog.addEventListener('keydown', e => {
  if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
  const items = [input, ...$$('.sx-item a', list)], i = items.indexOf(document.activeElement); e.preventDefault();
  items[(i + (e.key === 'ArrowDown' ? 1 : items.length - 1)) % items.length].focus();
});
document.addEventListener('keydown', e => {
  const typing = (t => t && (/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) || t.isContentEditable))(document.activeElement);
  if (((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') || (e.key === '/' && !typing && !e.ctrlKey && !e.metaKey && !e.altKey && !dialog.open)) { e.preventDefault(); open(); }
});
const qp = new URLSearchParams(location.search).get('q'); if (qp) open(qp);
window.g5Search = {open};
})();

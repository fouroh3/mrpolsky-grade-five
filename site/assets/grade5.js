/* Grade 5 site behaviour: theme, search, lesson picker, videos, quizzes,
   worked examples, guided practice and the place value explorer.
   No answers or form values are ever sent anywhere. */
'use strict';
(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const ROOT = document.querySelector('meta[name="site-root"]')?.content || '';
const store = {get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } },
               set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* private mode */ } }};

/* Theme (shared key with the Grade 8 site) */
function theme(dark) {
  document.documentElement.classList.toggle('dark', dark);
  const b = $('#theme-toggle'); b?.setAttribute('aria-pressed', String(dark));
  b?.setAttribute('aria-label', `Switch to ${dark ? 'light' : 'dark'} theme`);
}
theme(store.get('polsky-theme', false));
$('#theme-toggle')?.addEventListener('click', () => { const d = !document.documentElement.classList.contains('dark'); theme(d); store.set('polsky-theme', d); });

/* Search */
const dialog = $('#search-dialog'); let index;
async function search(q) {
  const box = $('#search-results'); box.replaceChildren();
  const quick = $('.search-quick'); if (quick) quick.hidden = !!q.trim();
  const msg = t => { const p = document.createElement('p'); p.className = 'muted'; p.textContent = t; box.append(p); };
  if (!q.trim()) return msg('Search lessons and units.');
  try {
    index ??= await fetch(ROOT + 'search-index.json').then(r => { if (!r.ok) throw Error(); return r.json(); });
    const terms = q.toLowerCase().trim().split(/\s+/);
    const score = x => {
      const t = x.title.toLowerCase(), u = (x.unit || '').toLowerCase(), w = (x.terms || '').toLowerCase(), d = x.description.toLowerCase(), hay = `${t} ${u} ${w} ${d} ${(x.subject || '').toLowerCase()}`;
      if (!terms.every(k => hay.includes(k))) return 0;
      let n = 1;
      for (const k of terms) { if (t.includes(k)) n += 6; if (t.startsWith(k)) n += 2; if (w.includes(k)) n += 4; if (u.includes(k)) n += 2; if (d.includes(k)) n += 1; }
      return n + (x.kind === 'Unit' ? 3 : 0);
    };
    const hits = index.map(x => [score(x), x]).filter(h => h[0]).sort((a, b) => b[0] - a[0]).slice(0, 15).map(h => h[1]);
    msg(hits.length ? `${hits.length} matching ${hits.length === 1 ? 'result' : 'results'}` : 'Nothing yet. Try “regions”, “Arctic” or “place value”.');
    for (const x of hits) {
      const a = document.createElement('a'); a.className = 'result'; a.href = ROOT + x.path;
      const k = document.createElement('span'); k.className = 'result-kind'; k.textContent = [x.subject, x.kind === 'Lesson' || x.kind === 'Unit' ? x.kind : ''].filter(Boolean).join(' · ') || 'Page';
      const s = document.createElement('strong'), m = document.createElement('small'); s.textContent = x.title; m.textContent = (x.unit && x.kind === 'Lesson' ? x.unit + ' — ' : '') + x.description;
      a.append(k, s, m); box.append(a);
    }
  } catch { box.textContent = 'Search could not load. Use the menu to browse instead.'; }
}
$$('[data-open-search]').forEach(b => b.addEventListener('click', () => { dialog.showModal(); $('#dialog-query').value = ''; search(''); $('#dialog-query').focus(); }));
$('[data-close-dialog]')?.addEventListener('click', () => dialog.close());
dialog?.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
$('#dialog-search')?.addEventListener('submit', e => { e.preventDefault(); search($('#dialog-query').value); });
$('#dialog-query')?.addEventListener('input', e => search(e.target.value));
// Arrow keys move through results; "/" opens search from anywhere (when not typing).
dialog?.addEventListener('keydown', e => {
  if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
  const items = [$('#dialog-query'), ...$$('#search-results a.result')], i = items.indexOf(document.activeElement);
  if (items.length < 2) return; e.preventDefault();
  items[(i + (e.key === 'ArrowDown' ? 1 : items.length - 1)) % items.length].focus();
});
document.addEventListener('keydown', e => {
  if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey || dialog?.open) return;
  const t = document.activeElement; if (t && (/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) || t.isContentEditable)) return;
  e.preventDefault(); $('[data-open-search]')?.click();
});

/* Mobile lesson picker */
$$('[data-lesson-picker]').forEach(s => s.addEventListener('change', () => { location.href = s.value; }));

/* Videos load only when a student presses play (faster pages, no tracking until then) */
// Inside the private Claude preview (a sandboxed frame) YouTube cannot embed, so videos open in a new tab there.
const REVIEW = window.self !== window.top && !!document.querySelector('meta[name="g5-mode"][content="review"]');
$$('.video-frame img').forEach(img => img.addEventListener('error', () => img.remove()));
// The real player is placed in the frame at page load: lazy, and it never autoplays.
$$('.video-frame').forEach(f => {
  const btn = f.querySelector('.video-play');
  if (!btn) return;
  if (REVIEW) { btn.addEventListener('click', () => window.open(`https://www.youtube.com/watch?v=${encodeURIComponent(f.dataset.youtube)}`, '_blank', 'noopener')); return; }
  const i = document.createElement('iframe');
  i.src = `https://www.youtube-nocookie.com/embed/${encodeURIComponent(f.dataset.youtube)}?rel=0&playsinline=1`;
  i.title = f.dataset.title; i.loading = 'lazy'; i.width = '100%'; i.height = '100%';
  i.allow = 'accelerometer; encrypted-media; picture-in-picture; fullscreen'; i.allowFullscreen = true;
  f.replaceChildren(i);
});

/* Worked examples / Look closer: reveal one step (clue) at a time, with a progress strip and a "locked" slot so the card never looks empty */
$$('.worked-card').forEach(card => {
  const steps = $$('li', card), total = steps.length; steps.forEach((li, n) => { if (n) li.hidden = true; });
  const next = $('[data-next-step]', card), all = $('[data-all-steps]', card), clue = /clue/.test(next?.textContent || '');
  const word = clue ? 'Clue' : 'Step';
  if (total < 2) { $('.worked-actions', card)?.remove(); return; }
  const bar = document.createElement('div'); bar.className = 'worked-progress';
  bar.innerHTML = '<span class="wp-label"></span><span class="wp-dots" aria-hidden="true">' + steps.map(() => '<i></i>').join('') + '</span>';
  const lock = document.createElement('button'); lock.type = 'button'; lock.className = 'worked-locked';
  $('.worked-steps', card).before(bar); $('.worked-steps', card).after(lock);
  const render = () => {
    const shown = steps.filter(li => !li.hidden).length, left = total - shown;
    $('.wp-label', bar).textContent = `${word} ${shown} of ${total}`;
    $$('i', bar).forEach((d, n) => d.classList.toggle('on', n < shown));
    lock.hidden = !left; lock.textContent = left ? `🔒 ${left} more ${word.toLowerCase()}${left > 1 ? 's' : ''} to uncover. Tap to reveal ${word.toLowerCase()} ${shown + 1}.` : '';
    if (!left) { next.disabled = true; next.textContent = clue ? 'All clues shown' : 'All steps shown'; }
  };
  const step = () => { const h = steps.find(li => li.hidden); if (h) h.hidden = false; render(); };
  next?.addEventListener('click', step); lock.addEventListener('click', step);
  all?.addEventListener('click', () => { steps.forEach(li => li.hidden = false); render(); });
  render();
});

/* Guided practice */
const norm = s => String(s).toLowerCase().replace(/[\s,]/g, '').replace(/^\+/, '').replace(/\.0+$/, '').replace(/(\.\d*?)0+$/, '$1');
$$('.guided-step').forEach(form => {
  const d = JSON.parse(form.dataset.guided), fb = $('.guided-feedback', form), input = $('input', form);
  form.addEventListener('submit', e => {
    e.preventDefault();
    const ok = d.answers.some(a => norm(a) === norm(input.value));
    fb.textContent = ok ? `✓ Yes! ${d.explain}` : 'Not quite. Check your thinking, or press Hint.';
    form.classList.toggle('is-done', ok);
  });
  $('[data-guided-hint]', form)?.addEventListener('click', () => { fb.textContent = 'Hint: ' + d.hint; });
});

/* Quizzes: one question at a time, explanations for every answer */
$$('[data-quiz]').forEach(sec => {
  const qs = JSON.parse($('.quiz-data', sec).textContent);
  let n = 0, score = 0;
  const q = $('.quiz-question', sec), box = $('.quiz-choices', sec), fb = $('.quiz-feedback', sec);
  const next = $('.quiz-next', sec), again = $('.quiz-restart', sec), count = $('.quiz-count', sec), sc = $('.quiz-score', sec);
  function show() {
    const item = qs[n];
    count.textContent = `Question ${n + 1} of ${qs.length}`; sc.textContent = `Score: ${score}`;
    q.textContent = item.q; fb.textContent = ''; next.hidden = true; box.replaceChildren();
    // Shuffle the order each time, so the right answer isn't always in the same spot.
    // `i` stays the ORIGINAL index, so item.answer and item.feedback[i] still line up.
    const order = item.choices.map((_, i) => i);
    if (!/\b(all|both|none) of (the|these)\b/i.test(item.choices.join(' '))) {
      for (let k = order.length - 1; k > 0; k--) { const j = Math.floor(Math.random() * (k + 1)); [order[k], order[j]] = [order[j], order[k]]; }
    }
    order.forEach(i => {
      const b = document.createElement('button'); b.type = 'button'; b.textContent = item.choices[i];
      b.addEventListener('click', () => answer(i, b)); box.append(b);
    });
  }
  function answer(i, btn) {
    const item = qs[n], right = i === item.answer;
    if (right) {
      $$('button', box).forEach(b => b.disabled = true); btn.classList.add('is-right');
      if (!box.dataset.missed) score++;
      fb.textContent = '✓ Correct! ' + item.explain;
      sc.textContent = `Score: ${score}`;
      if (n + 1 < qs.length) { next.hidden = false; next.focus(); }
      else { fb.textContent += ` You finished with ${score} out of ${qs.length} on the first try.`; again.hidden = false;
        sec.dispatchEvent(new CustomEvent('g5:quiz-done', {bubbles: true, detail: {score, total: qs.length, kind: sec.dataset.quizKind || sec.id}})); }
      delete box.dataset.missed;
    } else {
      btn.classList.add('is-wrong'); btn.disabled = true; box.dataset.missed = '1';
      fb.textContent = '✗ Not quite. ' + ((item.feedback && item.feedback[i]) || 'Look back at the lesson and try another answer.');
    }
  }
  next.addEventListener('click', () => { n++; show(); q.focus?.(); });
  again.addEventListener('click', () => { n = 0; score = 0; again.hidden = true; show(); });
  show();
});

/* Place value explorer */
const PLACES = [
  {name: 'Millions', v: 1e6}, {name: 'Hundred thousands', v: 1e5}, {name: 'Ten thousands', v: 1e4}, {name: 'Thousands', v: 1e3},
  {name: 'Hundreds', v: 100}, {name: 'Tens', v: 10}, {name: 'Ones', v: 1},
  {name: 'Tenths', v: 0.1, dec: 1}, {name: 'Hundredths', v: 0.01, dec: 2}, {name: 'Thousandths', v: 0.001, dec: 3}];
const ONES = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
const TENS = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
function under1000(n) {
  const h = Math.floor(n / 100), r = n % 100, parts = [];
  if (h) parts.push(ONES[h] + ' hundred');
  if (r) parts.push(r < 20 ? ONES[r] : TENS[Math.floor(r / 10)] + (r % 10 ? '-' + ONES[r % 10] : ''));
  return parts.join(' ');
}
function wholeWords(n) {
  if (n === 0) return 'zero';
  const m = Math.floor(n / 1e6), t = Math.floor(n / 1000) % 1000, r = n % 1000, parts = [];
  if (m) parts.push(under1000(m) + ' million'); if (t) parts.push(under1000(t) + ' thousand'); if (r) parts.push(under1000(r));
  return parts.join(' ');
}
// Exported for the automated checks.
window.G5 = {wholeWords, under1000};
$$('[data-pv-explorer]').forEach(root => {
  const cfg = JSON.parse(root.dataset.pvExplorer || '{}');
  const places = PLACES.filter(p => p.v <= (cfg.max ?? 1e6) && (!p.dec || p.dec <= (cfg.decimals ?? 0)));
  let digits = (cfg.start || []).slice(0, places.length);
  while (digits.length < places.length) digits.push(0);
  const chart = $('.pv-chart', root);
  const cols = [];
  places.forEach((p, i) => {
    if (p.dec === 1) { const pt = document.createElement('div'); pt.className = 'pv-col is-point'; pt.textContent = '.'; pt.setAttribute('aria-hidden', 'true'); chart.append(pt); }
    const col = document.createElement('div'); col.className = 'pv-col';
    col.innerHTML = `<h4>${p.name}</h4><button type="button" aria-label="Add one ${p.name.toLowerCase().replace(/s$/, '')}">+</button><span class="pv-digit"></span><button type="button" aria-label="Take away one ${p.name.toLowerCase().replace(/s$/, '')}">−</button><span class="pv-value"></span>`;
    const [up, down] = $$('button', col);
    up.addEventListener('click', () => { digits[i] = (digits[i] + 1) % 10; render(`${p.name}: ${digits[i]}`); });
    down.addEventListener('click', () => { digits[i] = (digits[i] + 9) % 10; render(`${p.name}: ${digits[i]}`); });
    chart.append(col); cols.push(col);
  });
  chart.style.setProperty('--cols', places.length + (places.some(p => p.dec) ? 1 : 0));
  function fmtValue(p, d) {
    if (!d) return '';
    if (!p.dec) return (d * p.v).toLocaleString('en-CA');
    return (d * p.v).toFixed(p.dec);
  }
  function render(say) {
    const whole = places.reduce((s, p, i) => s + (p.dec ? 0 : digits[i] * p.v), 0);
    const decDigits = places.map((p, i) => p.dec ? digits[i] : null).filter(d => d !== null);
    let decStr = decDigits.join('').replace(/0+$/, '');
    const shown = whole.toLocaleString('en-CA').replace(/,/g, ' ') + (decDigits.length ? '.' + decDigits.join('') : '');
    $('.pv-number', root).textContent = shown;
    places.forEach((p, i) => { $('.pv-digit', cols[i]).textContent = digits[i]; $('.pv-value', cols[i]).textContent = fmtValue(p, digits[i]); });
    const terms = places.map((p, i) => fmtValue(p, digits[i]).replace(/,/g, ' ')).filter(Boolean);
    $('.pv-expanded', root).textContent = terms.length ? terms.join(' + ') : '0';
    let words = wholeWords(whole);
    if (decStr) {
      const unit = ['', 'tenths', 'hundredths', 'thousandths'][decStr.length];
      const decWords = wholeWords(parseInt(decStr, 10)) + ' ' + (decStr === '1' ? 'tenth' : parseInt(decStr, 10) === 1 ? unit.slice(0, -1) : unit);
      words = whole ? `${words} and ${decWords}` : decWords;
    }
    $('.pv-words', root).textContent = words;
    if (say) $('.pv-number', root).setAttribute('aria-label', `${say}. The number is ${words}.`);
  }
  $('[data-pv-random]', root)?.addEventListener('click', () => { digits = digits.map(() => Math.floor(Math.random() * 10)); digits[0] = 1 + Math.floor(Math.random() * 9); render('New number'); });
  $('[data-pv-clear]', root)?.addEventListener('click', () => { digits = digits.map(() => 0); render('Cleared'); });
  render();
});

/* Regions hub explorer: tapping a region (map or chip) shows its snapshot; the card links into the lesson */
$$('[data-region-explorer]').forEach(rx => {
  rx.dataset.ready = '';
  const show = r => {
    $$('[data-card]', rx).forEach(c => { c.hidden = c.dataset.card !== r; });
    $$('.region-link', rx).forEach(a => a.classList.toggle('is-on', a.dataset.region === r));
    $$('.rx-chip', rx).forEach(a => a.setAttribute('aria-current', a.dataset.region === r ? 'true' : 'false'));
  };
  $$('.region-link, .rx-chip', rx).forEach(a => a.addEventListener('click', ev => {
    const card = $('[data-card="' + a.dataset.region + '"]', rx);
    if (card && card.hidden) { ev.preventDefault(); show(a.dataset.region); }
  }));
  $$('.region-link', rx).forEach(a => a.addEventListener('mouseenter', () => { if (matchMedia('(hover:hover)').matches) show(a.dataset.region); }));
  show($('[data-card]:not([hidden])', rx)?.dataset.card);
});
})();

/* =====================================================================
   Learning tools (EXCELLENCE.md): read-aloud, word cards and word wall,
   progress and badges. Everything stays on this device; nothing is sent.
   ===================================================================== */
(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const ROOT = document.querySelector('meta[name="site-root"]')?.content || '';
const store = {get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } },
               set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* private mode */ } }};
const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
const mk = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };

/* ---------------- Read-aloud ---------------- */
const synth = window.speechSynthesis;
const canSpeak = !!(synth && window.SpeechSynthesisUtterance);
// iPhone and iPad Safari only speak if speak() runs inside the tap itself, and drop speech queued right after cancel().
const IOS = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
let LEX = {};
try { LEX = JSON.parse($('#g5-lexicon')?.textContent || '{}'); } catch { /* none */ }
$$('.word-pill[data-say]').forEach(c => { const t = c.dataset.term; if (t && !LEX[t]) LEX[t] = c.dataset.say; });
const lexKeys = Object.keys(LEX).sort((a, b) => b.length - a.length);
const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
// Spaced thousands (4 075 235) would be read as three numbers, so they are joined for the voice.
const SPEAK_RE = new RegExp([String.raw`\d{1,3}(?:[   ]\d{3})+`, ...lexKeys.map(k => String.raw`\b${esc(k)}\b`)].join('|'), 'gi');
function forVoice(str) {   // returns {out, map}: map[i] = index in str for out[i]
  let out = '', map = [], last = 0;
  str.replace(SPEAK_RE, (m, ...rest) => {
    const at = rest[rest.length - 2];
    for (let i = last; i < at; i++) { out += str[i]; map.push(i); }
    const key = lexKeys.find(k => k.toLowerCase() === m.toLowerCase());
    const rep = key ? LEX[key] : m.replace(/[   ]/g, '');
    for (let i = 0; i < rep.length; i++) { out += rep[i]; map.push(at + Math.min(i, m.length - 1)); }
    last = at + m.length; return m;
  });
  for (let i = last; i < str.length; i++) { out += str[i]; map.push(i); }
  return {out, map};
}
let voice = null;
function pickVoice() {
  const vs = synth.getVoices().filter(v => /^en/i.test(v.lang));
  const score = v => (/en[-_]CA/i.test(v.lang) ? 4 : 0) + (/natural|neural|enhanced|premium/i.test(v.name) ? 6 : 0) + (/google/i.test(v.name) ? 3 : 0)
    + (/samantha|ava|allison|jenny|aria|serena|karen|moira|tessa/i.test(v.name) ? 2 : 0) + (/en[-_](US|GB)/i.test(v.lang) ? 1 : 0) + (v.localService ? 5 : 0) - (v.localService === false && IOS ? 15 : 0) - (/novelty|whisper|zarvox|bells|bad news|jester|cellos|organ|bubbles|boing|trinoids|albert|fred|junior|ralph/i.test(v.name) ? 20 : 0);
  voice = vs.sort((a, b) => score(b) - score(a))[0] || null;
}
window.G5Learn = {forVoice, sentences};   // for automated checks
if (canSpeak) { pickVoice(); synth.addEventListener?.('voiceschanged', pickVoice); }

const SKIP = 'svg,button,script,style,input,select,.idea-visual,.read-btn,[aria-hidden="true"],.visually-hidden,noscript,.word-from,.done-badge';
function collect(el) {
  const map = []; let text = '', prevBlock = null;
  const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, {acceptNode: n => n.parentElement.closest(SKIP) ? NodeFilter.FILTER_REJECT : (n.nodeValue.trim() ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_SKIP)});
  for (let n; (n = w.nextNode());) {
    const block = n.parentElement.closest('h1,h2,h3,h4,p,li,dt,dd,figcaption,td,th,summary,strong,div');
    if (text && block !== prevBlock && !/\s$/.test(text)) text += /[.!?:;,]$/.test(text.trim()) ? ' ' : '. ';
    prevBlock = block;
    map.push({node: n, start: text.length}); text += n.nodeValue;
  }
  return {text, map};
}
function rangeAt(map, a, b) {
  const find = i => { let s = map[0]; for (const m of map) { if (m.start <= i) s = m; else break; } return s; };
  const s = find(a), t = find(Math.max(a, b - 1));
  if (!s || !t) return null;
  const r = document.createRange();
  try { r.setStart(s.node, Math.min(a - s.start, s.node.length)); r.setEnd(t.node, Math.min(b - t.start, t.node.length)); } catch { return null; }
  return r;
}
function sentences(text) {
  const out = []; let start = 0; const re = /[.!?]["'”’)\]]*\s+/g; let m;
  while ((m = re.exec(text))) {
    const end = m.index + m[0].length;
    if (end - start > 12 || !out.length) { out.push([start, end]); start = end; }
  }
  if (start < text.length) out.push([start, text.length]);
  return out.filter(([a, b]) => text.slice(a, b).trim());
}
const HL = window.CSS && CSS.highlights && window.Highlight;
function mark(kind, range) { if (!HL) return; if (range) CSS.highlights.set(kind, new Highlight(range)); else CSS.highlights.delete(kind); }

let gen = 0, queue = [], current = null, audio = null, paused = false;
let rate = store.get('g5-read-rate', 0.95);
const bar = mk('div', 'g5-reader'); bar.hidden = true; bar.setAttribute('role', 'region'); bar.setAttribute('aria-label', 'Read aloud controls');
bar.innerHTML = '<span class="g5-reader-wave" aria-hidden="true"><i></i><i></i><i></i><i></i></span><span class="g5-reader-status">Reading aloud</span>'
  + '<button type="button" data-r="pause">Pause</button><button type="button" data-r="speed" aria-pressed="false">Slower</button><button type="button" data-r="stop">Stop</button>';
document.body.append(bar);
const speedBtn = $('[data-r="speed"]', bar), pauseBtn = $('[data-r="pause"]', bar);
const syncSpeed = () => { const slow = rate < 0.9; speedBtn.setAttribute('aria-pressed', String(slow)); speedBtn.textContent = slow ? 'Normal speed' : 'Slower'; };
syncSpeed();
speedBtn.addEventListener('click', () => { rate = rate < 0.9 ? 0.95 : 0.75; store.set('g5-read-rate', rate); syncSpeed(); if (current) { const q = [current.el, ...queue]; stop(); play(q, current.btn); } });
pauseBtn.addEventListener('click', () => {
  paused = !paused; pauseBtn.textContent = paused ? 'Resume' : 'Pause';
  if (audio) paused ? audio.pause() : audio.play(); else paused ? synth.pause() : synth.resume();
  bar.classList.toggle('is-paused', paused);
});
$('[data-r="stop"]', bar).addEventListener('click', () => stop());
document.addEventListener('keydown', ev => { if (ev.key === 'Escape' && !bar.hidden) stop(); });

function clearMarks() { mark('g5-sentence'); mark('g5-word'); $$('.is-reading').forEach(n => n.classList.remove('is-reading')); $$('.read-btn.is-on').forEach(b => { b.classList.remove('is-on'); b.setAttribute('aria-pressed', 'false'); }); }
function stop() { gen++; queue = []; current = null; paused = false; pauseBtn.textContent = 'Pause'; bar.classList.remove('is-paused');
  if (canSpeak && (!IOS || synth.speaking || synth.pending || synth.paused)) synth.cancel(); if (audio) { audio.pause(); audio = null; } clearMarks(); bar.hidden = true; }
function play(blocks, btn) {
  const busy = canSpeak && (synth.speaking || synth.pending || synth.paused);
  stop(); const g = gen; queue = blocks.slice(); bar.hidden = false;
  if (btn) { btn.classList.add('is-on'); btn.setAttribute('aria-pressed', 'true'); }
  if (canSpeak && !voice) pickVoice();   // iPhone fills its voice list late
  // On iOS, start straight away inside the tap (a timer would lose the tap and the voice stays silent).
  if (IOS && !busy) next(g, btn); else setTimeout(() => next(g, btn), IOS ? 250 : 60);   // Chrome drops speech queued right after cancel()
}
function next(g, btn) {
  if (g !== gen) return;
  $$('.is-reading').forEach(n => n.classList.remove('is-reading'));
  const el = queue.shift();
  if (!el) { stop(); return; }
  current = {el, btn};
  el.classList.add('is-reading');
  const r = el.getBoundingClientRect();
  if (r.top < 70 || r.top > innerHeight * 0.7) el.scrollIntoView({block: 'center', behavior: reduceMotion ? 'auto' : 'smooth'});
  const done = () => next(g, btn);
  if (el.dataset.audio) {
    audio = new Audio(/^https?:|^\//.test(el.dataset.audio) ? el.dataset.audio : ROOT + el.dataset.audio);
    audio.playbackRate = rate < 0.9 ? 0.85 : 1;
    audio.onended = () => { audio = null; done(); }; audio.onerror = () => { audio = null; speakEl(el, g, done); };
    audio.play().catch(() => { audio = null; speakEl(el, g, done); });
    return;
  }
  speakEl(el, g, done);
}
function hint(msg) {
  const st = $('.g5-reader-status', bar), old = st.textContent; st.textContent = msg; bar.hidden = false; bar.classList.add('is-hint');
  setTimeout(() => { if (!queue.length && !current) { bar.hidden = true; } st.textContent = old; bar.classList.remove('is-hint'); }, 4500);
}
function speakEl(el, g, done) {
  if (!canSpeak) { done(); return; }
  if (el.dataset.say && !el.classList.contains('word-card')) return speakChunks([{say: el.dataset.say}], g, done);
  if (el.dataset.speak) return speakChunks([{say: el.dataset.speak}], g, done);
  const {text, map} = collect(el);
  speakChunks(sentences(text).map(([a, b]) => ({a, b, text, map})), g, done);
}
function speakChunks(chunks, g, done) {
  const c = chunks.shift();
  if (!c || g !== gen) { if (g === gen) done(); return; }
  let say, idx = null;
  if (c.say) say = c.say;
  else { const v = forVoice(c.text.slice(c.a, c.b)); say = v.out; idx = v.map; mark('g5-sentence', rangeAt(c.map, c.a, c.b)); }
  const u = new SpeechSynthesisUtterance(say);
  if (voice) { u.voice = voice; u.lang = voice.lang; } else u.lang = 'en-CA';
  u.rate = rate; u.pitch = 1;
  if (idx) u.onboundary = ev => {
    if (ev.name && ev.name !== 'word') return;
    const i = ev.charIndex, len = ev.charLength || (say.slice(i).match(/^\S+/) || [''])[0].length;
    if (!len || g !== gen) return;
    const a = c.a + idx[Math.min(i, idx.length - 1)], b = c.a + idx[Math.min(i + len - 1, idx.length - 1)] + 1;
    mark('g5-word', rangeAt(c.map, a, b));
  };
  u.onend = () => { mark('g5-word'); speakChunks(chunks, g, done); };
  u.onerror = ev => {
    if (ev.error === 'not-allowed') { if (g === gen) { stop(); hint('Your device blocked the voice. Tap Listen again.'); } return; }
    if (ev.error !== 'interrupted' && ev.error !== 'canceled') speakChunks(chunks, g, done);
  };
  if (synth.paused) synth.resume();   // iOS can be left paused by an earlier page
  synth.speak(u);
}
function readBtn(label, blocksFn, cls = '') {
  const b = mk('button', 'read-btn ' + cls); b.type = 'button'; b.setAttribute('aria-pressed', 'false');
  b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9H4z" fill="currentColor"/><path d="M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>';
  if (label) b.append(mk('span', 'read-label', label));
  b.setAttribute('aria-label', label ? label : 'Listen');
  b.addEventListener('click', ev => { ev.stopPropagation(); if (b.classList.contains('is-on')) { stop(); return; } play(blocksFn(), b); });
  return b;
}
const hasAudio = canSpeak || $('[data-audio]');
if (hasAudio) {
  // Hero: title and intro
  $$('.topic-heading').forEach(h => { const p = $(':scope > p', h); if (p) { const wrap = mk('div', 'read-hero'); wrap.append(readBtn('Listen', () => [p], 'read-btn-hero')); p.after(wrap); } });
  // Learn It: read the whole section, or one idea at a time
  $$('#learn').forEach(sec => {
    const h = $(':scope > h2', sec);
    const blocks = () => { const ideas = $$('.idea', sec); return ideas.length ? ideas : [sec]; };
    if (h) { const wrap = mk('div', 'read-row'); wrap.append(readBtn('Read Learn It to me', blocks, 'read-btn-wide')); h.after(wrap); }
    $$('.idea', sec).forEach(idea => { const t = $('h3', idea); (t || idea).append(readBtn('', () => [idea], 'read-btn-mini')); $('h3 .read-btn', idea)?.setAttribute('aria-label', 'Listen to “' + (t?.firstChild?.textContent || 'this idea') + '”'); });
  });
  // Story panels: listen to one part at a time
  $$('.story-panel').forEach(pn => { const t = $('h3', pn); if (t) t.append(readBtn('', () => [pn], 'read-btn-mini')); });
  // Callouts, misconceptions, region snapshots, challenges, video jobs
  $$('.context-callout, .story-item, .misconception, .chapter-recap, .rx-card, .video-notice, .watch-for, .go-further, .challenge-section, .hub-goals > div').forEach(el => {
    el.classList.add('has-read'); el.prepend(readBtn('', () => [el], 'read-btn-mini read-btn-corner'));
  });
  // Quizzes: read the question and the choices
  $$('.quiz-card').forEach(card => {
    const top = $('.quiz-top', card); if (!top) return;
    top.append(readBtn('Read it to me', () => {
      const q = $('.quiz-question', card), choices = $$('.quiz-choices button', card).map((b, i) => `${'ABCDEFG'[i]}: ${b.textContent}.`).join(' ');
      const fb = $('.quiz-feedback', card).textContent.trim();
      const n = mk('div'); n.dataset.speak = `${q.textContent} ${choices} ${fb}`.replace(/(\d)[  ](?=\d{3}\b)/g, '$1');
      card.dataset.speak = n.dataset.speak; return [card];
    }, 'read-btn-small'));
  });
}

/* ---------------- Storybook (lesson story openers) ---------------- */
$$('[data-story]').forEach(book => {
  const track = $('.story-track', book), panels = $$('.story-panel', track), n = panels.length; if (n < 2) return;
  const nav = mk('div', 'story-nav'), prev = mk('button'), next = mk('button'), dots = mk('div', 'story-dots');
  prev.type = next.type = 'button'; prev.textContent = '← Back'; prev.setAttribute('aria-label', 'Previous part'); next.setAttribute('aria-label', 'Next part');
  const idx = () => Math.round(track.scrollLeft / track.clientWidth);
  const go = i => track.scrollTo({left: Math.max(0, Math.min(n - 1, i)) * track.clientWidth});
  const dotBtns = panels.map((p, i) => { const d = mk('button'); d.type = 'button'; d.setAttribute('aria-label', 'Go to part ' + (i + 1)); d.addEventListener('click', () => go(i)); dots.append(d); return d; });
  nav.append(prev, dots, next); book.append(nav);
  const sync = () => {
    const i = idx(); prev.disabled = i <= 0; next.disabled = i >= n - 1;
    dotBtns.forEach((d, k) => d.setAttribute('aria-current', String(k === i)));
    next.textContent = (i === n - 2 && panels[n - 1].classList.contains('story-wonder')) ? 'Your turn →' : (i >= n - 1 ? 'The end' : 'Next →');
  };
  prev.addEventListener('click', () => go(idx() - 1)); next.addEventListener('click', () => go(idx() + 1));
  track.addEventListener('scroll', () => { clearTimeout(track._t); track._t = setTimeout(sync, 60); }, {passive: true});
  track.addEventListener('keydown', ev => { if (ev.key === 'ArrowRight') { ev.preventDefault(); go(idx() + 1); } else if (ev.key === 'ArrowLeft') { ev.preventDefault(); go(idx() - 1); } });
  addEventListener('resize', () => go(idx()));
  sync();
});

/* ---------------- Word pills (lessons and word walls) ---------------- */
// Tap a pill to open its meaning in the panel below the pills; tap it again to close. One word is open at a time.
$$('[data-pills]').forEach(box => {
  const panel = $('.word-panel', box), pills = $$('.word-pill', box); const slot = mk('li', 'word-slot'); slot.hidden = true; $('.word-pills', box).append(slot);
  const close = () => { pills.forEach(p => { p.classList.remove('is-open'); p.setAttribute('aria-expanded', 'false'); }); panel.hidden = true; panel.replaceChildren(); slot.hidden = true; box.append(panel); };
  pills.forEach(p => p.addEventListener('click', () => {
    if (p.classList.contains('is-open')) return close();
    pills.forEach(o => { o.classList.remove('is-open'); o.setAttribute('aria-expanded', 'false'); });
    p.classList.add('is-open'); p.setAttribute('aria-expanded', 'true');
    panel.replaceChildren();
    const head = mk('div', 'word-panel-head'); head.append(mk('strong', '', p.dataset.term));
    panel.dataset.speak = `${p.dataset.say || p.dataset.term}. ${p.dataset.def}`;
    if (hasAudio) { const b = readBtn('', () => [panel], 'read-btn-mini word-say'); b.setAttribute('aria-label', `Hear “${p.dataset.term}”`); head.append(b); }
    const x = mk('button', 'word-panel-close', '✕'); x.type = 'button'; x.setAttribute('aria-label', 'Close meaning'); x.addEventListener('click', () => { close(); p.focus(); }); head.append(x);
    panel.append(head, mk('p', 'word-panel-def', p.dataset.def));
    if (p.dataset.from) { const a = mk('a', 'word-from', `From the lesson: ${p.dataset.from}`); a.href = p.dataset.fromHref; panel.append(a); }
    panel.hidden = false;
    // Open the meaning right under the tapped word's row, so it is always on screen, even in a long word wall.
    const row = p.parentElement.offsetTop; let last = p.parentElement;
    while (last.nextElementSibling && last.nextElementSibling.offsetTop === row && last.nextElementSibling !== slot) last = last.nextElementSibling;
    slot.hidden = false; last.after(slot); slot.append(panel);
  }));
  box.addEventListener('keydown', e => { if (e.key === 'Escape' && !panel.hidden) { const o = $('.word-pill.is-open', box); close(); o?.focus(); } });
});
$$('[data-word-wall]').forEach(wall => {
  const pills = $$('.word-pill', wall), input = $('[data-word-filter]', wall), empty = $('.word-empty', wall);
  input?.addEventListener('input', () => { const q = input.value.trim().toLowerCase(); let n = 0;
    pills.forEach(p => { const hit = !q || (p.dataset.term + ' ' + p.dataset.def).toLowerCase().includes(q); p.parentElement.hidden = !hit; n += hit; });
    if (empty) empty.hidden = n > 0; });
});

/* ---------------- Progress and badges ---------------- */
const PKEY = 'g5-progress';
const keyOf = path => path.replace(/index\.html$/, '').replace(/\.html$/, '');
const here = keyOf(location.pathname);
const stars = (s, t) => (s / t >= 0.9 ? 3 : s / t >= 0.7 ? 2 : 1);
const starStr = n => '★'.repeat(n) + '☆'.repeat(3 - n);
function burst(at) {
  if (reduceMotion) return;
  const box = mk('div', 'g5-burst'); box.setAttribute('aria-hidden', 'true');
  const colours = ['#f59e0b', '#2563eb', '#16a34a', '#e11d48', '#7c3aed', '#0ea5e9'];
  for (let i = 0; i < 28; i++) { const s = mk('i'); s.style.setProperty('--x', `${(Math.random() - 0.5) * 320}px`); s.style.setProperty('--y', `${-80 - Math.random() * 180}px`);
    s.style.setProperty('--r', `${Math.random() * 720 - 360}deg`); s.style.background = colours[i % colours.length]; s.style.animationDelay = `${Math.random() * 120}ms`; box.append(s); }
  at.append(box); setTimeout(() => box.remove(), 1600);
}
document.addEventListener('g5:quiz-done', ev => {
  const {score, total, kind} = ev.detail, card = $('.quiz-card', ev.target) || ev.target;
  const n = stars(score, total);
  $('.quiz-finish', card)?.remove();
  const fin = mk('div', 'quiz-finish');
  fin.innerHTML = `<span class="quiz-stars" aria-label="${n} out of 3 stars">${starStr(n)}</span>`;
  const msg = n === 3 ? 'Amazing! You really know this.' : n === 2 ? 'Nice work! Look back at the ones you missed, then try again.' : 'Good start. Read Learn It again, then have another go.';
  fin.append(mk('strong', '', msg));
  if (kind === 'practice' || kind === 'review') {
    const p = store.get(PKEY, {}), key = here + (kind === 'review' ? '#review' : ''), prev = p[key];
    if (!prev || score / total >= prev.score / prev.total) p[key] = {score, total, at: Date.now()};
    store.set(PKEY, p);
    fin.append(mk('small', '', kind === 'review' ? 'Unit review saved on this device.' : 'Lesson complete! Your progress is saved on this device. Check the unit page to see your badge grow.'));
  }
  card.append(fin); burst(fin);
});
// Where was I? Remember the last lesson opened so the home page can offer "Continue".
(() => {
  const steps = $('.lesson-steps'); if (!steps) return;
  const cur = $('.step-dots [aria-current]', steps);
  store.set('g5-last', {path: location.pathname, title: $('h1')?.textContent.trim(), unit: $('a', steps)?.textContent.trim(), n: cur?.textContent, at: Date.now()});
  const p = store.get(PKEY, {});
  $$('.step-dots a', steps).forEach(a => { try { const k = keyOf(new URL(a.href, location.href).pathname); if (p[k] && a !== cur) { a.classList.add('is-done'); a.title += ' (done)'; } } catch {} });
})();
(() => {
  const box = $('[data-continue]'); const last = store.get('g5-last', null); if (!box || !last?.path) return;
  const a = mk('a', 'continue-link'); a.href = last.path;
  a.append(mk('small', '', 'Welcome back! Pick up where you left off'), mk('strong', '', last.title), mk('span', '', `${last.unit || ''}${last.n ? ' · Lesson ' + last.n : ''}  →`));
  box.append(a); box.hidden = false;
})();
// Lesson page: show a finished chip in the hero
(() => { const p = store.get(PKEY, {})[here]; const h = $('.topic-heading');
  if (p && h) { const chip = mk('span', 'done-chip', `✓ Practice done · best ${p.score}/${p.total} ${starStr(stars(p.score, p.total))}`); $('h1', h)?.after(chip); } })();
// Hub: ticks on finished lessons, a progress bar and the unit badge
$$('[data-progress-list]').forEach(list => {
  const p = store.get(PKEY, {}), seen = new Map();
  $$('a[href]', list).forEach(a => {
    let u; try { u = new URL(a.href, location.href); } catch { return; }
    if (u.origin !== location.origin || u.hash) return;
    const k = keyOf(u.pathname); if (k === here) return;
    if (!seen.has(k)) seen.set(k, p[k]);
    if (p[k]) { a.classList.add('is-done'); if (!$('.done-badge', a)) { const b = mk('span', 'done-badge', '✓'); b.title = `Practice done: ${p[k].score}/${p[k].total}`; a.append(b); } }
  });
  const total = seen.size; if (!total) return;
  const done = [...seen.values()].filter(Boolean).length;
  const unit = $('h1')?.textContent.trim() || 'this unit';
  const panel = mk('div', 'progress-panel' + (done === total ? ' is-complete' : ''));
  panel.innerHTML = `<div class="progress-medal" aria-hidden="true"><svg viewBox="0 0 64 64"><path d="M20 4h10l6 18-8 4zM44 4H34l-6 18 8 4z" fill="#60a5fa"/><circle cx="32" cy="40" r="18" fill="${done === total ? '#f59e0b' : '#cbd5e1'}"/><circle cx="32" cy="40" r="13" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="2"/><path d="M32 31l3 6 6.5 1-4.7 4.6 1.1 6.4-5.9-3.1-5.9 3.1 1.1-6.4-4.7-4.6 6.5-1z" fill="#fff"/></svg></div>`
    + `<div><strong>${done === total ? `Badge earned: ${unit}!` : done ? `You've finished ${done} of ${total} lessons` : `Finish each lesson's practice to earn the ${unit} badge`}</strong>`
    + `<div class="progress-track" role="progressbar" aria-valuemin="0" aria-valuemax="${total}" aria-valuenow="${done}" aria-label="Lessons finished"><span style="width:${(done / total) * 100}%"></span></div>`
    + `<small>Saved on this device only. No login needed.</small></div>`;
  const h2 = $(':scope > h2', list) || $('h2', list);
  if (list.matches('nav')) list.before(panel); else if (h2) h2.after(panel); else list.prepend(panel);
});
})();

/* =====================================================================
   Writing boxes (textarea[data-save]): answers save on this device only.
   ===================================================================== */
(() => {
const get = k => { try { return localStorage.getItem(k) || ''; } catch { return ''; } };
const put = (k, v) => { try { v ? localStorage.setItem(k, v) : localStorage.removeItem(k); return true; } catch { return false; } };
document.querySelectorAll('textarea[data-save]').forEach(box => {
  const key = 'g5:' + box.dataset.save, note = box.parentElement.querySelector('.write-saved');
  box.value = get(key);
  let t;
  const flush = () => { clearTimeout(t); const ok = put(key, box.value.trim() ? box.value : ''); if (note) note.textContent = box.value.trim() ? (ok ? 'Saved on this device' : 'Could not save here (private browsing?)') : ''; };
  box.addEventListener('input', () => { clearTimeout(t); t = setTimeout(flush, 400); });
  box.addEventListener('blur', flush);
  addEventListener('pagehide', () => put(key, box.value.trim() ? box.value : ''));
  if (note && box.value) note.textContent = 'Saved on this device';
});
})();

window.g5ImgFail = img => { const s = document.createElement('span'); s.className = 'meet-initial'; s.textContent = img.dataset.i || ''; img.replaceWith(s); };
/* Meet the people: tap a question, the person answers (imagined conversation built from evidence).
   Replies show the person's picture and a typing pause, a progress bar tracks the questions, and the student can jot a question of their own. */
(() => {
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* Voices for Meet the people: picks a female or male browser voice and shifts pitch and speed by age. */
const meetVoice = (() => {
  const synth = window.speechSynthesis, can = !!(synth && window.SpeechSynthesisUtterance);
  const IOS = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  const FEM = /samantha|karen|moira|tessa|serena|allison|ava\b|susan|zira|jenny|aria|libby|sonia|female|victoria|fiona|kate|catherine|hazel|heather|linda|emma|amy|joanna|salli|kendra|kimberly|ivy|nicole|natasha|clara|veena|ellen|nora|sara/i;
  const MAL = /daniel|alex\b|fred|oliver|arthur|david|mark\b|guy\b|ryan|\bmale\b|george|thomas|james|richard|rishi|gordon|lee\b|liam|brian|matthew|joey|justin|ralph|eddy|reed|aaron|henry|ethan|william/i;
  const BAD = /novelty|whisper|zarvox|bells|bad news|good news|bubbles|cellos|organ|trinoids|boing|albert|jester|superstar|wobble|deranged|hysterical|princess|junior/i;
  let all = [];
  const load = () => { try { all = synth.getVoices().filter(v => /^en/i.test(v.lang) && !BAD.test(v.name)); } catch { all = []; } };
  if (can) { load(); synth.addEventListener?.('voiceschanged', load); }
  const q = v => (/en[-_]CA/i.test(v.lang) ? 3 : 0) + (/natural|neural|enhanced|premium/i.test(v.name) ? 6 : 0) + (/google/i.test(v.name) ? 2 : 0) + (v.localService ? 4 : 0) - (v.localService === false && IOS ? 15 : 0);
  const pick = sex => { const want = sex === 'f' ? FEM : MAL, other = sex === 'f' ? MAL : FEM;
    const m = all.filter(v => want.test(v.name)).sort((a, b) => q(b) - q(a)); if (m.length) return m[0];
    const n = all.filter(v => !other.test(v.name)).sort((a, b) => q(b) - q(a)); return n[0] || [...all].sort((a, b) => q(b) - q(a))[0] || null; };
  const AGE = {child: [1.35, 1.02], adult: [1, .95], elder: [.9, .86]};
  let playing = null, autoOn = false;
  const reset = b => { b.classList.remove('is-playing'); b.querySelector('span').textContent = b.dataset.label; };
  const stop = () => { try { synth.cancel(); } catch {} if (playing) { reset(playing); playing = null; } };
  addEventListener('pagehide', stop);
  try { autoOn = localStorage.getItem('g5-meet-auto') === '1'; } catch {}
  return prof => ({
    ok: can, noAuto: IOS, auto: () => autoOn && !IOS,
    say(text, btn, quiet) {
      if (playing === btn && !quiet) { stop(); return; }
      stop(); load();
      const u = new SpeechSynthesisUtterance(text), v = pick(prof.sex === 'm' ? 'm' : 'f'), a = AGE[prof.age] || AGE.adult;
      if (v) { u.voice = v; u.lang = v.lang; } else u.lang = 'en-CA';
      u.pitch = Math.max(.4, Math.min(1.9, prof.pitch || (prof.sex === 'm' ? .92 : 1.04) * a[0])); u.rate = prof.rate || a[1];
      btn.dataset.label = btn.dataset.label || btn.querySelector('span').textContent;
      btn.classList.add('is-playing'); btn.querySelector('span').textContent = 'Stop'; playing = btn;
      const done = () => { if (playing === btn) { reset(btn); playing = null; } };
      u.onend = done; u.onerror = done; synth.speak(u);
    },
    toggleAuto(on) { autoOn = on; try { localStorage.setItem('g5-meet-auto', on ? '1' : '0'); } catch {} if (!on) stop(); },
  });
})();
document.querySelectorAll('.meet-card[data-meet]').forEach(card => {
  let qa = []; try { qa = JSON.parse(card.dataset.meet); } catch { return; }
  const chat = card.querySelector('.meet-chat'), asks = card.querySelector('.meet-asks');
  const name = card.querySelector('h3').textContent, asked = new Set(), key = 'g5-meet-' + (card.dataset.meetId || name);
  const mk = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };
  const intro = [...chat.children].map(n => n.cloneNode(true));
  /* Each person has their own voice: {sex:'f'|'m', age:'child'|'adult'|'elder'}. Browser voices only; nothing is sent anywhere. */
  let prof = {}; try { prof = JSON.parse(card.dataset.voice || '{}'); } catch {}
  const hear = meetVoice(prof), firstName = /^(an?|the) /i.test(name) ? 'them' : name.split(' ')[0];
  const prog = mk('div', 'meet-progress'), bar = mk('span', 'meet-bar'), count = mk('span', 'meet-count');
  prog.append(mk('span', 'meet-track'), count); prog.firstChild.append(bar); asks.before(prog);
  if (hear.ok && !hear.noAuto) { const lab = mk('label', 'meet-auto'), cb = mk('input'); cb.type = 'checkbox'; cb.checked = hear.auto();
    cb.addEventListener('change', () => hear.toggleAuto(cb.checked)); lab.append(cb, document.createTextNode(' Read answers aloud')); prog.after(lab); }
  const upd = () => { bar.style.width = (asked.size / qa.length * 100) + '%'; count.textContent = asked.size ? `${asked.size} of ${qa.length} questions asked` : `${qa.length} questions to ask ${name.split(' ')[0]}`; };
  const avatar = () => { const a = mk('span', 'meet-avatar'); const src = card.querySelector('.meet-portrait'); if (src) a.innerHTML = src.innerHTML; return a; };
  const bubble = (cls, who, text) => { const row = mk('div', 'meet-row ' + cls), b = mk('div', 'meet-bubble ' + cls);
    b.append(mk('b', '', who), mk('p', '', text)); if (cls === 'is-them') row.append(avatar()); row.append(b); chat.append(row); return b; };
  const own = () => { const box = mk('div', 'meet-own'); const lab = mk('label', '', `Your own question for ${name.split(' ')[0]}`); const ta = mk('textarea'); ta.rows = 2; ta.placeholder = 'What else would you want to know?';
    try { ta.value = localStorage.getItem(key) || ''; } catch {} ta.addEventListener('input', () => { try { localStorage.setItem(key, ta.value); } catch {} });
    lab.append(ta); const again = mk('button', 'meet-again', 'Start the conversation again'); again.type = 'button';
    again.addEventListener('click', () => { card.dispatchEvent(new CustomEvent('meet:reset')); asked.clear(); chat.replaceChildren(...intro.map(n => n.cloneNode(true))); render(); upd(); });
    box.append(lab, mk('p', 'meet-own-note', 'Saved on this device only. Try finding the answer in the sources below.'), again); return box; };
  const render = () => { asks.replaceChildren(); qa.forEach((x, i) => { if (asked.has(i)) return;
    const b = mk('button', 'meet-ask', x.q); b.type = 'button';
    b.addEventListener('click', () => { asked.add(i); upd(); card.dispatchEvent(new CustomEvent('meet:asked', { detail: i })); bubble('is-you', 'You', x.q);
      const reply = bubble('is-them', name, ''); reply.classList.add('is-typing'); reply.querySelector('p').innerHTML = '<span class="dots"><i></i><i></i><i></i></span>';
      chat.scrollTop = chat.scrollHeight; render(); asks.querySelectorAll('button').forEach(y => y.disabled = true);
      setTimeout(() => { reply.classList.remove('is-typing'); reply.querySelector('p').textContent = x.a;
        if (hear.ok) { const hb = mk('button', 'meet-hear'); hb.type = 'button'; hb.setAttribute('aria-label', 'Hear ' + name + ' say this');
          hb.innerHTML = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9z" fill="currentColor"/><path d="M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><span></span>';
          hb.querySelector('span').textContent = 'Hear ' + firstName; hb.addEventListener('click', () => hear.say(x.a, hb)); reply.append(hb); if (hear.auto()) hear.say(x.a, hb, true); }
        chat.scrollTop = chat.scrollHeight; render();
        if (asked.size === qa.length) { asks.replaceChildren(mk('p', 'meet-done', `You asked ${name.split(' ')[0]} everything.`), own()); } }, reduce ? 0 : 900); });
    asks.append(b); }); };
  // Question list beside the phone: tap a question to send it, ticks show what has been asked.
  const side = card.querySelector('.meet-side');
  if (side && qa.length) {
    const box = mk('div', 'meet-qlist'); box.append(mk('p', 'meet-qlist-title', `Questions to ask ${name.split(' ')[0]}`));
    const ol = mk('ol'); const lis = qa.map((x, i) => { const li = mk('li'), btn = mk('button', '', x.q); btn.type = 'button';
      btn.addEventListener('click', () => { if (asked.has(i)) return; const chip = [...asks.querySelectorAll('.meet-ask')].find(c => c.textContent === x.q && !c.disabled); if (chip) chip.click(); });
      li.append(btn); ol.append(li); return li; });
    box.append(ol); side.querySelector('.meet-tip') ? side.querySelector('.meet-tip').before(box) : side.append(box);
    card.addEventListener('meet:asked', e => lis[e.detail].classList.add('is-done'));
    card.addEventListener('meet:reset', () => lis.forEach(li => li.classList.remove('is-done')));
  }
  render(); upd();
});
// Mission board filter (hub). Without JS every mission stays visible.
(() => {
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
$$('[data-mission-filter]').forEach(row => {
  const tiles = $$('.mission-tile', row.parentElement);
  row.addEventListener('click', ev => {
    const b = ev.target.closest('button[data-filter]'); if (!b) return;
    $$('button', row).forEach(x => x.classList.toggle('is-on', x === b));
    tiles.forEach(t => { t.hidden = b.dataset.filter !== 'all' && t.dataset.kind !== b.dataset.filter; });
  });
});
})();
})();

/* Interactive frames: trim dead space under short labs, and grow again if a lab needs more room. Same-origin only; fails quietly. */
(() => {
  if (matchMedia('(max-width:700px)').matches) return;
  document.querySelectorAll('.flagship-frame iframe').forEach(fr => {
    const maxH = parseInt(getComputedStyle(fr.parentElement).getPropertyValue('--frame-h'), 10) || 560, minH = 360;
    let shrunk = false, touched = false, grown = 0;
    const bottom = d => {
      let mb = 0;
      d.querySelectorAll('body *').forEach(e => {
        const t = e.tagName.toLowerCase();
        if (e.children.length && !['svg', 'canvas', 'button', 'img'].includes(t)) return;
        if (e.closest('svg') && t !== 'svg') return;
        const s = fr.contentWindow.getComputedStyle(e);
        if (s.display === 'none' || s.visibility === 'hidden' || s.position === 'fixed') return;
        const r = e.getBoundingClientRect();
        if (r.width && r.height) mb = Math.max(mb, r.bottom);
      });
      return Math.ceil(mb);
    };
    const set = h => { fr.style.transition = 'height .25s'; fr.style.height = Math.round(h) + 'px'; };
    const over = d => {
      let x = 0;
      d.querySelectorAll('body *').forEach(e => {
        const oy = fr.contentWindow.getComputedStyle(e).overflowY;
        if ((oy === 'auto' || oy === 'scroll') && e.scrollHeight > e.clientHeight + 4) x = Math.max(x, e.scrollHeight - e.clientHeight);
      });
      return x;
    };
    const fit = () => {
      try {
        const d = fr.contentDocument; if (!d || !d.body) return;
        const cur = fr.getBoundingClientRect().height, hidden = over(d);
        const sh = d.documentElement.scrollHeight;
        const need = Math.max(bottom(d) + hidden + 32, sh > cur + 6 ? sh : 0), cap = Math.max(maxH, Math.round(innerHeight * 0.95), Math.min(need, 1200));
        if (hidden > 0 || sh > cur + 6) { if (need > cur + 4) set(Math.min(cap, need)); }
        else if (!shrunk && !touched && need < cur - 90) { shrunk = true; set(Math.max(minH, need)); }
      } catch (e) { /* cross-origin: leave as is */ }
    };
    const arm = () => {
      setTimeout(fit, 500); setTimeout(fit, 1600);
      try {
        const d = fr.contentDocument;
        ['click', 'input', 'change', 'keyup'].forEach(ev => d.addEventListener(ev, () => { touched = true; setTimeout(fit, 250); setTimeout(fit, 900); }, { passive: true }));
        new fr.contentWindow.MutationObserver(() => { clearTimeout(fr._fit); fr._fit = setTimeout(fit, 200); }).observe(d.body, { childList: true, subtree: true, attributes: true });
      } catch (e) { /* ignore */ }
    };
    fr.addEventListener('load', arm);
    if (fr.contentDocument && fr.contentDocument.readyState === 'complete' && fr.src) arm();
  });
})();

/* Meet the people: tap a picture to see it larger */
(() => {
  const open = el => {
    const ov = document.createElement('div'); ov.className = 'g5-photo-zoom'; ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-label', 'Larger picture');
    const fig = document.createElement('figure'), img = document.createElement('img'), cap = document.createElement('figcaption'), x = document.createElement('button');
    img.src = el.dataset.big; img.alt = ''; img.referrerPolicy = 'no-referrer'; cap.textContent = el.dataset.cap || ''; x.type = 'button'; x.textContent = '×'; x.setAttribute('aria-label', 'Close');
    fig.append(img, cap); ov.append(fig, x); document.body.append(ov); x.focus();
    const close = () => { ov.remove(); document.removeEventListener('keydown', key); el.focus(); };
    const key = e => { if (e.key === 'Escape') close(); };
    ov.addEventListener('click', close); document.addEventListener('keydown', key);
  };
  document.addEventListener('click', e => { const t = e.target.closest('.meet-portrait[data-big]'); if (t) open(t); });
  document.addEventListener('keydown', e => { if ((e.key === 'Enter' || e.key === ' ') && e.target.matches && e.target.matches('.meet-portrait[data-big]')) { e.preventDefault(); open(e.target); } });
})();

/* Meet the people: with three or more people, show one phone at a time and let the student pick who to talk to. */
(() => {
  document.querySelectorAll('.meet-grid.is-picker').forEach(grid => {
    const cards = [...grid.querySelectorAll('.meet-card')], picks = [...grid.querySelectorAll('.meet-pick')];
    if (!cards.length || picks.length !== cards.length) return;
    const show = i => { cards.forEach((c, k) => c.classList.toggle('is-on', k === i)); picks.forEach((b, k) => b.setAttribute('aria-pressed', k === i ? 'true' : 'false')); };
    picks.forEach((b, i) => b.addEventListener('click', () => show(i)));
    grid.classList.add('js-on'); show(0);
  });
})();

/* Meet the people: scale each phone as a whole (keeping its real shape) to fit the screen height and its column. */
(() => {
  const cards = [...document.querySelectorAll('.meet-card.mp')];
  if (!cards.length) return;
  const fit = () => {
    const sH = Math.max(.78, Math.min(1, (innerHeight - 96) / 630));
    cards.forEach(card => {
      const ph = card.querySelector('.meet-phone'), cell = card.querySelector('.meet-pcell');
      if (!ph || !cell || !card.offsetParent) return;
      ph.style.zoom = '1';
      const side = getComputedStyle(card).gridTemplateColumns.trim().split(/\s+/).length > 1;
      const wFit = side ? 1 : Math.min(1, (card.clientWidth || 340) / 340);
      ph.style.zoom = String(Math.max(.5, Math.min(sH, wFit)));
    });
  };
  let t; addEventListener('resize', () => { clearTimeout(t); t = setTimeout(fit, 80); });
  document.addEventListener('click', e => { if (e.target.closest('.meet-pick')) setTimeout(fit, 0); });
  fit(); addEventListener('load', fit);
})();

/* Meet the people: the facts beside each phone live in tabs, so the side never grows taller than the phone. Without JS everything is listed.
   When the notes sit under the phone (two people, tablet, phone) they start folded, so the page does not get longer until a student asks. */
(() => {
  const mq = matchMedia('(max-width:900px)');
  document.querySelectorAll('.meet-card.mp .meet-side').forEach(side => {
    const parts = [['why', side.querySelector('.meet-why'), 'Why here'], ['mind', side.querySelector('.meet-mindset'), 'Mindset'], ['world', side.querySelector('.meet-world'), 'Their day']].filter(x => x[1]);
    if (parts.length < 2) return;
    const tabs = document.createElement('div'); tabs.className = 'meet-tabs'; tabs.setAttribute('role', 'tablist');
    const wrap = document.createElement('div'); wrap.className = 'meet-panes';
    const folds = () => !!side.closest('.meet-grid.is-many') || mq.matches;
    let open = folds() ? -1 : 0;
    const show = () => { btns.forEach((x, j) => { x.setAttribute('aria-selected', j === open ? 'true' : 'false'); parts[j][1].hidden = j !== open; }); };
    const btns = parts.map(([k, el, label], i) => {
      const b = document.createElement('button'); b.type = 'button'; b.className = 'meet-tab'; b.textContent = label; b.setAttribute('role', 'tab');
      el.classList.add('meet-pane'); wrap.append(el);
      b.addEventListener('click', () => { open = (folds() && open === i) ? -1 : i; show(); });
      tabs.append(b); return b;
    });
    mq.addEventListener('change', () => { open = folds() ? -1 : 0; show(); });
    show();
    side.classList.add('has-tabs');
    const kick = side.querySelector('.meet-side-kicker');
    if (kick) kick.after(tabs); else side.prepend(tabs);
    tabs.after(wrap);
  });
})();

/* Open the "Research it" bar when a link points at #research */
(function(){function o(){if(location.hash==='#research'){var d=document.getElementById('research');if(d&&d.tagName==='DETAILS'){d.open=true;d.scrollIntoView({block:'start'})}}}o();addEventListener('hashchange',o)})();
document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a[href="#research"]');if(!a)return;var d=document.getElementById('research');if(d&&d.tagName==='DETAILS'){d.open=true;setTimeout(function(){d.scrollIntoView({block:'start',behavior:'smooth'})},0)}});

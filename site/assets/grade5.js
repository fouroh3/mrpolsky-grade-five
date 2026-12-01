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
  const msg = t => { const p = document.createElement('p'); p.className = 'muted'; p.textContent = t; box.append(p); };
  if (!q.trim()) return msg('Search lessons and units.');
  try {
    index ??= await fetch(ROOT + 'search-index.json').then(r => { if (!r.ok) throw Error(); return r.json(); });
    const terms = q.toLowerCase().trim().split(/\s+/);
    const hits = index.filter(x => terms.every(t => (x.title + ' ' + x.description).toLowerCase().includes(t)))
      .sort((a, b) => terms.filter(t => b.title.toLowerCase().includes(t)).length - terms.filter(t => a.title.toLowerCase().includes(t)).length).slice(0, 15);
    msg(hits.length ? `${hits.length} matching ${hits.length === 1 ? 'result' : 'results'}` : 'Nothing yet. Try “regions”, “Arctic” or “place value”.');
    for (const x of hits) {
      const a = document.createElement('a'); a.className = 'result'; a.href = ROOT + x.path;
      const s = document.createElement('strong'), m = document.createElement('small'); s.textContent = x.title; m.textContent = x.description;
      a.append(s, m); box.append(a);
    }
  } catch { box.textContent = 'Search could not load. Use the menu to browse instead.'; }
}
$$('[data-open-search]').forEach(b => b.addEventListener('click', () => { dialog.showModal(); $('#dialog-query').value = ''; search(''); $('#dialog-query').focus(); }));
$('[data-close-dialog]')?.addEventListener('click', () => dialog.close());
dialog?.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
$('#dialog-search')?.addEventListener('submit', e => { e.preventDefault(); search($('#dialog-query').value); });
$('#dialog-query')?.addEventListener('input', e => search(e.target.value));

/* Mobile lesson picker */
$$('[data-lesson-picker]').forEach(s => s.addEventListener('change', () => { location.href = s.value; }));

/* Videos load only when a student presses play (faster pages, no tracking until then) */
// Inside the private Claude preview (a sandboxed frame) YouTube cannot embed, so videos open in a new tab there.
const REVIEW = window.self !== window.top && !!document.querySelector('meta[name="g5-mode"][content="review"]');
$$('.video-frame img').forEach(img => img.addEventListener('error', () => img.remove()));
$$('.video-frame').forEach(f => f.querySelector('.video-play')?.addEventListener('click', () => {
  // The private review copy can't embed YouTube, so it opens the video in a new tab instead.
  if (REVIEW) { window.open(`https://www.youtube.com/watch?v=${encodeURIComponent(f.dataset.youtube)}`, '_blank', 'noopener'); return; }
  const i = document.createElement('iframe');
  i.src = `https://www.youtube-nocookie.com/embed/${encodeURIComponent(f.dataset.youtube)}?autoplay=1&rel=0`;
  i.title = f.dataset.title; i.allow = 'accelerometer; autoplay; encrypted-media; picture-in-picture'; i.allowFullscreen = true;
  f.replaceChildren(i); i.focus();
}));

/* Worked examples: reveal one step at a time */
$$('.worked-card').forEach(card => {
  const steps = $$('li', card); steps.forEach((li, n) => { if (n) li.hidden = true; });
  const next = $('[data-next-step]', card), all = $('[data-all-steps]', card);
  const done = () => { next.disabled = true; next.textContent = 'All steps shown'; };
  next?.addEventListener('click', () => { const h = steps.find(li => li.hidden); if (h) h.hidden = false; if (!steps.some(li => li.hidden)) done(); });
  all?.addEventListener('click', () => { steps.forEach(li => li.hidden = false); done(); });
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
    item.choices.forEach((c, i) => {
      const b = document.createElement('button'); b.type = 'button'; b.textContent = c;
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
      else { fb.textContent += ` You finished with ${score} out of ${qs.length} on the first try.`; again.hidden = false; }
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

/* Grade 5 adaptive practice: the page. Builds the practice card inside every [data-adaptive] section.
   Mastery is saved on this device only (localStorage "g5-learning-v1"). Finishing a set also ticks the lesson in "g5-progress",
   so the unit hub shows the same check marks and badge as the quiz does. */
(() => {
'use strict';
const E = window.AdaptiveEngine; if (!E) return;
const store = { get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* private mode */ } } };
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const MKEY = 'g5-learning-v1', PKEY = 'g5-progress', SETLEN = 8;
const LEVELS = ['', 'Warm-up', 'Getting stronger', 'Challenge'];
const FONTS = { chalk: 'Patrick+Hand', workshop: 'Fredoka:wght@500;600', receipt: 'Courier+Prime:wght@400;700', bakery: 'Fredoka:wght@500;600', notebook: 'Kalam:wght@400;700', blueprint: 'Share+Tech+Mono', gameshow: 'Fredoka:wght@500;600' };
const BAND = { chalk: ['Chalkboard practice', 'Chalk it up'], workshop: ['Workshop practice', 'Build your skills'], receipt: ['Corner-shop practice', 'Count it up'], bakery: ['Bakery practice', 'Slice it right'], notebook: ['Notebook practice', 'Find the rule'], blueprint: ['Blueprint practice', 'Measure it out'], gameshow: ['Game-show practice', 'Play the odds'] };
const keyOf = path => path.replace(/index\.html$/, '').replace(/\.html$/, '');
const h = (tag, attrs, ...kids) => { const n = document.createElement(tag); for (const [k, v] of Object.entries(attrs || {})) { if (v == null || v === false) continue; if (k === 'class') n.className = v; else if (k === 'text') n.textContent = v; else if (k === 'html') n.innerHTML = v; else if (k.startsWith('on')) n.addEventListener(k.slice(2), v); else n.setAttribute(k, v === true ? '' : v); } for (const c of kids.flat()) if (c != null) n.append(c.nodeType ? c : document.createTextNode(c)); return n; };

document.querySelectorAll('[data-adaptive]').forEach(init);

function init(sec) {
  const cfg = JSON.parse(sec.querySelector('.ap-data').textContent), skills = cfg.skills.filter(s => E.SK[s]);
  const theme = cfg.theme || 'bakery', root = sec.querySelector('.ap'), here = keyOf(location.pathname);
  root.dataset.theme = theme;
  if (FONTS[theme] && !document.querySelector(`link[data-ap-font="${theme}"]`)) document.head.append(h('link', { rel: 'stylesheet', href: `https://fonts.googleapis.com/css2?family=${FONTS[theme]}&display=swap`, 'data-ap-font': theme }));
  let mastery = store.get(MKEY, { records: {}, sets: 0 }); mastery.records ||= {}; mastery.sets ||= 0;
  const SKEY = 'g5-ap-set:' + here;
  let st = store.get(SKEY, null);
  const saveSet = () => store.set(SKEY, st), saveM = () => store.set(MKEY, mastery);
  const rec = s => (mastery.records[s] ||= E.blank());

  /* ----- skeleton ----- */
  const band = h('div', { class: 'ap-band' }, h('strong', { text: (BAND[theme] || BAND.bakery)[0] }), h('small', { text: (BAND[theme] || BAND.bakery)[1] + ' · saved on this device' }));
  const main = h('div', { class: 'ap-main' }), side = h('aside', { class: 'ap-side', 'aria-label': 'Your skills in this lesson' });
  root.replaceChildren(band, h('div', { class: 'ap-body' }, main, side));
  const live = h('div', { class: 'sr-only', role: 'status', 'aria-live': 'polite', style: 'position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden' });
  root.append(live);
  const say = t => { live.textContent = ''; setTimeout(() => { live.textContent = t; }, 30); };

  function newSet(focus) {
    st = { v: 1, index: 0, outcomes: [], focus: focus || null, done: false, last: null, cur: null };
    pick(); saveSet(); render();
  }
  function pick() {
    const skill = st.focus || E.nextSkill(skills, mastery.records, st.index, st.last);
    st.cur = { skill, level: rec(skill).level, seed: 1 + Math.floor(Math.random() * 2147483000), tries: 0, hints: 0, resolved: false, revealed: false, wrong: [] };
  }
  const question = () => E.generate(st.cur.skill, st.cur.level, st.cur.seed);

  /* ----- skills panel ----- */
  function renderSide() {
    const list = h('div', { class: 'ap-skillgrid' });
    skills.forEach(s => {
      const r = mastery.records[s], m = E.mastery(r), names = ['Not started', 'Getting started', 'Growing', 'Mastered'];
      list.append(h('div', { class: 'ap-skill' }, h('b', { text: E.SK[s].label }),
        h('div', { class: 'ap-meter', role: 'img', 'aria-label': `${E.SK[s].label}: ${names[m]}` }, [1, 2, 3].map(i => h('i', { class: m >= i ? (m === 3 ? 'top' : 'on') : '' }))),
        h('small', { text: names[m] + (r && r.seen ? ` · ${r.independent} first-try of ${r.seen}` : '') })));
    });
    const clear = h('button', { class: 'ap-btn ghost', type: 'button', style: 'min-height:40px;font-size:.85rem;padding:.3rem .8rem', text: 'Clear my practice here' });
    let armed = false; clear.addEventListener('click', () => { if (!armed) { armed = true; clear.textContent = 'Tap again to clear'; setTimeout(() => { armed = false; clear.textContent = 'Clear my practice here'; }, 4000); return; }
      skills.forEach(k => { delete mastery.records[k]; }); saveM(); store.set(SKEY, null); newSet(null); say('Practice cleared for this lesson.'); });
    side.replaceChildren(h('h3', { text: 'Your skills' }), list, h('p', { class: 'ap-note', text: 'Get three in a row on the first try and the questions get harder. Miss two in a row and they ease off, so you always practise at the right level.' }), clear);
  }

  /* ----- one question ----- */
  function render() {
    renderSide();
    if (st.done) return renderSummary();
    const q = question(), c = st.cur, form = h('form', { class: 'ap-form', novalidate: true, autocomplete: 'off' });
    const lvl = h('span', { class: 'ap-level' }, h('span', { class: 'st', 'aria-hidden': 'true' }, [1, 2, 3].map(i => h('i', { class: i <= c.level ? 'on' : '', text: '★' }))), h('span', { text: `Level ${c.level}: ${LEVELS[c.level]}` }));
    const top = h('div', { class: 'ap-toprow' }, h('span', { text: `Question ${st.index + 1} of ${SETLEN}` }), lvl);
    const pips = h('div', { class: 'ap-pips', role: 'progressbar', 'aria-valuemin': 0, 'aria-valuemax': SETLEN, 'aria-valuenow': st.index, 'aria-label': 'Set progress' }, Array.from({ length: SETLEN }, (_, i) => h('i', { class: i < st.outcomes.length ? st.outcomes[i] : i === st.index ? 'now' : '' })));
    const stage = h('div', { class: 'ap-stage' });
    if (q.visual) { const v = h('div', { html: q.visual, style: 'width:100%' }); const svg = v.querySelector('svg'); if (svg && !svg.getAttribute('aria-label')) svg.setAttribute('aria-label', q.alt || 'Picture for this question'); stage.append(v); }
    stage.append(h('h3', { class: 'ap-q', id: 'apq-' + here.replace(/\W/g, '') , text: q.prompt }));
    const msg = h('div', { class: 'ap-msg', role: 'status', 'aria-live': 'polite' }), hints = h('div', { class: 'ap-hints', 'aria-live': 'polite' }), steps = h('div', { class: 'ap-steps', hidden: true });
    const ctl = h('div', { class: 'ap-actions' });
    let input = null, inputs = [];
    const done = c.resolved;

    if (q.kind === 'choice') {
      const sym = q.choices.every(x => x.length === 1);
      const grp = h('div', { class: 'ap-choices' + (sym ? ' sym' : ''), role: 'group', 'aria-label': 'Choose an answer' });
      q.choices.forEach((txt, i) => { const b = h('button', { type: 'button', text: txt, 'data-i': i, disabled: done || c.wrong.includes(i) }); if (c.wrong.includes(i)) b.className = 'wrong'; if (done && String(i) === q.answer) b.className = 'right'; b.addEventListener('click', () => submit(String(i))); grp.append(b); inputs.push(b); });
      stage.append(grp);
    } else {
      const row = (label, id, cls, ph) => { const inp = h('input', { type: 'text', id, class: cls || '', inputmode: q.kind === 'num' ? 'decimal' : 'text', autocomplete: 'off', autocapitalize: 'off', spellcheck: 'false', placeholder: ph || '', disabled: done, 'aria-describedby': 'apq-' + here.replace(/\W/g, '') }); inputs.push(inp); return h('label', { class: 'ap-field', for: id }, label, h('span', { class: 'ap-inwrap' }, q.pre ? h('span', { class: 'ap-aff', text: q.pre }) : null, inp, q.unit ? h('span', { class: 'ap-aff', text: q.unit }) : null)); };
      if (q.kind === 'qr') form.append(row('Quotient', 'apa1', 'short', ''), row('Remainder', 'apa2', 'short', '0'));
      else form.append(row('Your answer', 'apa1', '', q.kind === 'frac' ? (q.form === 'mixed' ? 'e.g. 2 1/3' : 'e.g. 3/4') : q.kind === 'ratio' ? 'e.g. 3:5' : q.kind === 'pair' ? 'e.g. 3, 5' : ''));
      const check = h('button', { class: 'ap-btn pri', type: 'submit', text: 'Check my answer', disabled: done }); inputs.push(check); form.append(check);
      stage.append(form);
      form.addEventListener('submit', e => { e.preventDefault(); if (c.resolved) return; const v = q.kind === 'qr' ? { q: form.querySelector('#apa1').value, r: form.querySelector('#apa2').value } : form.querySelector('#apa1').value; if (q.kind === 'qr' ? !v.q.trim() : !String(v).trim()) { msg.className = 'ap-msg bad'; msg.textContent = 'Type your answer first.'; return; } submit(v); });
    }
    const hint = h('button', { class: 'ap-btn ghost', type: 'button', disabled: done || c.hints >= q.hints.length, text: c.hints >= q.hints.length ? 'All hints shown' : c.hints ? 'One more hint' : 'Give me a hint' });
    const reveal = h('button', { class: 'ap-btn ghost', type: 'button', disabled: done, text: 'Show me how' });
    const next = h('button', { class: 'ap-btn pri', type: 'button', hidden: !done, text: st.index === SETLEN - 1 ? 'See how I did' : 'Next question →' });
    ctl.append(hint, reveal, h('span', { class: 'sp' }), next);
    main.replaceChildren(top, pips, stage, msg, hints, ctl, steps, h('p', { class: 'ap-note', text: 'Hints are fine! Answers you get right on the first try, with a hint, or after a worked solution are counted separately, so the practice can fit you.' }));
    if (c.hints) hints.textContent = q.hints.slice(0, c.hints).map((t, i) => `Hint ${i + 1}: ${t}`).join('  ');
    if (done) { showDone(q, msg, steps); }
    else if (c.wrong.length || c.tries) { /* resumed mid-question */ }

    hint.addEventListener('click', () => { if (c.resolved) return; c.hints = Math.min(c.hints + 1, q.hints.length); saveSet(); hints.textContent = q.hints.slice(0, c.hints).map((t, i) => `Hint ${i + 1}: ${t}`).join('  '); hint.disabled = c.hints >= q.hints.length; hint.textContent = c.hints >= q.hints.length ? 'All hints shown' : 'One more hint'; });
    reveal.addEventListener('click', () => resolve(true));
    next.addEventListener('click', () => { if (!c.resolved) return; if (st.index === SETLEN - 1) finish(); else { st.index++; st.last = c.skill; pick(); saveSet(); render(); focusFirst(); } });
    if (!done) { main._focus = () => (inputs[0] && inputs[0].focus && inputs[0].focus()); }
    else main._focus = () => next.focus();

    function submit(v) {
      const r = E.check(q, v);
      if (r.invalid) { msg.className = 'ap-msg bad'; msg.textContent = r.text; say(r.text); return; }
      c.tries++;
      if (r.ok) { resolve(false); return; }
      if (q.kind === 'choice') { c.wrong.push(+v); inputs.forEach(b => { if (b.dataset && b.dataset.i === String(v)) { b.disabled = true; b.className = 'wrong'; } }); }
      msg.className = 'ap-msg bad'; msg.textContent = 'Not yet. ' + (r.text || q.hints[0] || 'Try again.'); say(msg.textContent); saveSet();
      if (q.kind === 'qr') form.querySelector('#apa1').select(); else if (inputs[0] && inputs[0].select) inputs[0].select();
    }
    function resolve(revealed) {
      if (c.resolved) return; c.resolved = true; c.revealed = revealed;
      const outcome = revealed ? 'revealed' : (c.tries === 1 && c.hints === 0) ? 'independent' : 'supported';
      st.outcomes.push(outcome);
      const change = E.record(rec(c.skill), outcome); c.change = change; saveM(); saveSet();
      render(); if (change.levelUp) say(`Level up! Now level ${rec(c.skill).level}.`);
      main._focus && main._focus();
    }
  }
  function showDone(q, msg, steps) {
    const c = st.cur, outcome = st.outcomes[st.index] || (c.revealed ? 'revealed' : 'supported');
    msg.className = 'ap-msg ' + (c.revealed ? '' : 'good');
    const lines = { independent: 'Right on your first try. Nice thinking!', supported: 'Correct. Your hint or second try helped you get there.', revealed: `Here is how it works. The answer is ${q.answerText}. Try the next one yourself.` };
    msg.textContent = lines[outcome];
    if (c.change && c.change.levelUp) msg.append(h('span', { class: 'ap-up', text: `Level up! Now level ${rec(c.skill).level}` }));
    if (c.change && c.change.levelDown) msg.append(h('span', { class: 'ap-up', style: 'background:var(--ap-muted)', text: `Easing to level ${rec(c.skill).level}` }));
    steps.hidden = false; steps.replaceChildren(h('strong', { text: 'Work through the thinking' }), h('ol', {}, q.steps.map(t => h('li', { text: t }))));
  }
  const focusFirst = () => setTimeout(() => main._focus && main._focus(), 20);

  /* ----- finishing a set ----- */
  function finish() {
    st.done = true; mastery.sets++; saveM(); saveSet();
    const first = st.outcomes.filter(o => o === 'independent').length;
    const p = store.get(PKEY, {}), prev = p[here];
    if (!prev || first / SETLEN >= prev.score / prev.total) { p[here] = { score: first, total: SETLEN, at: Date.now(), via: 'adaptive' }; store.set(PKEY, p); }
    tickLesson(p[here]);
    render(); focusFirst();
  }
  function tickLesson(p) {
    const hd = document.querySelector('.topic-heading h1'); if (!hd || !p) return; const stars = f => (f >= .9 ? 3 : f >= .7 ? 2 : 1);
    const n = stars(p.score / p.total), txt = `✓ Practice done · best ${p.score}/${p.total} ${'★'.repeat(n)}${'☆'.repeat(3 - n)}`; let chip = document.querySelector('.done-chip');
    if (chip) chip.textContent = txt; else { chip = h('span', { class: 'done-chip', text: txt }); hd.after(chip); }
  }
  function renderSummary() {
    const cnt = k => st.outcomes.filter(o => o === k).length, first = cnt('independent');
    const weak = E.weakest(skills, mastery.records) || (skills.filter(s => rec(s).seen).sort((a, b) => E.rate(rec(a)) - E.rate(rec(b)))[0]);
    const pips = h('div', { class: 'ap-pips', role: 'img', 'aria-label': 'All questions answered' }, st.outcomes.map(o => h('i', { class: o })));
    const msg = first >= 7 ? 'Wow, you really know this. Try a harder skill or head to the next lesson.' : first >= 5 ? 'Strong set! A little more practice will lock it in.' : 'Good effort. Practice is how it sticks. Try a focused set on the skill below.';
    const next = h('div', { class: 'ap-next' }, h('strong', { text: 'Your next step: ' }), weak ? `${E.SK[weak].label} is your best one to practise next.` : 'Try another set.');
    const acts = h('div', { class: 'ap-actions' }, weak ? h('button', { class: 'ap-btn pri', type: 'button', text: `Practise ${E.SK[weak].label.toLowerCase()}`, onclick: () => { newSet(weak); focusFirst(); } }) : null, h('button', { class: 'ap-btn', type: 'button', text: 'New mixed set', onclick: () => { newSet(null); focusFirst(); } }));
    main.replaceChildren(h('div', { class: 'ap-toprow' }, h('span', { text: 'Set complete' }), h('span', { class: 'ap-level' }, `${first} of ${SETLEN} on the first try`)), pips,
      h('h3', { class: 'ap-q', style: 'margin:.8rem 0 0', text: 'Here is what you worked through.' }),
      h('div', { class: 'ap-sum' }, h('div', { class: 'g' }, h('strong', { text: first }), h('span', { text: 'First try' })), h('div', {}, h('strong', { text: cnt('supported') }), h('span', { text: 'With support' })), h('div', {}, h('strong', { text: cnt('revealed') }), h('span', { text: 'Worked solution' }))),
      h('p', { class: 'ap-msg', text: msg }), next, acts, h('p', { class: 'ap-note', text: 'This is a guide for your next practice, not a mark. Your progress stays on this device, and the lesson now has a check mark on the unit page.' }));
    main._focus = () => (acts.querySelector('button') || {}).focus && acts.querySelector('button').focus();
  }

  if (!st || st.v !== 1 || st.cur == null || (!st.done && (!E.SK[st.cur.skill] || !skills.includes(st.cur.skill)))) newSet(null); else render();
}
})();

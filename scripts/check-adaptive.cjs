// Tests for the Grade 5 adaptive-practice engine (site/assets/adaptive-engine.js).
// 1. every skill x level x many seeds builds a complete question whose own answer key passes check()
// 2. wrong answers are rejected; choices have exactly one right answer and no duplicates
// 3. `node scripts/check-adaptive.cjs --dump out.json` writes the questions so scripts/verify_adaptive.py can recompute every answer independently
const assert = require('node:assert/strict'), fs = require('fs'), path = require('path');
const E = require(path.join(__dirname, '../site/assets/adaptive-engine.js'));
const ids = Object.keys(E.SK), dump = [], per = {};
let n = 0;
for (const id of ids) for (const L of [1, 2, 3]) for (let seed = 1; seed <= 120; seed++) {
  const q = E.generate(id, L, seed * 7919 + L);
  n++; per[id] = (per[id] || new Set()); per[id].add(q.prompt + '|' + (q.answerText));
  assert.ok(q.prompt && q.prompt.length > 3, `${id} L${L} s${seed}: no prompt`);
  assert.ok(q.hints.length >= 1, `${id}: needs a hint`); assert.ok(q.steps.length >= 1, `${id}: needs worked steps`);
  assert.ok(!/undefined|NaN|\[object|Infinity/.test(JSON.stringify([q.prompt, q.hints, q.steps, q.choices, q.answerText])), `${id} L${L} s${seed}: bad text ${q.prompt} ${q.answerText}`);
  let right;
  if (q.kind === 'choice') { right = q.answer; assert.equal(new Set(q.choices).size, q.choices.length, `${id}: duplicate choices ${q.choices}`); assert.ok(q.choices[+q.answer] === q.answerText, `${id}: answerText mismatch`); for (let i = 0; i < q.choices.length; i++) assert.equal(E.check(q, String(i)).ok, i === +q.answer, `${id} choice ${i} of ${q.choices}`); }
  else if (q.kind === 'qr') { assert.ok(E.check(q, { q: q.answerQ, r: q.answerR }).ok, `${id}: qr key`); assert.ok(!E.check(q, { q: String(+q.answerQ + 1), r: q.answerR }).ok); }
  else if (q.kind === 'frac') { const t = q.answerText; assert.ok(E.check(q, t).ok, `${id} L${L} s${seed}: key '${t}' fails its own check; ${q.prompt}`); }
  else { assert.ok(E.check(q, q.answer).ok, `${id}: key ${q.answer} fails`); if (q.kind === 'num') assert.ok(!E.check(q, String(+q.answer + 1)).ok, `${id}: off-by-one accepted`); }
  assert.ok(!E.check(q, q.kind === 'choice' ? '99' : q.kind === 'qr' ? { q: 'x', r: '' } : 'zzz').ok);
  dump.push({ id, L, seed: seed * 7919 + L, kind: q.kind, prompt: q.prompt, answer: q.answer, answerQ: q.answerQ, answerR: q.answerR, choices: q.choices, form: q.form, ans: q.ans, meta: q.meta });
}
for (const id of ids) assert.ok(per[id].size >= 12, `${id}: only ${per[id].size} different questions in 360 tries; needs more variety`);
// wrong-answer diagnoses: common slips get a specific message, not just a hint
{ let found = { ooo: 0, add: 0, eq: 0 };
  for (let seed = 1; seed < 400; seed++) {
    const o = E.generate('wn-ooo', 1, seed); if (o.wrong.length) { found.ooo++; const r = E.check(o, o.wrong[0][0]); assert.ok(!r.ok && /left to right/.test(r.text), 'left-to-right slip is named'); }
    const a = E.generate('fr-add', 1, seed); if (a.wrong && a.wrong.length) { found.add++; const r = E.check(a, a.wrong[0][0]); assert.ok(!r.ok && /bottom number/.test(r.text), 'added-the-bottoms slip is named'); }
    const e = E.generate('al-solve', 1, seed); if (e.wrong.length) { found.eq++; assert.ok(/opposite/.test(E.check(e, e.wrong[0][0]).text)); }
  }
  assert.ok(found.ooo > 20 && found.add > 20 && found.eq > 20, 'diagnoses actually occur: ' + JSON.stringify(found)); }
// mastery bookkeeping
const rec = E.blank(); for (let i = 0; i < 3; i++) E.record(rec, 'independent'); assert.equal(rec.level, 2, 'three first-tries level up');
E.record(rec, 'revealed'); const r2 = E.record(rec, 'supported'); assert.equal(rec.level, 1, 'two misses level down'); assert.ok(r2.levelDown);
assert.equal(E.mastery(E.blank()), 0);
// the built lesson pages: the practice step keeps its quiz, the adaptive card comes right after it, nothing else moved
const dist = path.join(__dirname, '../dist'), cfg = JSON.parse(fs.readFileSync(path.join(__dirname, '../content/adaptive-practice.json')));
let pages = 0;
if (fs.existsSync(dist)) for (const [lesson, skills] of Object.entries(cfg.lessons)) {
  const f = path.join(dist, lesson); assert.ok(fs.existsSync(f), 'mapped lesson exists: ' + lesson); const html = fs.readFileSync(f, 'utf8'); pages++;
  assert.ok(skills.every(s => E.SK[s]), `${lesson}: unknown skill in ${skills}`);
  const iq = html.indexOf('id="practice"'), ia = html.indexOf('id="adaptive"'), ig = html.indexOf('id="guided"'), ic = html.indexOf('id="connections"');
  assert.ok(iq > 0 && ia > iq, `${lesson}: adaptive card must follow the existing Practice quiz`); assert.ok(ig < 0 || ig < iq, `${lesson}: guided practice stays before practice`); assert.ok(ic < 0 || ia < ic, `${lesson}: adaptive card stays before Connections`);
  assert.ok(html.includes('adaptive-engine.js') && html.includes('adaptive-practice.js') && html.includes('adaptive-practice.css'), `${lesson}: assets linked`);
  assert.equal((html.match(/id="adaptive"/g) || []).length, 1);
  assert.ok(!/id="practice"[^>]*data-adaptive/.test(html), 'existing quiz section untouched');
}
const di = process.argv.indexOf('--dump'); if (di > 0) fs.writeFileSync(process.argv[di + 1], JSON.stringify(dump));
console.log(`PASS: ${pages} built lesson pages checked; ${n} generated questions across ${ids.length} skills; every key passes its own check, wrong answers rejected, choices unique, variety >= 12 each.`);

// Checks the generated assessment: banks, checkpoints, answer keys, hub cards and the "Keep it fresh" cards.
// Run after `python3 scripts/build.py`:  node scripts/check-assessment.cjs
const fs = require('fs'), path = require('path');
const DIST = path.join(__dirname, '..', 'dist'), UNITS = path.join(__dirname, '..', 'content', 'units');
let bad = 0, n = 0;
const fail = m => { bad++; console.error('FAIL ' + m); };
const site = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'content', 'site.json')));
const read = p => fs.readFileSync(path.join(DIST, p), 'utf8');
for (const subj of site.subjects) for (const u of subj.units) {
  const uf = path.join(UNITS, u.id + '.json'); if (!fs.existsSync(uf)) continue;
  const unit = JSON.parse(fs.readFileSync(uf)), dir = path.dirname(unit.path);
  n++;
  // every lesson has a practice quiz (Regions calls it `check`), so every lesson can be completed and earn the badge
  for (const l of unit.lessons) if (!(l.practice || l.check || []).length) fail(`${unit.id}/${l.slug}: lesson has no practice questions`);
  // bank
  const bp = path.join(DIST, 'assets/banks', u.id + '.json');
  if (!fs.existsSync(bp)) { fail(u.id + ': no bank'); continue; }
  const bank = JSON.parse(fs.readFileSync(bp));
  if (bank.items.length < 12) fail(`${u.id}: bank too small (${bank.items.length})`);
  const ids = new Set();
  for (const it of bank.items) {
    if (ids.has(it.id)) fail(`${u.id}: duplicate id ${it.id}`); ids.add(it.id);
    if (!(it.a >= 0 && it.a < it.c.length)) fail(`${u.id}: bad answer index: ${it.q}`);
    if (it.f.length !== it.c.length || it.f[it.a] !== '') fail(`${u.id}: feedback misaligned: ${it.q}`);
    if (new Set(it.c).size !== it.c.length) fail(`${u.id}: repeated choice: ${it.q}`);
    if (it.g >= bank.lessons.length) fail(`${u.id}: bad lesson index: ${it.q}`);
  }
  // pages
  for (const f of ['checkpoint.html', 'answer-key.html']) if (!fs.existsSync(path.join(DIST, dir, f))) fail(`${u.id}: missing ${f}`);
  const cp = read(path.join(dir, 'checkpoint.html'));
  const m = cp.match(/data-checkpoint="([^"]+)"/); if (!m) { fail(u.id + ': checkpoint has no data'); continue; }
  const cfg = JSON.parse(m[1].replace(/&quot;/g, '"').replace(/&amp;/g, '&'));
  if (cfg.paper.length < 8 || cfg.paper.length > 12) fail(`${u.id}: checkpoint has ${cfg.paper.length} questions`);
  const gs = cfg.paper.map(id => bank.items.find(i => i.id === id)?.g);
  if (gs.includes(undefined)) fail(u.id + ': checkpoint id not in bank');
  const core = gs.filter(g => g >= 0), dup = core.length - new Set(core).size;
  if (bank.lessons.filter(l => !l.x).length >= cfg.paper.length && dup > 0) fail(`${u.id}: checkpoint repeats a lesson`);
  if (!/class="cp-paper"/.test(cp)) fail(u.id + ': no paper copy');
  if (!/id="show-it"/.test(cp)) fail(u.id + ': no show-it section');
  const ak = read(path.join(dir, 'answer-key.html'));
  if ((ak.match(/class="ak-ans"/g) || []).length !== bank.items.length) fail(`${u.id}: answer key does not list every question`);
  // hub links to both pages and keeps its mixed review and challenge
  const hub = read(unit.path);
  if (!hub.includes('id="checkpoint"') || !hub.includes('checkpoint.html') || !hub.includes('answer-key.html')) fail(u.id + ': hub card missing');
  if (!hub.includes('id="review"') || !hub.includes('id="challenge"')) fail(u.id + ': hub lost its review or challenge');
  // non-Math lessons carry the review card; Math lessons do not
  for (const l of unit.lessons) {
    const h = read(l.path), has = h.includes('data-retrieve=');
    if (subj.id === 'math' ? has : !has) fail(`${l.path}: Keep it fresh card ${has ? 'on a Math lesson' : 'missing'}`);
  }
}
console.log(`Assessment: ${n} units checked, ${bad} problems`);
process.exit(bad ? 1 : 0);

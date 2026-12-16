// Checks for the walkable world at site/worlds/ancient-world (pure data and terrain, no browser).
// Run: node scripts/check-world.mjs
import fs, { readFileSync } from 'node:fs';
import { STOPS } from '../site/worlds/ancient-world/data.js';
import { WORLD, START, canWalk, walkHeight, latOf, lonOf, PAD } from '../site/worlds/ancient-world/terrain.js';

const unit = JSON.parse(readFileSync(new URL('../content/units/ancient-civilizations.json', import.meta.url)));
const slugs = new Set(unit.lessons.map(l => l.slug));
let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log('FAIL ' + m); } };

ok(STOPS.length === 12, 'twelve stops');
ok(new Set(STOPS.map(s => s.id)).size === STOPS.length, 'stop ids are unique');
const inWorld = (x, z) => x > WORLD.minX && x < WORLD.maxX && z > WORLD.minZ && z < WORLD.maxZ;
ok(inWorld(START.x, START.z), 'start is inside the world');
for (const s of STOPS) {
  ok(slugs.has(s.slug), `${s.id}: lesson ${s.slug} exists in the unit`);
  const [x, z] = s.anchor;
  ok(inWorld(x, z) && canWalk(x, z, x, z), `${s.id}: anchor can be stood on`);
  ok(Number.isFinite(walkHeight(x, z)), `${s.id}: anchor has ground`);
  ok(s.text.length > 40 && s.text.length < 260 && s.think.length > 20, `${s.id}: card text is a sensible length`);
  // every combination of control values gives a readout
  const combos = s.controls.reduce((acc, c) => acc.flatMap(v => (c.type === 'slider' ? [c.min, Math.round((c.min + c.max) / 2), c.max] : c.type === 'toggles' ? [[], c.options.map(o => o.id)] : c.options.map(o => o.id)).map(x => ({ ...v, [c.id]: x }))), [{}]);
  for (const v of combos) { let r = ''; try { r = s.read(v); } catch (e) { r = ''; } ok(typeof r === 'string' && r.length > 15, `${s.id}: readout for ${JSON.stringify(v)}`); }
  const lesson = unit.lessons.find(l => l.slug === s.slug);
  ok(lesson && lesson.world_stop && lesson.world_stop.stop === s.id && lesson.world_stop.n === STOPS.indexOf(s) + 1, `${s.id}: lesson links back to this stop`);
}
// the twelve civilization districts
const { CIVS, MEDIA } = await import('../site/worlds/ancient-world/civdata.js');
const { DISTRICTS } = await import('../site/worlds/ancient-world/terrain.js');
const fs2 = await import('node:fs');
ok(CIVS.length === 12 && DISTRICTS.length === 12, 'twelve civilizations, each with a district');
let nPeople = 0, nArt = 0;
for (const c of CIVS) {
  const pad = DISTRICTS.find(d => d.id === c.id); ok(!!pad, `${c.id}: has a district pad`); if (!pad) continue;
  const s = pad.x > 0 ? 1 : -1, ax = pad.x - s * 13, az = pad.z;
  ok(inWorld(ax, az) && canWalk(ax, az, ax, az), `${c.id}: district entrance can be stood on`);
  ok(c.ideas.length >= 3 && c.wow && c.legacy && c.when && c.where, `${c.id}: has ideas, a wow fact and a legacy`);
  ok(c.lessons.length > 0 && c.lessons.every(l => slugs.has(l.slug)), `${c.id}: lessons exist in the unit`);
  ok(c.artifacts.length >= 3 && c.artifacts.every(a => a.about && a.use && a.result), `${c.id}: three or more artifacts to use`);
  for (const a of c.artifacts.filter(a => a.scan)) ok(a.scan.credit && a.scan.licence === 'CC0' && a.scan.parts.every(p => ['', '.thumb'].every(s => fs.existsSync(new URL(`../site/worlds/ancient-world/scans/${p}${s}.glb`, import.meta.url)))), `${c.id}: scan ${a.scan.id} has its files, credit and licence`);
  ok(c.people.length >= 1, `${c.id}: someone to talk with`);
  for (const p of c.people) { nPeople++; ok(p.ask.length >= 3 && p.ask.every(q => q.q && q.a), `${p.slug}: questions and answers`); if (!p.guide) ok(slugs.has('meet-' + p.slug), `${p.slug}: meet page exists`); else ok(p.imagined, `${p.slug}: guide is marked imagined`); if (p.photo) ok(fs2.existsSync(new URL('../site/worlds/ancient-world/' + p.photo.src, import.meta.url)) && p.photo.credit && p.photo.alt, `${p.slug}: photo file, alt and credit`); }
  nArt += c.artifacts.length;
}
for (const s of STOPS) { const m = MEDIA[s.slug]; if (m && m.tool) ok(fs2.existsSync(new URL(`../site/interactives/${m.tool.name}/index.html`, import.meta.url)), `${s.id}: interactive ${m.tool.name} exists`); if (m && m.video) ok(/^[\w-]{11}$/.test(m.video.id), `${s.id}: video id looks right`); }
ok(Math.abs(latOf(PAD.survey.z) - 30) < 1e-9 && Math.abs(lonOf(PAD.survey.x) - 31) < 1e-9, 'the map stone stands at 30°N 31°E');
ok(latOf(PAD.survey.z - 20) > 30 && lonOf(PAD.survey.x + 20) > 31, 'north is up the road and east is to the right');
ok(unit.world && unit.world.name === 'ancient-world', 'the unit hub features the world');
console.log(fails ? `${fails} world check(s) failed` : `World checks passed (${STOPS.length} stops, ${CIVS.length} civilizations, ${nPeople} people, ${nArt} artifacts).`);
process.exit(fails ? 1 : 0);

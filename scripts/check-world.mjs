// Checks for the walkable world at site/worlds/ancient-world (pure data and terrain, no browser).
// Run: node scripts/check-world.mjs
import { readFileSync } from 'node:fs';
import { STOPS, PEOPLE } from '../site/worlds/ancient-world/data.js';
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
ok(PEOPLE.length === 12, 'twelve people');
for (const p of PEOPLE) { ok(slugs.has('meet-' + p.slug), `person ${p.slug}: meet page exists`); ok(inWorld(p.x, p.z), `person ${p.slug}: inside the world`); }
ok(Math.abs(latOf(PAD.survey.z) - 30) < 1e-9 && Math.abs(lonOf(PAD.survey.x) - 31) < 1e-9, 'the map stone stands at 30°N 31°E');
ok(latOf(PAD.survey.z - 20) > 30 && lonOf(PAD.survey.x + 20) > 31, 'north is up the road and east is to the right');
ok(unit.world && unit.world.name === 'ancient-world', 'the unit hub features the world');
console.log(fails ? `${fails} world check(s) failed` : `World checks passed (${STOPS.length} stops, ${PEOPLE.length} people).`);
process.exit(fails ? 1 : 0);

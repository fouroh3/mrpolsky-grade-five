// Checks for the Math and Science "step inside" worlds (water-cycle, digestion, number-line-city).
// Pure models are tested in Node; stop ids and lesson links are read from the files. Run: node scripts/check-worlds-ms.mjs
import fs from 'node:fs';
const root = new URL('../', import.meta.url);
const read = p => fs.readFileSync(new URL(p, root), 'utf8');
let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log('FAIL ' + m); } };
const W = {
  'water-cycle': { unit: 'weather-climate' },
  'digestion': { unit: 'body-systems' },
  'number-line-city': { unit: 'place-value' },
};
// --- models
const wc = await import('../site/worlds/water-cycle/model.js');
ok(Math.abs(wc.LAPSE_U - 0.325) < 1e-9, 'lapse rate is 6.5 C per km at 50 m a unit');
let w = wc.initialWeather(); for (let i = 0; i < 4000; i++) w = wc.stepWeather(w, 0.05) || w;
ok(w.humidity > 0.3 && w.humidity < 0.95, 'weather settles to a sensible humidity');
ok(wc.cloudBase(0.9) < wc.cloudBase(0.3), 'humid air makes lower clouds');
ok(wc.snowLine(0) === 0 && wc.snowLine(9) > 20, 'snow line rises with temperature');
for (const [x, z] of [[-47, 12], [18, -2], [62, -30], [50, -6], [30, -4]]) ok(Number.isFinite(wc.groundAt(x, z)), `water-cycle anchor ${x},${z} has ground`);
const dg = await import('../site/worlds/digestion/model.js');
const c3 = dg.chew(3); ok(c3.pieces === 512 && c3.edge === 0.125 && c3.surface === 8, 'three chews: 512 pieces, 1/8 edge, 8x surface');
ok(dg.ORGANS.length === 5, 'five organs');
ok(dg.timeLabel(10).length > 0 && dg.nutrientsLeft(0) === 1 && dg.nutrientsLeft(6) < 0.05, 'digestion maths');
const nl = await import('../site/worlds/number-line-city/model.js');
ok(nl.fmt(2.3549999, 3) === '2.355', 'fmt rounds to a place');
const f = nl.fractions(0.375); ok(f.simple[0] === 3 && f.simple[1] === 8, 'fractions(0.375) simplifies to 3/8');
for (const m of nl.MISSIONS) ok(nl.decimalsOf(m.to) <= 3, 'mission target has at most 3 decimals');
ok(nl.LANDMARKS.length >= 8, 'fraction landmarks exist');
// --- stops and links
for (const [name, info] of Object.entries(W)) {
  const dir = `site/worlds/${name}/`;
  const html = read(dir + 'index.html');
  ok(/noindex/.test(html), `${name}: index.html is noindex`);
  const main = read(dir + 'main.js');
  const ids = [...main.matchAll(/\{ id: '([a-z-]+)', n: (\d+)/g)].map(m => m[1]);
  ok(ids.length >= 5, `${name}: has at least five stops`);
  const unit = JSON.parse(read(`content/units/${info.unit}.json`));
  ok(unit.world && unit.world.name === name, `${name}: unit ${info.unit} has the hub feature`);
  const linked = unit.lessons.filter(l => l.world_stop && l.world_stop.name === name);
  ok(linked.length >= 1, `${name}: at least one lesson links in`);
  for (const l of linked) ok(ids.includes(l.world_stop.stop), `${name}: lesson ${l.slug} links to a real stop (${l.world_stop.stop})`);
  const lesson = main.match(/LESSON\s*=\s*'([^']+)'/);
  ok(!!lesson, `${name}: links back to a lesson`);
  if (unit.world && unit.world.image) ok(fs.existsSync(new URL('site/' + unit.world.image, root)), `${name}: hub picture ${unit.world.image} exists`);
}
for (const f of ['walk.js', 'world.css', 'math.js', 'kit.js', 'three.module.min.js']) ok(fs.existsSync(new URL('site/worlds/shared/' + f, root)), `shared/${f} exists`);
console.log(fails ? `${fails} failed` : 'worlds-ms: all checks passed');
process.exit(fails ? 1 : 0);

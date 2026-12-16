// The Water Cycle Walk: stops, the guided ride and the weather controls.
import { startWorld, THREE, ui, el, clamp, lerp } from '../shared/walk.js';
import { fmtInt } from '../shared/math.js';
import { buildScene, SUN_DIR } from './scene.js';
import { groundAt, riverZ, riverY, RIVER_X0, RIVER_X1, initialWeather, stepWeather, evapRate, cloudBase, snowLine, tempAt, fallKind, UNIT_M, LAPSE, LAPSE_U, CLOUD_THICK, leafSeconds, spread, riverHalf } from './model.js';

const LESSON = '../../science/weather-climate/water-cycle.html';
const W = initialWeather(); const view = { forest: 1 };
let S = null;                       // the scene handles, once built
const m = u => fmtInt(u * UNIT_M);  // metres from world units, rounded
const word = (v, a) => a[Math.min(a.length - 1, Math.floor(v * a.length))];
const setSun = v => { W.sun = v; if (S) S.applySun(v); };
const setTemp = v => { W.temp = v; };
const tour = { u: 0, on: false, pts: null, curve: null, caps: [], speed: 6.5, hold: 0, len: 0, yaw: 0, pitch: 0 };

// ---- the stops ------------------------------------------------------------------------------------------
const stops = [
  { id: 'evaporation', n: 1, short: 'The sea', title: 'The Sun heats the sea', kicker: 'Step 1 · Evaporation', color: '#f2a516', anchor: [-47, 12], look: [-95, 7, -2], pinAt: new THREE.Vector3(-80, 9, -4),
    text: 'Sunlight warms the ocean. Warm water particles move faster and some escape into the air as <b>water vapour</b>, an invisible gas. That is <b>evaporation</b>. The glowing specks are drawn to show vapour, which you really cannot see.',
    think: 'The Sun is the engine of the water cycle. What would happen to the whole cycle if the Sun gave less heat?',
    build(body) {
      const read = ui.read(), upd = () => { const e = evapRate(W.sun, W.temp); read.set(`Sun power <b>${Math.round(W.sun * 100)}%</b>: evaporation is <b>${word(e, ['almost none', 'weak', 'moderate', 'strong'])}</b>. ${W.sun < 0.15 ? 'With no Sun the specks stop and the clouds slowly fade.' : 'Watch the specks rise toward the cloud layer.'}`); };
      body.append(ui.slider({ label: 'Sun power', min: 0, max: 100, step: 5, value: W.sun * 100, fmt: v => v + '%', track: 'linear-gradient(90deg,#6c7a90,#ffd166)', on: v => { setSun(v / 100); upd(); } }), read);
      upd(); const b = el('button', 'btn primary', '▶ Ride a drop around the whole cycle'); b.type = 'button'; b.style.marginTop = '.6rem'; b.addEventListener('click', () => S && window.__world.ctx.tour.set(true)); body.append(b);
    } },
  { id: 'transpiration', n: 2, short: 'The forest', title: 'Trees release water too', kicker: 'Step 1 · Transpiration', color: '#2e9e5b', anchor: [18, -2], look: [-14, 7, 28], pinAt: new THREE.Vector3(-14, 10, 28),
    text: 'Roots pull water out of the soil. It travels up the trunk and out through tiny holes in the leaves as vapour. This is <b>transpiration</b>. A forest is like a thousand small pumps lifting water into the air.',
    think: 'Where does a tree get the water that it gives off? Think about the soil, rain and rivers.',
    build(body) {
      const read = ui.read(), upd = () => read.set(view.forest ? 'The forest is <b>standing</b>. Vapour rises from the sea <i>and</i> from the leaves.' : 'The forest is <b>cleared</b>. Only the sea adds vapour, so less water reaches the air.');
      body.append(ui.buttons('The forest', [{ label: '🌲 Standing', value: 1, on: !!view.forest }, { label: 'Cleared', value: 0, on: !view.forest }], it => { view.forest = it.value; S.layoutTrees(!!it.value); S.shadowDirty(); upd(); }), read); upd();
    } },
  { id: 'condensation', n: 3, short: 'The cloud ridge', title: 'Rising air cools and clouds form', kicker: 'Step 2 · Condensation', color: '#6f9bd1', anchor: [62, -30], look: [36, 17, -42], pinAt: new THREE.Vector3(36, 24, -42),
    text: 'Warm, moist air rises. The higher it goes, the colder it gets. When it is cool enough, the vapour turns back into tiny drops of liquid water. That is <b>condensation</b>, and a cloud is billions of those drops. Lift the air parcel to find out where it happens.',
    think: 'Look at the ring: it is the cloud base today. Raise the Sun power at stop 1 and come back. What happens to the cloud base?',
    build(body) {
      const read = ui.read(); let alt = Math.max(10, S.parcel.position.y);
      const upd = () => {
        const a = alt, T = tempAt(W.temp, a), base = cloudBase(W.humidity), Td = W.temp - spread(W.humidity), cond = a >= base - 0.2;
        read.set(`Height <b>${m(a)} m</b>. Air <b>${T.toFixed(1)} °C</b>. Dew point <b>${Td.toFixed(1)} °C</b> (the temperature where vapour turns to drops). ${cond ? '<b>It is at or below the dew point, so a cloud forms.</b>' : 'Still warmer than the dew point, so the vapour stays invisible.'} Cloud base today: <b>${m(base)} m</b>.`);
        S.parcel.position.y = a; S.parcel.userData.cond = cond;
      };
      body.append(ui.slider({ label: 'Lift the air parcel', min: 10, max: 60, step: 0.5, value: alt, fmt: v => m(v) + ' m', track: 'linear-gradient(90deg,#8fc1ff,#e8f2ff)', on: v => { alt = v; upd(); } }), read);
      const note = ui.text('<small>Rounded teaching numbers: air cools about ' + LAPSE + ' °C for every 1000 m it rises. The land is drawn at one height scale: 1 unit = ' + UNIT_M + ' m.</small>'); body.append(note); upd();
      S.parcel.userData.refresh = upd;
    } },
  { id: 'precipitation', n: 4, short: 'The mountain', title: 'Water falls as rain or snow', kicker: 'Step 3 · Precipitation', color: '#5a6fd6', anchor: [50, -6], look: [108, 36, -8], pinAt: new THREE.Vector3(100, 40, -8),
    text: 'When cloud drops join and grow heavy, they fall as <b>precipitation</b>: rain, snow, sleet or hail. Whether it falls as rain or snow depends on the air temperature all the way down. Change it and watch the snow line move.',
    think: 'At the bottom of the mountain it is warm. At the top it is freezing. Where does a snowflake turn into rain?',
    build(body) {
      const read = ui.read(), upd = () => {
        const line = snowLine(W.temp), base = cloudBase(W.humidity), k = fallKind(W);
        const what = { none: 'Not much is falling: the cloud has not built up enough moisture yet.', rain: 'The air is warm all the way down, so it falls as <b>rain</b>.', snow: 'The air is below 0 °C all the way down, so it falls as <b>snow</b>.', melt: 'It starts as <b>snow</b> in the cold top of the cloud and <b>melts into rain</b> below the snow line.' }[k];
        read.set(`Air at sea level <b>${Math.round(W.temp)} °C</b>. Snow line (0 °C) at <b>${line < 0.5 ? 'the ground' : m(line) + ' m'}</b>. ${what}`);
        S.recolor(line);
      };
      body.append(ui.slider({ label: 'Air temperature at sea level', min: -10, max: 25, step: 1, value: W.temp, fmt: v => v + ' °C', track: 'linear-gradient(90deg,#9cc4ff,#ffe08a,#ff9a5a)', on: v => { setTemp(v); upd(); } }), read); upd();
      const row = ui.buttons('Try a season', [{ label: '❄ Winter −8', t: -8 }, { label: '🌱 Spring 4', t: 4 }, { label: '☀ Summer 20', t: 20 }], it => { setTemp(it.t); body.querySelector('input[type=range]').value = it.t; body.querySelector('output').textContent = it.t + ' °C'; upd(); }); body.append(row);
    } },
  { id: 'collection', n: 5, short: 'The river', title: 'Water collects and flows back', kicker: 'Step 4 · Collection', color: '#1f9bb5', anchor: [30, -4], look: [24, 4, -15], pinAt: new THREE.Vector3(22, 8, -15),
    text: 'Rain and melted snow run downhill into streams and rivers, soak into the ground, and fill lakes. Most of it ends up in the ocean. This is <b>collection</b>. Then the Sun heats it again and the cycle starts over.',
    think: 'A leaf takes a long time to float to the sea. Where could a drop of water wait on the way (a lake, glacier or underground)?',
    build(body) {
      const read = ui.read(), secs = () => leafSeconds(S.flowOf(W)), upd = () => read.set(`River flow: <b>${word(clamp(S.flowOf(W) / 1.5, 0, 0.99), ['slow', 'steady', 'quick', 'fast'])}</b> (${W.precip > 0.05 ? 'the rain is feeding it' : 'it is dry, so it is low'}). A leaf floats the river in about <b>${Math.round(secs())} s</b>.`);
      const b = el('button', 'btn primary', '🍂 Float a leaf from the mountain'); b.type = 'button'; b.addEventListener('click', () => { spawnLeaf(); upd(); }); const wrap = el('div', 'ctl'); wrap.append(b);
      const b2 = el('button', 'btn', '▶ Ride the whole cycle'); b2.type = 'button'; b2.style.marginLeft = '.4rem'; b2.addEventListener('click', () => window.__world.ctx.tour.set(true)); wrap.append(b2);
      body.append(wrap, read); upd();
    } },
];
function spawnLeaf() {
  if (!S) return; const ctx = window.__world.ctx, mesh = new THREE.Mesh(S.leafGeo, S.leafMat), L = { m: mesh, x: RIVER_X1 - 4, t: 0 };
  ctx.scene.add(mesh); L.chip = ctx.labels.add(() => mesh.position.clone().setY(mesh.position.y + 1.2), '🍂 0 s', 'chip num', { max: 90, fade: false });
  L.done = () => { L.chip.on = false; L.chip.el.hidden = true; }; S.leaves.push(L);
  if (S.leaves.length > 5) { const o = S.leaves.shift(); ctx.scene.remove(o.m); o.done(); }
  return L;
}

// ---- the guided ride: one drop, the whole cycle ---------------------------------------------------------
function buildRide() {
  const P = [], caps = [];
  const add = (x, y, z, cap) => { P.push(new THREE.Vector3(x, y, z)); if (cap) caps.push({ i: P.length - 1, ...cap }); };
  add(-90, 1.4, 14, { t: 'You are a drop of ocean water', x: 'The Sun is warming the sea around you.' });
  add(-84, 6, 10); add(-77, 14, 4, { t: 'Evaporation', x: 'Heat gives you energy. You change from liquid into invisible water vapour and rise.' });
  add(-64, 22, 8); add(-40, 24, 22, { t: 'Transpiration joins in', x: 'Plants add vapour too. Trees lift soil water into the air through their leaves.' });
  add(-12, 25, 26); add(24, 26, 6); add(54, 26, -14, { t: 'The air climbs the mountain', x: 'Rising air cools. The vapour is getting ready to change.' });
  add(80, 27, -18, { t: 'Condensation', x: 'You cool to your dew point and become a tiny liquid drop, one of billions that make a cloud.' });
  add(96, 24, -14); add(103, 14, -14, { t: () => `Precipitation: ${fallKind(W) === 'snow' ? 'snow' : fallKind(W) === 'melt' ? 'snow that melts into rain' : 'rain'}`, x: 'You join other drops, grow heavy and fall toward the mountain.' });
  add(108, riverY(108) + 2.4, riverZ(108));
  for (let x = 100; x > RIVER_X0 + 6; x -= 9) add(x, riverY(x) + 1.6 + (x > 60 ? 0.6 : 0), riverZ(x), x === 100 ? { t: 'Collection', x: 'You run downhill in a stream. Streams join rivers. Some water soaks into the ground.' } : (x === 46 ? { t: 'The river grows', x: 'Many streams have joined. The river gets wider and slower as it nears the sea.' } : null));
  add(-60, 1.7, riverZ(-56), { t: 'Back in the ocean', x: 'The cycle never stops: the same water has been rain, snow, ice, cloud and sea many times.' });
  add(-72, 1.8, riverZ(-56) + 4);
  const curve = new THREE.CatmullRomCurve3(P, false, 'centripetal'); tour.curve = curve; tour.len = curve.getLength();
  // each caption starts when the ride reaches its waypoint
  const cum = [0]; for (let i = 1; i < P.length; i++) cum.push(cum[i - 1] + P[i].distanceTo(P[i - 1])); const tot = cum[cum.length - 1];
  tour.caps = caps.map(c => ({ u: cum[c.i] / tot, t: c.t, x: c.x }));
}
function rideControl(P, input, dt, ctx) {
  if (!tour.on) return false;
  if (tour.hold > 0) { tour.hold -= dt; if (tour.hold <= 0) ctx.tour.set(false); return true; }
  const du = tour.speed * (input.run ? 2 : 1) * dt / tour.len; tour.u = Math.min(1, tour.u + (input.fwd < -0.3 ? -du : du));
  const p = tour.curve.getPointAt(tour.u), q = tour.curve.getPointAt(Math.min(1, tour.u + 0.012));
  const g = groundAt(p.x, p.z); P.x = p.x; P.z = p.z; P.y = Math.max(p.y, (g ?? 0) + 1.5); P.ground = g ?? 0;
  const dx = q.x - p.x, dz = q.z - p.z, dy = q.y - p.y, yaw = Math.atan2(-dx, -dz), pitch = Math.atan2(dy, Math.hypot(dx, dz) + 0.01);
  let dyaw = yaw - tour.yaw; while (dyaw > Math.PI) dyaw -= 2 * Math.PI; while (dyaw < -Math.PI) dyaw += 2 * Math.PI;
  tour.yaw += dyaw * Math.min(1, dt * 2.2); tour.pitch += (pitch - tour.pitch) * Math.min(1, dt * 2);
  P.baseYaw = tour.yaw; P.basePitch = tour.pitch * 0.8; P.yaw *= 1 - Math.min(1, dt * 0.35); P.pitch *= 1 - Math.min(1, dt * 0.35);
  let cap = null; for (const c of tour.caps) if (tour.u >= c.u) cap = c; if (cap && cap !== tour.cap) { tour.cap = cap; ctx.caption(typeof cap.t === 'function' ? cap.t() : cap.t, cap.x); }
  if (tour.u >= 1 && !tour.hold) tour.hold = 5;
  return true;
}

// ---- go ---------------------------------------------------------------------------------------------------
const def = {
  id: 'water-cycle', title: 'The Water Cycle Walk', subtitle: 'Step inside the water cycle',
  ariaLabel: 'The Water Cycle Walk, a 3D landscape. W A S D or the arrow keys walk, Shift runs, drag to look. Use the Travel menu to visit the five stops, or press the Ride a drop button for a guided ride.',
  unitHref: '../../science/weather-climate/water-cycle.html', lessonHref: LESSON, lessonCta: 'Back to the lesson',
  honest: 'This is an illustrated model, not a map of a real place. Heights are drawn at one scale (1 unit = 50 m). The numbers are rounded teaching values: air cools about 6.5 °C for every 1000 m. The glowing specks make invisible vapour visible. Real weather has more going on than one valley can show.',
  hint: 'Drag to look. W A S D to walk. Tap a pin to visit a stop.', loadingText: 'Warming the sea…',
  eye: 1.65, start: { x: -24, z: -2, yaw: -1.5, pitch: 0.1 }, near: 14, leave: 55, exposure: 1.0,
  ground: groundAt, stops,
  tour: { label: '▶ Ride a drop', stopLabel: '■ Stop the ride', start(ctx) { if (W.sun < 0.5) setSun(0.8); if (W.temp < 4) setTemp(9); W.humidity = Math.max(W.humidity, 0.6); tour.on = true; tour.u = 0; tour.hold = 0; tour.cap = null; tour.yaw = ctx.P.yaw; tour.pitch = 0; ctx.P.yaw = ctx.P.pitch = 0; }, stop(ctx) { const P = ctx.P; tour.on = false; P.yaw += P.baseYaw; P.baseYaw = 0; P.pitch += P.basePitch || 0; P.basePitch = 0; const x = clamp(P.x, -50, 140), z = P.z; P.x = x; P.ground = groundAt(x, z) ?? 0; P.y = P.ground + P.eye; P.vx = P.vz = 0; } },
  control: rideControl,
  build(ctx) {
    S = buildScene(ctx, W, stops.map(s => s.anchor)); buildRide();
    // labels in the world
    const L = ctx.labels, V = (x, y, z) => new THREE.Vector3(x, y, z);
    L.add(V(-72, 5, -4), 'Warm sea water', 'chip cool', { max: 55 });
    const sunChip = L.add(v => v.copy(ctx.camera.position).addScaledVector(SUN_DIR, 200), '☀ The Sun powers the cycle. Tap to change its power.', 'chip tap', { max: 1e9, fade: false });
    sunChip.el.addEventListener('click', () => { const next = W.sun < 0.4 ? 0.8 : W.sun < 0.9 ? 1 : 0.2; setSun(next); ctx.announce('Sun power ' + Math.round(next * 100) + ' percent'); });
    L.add(V(-16, 12, 30), 'Leaves let vapour out: transpiration', 'chip good', { max: 45 });
    const cb = L.add(V(36, 21, -42), 'Cloud base', 'chip num', { max: 130, fade: false });
    const sl = L.add(() => new THREE.Vector3(112, snowLine(W.temp) + 1, -8), 'Snow line', 'chip num cool', { max: 150, fade: false });
    L.add(V(10, 6.2, riverZ(10) + 0), 'The river carries water back to the sea', 'chip cool', { max: 40 });
    const pr = L.add(() => new THREE.Vector3(96, cloudBase(W.humidity) + 7, -16), 'Rain and snow fall', 'chip', { max: 120 });
    const wsea = L.add(V(-60, 6, 30), 'Evaporation: liquid → vapour', 'chip hot', { max: 50 });
    let tt = 0;
    return {
      update(dt, t, P) {
        stepWeather(W, dt, view.forest ? 1 : 0.7);
        S.update(dt, t, P, W, view);
        tt += dt; if (tt > 0.25) { tt = 0; cb.el.textContent = `Cloud base ${m(S.cloudBaseNow())} m`; sl.el.textContent = W.temp <= 0 ? 'Snow line: the ground' : `Snow line ${m(snowLine(W.temp))} m`; const k = fallKind(W); pr.el.textContent = { none: 'Cloud is still building', rain: 'Rain falls', snow: 'Snow falls', melt: 'Snow melts into rain' }[k]; if (S.parcel) updateParcel(t); }
        for (const l of S.leaves) l.chip.el.textContent = `🍂 ${Math.round(l.t)} s`;
        // gentle pulse on the parcel
        S.parcel.scale.setScalar(1 + Math.sin(t * 2) * 0.03);
        S.glass.material.opacity = S.parcel.userData.cond ? 0.08 : 0.3; const c = S.parcel.userData.cond ? 1 : 0; for (const pm of S.pcl) pm.opacity += (c * 0.55 - pm.opacity) * Math.min(1, dt * 3); S.pdrops.material.opacity += (c * 0.9 - S.pdrops.material.opacity) * Math.min(1, dt * 3);
      },
    };
  },
};
function updateParcel(t) { if (S.parcel.userData.refresh && window.__world && window.__world.state.stop && window.__world.state.stop.id === 'condensation') S.parcel.userData.refresh(); }
startWorld(def);

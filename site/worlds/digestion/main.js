// The Food Journey: ride a bite of food from your mouth to the end of the digestive system.
import { startWorld, THREE, ui, el, clamp, lerp } from '../shared/walk.js';
import { ORGANS, chew, mush, nutrientsLeft, waterLeft, timeLabel, secondsAt } from './model.js';
import { buildTube, LENGTH, ARC, BOUNDS, frameAt, radiusOfArc, stageAt } from './scene.js';

const LESSON = '../../science/body-systems/digestion.html';
let S = null, arc = 0.7, target = null, yaw = 0, pitch = 0;
const midArc = k => lerp(ARC[k], k + 1 < ORGANS.length ? ARC[k + 1] : LENGTH, 0.5);
const pct = v => Math.round(v * 100) + '%';
const goArc = a => { target = a; };
const pinAt = a => v => { const f = frameAt(a); return v.copy(f.p); };

const stops = [
  { id: 'mouth', n: 1, short: 'The mouth', title: 'The mouth: chew and mix', kicker: 'Digestion starts here', color: '#e25a7b', arc: 0.7, pinAt: pinAt(5.2),
    text: 'Your teeth cut and grind the food. Your tongue pushes it around, and <b>saliva</b> mixes in and starts breaking it down. Chewing is not just about swallowing safely. It gives the rest of your digestive system a head start.',
    think: 'Which would digest faster: a whole bite of apple or the same bite chewed into tiny pieces? Why?',
    build(body) {
      const read = ui.read(), upd = () => { const k = chew(S.S.chew); read.set(`Chews: <b>${S.S.chew}</b>. The bite is now <b>${k.pieces.toLocaleString('en-CA')}</b> piece${k.pieces === 1 ? '' : 's'}, each <b>${k.edge === 1 ? 'full size' : '1/' + (1 / k.edge) + ' as wide'}</b>. The surface that enzymes can reach is <b>${k.surface}×</b> bigger.`); };
      body.append(ui.slider({ label: 'Number of chews', min: 0, max: 4, step: 1, value: S.S.chew, fmt: v => v, track: 'linear-gradient(90deg,#f3b0bf,#e25a7b)', on: v => { S.S.chew = v; upd(); } }), read, ui.text('<small>Model: each chew cuts every piece into 8 smaller cubes with half the width. The number of pieces goes up 8 times, but the total surface only doubles.</small>')); upd();
    } },
  { id: 'pipe', n: 2, short: 'The food pipe', title: 'The food pipe: squeeze it down', kicker: 'About 10 seconds', color: '#ee8a55', arc: ARC[1] + 18, pinAt: pinAt(ARC[1] + 18),
    text: 'The <b>food pipe</b> (esophagus) is a muscle tube. A wave of squeezing called <b>peristalsis</b> pushes the food toward your stomach. It works even if you swallow while hanging upside down, because muscles do the pushing, not gravity.',
    think: 'Why can an astronaut in space still swallow food?',
    build(body) { const b = el('button', 'btn primary', '▼ Swallow: ride the squeeze'); b.type = 'button'; b.addEventListener('click', () => { goArc(ARC[1] + 3); S.S.wave = ARC[1] + 1; setTimeout(() => { if (S.S.wave >= 0) goArc(ARC[2] + 4); }, 400); }); const w = el('div', 'ctl'); w.append(b); body.append(w, ui.read('Press the button and the squeeze starts at the top and carries you down. Look at the walls closing behind the food.')); } },
  { id: 'stomach', n: 3, short: 'The stomach', title: 'The stomach: churn and soften', kicker: 'About 2 to 4 hours', color: '#e0a21a', arc: midArc(2), pinAt: pinAt(midArc(2)),
    text: 'The <b>stomach</b> is a stretchy bag. Its muscles churn the food with <b>acid</b> and <b>enzymes</b>, turning it into a thick mush. The acid also helps kill germs. Food stays here for about 2 to 4 hours.',
    think: 'Most nutrients do not go into your blood here. Where do they go next? (Check the next stop.)',
    build(body) {
      const read = ui.read(), words = h => h < 0.4 ? 'Still in chunks.' : h < 1.4 ? 'Getting soft as the acid and enzymes work.' : h < 2.6 ? 'A thick mush.' : 'Smooth and runny, ready to move on.';
      const upd = () => read.set(`Time in the stomach: <b>${S.S.hours.toFixed(1)} hours</b>. ${words(S.S.hours)} The mush is <b>${pct(mush(S.S.hours))}</b> of the way to ready.`);
      body.append(ui.slider({ label: 'Hours in the stomach', min: 0, max: 4, step: 0.1, value: S.S.hours, fmt: v => v.toFixed(1) + ' h', track: 'linear-gradient(90deg,#fbd77b,#e0a21a)', on: v => { S.S.hours = v; upd(); } }), read, ui.text('<small>The percentage is a picture of softening, not a measurement.</small>')); upd();
    } },
  { id: 'small', n: 4, short: 'The small intestine', title: 'The small intestine: nutrients move into your blood', kicker: 'About 3 to 5 hours · about 6 m long', color: '#d4624a', arc: ARC[3] + 6, pinAt: pinAt(ARC[3] + 6),
    text: 'This is the long, coiled tube, about <b>6 metres</b> long. Its walls are covered with tiny fingers called <b>villi</b>. <b>Nutrients</b> pass through them into your blood, which carries them around your body. The glowing specks show nutrients being absorbed.',
    think: 'Why would a long tube covered in tiny fingers be better at absorbing than a short, smooth one?',
    build(body) {
      const read = ui.read(), upd = () => { const x = S.S.nutrientX, left = nutrientsLeft(x); read.set(`<b>${x.toFixed(1)} m</b> along the 6 m tube. Nutrients still in the tube: <b>${pct(left)}</b>. ${left > 0.6 ? 'Lots are still floating in the mush.' : left > 0.2 ? 'Many have already passed into the blood.' : 'Almost all have been absorbed.'}`); };
      const sl = ui.slider({ label: 'Distance along the small intestine', min: 0, max: 6, step: 0.1, value: S.S.nutrientX, fmt: v => v.toFixed(1) + ' m', track: 'linear-gradient(90deg,#ffd9a3,#d4624a)', on: v => { S.S.nutrientX = v; arc = lerp(ARC[3] + 3, ARC[4] - 3, v / 6); target = null; upd(); } });
      body.append(sl, read, ui.text('<small>The route is folded so it fits inside you. The percentage is a drawn picture, not a measurement.</small>')); upd();
    } },
  { id: 'large', n: 5, short: 'The large intestine', title: 'The large intestine: take back the water', kicker: 'About 1 to 2 days', color: '#a8604a', arc: ARC[4] + 8, pinAt: pinAt(ARC[4] + 8),
    text: 'What is left is mostly water and <b>fibre</b>, the part of plants your body cannot break down. The <b>large intestine</b> is wider but shorter. It absorbs the water back into your body, and the solid waste is pushed out. The whole trip takes about 1 to 2 days.',
    think: 'What could happen if the large intestine did not take the water back?',
    build(body) {
      const read = ui.read(), upd = () => { const d = S.S.waterP * 2, left = waterLeft(S.S.waterP); read.set(`Day <b>${d.toFixed(1)}</b> of 2. Water still in the leftovers: <b>${pct(left)}</b>. ${left > 0.7 ? 'Still soft and wet.' : left > 0.35 ? 'Drying and getting firm.' : 'Firm waste, ready to leave the body.'}`); };
      body.append(ui.slider({ label: 'Days in the large intestine', min: 0, max: 2, step: 0.05, value: S.S.waterP * 2, fmt: v => v.toFixed(1) + ' days', track: 'linear-gradient(90deg,#a8d4ff,#a8604a)', on: v => { S.S.waterP = v / 2; arc = lerp(ARC[4] + 5, LENGTH - 4, v / 2); target = null; upd(); } }), read, ui.text('<small>The percentage is a drawn picture, not a measurement.</small>')); upd();
    } },
];
for (const s of stops) s.text = s.text;

const def = {
  id: 'food-journey', title: 'The Food Journey', subtitle: 'Ride a bite through your body',
  ariaLabel: 'The Food Journey, a 3D ride through the digestive system. Press W or the up arrow to move forward, S or the down arrow to go back, and drag to look around. Use the Travel menu to jump to the mouth, food pipe, stomach, small intestine or large intestine.',
  unitHref: LESSON, lessonHref: LESSON, lessonCta: 'Back to the lesson',
  honest: 'This is a drawing of how digestion works. It is not to scale and not a medical picture. Organs are shown in a simple shape and the route is shortened. The times (seconds, 2 to 4 hours, 3 to 5 hours, 1 to 2 days) are the ones in the lesson. The percentages are pictures to help you think, not measurements.',
  hint: 'W or ↑ to move forward. Drag to look around. Tap a number to jump.', loadingText: 'Shrinking you down…',
  eye: 0, start: { x: 0, z: 0, yaw: 0, pitch: 0 }, near: 9, leave: 0, exposure: 1.0, speed: 1, ground: () => 0, stops,
  dist: (P, s) => Math.abs(arc - s.arc),
  place(P, s) { arc = s.arc; target = null; P.yaw = 0; P.pitch = 0; },
  control(P, input, dt) {
    const sp = input.run ? 11 : 5.5;
    if (Math.abs(input.fwd) > 0.1) { arc += input.fwd * sp * dt; target = null; }
    else if (target != null) { const d = target - arc, st = 9 * dt; arc += Math.abs(d) < st ? d : Math.sign(d) * st; if (Math.abs(target - arc) < 0.05) target = null; }
    arc = clamp(arc, 0.4, LENGTH - 2.5);
    const f = frameAt(arc), ty = Math.atan2(-f.t.x, -f.t.z), tp = Math.asin(clamp(f.t.y, -1, 1));
    let dy = ty - yaw; while (dy > Math.PI) dy -= 2 * Math.PI; while (dy < -Math.PI) dy += 2 * Math.PI;
    yaw += dy * Math.min(1, dt * 4); pitch += (tp - pitch) * Math.min(1, dt * 4);
    P.baseYaw = yaw; P.basePitch = pitch; P.x = f.p.x; P.y = f.p.y; P.z = f.p.z; P.ground = f.p.y;
    if (Math.abs(input.fwd) > 0.1) { P.yaw *= 1 - Math.min(1, dt * 0.9); P.pitch *= 1 - Math.min(1, dt * 0.9); }
    return true;
  },
  build(ctx) {
    S = buildTube(ctx); window.__digest = S;
    const L = ctx.labels, V = (a, dx, dy, dz) => () => { const f = frameAt(a); return new THREE.Vector3(f.p.x + dx, f.p.y + dy, f.p.z + dz); };
    L.add(V(3.0, 0, 1.1, 0), 'Teeth cut and grind', 'chip', { max: 26 });
    L.add(V(5.0, 0, -1.3, 0), 'Tongue', 'chip', { max: 22 });
    L.add(V(7.4, 0, 1.6, 0), 'Saliva starts breaking food down', 'chip cool', { max: 22 });
    const wave = L.add(() => { const a = S.S.wave >= 0 ? S.S.wave : ARC[1] + 12, f = frameAt(a); return f.p.clone().add(new THREE.Vector3(0, 1.1, 0)); }, 'Peristalsis: a wave of squeezing', 'chip hot', { max: 24, fade: false });
    L.add(V(midArc(2), 0, 3.3, 0), 'Acid and enzymes break food into mush', 'chip good', { max: 34 });
    L.add(V(midArc(3) - 14, 0, 1.4, 0), 'Villi: tiny fingers that soak up nutrients', 'chip', { max: 30 });
    L.add(V(midArc(3) + 24, 0, 1.4, 0), 'The glowing specks are nutrients', 'chip good', { max: 30 });
    L.add(V(midArc(4), 0, 2.4, 0), 'Water goes back into the body', 'chip cool', { max: 34 });
    L.add(V(LENGTH - 3, 0, 1.5, 0), 'Waste leaves the body', 'chip', { max: 26 });
    // route strip and clock
    const app = document.querySelector('#app'), strip = el('div', 'route'); strip.setAttribute('role', 'group'); strip.setAttribute('aria-label', 'Route through the digestive system');
    const btn = ORGANS.map((o, k) => { const b = el('button', '', o.name); b.type = 'button'; b.style.setProperty('--w', ((k + 1 < ORGANS.length ? ARC[k + 1] : LENGTH) - ARC[k]) / LENGTH * 10); b.addEventListener('click', () => window.__world.jump(stops[k])); strip.append(b); return b; });
    const dot = el('i'); strip.append(dot); const clock = el('div', 'timechip'); app.append(strip, clock);
    let last = -1;
    return {
      update(dt, t, P) {
        S.update(dt, t, arc);
        const k = stageAt(arc).k; if (k !== last) { last = k; btn.forEach((b, i) => b.classList.toggle('on', i === k)); }
        dot.style.left = (arc / LENGTH * 100) + '%'; clock.textContent = 'Time since the bite: ' + timeLabel(secondsAt(arc / LENGTH, BOUNDS));
        wave.on = S.S.wave >= 0;
      },
    };
  },
};
startWorld(def);

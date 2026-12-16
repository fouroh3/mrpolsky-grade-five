// Decimal Avenue: walk a street where position is a number. Zoom by ten, drop flags, make deliveries.
import { startWorld, THREE, ui, el, clamp, lerp, reducedQ } from '../shared/walk.js';
import { unit, PLACES, COLOURS, C_MIN, C_MAX, MAXZ, roundTo, fmt, digitsOf, ladder, fractions, decimalsOf, MISSIONS, checkDelivery, LANDMARKS } from './model.js';
import { buildCity } from './scene.js';

const LESSON = '../../math/place-value/decimals-on-a-number-line.html';
const st = { c: 2, zf: 0, zi: 0, flags: [], mission: null, done: [], onLandmark: null, onRoadTap: null, vc: 0 };
let CITY = null, ctxRef = null, fracRead = null;
const dec = () => Math.min(3, st.zi + 1);                       // decimals the odometer shows
const words = (v, d) => { const [w, f = ''] = fmt(v, d).split('.'), out = []; if (+w) out.push(`${w} ${w === '1' ? 'one' : 'ones'}`); f.split('').forEach((ch, i) => { if (+ch) out.push(`${ch} ${PLACES[i + 1].slice(0, -1) + (+ch === 1 ? '' : 's')}`); }); return out.join(' + ') || '0'; };
const capTimer = { t: 0 };
const say = (title, text, ms = 6000) => { ctxRef.caption(title, text); clearTimeout(capTimer.t); capTimer.t = setTimeout(() => ctxRef.caption(null), ms); ctxRef.announce(`${title}. ${text}`); };

function setZoom(zi) { zi = clamp(Math.round(zi), 0, MAXZ); if (zi === st.zi) return; st.zi = zi; if (reducedQ.matches) st.zf = zi; syncHud(); ctxRef.announce(`Zoom ${zi} of 3. One block is ${fmt(Math.pow(10, -zi), zi)}.`); }
let lastWheel = 0;

// ---- stops, using the lesson's own numbers --------------------------------------------------------------
const pinOf = s => v => v.set((s.v - st.c) * unit(st.zf), 8, -13.6);
const stops = [
  { id: 'wholes', n: 1, short: 'Whole Plaza', title: 'Whole Plaza: one whole is one block', kicker: 'Zoom 0 · wholes', v: 2, z: 0, color: '#3b82f6',
    text: 'Each long block is <b>one whole</b>. The blue lamp posts are the whole numbers: 1, 2, 3 and on. Between every two posts there are 10 smaller jumps. Press <b>Zoom in</b> to stretch the street by 10.',
    think: 'How many equal jumps are between 2 and 3? What do you think each one is called?',
    build(body) { const b = el('button', 'btn primary', '🔍 Zoom in ×10'); b.type = 'button'; b.addEventListener('click', () => setZoom(st.zi + 1)); const w = el('div', 'ctl'); w.append(b); body.append(w, ui.read('Zooming does not move you. The number under your feet stays the same. The street stretches out around you.')); } },
  { id: 'tenths', n: 2, short: 'Tenths Avenue', title: 'Tenths Avenue: ten jumps in one whole', kicker: 'Zoom 1 · tenths', v: 2.3, z: 1, color: '#f59e0b',
    text: 'Between 2 and 3 there are 10 jumps of <b>one tenth</b>: 2.1, 2.2, 2.3 and so on. You are standing at <b>2.3</b>. The orange posts are tenths. The next orange post ahead is 2.4.',
    think: 'Walk forward. What number comes right after 2.9? (Be careful: it is not 2.10.)',
    build(body) { body.append(ui.read('Walk forward with <kbd>W</kbd> or the stick. Watch the readout at the top count in tenths.')); } },
  { id: 'hundredths', n: 3, short: 'Hundredths Lane', title: 'Hundredths Lane: zoom into 2.3 to 2.4', kicker: 'Zoom 2 · hundredths', v: 2.35, z: 2, color: '#16a34a',
    text: 'Zoom in on the gap from 2.3 to 2.4 and it splits into 10 jumps of <b>one hundredth</b>: 2.31, 2.32 and on to 2.39. The green posts are hundredths. You are standing at <b>2.35</b>, right in the middle.',
    think: 'How many hundredths fit between 2.3 and 2.4? How many fit in one tenth?',
    build(body) { body.append(ui.read('Look at the zoom ladder (top right). Each row is the same street, zoomed in once more.')); } },
  { id: 'thousandths', n: 4, short: 'Thousandths Alley', title: 'Thousandths Alley: always another number', kicker: 'Zoom 3 · thousandths', v: 2.355, z: 3, color: '#a855f7',
    text: 'Zoom in again and each hundredth splits into 10 <b>thousandths</b>. You are at <b>2.355</b>, between 2.35 and 2.36. There is <b>always another number in between</b>. You could keep zooming forever, but this street stops at thousandths.',
    think: 'What number is between 2.355 and 2.356? Write them as 2.3550 and 2.3560 to find one.',
    build(body) { body.append(ui.read('Zoom out with the grey button and watch the whole street shrink back to the blocks you started in.')); } },
  { id: 'fractions', n: 5, short: 'Fraction Row', title: 'Fraction Row: decimals are fractions in disguise', kicker: 'Zoom 3 · fractions', v: 0.375, z: 3, color: '#8e6bbf',
    text: 'Every spot on the street is also a fraction. Where you stand now is <b>0.375</b>, which is 375 thousandths, and that simplifies to <b>3/8</b>. Tap a building to see its fraction. Walk and watch the fraction change.',
    think: 'Is 0.5 the same spot as 5/10 and 50/100? Walk to Half Café and check the readout.',
    build(body) { fracRead = ui.read(''); body.append(fracRead); updateFrac(); }, onClose() { fracRead = null; } },
  { id: 'depot', n: 6, short: 'Delivery Depot', title: 'Delivery Depot: deliver to a decimal address', kicker: 'Challenge', v: 0, z: 0, color: '#e4572e',
    text: 'You are the courier. Each parcel has a decimal address. Walk and <b>zoom in far enough</b> to see that address, stand on it, then press <b>Deliver</b>. If the street is too blurry, you will need to zoom in more.',
    think: 'Why can you not deliver to 2.355 at zoom 0, even if you stand in the right place?',
    build(body) { const row = ui.buttons('', [{ label: st.done.length ? '▶ Next delivery' : '▶ Start delivering' }], () => startMission(), {}); body.append(row, ui.read(`Deliveries done: <b>${st.done.length}</b> of ${MISSIONS.length}.`)); } },
];
function updateFrac() { if (!fracRead) return; const d = Math.max(1, decimalsOf(roundTo(st.c, dec()))), v = roundTo(st.c, Math.min(3, Math.max(d, 1))), f = fractions(roundTo(v % 1, 3)), whole = Math.floor(v + 1e-9); fracRead.set(`You are at <b>${fmt(v, Math.max(d, 1))}</b>. The part after the whole is ${f.text.map(x => `<b>${x}</b>`).join(' = ')}${whole ? `, so ${whole} and ${f.simple[0]}/${f.simple[1]}` : ''}.`); }

// ---- deliveries -----------------------------------------------------------------------------------------
let missionUI = null;
function startMission() {
  const i = MISSIONS.findIndex((m, k) => !st.done.includes(k)); if (i < 0) { say('All deliveries made!', 'You found every address, even the thousandths ones.'); return; }
  const m = MISSIONS[i]; st.mission = { ...m, i, d: decimalsOf(m.to), tries: 0 }; renderMission(); window.__world.close(false);
}
function renderMission(msg, ok) {
  const b = missionUI; if (!st.mission) { b.hidden = true; return; } const m = st.mission; b.hidden = false; b.replaceChildren();
  const h = el('b', '', `📦 Deliver to ${fmt(m.to, m.d)}`), p = el('p'); p.innerHTML = msg || `You are at <b>${fmt(st.c, dec())}</b>. ${m.d >= 2 ? `This address needs <b>${PLACES[m.d]}</b>: zoom in until the smallest ticks are ${PLACES[m.d]}.` : ''}`; if (ok === false) p.style.color = '#b45309';
  const row = el('div', 'row'), go = el('button', 'go', 'Deliver here'), hint = el('button', '', 'Hint'), skip = el('button', '', 'Close'); go.type = hint.type = skip.type = 'button';
  go.addEventListener('click', deliver); hint.addEventListener('click', () => renderMission(m.hint)); skip.addEventListener('click', () => { st.mission = null; renderMission(); });
  const dots = el('div', 'dots'); MISSIONS.forEach((_, k) => { const i = el('i'); if (st.done.includes(k)) i.className = 'done'; if (k === m.i) i.classList.add('cur'); dots.append(i); });
  row.append(go, hint, skip); b.append(h, p, row, dots);
}
function deliver() {
  const m = st.mission; if (!m) return; const r = checkDelivery(st.c, st.zf, m.to); m.tries++;
  if (r.ok) { st.done.push(m.i); const left = MISSIONS.length - st.done.length; st.mission = null; renderMission(); say('📦 ' + r.msg, left ? `${left} more to go. Open the Delivery Depot for the next one.` : 'That was the last one. Great courier work!', 7000); ctxRef.announce(r.msg); }
  else { renderMission(r.msg + (m.tries > 2 ? ' Try the Hint.' : ''), false); ctxRef.announce(r.msg); }
}

// ---- the world ------------------------------------------------------------------------------------------
const def = {
  id: 'decimal-avenue', title: 'Decimal Avenue', subtitle: 'A street where every spot is a number',
  ariaLabel: 'Decimal Avenue, a 3D street where each position is a number. W and S walk along the street, A and D move across it, drag to look. Z zooms in by ten and X zooms out. F drops a flag. Use the Travel menu to visit the six stops.',
  unitHref: LESSON, lessonHref: LESSON, lessonCta: 'Back to the lesson',
  honest: 'Decimal Avenue is an illustration, not a real street. One block is drawn the same length at every zoom, so the street stretches by exactly 10 each time you zoom in. The numbers come from one model, so the tick marks, posts and readout always agree. The street goes from 0 to 10 and zooms as far as thousandths.',
  hint: 'W or S to walk the street. Z zooms in, X zooms out. Tap the road to drop a flag.', loadingText: 'Painting the street…',
  eye: 1.75, start: { x: 0, z: 0, yaw: -Math.PI / 2, pitch: -0.16 }, near: 14, leave: 0, exposure: 1.0, stops, ground: () => 0, pickFar: 300,
  dist: (P, s) => Math.abs(st.c - s.v) * unit(st.zi),
  place(P, s) { st.c = s.v; st.zi = s.z; if (reducedQ.matches) st.zf = s.z; P.z = 0; P.x = 0; P.yaw = -Math.PI / 2; P.pitch = -0.16; P.ground = 0; P.y = P.eye; syncHud(); },
  noLook: () => pinch.on,
  onWheel(e) { const now = performance.now(); if (now - lastWheel < 260) return; lastWheel = now; setZoom(st.zi + (e.deltaY < 0 ? 1 : -1)); },
  control(P, input, dt) {
    const u = unit(st.zf), sp = input.run ? 14 : 6;
    const fx = -Math.sin(P.yaw) * input.fwd + Math.cos(P.yaw) * input.strafe, fz = -Math.cos(P.yaw) * input.fwd - Math.sin(P.yaw) * input.strafe;
    P.vx += (fx * sp - P.vx) * Math.min(1, dt * 9); P.vz += (fz * sp - P.vz) * Math.min(1, dt * 9);
    st.c = clamp(st.c + P.vx * dt / u, C_MIN, C_MAX); P.z = clamp(P.z + P.vz * dt, -6.2, 6.2); P.x = 0; P.ground = 0; P.y = P.eye;
    if (reducedQ.matches) st.zf = st.zi; else st.zf += (st.zi - st.zf) * Math.min(1, dt * 5.5); if (Math.abs(st.zi - st.zf) < 0.002) st.zf = st.zi;
    return true;
  },
  build(ctx) {
    ctxRef = ctx; CITY = buildCity(ctx, st);
    for (const s of stops) s.pinAt = pinOf(s), s.pinMax = 600;
    // chips for numbers, landmarks, flags and the parcel
    const pool = Array.from({ length: 30 }, () => { const o = { x: 0, y: 0, z: 0 }; const it = ctx.labels.add(v => v.set(o.x, o.y, o.z), '', 'chip num', { max: 600, fade: false }); it.o = o; it.on = false; return it; });
    st.onRoadTap = v => { const d = dec(), val = roundTo(clamp(v, C_MIN, C_MAX), d); if (st.flags.length >= 3) st.flags.shift(); st.flags.push({ v: val, d, z: 0 }); say(`You tapped ${fmt(val, d)}`, words(val, d), 7000); };
    st.onLandmark = ud => { const f = LANDMARKS.find(L => ud.name === L.name), fr = fractions(f.f); say(ud.name, `This spot is ${fmt(f.f, decimalsOf(f.f))} of the way along every block: ${fmt(f.f, decimalsOf(f.f))} = ${fr.text.join(' = ')}.`, 7000); };
    // HUD
    const app = document.querySelector('#app');
    const odo = el('div', 'odo'); odo.setAttribute('aria-hidden', 'true'); const lad = el('div', 'ladder'); lad.setAttribute('aria-hidden', 'true');
    const kit = el('div', 'zoomkit'); const zin = el('button', 'in'), zout = el('button', 'out'), flag = el('button', 'flag'); zin.type = zout.type = flag.type = 'button'; zin.innerHTML = '＋<small>Zoom in</small>'; zout.innerHTML = '－<small>Zoom out</small>'; flag.innerHTML = '🚩<small>Flag</small>'; zin.setAttribute('aria-label', 'Zoom in by ten'); zout.setAttribute('aria-label', 'Zoom out by ten'); flag.setAttribute('aria-label', 'Drop a flag here');
    zin.addEventListener('click', () => setZoom(st.zi + 1)); zout.addEventListener('click', () => setZoom(st.zi - 1)); flag.addEventListener('click', () => st.onRoadTap(st.c));
    kit.append(zin, zout, flag); missionUI = el('div', 'mission'); missionUI.hidden = true; missionUI.setAttribute('role', 'region'); missionUI.setAttribute('aria-label', 'Delivery job'); app.append(odo, lad, kit, missionUI);
    window.__city = { st, setZoom, zin, zout };
    addEventListener('keydown', e => { if (e.ctrlKey || e.metaKey || e.altKey || document.querySelector('dialog[open]')) return; const a = document.activeElement; if (a && (a.tagName === 'INPUT' || a.tagName === 'SELECT')) return; if (e.code === 'KeyZ' || e.code === 'Equal' || e.code === 'NumpadAdd') setZoom(st.zi + 1); else if (e.code === 'KeyX' || e.code === 'Minus' || e.code === 'NumpadSubtract') setZoom(st.zi - 1); else if (e.code === 'KeyF') st.onRoadTap(st.c); else if (e.code === 'KeyG' && st.mission) deliver(); });
    // pinch to zoom
    const ptrs = new Map(); let base = 0; pinch.on = false; const cv = document.querySelector('#view');
    cv.addEventListener('pointerdown', e => { ptrs.set(e.pointerId, [e.clientX, e.clientY]); if (ptrs.size === 2) { const [a, b] = [...ptrs.values()]; base = Math.hypot(a[0] - b[0], a[1] - b[1]); pinch.on = true; } }, true);
    cv.addEventListener('pointermove', e => { if (!ptrs.has(e.pointerId)) return; ptrs.set(e.pointerId, [e.clientX, e.clientY]); if (ptrs.size === 2 && base) { const [a, b] = [...ptrs.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (d / base > 1.4) { setZoom(st.zi + 1); base = d; } else if (d / base < 0.7) { setZoom(st.zi - 1); base = d; } } }, true);
    const up = e => { ptrs.delete(e.pointerId); if (ptrs.size < 2) { base = 0; setTimeout(() => { if (ptrs.size < 2) pinch.on = false; }, 120); } };
    cv.addEventListener('pointerup', up, true); cv.addEventListener('pointercancel', up, true);
    let acc = 0, lastKey = '';
    function syncHud() { zin.disabled = st.zi >= MAXZ; zout.disabled = st.zi <= 0; }
    window.syncHud = syncHud; syncHud();
    return {
      update(dt, t, P) {
        CITY.update(dt, t, P);
        // chips
        const L = CITY.labelData;
        for (let i = 0; i < pool.length; i++) { const it = pool[i], d = L[i]; if (!d) { it.on = false; continue; } it.on = true; it.o.x = d.x; it.o.y = d.y; it.o.z = d.z; if (it.text !== d.text) { it.el.textContent = d.text; it.text = d.text; } const bg = d.tier >= 0 ? COLOURS[d.tier] : d.tier === -1 ? 'rgba(14,22,40,.82)' : d.tier === -2 ? '#c92a52' : '#b45309'; if (it.bg !== bg) { it.bg = bg; it.el.style.background = bg; } it.el.style.fontSize = d.tier === 0 ? '1.05rem' : ''; }
        acc += dt; if (acc > 0.1) { acc = 0; hudUpdate(); }
      },
    };
    function hudUpdate() {
      const d = dec(), key = fmt(st.c, d) + '|' + st.zi; if (key === lastKey) return; lastKey = key;
      const dg = digitsOf(st.c, d); odo.replaceChildren(); const b = el('b');
      dg.forEach((x, i) => { if (x.dot) { const dt = el('span', 'dot', '.'); b.append(dt); } const s = el('span', '', x.ch); s.style.color = x.p === 0 ? COLOURS[0] : COLOURS[x.p]; s.style.filter = 'brightness(1.5)'; b.append(s); });
      const pl = el('div', 'pl'); for (let p = 0; p <= d; p++) { const i = el('i', '', PLACES[p]); i.style.color = COLOURS[p]; i.style.filter = 'brightness(1.5)'; pl.append(i); }
      const sm = el('small', '', `Zoom ${st.zi} · one block = ${fmt(Math.pow(10, -st.zi), st.zi)}`); odo.append(b, pl, sm);
      lad.replaceChildren(); lad.append(el('h3', '', 'Zoom ladder')); for (const r of ladder(st.c, 3)) { const row = el('div', 'lad' + (r.t <= st.zi ? ' on' : '')); row.style.setProperty('--c', COLOURS[r.t]); const sp = el('span'); sp.append(document.createTextNode(r.label), el('i', '', PLACES[r.t])); const bar = el('div', 'bar'), dot = el('b'); dot.style.left = (r.f * 100) + '%'; bar.append(dot); row.append(sp, bar); lad.append(row); }
      if (st.mission) renderMission(null); updateFrac();
    }
    window.__city.hud = hudUpdate;
  },
};
const pinch = { on: false };
const syncHud = () => window.syncHud && window.syncHud();
startWorld(def);

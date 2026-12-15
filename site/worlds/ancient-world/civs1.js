// Landmarks for the six eastern districts: Greece, Egypt, Indus, Persia, Kush, Mali.
// d is the local drawing frame from civs.js: u runs from the entrance (-16) to the back (+16), v across.
// Each builder returns { artifacts, people, looks, update(t, dt, since, still) }. since(id) = seconds since that artifact was used.
import { THREE, C, MAT } from './kit.js';

const PI = Math.PI, clamp01 = x => Math.max(0, Math.min(1, x)), pulse = (s, dur) => s < dur ? Math.sin(clamp01(s / dur) * PI) : 0;

export function stairs(d, u0, v, wide, n, c, rise = 0.27, run = 0.55) { for (let i = 0; i < n; i++) d.box(u0 + i * run + (n - i) * run / 2 - run / 2, 0, v, (n - i) * run, rise * (i + 1), wide, c); }
export function camel(pb, x, z, ry = 0, c = '#c9a06a', load = '#a53a2b') {
  const cs = Math.cos(ry), sn = Math.sin(ry), P = (f, s) => [x + f * cs + s * sn, z - f * sn + s * cs];
  for (const [f, s] of [[0.62, 0.2], [0.62, -0.2], [-0.62, 0.2], [-0.62, -0.2]]) { const [a, b] = P(f, s); pb.cyl(a, 0, b, 0.08, 1.15, c, 5); }
  pb.box(x, 1.1, z, 1.7, 0.62, 0.6, c, ry); const [hx, hz] = P(0, 0); pb.ball(hx, 1.86, hz, 0.36, c, 0.8);
  const [nx, nz] = P(0.95, 0); pb.cyl(nx, 1.35, nz, 0.14, 0.95, c, 6, 0.8, ry, 0, -0.45); const [kx, kz] = P(1.28, 0); pb.box(kx, 2.14, kz, 0.5, 0.24, 0.24, c, ry);
  pb.box(x, 1.55, z, 0.7, 0.42, 0.86, load, ry); const [tx, tz] = P(-0.92, 0); pb.cyl(tx, 1.0, tz, 0.03, 0.5, c, 4);
}
export function horse(pb, x, z, ry = 0, c = '#6b4a2e', rider = '#2c5aa0') {
  const cs = Math.cos(ry), sn = Math.sin(ry), P = (f, s) => [x + f * cs + s * sn, z - f * sn + s * cs];
  for (const [f, s, l] of [[0.55, 0.16, 0.3], [0.55, -0.16, -0.3], [-0.55, 0.16, -0.3], [-0.55, -0.16, 0.3]]) { const [a, b] = P(f, s); pb.cyl(a, 0, b, 0.07, 1.0, c, 5, 1, ry, 0, l); }
  pb.box(x, 0.95, z, 1.5, 0.5, 0.46, c, ry); const [nx, nz] = P(0.8, 0); pb.cyl(nx, 1.15, nz, 0.14, 0.7, c, 6, 0.8, ry, 0, -0.7); const [kx, kz] = P(1.15, 0); pb.box(kx, 1.62, kz, 0.46, 0.22, 0.2, c, ry);
  const [tx, tz] = P(-0.8, 0); pb.cyl(tx, 0.9, tz, 0.05, 0.6, '#2a1d14', 4, 1, ry, 0, 0.9);
  pb.cyl(x, 1.4, z, 0.2, 0.7, rider, 7, 0.7); pb.ball(x, 2.25, z, 0.15, '#8a5a3c'); pb.box(x, 1.45, z, 0.5, 0.08, 0.6, '#e0a83c', ry);
}
// a ring of stepped seats, open toward +v
function seats(d, cu, cv, r0, rows, c) {
  for (let i = 0; i < rows; i++) { const R = r0 + i * 1.05, n = Math.round(R * 2.3); for (let k = 0; k < n; k++) { const a = PI * (k + 0.5) / n; d.box(cu + R * Math.cos(a), 0, cv - R * Math.sin(a), R * PI / n + 0.06, 0.42 * (i + 1), 1.06, c, a + PI / 2); } }
}

export const LAND1 = {
  // GREECE: a temple of marble columns, a theatre cut into the slope, and the place where citizens vote -----------------------
  greece(d) {
    const M = '#efe9dc', M2 = '#d9d2c2';
    // temple on three steps
    [[13.6, 9.6], [13, 9], [12.4, 8.4]].forEach(([w, dd], i) => d.box(8.4, i * 0.3, -3.2, w, 0.3, dd, i % 2 ? M2 : M));
    const u0 = 2.9, u1 = 13.9, v0 = -6.9, v1 = 0.5, top = 0.9, ch = 4.7;
    for (let k = 0; k < 6; k++) { const v = v0 + (v1 - v0) * k / 5; d.col(u0, top, v, ch, 0.33, M); d.col(u1, top, v, ch, 0.33, M); }
    for (let k = 1; k < 8; k++) { const u = u0 + (u1 - u0) * k / 8; d.col(u, top, v0, ch, 0.33, M); d.col(u, top, v1, ch, 0.33, M); }
    d.box(8.4, top + ch, -3.2, 11.9, 0.5, 8.3, M); d.box(8.4, top + ch + 0.5, -3.2, 12, 0.28, 8.4, '#2c5aa0');
    for (let k = 0; k < 14; k++) d.box(2.38, top + ch + 0.5, v0 + 0.3 + k * 0.54, 0.05, 0.28, 0.2, '#e0a83c');
    d.box(8.4, top + ch + 0.78, -3.2, 12.2, 0.16, 8.6, M); d.prism(8.4, top + ch + 0.94, -3.2, 12.2, 1.7, 8.6, '#c9654a');
    d.box(2.25, top + ch + 0.98, -3.2, 0.1, 1.1, 5, '#2c5aa0'); d.ball(2.2, top + ch + 1.4, -3.2, 0.32, '#e0a83c'); // painted pediment with a golden shield
    d.box(9.4, top, -3.2, 7.4, ch, 4.6, '#e6dfcf'); d.box(5.68, top, -3.2, 0.06, 3.2, 1.5, '#3a2b1e');
    d.cyl(4.6, top, -3.2, 0.34, 0.5, M2, 8); d.cyl(4.6, top + 0.5, -3.2, 0.2, 1.5, '#e0a83c', 8, 0.7); d.ball(4.6, top + 2.2, -3.2, 0.16, '#e0a83c'); d.box(4.6, top + 1.1, -2.9, 0.06, 1.9, 0.06, '#e0a83c'); // the goddess, in gold
    d.solid(8.4, -3.2, 5.6); d.solid(4, -3.2, 2.2); d.solid(12.6, -3.2, 2.2);
    // theatre
    seats(d, 1.5, 12.6, 3.3, 5, M2); d.cyl(1.5, 0.02, 12.6, 2.7, 0.06, '#d9c79a', 20); d.box(1.5, 0, 14.6, 6.4, 1.1, 0.9, M); for (let k = 0; k < 4; k++) d.col(-0.9 + k * 1.6, 1.1, 14.6, 2.2, 0.16, M);
    d.box(1.5, 3.3, 14.6, 6, 0.25, 0.7, M2); d.wall(-4, 9.5, 7, 9.5, 1.3);
    const actor = d.person(1.5, 13, { color: '#f2ede0', hat: '#eadfc6', face: PI, scale: 1.05 }), chorus = [-1, 0, 1].map(k => d.person(1.5 + k * 1.3, 8.2 - Math.abs(k) * 0.5, { color: ['#c9654a', '#2c5aa0', '#d9c79a'][k + 1], face: 0 }));
    // voting place: a stone speaker's step, two bronze urns and a row of citizens
    d.box(-6.2, 0, -7.5, 2.2, 0.5, 2.2, M2); d.box(-6.2, 0.5, -7.5, 1.4, 0.4, 1.4, M);
    const urn = [-1, 1].map(s => { d.cyl(-3.6, 0, -7.5 + s * 1.3, 0.34, 0.9, '#8a6a3a', 9, 1.25); d.cyl(-3.6, 0.9, -7.5 + s * 1.3, 0.42, 0.12, '#b98a4a', 9); return d.lglow(-3.6, 1.5, -7.5 + s * 1.3, s < 0 ? '#9fd0ff' : '#ffe08a', 1.8); });
    const voters = [0, 1, 2, 3].map(k => d.person(-2.2 + k * 0.95, -9.6 - (k % 2) * 0.5, { color: ['#f2ede0', '#d9c79a', '#c9654a', '#8fa9c9'][k], face: -2.2 }));
    const token = d.part(pb => pb.ball(0, 0, 0, 0.09, '#f2ede0')); token.visible = false;
    // olive trees, a herm and a running track with a discus thrower
    for (const [u, v] of [[-12, -11], [-9.5, -13.5], [-12.5, 10], [14.5, 6], [13, 10.5], [-1, -14]]) d.tree(u, v, 0.85, '#8a9a6a');
    d.box(-11.2, 0.01, 6, 9, 0.03, 2.4, '#d6c08a'); for (let k = 0; k < 4; k++) d.box(-15.2 + k * 2.9, 0.02, 6, 0.08, 0.03, 2.4, '#f7f2e6');
    const thrower = d.person(-14, 6, { color: '#c9654a', face: -PI / 2 }), disc = d.part(pb => pb.cyl(0, 0, 0, 0.2, 0.05, '#8d8a80', 12)); disc.visible = false;
    d.label(8.4, 8.4, -3.2, 'Temple', 'chip', { max: 60, min: 9 }); d.label(1.5, 4.2, 13, 'Theatre', 'chip', { max: 50, min: 7 }); d.label(-4.6, 2.6, -7.5, 'Where citizens vote', 'chip', { max: 34 });
    return {
      artifacts: [[-6.2, -3.4], [-8.2, 6.4], [-11.8, 1.2]], people: [[-7.8, -6.2]], looks: [{ color: '#f2ede0', hat: null, face: -0.9 }],
      update(t, dt, since) {
        const sv = since('vote'), k = sv < 5 ? sv / 5 : 1; urn.forEach((g, i) => g.material.opacity = sv < 7 ? (0.35 + 0.5 * Math.sin(t * 5 + i)) * clamp01(7 - sv) : 0);
        token.visible = sv < 1.6; if (token.visible) { const a = sv / 1.6; token.position.set(-6.2 + 2.6 * a, 1.3 + Math.sin(a * PI) * 1.1 - a * 0.3, -7.5 - 1.3 * a); }
        voters.forEach((p, i) => p.bow = sv < 5 ? Math.max(0, Math.sin((sv - i * 0.5) * 2)) * 0.5 : 0); void k;
        const sm = since('mask'); actor.bow = sm < 4 ? Math.abs(Math.sin(sm * 2.2)) * 0.7 : 0; chorus.forEach((p, i) => p.sway = sm < 6 ? 3 : 0.6);
        const sd = since('discus'); disc.visible = sd < 2.4; if (disc.visible) { const a = sd / 2.4; disc.position.set(-13.4 + 10.5 * a, 1.5 + Math.sin(a * PI) * 2.6, 6); disc.rotation.y = t * 14; } thrower.bow = sd < 0.5 ? 0.9 : 0;
      }
    };
  },

  // EGYPT: a great pyramid, a temple gateway with obelisks, an avenue of sphinxes ------------------------------------------------
  egypt(d) {
    const L = '#ecdfbd', L2 = '#d9c796', S = '#cdb27a';
    d.cone(8.5, 0, 4.5, 8.6, 10.6, L, 4, PI / 4); d.cone(8.5, 9.5, 4.5, 0.95, 1.16, '#e0a83c', 4, PI / 4);
    for (let k = 1; k < 9; k++) d.cone(8.5, k * 1.1, 4.5, 8.66 * (1 - k * 1.1 / 10.6), 0.05, L2, 4, PI / 4); // courses of stone
    d.cone(12.6, 0, -9.8, 4.2, 5.3, L2, 4, PI / 4); d.cone(3.2, 0, 13.2, 2.4, 3.1, L2, 4, PI / 4);
    d.solid(8.5, 4.5, 6.3); d.solid(12.6, -9.8, 3.1); d.solid(3.2, 13.2, 1.8);
    const cap = d.lglow(8.5, 10.6, 4.5, '#ffe08a', 5);
    // temple gateway (pylon): two sloping towers, a gate, flag masts and two obelisks
    for (const s of [-1, 1]) {
      for (const q of [0, 1]) d.cyl(1, 0, -8.4 + s * (2.3 + q * 2.1), 1.5, 6.4, S, 4, 0.82, PI / 4);
      d.box(1, 6.4, -8.4 + s * 3.35, 2.1, 0.3, 4.6, L); d.box(1, 6.7, -8.4 + s * 3.35, 2.4, 0.16, 4.9, '#2c5aa0');
      d.box(-0.02, 2.2, -8.4 + s * 3.35, 0.06, 2.6, 2.6, '#b9583a'); d.box(-0.06, 2.6, -8.4 + s * 3.35, 0.05, 1.8, 0.5, '#2c5aa0'); // painted figure panels
      d.cyl(-0.4, 0, -8.4 + s * 5.9, 0.07, 8.6, C.cedar, 5); d.box(-0.4, 7.7, -8.4 + s * 5.9 + 0.5, 0.04, 0.5, 0.9, '#a53a2b');
      d.cyl(-2.3, 0, -8.4 + s * 2.1, 0.5, 0.5, L2, 4, 1, PI / 4); d.cyl(-2.3, 0.5, -8.4 + s * 2.1, 0.36, 5.6, '#d8a890', 4, 0.6, PI / 4); d.cone(-2.3, 6.1, -8.4 + s * 2.1, 0.23, 0.5, '#e0a83c', 4, PI / 4);
      d.solid(1, -8.4 + s * 3.35, 2.4); d.solid(-2.3, -8.4 + s * 2.1, 0.6);
    }
    d.box(1, 3.7, -8.4, 2, 1.1, 2.4, S); d.box(1, 4.8, -8.4, 2.3, 0.22, 2.7, L); d.ball(-0.05, 4.25, -8.4, 0.42, '#e0a83c', 1, 1);
    for (const s of [-1, 1]) d.box(-0.03, 4.25, -8.4 + s * 0.85, 0.04, 0.2, 0.9, '#2c5aa0'); // winged sun disc
    // columned hall behind the gate
    for (let i = 0; i < 3; i++) for (const s of [-1, 1]) { const u = 3.6 + i * 1.9, v = -8.4 + s * 1.7; d.cyl(u, 0, v, 0.42, 3.9, L, 8, 0.86); d.cyl(u, 3.9, v, 0.36, 0.6, '#7fa35a', 8, 1.6); d.box(u, 4.5, v, 1.1, 0.25, 1.1, L2); d.solid(u, v, 0.5); }
    d.box(5.5, 4.75, -8.4, 5.6, 0.3, 4.9, L2);
    // avenue of sphinxes along the way in
    for (let k = 0; k < 4; k++) for (const s of [-1, 1]) { const u = -13.2 + k * 3, v = s * 3.1; d.box(u, 0, v, 2, 0.4, 0.95, L2); d.box(u - 0.1, 0.4, v, 1.5, 0.5, 0.6, S); d.box(u + 0.72, 0.4, v, 0.5, 0.26, 0.66, S); d.ball(u + 0.62, 1.15, v, 0.27, S); d.box(u + 0.5, 0.98, v, 0.22, 0.52, 0.62, '#2c5aa0'); d.solid(u, v, 0.9); }
    // scribes' shade with papyrus, a calendar wall of three seasons, palms
    for (const [u, v] of [[-7.6, 8], [-4.4, 8], [-7.6, 11], [-4.4, 11]]) d.cyl(u, 0, v, 0.09, 2.5, C.cedar, 5); d.box(-6, 2.5, 9.5, 3.8, 0.08, 3.6, '#f2e9d3');
    d.box(-6, 0, 9.5, 1.5, 0.45, 0.8, C.wood); d.box(-6, 0.47, 9.5, 1.1, 0.03, 0.6, '#e6d6a4');
    const scribes = [d.person(-6.9, 10.4, { color: '#f2ede0', face: 2.4, scale: 0.98 }), d.person(-5, 10.6, { color: '#f2ede0', hat: '#2c5aa0', face: -2.6, scale: 0.98 })];
    ['#3f8fb0', '#5f9a3a', '#e2bf5b'].forEach((c, i) => { d.box(-10.5 + i * 2.1, 0, -12.6, 1.8, 2.6, 0.4, L2); d.box(-10.5 + i * 2.1, 0.5, -12.38, 1.4, 1.7, 0.05, c); });
    d.label(-8.4, 3.2, -12.6, 'Flood · Growing · Harvest', 'chip', { max: 26 });
    for (const [u, v, h] of [[-13.5, -8.5, 6.5], [-12, 13, 7], [15, -3.4, 6], [-1.5, 14.5, 5.6], [14.5, 12.5, 6.4]]) d.palm(u, v, h, Math.round(u * 7 + v));
    const crowd = [[-3.2, -3.2], [-1.4, 2.6], [-5.6, 3.4], [-8.6, -3.4], [-1.8, -4.4]].map(([u, v], i) => d.person(u, v, { color: ['#f2ede0', '#e6d6a4', '#f7f2e6', '#d9c79a', '#f2ede0'][i], face: -PI / 2 + (i - 2) * 0.2 }));
    d.label(8.5, 12.4, 4.5, 'Pyramid', 'chip', { max: 70, min: 12 }); d.label(1, 7.6, -8.4, 'Temple gateway', 'chip', { max: 50, min: 8 });
    return {
      artifacts: [[-6.4, 6.2], [-8.4, -10.4], [-4.2, -6.4]], people: [[-3.4, 0.2]], looks: [{ color: '#f7f2e6', hat: '#e0a83c', face: -PI / 2, scale: 1.18 }],
      update(t, dt, since) {
        const sc = since('crown'); crowd.forEach((p, i) => p.bow = sc < 6 ? clamp01(Math.sin(clamp01((sc - i * 0.15) / 6) * PI) * 2.2) : 0); cap.material.opacity = Math.max(pulse(sc, 6), pulse(since('calendar'), 5)) * 0.9;
        const sp = since('papyrus'); scribes.forEach(p => p.bow = sp < 5 ? 0.3 + 0.2 * Math.sin(t * 6) : 0.15);
      }
    };
  },

  // INDUS: a planned city of baked brick: the Great Bath, a granary, straight streets with covered drains ----------------------------
  indus(d) {
    const B = '#b9744c', B2 = '#a8623c', B3 = '#c98a5e';
    // the Great Bath
    d.box(8, 0, -5.5, 11.4, 1.0, 8.4, B); d.box(8, 1.0, -5.5, 11.6, 0.12, 8.6, B2);
    const pool = d.flat(8.2, 5.2, '#2f7f9e', 8, 1.04, -5.5, 0.92); d.flat(8.2, 5.2, '#1d3a44', 8, 1.02, -5.5);
    for (const s of [-1, 1]) for (let i = 0; i < 4; i++) d.box(8 + s * (3.5 - i * 0.3), 1.0, -5.5, 0.34, 0.1 + i * 0.01, 2.2, B3); // steps down at each end
    for (let k = 0; k < 7; k++) for (const s of [-1, 1]) { d.cyl(2.9 + k * 1.7, 1.12, -5.5 + s * 3.9, 0.3, 2.3, B3, 4, 1, PI / 4); }
    for (const s of [-1, 1]) d.box(8, 3.42, -5.5 + s * 3.9, 11.4, 0.22, 0.9, B2);
    d.wall(2.4, -9.6, 13.6, -9.6, 0.9); d.wall(2.4, -1.4, 13.6, -1.4, 0.9); d.wall(2.4, -9.6, 2.4, -1.4, 0.9); d.wall(13.6, -9.6, 13.6, -1.4, 0.9);
    // granary on a brick platform, with air channels
    d.box(9, 0, 7.6, 10.4, 1.3, 7.2, B); for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) d.box(5.4 + i * 2.4, 1.3, 5.4 + j * 2.2, 2, 1.5, 1.8, j % 2 ? B3 : B2);
    for (let i = 0; i < 3; i++) d.box(6.6 + i * 2.4, 0.3, 3.96, 0.3, 0.6, 0.06, '#2a1d14'); d.wall(4.2, 4.4, 13.8, 4.4, 1); d.wall(4.2, 10.8, 13.8, 10.8, 1); d.wall(4.2, 4.4, 4.2, 10.8, 1);
    // straight street with covered drains on both sides, and two-storey brick houses
    for (const s of [-1, 1]) { d.box(-7, 0, s * 2.35, 18, 0.08, 0.42, '#4a3a2e'); for (let k = 0; k < 13; k++) if (k % 4 !== 2) d.box(-15.4 + k * 1.4, 0.07, s * 2.35, 1.25, 0.07, 0.52, B3); }
    const lots = [[-12.2, -6.2, 3.6, 4.4, 3.4], [-12.2, -11.2, 3.6, 3.2, 3.6], [-7.4, -11.6, 3.4, 4.6, 3.6], [-2.6, -11.6, 3.4, 3.4, 3.2], [-12.4, 6.4, 3.8, 4.6, 3.6], [-12.4, 11.6, 3.8, 3.2, 3.4], [-7.2, 12, 3.6, 4.4, 3.2]];
    lots.forEach(([u, v, w, h, dd], i) => { d.house(u, v, w, h, dd, v < 0 ? 0 : PI, i % 2 ? B : B3, { beams: i % 2 === 0 }); d.box(u + w / 2 + 0.2, 0, v, 0.3, 0.1, 0.3, '#4a3a2e'); d.box(u, h + 0.2, v, 0.7, 0.9, 0.7, B2); });
    d.cyl(-2.4, 0, 6.2, 0.95, 0.75, B2, 12); d.cyl(-2.4, 0.76, 6.2, 0.7, 0.02, '#1d3a44', 12); d.solid(-2.4, 6.2, 1.05); d.label(-2.4, 1.9, 6.2, 'Brick well', 'chip', { max: 18 });
    // bead workshop and a trader's cart
    d.box(-7.2, 0, -6.4, 2.6, 0.7, 1.1, C.wood); ['#c8323c', '#2a9d8f', '#e0a83c', '#f7f2e6', '#2c5aa0', '#c8323c'].forEach((c, i) => d.ball(-8.2 + i * 0.4, 0.78, -6.4 + (i % 2) * 0.2, 0.09, c));
    d.box(-7.2, 2.3, -6.4, 3, 0.07, 1.8, '#d9c79a'); for (const [u, v] of [[-8.6, -7.2], [-5.8, -7.2], [-8.6, -5.6], [-5.8, -5.6]]) d.cyl(u, 0, v, 0.07, 2.3, C.cedar, 5);
    const beader = d.person(-7.2, -7.6, { color: '#e6d6a4', face: 0, scale: 0.98 });
    // a wall being laid with standard bricks: it grows when you stack the brick
    const course = d.part(pb => { for (let r = 0; r < 6; r++) for (let k = 0; k < 6; k++) pb.box(-2.5 + k * 0.62 + (r % 2) * 0.31, r * 0.2, 0, 0.58, 0.19, 0.29, (r + k) % 2 ? B : B3); }); course.position.set(-3.6, 0, 10.6);
    const mason = d.person(-5.4, 10.9, { color: '#d9c79a', face: PI / 2 + 0.4 }), scaleGlow = d.lglow(-8.6, 1.6, 6.5, '#ffe08a', 2);
    d.label(8, 4.6, -5.5, 'Great Bath', 'chip', { max: 55, min: 8 }); d.label(9, 4.2, 7.6, 'Granary', 'chip', { max: 55, min: 8 }); d.label(-9, 0.9, 2.35, 'Covered drain', 'chip', { max: 14 });
    for (const [u, v] of [[14.6, 0.6], [-15, -13.4], [0.6, 14.4], [14.8, -12.6]]) d.tree(u, v, 0.9, '#6f8f44');
    return {
      artifacts: [[-3.2, -6.6], [-8.6, 6.5], [-3.6, 13]], people: [[-5.2, -3.4], [-1.2, 2.9]], looks: [{ color: '#e6d6a4', face: -1.2 }, { color: '#e0a83c', hat: '#f7f2e6', face: -PI / 2, scale: 1.15 }],
      update(t, dt, since, still) {
        pool.position.y = 1.04 + (still ? 0 : Math.sin(t * 1.3) * 0.015); const sb = since('brick'), k = sb === Infinity ? 0.34 : clamp01(0.34 + sb / 5 * 0.66);
        course.scale.y = k; mason.bow = sb < 5 ? 0.4 + 0.3 * Math.sin(t * 7) : 0; scaleGlow.material.opacity = pulse(since('weights'), 4) * 0.8; beader.bow = 0.25 + 0.1 * Math.sin(t * 3);
      }
    };
  },

  // PERSIA: a columned audience hall on a terrace, a gate of winged bulls, a walled garden and the Royal Road rider --------------------
  persia(d) {
    const S = '#e4dccb', S2 = '#cfc6b2', D = '#5a5048';
    d.box(8.6, 0, 0, 12.4, 1.7, 17, S2); d.box(8.6, 1.7, 0, 12.6, 0.14, 17.2, S); d.wall(2.4, -8.5, 2.4, -3.4, 1); d.wall(2.4, 3.4, 2.4, 8.5, 1); d.wall(2.4, -8.6, 14.8, -8.6, 1); d.wall(2.4, 8.6, 14.8, 8.6, 1);
    // double stair with carved gift-bearers
    stairs(d, -1.4, 0, 5.4, 7, S, 0.243, 0.54);
    for (const s of [-1, 1]) { d.box(0.5, 0, s * 3, 3.9, 1.7, 0.36, S); for (let k = 0; k < 5; k++) { d.box(-0.9 + k * 0.72, 0.5 + k * 0.18, s * 3.19, 0.2, 0.62, 0.03, D); d.ball(-0.9 + k * 0.72, 1.2 + k * 0.18, s * 3.19, 0.07, D); } }
    // the hall: 4 x 5 tall slender columns with double-bull tops, cedar beams over the back rows
    for (let i = 0; i < 4; i++) for (let j = 0; j < 5; j++) {
      const u = 4.6 + i * 2.75, v = -6.6 + j * 3.3;
      d.cyl(u, 1.84, v, 0.42, 0.34, D, 10, 0.8); d.cyl(u, 2.18, v, 0.27, 6.3, S, 10, 0.86); d.cyl(u, 8.48, v, 0.2, 0.5, '#e0a83c', 8, 1.5);
      d.box(u, 8.98, v, 0.42, 0.4, 1.5, D); for (const s of [-1, 1]) { d.ball(u, 9.3, v + s * 0.7, 0.2, D); d.cone(u, 9.44, v + s * 0.78, 0.05, 0.22, '#e0a83c', 4); }
      d.solid(u, v, 0.5);
    }
    for (let i = 2; i < 4; i++) d.box(4.6 + i * 2.75, 9.4, 0, 0.5, 0.4, 15.4, C.cedar); for (let j = 0; j < 5; j++) d.box(11.5, 9.8, -6.6 + j * 3.3, 4.2, 0.3, 0.44, C.cedar); d.box(11.5, 10.1, 0, 4.6, 0.16, 15.8, '#8a5a34');
    d.box(13.4, 1.84, 0, 1.3, 0.5, 2.2, '#2c5aa0'); d.box(13.6, 2.34, 0, 0.8, 1.7, 1.5, '#e0a83c'); d.box(12.9, 2.34, 0, 0.7, 0.6, 1.3, '#e0a83c'); d.box(13.4, 4.9, 0, 1.6, 0.14, 2.6, '#6d28d9'); for (const s of [-1, 1]) d.cyl(12.8, 2.34, s * 1.2, 0.05, 2.6, '#e0a83c', 5); // the throne
    // gate of all nations: two winged bulls with human heads
    for (const s of [-1, 1]) {
      const v = s * 3.2; d.box(-8, 0, v, 3.2, 0.5, 1.5, S2); d.box(-8.1, 0.5, v, 2.5, 1.5, 0.95, S); for (const q of [-0.9, 0.9]) d.box(-8.1 + q, 0.5, v, 0.34, 1.0, 1.0, S2);
      d.ball(-9.2, 2.5, v, 0.42, S); d.cyl(-9.2, 2.8, v, 0.34, 0.5, '#2c5aa0', 8, 1.1); d.box(-9.45, 2.0, v, 0.3, 0.6, 0.5, D); d.prism(-7.7, 2.0, v, 2.2, 1.3, 0.14, '#e0a83c', 0); d.box(-8, 3.4, v, 1.5, 3.6, 1.3, S); d.solid(-8, v, 1.5);
    }
    d.box(-8, 7, 0, 1.7, 0.6, 7.9, S2); d.box(-8, 7.6, 0, 1.9, 0.2, 8.2, '#2c5aa0');
    // a walled garden (a "paradise") with crossing water channels
    const chan = [d.flat(7.6, 0.6, '#3f93b8', -6.6, 0.06, 10.6), d.flat(0.6, 5.6, '#3f93b8', -6.6, 0.06, 10.6)]; d.box(-6.6, 0, 10.6, 8, 0.05, 0.9, S2); d.box(-6.6, 0, 10.6, 0.9, 0.05, 6, S2); d.cyl(-6.6, 0, 10.6, 0.8, 0.3, S, 10);
    for (const [a, b] of [[-9.6, 8.4], [-3.6, 8.4], [-9.6, 12.8], [-3.6, 12.8]]) { d.cyp(a, b, 0.75); for (let k = 0; k < 4; k++) d.ball(a + (k % 2 ? 0.8 : -0.8), 0.12, b + (k < 2 ? 0.6 : -0.6), 0.14, ['#c8323c', '#e0a83c', '#f7f2e6', '#c85a9a'][k]); }
    for (let k = 0; k < 5; k++) d.cyp(-12.4 + k * 2.9, 15, 0.8);
    // province banners along the way in: they light up when the governor's seal is used
    const ban = [-13.4, -11, -5.6, -3.2].map((u, i) => { for (const s of [-1, 1]) { d.cyl(u, 0, s * 2.7, 0.05, 3.6, '#e0a83c', 5); d.box(u, 2.3, s * 2.7, 0.04, 1.2, 0.6, ['#6d28d9', '#2c5aa0', '#a53a2b', '#2a9d8f'][i]); } return d.lglow(u, 3.2, 0, '#e9d5ff', 2.4); });
    // the Royal Road: a relay station and a rider who gallops off with the message
    d.house(-5.2, -10.4, 4.4, 2.8, 3.2, 0, '#cdb892', { awning: '#6d28d9' }); d.box(-9.4, 0, -10.6, 1.6, 0.7, 0.5, C.wood); d.box(-9.4, 0.7, -10.6, 1.6, 0.06, 0.1, C.woodDark);
    const waiting = d.part(pb => horse(pb, 0, 0, 0, '#8a6a48', '#a53a2b')); waiting.position.set(-9.4, 0, -8.6);
    const rider = d.part(pb => horse(pb, 0, 0, 0)); rider.position.set(-13, 0, -7); rider.rotation.y = PI;
    d.label(-5.2, 3.8, -10.4, 'Relay station', 'chip', { max: 30 }); d.label(8.6, 11.4, 0, 'Audience hall', 'chip', { max: 60, min: 12 }); d.label(-8, 8.6, 0, 'Gate of All Nations', 'chip', { max: 40, min: 7 }); d.label(-6.6, 1.6, 10.6, 'Walled garden', 'chip', { max: 20 });
    const guards = [-1, 1].map(s => d.person(-2.4, s * 3.9, { color: '#e0a83c', hat: '#6d28d9', face: -PI / 2 }));
    return {
      artifacts: [[-12.6, -9.6], [-12, 5.6], [-1.6, -6.4]], people: [[-4.4, 0.4]], looks: [{ color: '#6d28d9', hat: '#e0a83c', face: -PI / 2, scale: 1.18 }],
      update(t, dt, since, still) {
        const sm = since('message'), a = clamp01(sm / 7); rider.position.set(sm < 7 ? -13 - a * a * 70 : -13, sm < 7 && !still ? Math.abs(Math.sin(t * 13)) * 0.22 : 0, -7); rider.rotation.z = 0;
        const ss = since('satrap'); ban.forEach((g, i) => g.material.opacity = ss < 6 ? clamp01((ss - i * 0.5) * 2) * clamp01(6 - ss) * 0.8 : 0); guards.forEach(p => p.bow = pulse(ss, 3) * 0.6);
        chan.forEach(c => c.material.color.setHSL(0.55, 0.5, 0.48 + (still ? 0 : Math.sin(t * 2) * 0.03)));
      }
    };
  },

  // KUSH: a field of steep pyramids with chapels, an iron furnace, the archers' range and the queen's pavilion ----------------------
  kush(d) {
    const S = '#c08f5c', S2 = '#a9774a', S3 = '#d2a878';
    [[6, -11, 2.5, 7], [10.2, -8.4, 3, 8.4], [14.2, -11.8, 2.2, 6], [13.6, -3.6, 2.8, 7.8], [8.6, -2.2, 2.2, 6.2], [13.8, 3.4, 2.4, 6.8], [9.4, 4.4, 2, 5.6], [5.4, -5.6, 1.7, 4.8]].forEach(([u, v, r, h], i) => {
      d.cyl(u, 0, v, r * 1.02, 0.3, S2, 4, 1, PI / 4); d.cone(u, 0.3, v, r, h, i % 2 ? S : S3, 4, PI / 4); d.cone(u, 0.3 + h * 0.86, v, r * 0.15, h * 0.15, '#e9dcc0', 4, PI / 4);
      const fu = u - r * 0.71 - 0.55; d.box(fu, 0, v, 1.1, 1.5, 1.3, S3); d.box(fu - 0.5, 0, v - 0.5, 0.3, 1.9, 0.44, S); d.box(fu - 0.5, 0, v + 0.5, 0.3, 1.9, 0.44, S); d.box(fu - 0.58, 0, v, 0.05, 1.1, 0.5, '#2a1d14'); d.box(fu - 0.5, 1.9, v, 0.36, 0.12, 1.5, '#e0a83c');
      d.solid(u, v, r * 0.85); d.solid(fu, v, 0.8);
    });
    // iron-making: a clay furnace with bellows, ore and a slag heap
    d.cyl(-5.2, 0, -9.2, 0.95, 1.9, '#9a5a3a', 9, 0.62); d.cyl(-5.2, 1.9, -9.2, 0.6, 0.1, '#3a2a22', 9); for (const s of [-1, 1]) { d.pot(-6.3, 0, -9.2 + s * 0.9, 1.1, '#7b4a2a'); d.cyl(-5.9, 0.25, -9.2 + s * 0.7, 0.05, 0.8, '#6f4a2a', 5, 1, 0, 0, PI / 2); }
    for (let k = 0; k < 9; k++) d.rock(-3.2 + (k % 3) * 0.6, k > 5 ? 0.3 : 0, -10.6 + Math.floor(k / 3) * 0.5, 0.42, k % 2 ? '#3a3632' : '#5a4a44'); for (let k = 0; k < 5; k++) d.rock(-7.6 + k * 0.4, 0, -11.2, 0.3, '#8a4a30');
    d.box(-3.4, 0, -7.4, 0.7, 0.5, 0.5, '#4a463e'); d.solid(-5.2, -9.2, 1.4);
    const fire = d.lglow(-5.2, 2.2, -9.2, '#ff8a3a', 2.4), sparks = d.lglow(-3.4, 0.9, -7.4, '#ffd27a', 1.4); const smith = d.person(-3.6, -8.4, { color: '#a9774a', face: 0.6 }), bellow = d.person(-7.1, -9.2, { color: '#d2a878', face: PI / 2 });
    // archers' range
    const targets = [0, 1, 2].map(i => { const u = 3.6, v = 9.4 + i * 2.2; d.cyl(u, 0, v, 0.06, 1.3, C.woodDark, 5); d.cyl(u, 1.3, v, 0.52, 0.12, '#e6d6a4', 12, 1, 0, 0, PI / 2); d.cyl(u - 0.07, 1.3, v, 0.22, 0.04, '#a53a2b', 10, 1, 0, 0, PI / 2); return [u, v]; });
    const archers = [0, 1, 2].map(i => d.person(-9.4, 9.4 + i * 2.2, { color: ['#f2ede0', '#c8323c', '#f2ede0'][i], hat: i === 1 ? '#e0a83c' : null, face: PI / 2 }));
    const arrows = [0, 1, 2].map(() => { const m = d.part(pb => { pb.cyl(0, 0, 0, 0.02, 0.8, '#d8c27a', 4, 1, 0, 0, PI / 2); pb.cone(0.42, -0.04, 0, 0.05, 0.12, '#4a463e', 4); }); m.visible = false; return m; });
    d.box(-9.4, 0.01, 11.6, 0.3, 0.03, 7, '#e9dcc0');
    // the Kandake's pavilion: painted columns, a lion throne, gold
    for (const [a, b] of [[-1.6, 1.6], [1.6, 1.6], [-1.6, 5.2], [1.6, 5.2]]) { d.cyl(a, 0, b, 0.26, 3.4, '#f2e9d3', 8, 0.85); d.cyl(a, 1.2, b, 0.27, 0.3, '#c2410c', 8); d.cyl(a, 3.4, b, 0.22, 0.4, '#e0a83c', 8, 1.5); d.solid(a, b, 0.4); }
    d.box(0, 3.8, 3.4, 4.2, 0.24, 4.6, S3); d.box(0, 4.04, 3.4, 4.4, 0.1, 4.8, '#c2410c'); d.box(0.7, 0, 3.4, 1.6, 0.3, 2.2, S2); d.box(1.1, 0.3, 3.4, 0.7, 0.7, 1.1, '#e0a83c'); d.box(1.4, 1.0, 3.4, 0.14, 1.1, 1.1, '#e0a83c');
    for (const s of [-1, 1]) { d.box(0.4, 0.3, 3.4 + s * 0.8, 0.9, 0.42, 0.3, '#e0a83c'); d.ball(-0.1, 0.84, 3.4 + s * 0.8, 0.17, '#e0a83c'); }
    for (const [u, v, h] of [[-13.4, -5.2, 6.6], [-12.4, 5.4, 6], [-14.4, 13.6, 7], [2, -13.6, 6.2], [15, 9.6, 5.6]]) d.palm(u, v, h, Math.round(u * 5 + v * 3));
    d.label(10.2, 9.6, -8.4, 'Royal pyramids', 'chip', { max: 60, min: 10 }); d.label(-5.2, 3, -9.2, 'Iron furnace', 'chip', { max: 26 }); d.label(-3, 2.6, 11.6, "Archers' range", 'chip', { max: 30 });
    return {
      artifacts: [[-11.6, 7.2], [-8.6, -6.4], [-4.4, 4.6]], people: [[-1.6, 3.4]], looks: [{ color: '#c2410c', hat: '#e0a83c', face: -PI / 2, scale: 1.2 }],
      update(t, dt, since, still) {
        const si = since('iron'); fire.material.opacity = 0.45 + (still ? 0 : 0.15 * Math.sin(t * 9)) + pulse(si, 5) * 0.5; sparks.material.opacity = si < 3 ? Math.abs(Math.sin(si * 14)) : 0; smith.bow = si < 3 ? Math.abs(Math.sin(si * 7)) * 0.9 : 0.1; bellow.bow = 0.3 + 0.3 * Math.sin(t * 4);
        const sb = since('bow'); arrows.forEach((m, i) => { const s = sb - i * 0.35; m.visible = s > 0 && s < 4; if (m.visible) { const a = clamp01(s / 0.7); m.position.set(-8.8 + (targets[i][0] - 0.4 + 8.8) * a, 1.35 + Math.sin(a * PI) * 0.5, targets[i][1]); } }); archers.forEach((p, i) => p.bow = sb > i * 0.35 - 0.3 && sb < i * 0.35 ? -0.3 : 0);
      }
    };
  },

  // MALI: the great mud-brick mosque, the gold and salt market, the library of Timbuktu and a caravan ---------------------------------
  mali(d) {
    const M = '#c99a63', M2 = '#b5854f', M3 = '#d9b07a', W = '#5a3d24';
    d.box(9.2, 0, 0, 11.6, 0.7, 16.4, M2); stairs(d, 2.6, 0, 3.4, 3, M3, 0.233, 0.4);
    d.box(9.8, 0.7, 0, 9.4, 5.2, 13.6, M); d.box(9.8, 5.9, 0, 9.6, 0.2, 13.8, M3);
    // buttresses with pointed tops all the way round the front and sides
    for (let k = 0; k < 9; k++) { const v = -6.4 + k * 1.6; if (Math.abs(v) < 0.1 || Math.abs(Math.abs(v) - 4.8) < 0.1) continue; d.cyl(4.95, 0.7, v, 0.38, 5.6, M3, 4, 0.55, PI / 4); d.cone(4.95, 6.3, v, 0.22, 0.6, M3, 4, PI / 4); }
    for (const s of [-1, 1]) for (let k = 0; k < 6; k++) { d.cyl(6.2 + k * 1.6, 0.7, s * 6.9, 0.38, 5.6, M3, 4, 0.55, PI / 4); d.cone(6.2 + k * 1.6, 6.3, s * 6.9, 0.22, 0.6, M3, 4, PI / 4); }
    // three towers with wooden beams (toron) and an ostrich egg on each spire
    [[-4.8, 8.6], [0, 10.4], [4.8, 8.6]].forEach(([v, h]) => {
      d.cyl(5.2, 0.7, v, 1.5, h, M, 4, 0.62, PI / 4); d.cone(5.2, 0.7 + h, v, 0.92, 1.5, M3, 4, PI / 4); d.cyl(5.2, 2.2 + h, v, 0.04, 0.5, W, 4); d.ball(5.2, 2.8 + h, v, 0.16, '#f7f2e6', 1.25);
      for (let r = 0; r < 4; r++) for (let k = -1; k <= 1; k++) d.box(4.1 + r * 0.1, 2.4 + r * (h - 2.6) / 4, v + k * 0.55 * (1 - r * 0.12), 0.7, 0.07, 0.07, W);
    });
    d.box(4.42, 0.7, 2.4, 0.08, 2.5, 1.1, '#2a1d14'); d.box(4.42, 0.7, -2.4, 0.08, 2.5, 1.1, '#2a1d14'); d.solid(9.6, 0, 7.4); d.solid(5.4, -4.8, 2.6); d.solid(5.4, 4.8, 2.6); d.solid(9.6, -6, 3.4); d.solid(9.6, 6, 3.4);
    // gold and salt market: slabs of salt, pans of gold dust, the king's tax table
    for (let k = 0; k < 4; k++) { d.box(-6.4 + (k % 2) * 0.12, k * 0.17, -8.6, 1.3, 0.16, 0.7, '#f4f1ea'); d.box(-4.6, k * 0.17, -9 + (k % 2) * 0.1, 1.3, 0.16, 0.7, '#ebe7dd'); }
    d.box(-2.2, 0, -8.6, 2, 0.6, 1, C.wood); for (let k = 0; k < 3; k++) { d.cyl(-2.9 + k * 0.7, 0.6, -8.6, 0.24, 0.07, '#8a6a3a', 10); d.ball(-2.9 + k * 0.7, 0.7, -8.6, 0.13, '#e0a83c', 0.6); }
    for (const [u, v] of [[-7.4, -10.4], [-1.2, -10.4], [-7.4, -7.2], [-1.2, -7.2]]) d.cyl(u, 0, v, 0.08, 2.6, W, 5); d.box(-4.3, 2.6, -8.8, 6.8, 0.08, 3.8, '#a16207'); d.box(-4.3, 2.68, -8.8, 6.8, 0.03, 1.2, '#f2e9d3');
    const traders = [d.person(-6.2, -10.2, { color: '#2c5aa0', hat: '#2c5aa0', face: 0 }), d.person(-2.4, -10.2, { color: '#f2ede0', hat: '#f2ede0', face: 0 }), d.person(-4.2, -6.6, { color: '#a16207', hat: '#e0a83c', face: PI })];
    const gold = d.lglow(-2.2, 1.2, -8.6, '#ffd27a', 2);
    // the library of Timbuktu: a mud-brick school with reading stands
    d.house(-5.6, 10.4, 6.2, 3.4, 4, PI, M, { beams: true }); for (let k = 0; k < 5; k++) d.cone(-8.2 + k * 1.3, 3.5, 12.4, 0.18, 0.6, M3, 4, PI / 4);
    [-9.6, -7.6, -3.6].forEach((u, i) => { d.box(u, 0, 6.9, 0.5, 0.5, 0.36, W); d.box(u, 0.5, 6.9, 0.56, 0.04, 0.44, '#f2e9d3', 0, 0.3); });
    const readers = [d.person(-9.6, 6, { color: '#f2ede0', hat: '#f2ede0', face: 0 }), d.person(-7.6, 6, { color: '#8fa9c9', hat: '#f2ede0', face: 0 })], pages = d.lglow(-8.6, 1.2, 6.9, '#fff1c2', 2.2);
    // the caravan: three loaded camels that set off across the Sahara
    const caravan = d.part(pb => { for (let k = 0; k < 3; k++) camel(pb, -k * 2.7, 0, 0, k % 2 ? '#c9a06a' : '#b98a55', ['#f4f1ea', '#a16207', '#f4f1ea'][k]); pb.cyl(1.6, 0, 0.7, 0.2, 1.0, '#2c5aa0', 7, 0.7); pb.ball(1.6, 1.5, 0.7, 0.15, '#6b4a34'); pb.ball(1.6, 1.62, 0.7, 0.17, '#2c5aa0', 0.6); });
    caravan.position.set(-9, 0, 2.9); caravan.rotation.y = PI;
    // baobabs
    for (const [u, v] of [[-13.6, -11.6], [-14, 12.6], [1, 14], [15.4, -10]]) { d.cyl(u, 0, v, 0.95, 3.6, '#8a7560', 8, 0.72); for (let k = 0; k < 5; k++) { d.cyl(u + Math.cos(k * 1.26) * 0.5, 3.4, v + Math.sin(k * 1.26) * 0.5, 0.12, 1.3, '#8a7560', 5, 0.6, 0, Math.cos(k * 1.26) * 0.6, Math.sin(k * 1.26) * 0.6); d.ball(u + Math.cos(k * 1.26) * 1.3, 4.6, v + Math.sin(k * 1.26) * 1.3, 0.62, '#6c8a3c', 0.6); } d.solid(u, v, 1.1); }
    d.label(8, 13.6, 0, 'Great mosque of mud brick', 'chip', { max: 60, min: 12 }); d.label(-4.3, 3.5, -8.8, 'Gold and salt market', 'chip', { max: 30 }); d.label(-5.6, 4.6, 10.4, 'Library', 'chip', { max: 30 });
    return {
      artifacts: [[-9.4, -6.6], [-11.6, 7.4], [-12.6, -2.9]], people: [[-3.2, 0.3]], looks: [{ color: '#f7f2e6', hat: '#e0a83c', face: -PI / 2, scale: 1.2 }],
      update(t, dt, since, still) {
        const sg = since('gold'); gold.material.opacity = 0.25 + pulse(sg, 5) * 0.7; traders.forEach((p, i) => p.bow = sg < 4 ? Math.max(0, Math.sin(sg * 3 - i)) * 0.5 : 0);
        const sc = Math.min(since('camel'), since('gold') + 1.5), a = clamp01(sc / 12); caravan.position.set(sc < 12 ? -9 - a * 46 : -9, sc < 12 && !still ? Math.abs(Math.sin(t * 5)) * 0.06 : 0, 2.9);
        pages.material.opacity = pulse(since('book'), 5) * 0.85; readers.forEach(p => p.bow = 0.28 + 0.06 * Math.sin(t * 2));
      }
    };
  }
};

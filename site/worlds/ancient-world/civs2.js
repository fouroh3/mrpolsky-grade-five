// Landmarks for the six western districts: Rome, Sumer, China, Arabia, Axum, Ife and Benin.
// Same local frame and return shape as civs1.js.
import { THREE, C } from './kit.js';
import { stairs, camel } from './civs1.js';

const PI = Math.PI, clamp01 = x => Math.max(0, Math.min(1, x)), pulse = (s, dur) => s < dur ? Math.sin(clamp01(s / dur) * PI) : 0;

export const LAND2 = {
  // ROME: an aqueduct of arches, a domed temple of concrete, a triumphal arch over a paved road, a bakery and a fort gate ------------
  rome(d) {
    const T = '#d9ccb0', T2 = '#c2b393', BR = '#b5653f', M = '#efe9dc';
    // aqueduct along the back, two tiers of arches
    for (let k = 0; k <= 10; k++) { const v = -15 + k * 3; d.box(13.6, 0, v, 1.5, 4.4, 0.9, T); d.box(13.6, 6.2, v, 1.3, 2.4, 0.7, T); if (k < 10) { d.arch(13.6, 4.4, v + 1.5, 1.2, T2, PI / 2, 1.3, 1.2); d.arch(13.6, 8.4, v + 1.5, 1.15, T2, PI / 2, 1.1, 1.0); d.box(13.6, 5.5, v + 1.5, 1.4, 0.7, 3, T); } }
    d.box(13.6, 9.5, 0, 1.3, 0.5, 30.6, T2); d.wall(13.6, -15, 13.6, 15, 0.9);
    const flow = d.flat(0.7, 30.4, '#4fb3d9', 13.6, 10.02, 0, 0.9); flow.material.opacity = 0;
    // the fountain it feeds
    d.cyl(9.6, 0, 9.4, 2.1, 0.7, T, 14); d.cyl(9.6, 0.7, 9.4, 0.5, 1.3, T2, 8); d.cyl(9.6, 2, 9.4, 0.95, 0.16, T, 12); d.solid(9.6, 9.4, 2.3);
    const basin = d.flat(3.7, 3.7, '#3f93b8', 9.6, 0.3, 9.4, 0.9), fall = d.part(pb => pb.cyl(0, 0, 0, 0.14, 7.6, '#7fd0ee', 6), new THREE.MeshBasicMaterial({ color: '#8fd8f2', transparent: true, opacity: 0.8 })); fall.position.set(11.6, 2.1, 9.4); fall.visible = false; d.box(12.6, 9.4, 9.4, 2.2, 0.2, 0.5, T2);
    // domed temple: brick-faced concrete drum, a dome with an open eye, a columned porch
    d.cyl(6.6, 0, -6.6, 4.5, 0.5, T2, 20); d.cyl(6.6, 0.5, -6.6, 4.1, 4.4, BR, 20); d.cyl(6.6, 4.9, -6.6, 4.25, 0.4, T, 20); d.dome(6.6, 5.3, -6.6, 4.1, 3.3, '#b8b2a4'); d.cyl(6.6, 8.5, -6.6, 0.8, 0.12, '#2a2622', 12);
    for (let k = 0; k < 6; k++) d.col(1.7, 0.5, -9.1 + k, 4.2, 0.26, M); d.box(2.3, 4.7, -6.6, 2.3, 0.5, 6.2, T); d.prism(2.3, 5.2, -6.6, 2.4, 1.3, 6.4, BR); d.box(2.9, 0.5, -6.6, 1.2, 4.2, 5.4, T2); d.box(2.26, 0.5, -6.6, 0.06, 3.2, 1.6, '#4a3424');
    stairs(d, 0.3, -6.6, 6, 2, T, 0.25, 0.5); d.solid(6.6, -6.6, 4.4); d.solid(2.4, -6.6, 2.9);
    const eye = d.lglow(6.6, 6.5, -6.6, '#fff1c2', 6);
    // triumphal arch over the paved road, with milestones
    for (const s of [-1, 1]) { d.box(-10, 0, s * 2.9, 2, 5.2, 1.8, M); for (const q of [-0.6, 0.6]) d.col(-11.1, 0, s * 2.9 + q, 4.6, 0.17, T); d.solid(-10, s * 2.9, 1.5); }
    d.box(-10, 5.2, 0, 2.1, 1.9, 7.9, M); d.arch(-10, 3.25, 0, 1.95, T, PI / 2, 2, 1.3); d.box(-11.07, 5.5, 0, 0.05, 1.2, 5.4, '#7c2d12'); d.box(-10, 7.1, 0, 2.3, 0.2, 8.2, T2);
    d.part(pb => { pb.box(0, 0, 0, 1.6, 0.5, 0.7, '#8a6a3a'); for (const q of [-0.5, 0, 0.5]) pb.ball(0.9, 0.55, q * 0.9, 0.2, '#8a6a3a'); pb.cyl(-0.4, 0.5, 0, 0.16, 0.8, '#8a6a3a', 6, 0.7); pb.ball(-0.4, 1.45, 0, 0.14, '#8a6a3a'); }).position.set(-10, 7.3, 0); // bronze chariot on top
    for (let k = 0; k < 13; k++) for (let j = -1; j <= 1; j++) d.box(-15.4 + k * 1.2 + (j ? 0.3 : 0), 0.01, j * 1.02, 1.1, 0.05, 0.96, (k + j) % 2 ? '#8f8b82' : '#7d7970');
    const stone = d.part(pb => pb.box(0, 0, 0, 1.1, 0.07, 0.96, '#a39c8d')); stone.position.set(0.6, 0.01, 0);
    for (const u of [-14, -6.5]) { d.cyl(u, 0, 2.2, 0.22, 1.1, T, 8); d.solid(u, 2.2, 0.3); }
    // the bakery of Terentius Neo: a round oven, a millstone and a counter of round loaves
    d.house(-5.4, 9.6, 5.6, 3.2, 3.6, PI, '#d9b99a', { awning: '#7c2d12' }); d.prism(-5.4, 3.2, 9.6, 5.8, 1.1, 3.8, BR);
    d.cyl(-9.6, 0, 8.6, 1.1, 0.9, BR, 10); d.dome(-9.6, 0.9, 8.6, 1.1, 1.0, BR); d.box(-9.6, 0.5, 7.52, 0.6, 0.5, 0.08, '#1a1410'); d.solid(-9.6, 8.6, 1.2);
    d.cyl(-1.6, 0, 8.4, 0.55, 0.5, '#8f8b82', 10); d.cyl(-1.6, 0.5, 8.4, 0.42, 0.7, '#7d7970', 10, 0.5); d.box(-1.6, 0.9, 8.4, 1.9, 0.07, 0.07, C.woodDark); d.solid(-1.6, 8.4, 0.7);
    d.box(-5.4, 0, 6.8, 3.2, 0.9, 0.6, T); for (let k = 0; k < 6; k++) { d.cyl(-6.6 + k * 0.48, 0.9, 6.8, 0.19, 0.1, '#c98a4a', 8); d.box(-6.6 + k * 0.48, 0.99, 6.8, 0.36, 0.02, 0.03, '#8a5a2a'); }
    const oven = d.lglow(-9.6, 0.8, 7.5, '#ff8a3a', 1.4); oven.material.opacity = 0.7; d.person(-4.2, 7.9, { color: '#f2ede0', face: 0 });
    // a fort gate with a writing table of thin wooden tablets (letters like Claudia Severa's)
    for (const s of [-1, 1]) { d.box(-6, 0, -12.4 + s * 2.3, 2, 4, 2, C.wood); d.box(-6, 4, -12.4 + s * 2.3, 2.3, 0.2, 2.3, C.woodDark); for (const q of [-0.7, 0.7]) d.box(-6 + q, 4.2, -12.4 + s * 2.3, 0.5, 0.5, 2.1, C.wood); d.solid(-6, -12.4 + s * 2.3, 1.4); }
    d.box(-6, 2.8, -12.4, 1.2, 0.3, 2.6, C.woodDark); for (let k = 0; k < 7; k++) for (const s of [-1, 1]) d.cyl(-6, 0, -12.4 + s * (3.7 + k * 0.42), 0.18, 2.8 + (k % 2) * 0.2, C.wood, 6, 0.3);
    d.box(-2.6, 0, -10.2, 1.5, 0.7, 0.8, C.wood); for (let k = 0; k < 3; k++) d.box(-3 + k * 0.4, 0.71, -10.2, 0.3, 0.02, 0.5, '#e0c79a', 0.3 * k);
    for (const [u, v] of [[15, -13.5], [-14.6, 12.4], [2.4, 14.2], [-14, -9]]) d.cyp(u, v, 1.05);
    d.label(13.6, 10.9, -4, 'Aqueduct', 'chip', { max: 60, min: 10 }); d.label(6.6, 9.6, -6.6, 'Domed temple of concrete', 'chip', { max: 55, min: 9 }); d.label(-5.4, 4.9, 9.6, 'Bakery', 'chip', { max: 30 }); d.label(-6, 5.2, -12.4, 'Fort gate', 'chip', { max: 30 }); d.label(9.6, 3, 9.4, 'Fountain', 'chip', { max: 26 });
    return {
      artifacts: [[2.4, 3.2], [-1.4, -3.6], [5.4, 11.6]], people: [[-6.4, 5.4], [-3.4, -8.6]], looks: [{ color: '#f2ede0', face: -0.4 }, { color: '#8a3a5a', hat: null, face: -2.2 }],
      update(t, dt, since, still) {
        const sw = since('water'), on = sw < 30; flow.material.opacity = on ? clamp01(sw / 2) * 0.9 * clamp01((30 - sw) / 3) : 0; fall.visible = sw > 2 && sw < 29; basin.position.y = 0.3 + (on ? clamp01((sw - 2.5) / 5) * 0.34 : 0) + (still ? 0 : Math.sin(t * 2) * 0.01);
        eye.material.opacity = 0.25 + pulse(since('arch'), 5) * 0.6; const sr = since('road'); stone.position.y = sr < 1.2 ? 0.01 + (1 - sr / 1.2) * 1.4 : 0.01; stone.visible = sr !== Infinity;
      }
    };
  },

  // SUMER: a stepped temple tower (ziggurat), canals and barley, a school for scribes, the law stone and a cart with solid wheels ----
  sumer(d) {
    const M = '#c9a06a', M2 = '#b48a56', M3 = '#d9b680';
    const tier = (u, w, dd, y0, h, c) => { d.box(u, y0, 0, w, h, dd, c); const n = Math.round(dd / 1.5); for (let k = 0; k <= n; k++) d.box(u - w / 2 - 0.08, y0, -dd / 2 + k * dd / n, 0.18, h, 0.5, M3); for (const s of [-1, 1]) for (let k = 0; k <= Math.round(w / 1.6); k++) d.box(u - w / 2 + k * w / Math.round(w / 1.6), y0, s * (dd / 2 + 0.08), 0.5, h, 0.18, M3); d.box(u, y0 + h, 0, w + 0.2, 0.14, dd + 0.2, M2); };
    tier(9, 12.4, 15.4, 0, 3.2, M); tier(9.8, 8.6, 10.6, 3.34, 2.7, M3); tier(10.4, 5.6, 6.8, 6.18, 2.3, M);
    d.box(10.6, 8.62, 0, 3.2, 2.5, 3.8, '#2c5aa0'); d.box(10.6, 11.12, 0, 3.5, 0.24, 4.1, '#e0a83c'); d.box(8.96, 8.62, 0, 0.06, 1.8, 1.1, '#1a1410'); for (const s of [-1, 1]) d.box(8.97, 8.62, s * 1.4, 0.05, 2.4, 0.3, '#e0a83c');
    // the great stair: three flights
    for (let i = 0; i < 12; i++) d.box(-3 + i * 0.5 + 0.25, 0, 0, 0.5, 0.27 * (i + 1), 2.5, M3); for (const s of [-1, 1]) d.box(-0.2, 0, s * 1.4, 6.2, 1.5, 0.3, M2);
    for (let i = 0; i < 10; i++) d.box(3 + i * 0.25 + 0.4, 3.34, 0, 0.3, 0.27 * (i + 1), 2, M3); for (let i = 0; i < 8; i++) d.box(5.7 + i * 0.24 + 0.4, 6.18, 0, 0.3, 0.28 * (i + 1), 1.6, M3);
    for (const s of [-1, 1]) for (let i = 0; i < 10; i++) d.box(2.5, 0, s * (7.4 - i * 0.56), 1.0, 0.32 * (i + 1) > 3.2 ? 3.2 : 0.32 * (i + 1), 0.56, M3); // side stairs along the front face
    d.solid(9.4, 0, 7.4); d.solid(5.4, -5.4, 3.2); d.solid(5.4, 5.4, 3.2); d.solid(12.6, -5.6, 3.2); d.solid(12.6, 5.6, 3.2); d.wall(3, -7.6, 3, -1.6, 0.8); d.wall(3, 1.6, 3, 7.6, 0.8);
    const shrine = d.lglow(10.6, 10.4, 0, '#bfe0ff', 5);
    // canal, date palms and plots of barley
    const canal = d.flat(11, 1.1, '#3f93b8', -9, 0.05, 12.4); d.box(-9, 0, 12.4, 11.4, 0.04, 1.6, M2);
    for (let k = 0; k < 4; k++) { d.box(-13 + k * 2.7, 0, 14.6, 2.3, 0.08, 1.8, '#6f5236'); for (let q = 0; q < 12; q++) d.cone(-13.9 + k * 2.7 + (q % 4) * 0.6, 0.06, 14 + Math.floor(q / 4) * 0.6, 0.09, 0.62, k % 2 ? '#9fb04a' : '#d8b65a', 4); }
    for (const [u, v, h] of [[-14.6, 10.6, 6.6], [-10, 10.4, 5.8], [-5.4, 10.6, 6.4], [-2.4, 13.6, 6], [14.6, 11.4, 6.2]]) d.palm(u, v, h, Math.round(u * 3 + v));
    // the tablet house: a school for scribes
    d.house(-7.2, -11, 6, 2.9, 3.8, 0, M3, { beams: true }); for (let k = 0; k < 3; k++) { d.box(-9 + k * 1.8, 0, -7.6, 1.3, 0.36, 0.5, M2); d.box(-9 + k * 1.8, 0.37, -7.6, 0.36, 0.05, 0.3, '#b98a5a'); }
    const pupils = [0, 1, 2].map(k => d.person(-9 + k * 1.8, -6.9, { color: ['#f2ede0', '#d9c79a', '#e6d6a4'][k], face: PI, scale: 0.84 })), teacher = d.person(-7.2, -8.6, { color: '#2c5aa0', face: 0 });
    // the law stone: a tall black stone pillar covered in tiny writing
    d.box(-2.4, 0, -7, 1.3, 0.4, 1.1, M2); d.cyl(-2.4, 0.4, -7, 0.44, 2.5, '#2a2622', 9, 0.78); d.ball(-2.4, 2.9, -7, 0.35, '#2a2622', 0.7); for (let r = 0; r < 9; r++) d.box(-2.83 + r * 0.008, 0.6 + r * 0.19, -7, 0.02, 0.03, 0.62 - r * 0.03, '#8d8a80'); d.solid(-2.4, -7, 0.8);
    const law = d.lglow(-2.4, 2, -7, '#ffe9a8', 3);
    // a ring of sixty counting stones, and a cart with solid wheels
    const ring = d.part(pb => { for (let k = 0; k < 60; k++) pb.ball(Math.cos(k / 60 * 2 * PI) * 1.7, 0.05, Math.sin(k / 60 * 2 * PI) * 1.7, k % 5 ? 0.06 : 0.11, k % 5 ? '#e8dcc0' : '#e0a83c', 0.7); pb.cyl(0, 0, 0, 0.1, 0.9, '#8a5a34', 6); }); ring.position.set(-12, 0, -4.6);
    const hand = d.part(pb => pb.box(0.8, 0.07, 0, 1.6, 0.04, 0.07, '#a53a2b')); hand.position.set(-12, 0, -4.6); const ringGlow = d.lglow(-12, 0.6, -4.6, '#ffe08a', 4);
    const cart = d.part(pb => { pb.box(0, 0.5, 0, 2, 0.14, 1.1, '#8a5a34'); for (const s of [-1, 1]) { pb.box(0, 0.64, s * 0.5, 2, 0.4, 0.07, '#7b4a2a'); pb.box(1.4, 0.5, s * 0.25, 1.4, 0.07, 0.07, '#6a4424'); } for (let k = 0; k < 4; k++) pb.ball(-0.6 + (k % 2) * 0.9, 0.82, -0.2 + Math.floor(k / 2) * 0.4, 0.3, '#d8b65a', 0.7); });
    const wheels = [[-0.6, 0.62], [-0.6, -0.62], [0.6, 0.62], [0.6, -0.62]].map(([a, b]) => { const w = d.part(pb => { pb.cyl(0, -0.06, 0, 0.44, 0.12, '#9a6a3c', 12); pb.box(0, 0.06, 0, 0.8, 0.02, 0.1, '#6a4424'); pb.box(0, 0.06, 0, 0.1, 0.02, 0.8, '#6a4424'); }); w.rotation.x = PI / 2; w.userData.o = [a, b]; return w; });
    d.label(9.4, 12.6, 0, 'Ziggurat', 'chip', { max: 70, min: 12 }); d.label(-7.2, 4, -11, 'School for scribes', 'chip', { max: 30 }); d.label(-2.4, 3.9, -7, 'Law stone', 'chip', { max: 26 }); d.label(-9, 1, 12.4, 'Canal', 'chip', { max: 20 });
    return {
      artifacts: [[-4.6, -4.4], [-12, -8.4], [-4.4, 5.4]], people: [[0.6, 3], [-0.6, -5.6]], looks: [{ color: '#f7f2e6', hat: '#e0a83c', face: -PI / 2 - 0.3, scale: 1.12 }, { color: '#7c2d12', hat: '#e0a83c', face: -1.9, scale: 1.18 }],
      update(t, dt, since, still) {
        const sx = since('sixty'), a = sx < 6 ? sx / 6 : 0; hand.rotation.y = -a * 2 * PI; ringGlow.material.opacity = pulse(sx, 6) * 0.7; shrine.material.opacity = 0.2 + pulse(since('tablet'), 5) * 0.5; law.material.opacity = pulse(since('tablet'), 5) * 0.6;
        pupils.forEach((p, i) => p.bow = 0.25 + (since('tablet') < 5 ? 0.25 * Math.sin(t * 6 + i) : 0)); teacher.sway = 0.8;
        const sw = since('wheel'), k = sw < 9 ? Math.sin(clamp01(sw / 9) * PI) : 0, cu = -9 + k * 9; cart.position.set(cu, 0, 3.4); wheels.forEach(w => { w.position.set(cu + w.userData.o[0], 0.44, 3.4 + w.userData.o[1]); w.rotation.y = -cu / 0.44; });
        canal.material.color.setHSL(0.55, 0.5, 0.46 + (still ? 0 : Math.sin(t * 2) * 0.03));
      }
    };
  },

  // CHINA: the long wall with watchtowers, a palace hall with sweeping roofs, the buried clay army, silk and paper ------------------
  china(d) {
    const G = '#8d8a80', G2 = '#77746b', R = '#b3312a', TI = '#4f6f63', W = '#f1ead8';
    // the wall along the back and one side
    for (let k = 0; k < 11; k++) { const v = -15 + k * 3; d.box(14.4, 0, v + 1.5, 2.2, 4.4, 3.02, k % 2 ? G : G2); for (const q of [0.4, 1.9]) d.box(13.5, 4.4, v + q + 0.3, 0.4, 0.7, 0.9, G); d.box(15.3, 4.4, v + 1.5, 0.4, 0.5, 3, G2); }
    for (const v of [-10.5, 6]) { d.box(14.4, 0, v, 3.8, 6.6, 3.8, G); d.box(14.4, 6.6, v, 4.3, 0.3, 4.3, G2); for (const [a, b] of [[-1.7, -1.7], [1.7, -1.7], [-1.7, 1.7], [1.7, 1.7], [0, -1.7], [0, 1.7], [-1.7, 0]]) d.box(14.4 + a, 6.9, v + b, 0.7, 0.7, 0.7, G); d.box(12.48, 3.6, v, 0.06, 1, 0.7, '#1a1410'); d.cyl(14.4, 6.9, v, 0.06, 2.4, C.woodDark, 5); d.box(14.4, 8.5, v + 0.5, 0.04, 0.7, 1, R); }
    d.wall(13.6, -15, 13.6, 15, 1.2);
    // the palace hall: stone terrace, red columns, two sweeping roofs
    d.box(5.4, 0, -6.4, 9.4, 0.9, 11.4, '#d9d2c2'); stairs(d, 0.1, -6.4, 3.6, 3, '#d9d2c2', 0.3, 0.42); for (const s of [-1, 1]) for (let k = 0; k < 6; k++) d.box(0.9, 0.9, -6.4 + s * (2.2 + k * 0.62), 0.14, 0.5, 0.14, W);
    for (let k = 0; k < 6; k++) { d.cyl(2.2, 0.9, -11.1 + k * 1.88, 0.24, 3.6, R, 8); d.cyl(2.2, 0.9, -11.1 + k * 1.88, 0.3, 0.2, '#d9d2c2', 8); }
    d.box(6.2, 0.9, -6.4, 6.4, 3.6, 9.8, R); for (let k = 0; k < 4; k++) d.box(2.98, 1.3, -9.9 + k * 2.3, 0.05, 2.4, 1.3, k === 1 || k === 2 ? '#6a2a1e' : '#e0a83c');
    const roof = (y0, w, dd) => { d.box(5.4, y0, -6.4, w, 0.2, dd, C.woodDark); d.box(5.4, y0 + 0.2, -6.4, w + 1, 0.16, dd + 1, TI); d.prism(5.4, y0 + 0.36, -6.4, 3.6, 1.7, dd - 1.4, TI, PI / 2); d.box(5.4, y0 + 2.0, -6.4, 0.24, 0.2, dd - 1.2, '#e0a83c'); for (const s of [-1, 1]) { d.cone(5.4, y0 + 2.1, -6.4 + s * (dd / 2 - 0.7), 0.2, 0.6, '#e0a83c', 5); for (const q of [-1, 1]) d.box(5.4 + q * (w / 2 + 0.45), y0 + 0.36, -6.4 + s * (dd / 2 + 0.45), 0.5, 0.3, 0.5, TI, PI / 4); } };
    roof(4.5, 9.4, 11.6); d.box(5.4, 6.8, -6.4, 4.8, 1.3, 7.4, R); roof(8.1, 6.6, 9);
    d.solid(6, -6.4, 5.6); d.solid(6, -10.6, 3.4); d.solid(6, -2.2, 3.4);
    const lanterns = [-1, 1].map(s => { d.cyl(1.6, 3.2, -6.4 + s * 2.6, 0.26, 0.5, R, 8); d.cyl(1.6, 3.7, -6.4 + s * 2.6, 0.02, 0.8, C.woodDark, 4); return d.lglow(1.6, 3.45, -6.4 + s * 2.6, '#ffb27a', 1.6); });
    // the clay army in its pit: it sinks and rises again when you look closely
    d.box(6.4, 0, 9.4, 11.4, 0.5, 0.6, '#8a6a4a'); d.box(6.4, 0, 3.2, 11.4, 0.5, 0.6, '#8a6a4a'); d.box(0.9, 0, 6.3, 0.6, 0.5, 6.6, '#8a6a4a'); d.box(11.9, 0, 6.3, 0.6, 0.5, 6.6, '#8a6a4a'); d.wall(0.9, 3.2, 11.9, 3.2, 0.7); d.wall(0.9, 9.4, 11.9, 9.4, 0.7); d.wall(0.9, 3.2, 0.9, 9.4, 0.7);
    const army = d.part(pb => { for (let r = 0; r < 4; r++) for (let k = 0; k < 10; k++) { const x = 1.9 + k * 1.02, z = 4.3 + r * 1.35, c = ['#a08268', '#96785e', '#aa8c72'][(r + k) % 3]; pb.cyl(x, 0, z, 0.2, 1.15, c, 7, 0.72); pb.box(x, 0.86, z, 0.5, 0.26, 0.24, c); pb.ball(x, 1.45, z, 0.15, c); pb.cyl(x, 1.56, z, 0.07, 0.12, c, 5); } for (let k = 0; k < 2; k++) { pb.box(3 + k * 5, 0.5, 9.0, 1.3, 0.5, 0.4, '#96785e'); pb.ball(3.7 + k * 5, 1.1, 9.0, 0.2, '#96785e'); } });
    const armyGlow = d.lglow(6.4, 1.6, 6.3, '#ffe9c2', 9);
    // silk: mulberry trees, a loom and bolts of cloth; paper: a vat and sheets drying in the sun
    d.box(-7.4, 0, 9.6, 0.14, 2.2, 0.14, C.woodDark); d.box(-5.4, 0, 9.6, 0.14, 2.2, 0.14, C.woodDark); d.box(-6.4, 2.2, 9.6, 2.2, 0.12, 0.14, C.woodDark); d.box(-6.4, 0.5, 9.6, 1.8, 1.6, 0.04, '#c8323c'); d.box(-6.4, 0, 10.6, 1.4, 0.4, 0.4, C.wood);
    ['#c8323c', '#e0a83c', '#2a9d8f', '#f1ead8', '#6d3f8a'].forEach((c, i) => d.cyl(-9.6 + (i % 3) * 0.5, 0.16 + Math.floor(i / 3) * 0.3, 9.4, 0.16, 1.1, c, 8, 1, 0, PI / 2));
    const weaver = d.person(-6.4, 10.9, { color: '#2a9d8f', face: PI }); for (const [u, v] of [[-11.6, 12.6], [-8.4, 13.6], [-3.4, 12.8]]) d.tree(u, v, 0.8, '#5f8f3a');
    d.cyl(-7.4, 0, -10.6, 0.9, 0.7, C.wood, 10); d.cyl(-7.4, 0.7, -10.6, 0.8, 0.02, '#d9d6c8', 10); for (let k = 0; k < 4; k++) { d.box(-4.6 + k * 0.9, 0, -11.4, 0.08, 1.9, 0.08, C.woodDark); if (k < 3) d.box(-4.15 + k * 0.9, 0.5, -11.4, 0.78, 1.2, 0.03, '#f7f4ea'); }
    const papermaker = d.person(-8.6, -9.6, { color: '#e6d6a4', face: 0.9 }); d.solid(-7.4, -10.6, 1);
    // the south-pointing spoon on its bronze plate
    d.box(-11.6, 0, -4.4, 1.5, 0.8, 1.5, G); d.box(-11.6, 0.8, -4.4, 1.3, 0.06, 1.3, '#b98a4a'); const spoon = d.part(pb => { pb.ball(0, 0.05, 0.25, 0.2, '#3a342e', 0.5); pb.box(0, 0.05, -0.2, 0.09, 0.05, 0.6, '#3a342e'); }); spoon.position.set(-11.6, 0.87, -4.4); d.solid(-11.6, -4.4, 1);
    for (let k = 0; k < 14; k++) d.cyl(-14.6 + (k % 5) * 0.4, 0, -12.6 + Math.floor(k / 5) * 0.5 + (k % 2) * 0.2, 0.05, 3.4 + (k % 3) * 0.6, '#6f9a4a', 5); for (let k = 0; k < 10; k++) d.cyl(-15 + (k % 4) * 0.4, 0, 5.6 + Math.floor(k / 4) * 0.5, 0.05, 3 + (k % 3) * 0.7, '#6f9a4a', 5);
    d.label(14.4, 9.6, -10.5, 'The long wall', 'chip', { max: 60, min: 10 }); d.label(5.4, 11.2, -6.4, 'Palace hall', 'chip', { max: 55, min: 9 }); d.label(6.4, 2.9, 6.3, 'The clay army', 'chip', { max: 36 }); d.label(-6.4, 3, 9.6, 'Silk loom', 'chip', { max: 22 }); d.label(-6, 2.7, -11, 'Paper drying', 'chip', { max: 22 });
    return {
      artifacts: [[-11.6, -8.2], [-10.6, 6.4], [-2.4, 5.6]], people: [[-2.4, -3.4]], looks: [{ color: '#1f1c1a', hat: '#e0a83c', face: -PI / 2 - 0.3, scale: 1.2 }],
      update(t, dt, since, still) {
        const ss = since('soldier'), k = ss < 7 ? clamp01(ss / 1.2) * clamp01((7 - ss) / 3.5) : 0; army.position.y = -k * 1.5; armyGlow.material.opacity = pulse(ss, 7) * 0.5;
        const sl = since('lodestone'); spoon.rotation.y = sl < 6 ? (1 - clamp01(sl / 6)) ** 2 * 30 : 0; lanterns.forEach((g, i) => g.material.opacity = 0.55 + (still ? 0 : 0.15 * Math.sin(t * 3 + i)));
        weaver.bow = 0.2 + (since('silk') < 5 ? 0.25 * Math.sin(t * 8) : 0.05 * Math.sin(t * 2)); papermaker.bow = 0.3 + 0.1 * Math.sin(t * 2.4);
      }
    };
  },

  // ARABIA: a city cut into rose-red cliffs, a hidden rain channel and cistern, an incense caravan, and scholars at their books --------
  arabia(d) {
    const R1 = '#c9735a', R2 = '#b8624c', R3 = '#dd9274', R4 = '#a8563f';
    // the cliff
    const rr = d.r; for (let k = 0; k < 13; k++) { const v = -15.6 + k * 2.6, h = 10 + rr() * 5; if (Math.abs(v) < 3.6) continue; d.box(13.4 + rr() * 1.4, 0, v, 5 + rr() * 2, h, 2.9, [R1, R2, R4][k % 3], (rr() - 0.5) * 0.2); d.box(11.4 + rr(), 0, v + 0.4, 2.4, h * 0.55, 2.4, [R2, R1][k % 2], (rr() - 0.5) * 0.3); d.rock(13, h, v, 1.6, R4); }
    d.box(14.6, 0, 0, 4.6, 13.6, 8, R2); d.box(14.2, 13.6, 0, 5, 1.6, 9, R4); d.wall(11.4, -15.5, 11.4, 15.5, 1.5);
    // the carved front: six columns, a pediment, and a round shrine between two half-roofs above
    d.box(12.2, 0, 0, 0.6, 11.2, 7.6, R3); d.box(11.6, 0, 0, 1.2, 0.5, 7.8, R1);
    for (let k = 0; k < 6; k++) { const v = -3.2 + k * 1.28; d.cyl(11.5, 0.5, v, 0.26, 4.1, R3, 9, 0.88); d.box(11.5, 4.6, v, 0.6, 0.26, 0.6, R1); }
    d.box(11.5, 4.86, 0, 0.9, 0.5, 7.6, R3); d.prism(11.5, 5.36, 0, 0.9, 1.0, 4.4, R1, 0); d.box(11.88, 0.5, 0, 0.06, 3.3, 1.5, '#2a1612');
    d.cyl(11.5, 6.5, 0, 0.95, 2.6, R3, 12); for (let k = 0; k < 6; k++) d.cyl(11.5 + Math.cos(k * 1.047) * 1.0, 6.5, Math.sin(k * 1.047) * 1.0, 0.11, 2.6, R1, 6); d.cone(11.5, 9.1, 0, 1.25, 1.1, R1, 12); d.cyl(11.5, 10.2, 0, 0.2, 0.3, R3, 8); d.ball(11.5, 10.75, 0, 0.3, R3, 1.2);
    for (const s of [-1, 1]) { d.box(11.5, 6.5, s * 2.75, 0.8, 2.6, 1.5, R3); for (const q of [-0.6, 0.6]) d.cyl(11.3, 6.5, s * 2.75 + q, 0.13, 2.6, R1, 7); d.box(11.5, 9.1, s * 2.75, 0.9, 0.3, 1.7, R1); d.box(11.5, 9.4, s * 2.75 - s * 0.3, 0.9, 0.6, 1.1, R1, 0, s * 0.5); }
    const door = d.lglow(11.2, 2, 0, '#ffb27a', 3);
    // tombs cut high in the rock, each with a dark doorway
    for (const [v, y0, w] of [[-9, 2.2, 2.6], [-12.4, 4.6, 2], [8.4, 3, 2.8], [12, 5.2, 2.2], [5.6, 6.4, 1.6]]) { d.box(10.6, y0, v, 0.5, w * 1.1, w, R3); d.box(10.36, y0, v, 0.06, w * 0.6, w * 0.34, '#2a1612'); for (let q = 0; q < 3; q++) d.box(10.5, y0 + w * 1.1 + q * 0.16, v, 0.5, 0.16, w * (1 - q * 0.25), R1); }
    // the rain channel runs down the cliff foot into a covered cistern
    d.box(10.2, 0.3, -7.6, 0.5, 0.3, 12.6, R2); const chan = d.flat(0.24, 12.4, '#4fb3d9', 10.2, 0.62, -7.6, 0.95); chan.material.opacity = 0.15;
    d.box(6.4, 0, -12.6, 5.6, 0.9, 3.4, R1); const cis = d.flat(4.8, 2.6, '#2f7f9e', 6.4, 0.3, -12.6); for (let k = 0; k < 3; k++) d.arch(4.8 + k * 1.6, 0.9, -12.6, 1.3, R3, 0, 0.5, 1.1); d.wall(3.8, -12.6, 9, -12.6, 1.6);
    const rain = d.lglow(10.2, 5, -7.6, '#bfe6ff', 7);
    // caravan camp: striped tents, resting camels, sacks of incense and a burner
    for (const [u, v, c] of [[-8.4, -9.4, '#047857'], [-4, -11.6, '#a53a2b']]) { d.prism(u, 0, v, 3.6, 2.2, 3.2, '#e8dcc0', 0.4); d.prism(u, 0.02, v, 3.64, 2.22, 1.1, c, 0.4); d.cyl(u, 0, v, 0.05, 2.6, C.woodDark, 4); d.solid(u, v, 1.7); }
    const camels = d.part(pb => { camel(pb, 0, 0, 0.5, '#c9a06a', '#047857'); camel(pb, 2.6, 1.3, 0.2, '#b98a55', '#e8dcc0'); camel(pb, -0.6, 2.6, 0.9, '#d2ad78', '#a53a2b'); }); camels.position.set(-11.6, 0, -4.6);
    for (let k = 0; k < 6; k++) { d.ball(-6 + (k % 3) * 0.6, 0.26, -6.6 + Math.floor(k / 3) * 0.5, 0.32, ['#c9b58a', '#b5a076'][k % 2], 0.8); } d.cyl(-4, 0, -6.2, 0.3, 0.5, '#8a6a3a', 8, 1.3);
    const smoke = [0, 1, 2].map(k => d.lglow(-4, 1 + k * 0.6, -6.2, '#d8d2c8', 0.8 + k * 0.4)); smoke.forEach(sp => sp.material.blending = THREE.NormalBlending);
    // scholars: an eight-sided reading room with shelves of books and a brass sky-map on a stand
    d.cyl(-5.6, 0, 9.6, 3.6, 0.3, '#e4dccb', 8); for (let k = 0; k < 8; k++) { const a = k * PI / 4 + PI / 8; if (k === 3 || k === 4) continue; d.cyl(-5.6 + Math.cos(a) * 3.2, 0.3, 9.6 + Math.sin(a) * 3.2, 0.18, 3, '#e4dccb', 8); }
    d.cyl(-5.6, 3.3, 9.6, 3.7, 0.3, '#e4dccb', 8); d.dome(-5.6, 3.6, 9.6, 3.1, 2.1, '#2a9d8f'); d.cone(-5.6, 5.7, 9.6, 0.12, 0.7, '#e0a83c', 6);
    d.box(-3.4, 0.3, 11.4, 0.5, 2, 2.4, C.wood, PI / 4); for (let r = 0; r < 3; r++) for (let k = 0; k < 5; k++) d.box(-3.62 + k * 0.02, 0.5 + r * 0.62, 11.0 + k * 0.4 - r * 0.02, 0.3, 0.44, 0.14, ['#047857', '#a53a2b', '#2c5aa0', '#e0a83c', '#6d3f8a'][(k + r) % 5], PI / 4);
    d.box(-6.2, 0.3, 9.2, 1.5, 0.6, 0.9, C.wood); d.box(-6.2, 0.92, 9.2, 0.6, 0.03, 0.8, '#f2e9d3'); d.cyl(-7.6, 0.3, 11, 0.05, 1.2, '#b98a4a', 5); d.cyl(-7.6, 1.5, 11, 0.36, 0.04, '#e0a83c', 14, 1, 0, PI / 2);
    const scholars = [d.person(-6.2, 10.2, { color: '#047857', hat: '#f2ede0', face: PI }), d.person(-4.6, 8.2, { color: '#e8dcc0', hat: '#a53a2b', face: -2.2 })], book = d.lglow(-6.2, 1.5, 9.2, '#fff1c2', 2.2);
    for (const [u, v, h] of [[-14, 6.4, 6], [-13, 13.4, 6.6], [0.6, 13.6, 5.6]]) d.palm(u, v, h, Math.round(u * 9 + v));
    d.label(11.4, 12.4, 0, 'Carved from the cliff', 'chip', { max: 70, min: 12 }); d.label(6.4, 3.1, -12.6, 'Rain cistern', 'chip', { max: 30 }); d.label(-5.6, 6.9, 9.6, 'Scholars', 'chip', { max: 40, min: 7 }); d.label(-10.6, 3.2, -3.4, 'Incense caravan', 'chip', { max: 30 });
    return {
      artifacts: [[-1.4, -7.4], [3.4, -8.2], [-9.6, 6.2]], people: [[-3.4, 0.4]], looks: [{ color: '#e8dcc0', hat: '#047857', face: -PI / 2 }],
      update(t, dt, since, still) {
        const sc = since('channel'), on = sc < 14; chan.material.opacity = on ? 0.15 + clamp01(sc / 2) * 0.8 * clamp01((14 - sc) / 3) : 0.15; rain.material.opacity = pulse(sc, 4) * 0.5; cis.position.y = 0.3 + (on ? clamp01((sc - 2) / 6) * 0.5 : 0);
        const si = since('incense'); smoke.forEach((sp, k) => { const u = (t * 0.25 + k * 0.33) % 1; sp.position.y = 0.7 + u * 2.6; sp.material.opacity = (still ? 0.25 : (1 - u) * 0.4) * (si < 12 ? 1.6 : 0.6); });
        book.material.opacity = pulse(since('algebra'), 5) * 0.9; scholars.forEach((p, i) => p.bow = 0.22 + 0.06 * Math.sin(t * 2 + i)); door.material.opacity = 0.3;
      }
    };
  },

  // AXUM: giant carved stelae, a king's palace, the mint, and goods from a Red Sea port ----------------------------------------------
  axum(d) {
    const G = '#9a938a', G2 = '#847d74', P = '#b79f84', D = '#3a352e';
    const stela = (u, v, h, w) => {
      d.box(u, 0, v, 2.6 * w, 0.4, 3.2 * w, G2); d.box(u, 0.4, v, 2 * w, 0.3, 2.4 * w, G); d.box(u, 0.7, v, 0.8 * w, h, 1.5 * w, G); d.cyl(u, 0.7 + h, v, 0.75 * w, 0.8 * w, G, 14, 1, 0, 0, PI / 2);
      d.box(u - 0.41 * w, 0.7, v, 0.04, 1.5 * w, 0.6 * w, D); d.box(u - 0.42 * w, 0.7 + 1.5 * w, v, 0.05, 0.14, 0.9 * w, G2); // false door
      const n = Math.floor((h - 2.4 * w) / (1.25 * w)); for (let k = 0; k < n; k++) { const y0 = 0.7 + 2.3 * w + k * 1.25 * w; d.box(u - 0.41 * w, y0, v, 0.04, 0.12, 1.5 * w, G2); for (const s of [-1, 0, 1]) d.box(u - 0.41 * w, y0 + 0.3 * w, v + s * 0.44 * w, 0.04, 0.6 * w, 0.26 * w, D); for (const s of [-1, 1]) for (const q of [0.14, 1.0]) d.box(u - 0.42 * w, y0 + q * w, v + s * 0.72 * w, 0.06, 0.12 * w, 0.12 * w, P); }
      d.solid(u, v, 1.7 * w);
    };
    stela(9.4, -1.6, 15, 1); stela(12.2, -7.2, 10.5, 0.82); stela(12.6, 4.2, 8, 0.7);
    // one great stela lies broken where it fell
    for (const [u, v, l, ry] of [[4.4, 9.6, 4.6, 0.25], [9.2, 10.9, 3.8, 0.32], [13, 12.4, 2.6, 0.2]]) d.box(u, 0, v, l, 0.8, 1.4, G2, ry); d.solid(4.4, 9.6, 2); d.solid(9.2, 10.9, 1.8); d.solid(13, 12.4, 1.4);
    // a new stela goes up when you raise the model
    d.box(3.4, 0, -10.4, 2.4, 0.4, 2.8, G2); const rising = d.part(pb => { pb.box(0, 0, 0, 0.7, 7.4, 1.3, G); pb.cyl(0, 7.4, 0, 0.65, 0.7, G, 12, 1, 0, 0, PI / 2); for (let k = 0; k < 4; k++) pb.box(-0.36, 1.4 + k * 1.4, 0, 0.04, 0.6, 0.9, D); }); rising.position.set(3.4, 0.4, -10.4);
    const crew = [0, 1, 2, 3].map(k => d.person(-2.2 - k * 0.9, -10.9 + (k % 2) * 0.9, { color: ['#f2ede0', '#d9c79a', '#f2ede0', '#b79f84'][k], face: PI / 2 })); const rope = d.part(pb => pb.cyl(0, 0, 0, 0.03, 6.4, '#d8c27a', 4, 1, 0, 0, PI / 2)); rope.position.set(-0.6, 1.4, -10.4); d.solid(3.4, -10.4, 1.6);
    // the palace: a square stone and timber house with corner towers on a stepped base
    d.box(-5.4, 0, 9.6, 8.4, 0.5, 8.4, G2); d.box(-5.4, 0.5, 9.6, 7.6, 0.4, 7.6, G); d.box(-5.4, 0.9, 9.6, 5.2, 4.4, 5.2, P);
    for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { d.box(-5.4 + a * 2.9, 0.9, 9.6 + b * 2.9, 1.9, 5.3, 1.9, P); d.box(-5.4 + a * 2.9, 6.2, 9.6 + b * 2.9, 2.1, 0.2, 2.1, G2); }
    for (let r = 0; r < 4; r++) { d.box(-5.4, 1.5 + r * 1.1, 9.6, 5.3, 0.16, 5.3, '#5a4030'); for (let k = 0; k < 6; k++) d.cyl(-8.06, 1.58 + r * 1.1, 7.6 + k * 0.8, 0.07, 0.16, '#3a2a1e', 6, 1, 0, 0, PI / 2); } // timber bands with round "monkey head" beam ends
    d.box(-8.04, 0.9, 9.6, 0.06, 2.2, 1.1, '#2a1d14'); stairs(d, -9.9, 9.6, 2.2, 3, G, 0.3, 0.4); d.solid(-5.4, 9.6, 4.9);
    // the mint: a striking block, a pan of blanks and a tray of finished coins
    d.box(-6.4, 0, -6.4, 1.1, 0.7, 1.1, C.wood); d.cyl(-6.4, 0.7, -6.4, 0.2, 0.25, '#4a463e', 8); d.box(-4.6, 0, -6.6, 1.6, 0.6, 0.8, C.wood); for (let k = 0; k < 10; k++) d.cyl(-5.2 + (k % 5) * 0.3, 0.6, -6.8 + Math.floor(k / 5) * 0.34, 0.1, 0.03, k % 3 ? '#e0a83c' : '#d9d6c8', 10);
    for (const [u, v] of [[-7.6, -7.6], [-3.6, -7.6], [-7.6, -5.2], [-3.6, -5.2]]) d.cyl(u, 0, v, 0.07, 2.5, C.woodDark, 5); d.box(-5.6, 2.5, -6.4, 4.6, 0.08, 3, '#0369a1');
    const minter = d.person(-6.4, -7.5, { color: '#d9c79a', face: 0 }), coin = d.lglow(-6.4, 1.2, -6.4, '#ffe08a', 1.8);
    // goods from the port of Adulis: jars, bales, tusks of ivory and bolts of cloth
    for (let k = 0; k < 5; k++) d.pot(-12.6 + (k % 3) * 0.7, 0, -3.6 + Math.floor(k / 3) * 0.7, 1.5, k % 2 ? '#b56f45' : '#9a5a3a'); for (let k = 0; k < 4; k++) d.box(-12.4 + (k % 2) * 1.1, Math.floor(k / 2) * 0.6, -11.6, 1, 0.6, 0.8, ['#c9b58a', '#b5a076'][k % 2]);
    for (let k = 0; k < 3; k++) d.cyl(-10.4 + k * 0.3, 0.1, -12.4, 0.1, 1.5, '#f4f0e2', 6, 0.2, 0.4, 0, 1.2); ['#c8323c', '#2c5aa0', '#e0a83c'].forEach((c, i) => d.cyl(-9.2, 0.14 + i * 0.26, -11.2, 0.13, 1, c, 8, 1, 0, PI / 2));
    d.sign("GE'EZ", -11.6, 2.1, 5.6, 2.6, 0.9, { bg: '#0369a1', fg: '#fff4d6', size: 100, w: 512, h: 180 }); d.box(-11.6, 0, 5.6, 0.3, 2.6, 2.9, G2); d.solid(-11.6, 5.6, 1.4);
    const geez = d.lglow(-12, 2.5, 5.6, '#bfe0ff', 3);
    for (const [u, v] of [[14.6, -13.4], [-14.6, 13.2], [15, 8.6], [-14.4, -7.6]]) d.tree(u, v, 1, '#5f7f3a');
    d.label(9.4, 17.6, -1.6, 'The great stela', 'chip', { max: 80, min: 12 }); d.label(6, 2, 10.2, 'A fallen stela', 'chip', { max: 26 }); d.label(-5.4, 7.4, 9.6, 'Palace', 'chip', { max: 40, min: 7 }); d.label(-5.6, 3.4, -6.4, 'The mint', 'chip', { max: 26 }); d.label(-11.6, 2.6, -11.6, 'Goods from the port', 'chip', { max: 22 });
    return {
      artifacts: [[-9.4, -4.4], [-1.4, -6.6], [-9.4, 3.4]], people: [[-3.2, 0.5]], looks: [{ color: '#0369a1', hat: '#f2ede0', face: -PI / 2 }],
      update(t, dt, since, still) {
        const ss = since('stela'), a = ss === Infinity ? 0 : clamp01(ss / 7); rising.rotation.z = (1 - (still && ss !== Infinity ? 1 : a * a * (3 - 2 * a))) * (PI / 2 - 0.12); crew.forEach((p, i) => p.bow = ss < 7 ? 0.5 + 0.3 * Math.sin(t * 5 + i) : 0); rope.visible = ss < 7;
        const sc = since('coin'); coin.material.opacity = pulse(sc, 4) * 0.9; minter.bow = sc < 3 ? Math.abs(Math.sin(sc * 6)) * 0.8 : 0.1; geez.material.opacity = pulse(since('geez'), 5) * 0.7;
      }
    };
  },

  // IFE AND BENIN: the Oba's palace with brass plaques, the casting yard, a shrine of brass heads and the great earth walls -------------
  benin(d) {
    const E = '#9a5a3a', E2 = '#84492e', E3 = '#b06c46', TH = '#6f5236', BRS = '#c9952e';
    // the earth wall curves round the whole back of the district, with a ditch outside it
    for (let k = 0; k < 26; k++) { const a = -1.9 + k * 3.8 / 25, u = Math.cos(a) * 15.2, v = Math.sin(a) * 15.2; d.box(u, 0, v, 1.9, 3 + (k % 3) * 0.2, 2.5, k % 2 ? E : E2, -a + PI / 2); d.box(Math.cos(a) * 16.9, 0.01, Math.sin(a) * 16.9, 1.2, 0.03, 2.7, '#3a2a1e', -a + PI / 2); d.solid(u, v, 1.3); }
    const fresh = d.part(pb => { for (let k = 0; k < 3; k++) pb.box(0, 0, -2.2 + k * 2.2, 1.7, 2.8, 2.2, E3); }); fresh.position.set(-5.2, 0, -14.3); fresh.rotation.y = -1.22;
    const diggers = [d.person(-7.2, -11.6, { color: '#e6d6a4', face: 0.3 }), d.person(-4.6, -11.2, { color: '#d9c79a', face: 0.2 }), d.person(-2.4, -12, { color: '#e6d6a4', face: 0 })];
    // the palace: a long hall with a steep roof, a tall turret with a brass bird, and pillars covered in brass plaques
    d.box(8.4, 0, 0, 7.4, 0.4, 16.4, E2); d.box(9.4, 0.4, 0, 4.8, 3.3, 14.4, E3); for (let k = 0; k < 6; k++) d.box(6.98, 0.6, -6.2 + k * 2.48, 0.04, 0.08, 14.2 / 6, E, 0); // fluted walls
    for (let r = 0; r < 7; r++) d.box(6.97, 0.6 + r * 0.42, 0, 0.04, 0.06, 14.2, E);
    d.prism(9, 3.7, 0, 15.4, 3.0, 7.8, TH, PI / 2); d.box(9, 6.6, 0, 0.3, 0.2, 15, '#4a3424');
    const plaques = []; for (let k = 0; k < 8; k++) { const v = -7 + k * 2; d.box(5.6, 0.4, v, 0.5, 3.3, 0.5, C.woodDark); for (let r = 0; r < 3; r++) { d.box(5.32, 0.9 + r * 0.95, v, 0.05, 0.7, 0.42, BRS); d.ball(5.28, 1.25 + r * 0.95, v, 0.1, '#e0b050', 1.2); } d.solid(5.6, v, 0.4); if (k % 2) plaques.push(d.lglow(5.1, 2, v, '#ffd27a', 2.2)); }
    d.box(9, 0.4, 0, 2.6, 9.6, 2.6, E3); d.cone(9, 10, 0, 2.4, 2.8, TH, 4, PI / 4); d.cyl(9, 12.8, 0, 0.05, 0.6, BRS, 5); d.box(9, 13.4, 0, 0.9, 0.24, 0.22, BRS); d.box(8.5, 13.56, 0, 0.3, 0.18, 0.14, BRS); for (const s of [-1, 1]) d.box(9.1, 13.5, s * 0.36, 0.5, 0.05, 0.6, BRS, 0, s * 0.4);
    d.box(7.68, 0.4, 0, 0.06, 2.4, 1.2, '#2a1d14'); d.cyl(7.6, 4.4, 0, 0.07, 5.4, BRS, 6, 1, 0.3); // a brass snake runs down the turret
    d.solid(9.4, 0, 3.4); d.solid(9.4, -4.6, 3.2); d.solid(9.4, 4.6, 3.2);
    // the Oba's seat under a canopy
    d.box(2.4, 0, 0, 2.2, 0.3, 2.8, E2); d.box(2.9, 0.3, 0, 0.9, 0.7, 1.2, BRS); d.box(3.3, 1.0, 0, 0.14, 1.2, 1.2, '#a53a2b'); for (const [a, b] of [[1.6, -1.2], [3.2, -1.2], [1.6, 1.2], [3.2, 1.2]]) d.cyl(a, 0.3, b, 0.06, 2.9, C.woodDark, 5); d.box(2.4, 3.2, 0, 2.2, 0.08, 2.9, '#a53a2b');
    const oba = d.person(2.5, 0, { color: '#a53a2b', hat: BRS, face: -PI / 2, scale: 1.15 }), court = [-1, 1].map(s => d.person(1.2, s * 2.4, { color: '#f2ede0', hat: '#a53a2b', face: -PI / 2 + s * 0.4 }));
    // the casting yard: a furnace, bellows, clay moulds and finished work
    d.cyl(-5.4, 0, -6.6, 1, 1.3, '#7a4a34', 10, 0.75); d.cyl(-5.4, 1.3, -6.6, 0.55, 0.06, '#2a1a12', 10); for (const s of [-1, 1]) d.pot(-6.7, 0, -6.6 + s * 0.8, 1.2, '#6a4424'); d.solid(-5.4, -6.6, 1.3);
    for (let k = 0; k < 4; k++) d.ball(-3.2 + (k % 2) * 0.7, 0.28, -7.6 + Math.floor(k / 2) * 0.7, 0.34, '#b08a6a', 1.1); d.box(-2.6, 0, -4.6, 2.2, 0.6, 0.8, C.wood); for (let k = 0; k < 3; k++) { d.cyl(-3.3 + k * 0.7, 0.6, -4.6, 0.13, 0.16, BRS, 8, 0.8); d.ball(-3.3 + k * 0.7, 0.92, -4.6, 0.16, BRS, 1.2); }
    const furnace = d.lglow(-5.4, 1.5, -6.6, '#ff8a3a', 2.6), pour = d.part(pb => pb.cyl(0, 0, 0, 0.05, 0.9, '#ffb04a', 5), new THREE.MeshBasicMaterial({ color: '#ffb04a' })); pour.position.set(-3.6, 0.6, -7.2); pour.visible = false; const caster = d.person(-4.2, -8.3, { color: '#e6d6a4', face: 0.5 }), pourGlow = d.lglow(-3.4, 0.6, -7.3, '#ffcf7a', 1.6);
    // the shrine of brass heads from Ife
    d.box(-6.4, 0, 8.6, 3.6, 0.9, 1.6, E3); for (let k = 0; k < 3; k++) { d.cyl(-7.4 + k, 0.9, 8.6, 0.16, 0.2, BRS, 9, 0.8); d.ball(-7.4 + k, 1.36, 8.6, 0.21, BRS, 1.25); d.cyl(-7.4 + k, 1.6, 8.6, 0.16, 0.16, BRS, 9, 0.7); }
    for (const [a, b] of [[-8.3, 7.6], [-4.5, 7.6], [-8.3, 9.6], [-4.5, 9.6]]) d.cyl(a, 0, b, 0.1, 2.8, C.woodDark, 5); d.prism(-6.4, 2.8, 8.6, 4.6, 1.4, 3, TH, 0); d.solid(-6.4, 8.6, 1.8);
    const heads = d.lglow(-6.4, 1.5, 8.2, '#ffe08a', 3.2);
    // rainforest all around: tall dark trees, oil palms
    for (const [u, v, s] of [[-14, -6.4, 1.7], [-12.6, 12.6, 1.9], [-15, 6.6, 1.5], [1.6, 13.4, 1.6], [-10.4, -13, 1.6], [3.4, -12.4, 1.4], [-1.6, 10.4, 1.2], [12.6, 11, 1.5], [12.4, -11.4, 1.6]]) d.tree(u, v, s, ['#2f6a34', '#3f7a3a', '#2a5a30'][Math.round(Math.abs(u + v)) % 3]);
    for (const [u, v, h] of [[-13.4, 2.4, 7.4], [-9.6, 12.4, 6.6], [0.4, -13.6, 7]]) d.palm(u, v, h, Math.round(u * 11 + v));
    d.label(9, 14.6, 0, "The Oba's palace", 'chip', { max: 70, min: 12 }); d.label(-5.4, 2.9, -6.6, 'Casting yard', 'chip', { max: 26 }); d.label(-6.4, 4.6, 8.6, 'Brass heads of Ife', 'chip', { max: 30 }); d.label(-5.2, 4.2, -14.3, 'Earth walls', 'chip', { max: 40 }); d.label(5.4, 4.3, -4, 'Brass plaques', 'chip', { max: 22 });
    return {
      artifacts: [[-9.6, 5.4], [-8.4, -3.6], [-10.6, -9.6]], people: [[-3.4, 2.6]], looks: [{ color: '#e6d6a4', hat: null, face: -1.2 }],
      update(t, dt, since, still) {
        const sw = since('wax'); furnace.material.opacity = 0.5 + (still ? 0 : 0.15 * Math.sin(t * 8)) + pulse(sw, 6) * 0.4; pour.visible = sw > 1.5 && sw < 5; pourGlow.material.opacity = sw > 1.5 && sw < 8 ? clamp01((8 - sw) / 3) : 0; caster.bow = sw < 5 ? 0.6 : 0.15;
        plaques.forEach((g, i) => g.material.opacity = pulse(since('wax') - 5 - i * 0.3, 4) * 0.7); heads.material.opacity = pulse(since('head'), 5) * 0.8; oba.sway = 0.5; court.forEach(p => p.bow = pulse(since('head'), 4) * 0.5);
        const se = since('wall'), k = se === Infinity ? 0.45 : clamp01(0.45 + se / 6 * 0.55); fresh.scale.y = k; diggers.forEach((p, i) => p.bow = se < 6 ? 0.4 + 0.35 * Math.sin(t * 6 + i * 2) : 0.1);
      }
    };
  }
};

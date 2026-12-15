// The twelve civilization districts: shared frame, artifacts on pedestals, people to talk with.
// Each district is drawn in its own local frame: u runs from the road into the district, v runs across it.
import { THREE, Batch, C, MAT, palm, tree, cypress, rock, house, pot, column, sign } from './kit.js';
import { DISTRICTS, heightAt as H, colliders, rng } from './terrain.js';
import { CIVS } from './civdata.js';
import { glowSprite, hitBox } from './stops1.js';
import { LAND1 } from './civs1.js';
import { LAND2 } from './civs2.js';

const V = (x, y, z) => new THREE.Vector3(x, y, z);
const LAND = { ...LAND1, ...LAND2 };
const DOME = new THREE.SphereGeometry(0.5, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2).scale(1, 1.5, 1);
const ROBES = ['#f2e9d3', '#e6d6a4', '#c9654a', '#8a6a4a', '#d9c79a', '#b9583a', '#6d3f8a', '#e8dcc0', '#c69a68', '#4a6a8a'];
const PAVE = { greece: '#e4dccb', egypt: '#e0c68c', indus: '#c9905f', persia: '#d9cdb4', kush: '#d6b07a', mali: '#d0a46a', rome: '#bfb9ac', sumer: '#d6b98a', china: '#bcb6a8', arabia: '#dfa88c', axum: '#cdc4b2', benin: '#bd7a52' };

// A drawing helper that turns local (u, v) into world (x, z) and keeps the district facing its road.
export function frame(ctx, pad, seed) {
  const rot = pad.x > 0 ? 0 : Math.PI, s = pad.x > 0 ? 1 : -1, b = new Batch(seed), g = new THREE.Group(); ctx.scene.add(g);
  const X = u => pad.x + s * u, Z = v => pad.z + s * v, y = pad.h;
  const loc = new THREE.Group(); loc.position.set(pad.x, pad.h, pad.z); loc.rotation.y = rot; g.add(loc);
  const d = {
    b, g, y, pad, rot, X, Z, loc, r: rng(seed * 7 + 3),
    // a separate small mesh in local coordinates that can move: part(b => { ...draw around 0,0,0... })
    part: (fn, mat = MAT.solid) => { const pb = new Batch(seed + loc.children.length * 3 + 1); fn(pb); const m = pb.mesh(mat, true); loc.add(m); return m; },
    flat: (w, dd, color, u, yy, v, opacity = 1) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, dd).rotateX(-Math.PI / 2), new THREE.MeshLambertMaterial({ color, transparent: opacity < 1, opacity })); m.position.set(u, yy, v); loc.add(m); return m; },
    lglow: (u, yy, v, color, size) => { const sp = glowSprite(color, size); sp.position.set(u, yy, v); sp.material.opacity = 0; loc.add(sp); return sp; },
    box: (u, yy, v, w, h, dd, c, ry = 0, rx = 0, rz = 0) => b.box(X(u), y + yy, Z(v), w, h, dd, c, ry + rot, rx, rz),
    cyl: (u, yy, v, r, h, c, seg = 10, top = 1, ry = 0, rx = 0, rz = 0) => b.cyl(X(u), y + yy, Z(v), r, h, c, seg, top, ry + rot, rx, rz),
    cone: (u, yy, v, r, h, c, seg = 8, ry = 0) => b.cone(X(u), y + yy, Z(v), r, h, c, seg, ry + rot),
    ball: (u, yy, v, r, c, sy = 1, det = 1) => b.ball(X(u), y + yy, Z(v), r, c, sy, det),
    dome: (u, yy, v, r, h, c) => b.dome(X(u), y + yy, Z(v), r, h, c),
    prism: (u, yy, v, w, h, dd, c, ry = 0) => b.prism(X(u), y + yy, Z(v), w, h, dd, c, ry + rot),
    arch: (u, yy, v, r, c, ry = 0, depth = 1, thick = 1) => b.arch(X(u), y + yy, Z(v), r, c, ry + rot, depth, thick),
    col: (u, yy, v, h, r, c) => column(b, X(u), y + yy, Z(v), h, r, c),
    palm: (u, v, h = 6, seed2 = 1) => palm(b, X(u), H(X(u), Z(v)) - 0.1, Z(v), h, 0.14, seed2),
    tree: (u, v, sc = 1, c) => tree(b, X(u), H(X(u), Z(v)) - 0.1, Z(v), sc, c),
    cyp: (u, v, sc = 1) => cypress(b, X(u), H(X(u), Z(v)) - 0.1, Z(v), sc),
    rock: (u, yy, v, sc, c) => rock(b, X(u), y + yy, Z(v), sc, c),
    pot: (u, yy, v, sc, c) => pot(b, X(u), y + yy, Z(v), sc, c),
    house: (u, v, w, h, dd, face = -Math.PI / 2, c = C.mud, o = {}) => { house(b, X(u), y - 0.05, Z(v), w, h, dd, face + rot, c, o); colliders.push({ x: X(u), z: Z(v), r: Math.max(w, dd) * 0.5 }); },
    solid: (u, v, r) => colliders.push({ x: X(u), z: Z(v), r }),
    // a line of solid circles, for long walls
    wall: (u0, v0, u1, v1, r = 1) => { const n = Math.ceil(Math.hypot(u1 - u0, v1 - v0) / (r * 1.4)); for (let i = 0; i <= n; i++) colliders.push({ x: X(u0 + (u1 - u0) * i / n), z: Z(v0 + (v1 - v0) * i / n), r }); },
    person: (u, v, o = {}) => ctx.people.add(Object.assign({ x: X(u), z: Z(v), ry: (o.face ?? -Math.PI / 2) + rot }, o, o.path ? { path: o.path.map(([a, c]) => [X(a), Z(c)]) } : {})),
    label: (u, yy, v, text, cls = 'chip', o = {}) => ctx.labels.add(V(X(u), y + yy, Z(v)), text, cls, Object.assign({ max: 38 }, o, o.max ? { max: Math.min(o.max, 42) } : {})),
    glow: (u, yy, v, color, size) => { const sp = glowSprite(color, size); sp.position.set(X(u), y + yy, Z(v)); g.add(sp); return sp; },
    sign: (text, u, yy, v, w, h, o = {}, face = -Math.PI / 2) => { const m = sign(text, w, h, o); m.position.set(X(u), y + yy, Z(v)); m.rotation.y = face + rot; g.add(m); return m; },
    mesh: (geo, mat, u, yy, v) => { const m = new THREE.Mesh(geo, mat); m.position.set(X(u), y + yy, Z(v)); g.add(m); return m; }
  };
  return d;
}

// Small models for the artifacts. Each is its own little mesh so it can turn, lift and glow when used.
function model(kind, color) {
  const b = new Batch(5), c = color;
  const K = {
    tablet: () => { b.box(0, 0, 0, 0.5, 0.09, 0.66, c, 0, -0.5); b.cyl(0.36, 0.02, 0.1, 0.02, 0.5, '#d8c27a', 5, 1, 0, 1.2); },
    tokens: () => { for (let i = 0; i < 7; i++) b.ball(Math.cos(i * 0.9) * 0.2 * (i % 3 ? 1 : 0.4), 0.07, Math.sin(i * 0.9) * 0.2 * (i % 3 ? 1 : 0.4), 0.075, c, 0.7); b.cyl(0, 0, 0, 0.36, 0.035, '#7d5a3a', 12); },
    wheel: () => { b.cyl(0, 0.38, 0, 0.38, 0.1, c, 14, 1, 0, Math.PI / 2); b.cyl(0, 0.38, 0, 0.07, 0.16, '#5a3a20', 8, 1, 0, Math.PI / 2); b.box(0, 0.36, 0, 0.7, 0.05, 0.11, '#6f4a2a'); },
    scroll: () => { b.box(0, 0.02, 0, 0.5, 0.02, 0.6, c, 0, -0.35); b.cyl(0, 0.18, -0.27, 0.05, 0.56, '#8a5a34', 7, 1, 0, 0, Math.PI / 2); b.cyl(0, -0.02, 0.29, 0.05, 0.56, '#8a5a34', 7, 1, 0, 0, Math.PI / 2); },
    slab: () => { b.box(0, 0, 0, 0.62, 0.1, 0.62, c); b.cyl(0, 0.1, 0, 0.22, 0.03, '#8a7a5a', 12); },
    crown: () => { b.cyl(0, 0, 0, 0.2, 0.3, '#f2ede0', 10, 0.75); b.cyl(0, 0.24, 0, 0.16, 0.22, '#b23a2b', 10, 1.25); b.ball(0, 0.5, 0.05, 0.06, c); },
    seal: () => { b.box(0, 0.06, 0, 0.34, 0.12, 0.34, c); b.box(0, 0.18, 0, 0.12, 0.08, 0.2, c); b.box(0, 0, 0, 0.5, 0.04, 0.5, '#b56f45'); },
    weights: () => { [0.2, 0.15, 0.11, 0.08].forEach((s, i) => b.box(-0.24 + i * 0.17, 0, 0, s, s, s, i % 2 ? c : '#8d7f66')); },
    brick: () => { b.box(0, 0, 0, 0.56, 0.14, 0.28, c); b.box(0.04, 0.14, 0.02, 0.56, 0.14, 0.28, '#a8623c', 0.3); },
    spoon: () => { b.box(0, 0, 0, 0.62, 0.04, 0.62, '#b98a4a'); b.ball(0, 0.08, 0.1, 0.1, c, 0.55); b.box(0, 0.07, -0.1, 0.05, 0.035, 0.3, c); },
    cloth: () => { b.cyl(0, 0.1, 0, 0.11, 0.6, c, 10, 1, 0, 0, Math.PI / 2); b.box(0, 0.02, 0.2, 0.56, 0.02, 0.36, c, 0, 0.12); b.cyl(0, 0.1, 0, 0.115, 0.08, '#e0a83c', 10, 1, 0, 0, Math.PI / 2); },
    figure: () => { b.cyl(0, 0, 0, 0.13, 0.42, c, 8, 0.7); b.ball(0, 0.5, 0, 0.09, c); b.box(0, 0.22, 0, 0.3, 0.1, 0.1, c); },
    mask: () => { b.cyl(0, 0.3, 0, 0.24, 0.07, c, 12, 1, 0, Math.PI / 2); b.box(-0.09, 0.36, 0.04, 0.07, 0.05, 0.03, '#2a2622'); b.box(0.09, 0.36, 0.04, 0.07, 0.05, 0.03, '#2a2622'); b.box(0, 0.2, 0.04, 0.16, 0.07, 0.03, '#2a2622'); b.cyl(0, 0, 0, 0.03, 0.26, '#6f4a2a', 5); },
    disc: () => { b.cyl(0, 0.3, 0, 0.26, 0.05, c, 16, 1, 0, Math.PI / 2); b.cyl(0, 0.3, 0, 0.12, 0.062, '#3a3530', 12, 1, 0, Math.PI / 2); b.cyl(0, 0, 0, 0.03, 0.08, '#6f4a2a', 5); },
    arch: () => { b.box(-0.24, 0, 0, 0.12, 0.34, 0.22, c); b.box(0.24, 0, 0, 0.12, 0.34, 0.22, c); b.arch(0, 0.34, 0, 0.3, c, 0, 0.22, 0.4); },
    basin: () => { b.box(0, 0, 0, 0.7, 0.12, 0.3, c); b.box(0, 0.12, 0.13, 0.7, 0.08, 0.04, c); b.box(0, 0.12, -0.13, 0.7, 0.08, 0.04, c); },
    bowl: () => { b.cyl(0, 0, 0, 0.1, 0.1, c, 10, 1.6); b.cyl(0, 0.1, 0, 0.26, 0.16, c, 10, 0.62); b.cyl(0, 0.22, 0, 0.2, 0.03, '#3a2a1c', 10); },
    book: () => { b.box(0, 0, 0, 0.44, 0.1, 0.58, c, 0.2); b.box(0, 0.1, 0, 0.4, 0.02, 0.54, '#f2e9d3', 0.2); b.box(-0.02, 0.12, 0, 0.44, 0.02, 0.58, c, 0.2); },
    bow: () => { b.arch(0, 0.36, 0, 0.36, c, Math.PI / 2, 0.05, 0.14); b.box(0, 0.02, 0, 0.012, 0.7, 0.012, '#e8dcc0'); b.cyl(0.12, 0.05, 0, 0.012, 0.62, '#d8c27a', 4); },
    ingot: () => { b.box(0, 0, 0, 0.36, 0.12, 0.2, c, 0.2); b.box(0.1, 0.12, 0.02, 0.3, 0.1, 0.18, c, -0.3); b.box(-0.22, 0, 0.2, 0.3, 0.07, 0.2, '#f2f0ea', 0.5); },
    stela: () => { b.box(0, 0, 0, 0.3, 0.06, 0.24, '#7d776b'); b.box(0, 0.06, 0, 0.16, 0.74, 0.11, c); b.cyl(0, 0.8, 0, 0.08, 0.11, c, 10, 1, 0, Math.PI / 2); for (let i = 0; i < 4; i++) b.box(0, 0.14 + i * 0.16, 0.056, 0.07, 0.07, 0.01, '#4a463e'); },
    bell: () => { b.cyl(0, 0.18, 0, 0.2, 0.26, c, 10, 0.5); b.ball(0, 0.16, 0, 0.05, '#6f4a2a'); b.cyl(0, 0.44, 0, 0.03, 0.1, '#6f4a2a', 5); b.box(0, 0, 0, 0.4, 0.03, 0.4, '#6f4a2a'); },
    head: () => { b.cyl(0, 0, 0, 0.13, 0.16, c, 9, 0.8); b.ball(0, 0.34, 0, 0.17, c, 1.2); b.cyl(0, 0.5, 0, 0.13, 0.12, c, 9, 0.7); }
  };
  (K[kind] || K.slab)();
  return b.mesh(MAT.solid, true);
}

function marksTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); g.strokeStyle = 'rgba(40,24,10,.9)'; g.lineWidth = 3; g.lineCap = 'round';
  for (let r = 0; r < 5; r++) for (let k = 0; k < 7; k++) { const x = 14 + k * 15, y = 18 + r * 23, a = (r * 7 + k * 3) % 4; g.beginPath(); g.moveTo(x, y); g.lineTo(x + [8, 0, 7, -5][a], y + [0, 10, 9, 9][a]); g.stroke(); if (a === 2) { g.beginPath(); g.moveTo(x + 7, y); g.lineTo(x, y + 9); g.stroke(); } }
  return new THREE.CanvasTexture(c);
}

export function buildCivs(ctx) {
  const out = [], marks = marksTexture();
  CIVS.forEach((civ, n) => {
    const pad = DISTRICTS.find(p => p.id === civ.id), d = frame(ctx, pad, 300 + n * 13);
    civ.pad = pad; civ.x = pad.x; civ.z = pad.z; civ.anchor = [d.X(-13), d.Z(0)]; civ.yaw = pad.x > 0 ? -Math.PI / 2 : Math.PI / 2;
    { const pave = PAVE[civ.id] || '#d8c7a0', dk = new THREE.Color(pave).multiplyScalar(0.9).getStyle(), lt = new THREE.Color(pave).lerp(new THREE.Color('#ffffff'), 0.12).getStyle();
      d.cyl(0, -0.3, 0, 17.3, 0.3, civ.accent, 40); d.cyl(0, -0.3, 0, 16.9, 0.315, dk, 40); d.cyl(0, -0.3, 0, 12.4, 0.325, pave, 36); d.cyl(0, -0.3, 0, 12.0, 0.33, lt, 36); d.cyl(0, -0.3, 0, 6.2, 0.338, dk, 28); d.cyl(0, -0.3, 0, 5.9, 0.345, pave, 28);
      for (let k = 0; k < 16; k++) { const an = k / 16 * 6.283 + 0.2; d.box(Math.cos(an) * 14.6, 0.0, Math.sin(an) * 14.6, 0.16, 0.02, 4.3, lt, -an + Math.PI / 2); } }
    const spots = LAND[civ.id](d, ctx, civ) || {}; civ.spots = spots;
    // entrance: two banner posts and a name board
    for (const s of [-1, 1]) { d.cyl(-16, 0, s * 3.4, 0.13, 4.4, C.woodDark, 6); d.box(-16, 2.5, s * 3.4 + 0.5 * s, 0.06, 1.7, 0.85, civ.accent); d.ball(-16, 4.4, s * 3.4, 0.2, C.gold); }
    d.sign(civ.short.toUpperCase(), -16, 4.55, 0, 6.4, 1.05, { bg: civ.accent, fg: '#fff4d6', size: 110, w: 1024, h: 168 });
    d.box(-16, 4.45, 0, 0.14, 0.14, 6.9, C.woodDark);
    // artifacts on pedestals
    const ped = spots.artifacts || [[-6, -9], [-8.5, 6.5], [-3, 10.5]];
    civ.artifacts.forEach((a, i) => {
      const [u, v] = ped[i], x = d.X(u), z = d.Z(v);
      d.cyl(u, 0, v, 0.74, 0.1, '#8d8679', 24); d.cyl(u, 0.1, v, 0.62, 0.1, '#a39c8d', 24); d.cyl(u, 0.2, v, 0.4, 0.74, '#f2ede0', 20, 0.9); d.cyl(u, 0.2, v, 0.43, 0.05, '#b98a3a', 20); d.cyl(u, 0.9, v, 0.4, 0.05, '#b98a3a', 20); d.cyl(u, 0.94, v, 0.56, 0.07, '#f2ede0', 24, 0.72); d.cyl(u, 1.01, v, 0.56, 0.06, civ.accent, 24); d.cyl(u, 1.07, v, 0.5, 0.035, '#b98a3a', 24);
      const glass = new THREE.Mesh(DOME, MAT.glass); glass.position.set(x, d.y + 1.1, z); glass.renderOrder = 3; d.g.add(glass);
      const m = model(a.model, a.color); m.position.set(x, d.y + 1.12, z); m.scale.setScalar(1.25); d.g.add(m);
      const gl = glowSprite('#ffe9a8', 1.7); gl.position.set(x, d.y + 1.5, z); gl.material.opacity = 0; d.g.add(gl);
      let extra = null;
      if (a.fx === 'marks') { extra = new THREE.Mesh(new THREE.PlaneGeometry(0.62, 0.62), new THREE.MeshBasicMaterial({ map: marks, transparent: true, opacity: 0, depthWrite: false })); extra.position.set(x, d.y + 1.95, z); d.g.add(extra); }
      if (a.fx === 'water') { extra = new THREE.Mesh(new THREE.BoxGeometry(0.8, 0.05, 0.26), new THREE.MeshBasicMaterial({ color: '#4fb3d9', transparent: true, opacity: 0 })); extra.position.set(x, d.y + 1.32, z); extra.rotation.y = d.rot; d.g.add(extra); }
      if (a.fx === 'smoke') { extra = new THREE.Group(); for (let k = 0; k < 5; k++) { const sp = glowSprite('#cfc8be', 0.5); sp.material.blending = THREE.NormalBlending; sp.material.opacity = 0; sp.userData.k = k; extra.add(sp); } extra.position.set(x, d.y + 1.4, z); d.g.add(extra); }
      hitBox(ctx, d.g, x, d.y, z, 1.5, 2.3, 1.5, { artifact: a, civ }); colliders.push({ x, z, r: 0.8 });
      Object.assign(a, { civ, mesh: m, glow: gl, glass, extra, used: 0, x, z, y: d.y + 1.12, label: ctx.labels.add(V(x, d.y + 2.35, z), a.name, 'chip find', { max: 15, button: true }) });
    });
    // people to talk with
    const stand = spots.people || [[-4, -3.5], [-2.5, 4.5], [1, -6]];
    civ.people.forEach((p, i) => {
      const [u, v] = stand[i], look = spots.looks?.[i] || {};
      p.civ = civ; p.fig = d.person(u, v, Object.assign({ scale: 1.12, sway: 0.9 }, look)); p.x = d.X(u); p.z = d.Z(v);
      hitBox(ctx, d.g, p.x, d.y, p.z, 1.1, 2.2, 1.1, { talk: p }); colliders.push({ x: p.x, z: p.z, r: 0.55 });
      p.label = ctx.labels.add(V(p.x, d.y + 2.35, p.z), 'Talk to ' + p.name.replace(/^(A|The) /, m => m.toLowerCase()), 'chip meet', { max: 22, button: true });
    });
    // life: banners round the rim, fire bowls at the entrance, and small groups of people talking
    const taken = [...civ.artifacts.map(a => [a.x, a.z, 2.6]), ...civ.people.map(p => [p.x, p.z, 2.4])], rr = d.r;
    const free = (x, z, r) => taken.every(t => Math.hypot(t[0] - x, t[1] - z) > t[2] + r) && colliders.every(c => Math.hypot(c.x - x, c.z - z) > c.r + r + 0.4);
    for (let k = 0; k < 10; k++) { const an = (k + 0.5) / 10 * 6.283, u = Math.cos(an) * 16.6, v = Math.sin(an) * 16.6; if (u < -13 && Math.abs(v) < 6) continue; if (!free(d.X(u), d.Z(v), 0.3)) continue; d.cyl(u, 0, v, 0.09, 5.2, C.woodDark, 8); d.ball(u, 5.3, v, 0.16, C.gold, 1, 2); d.box(u + Math.cos(an + 1.57) * 0.42, 3.3, v + Math.sin(an + 1.57) * 0.42, 0.05, 1.8, 0.8, civ.accent, -an); d.box(u + Math.cos(an + 1.57) * 0.42, 3.22, v + Math.sin(an + 1.57) * 0.42, 0.055, 0.12, 0.8, C.gold, -an); }
    civ.fires = []; for (const sgn of [-1, 1]) { const u = -15.2, v = sgn * 6.4; if (!free(d.X(u), d.Z(v), 0.4)) continue; d.cyl(u, 0, v, 0.34, 0.12, '#8d8679', 16); d.cyl(u, 0.12, v, 0.07, 1.0, '#b98a3a', 10); d.cyl(u, 1.12, v, 0.2, 0.24, '#b98a3a', 16, 1.9); d.ball(u, 1.4, v, 0.2, '#ff8a3a', 0.8, 1); const f = d.glow(u, 1.62, v, '#ffb347', 1.5); f.material.opacity = 0.75; civ.fires.push(f); colliders.push({ x: d.X(u), z: d.Z(v), r: 0.5 }); }
    let groups = 0; for (let k = 0; k < 40 && groups < 5; k++) { const an = rr() * 6.283, rad = 7 + rr() * 8, u = Math.cos(an) * rad, v = Math.sin(an) * rad, x = d.X(u), z = d.Z(v); if ((u < -2 && Math.abs(v) < 4.2) || !free(x, z, 1.5)) continue; const n = 2 + (rr() > 0.5 ? 1 : 0), a0 = rr() * 6.283; for (let i = 0; i < n; i++) { const pa = a0 + i / n * 6.283; ctx.people.add({ x: x + Math.sin(pa) * 0.62, z: z + Math.cos(pa) * 0.62, ry: pa + Math.PI, color: rr() > 0.72 ? civ.accent : ROBES[Math.floor(rr() * ROBES.length)], hat: rr() > 0.6 ? ROBES[Math.floor(rr() * ROBES.length)] : null, sway: 1.1, scale: 0.9 + rr() * 0.2 }); } taken.push([x, z, 1.6]); colliders.push({ x, z, r: 0.9 }); groups++; }
    d.g.add(d.b.mesh());
    out.push(civ);
  });
  return {
    civs: out,
    update(t, dt, still) {
      for (const civ of out) { if (civ.spots.update) civ.spots.update(t, dt, id => { const a = civ.artifacts.find(x => x.id === id); return a && a.used > 0 ? t - a.used : Infinity; }, still); }
      if (!still) for (const civ of out) civ.fires.forEach((f, i) => { f.material.opacity = 0.6 + 0.2 * Math.sin(t * 9 + i * 2 + civ.x) + 0.1 * Math.sin(t * 23 + i); f.scale.setScalar(1.4 + 0.15 * Math.sin(t * 13 + i)); });
      for (const civ of out) for (const a of civ.artifacts) {
        const k = a.used > 0 ? Math.max(0, 1 - (t - a.used) / 3.2) : 0; // 1 just after use, falling to 0
        a.mesh.rotation.y = still ? 0.4 : t * 0.35 + (a.fx === 'spin' ? (1 - (1 - k) ** 3) * 18 : 0);
        a.mesh.position.y = a.y + (still ? 0 : Math.sin(t * 1.4 + a.x) * 0.04) + (a.fx === 'rise' ? Math.sin(k * Math.PI) * 0.38 : 0);
        a.glow.material.opacity = k * 0.9;
        if (a.extra && a.fx === 'marks') { a.extra.material.opacity = Math.min(1, k * 2.5); a.extra.quaternion.copy(ctx.camera.quaternion); }
        if (a.extra && a.fx === 'water') { a.extra.material.opacity = Math.min(0.9, k * 3); a.extra.scale.x = 0.2 + Math.min(1, (1 - k) * 4) * 0.8; }
        if (a.extra && a.fx === 'smoke') for (const sp of a.extra.children) { const u = ((1 - k) * 2.2 + sp.userData.k * 0.2) % 1; sp.position.set(Math.sin(sp.userData.k * 2 + u * 3) * 0.18, u * 1.7, 0); sp.material.opacity = k > 0 ? (1 - u) * 0.55 : 0; sp.scale.setScalar(0.35 + u * 0.7); }
      }
    }
  };
}

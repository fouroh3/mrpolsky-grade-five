// Modelled museum pieces for the stands. Each is turned or built to the shape of the real kind of object.
// Real 3D scans (see scans.js) are used where an open-licensed scan exists.
import { THREE, Batch } from './kit.js';
import { kit, body } from './figures.js';

const GOLD = '#e0a83c', BRONZE = '#b98a3a', DARK = '#2a2622', PAPYRUS = '#e6d6a4', CLAY = '#b98a5a', WOOD = '#8a5a34';
const slabGeo = (w, h, d, bevel = 0.02) => { const s = new THREE.Shape(), x = w / 2 - bevel, z = d / 2 - bevel, r = Math.min(0.05, x, z); s.moveTo(-x + r, -z); s.lineTo(x - r, -z); s.quadraticCurveTo(x, -z, x, -z + r); s.lineTo(x, z - r); s.quadraticCurveTo(x, z, x - r, z); s.lineTo(-x + r, z); s.quadraticCurveTo(-x, z, -x, z - r); s.lineTo(-x, -z + r); s.quadraticCurveTo(-x, -z, -x + r, -z); const g = new THREE.ExtrudeGeometry(s, { depth: h - bevel * 2, bevelEnabled: true, bevelThickness: bevel, bevelSize: bevel, bevelSegments: 3, curveSegments: 6 }); g.rotateX(-Math.PI / 2); g.translate(0, bevel, 0); return g; };

// A calm, lifelike face shaped from one smooth surface, with the fine upright lines the Ife casters cut into the skin.
function sculpt() {
  const g = new THREE.SphereGeometry(1, 128, 84), p = g.attributes.position, G = (v, c, w) => Math.exp(-(((v - c) / w) ** 2)), ss = THREE.MathUtils.smoothstep;
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), y = p.getY(i), z = p.getZ(i), ax = Math.abs(x), low = ss(-y, 0, 1), f = ss(z, 0.15, 0.7);
    let X = x * 0.78 * (1 - 0.4 * low * low), Y = y * 1.14 + 0.05, Z = z * (z < 0 ? 0.96 : 0.9) * (1 - 0.16 * low), d = 0;
    d += 0.05 * G(y, 0.24, 0.08) * G(ax, 0.27, 0.22);                                   // brow
    d -= 0.075 * G(y, 0.1, 0.085) * G(ax, 0.3, 0.14);                                   // eye sockets
    d += 0.07 * Math.sqrt(Math.max(0, 1 - ((ax - 0.3) / 0.155) ** 2 - ((y - 0.085) / 0.058) ** 2)); // almond eyes
    const ny = THREE.MathUtils.clamp((0.22 - y) / 0.42, 0, 1); d += ss(y, -0.27, -0.2) * (1 - ss(y, 0.16, 0.26)) * (0.04 + 0.2 * ny) * G(x, 0, 0.05 + 0.075 * ny); // nose
    d += 0.05 * G(y, -0.185, 0.045) * G(ax, 0.115, 0.05);                               // nostrils
    d += 0.085 * G(x, 0, 0.2) * (G(y, -0.385, 0.036) + 1.05 * G(y, -0.485, 0.046)) - 0.04 * G(x, 0, 0.24) * G(y, -0.433, 0.013); // lips
    d += 0.06 * G(x, 0, 0.2) * G(y, -0.72, 0.13) + 0.035 * G(ax, 0.36, 0.2) * G(y, -0.12, 0.2); // chin and cheeks
    d += 0.006 * Math.sin(X * 82) * ss(y, -0.95, -0.8) * (1 - ss(y, 0.3, 0.4));          // the fine lines
    p.setXYZ(i, X, Y, Z + d * f);
  }
  g.computeVertexNormals(); return g;
}

const K = {
  // a clay tablet pressed with rows of wedge marks, and the reed that made them
  tablet(k, c) { k.put(slabGeo(0.5, 0.07, 0.64, 0.025), c, 0, 0.16, 0, 1, 1, 1, -0.5); for (let r = 0; r < 7; r++) for (let i = 0; i < 6; i++) k.put(new THREE.ConeGeometry(0.012, 0.05, 3), '#6f4a2a', -0.17 + i * 0.068 + (r % 2) * 0.015, 0.215 + (3 - r) * 0.04, (r - 3) * 0.073 + 0.022, 1, 0.5, 1, -0.5 + Math.PI / 2, 0, (i + r) % 3 ? 0.4 : -0.9); k.cyl(0.33, 0.03, 0.2, 0.014, 0.01, 0.52, '#d8c27a', -1.35, 0.3); },
  // counting pieces in a shallow dish: spheres, cones and discs
  tokens(k, c) { k.lathe([[0, 0.02], [0.2, 0.02], [0.34, 0.06], [0.37, 0.1], [0.34, 0.1], [0.2, 0.055], [0, 0.05]], '#8a6a4a'); for (let i = 0; i < 11; i++) { const a = i * 2.4, r = 0.05 + (i % 4) * 0.055, x = Math.cos(a) * r, z = Math.sin(a) * r; if (i % 3 === 0) k.put(new THREE.ConeGeometry(0.035, 0.07, 12), c, x, 0.095, z); else if (i % 3 === 1) k.ball(x, 0.09, z, 0.036, c); else k.cyl(x, 0.06, z, 0.04, 0.04, 0.02, c); } },
  // a solid wheel of three planks, pegged together, on its axle
  wheel(k, c) { const g = new THREE.CylinderGeometry(0.38, 0.38, 0.09, 40).rotateZ(Math.PI / 2); k.put(g, c, 0, 0.4, 0); k.put(new THREE.TorusGeometry(0.38, 0.03, 8, 40).rotateY(Math.PI / 2), '#6a4424', 0, 0.4, 0); for (const z of [-0.13, 0.13]) for (const s of [-1, 1]) k.box(s * 0.047, 0.4, z, 0.006, 0.7, 0.012, '#4a2f18'); for (const s of [-1, 1]) { k.box(s * 0.05, 0.4, 0, 0.02, 0.09, 0.6, '#6a4424'); k.put(new THREE.CylinderGeometry(0.075, 0.09, 0.1, 16).rotateZ(Math.PI / 2), '#6a4424', s * 0.08, 0.4, 0); } k.put(new THREE.CylinderGeometry(0.035, 0.035, 0.5, 12).rotateZ(Math.PI / 2), '#4a2f18', 0, 0.4, 0); for (const s of [-1, 1]) k.box(s * 0.2, 0.02, 0, 0.06, 0.04, 0.3, '#6a4424'); },
  // a scroll half unrolled, with lines of writing
  scroll(k, c) { const sh = new THREE.PlaneGeometry(0.46, 0.5, 1, 10); const p = sh.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, Math.sin((p.getY(i) + 0.25) * 5) * 0.025); sh.computeVertexNormals(); sh.rotateX(-1.15); k.put(sh, c, 0, 0.19, 0); const back = sh.clone().scale(1, 1, 1); back.index && 0; k.put(new THREE.PlaneGeometry(0.46, 0.5).rotateX(-1.15 + Math.PI), c, 0, 0.185, -0.004);
    for (const s of [-1, 1]) { k.put(new THREE.CylinderGeometry(0.035, 0.035, 0.5, 14).rotateZ(Math.PI / 2), c, 0, 0.19 + s * 0.1, -s * 0.225); k.put(new THREE.CylinderGeometry(0.014, 0.014, 0.62, 10).rotateZ(Math.PI / 2), WOOD, 0, 0.19 + s * 0.1, -s * 0.225); for (const e of [-1, 1]) k.ball(e * 0.31, 0.19 + s * 0.1, -s * 0.225, 0.026, WOOD); }
    for (let r = 0; r < 7; r++) k.box(-0.02 + (r % 2) * 0.02, 0.2 + (3 - r) * 0.026, (r - 3) * 0.056, 0.32 - (r % 3) * 0.05, 0.004, 0.012, '#4a3524', -1.15); },
  // a round stone marked off in rings and notches
  slab(k, c) { k.lathe([[0, 0], [0.33, 0], [0.36, 0.03], [0.36, 0.09], [0.33, 0.12], [0, 0.12]], c, 1, 1, 0, 40); for (const r of [0.12, 0.22, 0.3]) k.ring(0, 0.12, 0, r, 0.007, '#7d6f55'); for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; k.box(Math.sin(a) * 0.26, 0.122, Math.cos(a) * 0.26, 0.012, 0.008, 0.07, '#7d6f55', 0, a); } k.put(new THREE.ConeGeometry(0.03, 0.1, 4), BRONZE, 0, 0.17, 0); },
  // the double crown: the tall white crown of the south inside the red crown of the north
  crown(k) { k.lathe([[0.17, 0], [0.19, 0.16], [0.2, 0.3], [0.185, 0.31], [0.17, 0.3], [0.16, 0.02]], '#a53a2b', 1, 1.08); k.box(0, 0.42, -0.19, 0.12, 0.34, 0.03, '#a53a2b', 0.12); k.lathe([[0.15, 0.05], [0.16, 0.3], [0.13, 0.5], [0.075, 0.62], [0.05, 0.66], [0, 0.69]], '#f7f2e6', 1, 1.05); k.put(new THREE.TorusGeometry(0.07, 0.012, 6, 14, Math.PI * 1.4), GOLD, 0, 0.36, 0.22, 1, 1, 1, 0, Math.PI / 2, 0.3); k.ball(0, 0.2, 0.2, 0.03, GOLD, 0.7, 1.8, 0.8); },
  // a square stone seal with a carved animal, and the print it leaves in clay
  seal(k, c) { k.put(slabGeo(0.3, 0.08, 0.3, 0.015), c, 0.12, 0.16, 0, 1, 1, 1, 0, 0, 0.5); k.ball(0.19, 0.22, 0, 0.05, c, 1, 0.8, 1); k.put(slabGeo(0.36, 0.04, 0.36, 0.015), '#b56f45', -0.16, 0, 0);
    const y = 0.045, x0 = -0.16; k.box(x0, y, 0.02, 0.16, 0.012, 0.07, '#8a4a2a'); for (const s of [-1, 1]) k.box(x0 + s * 0.055, y, 0.08, 0.02, 0.012, 0.06, '#8a4a2a'); k.box(x0 + 0.1, y, -0.02, 0.05, 0.012, 0.05, '#8a4a2a'); k.box(x0 + 0.12, y, -0.07, 0.012, 0.012, 0.07, '#8a4a2a', 0, 0.3); for (let i = 0; i < 4; i++) k.box(x0 - 0.1 + i * 0.065, y, -0.13, 0.03, 0.012, 0.03 + (i % 2) * 0.015, '#8a4a2a'); },
  // a set of cube weights, each twice the one before
  weights(k, c) { [0.2, 0.158, 0.126, 0.1, 0.08, 0.063].forEach((s, i) => k.put(slabGeo(s, s, s, 0.012), i % 2 ? c : '#8d7f66', -0.3 + i * 0.105 + s * 0.1, 0, (i % 2) * 0.05 - 0.02, 1, 1, 1, 0, i * 0.2)); },
  // fired bricks, each in the same 1 : 2 : 4 shape, laid in a bond
  brick(k, c) { const g = () => slabGeo(0.44, 0.11, 0.22, 0.01); [[-0.11, 0, 0, 0], [0.11, 0, 0.225, 1.5708], [0.34, 0, 0, 0], [0.0, 0.112, 0.1, 0], [0.24, 0.112, -0.02, 1.5708], [0.1, 0.224, 0.04, 0.25]].forEach(([x, y, z, r], i) => k.put(g(), i % 2 ? '#a8623c' : c, x - 0.1, y, z - 0.08, 1, 1, 1, 0, r)); },
  // a lodestone ladle that turns on a polished bronze plate
  spoon(k, c) { k.put(slabGeo(0.62, 0.03, 0.62, 0.012), BRONZE, 0, 0, 0); k.ring(0, 0.032, 0, 0.24, 0.006, '#6a4a1a'); for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283; k.box(Math.sin(a) * 0.27, 0.032, Math.cos(a) * 0.27, 0.01, 0.006, 0.05, '#6a4a1a', 0, a); } k.lathe([[0, 0.035], [0.06, 0.04], [0.1, 0.07], [0.105, 0.1], [0.09, 0.1], [0.055, 0.065], [0, 0.06]], c, 1, 1.25, 0, 20); k.put(new THREE.CapsuleGeometry(0.02, 0.2, 4, 8).rotateX(Math.PI / 2 - 0.25), c, 0, 0.115, -0.2); },
  // a bolt of silk, part unrolled
  cloth(k, c) { k.put(new THREE.CylinderGeometry(0.1, 0.1, 0.56, 24).rotateZ(Math.PI / 2), c, 0, 0.11, -0.1); k.put(new THREE.CylinderGeometry(0.018, 0.018, 0.66, 10).rotateZ(Math.PI / 2), WOOD, 0, 0.11, -0.1); const sh = new THREE.PlaneGeometry(0.56, 0.5, 1, 14).rotateX(-Math.PI / 2), p = sh.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, Math.sin(p.getZ(i) * 16) * 0.018 + 0.02 + Math.max(0, -p.getZ(i) - 0.15) * 1.6); sh.computeVertexNormals(); k.put(sh, c, 0, 0, 0.16); for (const s of [-1, 1]) k.box(s * 0.265, 0.03, 0.16, 0.012, 0.006, 0.5, GOLD); },
  // a small standing figure in the round
  figure(k, c) { const b2 = new Batch(3), k2 = kit(b2); body(k2, { skin: c, robe: c, hem: 0.22, sleeve: c, longSleeve: true, arms: ['down', 'hold'], shoe: c }); k2.cap(0, 1.66, -0.03, 0.09, c, 0.6, 1, 1.3, 1); k2.lathe([[0.2, 1.0], [0.23, 1.2], [0.2, 1.4]], c, 1.14, 0.8); const m = b2.mesh(); m.traverse(o => { if (o.geometry) { const g = o.geometry.clone().scale(0.42, 0.42, 0.42); k.put(g, c, 0, 0.03, 0); } }); k.cyl(0, 0, 0, 0.17, 0.17, 0.035, c); },
  // an actor's mask with its wide mouth, made to be seen from the back row
  mask(k, c) { k.cap(0, 0.42, 0, 0.2, c, 0.5, 1, 1.25, 0.6, Math.PI / 2 - 0.1); k.put(new THREE.TorusGeometry(0.06, 0.022, 8, 18), c, 0, 0.33, 0.1, 1.2, 0.8, 1, -0.1); k.put(new THREE.CircleGeometry(0.06, 18), DARK, 0, 0.33, 0.105, 1.15, 0.75, 1, -0.1); for (const s of [-1, 1]) { k.put(new THREE.CircleGeometry(0.03, 14), DARK, s * 0.075, 0.47, 0.105, 1.2, 0.8, 1, -0.1); k.put(new THREE.TorusGeometry(0.045, 0.012, 6, 12, Math.PI), c, s * 0.075, 0.49, 0.105, 1, 0.7, 1, -0.1); } k.put(new THREE.ConeGeometry(0.025, 0.1, 8), c, 0, 0.42, 0.13, 1, 1, 1, 0.5); k.cap(0, 0.5, -0.01, 0.21, '#6f4a2a', 0.35, 1, 1.2, 0.7, Math.PI / 2 - 0.5); k.cyl(0, 0, 0, 0.012, 0.012, 0.22, WOOD); k.cyl(0, 0, 0, 0.09, 0.07, 0.02, WOOD); },
  // a discus: a bronze lens, thick in the middle, or a struck coin
  disc(k, c) { const g = new THREE.LatheGeometry([[0, 0.022], [0.1, 0.02], [0.2, 0.012], [0.235, 0.004], [0.24, 0], [0.235, -0.004], [0.2, -0.012], [0.1, -0.02], [0, -0.022]].map(p => new THREE.Vector2(p[0], p[1])), 40).rotateX(Math.PI / 2 - 0.2); k.put(g, c, 0, 0.3, 0); k.put(new THREE.TorusGeometry(0.2, 0.006, 6, 40).rotateX(-0.2), c, 0, 0.3, 0.012); k.put(new THREE.TorusGeometry(0.09, 0.006, 6, 30).rotateX(-0.2), c, 0, 0.3, 0.022); k.box(0, 0.03, -0.03, 0.2, 0.06, 0.08, WOOD); k.box(0, 0.07, -0.03, 0.03, 0.06, 0.03, WOOD); },
  // an arch of wedge-shaped stones, locked by the keystone at the top
  arch(k, c) { for (const s of [-1, 1]) { k.put(slabGeo(0.14, 0.3, 0.2, 0.01), c, s * 0.24, 0, 0); k.put(slabGeo(0.17, 0.035, 0.23, 0.01), '#bfb39a', s * 0.24, 0.3, 0); } for (let i = 0; i < 9; i++) { const a = (i + 0.5) / 9 * Math.PI; k.put(slabGeo(0.1, 0.085, 0.2, 0.008), i === 4 ? '#e6d9b8' : (i % 2 ? c : '#bfb39a'), Math.cos(a) * 0.24, 0.335 + Math.sin(a) * 0.24 - 0.04, 0, 1, 1, 1, 0, 0, a - Math.PI / 2); } },
  // a length of water channel carried on arches
  basin(k, c) { for (let i = 0; i < 4; i++) k.put(slabGeo(0.07, 0.3, 0.16, 0.008), c, -0.345 + i * 0.23, 0, 0); for (let i = 0; i < 3; i++) k.put(new THREE.TorusGeometry(0.08, 0.035, 6, 14, Math.PI).scale(1, 1, 2.2), c, -0.23 + i * 0.23, 0.3, 0); k.put(slabGeo(0.78, 0.05, 0.18, 0.008), c, 0, 0.375, 0); for (const s of [-1, 1]) k.box(0, 0.445, s * 0.075, 0.78, 0.05, 0.03, c); },
  // a burner on a tall foot, with glowing coals
  bowl(k, c) { k.lathe([[0, 0], [0.13, 0], [0.14, 0.02], [0.06, 0.06], [0.04, 0.2], [0.07, 0.26], [0.2, 0.34], [0.23, 0.42], [0.21, 0.42], [0.17, 0.36], [0, 0.33]], c, 1, 1, 0, 28); k.ring(0, 0.42, 0, 0.22, 0.012, c); for (let i = 0; i < 6; i++) k.ball(Math.cos(i * 1.1) * 0.08 * (i % 2 + 0.4), 0.37, Math.sin(i * 1.1) * 0.08 * (i % 2 + 0.4), 0.04, i % 2 ? '#3a2a1c' : '#c8501e'); },
  // a hand-written book in a leather cover with a clasp
  book(k, c) { k.put(slabGeo(0.42, 0.03, 0.56, 0.01), c, 0, 0, 0, 1, 1, 1, 0, 0.2); k.put(slabGeo(0.39, 0.085, 0.53, 0.004), '#f2e9d3', 0.005, 0.03, 0, 1, 1, 1, 0, 0.2); k.put(slabGeo(0.42, 0.03, 0.56, 0.01), c, 0, 0.115, 0, 1, 1, 1, 0, 0.2); k.put(new THREE.TorusGeometry(0.09, 0.008, 6, 20).rotateX(Math.PI / 2), GOLD, 0, 0.148, 0); k.put(new THREE.OctahedronGeometry(0.05), GOLD, 0, 0.15, 0, 1, 0.2, 1.5, 0, 0.2); for (const s of [-1, 1]) k.box(Math.cos(0.2) * 0.2 * 1 + 0.0, 0.075, s * 0.14 - Math.sin(0.2) * 0.2, 0.03, 0.1, 0.05, BRONZE, 0, 0.2); },
  // a strung bow of wood and horn, with arrows
  bow(k, c) { for (const s of [-1, 1]) { k.put(new THREE.TorusGeometry(0.26, 0.018, 8, 20, 1.5).rotateZ(s > 0 ? 0.07 : -1.57), c, -0.2, 0.42 + s * 0.01, 0); k.put(new THREE.TorusGeometry(0.07, 0.012, 6, 10, 1.2).rotateZ(s > 0 ? 1.6 : -2.8), c, -0.01, 0.42 + s * 0.325, 0); } k.cyl(0.035, 0.085, 0, 0.003, 0.003, 0.67, '#e8dcc0', 0, 0, 5); k.put(new THREE.CylinderGeometry(0.024, 0.024, 0.12, 10), '#3a2a1c', 0.06, 0.42, 0); for (let i = 0; i < 3; i++) { k.cyl(0.16 + i * 0.05, 0.05, 0.04 * i, 0.006, 0.006, 0.62, '#d8c27a', 0, 0.08 * (i - 1), 6); k.put(new THREE.ConeGeometry(0.016, 0.05, 4), '#5a5a60', 0.16 + i * 0.05 - 0.05 * (i - 1), 0.695, 0.04 * i); } k.box(0.1, 0.02, 0.02, 0.5, 0.04, 0.2, WOOD); },
  // bars of metal, cast in a mould
  ingot(k, c) { const g = () => { const s = new THREE.Shape(); s.moveTo(-0.07, 0); s.lineTo(0.07, 0); s.lineTo(0.05, 0.07); s.lineTo(-0.05, 0.07); s.closePath(); return new THREE.ExtrudeGeometry(s, { depth: 0.3, bevelEnabled: true, bevelThickness: 0.008, bevelSize: 0.008, bevelSegments: 2 }).translate(0, 0, -0.15); }; [[-0.16, 0, 0, 0.1], [0, 0, 0, -0.05], [0.16, 0, 0, 0.08], [-0.08, 0.078, 0, 0.3], [0.08, 0.078, 0, -0.2], [0, 0.156, 0, 1.3]].forEach(([x, y, z, r]) => k.put(g(), c, x, y + 0.008, z, 1, 1, 1, 0, r)); if (c === GOLD) for (let i = 0; i < 3; i++) k.put(slabGeo(0.2, 0.09, 0.14, 0.01), '#f2f0ea', -0.36, i * 0.092, 0.05 * i, 1, 1, 1, 0, 0.3 * i); },
  // a tall carved stone like the ones at Axum, with a false door and rows of windows
  stela(k, c) { k.put(slabGeo(0.34, 0.06, 0.3, 0.01), '#7d776b', 0, 0, 0); k.put(slabGeo(0.16, 0.72, 0.1, 0.008), c, 0, 0.06, 0); k.put(new THREE.CylinderGeometry(0.08, 0.08, 0.1, 20, 1, false, 0, Math.PI).rotateX(Math.PI / 2).rotateZ(Math.PI / 2), c, 0, 0.78, 0); k.box(0, 0.115, 0.052, 0.06, 0.09, 0.008, '#4a463e'); for (let i = 0; i < 6; i++) { for (const s of [-1, 1]) k.box(s * 0.04, 0.23 + i * 0.09, 0.052, 0.035, 0.045, 0.008, '#4a463e'); k.box(0, 0.19 + i * 0.09, 0.052, 0.16, 0.012, 0.012, '#b3aca0'); } },
  // a bronze bell with its clapper, hung from a wooden frame
  bell(k, c) { k.lathe([[0.17, 0.12], [0.16, 0.14], [0.12, 0.2], [0.09, 0.32], [0.06, 0.38], [0, 0.4]], c, 1, 1, 0, 28); k.ring(0, 0.125, 0, 0.168, 0.012, c); k.ball(0, 0.12, 0, 0.04, '#6a4a1a'); k.cyl(0, 0.12, 0, 0.006, 0.006, 0.26, '#6a4a1a'); k.put(new THREE.TorusGeometry(0.035, 0.01, 6, 12), c, 0, 0.43, 0); for (const s of [-1, 1]) k.cyl(s * 0.26, 0, 0, 0.02, 0.02, 0.5, WOOD); k.put(new THREE.CylinderGeometry(0.018, 0.018, 0.58, 8).rotateZ(Math.PI / 2), WOOD, 0, 0.48, 0); k.box(0, 0.01, 0, 0.62, 0.02, 0.2, WOOD); },
  // a cast head in the calm, lifelike style of Ife, with a beaded crown
  head(k, c) {
    const u = 0.17, cy = 0.4; k.put(sculpt(), c, 0, cy, 0, u, u, u);
    for (const sd of [-1, 1]) { k.put(new THREE.SphereGeometry(1, 16, 12), c, sd * 0.118, cy + 0.005, -0.012, 0.016, 0.042, 0.028, 0, sd * 0.35, sd * -0.12); k.put(new THREE.TorusGeometry(0.026, 0.007, 6, 14, Math.PI * 1.5), c, sd * 0.128, cy + 0.008, -0.012, 0.9, 1.4, 1, 0, sd * Math.PI / 2 + sd * 0.3, 0.8); }
    // neck with its creases, and a foot to stand on
    k.lathe([[0.112, 0], [0.118, 0.018], [0.09, 0.04], [0.074, 0.09], [0.07, 0.2], [0.074, 0.26]], c, 1, 0.94, 0, 40); for (let i = 0; i < 4; i++) k.ring(0, 0.095 + i * 0.032, -0.004, 0.0725, 0.0055, c, Math.PI / 2, 0.94);
    // the crown: bands of beads, a rosette and a tall crest
    k.lathe([[0.137, 0.47], [0.142, 0.5], [0.139, 0.545], [0.122, 0.59], [0.09, 0.62], [0.04, 0.637], [0, 0.64]], c, 0.98, 1.06, 0, 40);
    const bead = new THREE.SphereGeometry(1, 8, 6);
    for (let j = 0; j < 4; j++) { const n = 34 - j * 3, r = [0.143, 0.146, 0.143, 0.133][j], y = 0.478 + j * 0.026; for (let i = 0; i < n; i++) { const a = (i + j * 0.5) / n * 6.283; k.put(bead, c, Math.sin(a) * r * 0.98, y, Math.cos(a) * r * 1.06, 0.0125, 0.0125, 0.0125); } }
    k.cyl(0, 0.5, 0.155, 0.034, 0.034, 0.012, c, Math.PI / 2); for (let i = 0; i < 10; i++) { const a = i / 10 * 6.283; k.put(bead, c, Math.sin(a) * 0.034, 0.5 + Math.cos(a) * 0.034, 0.158, 0.009, 0.009, 0.009); } k.put(bead, c, 0, 0.5, 0.17, 0.014, 0.014, 0.01);
    k.lathe([[0.016, 0.52], [0.02, 0.6], [0.014, 0.7], [0.019, 0.72], [0.024, 0.75], [0.012, 0.8], [0, 0.815]], c, 1, 1, 0, 14); k.put(bead, c, 0, 0.705, 0, 0.026, 0.012, 0.026); },
};

export function model(kind, color) { const b = new Batch(5), k = kit(b); (K[kind] || K.slab)(k, color); const m = b.mesh(); m.traverse(o => { o.castShadow = true; }); return m; }

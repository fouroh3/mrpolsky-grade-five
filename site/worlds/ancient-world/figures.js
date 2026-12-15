// The people you can talk with: modelled figures in the clothing of their time and place.
// Faces are statue-style (a nose and brow, no drawn features). Every figure is an illustration, not a portrait.
import { THREE, Batch } from './kit.js';

const V = (x, y, z) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0), Q = new THREE.Quaternion();
const GOLD = '#e0a83c', LAPIS = '#2c5aa0', WHITE = '#f7f2e6', LINEN = '#f2e9d3', RED = '#a53a2b', BLACK = '#1f1c1a', BRONZE = '#b98a3a';
const SKINS = { deep: '#6f4728', brown: '#8a5a36', tan: '#a56f45', olive: '#c68e60', light: '#d6a67a' };

export function kit(b) {
  const put = (g, color, x = 0, y = 0, z = 0, sx = 1, sy = 1, sz = 1, rx = 0, ry = 0, rz = 0) => b.add(g.index ? g.toNonIndexed() : g, x, y, z, sx, sy, sz, color, rx, ry, rz, 0);
  const k = {
    put,
    lathe: (pts, color, sx = 1, sz = 1, y = 0, seg = 22) => put(new THREE.LatheGeometry(pts.map(p => new THREE.Vector2(p[0], p[1])), seg), color, 0, y, 0, sx, 1, sz),
    ball: (x, y, z, r, color, sx = 1, sy = 1, sz = 1) => put(new THREE.SphereGeometry(r, 18, 12), color, x, y, z, sx, sy, sz),
    cap: (x, y, z, r, color, part = 0.5, sx = 1, sy = 1, sz = 1, rx = 0) => put(new THREE.SphereGeometry(r, 18, 9, 0, Math.PI * 2, 0, Math.PI * part), color, x, y, z, sx, sy, sz, rx),
    cyl: (x, y, z, r0, r1, h, color, rx = 0, rz = 0, seg = 16) => put(new THREE.CylinderGeometry(r1, r0, h, seg).translate(0, h / 2, 0), color, x, y, z, 1, 1, 1, rx, 0, rz),
    box: (x, y, z, w, h, d, color, rx = 0, ry = 0, rz = 0) => put(new THREE.BoxGeometry(w, h, d), color, x, y, z, 1, 1, 1, rx, ry, rz),
    ring: (x, y, z, r, t, color, rx = Math.PI / 2, sz = 1) => put(new THREE.TorusGeometry(r, t, 8, 22), color, x, y, z, 1, 1, sz, rx),
    // a rounded limb between two points
    limb: (p0, p1, r, color) => { const d = p1.clone().sub(p0), len = d.length(), g = new THREE.CapsuleGeometry(r, len, 4, 10); g.applyQuaternion(Q.setFromUnitVectors(UP, d.normalize())); g.translate((p0.x + p1.x) / 2, (p0.y + p1.y) / 2, (p0.z + p1.z) / 2); put(g, color); }
  };
  return k;
}

// The shared body. o: skin, robe (colour), hem (radius at the ground), top (colour of the chest, or skin), sleeve (colour or null), arms [left, right] poses.
export function body(k, o) {
  const skin = o.skin, hem = o.hem ?? 0.3, top = o.top ?? o.robe;
  // skirt or robe from the ground to the waist, then the chest and shoulders
  k.lathe([[hem * 0.94, 0.02], [hem, 0.06], [hem * 0.82, 0.5], [0.17, 0.98], [0.165, 1.02]], o.robe, 1.12, 0.84);
  k.lathe([[0.165, 1.0], [0.19, 1.2], [0.205, 1.33], [0.16, 1.41], [0.07, 1.455], [0.058, 1.5]], top, 1.14, 0.78);
  if (o.feet !== false) for (const s of [-1, 1]) k.ball(s * 0.09, 0.035, 0.2, 0.06, o.shoe ?? skin, 0.8, 0.55, 1.5);
  k.cyl(0, 1.44, 0, 0.055, 0.05, 0.1, skin);
  // head: skull, jaw, nose and brow, in the manner of a carved statue
  k.ball(0, 1.615, 0.005, 0.118, skin, 0.9, 1.08, 1); k.ball(0, 1.555, 0.03, 0.085, skin, 0.92, 0.95, 0.95);
  k.put(new THREE.ConeGeometry(0.02, 0.07, 8), skin, 0, 1.6, 0.118, 1, 1, 1, 0.55); k.box(0, 1.645, 0.103, 0.13, 0.016, 0.03, skin, 0.2);
  for (const s of [-1, 1]) k.ball(s * 0.108, 1.61, 0, 0.026, skin, 0.5, 1, 0.8);
  const poses = { down: [[0.27, 1.1, 0.0], [0.27, 0.84, 0.07]], hold: [[0.27, 1.1, 0.02], [0.15, 1.1, 0.27]], chest: [[0.28, 1.08, 0.04], [0.06, 1.2, 0.2]], raise: [[0.33, 1.3, 0.14], [0.3, 1.6, 0.26]], out: [[0.3, 1.12, 0.1], [0.36, 1.04, 0.34]], staff: [[0.29, 1.1, 0.08], [0.34, 1.16, 0.28]] };
  const hands = [];
  [o.arms?.[0] ?? 'down', o.arms?.[1] ?? 'down'].forEach((pose, i) => {
    const s = i ? 1 : -1, [e, h] = poses[pose], sh = V(s * 0.215, 1.36, 0), el = V(s * e[0], e[1], e[2]), ha = V(s * h[0], h[1], h[2]);
    k.limb(sh, el, 0.058, o.sleeve ?? skin); k.limb(el, ha, 0.047, o.cuff ?? (o.longSleeve ? o.sleeve : skin)); k.ball(ha.x, ha.y, ha.z, 0.052, skin, 0.9, 1, 1.1); hands.push(ha);
  });
  return hands;
}
const hair = (k, color, long = 0) => { k.cap(0, 1.625, -0.012, 0.128, color, 0.5, 0.92, 1.06, 1.02, -0.35); if (long) k.lathe([[0.1, 0], [0.125, 0.12], [0.12, long]], color, 1, 0.6, 1.62 - long - 0.02); };
const beard = (k, color, len = 0.1) => { k.ball(0, 1.525, 0.055, 0.075, color, 0.95, 0.8, 0.9); k.put(new THREE.ConeGeometry(0.06, len, 10), color, 0, 1.5 - len / 2, 0.075, 1, 1, 0.7, Math.PI); };
const staff = (k, h, color, len = 1.9, top = null) => { k.cyl(h.x, h.y - 1.12, h.z, 0.018, 0.018, len, color); if (top) top(h.x, h.y - 1.12 + len, h.z); };
const sash = (k, color, y = 1.0) => k.lathe([[0.175, 0], [0.18, 0.07]], color, 1.13, 0.85, y);
const drape = (k, color) => { k.put(new THREE.TorusGeometry(0.2, 0.05, 8, 20, Math.PI * 1.15), color, 0.0, 1.2, 0, 1.05, 1.25, 0.85, 0, 0, 2.2); k.box(-0.15, 0.82, -0.13, 0.2, 0.75, 0.035, color, 0.06, 0, 0.05); };
const collar = (k, color, color2) => { k.lathe([[0.075, 1.44], [0.2, 1.37], [0.215, 1.3]], color, 1.14, 0.82); if (color2) k.lathe([[0.215, 1.3], [0.222, 1.27]], color2, 1.14, 0.82); };

const WHO = {
  // Hatshepsut as she is carved: the striped nemes headcloth, the tied-on royal beard, a broad collar and the royal kilt.
  hatshepsut(k) {
    const h = body(k, { skin: SKINS.tan, robe: WHITE, hem: 0.2, top: WHITE, arms: ['chest', 'chest'] });
    collar(k, GOLD, LAPIS); sash(k, GOLD); k.box(0, 0.72, 0.165, 0.11, 0.52, 0.02, GOLD, -0.06); k.box(0, 0.72, 0.176, 0.05, 0.5, 0.012, LAPIS, -0.06);
    k.cap(0, 1.63, -0.005, 0.135, GOLD, 0.5, 1, 1.02, 1.06, -0.22); for (const s of [-1, 1]) { k.put(new THREE.BoxGeometry(0.1, 0.34, 0.05), GOLD, s * 0.135, 1.5, 0.0, 1, 1, 1, 0, 0, s * 0.3); k.box(s * 0.095, 1.3, 0.13, 0.075, 0.26, 0.03, GOLD); for (let i = 0; i < 4; i++) k.box(s * 0.095, 1.2 + i * 0.065, 0.147, 0.077, 0.02, 0.006, LAPIS); }
    for (let i = 0; i < 5; i++) k.put(new THREE.TorusGeometry(0.132 - i * 0.004, 0.007, 5, 20, Math.PI), LAPIS, 0, 1.64 + i * 0.022, -0.005, 1, 1, 1.05, -Math.PI / 2 + 0.0);
    k.ball(0, 1.715, 0.118, 0.022, GOLD, 0.7, 1.6, 0.8); k.cyl(0, 1.345, 0.118, 0.034, 0.024, 0.165, LAPIS, 0.1, 0, 12); k.ball(0, 1.345, 0.118, 0.036, LAPIS, 1, 0.5, 1); for (let i = 0; i < 4; i++) k.ring(0, 1.375 + i * 0.036, 0.121 + i * 0.0035, 0.0315 - i * 0.0022, 0.0055, GOLD);
    k.cyl(h[1].x, h[1].y - 0.12, h[1].z, 0.012, 0.012, 0.42, GOLD, 0, 0.5); k.put(new THREE.TorusGeometry(0.04, 0.012, 6, 12, Math.PI), GOLD, h[1].x - 0.18, h[1].y + 0.24, h[1].z, 1, 1, 1, 0, 0, 0.5);
    k.cyl(h[0].x, h[0].y - 0.12, h[0].z, 0.012, 0.012, 0.4, GOLD, 0, -0.5); for (let i = 0; i < 3; i++) k.cyl(h[0].x + 0.17 + i * 0.012, h[0].y + 0.05, h[0].z + i * 0.01, 0.008, 0.008, 0.17, LAPIS, 0, -0.1 - i * 0.2);
  },
  // Pericles: a Greek general's helmet pushed back on his head, as on his famous bust, with a draped cloak.
  pericles(k) {
    body(k, { skin: SKINS.olive, robe: WHITE, hem: 0.27, arms: ['down', 'out'] }); drape(k, LAPIS); beard(k, '#5a4632', 0.07); hair(k, '#5a4632');
    k.cap(0, 1.68, -0.035, 0.132, BRONZE, 0.55, 0.95, 1.15, 1.12, -0.5); k.box(0, 1.73, 0.1, 0.03, 0.1, 0.03, BRONZE, 0.4); k.put(new THREE.TorusGeometry(0.1, 0.02, 6, 14, Math.PI), RED, 0, 1.79, -0.06, 0.25, 1, 1.5, 0, Math.PI / 2);
    for (const s of [-1, 1]) k.ball(s * 0.09, 0.035, 0.2, 0.062, '#8a5a34', 0.8, 0.5, 1.5);
  },
  // The First Emperor: black robes, the colour of his dynasty, and the flat crown hung with strings of beads.
  'qin-shi-huang'(k) {
    body(k, { skin: SKINS.light, robe: BLACK, hem: 0.34, sleeve: BLACK, longSleeve: true, arms: ['hold', 'hold'], shoe: BLACK });
    for (const s of [-1, 1]) k.box(s * 0.2, 1.0, 0.16, 0.16, 0.34, 0.2, BLACK, 0.5); sash(k, RED, 0.98); k.box(0, 0.7, 0.172, 0.12, 0.56, 0.02, RED, -0.05); k.box(0, 0.7, 0.184, 0.05, 0.5, 0.012, GOLD, -0.05); k.lathe([[0.062, 1.42], [0.1, 1.4], [0.11, 1.36]], RED, 1.1, 0.9);
    hair(k, BLACK); beard(k, BLACK, 0.11); k.cyl(0, 1.72, -0.01, 0.06, 0.055, 0.06, BLACK); k.box(0, 1.79, 0.0, 0.2, 0.014, 0.4, BLACK, 0.12); k.box(0, 1.782, 0.0, 0.18, 0.006, 0.38, RED, 0.12);
    for (let i = 0; i < 6; i++) for (const f of [1, -1]) { const x = -0.082 + i * 0.033, z = f * 0.19, y = 1.79 - f * 0.024; k.cyl(x, y - 0.13, z, 0.004, 0.004, 0.13, GOLD, 0, 0, 0, 5); for (let j = 0; j < 3; j++) k.ball(x, y - 0.03 - j * 0.04, z, 0.009, j % 2 ? WHITE : '#2a9d8f'); }
  },
  // Cyrus: a long Persian court robe, a fluted crown, a full curled beard and a staff.
  cyrus(k) {
    const h = body(k, { skin: SKINS.olive, robe: '#6d28d9', hem: 0.33, sleeve: '#6d28d9', longSleeve: true, arms: ['down', 'staff'], shoe: '#7a4a2a' });
    sash(k, GOLD); k.lathe([[0.3, 0.06], [0.305, 0.14]], GOLD, 1.12, 0.84); collar(k, GOLD); for (const s of [-1, 1]) k.box(s * 0.27, 1.02, 0.03, 0.14, 0.3, 0.16, '#6d28d9', 0, 0, s * 0.12);
    hair(k, '#2a1d14', 0.2); beard(k, '#2a1d14', 0.16); k.lathe([[0.112, 0], [0.125, 0.12], [0.118, 0.13]], GOLD, 1, 1, 1.69); for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; k.box(Math.sin(a) * 0.12, 1.84, Math.cos(a) * 0.12, 0.03, 0.045, 0.02, GOLD, 0, a); }
    staff(k, h[1], '#8a6a3a', 1.95, (x, y, z) => k.ball(x, y, z, 0.04, GOLD));
  },
  // Hammurabi as on his law stone: a long robe over one shoulder, a rounded cap with a thick brim, a long beard, one hand raised.
  hammurabi(k) {
    body(k, { skin: SKINS.tan, robe: '#b9583a', hem: 0.3, arms: ['hold', 'raise'] }); drape(k, '#e6d6a4'); k.lathe([[0.3, 0.05], [0.306, 0.12]], GOLD, 1.12, 0.84);
    beard(k, '#2a1d14', 0.2); hair(k, '#2a1d14'); k.cap(0, 1.66, 0, 0.13, '#e6d6a4', 0.5, 0.95, 0.95, 1.02); k.ring(0, 1.665, 0, 0.125, 0.03, '#d9c79a', Math.PI / 2, 1.05);
  },
  // Enheduanna as on her carved disc: a tiered, flounced robe and the rolled-brim cap of a high priestess.
  enheduanna(k) {
    body(k, { skin: SKINS.tan, robe: LINEN, hem: 0.3, sleeve: LINEN, arms: ['chest', 'out'] });
    for (let i = 0; i < 6; i++) k.lathe([[0.31 - i * 0.022, 0], [0.275 - i * 0.02, 0.17]], i % 2 ? '#e6d6a4' : LINEN, 1.12, 0.84, 0.04 + i * 0.155);
    hair(k, '#1c1612', 0.34); k.ring(0, 1.69, 0, 0.115, 0.028, LINEN, Math.PI / 2, 1.05); k.ring(0, 1.42, 0, 0.085, 0.012, LAPIS, Math.PI / 2 - 0.25); k.ring(0, 1.4, 0.01, 0.1, 0.01, GOLD, Math.PI / 2 - 0.3);
  },
  // Ashoka: a wrapped lower cloth, a shawl over one shoulder, a turban and gold jewellery.
  ashoka(k) {
    body(k, { skin: SKINS.brown, robe: WHITE, hem: 0.25, top: SKINS.brown, arms: ['chest', 'out'] }); drape(k, '#d98a2b'); sash(k, GOLD, 0.98);
    k.cap(0, 1.67, -0.005, 0.135, '#d98a2b', 0.5, 1, 0.85, 1.05, -0.15); k.ball(0, 1.75, 0.07, 0.05, '#d98a2b'); k.ball(0, 1.72, 0.125, 0.018, GOLD); k.ring(0, 1.42, 0.01, 0.09, 0.012, GOLD, Math.PI / 2 - 0.3); for (const s of [-1, 1]) k.ring(s * 0.265, 1.2, 0.01, 0.062, 0.012, GOLD, Math.PI / 2);
  },
  // A bead-maker of Mohenjo-daro: a simple wrap, a headband and a string of carnelian beads in hand.
  'bead-maker'(k) {
    const h = body(k, { skin: SKINS.brown, robe: '#e6d6a4', hem: 0.24, top: SKINS.brown, arms: ['hold', 'hold'] }); drape(k, '#e6d6a4'); hair(k, '#1c1612'); k.ball(0, 1.66, -0.13, 0.05, '#1c1612'); k.ring(0, 1.67, 0, 0.115, 0.01, GOLD, Math.PI / 2 - 0.12);
    for (let i = 0; i < 9; i++) { const t = i / 8; k.ball(h[0].x + (h[1].x - h[0].x) * t, h[0].y - Math.sin(t * Math.PI) * 0.09, h[0].z + 0.02, 0.018, i % 3 ? '#b23a2b' : WHITE); }
  },
  // Terentius Neo: a Roman citizen's white toga, with a scroll in his hand as in the painting.
  'terentius-neo'(k) {
    const h = body(k, { skin: SKINS.olive, robe: WHITE, hem: 0.3, sleeve: WHITE, arms: ['chest', 'down'], shoe: '#7a4a2a' }); drape(k, WHITE); k.box(0.1, 0.6, 0.15, 0.22, 0.9, 0.03, WHITE, -0.08, 0, 0.12); hair(k, '#2a1d14'); beard(k, '#2a1d14', 0.03);
    k.cyl(h[0].x, h[0].y - 0.02, h[0].z + 0.02, 0.022, 0.022, 0.24, '#e6d6a4', 0, 0.4);
  },
  // Claudia Severa: a long Roman dress with a shawl, her hair pinned up in a bun.
  'claudia-severa'(k) {
    body(k, { skin: SKINS.light, robe: '#8a3a5a', hem: 0.3, sleeve: '#8a3a5a', arms: ['chest', 'down'] }); drape(k, '#e6d6a4'); sash(k, GOLD, 1.12);
    hair(k, '#4a2d1c'); k.ball(0, 1.69, -0.12, 0.062, '#4a2d1c'); k.ring(0, 1.43, 0.01, 0.085, 0.009, GOLD, Math.PI / 2 - 0.3); k.box(0.02, 1.22, 0.2, 0.12, 0.09, 0.012, '#c69a68', 0.3);
  },
  // Amanirenas: a Kushite queen's fitted robe and tasselled sash, a close cap crown with the royal cobra, a wide collar and a sword.
  amanirenas(k) {
    const h = body(k, { skin: SKINS.deep, robe: WHITE, hem: 0.27, arms: ['down', 'staff'] }); collar(k, GOLD, RED); k.put(new THREE.TorusGeometry(0.2, 0.035, 8, 20, Math.PI * 1.15), RED, 0, 1.2, 0, 1.05, 1.25, 0.85, 0, 0, 2.2); sash(k, RED); k.box(0.1, 0.72, 0.16, 0.05, 0.5, 0.02, RED, -0.06);
    k.cap(0, 1.635, -0.005, 0.127, GOLD, 0.48, 0.95, 1.05, 1.03, -0.25); k.ring(0, 1.655, 0, 0.118, 0.012, RED, Math.PI / 2 - 0.2); k.ball(0, 1.71, 0.115, 0.02, GOLD, 0.7, 1.7, 0.8); for (const s of [-1, 1]) k.ring(s * 0.115, 1.56, 0, 0.03, 0.007, GOLD, 0);
    k.box(h[1].x, h[1].y - 0.42, h[1].z + 0.01, 0.05, 0.78, 0.012, '#c9c4b8', 0.0); k.box(h[1].x, h[1].y - 0.0, h[1].z + 0.01, 0.14, 0.025, 0.03, GOLD); for (const s of [-1, 1]) k.ring(s * 0.265, 1.02, 0.03, 0.058, 0.012, GOLD, Math.PI / 2);
  },
  // Mansa Musa as the Catalan Atlas shows him: a gold crown, a wide robe, a gold nugget in one hand and a staff in the other.
  'mansa-musa'(k) {
    const h = body(k, { skin: SKINS.deep, robe: WHITE, hem: 0.36, sleeve: WHITE, longSleeve: true, arms: ['out', 'staff'], shoe: '#7a4a2a' });
    for (const s of [-1, 1]) k.box(s * 0.26, 1.02, 0.05, 0.2, 0.42, 0.22, WHITE, 0.2, 0, s * 0.15); k.box(0, 0.75, 0.2, 0.16, 0.9, 0.02, GOLD, -0.09); k.lathe([[0.36, 0.05], [0.366, 0.13]], GOLD, 1.12, 0.84); beard(k, '#1c1612', 0.05);
    k.cap(0, 1.64, -0.005, 0.127, WHITE, 0.5, 0.95, 1, 1.03, -0.2); k.lathe([[0.108, 0], [0.118, 0.07]], GOLD, 1, 1, 1.7); for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283; k.put(new THREE.ConeGeometry(0.022, 0.07, 6), GOLD, Math.sin(a) * 0.112, 1.8, Math.cos(a) * 0.112); }
    k.ball(h[0].x, h[0].y + 0.07, h[0].z, 0.055, GOLD, 1, 0.9, 1); staff(k, h[1], GOLD, 1.9, (x, y, z) => k.ball(x, y, z, 0.045, GOLD));
  },
  // A caravan guide of Petra: a long robe, a cloak and a headcloth held by a cord.
  'guide-arabia'(k) {
    const h = body(k, { skin: SKINS.tan, robe: '#e8dcc0', hem: 0.3, sleeve: '#e8dcc0', longSleeve: true, arms: ['down', 'staff'], shoe: '#7a4a2a' }); k.box(0, 0.86, -0.14, 0.46, 1.1, 0.04, '#8a5a34', 0.07); sash(k, '#047857'); beard(k, '#2a1d14', 0.06);
    k.cap(0, 1.63, -0.01, 0.135, WHITE, 0.52, 1, 1.02, 1.08, -0.2); k.lathe([[0.13, 0.3], [0.15, 0.1], [0.17, 0]], WHITE, 1, 0.55, 1.33); k.ring(0, 1.68, -0.005, 0.122, 0.012, '#047857', Math.PI / 2 - 0.2); staff(k, h[1], '#8a6a3a', 1.8);
  },
  // A harbour trader of Adulis: a white wrap with a coloured border, and a pair of scales for weighing.
  'guide-axum'(k) {
    const h = body(k, { skin: SKINS.deep, robe: WHITE, hem: 0.28, sleeve: WHITE, arms: ['hold', 'down'] }); drape(k, WHITE); k.lathe([[0.28, 0.05], [0.286, 0.13]], '#0369a1', 1.12, 0.84); k.box(-0.15, 0.48, -0.132, 0.2, 0.06, 0.04, '#0369a1', 0.06, 0, 0.05); hair(k, '#15110e'); beard(k, '#15110e', 0.03);
    k.cyl(h[0].x, h[0].y + 0.02, h[0].z, 0.006, 0.006, 0.16, BRONZE); k.box(h[0].x, h[0].y + 0.18, h[0].z, 0.26, 0.012, 0.012, BRONZE); for (const s of [-1, 1]) { k.cyl(h[0].x + s * 0.12, h[0].y + 0.06, h[0].z, 0.003, 0.003, 0.12, BRONZE, 0, 0, 0, 5); k.cyl(h[0].x + s * 0.12, h[0].y + 0.04, h[0].z, 0.03, 0.05, 0.02, BRONZE); }
  },
  // A brass caster of Benin: a wrapped cloth, strings of coral beads and a leather apron, holding a small cast head.
  'guide-benin'(k) {
    const h = body(k, { skin: SKINS.deep, robe: '#e6d6a4', hem: 0.26, top: SKINS.deep, arms: ['hold', 'hold'] }); sash(k, '#b23a2b'); k.box(0, 0.74, 0.17, 0.26, 0.5, 0.02, '#7a4a2a', -0.06); for (let i = 0; i < 3; i++) k.ring(0, 1.43 - i * 0.03, 0.005 + i * 0.012, 0.085 + i * 0.022, 0.011, '#c8323c', Math.PI / 2 - 0.3); hair(k, '#15110e'); k.ring(0, 1.67, 0, 0.115, 0.012, '#c8323c', Math.PI / 2 - 0.12);
    const x = (h[0].x + h[1].x) / 2, y = h[0].y + 0.03, z = h[0].z + 0.02; k.cyl(x, y, z, 0.04, 0.035, 0.05, BRONZE); k.ball(x, y + 0.1, z, 0.05, BRONZE, 0.9, 1.15, 1); k.cyl(x, y + 0.15, z, 0.04, 0.03, 0.04, BRONZE);
  }
};

// Build one figure, standing on the ground at the origin and facing +z.
export function figure(slug, seed = 1) {
  const b = new Batch(seed), k = kit(b); (WHO[slug] || WHO['guide-arabia'])(k);
  const m = b.mesh(); m.traverse(o => { o.castShadow = true; }); return m;
}
export const hasFigure = slug => !!WHO[slug];

// The Crossroads: pure terrain and walking model (no rendering). Used by the world and by the Node checks.
export const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (a, b, v) => { const t = clamp((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };

function hash(x, y) {
  let h = Math.imul(x, 374761393) + Math.imul(y, 668265263);
  h = (h ^ (h >>> 13)); h = Math.imul(h, 1274126177);
  return ((h ^ (h >>> 16)) >>> 0) / 4294967296;
}
export function noise(x, y) {
  const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi;
  const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
  return lerp(lerp(hash(xi, yi), hash(xi + 1, yi), u), lerp(hash(xi, yi + 1), hash(xi + 1, yi + 1), u), v);
}
export const fbm = (x, y) => noise(x, y) * 0.55 + noise(x * 2.1 + 9, y * 2.1 + 4) * 0.3 + noise(x * 4.3 + 2, y * 4.3 + 7) * 0.15;
export function rng(seed) { let s = seed >>> 0; return () => ((s = (Math.imul(s, 1664525) + 1013904223) >>> 0) / 4294967296); }

export const WORLD = { minX: -96, maxX: 96, minZ: -268, maxZ: 40, walk: { minX: -70, maxX: 70, minZ: -248, maxZ: 30 } };
export const START = { x: 0, z: 24, yaw: 0 };
export const riverZ = x => -62 + 7 * Math.sin(x * 0.05) + 3 * Math.sin(x * 0.021 + 1.3);
export const VOLCANO = { x: -76, z: -106, r: 36, h: 31 };
export const WALLS = [
  { z: -142, gap: 4.2, minX: -64, maxX: 64, name: 'City gate' },
  { z: -200, gap: 3.6, minX: -64, maxX: 64, name: 'Far wall' }
];
export const BRIDGE = { x: 1, z0: -71, z1: -53, half: 1.9, y: 1.75 };

// Each stop stands on a levelled pad. `id` matches a lesson slug's stop in data.js.
export const PADS = [
  { id: 'gate', x: 0, z: 0, r: 12, h: 6.2 },
  { id: 'dig', x: -34, z: -24, r: 10, h: 8.2 },
  { id: 'river', x: 3, z: -49, r: 6, h: 1.5 },
  { id: 'survey', x: 30, z: -38, r: 7, h: 3.6 },
  { id: 'nature', x: -30, z: -86, r: 11, h: 1.9 },
  { id: 'farms', x: 22, z: -100, r: 15, h: 1.9 },
  { id: 'market', x: 0, z: -122, r: 15, h: 3.2 },
  { id: 'caravan', x: 38, z: -126, r: 13, h: 3.2 },
  { id: 'palace', x: -32, z: -162, r: 14, h: 4.2 },
  { id: 'classes', x: 32, z: -168, r: 16, h: 3.6 },
  { id: 'wall', x: 0, z: -194, r: 9, h: 3.6 },
  { id: 'library', x: 0, z: -232, r: 12, h: 10.5 }
];
export const PAD = Object.fromEntries(PADS.map(p => [p.id, p]));
export const DIG_PIT = { x: -34, z: -26, half: 4.4, depth: 2.4 };

export const ROAD = [[0, 30], [0, 6], [-5, -14], [-3, -34], [1, -50], [1, -74], [-4, -90], [2, -106], [0, -122], [0, -142], [0, -170], [0, -200], [0, -218], [0, -232]];
export const SPURS = [
  [[-5, -14], [-20, -20], [-34, -24]], [[-1, -36], [14, -38], [30, -38]], [[-3, -86], [-18, -86], [-30, -86]],
  [[1, -102], [12, -100], [22, -100]], [[2, -124], [22, -126], [38, -126]], [[0, -160], [-16, -160], [-32, -162]], [[0, -166], [16, -168], [32, -168]]
];
function segDist(px, pz, a, b) {
  const dx = b[0] - a[0], dz = b[1] - a[1], l = dx * dx + dz * dz;
  const t = l ? clamp(((px - a[0]) * dx + (pz - a[1]) * dz) / l, 0, 1) : 0;
  return Math.hypot(px - a[0] - dx * t, pz - a[1] - dz * t);
}
export function roadDist(x, z) {
  let d = 1e9;
  for (let i = 0; i < ROAD.length - 1; i++) d = Math.min(d, segDist(x, z, ROAD[i], ROAD[i + 1]));
  for (const s of SPURS) for (let i = 0; i < s.length - 1; i++) d = Math.min(d, segDist(x, z, s[i], s[i + 1]) + 0.5);
  return d;
}

export function rawHeight(x, z) {
  const d = Math.abs(z - riverZ(x));
  // valley floor rising gently from the river, a plateau in the south, the city rise in the north
  let h = 0.45 + Math.min(d, 60) * 0.034;
  h += 5.2 * smooth(-38, -8, z);
  h += 1.7 * smooth(-110, -128, z);
  const ax = Math.abs(x);
  h += (fbm(x * 0.045 + 3, z * 0.045 + 11) - 0.5) * (0.5 + 3.2 * smooth(22, 64, ax)) * smooth(3, 16, d);
  h += (16 + 9 * fbm(x * 0.03, z * 0.03 + 40)) * smooth(60, 96, ax);
  h += 15 * smooth(-246, -268, z) + 12 * smooth(30, 40, z);
  // library hill
  h += 7.2 * Math.exp(-(((x) / 26) ** 2 + ((z + 232) / 20) ** 2));
  // dig mound
  h += 3.2 * Math.exp(-(((x + 34) / 17) ** 2 + ((z + 24) / 15) ** 2));
  // volcano
  const dv = Math.hypot(x - VOLCANO.x, z - VOLCANO.z);
  if (dv < VOLCANO.r) {
    const t = 1 - dv / VOLCANO.r;
    h += VOLCANO.h * Math.pow(t, 1.5) - 7 * smooth(6.5, 1.5, dv);
  }
  // river channel
  h -= 3.1 * Math.exp(-((d / 5.6) ** 2));
  return h;
}
export function heightAt(x, z) {
  let h = rawHeight(x, z);
  for (const p of PADS) {
    const d = Math.hypot(x - p.x, z - p.z);
    if (d < p.r + 7) h = lerp(h, p.h, smooth(p.r + 7, p.r, d));
  }
  const dx = Math.abs(x - DIG_PIT.x), dz = Math.abs(z - DIG_PIT.z);
  if (dx < DIG_PIT.half + 0.9 && dz < DIG_PIT.half + 0.9) {
    h -= DIG_PIT.depth * smooth(DIG_PIT.half + 0.9, DIG_PIT.half, dx) * smooth(DIG_PIT.half + 0.9, DIG_PIT.half, dz);
  }
  return h;
}
export function bridgeDeck(x, z) {
  if (Math.abs(x - BRIDGE.x) > BRIDGE.half) return -Infinity;
  return BRIDGE.y * smooth(BRIDGE.z0 - 4, BRIDGE.z0, z) * smooth(BRIDGE.z1 + 4, BRIDGE.z1, z) - 0.001;
}
export function walkHeight(x, z) {
  const t = heightAt(x, z), b = bridgeDeck(x, z);
  if (b > t && z > BRIDGE.z0 - 4 && z < BRIDGE.z1 + 4) return Math.max(t, b);
  return t;
}
// Solid things the walker cannot pass through. Stops add to this list as they build.
export const colliders = [];
export function canWalk(x, z) {
  const w = WORLD.walk;
  if (x < w.minX || x > w.maxX || z < w.minZ || z > w.maxZ) return false;
  for (const wall of WALLS) if (Math.abs(z - wall.z) < 1.5 && Math.abs(x) > wall.gap) return false;
  if (Math.hypot(x - VOLCANO.x, z - VOLCANO.z) < VOLCANO.r * 0.72) return false;
  const dx = Math.abs(x - DIG_PIT.x), dz = Math.abs(z - DIG_PIT.z);
  if (dx < DIG_PIT.half + 0.5 && dz < DIG_PIT.half + 0.5) return false;
  for (const c of colliders) if ((x - c.x) ** 2 + (z - c.z) ** 2 < c.r * c.r) return false;
  return true;
}
// Scaled map coordinates for the surveyor stop: the pillar stands at 30 N, 31 E (about where Giza is).
export const DEG = 20; // metres of walking for one degree (the real Earth: about 111 km)
export const latOf = z => 30 + (PAD.survey.z - z) / DEG;
export const lonOf = x => 31 + (x - PAD.survey.x) / DEG;

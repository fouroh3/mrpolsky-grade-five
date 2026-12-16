// Building kit for the Crossroads: merged low-poly batches, an instanced crowd, sign textures and screen labels.
import * as THREE from './vendor/three.module.min.js';
import { rng, lerp } from './terrain.js';
export { THREE };

const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _e = new THREE.Euler(), _p = new THREE.Vector3(), _s = new THREE.Vector3(), _c = new THREE.Color(), _n = new THREE.Vector3(), _nm = new THREE.Matrix3(), _hsl = {};
const GEO = {};
const geo = (key, make) => { if (!GEO[key]) { const g = make(); GEO[key] = g.index ? g.toNonIndexed() : g; } return GEO[key]; };
const up = g => { g.translate(0, 0.5, 0); return g; };

export const C = {
  mud: '#c9a06a', mudDark: '#a87e4c', mudLight: '#dcbb86', lime: '#eadfc6', limeDark: '#cfc2a3', sand: '#e3c88f', stone: '#a39c8d', stoneDark: '#7d776b',
  lapis: '#2c5aa0', turq: '#2a9d8f', terra: '#b9583a', red: '#a53a2b', gold: '#e0a83c', cedar: '#7b4a2a', wood: '#9a6a3c', woodDark: '#6a4424',
  palm: '#4c7c36', palmDark: '#3a6229', reed: '#7f9a48', linen: '#f2e9d3', white: '#f7f2e6', black: '#2a2622', straw: '#d8b65a', grain: '#e2bf5b',
  water: '#3f8fb0', clay: '#b56f45', purple: '#6d3f8a', ash: '#8b8782', lava: '#ff6a1f', leafDry: '#a89a52', silt: '#4a3524', crop: '#5f9a3a'
};

export const MAT = {
  solid: new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.86, metalness: 0, envMapIntensity: 0.55 }),
  lite: new THREE.MeshLambertMaterial({ vertexColors: true }),
  metal: new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.3, metalness: 0.85, envMapIntensity: 1.25 }),
  gloss: new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.32, metalness: 0.05, envMapIntensity: 0.95 }),
  glass: new THREE.MeshStandardMaterial({ color: '#dff1f5', roughness: 0.04, metalness: 0.1, transparent: true, opacity: 0.16, envMapIntensity: 1.6, depthWrite: false }),
  glow: c => new THREE.MeshBasicMaterial({ color: c }),
  gold: new THREE.MeshStandardMaterial({ color: '#f0bb45', metalness: 0.3, roughness: 0.38, emissive: '#6a4206', emissiveIntensity: 0.55 }),
};

// Drawn masonry for the matte materials: stone blocks, bricks, roof tiles and planks, with a little grain everywhere.
// Real photographed surfaces (CC0 from Poly Haven, see tex/CREDITS.txt) give each pattern its detail. The vertex colour is still the
// building's own colour, so the palette stays ours; the photo adds the blocks, cracks, tile and grain.
export const PHOTO = { value: 1 };
const white = new THREE.DataTexture(new Uint8Array([255, 255, 255, 255]), 1, 1); white.needsUpdate = true;
const MT = { tS: { value: white }, tB: { value: white }, tT: { value: white }, tP: { value: white } };
export const TERRAIN_TEX = { value: white };
{ const L = new THREE.TextureLoader(), at = (name, u) => L.load(new URL(`./tex/${name}.jpg`, import.meta.url).href, t => { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; t.generateMipmaps = true; u.value = t; });
  at('stone', MT.tS); at('brick', MT.tB); at('tile', MT.tT); at('plank', MT.tP); at('sand', TERRAIN_TEX); }
function masonry(mat) {
  mat.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, MT, { uPhoto: PHOTO });
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec3 tuv; varying vec3 vTuv;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvTuv = tuv;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 vTuv; float mHgt = 0.; uniform sampler2D tS, tB, tT, tP; uniform float uPhoto;
float mh(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float mn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(mh(i), mh(i + vec2(1., 0.)), f.x), mix(mh(i + vec2(0., 1.)), mh(i + 1.), f.x), f.y); }
float mf(vec2 p){ return mn(p) * .5 + mn(p * 2.03 + 7.1) * .3 + mn(p * 4.1 + 3.7) * .2; }`).replace('#include <color_fragment>', `#include <color_fragment>
{ float raw = floor(vTuv.z + .5), top = step(9.5, raw), id = raw - 10. * top; vec2 q = vTuv.xy; float w = max(fwidth(q.x), fwidth(q.y)), near = smoothstep(.5, .1, w);
  float grain = mf(q * 9.), blot = mf(q * .55 + id * 3.), m = 1.; vec3 tone = vec3(1.);
  if (id > .5) {
    if (uPhoto > .5) { vec3 t, avg; vec2 uv;
      if (id < 1.5) { uv = q / 3.4; t = texture2D(tS, uv).rgb; avg = vec3(.377, .289, .176); }
      else if (id < 2.5) { uv = q / 2.6; t = texture2D(tB, uv).rgb; avg = vec3(.228, .134, .063); }
      else if (id < 3.5) { uv = q / 1.5; t = texture2D(tT, uv).rgb; avg = vec3(.311, .086, .027); }
      else { uv = q / 2.4; t = texture2D(tP, uv).rgb; avg = vec3(.121, .075, .045); }
      float tl = dot(t, vec3(.3, .6, .1)), al = dot(avg, vec3(.3, .6, .1));
      vec3 det = clamp(mix(vec3(tl / al), t / avg, .45), .25, 2.2);
      m = 1.; tone = mix(vec3(1.), det, .92); mHgt = (tl / al - 1.) * .012 * near;
    } else {
    vec2 s = id < 1.5 ? vec2(1.1, .55) : id < 2.5 ? vec2(.5, .21) : id < 3.5 ? vec2(.36, .52) : vec2(3.6, .3);
    vec2 g = q / s; float row = floor(g.y); g.x += id > 3.5 ? mh(vec2(row, 3.)) : .5 * mod(row, 2.); vec2 c = floor(g), f = fract(g); float tint = mh(c + id * 17.), tint2 = mh(c * 1.7 + 5.);
    vec2 e = min(f, 1. - f) * s; float edge = min(e.x, e.y) + (mn(q * 14.) - .5) * .03, line = smoothstep(0., .035 + w, edge);
    if (id > 2.5 && id < 3.5) { m = (.7 + .38 * f.y) * (.86 + .28 * tint) * mix(.6, 1., smoothstep(0., .03 + w, e.x)); mHgt = .03 * f.y; }
    else { m = mix(id > 3.5 ? .7 : .55, 1., line) * (.82 + .36 * tint); mHgt = .022 * line; }
    tone = mix(vec3(1.), vec3(1.06, 1., .9) + (tint2 - .5) * vec3(.1, .02, -.08), .7);
    float chip = smoothstep(.62, .8, mn(q * 5.3 + c)) * smoothstep(.12, .0, edge); m += .12 * chip; }
    if (top < .5) { float streak = mf(vec2(q.x * 2.6, q.y * .22)); m *= 1. - .22 * smoothstep(.5, .85, streak);
      m *= 1. - .3 * exp(-max(q.y, 0.) * 2.2) * (.6 + .8 * blot); tone *= mix(vec3(.9, .86, .74), vec3(1.), smoothstep(0., .9, q.y)); }
    m = mix(.9, m, near); mHgt *= near; }
  else if (top < .5 && w < .2) m *= 1. - .12 * exp(-max(q.y, 0.) * 3.);
  diffuseColor.rgb *= tone * m * (.8 + .26 * blot) * (.9 + .2 * grain); }`).replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
{ vec3 sx = dFdx(-vViewPosition), sy = dFdy(-vViewPosition), r1 = cross(sy, normal), r2 = cross(normal, sx); float det = dot(sx, r1);
  vec3 grad = sign(det) * (dFdx(mHgt) * r1 + dFdy(mHgt) * r2); normal = normalize(abs(det) * normal - 1.6 * grad); }`);
  };
  return mat;
}
masonry(MAT.solid); masonry(MAT.lite);

// Colours that are drawn as polished metal, and as glazed tile, lacquer or polished marble.
const METAL = new Set(['#e0a83c', '#f0bb45', '#b98a3a', '#d9a441', '#ffe08a', '#c8862a', '#b9772e']);
const GLOSS = new Set(['#2c5aa0', '#2a9d8f', '#f2ede0', '#f7f2e6', '#a53a2b', '#c8323c', '#047857', '#6d28d9', '#1f6f4a', '#e4dccb']);
// A Batch merges many simple coloured shapes into a few meshes: matte, metal and gloss.
export class Batch {
  constructor(seed = 7) { this.buf = [0, 1, 2].map(() => ({ pos: [], col: [], nor: [], tuv: [] })); this.rand = rng(seed); this.tk = 0; }
  add(g, x, y, z, sx, sy, sz, color, rx = 0, ry = 0, rz = 0, vary = 0.06) {
    _m.compose(_p.set(x, y, z), _q.setFromEuler(_e.set(rx, ry, rz, 'YXZ')), _s.set(sx, sy, sz));
    const a = g.attributes.position.array, nn = g.attributes.normal.array; _nm.getNormalMatrix(_m); _c.set(color);
    const k = 1 + (this.rand() - 0.5) * 2 * vary, r = _c.r * k, gg = _c.g * k, b = _c.b * k, B = this.buf[typeof color === 'string' ? (METAL.has(color) ? 1 : GLOSS.has(color) ? 2 : 0) : 0];
    // Masonry: big walls, floors and roofs get a drawn pattern (1 cut stone, 2 brick, 3 roof tile, 4 planks), chosen by colour.
    let id = 0; const tk = this.tk; this.tk = 0;
    if (B === this.buf[0]) {
      if (tk && Math.max(sx, sy, sz) >= 1.7 && sx * sy * sz > 0.5) { _c.getHSL(_hsl); const { h, s: sa, l } = _hsl;
        if (tk === 2) id = (h < 0.11 || h > 0.95) && sa > 0.2 ? 3 : l > 0.35 && sa < 0.5 ? 1 : 0;
        else if (sa < 0.3 && l > 0.3 && l < 0.93) id = 1;
        else if (h > 0.07 && h < 0.17 && l > 0.62 && sa < 0.72) id = 1;
        else if (h > 0.01 && h < 0.13 && sa > 0.22 && sa < 0.8 && l > 0.42 && l <= 0.7) id = 2;
        else if (h > 0.03 && h < 0.12 && l > 0.18 && l <= 0.42) id = 4; }
      const ox = (x * 0.731 + z * 0.377) % 1.1, oy = 0;
      for (let t = 0; t < a.length; t += 9) { // one flat face normal per triangle, so slanted faces (pyramids, roofs) are not smeared
        const p = [0, 3, 6].map(o => [a[t + o] * sx, a[t + o + 1] * sy, a[t + o + 2] * sz]), e1 = [p[1][0] - p[0][0], p[1][1] - p[0][1], p[1][2] - p[0][2]], e2 = [p[2][0] - p[0][0], p[2][1] - p[0][1], p[2][2] - p[0][2]];
        let nx = e1[1] * e2[2] - e1[2] * e2[1], ny = e1[2] * e2[0] - e1[0] * e2[2], nz = e1[0] * e2[1] - e1[1] * e2[0]; const nl = Math.hypot(nx, ny, nz) || 1; nx /= nl; ny /= nl; nz /= nl;
        for (const [lx, ly, lz] of p) { if (Math.abs(ny) > 0.8) B.tuv.push(lx + ox, lz + ox * 0.7, id + 10); else { const h = Math.hypot(nx, nz) || 1, u = (-nz * lx + nx * lz) / h; B.tuv.push(u + ox, ly / Math.max(0.35, Math.sqrt(1 - ny * ny)) + oy, id); } } }
    }
    for (let i = 0; i < a.length; i += 3) { _p.set(a[i], a[i + 1], a[i + 2]).applyMatrix4(_m); B.pos.push(_p.x, _p.y, _p.z); B.col.push(r, gg, b); _n.set(nn[i], nn[i + 1], nn[i + 2]).applyMatrix3(_nm).normalize(); B.nor.push(_n.x, _n.y, _n.z); }
    return this;
  }
  // y is always the BASE of the shape (except ball, which is centred)
  box(x, y, z, w, h, d, color, ry = 0, rx = 0, rz = 0) { this.tk = 1; return this.add(geo('box', () => up(new THREE.BoxGeometry(1, 1, 1))), x, y, z, w, h, d, color, rx, ry, rz); }
  cyl(x, y, z, r, h, color, seg = 10, top = 1, ry = 0, rx = 0, rz = 0) { return this.add(geo('cyl' + seg + '_' + top, () => up(new THREE.CylinderGeometry(top, 1, 1, seg))), x, y, z, r, h, r, color, rx, ry, rz); }
  cone(x, y, z, r, h, color, seg = 8, ry = 0) { this.tk = seg === 4 ? 1 : 0; return this.add(geo('cone' + seg, () => up(new THREE.CylinderGeometry(0, 1, 1, seg))), x, y, z, r, h, r, color, 0, ry, 0); }
  ball(x, y, z, r, color, sy = 1, detail = 1) { return this.add(geo('ico' + detail, () => new THREE.IcosahedronGeometry(1, detail)), x, y, z, r, r * sy, r, color); }
  dome(x, y, z, r, h, color) { return this.add(geo('dome', () => new THREE.SphereGeometry(1, 10, 5, 0, Math.PI * 2, 0, Math.PI / 2)), x, y, z, r, h, r, color); }
  arch(x, y, z, r, color, ry = 0, depth = 1, thick = 1) { // half ring standing up; opening faces local z
    return this.add(geo('arch', () => new THREE.TorusGeometry(1, 0.16, 4, 9, Math.PI)), x, y, z, r, r, depth, color, 0, ry, 0);
  }
  prism(x, y, z, w, h, d, color, ry = 0) { // triangular roof prism, ridge along local x
    this.tk = 2; return this.add(geo('prism', () => { const sh = new THREE.Shape(); sh.moveTo(-0.5, 0); sh.lineTo(0.5, 0); sh.lineTo(0, 1); sh.closePath(); const g = new THREE.ExtrudeGeometry(sh, { depth: 1, bevelEnabled: false }); g.translate(0, 0, -0.5); g.rotateY(Math.PI / 2); return g; }), x, y, z, w, h, d, color, 0, ry, 0);
  }
  mesh(material = MAT.solid, shadow = true) {
    const make = (list, mat) => {
      const g = new THREE.BufferGeometry(), cat = k => { const n = list.reduce((a, B) => a + B[k].length, 0), out = new Float32Array(n); let o = 0; for (const B of list) { out.set(B[k], o); o += B[k].length; } return out; };
      g.setAttribute('position', new THREE.BufferAttribute(cat('pos'), 3)); g.setAttribute('color', new THREE.BufferAttribute(cat('col'), 3)); g.setAttribute('normal', new THREE.BufferAttribute(cat('nor'), 3)); if (list.every(B => B.tuv.length === B.pos.length)) g.setAttribute('tuv', new THREE.BufferAttribute(cat('tuv'), 3)); g.computeBoundingSphere();
      const m = new THREE.Mesh(g, mat); m.castShadow = shadow; m.receiveShadow = true; return m;
    };
    const B = this.buf; let out;
    if (material !== MAT.solid) out = make(B, material);
    else { const parts = [[B[0], MAT.solid], [B[1], MAT.metal], [B[2], MAT.gloss]].filter(p => p[0].pos.length); if (!parts.length) parts.push([B[0], MAT.solid]); out = make([parts[0][0]], parts[0][1]); for (const p of parts.slice(1)) out.add(make([p[0]], p[1])); }
    this.buf = [0, 1, 2].map(() => ({ pos: [], col: [], nor: [], tuv: [] }));
    return out;
  }
}

// Small props reused by several stops -------------------------------------------------------------
export function palm(b, x, y, z, h = 6, lean = 0.12, seed = 1) {
  const r = rng(seed * 977 + 13); const a = r() * 6.28; let px = x, pz = z;
  for (let i = 0; i < 5; i++) { const t = i / 5; b.cyl(px, y + h * t, pz, 0.22 - t * 0.07, h / 5 + 0.08, i % 2 ? '#8a6a45' : '#7a5b3a', 6, 0.86); px += Math.cos(a) * lean * (i + 1) * 0.35; pz += Math.sin(a) * lean * (i + 1) * 0.35; }
  for (let i = 0; i < 8; i++) { const f = i / 8 * 6.283 + r(); const droop = 0.5 + r() * 0.3; b.add(geo('frond', () => { const g = new THREE.ConeGeometry(0.5, 1, 4); g.rotateX(Math.PI / 2); g.translate(0, 0, 0.5); g.scale(1, 0.12, 1); return g; }), px, y + h + 0.05, pz, 0.9, 1, 2.6 + r(), i % 2 ? C.palm : C.palmDark, droop, f, 0, 0.1); }
  b.ball(px, y + h - 0.05, pz, 0.28, '#6b4a2c');
}
export function tree(b, x, y, z, s = 1, color = '#5b7f3a') { b.cyl(x, y, z, 0.2 * s, 1.6 * s, '#6f5236', 6, 0.7); b.ball(x, y + 2.4 * s, z, 1.3 * s, color, 0.85); b.ball(x + 0.6 * s, y + 2.0 * s, z + 0.3 * s, 0.9 * s, color, 0.8); }
export function cypress(b, x, y, z, s = 1) { b.cyl(x, y, z, 0.14 * s, 0.7 * s, '#5c4630', 5); b.cone(x, y + 0.5 * s, z, 0.75 * s, 5.2 * s, '#2f5a3a', 7); }
export function rock(b, x, y, z, s = 1, color = '#9b907c') { b.add(geo('ico0', () => new THREE.IcosahedronGeometry(1, 0)), x, y + s * 0.3, z, s, s * 0.62, s * 0.85, color, 0.3, x * 1.7, 0.2, 0.1); }
export function house(b, x, y, z, w, h, d, ry = 0, color = C.mud, opts = {}) {
  b.box(x, y, z, w, h, d, color, ry);
  b.box(x, y + h, z, w + 0.16, 0.22, d + 0.16, C.mudDark, ry); // parapet
  const sn = Math.sin(ry), cs = Math.cos(ry), fz = d / 2 + 0.01;
  b.box(x + sn * fz, y, z + cs * fz, Math.min(0.9, w * 0.3), Math.min(1.7, h * 0.6), 0.08, '#3d2c1c', ry); // door
  if (h > 2.4 && w > 2.6) for (const s of [-1, 1]) b.box(x + sn * fz + cs * s * w * 0.3, y + h * 0.62, z + cs * fz - sn * s * w * 0.3, 0.42, 0.5, 0.08, '#3a2b1e', ry);
  if (opts.awning) { b.box(x + sn * (fz + 0.8), y + h * 0.72, z + cs * (fz + 0.8), w * 0.9, 0.07, 1.6, opts.awning, ry, 0.18, 0); }
  if (opts.beams) for (let i = -1; i <= 1; i++) b.cyl(x + sn * fz + cs * i * w * 0.3, y + h - 0.35, z + cs * fz - sn * i * w * 0.3, 0.07, 0.5, C.woodDark, 5, 1, ry, Math.PI / 2);
  if (opts.roofJars) { b.cyl(x - w * 0.25, y + h + 0.22, z - d * 0.2, 0.22, 0.5, C.clay, 7, 0.6); }
}
export function column(b, x, y, z, h = 5, r = 0.36, color = C.lime) { b.box(x, y, z, r * 2.6, 0.25, r * 2.6, color); b.cyl(x, y + 0.25, z, r, h - 0.6, color, 10, 0.86); b.box(x, y + h - 0.35, z, r * 2.7, 0.35, r * 2.7, color); }
export function pot(b, x, y, z, s = 1, color = C.clay) { b.cyl(x, y, z, 0.2 * s, 0.25 * s, color, 8, 1.6); b.cyl(x, y + 0.25 * s, z, 0.32 * s, 0.3 * s, color, 8, 0.6); b.cyl(x, y + 0.55 * s, z, 0.14 * s, 0.14 * s, color, 8, 1.3); }
export function sack(b, x, y, z, s = 1, color = '#c9b58a') { b.ball(x, y + 0.28 * s, z, 0.34 * s, color, 0.85, 1); b.cone(x, y + 0.5 * s, z, 0.1 * s, 0.18 * s, color, 5); }
export function stall(b, x, y, z, ry, cloth, goods = C.clay) {
  const sn = Math.sin(ry), cs = Math.cos(ry), P = (lx, lz) => [x + cs * lx + sn * lz, z - sn * lx + cs * lz];
  for (const [lx, lz] of [[-1.4, -0.9], [1.4, -0.9], [-1.4, 0.9], [1.4, 0.9]]) { const [px, pz] = P(lx, lz); b.cyl(px, y, pz, 0.07, lz < 0 ? 2.5 : 2.1, C.woodDark, 5); }
  b.box(x, y + 2.25, z, 3.3, 0.08, 2.3, cloth, ry, 0.19, 0);
  for (let i = -1; i <= 1; i++) { const [px, pz] = P(i * 1.1, 1.18); b.box(px, y + 1.86, pz, 1.05, 0.22, 0.04, i ? cloth : C.linen, ry); }
  { const [px, pz] = P(0, 0.35); b.box(px, y, pz, 2.9, 0.85, 0.9, C.wood, ry); }
  for (let i = -1; i <= 1; i++) { const [px, pz] = P(i * 0.9, 0.35); if (goods === 'fruit') { b.ball(px, y + 1.0, pz, 0.2, ['#c84b31', '#e0a030', '#7a9a3a'][i + 1]); b.ball(px + 0.25, y + 0.98, pz + 0.1, 0.17, '#d8742c'); } else if (goods === 'cloth') b.box(px, y + 0.85, pz, 0.6, 0.12 + 0.08 * (i + 1), 0.5, [C.lapis, C.red, C.gold][i + 1], ry + 0.2 * i); else if (goods === 'bread') { b.ball(px, y + 0.95, pz, 0.24, '#d6a35c', 0.5); } else pot(b, px, y + 0.85, pz, 0.8, goods); }
}

// A crowd drawn with three instanced meshes (bodies, heads, head cloths).
const HAIR = ['#2a1d14', '#1c1612', '#3b2a1c', '#4a3524', '#15110e'];
const SKIN = ['#c68e60', '#a56f45', '#8a5a36', '#d6a67a', '#6f4728', '#b98052'];
export class People {
  constructor(parent, cap = 220) {
    const part = (g, x, y, z, rz = 0, rx = 0) => { g.rotateX(rx); g.rotateZ(rz); g.translate(x, y, z); return g.index ? g.toNonIndexed() : g; };
    const merge = list => { const n = list.reduce((a, g) => a + g.attributes.position.count, 0), pos = new Float32Array(n * 3), nor = new Float32Array(n * 3); let o = 0; for (const g of list) { pos.set(g.attributes.position.array, o); nor.set(g.attributes.normal.array, o); o += g.attributes.position.array.length; } const m = new THREE.BufferGeometry(); m.setAttribute('position', new THREE.BufferAttribute(pos, 3)); m.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); return m; };
    // robe, shoulders and sleeves share the clothing colour; head, neck and forearms share the skin colour
    const body = merge([part(new THREE.CylinderGeometry(0.17, 0.29, 0.98, 9), 0, 0.49, 0), part(new THREE.CylinderGeometry(0.13, 0.21, 0.36, 9), 0, 1.15, 0), part(new THREE.SphereGeometry(0.2, 9, 5), 0, 1.2, 0),
      part(new THREE.CylinderGeometry(0.062, 0.075, 0.42, 5), -0.25, 1.06, 0.02, -0.28), part(new THREE.CylinderGeometry(0.062, 0.075, 0.42, 5), 0.25, 1.06, 0.02, 0.28)]);
    const head = merge([part(new THREE.SphereGeometry(0.135, 10, 7).scale(0.94, 1.08, 1), 0, 1.5, 0), part(new THREE.ConeGeometry(0.02, 0.06, 6), 0, 1.49, 0.128, 0, 0.6), part(new THREE.CylinderGeometry(0.055, 0.06, 0.1, 6), 0, 1.36, 0),
      part(new THREE.CylinderGeometry(0.045, 0.052, 0.34, 5), -0.33, 0.74, 0.08, -0.12, -0.35), part(new THREE.CylinderGeometry(0.045, 0.052, 0.34, 5), 0.33, 0.74, 0.08, 0.12, -0.35)]);
    const hat = merge([part(new THREE.SphereGeometry(0.148, 10, 5, 0, Math.PI * 2, 0, Math.PI * 0.5), 0, 1.515, -0.02, 0, -0.5)]);
    const mk = g => { const m = new THREE.InstancedMesh(g, new THREE.MeshLambertMaterial(), cap); m.castShadow = true; m.frustumCulled = false; m.count = 0; parent.add(m); return m; };
    this.body = mk(body); this.head = mk(head); this.hat = mk(hat);  this.list = []; this.cap = cap; this.r = rng(99); this.dirty = true;
  }
  add(o) {
    if (this.list.length >= this.cap) return null;
    const p = Object.assign({ x: 0, z: 0, y: null, ry: 0, color: C.linen, skin: SKIN[Math.floor(this.r() * SKIN.length)], hair: HAIR[Math.floor(this.r() * HAIR.length)], hat: null, scale: 0.95 + this.r() * 0.15, show: 1, shown: 1, phase: this.r() * 6.28, path: null, speed: 1, u: this.r() * 100, sway: 0.5, bow: 0 }, o);
    p.i = this.list.length; this.list.push(p); this.body.count = this.head.count = this.hat.count = this.list.length;
    this.paint(p); return p;
  }
  paint(p) { this.body.setColorAt(p.i, _c.set(p.color)); this.head.setColorAt(p.i, _c.set(p.skin)); this.hat.setColorAt(p.i, _c.set(p.hat || p.hair)); this.dirty = true; }
  update(t, dt, groundAt, still) {
    for (const p of this.list) {
      p.shown = lerp(p.shown, p.show, Math.min(1, dt * 5));
      if (p.shown < 0.01 && p.show === 0) { _m.makeScale(0, 0, 0); this.body.setMatrixAt(p.i, _m); this.head.setMatrixAt(p.i, _m); this.hat.setMatrixAt(p.i, _m); continue; }
      let bob = 0;
      if (p.path && !still) {
        p.u += dt * p.speed; const n = p.path.length, total = p.loop === false ? n - 1 : n; let u = p.u % total; if (u < 0) u += total;
        const i = Math.floor(u), f = u - i, a = p.path[i % n], b = p.path[(i + 1) % n];
        p.x = lerp(a[0], b[0], f); p.z = lerp(a[1], b[1], f); p.ry = Math.atan2(b[0] - a[0], b[1] - a[1]); bob = Math.abs(Math.sin(t * 7 * Math.max(0.6, p.speed * 3) + p.phase)) * 0.06;
      }
      const y = (p.y ?? groundAt(p.x, p.z)) + bob, s = p.scale * p.shown;
      const lean = still ? 0 : Math.sin(t * 1.3 + p.phase) * 0.03 * p.sway;
      _m.compose(_p.set(p.x, y, p.z), _q.setFromEuler(_e.set(p.bow * 0.5 + lean, p.ry, lean)), _s.set(s, s, s));
      this.body.setMatrixAt(p.i, _m); this.head.setMatrixAt(p.i, _m);
      this.hat.setMatrixAt(p.i, _m);
    }
    for (const m of [this.body, this.head, this.hat]) { m.instanceMatrix.needsUpdate = true; if (this.dirty && m.instanceColor) m.instanceColor.needsUpdate = true; }
    this.dirty = false;
  }
}

// Carved or painted signs, drawn on a canvas.
export function signTexture(text, o = {}) {
  const w = o.w || 512, h = o.h || 160, c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d');
  g.fillStyle = o.bg || '#eadfc6'; g.fillRect(0, 0, w, h);
  if (o.band) { g.fillStyle = o.band; g.fillRect(0, 0, w, 14); g.fillRect(0, h - 14, w, 14); }
  g.fillStyle = o.fg || '#3b2c1c'; g.textAlign = 'center'; g.textBaseline = 'middle';
  const lines = String(text).split('\n'); let size = o.size || 76;
  do { g.font = `700 ${size}px "DM Sans", "Trebuchet MS", Arial, sans-serif`; size -= 3; } while (Math.max(...lines.map(l => g.measureText(l).width)) > w - 48 && size > 18);
  lines.forEach((l, i) => g.fillText(l, w / 2, h / 2 + (i - (lines.length - 1) / 2) * size * 1.18 + 2));
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}
export function sign(text, w, h, o = {}) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshLambertMaterial({ map: signTexture(text, Object.assign({ w: 512, h: Math.round(512 * h / w) }, o)), side: o.double ? THREE.DoubleSide : THREE.FrontSide }));
  return m;
}
export function softTexture(inner = 'rgba(255,220,150,.9)', outer = 'rgba(255,200,120,0)') {
  const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d'); const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  gr.addColorStop(0, inner); gr.addColorStop(1, outer); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c);
}

// Screen-space labels that follow points in the world.
export class Labels {
  constructor(host, camera) { this.host = host; this.camera = camera; this.items = []; this.v = new THREE.Vector3(); }
  add(pos, text, cls = 'chip', opts = {}) {
    const el = document.createElement(opts.button ? 'button' : 'div'); el.className = 'wl ' + cls; if (opts.button) el.type = 'button';
    if (opts.html) el.innerHTML = text; else el.textContent = text; el.hidden = true; this.host.append(el);
    const it = Object.assign({ pos, el, show: true, max: 60, min: 0 }, opts); this.items.push(it); return it;
  }
  update(w, h) {
    // Nearest labels win. A label that would sit on top of a nearer one is hidden, so names never pile up.
    const cam = this.camera, live = this.live || (this.live = []); live.length = 0;
    for (const it of this.items) {
      let vis = it.show;
      if (vis) {
        const d = cam.position.distanceTo(it.pos); vis = d < it.max && d >= it.min;
        if (vis) { this.v.copy(it.pos).project(cam); vis = this.v.z < 1 && Math.abs(this.v.x) < 1.15 && Math.abs(this.v.y) < 1.15; if (vis) { it.sx = (this.v.x * 0.5 + 0.5) * w; it.sy = (-this.v.y * 0.5 + 0.5) * h; it.d = d - (it.on ? 4 : 0) - (it.button ? 6 : 0); live.push(it); } }
      }
      if (!vis) { it.on = false; if (!it.el.hidden) it.el.hidden = true; }
    }
    live.sort((a, b) => a.d - b.d); const placed = this.placed || (this.placed = []); placed.length = 0;
    for (const it of live) {
      if (!it.fw) { it.fw = (it.el.textContent.length * 7.4 + 30) / 2; it.bh = 30; } it.bw = it.el.classList.contains('far') ? 17 : it.fw;
      let ok = true; for (const p of placed) if (Math.abs(p.sx - it.sx) < p.bw + it.bw + 6 && Math.abs((p.sy - p.bh / 2) - (it.sy - it.bh / 2)) < (p.bh + it.bh) / 2 + 4) { ok = false; break; }
      it.on = ok; if (ok) { placed.push(it); it.el.style.transform = `translate(${it.sx.toFixed(1)}px,${it.sy.toFixed(1)}px) translate(-50%,-100%)`; if (it.fade) it.el.style.opacity = Math.max(0.35, Math.min(1, 1.25 - it.d / it.max)).toFixed(2); }
      if (it.el.hidden === ok) it.el.hidden = !ok;
    }
  }
}

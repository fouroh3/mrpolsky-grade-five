// The Food Journey: the tube you travel through and everything that happens inside it.
import { THREE, clamp, lerp, smooth } from '../shared/walk.js';
import { sstep, fbm, mergeGeos, tint, softTexture } from '../shared/kit.js';
import { ORGANS, controlPoints, organStartIndex, organAt, radiusAt, chew, mush, nutrientsLeft, waterLeft } from './model.js';

// ---- the route: one smooth curve, with each organ's start measured along it --------------------------------
const pts = controlPoints().map(a => new THREE.Vector3(...a));
export const curve = new THREE.CatmullRomCurve3(pts, false, 'centripetal');
export const LENGTH = curve.getLength();
const lens = curve.getLengths((pts.length - 1) * 40);
export const BOUNDS = organStartIndex().map(i => i === 0 ? 0 : lens[i * 40] / LENGTH);
export const ARC = BOUNDS.map(b => b * LENGTH);   // distance along the route where each organ starts (world units)
const RING = 0.3, RINGS = Math.ceil(LENGTH / RING), SIDES = 34;

// ring centres and frames (parallel transport so the tube never twists)
const C = [], T = [], N = [], B = [];
{
  for (let i = 0; i <= RINGS; i++) { const u = i / RINGS; C.push(curve.getPointAt(u)); }
  for (let i = 0; i <= RINGS; i++) { const a = C[Math.max(0, i - 1)], b = C[Math.min(RINGS, i + 1)]; T.push(b.clone().sub(a).normalize()); }
  let n = new THREE.Vector3(1, 0, 0); if (Math.abs(T[0].x) > 0.9) n.set(0, 1, 0); n.addScaledVector(T[0], -n.dot(T[0])).normalize();
  for (let i = 0; i <= RINGS; i++) { n = n.clone().addScaledVector(T[i], -n.dot(T[i])).normalize(); N.push(n.clone()); B.push(new THREE.Vector3().crossVectors(T[i], n).normalize()); }
}
export const frameAt = arc => { const f = clamp(arc / LENGTH * RINGS, 0, RINGS - 0.001), i = Math.floor(f), t = f - i; return { p: C[i].clone().lerp(C[i + 1], t), t: T[i].clone().lerp(T[i + 1], t).normalize(), n: N[i].clone().lerp(N[i + 1], t).normalize(), b: B[i].clone().lerp(B[i + 1], t).normalize() }; };
export const uOf = arc => clamp(arc / LENGTH, 0, 1);
export const radiusOfArc = arc => radiusAt(uOf(arc), BOUNDS);
export const stageAt = arc => organAt(uOf(arc), BOUNDS);

const COL = ORGANS.map((o, k) => new THREE.Color(['#d96a80', '#e98b79', '#d9735f', '#eaa08b', '#b8695a'][k]));
const w = (u, k) => { const a = BOUNDS[k], b = k + 1 < ORGANS.length ? BOUNDS[k + 1] : 1.01, e = 0.02; return sstep(a - e, a + e * 0.5, u) * (1 - sstep(b - e, b + e * 0.5, u)); };

export function buildTube(ctx) {
  const { scene, quality } = ctx;
  scene.background = new THREE.Color('#1c070d'); scene.fog = new THREE.FogExp2('#2a0b13', 0.05);
  scene.add(new THREE.AmbientLight('#8a4a5a', 0.55));
  const lamp = new THREE.PointLight('#ffe2c4', 55, 26, 1.5); scene.add(lamp);
  const lamp2 = new THREE.PointLight('#ff9a7a', 14, 40, 1.2); scene.add(lamp2);

  // the wall
  const nV = (RINGS + 1) * SIDES, pos = new Float32Array(nV * 3), col = new Float32Array(nV * 3), rStatic = new Float32Array(nV), dir = new Float32Array(nV * 3), idx = [];
  const c = new THREE.Color(), tmp = new THREE.Vector3();
  for (let i = 0; i <= RINGS; i++) {
    const u = i / RINGS, arc = u * LENGTH, r0 = radiusAt(u, BOUNDS), wm = w(u, 0), wp = w(u, 1), ws = w(u, 2), wi = w(u, 3), wl = w(u, 4);
    for (let j = 0; j < SIDES; j++) {
      const th = j / SIDES * Math.PI * 2, ct = Math.cos(th), st = Math.sin(th), k = i * SIDES + j;
      tmp.copy(N[i]).multiplyScalar(ct).addScaledVector(B[i], st); dir[k * 3] = tmp.x; dir[k * 3 + 1] = tmp.y; dir[k * 3 + 2] = tmp.z;
      const dy = tmp.y, nz = fbm(arc * 0.35, th * 1.7, 3);
      let f = 0;
      f += wm * (0.05 * Math.sin(arc * 1.5) * (dy > 0 ? 1 : 0) - 0.3 * sstep(-0.25, -0.85, dy) * 1 + 0.04 * nz);          // palate ridges, tongue on the floor
      f += wp * (0.1 * Math.sin(th * 7 + arc * 0.2) + 0.03 * nz);                                                             // long folds
      f += ws * (0.13 * Math.sin(th * 3 + arc * 0.9) * Math.sin(arc * 1.3 + 1) + 0.1 * nz);                                  // stomach folds (rugae)
      f += wi * (0.04 * Math.sin(arc * 3.7) + 0.04 * nz);                                                                     // ring folds
      f += wl * (0.2 * (0.5 - 0.5 * Math.cos(arc / 4.6 * Math.PI * 2)) - 0.1 * Math.cos(th * 3) + 0.04 * nz);                // haustra pouches
      rStatic[k] = r0 * (1 + f);
      c.set(0, 0, 0); for (let o = 0; o < 5; o++) c.r += COL[o].r * w(u, o), c.g += COL[o].g * w(u, o), c.b += COL[o].b * w(u, o);
      const shade = clamp(1 + f * 2.4, 0.55, 1.2) * (0.94 + nz * 0.1);
      col[k * 3] = c.r * shade; col[k * 3 + 1] = c.g * shade; col[k * 3 + 2] = c.b * shade;
      pos[k * 3] = C[i].x + tmp.x * rStatic[k]; pos[k * 3 + 1] = C[i].y + tmp.y * rStatic[k]; pos[k * 3 + 2] = C[i].z + tmp.z * rStatic[k];
    }
  }
  for (let i = 0; i < RINGS; i++) for (let j = 0; j < SIDES; j++) { const a = i * SIDES + j, b = i * SIDES + (j + 1) % SIDES, d = (i + 1) * SIDES + j, e = (i + 1) * SIDES + (j + 1) % SIDES; idx.push(a, d, b, b, d, e); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.BufferAttribute(col, 3)); g.setIndex(idx); g.computeVertexNormals();
  const mat = new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: 0.42, metalness: 0, clearcoat: 0.3, clearcoatRoughness: 0.4, side: THREE.DoubleSide, sheen: 0.0 });
  const wall = new THREE.Mesh(g, mat); wall.frustumCulled = false; scene.add(wall);
  const cur = new Float32Array(RINGS + 1).fill(1); // current squeeze per ring

  // teeth in the mouth
  const toothG = mergeGeos([tint(new THREE.CapsuleGeometry(0.15, 0.16, 4, 10).scale(1, 1, 0.7).translate(0, 0.2, 0), '#fffaf0')]);
  const teeth = new THREE.InstancedMesh(toothG, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.22, emissive: '#cfc6b8', emissiveIntensity: 0.55 }), 60);
  { const d = new THREE.Object3D(); let n = 0; for (const arc of [2.9, 3.3]) { const f = frameAt(arc), r = radiusOfArc(arc) * 0.98;
      for (let j = 0; j < 44; j++) { const th = j / 44 * Math.PI * 2, up = f.n.clone().multiplyScalar(Math.cos(th)).addScaledVector(f.b, Math.sin(th)); if (Math.abs(up.y) < 0.78 || n >= 60) continue; d.position.copy(f.p).addScaledVector(up, r); d.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), up.clone().negate()); d.updateMatrix(); teeth.setMatrixAt(n++, d.matrix); } }
    teeth.count = n; }
  scene.add(teeth);

  // villi: tiny fingers that line the small intestine
  const villiG = mergeGeos([tint(new THREE.CylinderGeometry(0.038, 0.05, 0.16, 7).translate(0, 0.08, 0), '#efb0a6'), tint(new THREE.SphereGeometry(0.038, 8, 6).translate(0, 0.16, 0).scale(1, 1.1, 1), '#e98d93')]);
  const NVIL = quality.low ? 6000 : 11000, villi = new THREE.InstancedMesh(villiG, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.5, emissive: '#3a0a12', emissiveIntensity: 0.6 }), NVIL);
  { const d = new THREE.Object3D(), up = new THREE.Vector3(0, 1, 0), cc = new THREE.Color(); const i0 = Math.floor(BOUNDS[3] * RINGS) + 2, i1 = Math.floor(BOUNDS[4] * RINGS) - 2; let n = 0; let seed = 5; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    while (n < NVIL) { const i = i0 + Math.floor(rnd() * (i1 - i0)), j = Math.floor(rnd() * SIDES), k = i * SIDES + j, inward = new THREE.Vector3(-dir[k * 3], -dir[k * 3 + 1], -dir[k * 3 + 2]); const r = rStatic[k] * 0.995; d.position.set(C[i].x + dir[k * 3] * r + (rnd() - 0.5) * 0.12, C[i].y + dir[k * 3 + 1] * r, C[i].z + dir[k * 3 + 2] * r + (rnd() - 0.5) * 0.12); d.quaternion.setFromUnitVectors(up, inward.normalize()); d.scale.setScalar(0.7 + rnd() * 0.8); d.updateMatrix(); villi.setMatrixAt(n, d.matrix); cc.setHSL(0.02 + rnd() * 0.03, 0.55, 0.78 + rnd() * 0.15); villi.setColorAt(n, cc); n++; } }
  villi.frustumCulled = false; scene.add(villi);

  // food: a cloud of small pieces that rides just ahead of you
  const NF = 640, food = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.62, 0), new THREE.MeshStandardMaterial({ roughness: 0.5, flatShading: true }), NF); food.frustumCulled = false; scene.add(food);
  const fs = Array.from({ length: NF }, (_, i) => ({ x: Math.random() - 0.5, y: Math.random() - 0.5, z: Math.random() - 0.5, r: Math.random() * 6, skin: Math.random() < 0.28, sp: 0.4 + Math.random() }));
  fs[0].skin = false; fs[1].skin = false;
  const cApple = new THREE.Color('#f6eed8'), cSkin = new THREE.Color('#c53a3a'), cMush = new THREE.Color('#e5cf9f'), cTmp = new THREE.Color();
  // motes: saliva, acid, nutrients, water, all in one glowing points system
  const NM = 520, mpos = new Float32Array(NM * 3), mcol = new Float32Array(NM * 3), ms = Array.from({ length: NM }, () => ({ da: (Math.random() - 0.5) * 16, th: Math.random() * 6.28, rf: Math.random() * 0.5, v: 0.3 + Math.random() * 0.7, u: Math.random() }));
  const mg = new THREE.BufferGeometry(); mg.setAttribute('position', new THREE.BufferAttribute(mpos, 3)); mg.setAttribute('color', new THREE.BufferAttribute(mcol, 3));
  const motes = new THREE.Points(mg, new THREE.PointsMaterial({ size: 0.05, map: softTexture('dot', 64), vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, sizeAttenuation: true })); motes.frustumCulled = false; scene.add(motes);

  // the state the stop cards change
  const S = { chew: 0, hours: 0, nutrientX: 0, waterP: 0, wave: -1, playerArc: 0 };
  const d = new THREE.Object3D(), pc = new THREE.Color();
  const ARC_MOUTH = 8;

  function foodLayout(arcBolus, stage, t) {
    const f = frameAt(arcBolus), r = radiusOfArc(arcBolus);
    let n, edge, spread, colorMix = 0, swirl = 0; const vol = (nv, total) => total / Math.cbrt(nv);
    if (stage === 0) { const k = chew(S.chew); n = Math.min(NF, Math.max(1, k.pieces)); edge = vol(n, 0.8); spread = 0.35 + Math.min(0.9, Math.cbrt(n) * edge * 0.6); }
    else if (stage === 1) { n = 120; edge = vol(n, 0.42); spread = Math.min(0.3, r * 0.5); }
    else if (stage === 2) { const m = mush(S.hours); n = Math.round(lerp(60, 600, m)); edge = vol(n, lerp(1.2, 0.9, m)); spread = 1.5; colorMix = m; swirl = 1; }
    else if (stage === 3) { n = 160; edge = vol(n, 0.55); spread = r * 0.45; colorMix = 1; }
    else { n = Math.round(lerp(220, 90, S.waterP)); edge = vol(n, lerp(0.9, 0.6, S.waterP)); spread = r * 0.5; colorMix = 1; }
    const ur = f.n.clone().multiplyScalar(1), cnt = Math.round(n);
    for (let i = 0; i < NF; i++) {
      const q = fs[i]; if (i >= cnt) { d.position.set(0, -999, 0); d.scale.setScalar(0.0001); d.updateMatrix(); food.setMatrixAt(i, d.matrix); continue; }
      const a = q.x * 6.28 + (swirl ? t * 0.3 * q.sp : 0), h = q.y * spread * 1.2, rr = Math.min(spread, r * 0.8) * (0.2 + Math.abs(q.z) * 1.6);
      d.position.copy(f.p).addScaledVector(f.t, h).addScaledVector(f.n, Math.cos(a) * rr).addScaledVector(f.b, Math.sin(a) * rr);
      d.rotation.set(q.r + t * 0.3 * q.sp, q.r * 2, q.r * 3); d.scale.set(edge * (0.8 + q.sp * 0.3), edge * (0.7 + q.x * 0.5), edge * (0.8 + q.z * 0.4)); d.updateMatrix(); food.setMatrixAt(i, d.matrix);
      cTmp.copy(q.skin ? cSkin : cApple).lerp(cMush, colorMix); if (stage >= 3) cTmp.lerp(new THREE.Color('#c9a56a'), 0.4); food.setColorAt(i, cTmp);
    }
    food.instanceMatrix.needsUpdate = true; if (food.instanceColor) food.instanceColor.needsUpdate = true;
  }

  function motesUpdate(arcP, stage, dt, t) {
    const near = stage === 0 ? 1 : 1;
    for (let i = 0; i < NM; i++) {
      const q = ms[i]; let a = arcP + 4 + q.da, active = true, r = 0, rgb = [1, 1, 1];
      if (stage === 0) { rgb = [0.55, 0.85, 1]; r = (0.5 + q.rf * 1.3); a = arcP + 4 + q.da * 0.25; q.th += dt * 0.5 * q.v; }
      else if (stage === 1) { active = false; }
      else if (stage === 2) { rgb = [0.9, 1, 0.35]; r = radiusOfArc(a) * (0.2 + q.rf); q.th += dt * q.v * 0.6; }
      else if (stage === 3) { const left = nutrientsLeft(S.nutrientX); active = q.u < left * 1.0; q.rf += dt * q.v * 0.12; if (q.rf > 1) { q.rf = Math.random() * 0.4; q.da = (Math.random() - 0.5) * 16; } r = radiusOfArc(a) * (0.1 + q.rf * 0.82); rgb = [1, 0.85 + q.rf * 0.1, 0.3]; q.th += dt * 0.2; }
      else { const left = waterLeft(S.waterP); active = q.u < left; q.rf += dt * q.v * 0.1; if (q.rf > 1) { q.rf = Math.random() * 0.4; q.da = (Math.random() - 0.5) * 16; } r = radiusOfArc(a) * (0.1 + q.rf * 0.85); rgb = [0.45, 0.75, 1]; q.th += dt * 0.15; }
      if (!active) { mcol[i * 3] = mcol[i * 3 + 1] = mcol[i * 3 + 2] = 0; continue; }
      const f = frameAt(a), ct = Math.cos(q.th), st = Math.sin(q.th);
      mpos[i * 3] = f.p.x + (f.n.x * ct + f.b.x * st) * r; mpos[i * 3 + 1] = f.p.y + (f.n.y * ct + f.b.y * st) * r; mpos[i * 3 + 2] = f.p.z + (f.n.z * ct + f.b.z * st) * r;
      const fade = stage >= 3 ? (1 - sstep(0.7, 1, q.rf)) : 1, k = 0.9 * fade; mcol[i * 3] = rgb[0] * k; mcol[i * 3 + 1] = rgb[1] * k; mcol[i * 3 + 2] = rgb[2] * k;
    }
    mg.attributes.position.needsUpdate = mg.attributes.color.needsUpdate = true;
  }

  // squeeze: the wave in the food pipe, slow churning in the stomach, small pulses in the intestines
  function squeezeUpdate(t) {
    const p = wall.geometry.attributes.position; let touched = false;
    for (let i = 0; i <= RINGS; i++) {
      const u = i / RINGS, arc = u * LENGTH; let cf = 1;
      const wp = w(u, 1), ws = w(u, 2), wi = w(u, 3), wl = w(u, 4);
      if (wp > 0.01) { const idle = 0.04 * Math.sin(arc * 0.6 - t * 1.4); const wv = S.wave >= 0 ? 0.62 * Math.exp(-(((arc - S.wave) / 2.4) ** 2)) : 0; cf -= wp * (wv - idle); }
      if (ws > 0.01) cf -= ws * 0.075 * (0.5 + 0.5 * Math.sin(t * 0.8 + arc * 0.35 + Math.sin(arc * 0.7)));
      if (wi > 0.01) cf -= wi * 0.06 * (0.5 + 0.5 * Math.sin(t * 1.8 + arc * 1.4));
      if (wl > 0.01) cf -= wl * 0.04 * (0.5 + 0.5 * Math.sin(t * 0.7 + arc * 0.4));
      if (Math.abs(cf - cur[i]) < 0.0015) continue; cur[i] = cf; touched = true;
      for (let j = 0; j < SIDES; j++) { const k = i * SIDES + j, r = rStatic[k] * cf; p.setXYZ(k, C[i].x + dir[k * 3] * r, C[i].y + dir[k * 3 + 1] * r, C[i].z + dir[k * 3 + 2] * r); }
    }
    if (touched) p.needsUpdate = true;
  }
  let frame = 0;
  function update(dt, t, arcP) {
    S.playerArc = arcP; const f = frameAt(arcP), stage = stageAt(arcP).k;
    lamp.intensity = clamp(3.2 * Math.pow(radiusOfArc(arcP), 1.5), 2.6, 26); lamp.position.copy(f.p).addScaledVector(f.t, -0.2); lamp2.position.copy(f.p).addScaledVector(f.t, 9);
    const bolusArc = clamp(arcP + 3.6, 2, LENGTH - 2); foodLayout(bolusArc, stageAt(bolusArc).k === stage ? stage : stageAt(bolusArc).k, t);
    motesUpdate(arcP, stage, dt, t);
    if ((frame++ & 1) === 0) squeezeUpdate(t);
    if (S.wave >= 0) { S.wave += dt * 4.2; if (S.wave > ARC[2] + 2) S.wave = -1; }
  }
  return { update, S, wall, lamp, ARC_MOUTH, framePoint: frameAt, teeth, villi };
}

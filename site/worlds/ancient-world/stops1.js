// Set pieces for stops 1 to 6. Each builder returns { apply(values), update(t, dt, player), live?(player) }.
import { THREE, Batch, C, MAT, palm, house, pot, sack, rock, sign, signTexture, softTexture } from './kit.js';
import { PAD, heightAt as H, riverZ, VOLCANO, DIG_PIT, colliders, rng, lerp, clamp, smooth, latOf, lonOf } from './terrain.js';
import { CLUES, FINDS, JOBS, seasonOf, jobsFor } from './data.js';

export const glowTex = () => glowTex.t || (glowTex.t = softTexture());
export function glowSprite(color = '#ffd27a', size = 2) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex(), color, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); s.scale.setScalar(size); return s; }
export function hitBox(ctx, parent, x, y, z, w, h, d, data) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), ctx.hitMat); m.position.set(x, y + h / 2, z); m.userData = data; parent.add(m); ctx.picks.push(m); return m; }
export const ease = (ctx, cur, target, dt, rate = 4) => ctx.reduced() ? target : cur + (target - cur) * Math.min(1, dt * rate);
const V = (x, y, z) => new THREE.Vector3(x, y, z);

// 1. The Seven Stones ----------------------------------------------------------------------------
export function gate(ctx, stop) {
  const P = PAD.gate, y = P.h, g = new THREE.Group(); ctx.scene.add(g);
  const b = new Batch(21), az = 1;
  for (const s of [-1, 1]) {
    b.box(s * 5.8, y - 0.3, az, 2.9, 0.8, 2.9, C.limeDark); b.box(s * 5.8, y + 0.5, az, 2.2, 7.6, 2.2, C.lime); b.box(s * 5.8, y + 8.1, az, 2.7, 0.45, 2.7, C.limeDark);
    b.box(s * 5.8, y + 1.6, az + 1.12, 1.6, 0.5, 0.06, C.lapis); b.box(s * 5.8, y + 6.4, az + 1.12, 1.6, 0.5, 0.06, C.terra); b.box(s * 5.8, y + 2.5, az + 1.12, 1.0, 3.5, 0.05, '#dccfae');
    colliders.push({ x: s * 5.8, z: az, r: 1.7 });
  }
  b.box(0, y + 8.55, az, 14.6, 1.7, 2.3, C.lime); b.box(0, y + 10.25, az, 15.2, 0.38, 2.9, C.limeDark); b.box(0, y + 8.95, az + 1.17, 13.8, 0.9, 0.06, C.lapis);
  for (let k = -6; k <= 6; k++) b.box(k * 1.05, y + 9.15, az + 1.2, 0.5, 0.5, 0.05, k % 2 ? C.gold : C.terra);
  const spots = [[-4.7, 14.5], [4.7, 13], [-4.7, 11.5], [4.7, 10], [-4.7, 8.5], [4.7, 7], [-4.7, 5.5]];
  const stones = spots.map(([x, z], i) => {
    const ry = x < 0 ? 0.95 : -0.95, sy = H(x, z);
    b.box(x, sy - 0.3, z, 2.0, 0.6, 1.0, C.limeDark, ry); b.box(x, sy + 0.3, z, 1.6, 3.1, 0.5, C.lime, ry); b.box(x, sy + 3.4, z, 1.8, 0.2, 0.62, C.limeDark, ry);
    colliders.push({ x, z, r: 0.95 });
    const face = sign(CLUES[i][1].replace(' and ', '\nand ').replace(' or ', '\nor '), 1.4, 1.5, { bg: '#efe5cb', fg: '#3b2c1c', band: i % 2 ? '#2c5aa0' : '#b9583a', size: 78 });
    face.position.set(x + Math.sin(ry) * 0.27, sy + 2.3, z + Math.cos(ry) * 0.27); face.rotation.y = ry; g.add(face);
    const orb = new THREE.Mesh(new THREE.IcosahedronGeometry(0.22, 1), new THREE.MeshBasicMaterial({ color: '#8a6a3a' })); orb.position.set(x, sy + 3.86, z); g.add(orb);
    const glow = glowSprite('#ffcf70', 3.2); glow.position.copy(orb.position); glow.visible = false; g.add(glow);
    hitBox(ctx, g, x, sy, z, 2.2, 4.6, 2.2, { stop, control: 'clues', option: CLUES[i][0] });
    const label = ctx.labels.add(V(x, sy + 4.7, z), CLUES[i][2], 'chip', { max: 24, show: false });
    return { orb, glow, label, on: 0, lit: false };
  });
  g.add(b.mesh());
  const disc = new THREE.Mesh(new THREE.SphereGeometry(0.85, 16, 10), MAT.gold.clone()); disc.scale.set(1, 1, 0.3); disc.position.set(0, y + 9.42, az + 1.3); g.add(disc);
  const wings = new THREE.Mesh(new THREE.BoxGeometry(5.6, 0.34, 0.08), MAT.gold); wings.position.set(0, y + 9.42, az + 1.24); g.add(wings);
  const halo = glowSprite('#ffe09a', 9); halo.position.set(0, y + 9.4, az + 1.6); halo.visible = false; g.add(halo);
  let all = 0, target = 0;
  return {
    apply(v) { stones.forEach((s, i) => { s.lit = v.clues.includes(CLUES[i][0]); s.label.show = s.lit; }); target = v.clues.length === 7 ? 1 : 0; },
    update(t, dt) {
      stones.forEach((s, i) => { s.on = ease(ctx, s.on, s.lit ? 1 : 0, dt, 6); s.orb.material.color.set('#8a6a3a').lerp(new THREE.Color('#ffd76a'), s.on); s.orb.position.y += 0; s.glow.visible = s.on > 0.05; s.glow.scale.setScalar((2.4 + Math.sin(t * 2 + i) * 0.3) * s.on + 0.01); s.orb.scale.setScalar(1 + s.on * 0.25); });
      all = ease(ctx, all, target, dt, 2); halo.visible = all > 0.02; halo.scale.setScalar(6 + all * 7 + Math.sin(t * 1.6) * 0.8); disc.material.emissive.set('#ff9d1e'); disc.material.emissiveIntensity = all * 0.9;
    }
  };
}

// 2. The Dig -------------------------------------------------------------------------------------
export function dig(ctx, stop) {
  const D = DIG_PIT, P = PAD.dig, top = P.h, floor = top - D.depth, g = new THREE.Group(); ctx.scene.add(g);
  const b = new Batch(31), hw = D.half;
  // stone curb, soil layers on the pit walls, string grid, ladder
  for (const [dx, dz, w, d] of [[0, -1, 2 * hw + 1.2, 0.6], [0, 1, 2 * hw + 1.2, 0.6], [-1, 0, 0.6, 2 * hw], [1, 0, 0.6, 2 * hw]]) {
    b.box(D.x + dx * (hw + 0.3), top - 0.25, D.z + dz * (hw + 0.3), w, 0.45, d, C.stone);
    const lay = [['#6b4f34', 0.5], ['#c7a56d', 0.7], ['#a8643f', 0.6], ['#8c8377', 0.6]]; let yy = top - 0.1;
    for (const [c, th] of lay) { yy -= th; b.box(D.x + dx * (hw - 0.02), yy, D.z + dz * (hw - 0.02), dx ? 0.1 : 2 * hw, th, dz ? 0.1 : 2 * hw, c); }
  }
  for (let k = -1; k <= 1; k++) { b.box(D.x + k * 2.9, top + 0.28, D.z, 0.03, 0.03, 2 * hw + 1.2, C.white); b.box(D.x, top + 0.28, D.z + k * 2.9, 2 * hw + 1.2, 0.03, 0.03, C.white); }
  for (const [sx, sz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) b.cyl(D.x + sx * (hw + 0.6), top - 0.2, D.z + sz * (hw + 0.6), 0.05, 0.7, C.red, 5);
  for (const s of [-0.3, 0.3]) b.box(D.x + hw - 0.5 + s, floor, D.z + hw - 0.25, 0.07, D.depth + 0.9, 0.07, C.wood, 0, -0.14); for (let k = 0; k < 7; k++) b.box(D.x + hw - 0.5, floor + 0.3 + k * 0.42, D.z + hw - 0.3 + k * 0.06, 0.66, 0.05, 0.06, C.wood);
  // camp: tent, table, baskets, striped poles
  const tx = P.x + 7.4, tz = P.z + 4.5; b.prism(tx, top, tz, 4.2, 2.3, 3.4, C.linen, 0.5); b.box(tx, top, tz, 4.0, 0.06, 3.2, '#b59a6c', 0.5); colliders.push({ x: tx, z: tz, r: 2.4 });
  const ax = P.x - 7.2, azz = P.z + 5; b.box(ax, top + 0.75, azz, 2.2, 0.08, 1.1, C.wood, -0.4); for (const [lx, lz] of [[-0.9, -0.4], [0.9, -0.4], [-0.9, 0.4], [0.9, 0.4]]) b.cyl(ax + lx * Math.cos(0.4) + lz * Math.sin(-0.4), top, azz + lz, 0.05, 0.75, C.woodDark, 5);
  pot(b, ax - 0.4, top + 0.83, azz, 0.7); b.box(ax + 0.5, top + 0.83, azz + 0.1, 0.5, 0.05, 0.36, C.linen, 0.2); colliders.push({ x: ax, z: azz, r: 1.3 });
  for (let k = 0; k < 4; k++) { b.cyl(P.x - 6.5 + k * 0.9, top, P.z - 8 + (k % 2) * 0.6, 0.36, 0.42, '#b99558', 8, 1.25); b.ball(P.x - 6.5 + k * 0.9, top + 0.42, P.z - 8 + (k % 2) * 0.6, 0.3, '#8a6a45', 0.4); }
  for (const [px, pz] of [[D.x - hw - 1.4, D.z - hw - 1.2], [D.x + hw + 1.4, D.z - hw - 1.4]]) for (let k = 0; k < 6; k++) b.cyl(px, top + k * 0.42, pz, 0.05, 0.42, k % 2 ? C.white : C.red, 6);
  // earth pedestals that hold each find at its depth
  const spots = { coin: [-2.2, 1.6], pot: [1.9, -0.4], tablet: [-0.6, -2.3] };
  const finds = FINDS.map(f => {
    const [fx, fz] = spots[f.id], x = D.x + fx, z = D.z + fz, fy = floor + D.depth * (1 - f.at / 100) - 0.32;
    b.cyl(x, floor, z, 0.62, fy - floor, '#b08a5a', 8, 0.8);
    const fg = new THREE.Group(); fg.position.set(x, fy, z); g.add(fg);
    const fb = new Batch(41);
    if (f.id === 'coin') { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.3, 0.06, 18), MAT.gold); c.rotation.set(1.15, 0.4, 0); c.position.y = 0.26; c.castShadow = true; fg.add(c); }
    if (f.id === 'pot') { pot(fb, 0, 0, 0, 1.5, '#b56f45'); fb.box(0, 0.42, 0.47, 0.5, 0.1, 0.03, C.black); fg.add(fb.mesh()); }
    if (f.id === 'tablet') { fb.box(0, 0.02, 0, 0.9, 0.16, 0.64, '#c69a68', 0.3, -0.5); fg.add(fb.mesh()); const c = document.createElement('canvas'); c.width = 256; c.height = 180; const q = c.getContext('2d'); q.fillStyle = '#c9a06e'; q.fillRect(0, 0, 256, 180); q.strokeStyle = '#6a4a2c'; q.lineWidth = 4; const r = rng(4); for (let yy = 22; yy < 170; yy += 26) for (let xx = 16; xx < 240; xx += 20) { q.beginPath(); q.moveTo(xx, yy); q.lineTo(xx + 8 + r() * 6, yy + (r() - 0.5) * 12); q.lineTo(xx + 2, yy + 9); q.stroke(); } const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; const pl = new THREE.Mesh(new THREE.PlaneGeometry(0.84, 0.58), new THREE.MeshLambertMaterial({ map: tex })); pl.rotation.set(-Math.PI / 2 + 0.5, 0.3, 0, 'YXZ'); pl.position.set(0, 0.2, 0.02); fg.add(pl); }
    const glow = glowSprite('#ffe6a8', 1.8); glow.position.y = 0.4; fg.add(glow);
    hitBox(ctx, g, x, fy - 0.2, z, 1.5, 1.4, 1.5, { stop, find: f.id });
    const label = ctx.labels.add(V(x, fy + 1.15, z), f.label + ' · primary source', 'chip', { max: 26, show: false });
    return { f, fg, glow, label, out: 0, y: fy };
  });
  g.add(b.mesh());
  // the soil that the slider removes
  const soilMat = new THREE.MeshLambertMaterial({ color: '#b98f5a', transparent: true });
  const soil = new THREE.Mesh(new THREE.BoxGeometry(2 * hw - 0.1, 1, 2 * hw - 0.1).translate(0, 0.5, 0), soilMat); soil.position.set(D.x, floor, D.z); soil.receiveShadow = true; g.add(soil);
  const wb = new Batch(5); wb.box(D.x - 1.2, floor, D.z + 2.6, 5.6, 0.55, 0.7, C.stone); wb.box(D.x + 1.9, floor, D.z + 0.6, 0.7, 0.55, 4.6, C.stone); wb.box(D.x + 3.0, floor, D.z - 1.6, 2.2, 0.5, 0.7, C.stone);
  const wall = wb.mesh(new THREE.MeshBasicMaterial({ color: '#6ff0ff', transparent: true, opacity: 0.0, depthWrite: false }), false); wall.renderOrder = 5; g.add(wall);
  const wallLabel = ctx.labels.add(V(D.x, top + 0.9, D.z + 2.6), 'A buried wall, seen by the scanner', 'chip cool', { max: 28, show: false });
  // three diggers
  for (const [px, pz, c] of [[D.x - hw - 1.3, D.z + 1, '#7a8fa6'], [D.x - 2.5, D.z - hw - 1.4, '#a7705a'], [D.x + hw + 1.5, D.z - 2, '#6f8f6a']]) ctx.people.add({ x: px, z: pz, ry: Math.atan2(D.x - px, D.z - pz), color: c, hat: '#d9c58a', y: top, sway: 1.5 });
  let depth = 0, tDepth = 0, scan = 0, tScan = 0;
  return {
    apply(v) { tDepth = v.depth / 100; tScan = v.tool === 'scanner' ? 1 : 0; wallLabel.show = !!tScan; },
    update(t, dt) {
      depth = ease(ctx, depth, tDepth, dt, 5); scan = ease(ctx, scan, tScan, dt, 5);
      const hgt = Math.max(0.02, D.depth * (1 - depth) - 0.05); soil.scale.y = hgt; soilMat.opacity = 1 - scan * 0.72; soilMat.depthWrite = scan < 0.5; soil.visible = hgt > 0.04;
      wall.material.opacity = scan * (0.75 + Math.sin(t * 3) * 0.15);
      for (const it of finds) { const shown = depth * 100 >= it.f.at - 0.5; it.out = ease(ctx, it.out, shown ? 1 : 0, dt, 5); it.label.show = shown; it.glow.material.opacity = it.out * (0.5 + Math.sin(t * 2.4 + it.y) * 0.15); it.fg.position.y = it.y + it.out * 0.12; it.fg.rotation.y = shown && !ctx.reduced() ? Math.sin(t * 0.6 + it.y) * 0.25 : 0; }
    },
    onPick(data) { if (data.find) return FINDS.find(f => f.id === data.find).note; }
  };
}

// 3. The River -----------------------------------------------------------------------------------
export function river(ctx, stop) {
  const g = new THREE.Group(); ctx.scene.add(g);
  // field plots that follow the ground on both banks
  const plotMat = new THREE.MeshLambertMaterial({ color: '#cdb27a' }); const plots = [], sprouts = [];
  const r = rng(303);
  const addPlot = (x0, x1, off0, off1) => {
    const geo = new THREE.PlaneGeometry(1, 1, 8, 4); geo.rotateX(-Math.PI / 2); const p = geo.attributes.position;
    for (let i = 0; i < p.count; i++) { const u = p.getX(i) + 0.5, w = p.getZ(i) + 0.5, x = lerp(x0, x1, u), z = riverZ(x) + lerp(off0, off1, w); p.setXYZ(i, x, H(x, z) + 0.07, z); }
    geo.computeVertexNormals(); const m = new THREE.Mesh(geo, plotMat); m.receiveShadow = true; g.add(m); plots.push(m);
    for (let k = 0; k < 216; k++) { const x = lerp(x0 + 0.3, x1 - 0.3, (k % 18 + 0.5) / 18 + (r() - 0.5) * 0.03), w = (Math.floor(k / 18) + 0.5) / 12, z = riverZ(x) + lerp(off0, off1, w); sprouts.push([x, H(x, z) + 0.06, z, 0.7 + r() * 0.6]); }
  };
  for (const [x0, x1] of [[8, 17], [18.2, 27], [28.2, 38]]) { addPlot(x0, x1, -7.5, -16.5); addPlot(x0, x1, 7.5, 13.5); }
  const cropMat = new THREE.MeshLambertMaterial({ color: '#5f9a3a', flatShading: true });
  const crops = new THREE.InstancedMesh(new THREE.ConeGeometry(0.075, 1, 4).translate(0, 0.5, 0), cropMat, sprouts.length); crops.castShadow = false; g.add(crops);
  const b = new Batch(33);
  // low mud walls between plots, a shaduf, a small dock
  for (const x of [17.6, 27.6]) for (const [o0, o1] of [[-7.5, -16.5], [7.5, 13.5]]) for (let k = 0; k < 5; k++) { const w = (k + 0.5) / 5, z = riverZ(x) + lerp(o0, o1, w); b.box(x, H(x, z), z, 0.4, 0.22, Math.abs(o1 - o0) / 5 + 0.1, '#a58152'); }
  const sx = 6.5, sz = riverZ(6.5) - 6.4, sy = H(sx, sz); b.cyl(sx - 0.35, sy, sz, 0.09, 2.6, C.woodDark, 5); b.cyl(sx + 0.35, sy, sz, 0.09, 2.6, C.woodDark, 5); b.box(sx, sy + 2.5, sz, 0.9, 0.1, 0.1, C.woodDark);
  for (let k = 0; k < 4; k++) b.box(6 + k * 0.02, -0.2, riverZ(6) + 5.4 - k * 1.1, 1.6, 0.9, 1.0, '#96693c');
  g.add(b.mesh());
  const arm = new THREE.Group(); arm.position.set(sx, sy + 2.5, sz); g.add(arm);
  const ab = new Batch(2); ab.box(0, -0.06, 0.6, 0.1, 0.1, 5.2, C.wood); ab.ball(0, 0, -1.9, 0.34, '#8c8377'); ab.cyl(0, -1.5, 3.1, 0.02, 1.5, C.black, 4); ab.cyl(0, -1.9, 3.1, 0.22, 0.4, C.wood, 7, 1.2); arm.add(ab.mesh());
  ctx.labels.add(V(sx, sy + 3.6, sz), 'Shaduf: lifts water up the bank', 'chip', { max: 22 });
  // reed boat
  const boat = new THREE.Group(); const bb = new Batch(8); bb.ball(0, 0.18, 0, 1, '#c8a45a', 0.28); bb.box(0, 0.1, 0, 2.9, 0.3, 0.9, '#b8924a'); bb.cone(1.7, 0.2, 0, 0.26, 1.1, '#c8a45a', 5); bb.cone(-1.7, 0.2, 0, 0.26, 0.9, '#c8a45a', 5); bb.cyl(0.2, 0.3, 0, 0.05, 2.6, C.woodDark, 5); bb.box(0.2, 1.2, 0, 0.05, 1.5, 1.6, C.linen); bb.box(-0.7, 0.4, 0, 0.6, 0.4, 0.5, C.clay);
  const bm = bb.mesh(); bm.scale.set(1, 1, 1); boat.add(bm); boat.scale.set(1.0, 1, 1.9 / 1.9); g.add(boat);
  const sailor = ctx.people.add({ x: 0, z: 0, y: 0, color: C.linen, sway: 2 });
  const farmers = [[11, -9], [22, -12], [33, -10], [14, 10], [30, 11]].map(([x, o]) => ctx.people.add({ x, z: riverZ(x) + o, color: '#d2bd8a', hat: C.straw, ry: r() * 6 }));
  const seasonLabel = ctx.labels.add(V(23, 4.2, riverZ(23) - 12), '', 'chip big', { max: 36 });
  const colors = { dry: new THREE.Color('#cdb27a'), silt: new THREE.Color('#4a3524'), green: new THREE.Color('#5f9a3a'), gold: new THREE.Color('#d8b65a') };
  let cur = { level: 0.12, silt: 0, grow: 0 }, tgt = { level: 0.12, silt: 0, grow: 0 }; const m4 = new THREE.Matrix4();
  return {
    apply(v) {
      const s = seasonOf(v.season); tgt.level = s.level;
      tgt.silt = s.key === 'silt' ? Math.min(1, (v.season - 48) / 10) : s.key === 'grow' ? 1 : s.key === 'flood' ? 0.3 : 0; tgt.grow = s.key === 'grow' ? s.grow : 0;
      seasonLabel.el.textContent = s.name; farmers.forEach(f => { f.show = s.key === 'flood' || (s.key === 'silt' && s.level > 0.4) ? 0 : 1; });
    },
    update(t, dt) {
      for (const k in cur) cur[k] = ease(ctx, cur[k], tgt[k], dt, 3);
      ctx.env.flood = cur.level;
      plotMat.color.copy(colors.dry).lerp(colors.silt, cur.silt).lerp(colors.green, smooth(0, 0.45, cur.grow) * 0.55).lerp(colors.gold, smooth(0.75, 1, cur.grow) * 0.5);
      cropMat.color.copy(colors.green).lerp(colors.gold, smooth(0.6, 1, cur.grow));
      const gs = cur.grow; crops.visible = gs > 0.02;
      if (crops.visible) { for (let i = 0; i < sprouts.length; i++) { const s = sprouts[i]; m4.makeScale(0.7 + gs * 0.6, 0.1 + gs * s[3] * 1.15, 0.7 + gs * 0.6).setPosition(s[0], s[1], s[2]); crops.setMatrixAt(i, m4); } crops.instanceMatrix.needsUpdate = true; }
      arm.rotation.x = ctx.reduced() ? -0.25 : -0.25 - Math.sin(t * 0.9) * 0.3; arm.rotation.y = 0;
      const bx = ctx.reduced() ? 20 : ((t * 2.2) % 130) - 60, wy = ctx.env.waterY ?? -0.6; boat.position.set(bx, wy - 0.05 + Math.sin(t * 1.4) * 0.04, riverZ(bx) + 0.6); boat.rotation.y = Math.atan2(1, (riverZ(bx + 1) - riverZ(bx)) * -1) - Math.PI / 2; boat.rotation.z = Math.sin(t * 1.1) * 0.03;
      sailor.x = boat.position.x - 0.9; sailor.z = boat.position.z; sailor.y = boat.position.y + 0.3;
    }
  };
}

// 4. The Map Stone -------------------------------------------------------------------------------
export function survey(ctx, stop) {
  const P = PAD.survey, y = P.h, g = new THREE.Group(); ctx.scene.add(g); const b = new Batch(44);
  b.cyl(P.x, y - 0.3, P.z, 3.2, 0.5, C.limeDark, 8); b.cyl(P.x, y + 0.2, P.z, 2.5, 0.35, C.lime, 8); b.box(P.x, y + 0.55, P.z, 1.8, 0.95, 1.8, C.limeDark);
  b.cyl(P.x, y + 1.5, P.z, 0.66, 4.6, C.lime, 4, 0.62, 0.785); b.cone(P.x, y + 6.1, P.z, 0.42, 0.8, C.gold, 4, 0.785);
  // compass rose on the ground, pointing north (toward the city)
  b.box(P.x, y + 0.56, P.z - 4.6, 0.3, 0.05, 3.2, C.terra); b.cone(P.x, y + 0.5, P.z - 6.6, 0.55, 0.2, C.terra, 3, Math.PI);
  g.add(b.mesh()); colliders.push({ x: P.x, z: P.z, r: 1.6 });
  const plaque = sign('30°N  31°E', 1.5, 0.55, { bg: '#2c5aa0', fg: '#fff4d6', size: 96 }); plaque.position.set(P.x, y + 1.02, P.z + 0.91); plaque.rotation.y = 0; g.add(plaque);
  const nlab = sign('N', 0.9, 0.9, { bg: '#eadfc6', fg: '#b9583a', size: 150, w: 256, h: 256 }); nlab.rotation.x = -Math.PI / 2; nlab.position.set(P.x, y + 0.6, P.z - 7.6); g.add(nlab);
  const lat = [], lon = [];
  for (let k = -2; k <= 6; k++) { const z = P.z - k * 20, x = P.x + 5 + k * 5; lat.push(ctx.labels.add(V(x, H(x, z) + 1.4, z), `${30 + k}°N`, 'chip warm', { max: 46, show: false })); }
  for (let k = -4; k <= 1; k++) { const x = P.x + k * 20, z = P.z - 6 - (k % 2 ? 8 : 0); lon.push(ctx.labels.add(V(x, H(x, z) + 1.4, z), `${31 + k}°E`, 'chip cool', { max: 75, show: false })); }
  const elev = [[P.x, P.z - 3, 0], [0, -62, 0], [-34, -24, 0], [0, 0, 0], [0, -232, 0]].map(([x, z]) => ctx.labels.add(V(x, Math.max(H(x, z), -0.6) + 2.4, z + 3), `${Math.max(0, Math.round(H(x, z) + 0.7))} m`, 'chip hot', { max: 120, show: false }));
  let a = 0, mode = 'lat';
  return {
    apply(v) { mode = v.lines; lat.forEach(l => l.show = mode === 'lat'); lon.forEach(l => l.show = mode === 'lon'); elev.forEach(l => l.show = mode === 'elev'); if (mode !== 'none') ctx.env.uniforms.uGrid.value = mode === 'lat' ? 1 : mode === 'lon' ? 2 : 3; },
    update(t, dt) { a = ease(ctx, a, mode === 'none' ? 0 : 1, dt, 5); ctx.env.uniforms.uGridA.value = a; },
    // "sea level" is the river in good years, 0.7 m below the model's zero
    live(p) { const la = latOf(p.z), lo = lonOf(p.x), el = Math.max(0, Math.round(p.ground + 0.7)); return `You are at ${Math.abs(la).toFixed(1)}°${la >= 0 ? 'N' : 'S'}, ${Math.abs(lo).toFixed(1)}°${lo >= 0 ? 'E' : 'W'}, about ${el} m above the river.`; }
  };
}

// 5. The Village and the Volcano -----------------------------------------------------------------
export function nature(ctx, stop) {
  const P = PAD.nature, y = P.h, g = new THREE.Group(); ctx.scene.add(g); const b = new Batch(55), r = rng(505);
  const huts = []; for (let k = 0; k < 9; k++) { const a = k / 9 * 6.283 + 0.3, d = 5.2 + (k % 3) * 1.7, x = P.x - 4 + Math.sin(a) * d, z = P.z - 5 + Math.cos(a) * d * 0.8; huts.push([x, z, 1.5 + r() * 0.5]); }
  const ashB = new Batch(56);
  for (const [x, z, s] of huts) { const hy = H(x, z) - 0.1; b.cyl(x, hy, z, s, 1.7, C.mud, 9); b.box(x + Math.sin(0.6) * s, hy, z + Math.cos(0.6) * s, 0.7, 1.25, 0.1, '#3d2c1c', 0.6); b.cone(x, hy + 1.7, z, s * 1.28, 1.7, C.straw, 9); ashB.cone(x, hy + 1.74, z, s * 1.31, 1.72, '#8f8b86', 9); colliders.push({ x, z, r: s + 0.2 }); }
  b.cyl(P.x + 3, y, P.z + 3, 1.1, 0.15, '#6b5a48', 9); for (let k = 0; k < 5; k++) b.box(P.x + 3 + Math.sin(k * 1.26) * 0.4, y + 0.12, P.z + 3 + Math.cos(k * 1.26) * 0.4, 0.14, 0.14, 0.9, C.woodDark, k * 1.26, 0.5);
  for (const [dx, dz] of [[-10, -4], [3, -11], [-2, 9]]) palm(b, P.x + dx, H(P.x + dx, P.z + dz), P.z + dz, 5.5, 0.15, 9 + dx);
  g.add(b.mesh());
  const ashCaps = ashB.mesh(new THREE.MeshLambertMaterial({ vertexColors: true, transparent: true, opacity: 0 }), false); g.add(ashCaps);
  // "adapt": an aqueduct and a well
  const adapt = new THREE.Group(); g.add(adapt); const qb = new Batch(57);
  const A0 = [P.x - 30, P.z + 12], A1 = [P.x - 5, P.z + 6], n = 8;
  for (let k = 0; k <= n; k++) { const x = lerp(A0[0], A1[0], k / n), z = lerp(A0[1], A1[1], k / n), gy = H(x, z) - 0.3, ry = Math.atan2(A1[0] - A0[0], A1[1] - A0[1]) + Math.PI / 2, topY = y + 5.2; qb.box(x, gy, z, 0.9, topY - gy - 1.3, 1.1, C.lime, ry); if (k < n) { const mx = lerp(A0[0], A1[0], (k + 0.5) / n), mz = lerp(A0[1], A1[1], (k + 0.5) / n); qb.arch(mx, topY - 1.75, mz, 1.42, C.limeDark, ry, 6.5); qb.box(mx, topY - 0.4, mz, 3.35, 0.55, 1.15, C.lime, ry); qb.box(mx, topY + 0.15, mz, 3.35, 0.12, 0.6, C.water, ry); } }
  const wx = P.x + 0.5, wz = P.z + 7.5; qb.cyl(wx, y, wz, 1.0, 0.8, C.stone, 10); qb.cyl(wx, y + 0.72, wz, 0.75, 0.1, C.water, 10); for (const s of [-1, 1]) qb.cyl(wx + s * 0.95, y, wz, 0.07, 2.3, C.woodDark, 5); qb.box(wx, y + 2.25, wz, 2.2, 0.1, 0.14, C.woodDark); qb.prism(wx, y + 2.3, wz, 2.4, 0.6, 1.5, C.terra, 0);
  adapt.add(qb.mesh()); colliders.push({ x: wx, z: wz, r: 1.2 });
  const aqLabel = ctx.labels.add(V(P.x - 14, y + 6.8, P.z + 8.5), "Aqueduct: carries spring water to the village. Rome's first was built in 312 BCE.", 'chip', { max: 40, show: false });
  // volcano: glow, lava, ash plume
  const vy = H(VOLCANO.x, VOLCANO.z);
  const lavaMat = new THREE.MeshBasicMaterial({ color: '#ff5a14', transparent: true, opacity: 0 }); const lb = new Batch(58);
  lb.cyl(VOLCANO.x, vy - 0.4, VOLCANO.z, 5.6, 1.6, '#ff7a2a', 10, 0.8);
  for (const a of [0.5, 1.5, 2.3]) for (let k = 0; k < 9; k++) { const d = 5.5 + k * 2.6, x = VOLCANO.x + Math.cos(a + k * 0.05) * d, z = VOLCANO.z + Math.sin(a + k * 0.05) * d; lb.box(x, H(x, z) + 0.05, z, 1.3 - k * 0.08, 0.3, 3.1, '#ff7a2a', -a + Math.PI / 2, 0.75); }
  const lava = lb.mesh(lavaMat, false); g.add(lava);
  const craterGlow = glowSprite('#ff7a2a', 30); craterGlow.position.set(VOLCANO.x, vy + 4, VOLCANO.z); g.add(craterGlow);
  const N = 70, puffMat = new THREE.MeshLambertMaterial({ color: '#8d8782', transparent: true, opacity: 0.55, flatShading: true, depthWrite: false }), puffs = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 1), puffMat, N); puffs.frustumCulled = false; g.add(puffs);
  const seeds = Array.from({ length: N }, () => [r(), r(), r(), r()]);
  // villagers and the families that leave
  const villagers = [[2, 1], [-3, 4], [5, -3], [-6, -1], [0, 6], [6, 5], [-1, -6]].map(([dx, dz], i) => ctx.people.add({ x: P.x + dx, z: P.z + dz, color: ['#c9ad7a', '#a65a3c', '#d8c79a', '#7f9a6a', '#b98a5a'][i % 5], ry: r() * 6 }));
  const leavePath = [[P.x + 4, P.z + 2], [P.x + 14, P.z + 1], [-5, -88], [-1, -100], [0, -116], [0, -116]];
  const leavers = Array.from({ length: 6 }, (_, i) => ctx.people.add({ path: leavePath, loop: false, speed: 0.22, u: i * 0.55, color: ['#c9ad7a', '#a65a3c', '#d8c79a'][i % 3], hat: i % 2 ? C.linen : null, show: 0, shown: 0 }));
  let cur = { dry: 0, ash: 0, adapt: 0 }, tgt = { dry: 0, ash: 0, adapt: 0 }, move = false; const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), s3 = new THREE.Vector3(), p3 = new THREE.Vector3();
  return {
    apply(v) {
      tgt.dry = v.env === 'drought' ? 1 : 0; tgt.ash = v.env === 'eruption' ? 1 : 0; const trouble = v.env !== 'normal';
      tgt.adapt = trouble && v.response === 'adapt' ? 1 : 0; move = trouble && v.response === 'move'; aqLabel.show = !!tgt.adapt;
      villagers.forEach((p, i) => p.show = move && i > 0 ? 0 : 1); leavers.forEach(p => p.show = move ? 1 : 0);
    },
    update(t, dt) {
      for (const k in cur) cur[k] = ease(ctx, cur[k], tgt[k], dt, 1.6);
      const U = ctx.env.uniforms; U.uDry.value = cur.dry; U.uAsh.value = cur.ash; ctx.env.dry = cur.dry; ctx.env.haze = cur.ash * 0.75 + cur.dry * 0.18;
      adapt.visible = cur.adapt > 0.01; adapt.scale.y = Math.max(0.001, cur.adapt); adapt.position.y = (1 - cur.adapt) * -0.5;
      ashCaps.material.opacity = cur.ash; ashCaps.visible = cur.ash > 0.02;
      lavaMat.opacity = cur.ash * (0.85 + Math.sin(t * 5) * 0.12); lava.visible = cur.ash > 0.02;
      craterGlow.material.opacity = 0.06 + cur.ash * 0.8; craterGlow.scale.setScalar(16 + cur.ash * 26 + Math.sin(t * 3) * 2 * cur.ash);
      puffMat.opacity = 0.4 + cur.ash * 0.5; const active = 6 + Math.round(cur.ash * (N - 6)), still = ctx.reduced();
      for (let i = 0; i < N; i++) {
        if (i >= active) { m4.makeScale(0, 0, 0); puffs.setMatrixAt(i, m4); continue; }
        const sd = seeds[i], life = ((still ? 0 : t) * (0.05 + sd[0] * 0.04) + sd[1]) % 1, big = cur.ash;
        p3.set(VOLCANO.x + (sd[2] - 0.5) * 6 + life * life * (26 + sd[3] * 30) * (0.25 + big), vy + 3 + life * (22 + big * 40), VOLCANO.z + (sd[3] - 0.5) * 6 + life * life * 16 * big);
        const sc = (0.8 + life * (2.2 + big * 12)) * (life < 0.85 ? 1 : (1 - life) / 0.15) * (0.5 + big * 0.65); s3.set(sc, sc * 0.8, sc); m4.compose(p3, q, s3); puffs.setMatrixAt(i, m4);
      }
      puffs.instanceMatrix.needsUpdate = true; puffMat.color.set('#cfc9c0').lerp(new THREE.Color('#4f4a47'), cur.ash);
    }
  };
}

// 6. Farms to City -------------------------------------------------------------------------------
export function farms(ctx, stop) {
  const P = PAD.farms, y = P.h, g = new THREE.Group(); ctx.scene.add(g); const b = new Batch(66), r = rng(606);
  // furrowed fields toward the river, an ox and plough, an irrigation ditch
  for (let k = 0; k < 14; k++) { const z = P.z + 15.5 + k * 1.15; for (let j = 0; j < 2; j++) { const x = P.x - 13 + j * 13.5; b.box(x, H(x, z) - 0.12, z, 12.5, 0.3, 0.62, k % 2 ? '#7a9a3f' : '#8a6a42'); } }
  b.box(P.x - 6.2, H(P.x - 6, P.z + 23) - 0.15, P.z + 23, 0.7, 0.24, 17, C.water);
  const ox = P.x - 10, oz = P.z + 13.4, oy = H(ox, oz); b.box(ox, oy + 0.55, oz, 1.9, 0.9, 0.8, '#7a5b40'); b.box(ox + 1.15, oy + 0.9, oz, 0.6, 0.55, 0.5, '#6d5038'); for (const [lx, lz] of [[-0.7, -0.25], [-0.7, 0.25], [0.7, -0.25], [0.7, 0.25]]) b.box(ox + lx, oy, oz + lz, 0.2, 0.6, 0.2, '#5d4530'); b.box(ox + 1.3, oy + 1.4, oz, 0.08, 0.08, 0.9, C.linen); b.box(ox - 1.6, oy + 0.3, oz, 1.6, 0.08, 0.08, C.wood, 0, 0, 0.3); b.box(ox - 2.2, oy, oz, 0.1, 0.5, 0.4, C.woodDark);
  g.add(b.mesh());
  ctx.labels.add(V(ox, oy + 2.3, oz), 'Ox-drawn plough', 'chip', { max: 20 });
  // houses that appear as the town grows (the first six are the village)
  const spots = []; for (let ring = 0; ring < 3; ring++) { const cnt = [7, 9, 12][ring]; for (let k = 0; k < cnt; k++) { const a = k / cnt * 6.283 + ring * 0.4, d = 6.2 + ring * 3.7; const x = P.x + Math.sin(a) * d, z = P.z - 1 + Math.cos(a) * d * 0.92; if (Math.abs(a % 6.283 - 3.14) < 0.42 && ring < 2) continue; if (z > P.z + 9.5) continue; { const ax = stop.anchor[0], az = stop.anchor[1], vx = P.x - ax, vz = P.z - az, tt = clamp(((x - ax) * vx + (z - az) * vz) / (vx * vx + vz * vz), 0, 1); if (Math.hypot(x - ax - vx * tt, z - az - vz * tt) < 4.6) continue; } spots.push([x, z, a]); } }
  const order = spots.map((s, i) => i).sort((a, c) => Math.hypot(spots[a][0] - P.x, spots[a][1] - P.z) - Math.hypot(spots[c][0] - P.x, spots[c][1] - P.z));
  const cols = [C.mud, C.mudLight, '#d7c39a', '#c2935e'], houses = order.slice(0, 26).map((si, i) => { const [x, z, a] = spots[si]; const hb = new Batch(700 + i); const w = 2.6 + r() * 1.2, hh = 2.2 + r() * (i > 12 ? 2.2 : 0.8); house(hb, 0, 0, 0, w, hh, 2.6 + r(), 0, cols[i % 4], { beams: true, awning: i > 8 && i % 3 === 0 ? [C.red, C.lapis, C.turq][i % 3] : null, roofJars: i % 2 }); const m = hb.mesh(); m.position.set(x, H(x, z) - 0.15, z); m.rotation.y = a + Math.PI; g.add(m); colliders.push({ x, z, r: 1.9 }); return { m, s: i < 6 ? 1 : 0 }; });
  // the temple that rises tier by tier
  const tiers = [0, 1, 2, 3].map(i => { const tb = new Batch(80 + i), w = 7.4 - i * 1.7; tb.box(0, 0, 0, w, 1.5, w, i % 2 ? C.mudLight : C.mud); tb.box(0, 1.5, 0, w + 0.2, 0.14, w + 0.2, C.mudDark); tb.box(0, 0, w / 2 + 0.55, 1.5, 0.75, 1.1, C.mudLight); tb.box(0, 0.75, w / 2 + 0.25, 1.5, 0.75, 0.6, C.mudLight); if (i === 3) { tb.box(0, 1.64, 0, 1.6, 1.5, 1.6, C.lapis); tb.box(0, 3.14, 0, 1.9, 0.2, 1.9, C.gold); } const m = tb.mesh(); m.position.set(P.x, y - 0.1 + i * 1.6, P.z - 1.5); g.add(m); return { m, s: 0 }; });
  colliders.push({ x: P.x, z: P.z - 1.5, r: 4.6 });
  // granary: silos and a grain heap that fill with the surplus
  const gx = P.x + 8.5, gz = P.z + 6.5, gb = new Batch(90); for (let k = 0; k < 3; k++) { gb.cyl(gx + k * 2.3, y, gz, 1.0, 1.9, C.mudLight, 10); gb.dome(gx + k * 2.3, y + 1.9, gz, 1.0, 1.0, C.mud); gb.box(gx + k * 2.3, y + 0.5, gz + 1.0, 0.5, 0.5, 0.08, '#3d2c1c'); } g.add(gb.mesh()); colliders.push({ x: gx + 2.3, z: gz, r: 3.3 });
  const heap = new THREE.Mesh(new THREE.ConeGeometry(1.5, 1.3, 9).translate(0, 0.65, 0), new THREE.MeshLambertMaterial({ color: C.grain, flatShading: true })); heap.position.set(gx + 2.3, y, gz + 3); heap.castShadow = true; g.add(heap);
  const granLabel = ctx.labels.add(V(gx + 2.3, y + 3.8, gz), 'Granary: stores the surplus', 'chip', { max: 26, show: false });
  // job stations
  const st = [[-8.5, 5.5], [-9.5, 0.5], [-4.6, -4.6], [0, 4.2], [5.2, 2.6], [8.8, -3.4], [-3, 8.2]].map(([dx, dz]) => [P.x + dx, P.z + dz]);
  const roleCol = ['#b9583a', '#6d3f8a', '#8d8d8d', '#f4eedd', '#2c5aa0', '#a53a2b', '#2a9d8f'], roleHat = [null, null, '#d9c58a', C.gold, null, '#b98a3a', C.linen];
  const stations = st.map(([x, z], j) => { const sb = new Batch(100 + j), sy = 0;
    if (j === 0) { sb.cyl(0, 0, 0, 0.5, 0.5, C.stone, 10); sb.cyl(0, 0.5, 0, 0.42, 0.08, C.wood, 10); pot(sb, 0, 0.58, 0, 0.8); for (let k = 0; k < 4; k++) pot(sb, 1.1 + (k % 2) * 0.5, 0, -0.5 + Math.floor(k / 2) * 0.6, 0.7 + k * 0.08, k % 2 ? C.clay : '#c98a5a'); }
    if (j === 1) { for (const s of [-0.8, 0.8]) sb.cyl(s, 0, 0, 0.07, 2.1, C.woodDark, 5); sb.box(0, 2.0, 0, 1.9, 0.09, 0.09, C.woodDark); sb.box(0, 0.5, 0, 1.5, 1.5, 0.04, C.purple); sb.box(0, 0.5, 0.02, 1.5, 0.3, 0.04, C.gold); sb.box(0, 0.25, 0, 1.9, 0.09, 0.09, C.woodDark); }
    if (j === 2) { for (const [lx, lz] of [[-0.9, 0], [0.9, 0]]) sb.cyl(lx, 0, lz, 0.06, 3.2, C.wood, 5); for (let k = 1; k < 4; k++) sb.box(0, k * 0.95, 0, 2.0, 0.07, 0.5, C.wood); for (let k = 0; k < 5; k++) sb.box(1.6 + (k % 2) * 0.55, Math.floor(k / 2) * 0.32, 0.2, 0.5, 0.3, 0.3, C.mudLight); }
    if (j === 3) { sb.box(0, 0, 0, 1.0, 0.9, 1.0, C.lime); sb.cyl(0, 0.9, 0, 0.36, 0.18, C.gold, 8, 1.3); }
    if (j === 4) { sb.box(0, 0.7, 0, 1.6, 0.08, 0.8, C.wood); for (const [lx, lz] of [[-0.7, -0.3], [0.7, -0.3], [-0.7, 0.3], [0.7, 0.3]]) sb.cyl(lx, 0, lz, 0.05, 0.7, C.woodDark, 5); for (let k = 0; k < 3; k++) sb.box(-0.5 + k * 0.5, 0.78, 0, 0.36, 0.06, 0.28, '#c69a68', 0.2 * k); }
    if (j === 5) { for (let k = 0; k < 4; k++) { sb.cyl(-0.9 + k * 0.6, 0, 0, 0.035, 2.4, C.wood, 5); sb.cone(-0.9 + k * 0.6, 2.4, 0, 0.09, 0.35, '#b98a3a', 4); } sb.box(0, 0.9, 0, 2.2, 0.07, 0.07, C.woodDark); for (let k = 0; k < 2; k++) sb.cyl(-0.5 + k, 0.3, 0.3, 0.45, 0.08, C.red, 10, 1, 0, Math.PI / 2 - 0.2); }
    if (j === 6) { sb.box(0, 0.55, 0, 1.3, 0.6, 0.5, '#8d8377'); sb.box(0.75, 0.9, 0, 0.4, 0.45, 0.3, '#8d8377'); sb.box(0.85, 1.3, 0, 0.08, 0.3, 0.2, '#8d8377'); for (const [lx, lz] of [[-0.5, -0.15], [-0.5, 0.15], [0.5, -0.15], [0.5, 0.15]]) sb.box(lx, 0, lz, 0.14, 0.55, 0.14, '#6f675d'); sack(sb, 0, 1.05, 0.35, 0.8, C.turq); sack(sb, 0, 1.05, -0.35, 0.8, C.gold); }
    const m = sb.mesh(); m.position.set(x, H(x, z) + sy, z); m.rotation.y = Math.atan2(P.x + 0 - x, P.z + 12 - z); g.add(m);
    const label = ctx.labels.add(V(x, H(x, z) + 2.9, z), JOBS[j][0].toUpperCase() + JOBS[j].slice(1), 'chip', { max: 30, show: false });
    return { m, s: 0, label, flame: j === 3 ? (() => { const f = glowSprite('#ffb040', 1.6); f.position.set(x, H(x, z) + 1.4, z); f.visible = false; g.add(f); return f; })() : null };
  });
  // people: 10 farmers who always farm, 14 who change jobs
  const fieldSpot = i => { const x = P.x - 16 + (i * 5.3) % 24, z = P.z + 16.5 + ((i * 7) % 12) * 1.1; return [x, z]; };
  for (let i = 0; i < 10; i++) { const [x, z] = fieldSpot(i); ctx.people.add({ x, z, color: '#d2bd8a', hat: C.straw, ry: r() * 6, sway: 2 }); }
  const switchers = Array.from({ length: 14 }, (_, k) => { const [fx, fz] = fieldSpot(10 + k), j = Math.floor(k / 2), [sx, sz] = st[j], side = k % 2 ? 1 : -1;
    return { farmer: ctx.people.add({ x: fx, z: fz, color: '#d2bd8a', hat: C.straw, ry: r() * 6, sway: 2 }), worker: ctx.people.add({ x: sx + side * 0.95, z: sz + 0.9, ry: Math.PI + side * 0.5, color: roleCol[j], hat: roleHat[j], show: 0, shown: 0 }) }; });
  let s = 0, tS = 0, info = jobsFor(0);
  return {
    apply(v) { tS = v.surplus / 100; info = jobsFor(v.surplus); switchers.forEach((w, k) => { const on = k < info.others; w.farmer.show = on ? 0 : 1; w.worker.show = on ? 1 : 0; }); stations.forEach((q, j) => q.label.show = j < info.unlocked); granLabel.show = v.surplus > 4; },
    update(t, dt) {
      s = ease(ctx, s, tS, dt, 3);
      houses.forEach((h, i) => { const on = i < info.houses ? 1 : 0; h.s = ease(ctx, h.s, on, dt, 4); h.m.visible = h.s > 0.01; h.m.scale.set(1, Math.max(0.001, h.s), 1); });
      tiers.forEach((q, i) => { q.s = ease(ctx, q.s, i < info.temple ? 1 : 0, dt, 3); q.m.visible = q.s > 0.01; q.m.scale.set(1, Math.max(0.001, q.s), 1); });
      stations.forEach((q, j) => { q.s = ease(ctx, q.s, j < info.unlocked ? 1 : 0, dt, 5); q.m.visible = q.s > 0.01; q.m.scale.setScalar(Math.max(0.001, q.s)); if (q.flame) { q.flame.visible = q.s > 0.5; q.flame.scale.setScalar(1.3 + Math.sin(t * 9) * 0.2); } });
      heap.scale.set(0.3 + s * 1.1, 0.05 + s * 1.6, 0.3 + s * 1.1);
    }
  };
}

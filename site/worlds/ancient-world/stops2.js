// Set pieces for stops 7 to 12, plus the twelve "Meet the people" statues.
import { THREE, Batch, C, MAT, palm, cypress, house, pot, sack, stall, column, sign, signTexture } from './kit.js';
import { PAD, heightAt as H, WALLS, colliders, rng, lerp, clamp, smooth } from './terrain.js';
import { CLASSES, PEOPLE, empireAt } from './data.js';
import { glowSprite, hitBox, ease } from './stops1.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z);

// 7. Market Day ----------------------------------------------------------------------------------
export function market(ctx, stop) {
  const P = PAD.market, y = P.h, g = new THREE.Group(); ctx.scene.add(g); const b = new Batch(71), r = rng(707);
  b.cyl(P.x, y - 0.12, P.z, 12.6, 0.16, '#d8c7a0', 28); b.cyl(P.x, y - 0.1, P.z, 8.2, 0.17, '#cdb88c', 24); b.cyl(P.x, y - 0.08, P.z, 3.4, 0.18, '#dccfae', 16);
  const cloths = [C.red, C.lapis, C.gold, C.turq, C.purple, C.terra, C.lapis, C.red], goods = [C.clay, 'fruit', 'cloth', 'bread', '#c98a5a', 'fruit', 'cloth', 'bread'];
  for (let k = 0; k < 8; k++) { const a = (k + 0.5) / 8 * 6.283, x = P.x + Math.sin(a) * 10.4, z = P.z + Math.cos(a) * 10.4; if (Math.abs(Math.sin(a)) < 0.3) continue; stall(b, x, y, z, a + Math.PI, cloths[k], goods[k]); colliders.push({ x, z, r: 1.9 }); }
  // the great scale in the middle
  b.cyl(P.x, y, P.z, 1.3, 0.5, C.stone, 10); b.cyl(P.x, y + 0.5, P.z, 0.95, 0.3, C.limeDark, 10); b.cyl(P.x, y + 0.8, P.z, 0.12, 3.0, C.woodDark, 7); b.ball(P.x, y + 3.86, P.z, 0.2, C.gold); colliders.push({ x: P.x, z: P.z, r: 1.5 });
  for (const [dx, dz] of [[-11.5, -6], [11.5, -5], [-12, 5]]) palm(b, P.x + dx, H(P.x + dx, P.z + dz), P.z + dz, 6, 0.14, 70 + dx);
  // the tax table and store
  const tx = P.x + 5.2, tz = P.z - 3.2;
  g.add(b.mesh());
  const beam = new THREE.Group(); beam.position.set(P.x, y + 3.7, P.z); g.add(beam); const bb = new Batch(72); bb.box(0, -0.05, 0, 3.6, 0.1, 0.12, C.woodDark);
  for (const s of [-1, 1]) { bb.cyl(s * 1.7, -1.25, 0, 0.015, 1.25, C.black, 4); bb.cyl(s * 1.7, -1.33, 0, 0.55, 0.08, '#b98a3a', 12, 0.75); }
  beam.add(bb.mesh());
  const mk = (build, seed) => { const q = new Batch(seed); build(q); const m = q.mesh(); g.add(m); return m; };
  // barter
  const pA = ctx.people.add({ x: P.x - 2.6, z: P.z + 3.4, ry: Math.PI / 2, color: C.terra }), pB = ctx.people.add({ x: P.x + 2.6, z: P.z + 3.4, ry: -Math.PI / 2, color: C.linen, hat: C.white });
  const potM = mk(q => pot(q, 0, 0, 0, 1.1), 73), breadM = mk(q => { q.ball(0, 0.2, 0, 0.36, '#d6a35c', 0.5); q.ball(0.3, 0.22, 0.1, 0.3, '#c9924a', 0.5); }, 74);
  const sayA = ctx.labels.add(V(P.x - 2.6, y + 2.5, P.z + 3.4), 'I have pots. I need bread.', 'chip say', { max: 30, show: false }), sayB = ctx.labels.add(V(P.x + 2.6, y + 2.5, P.z + 3.4), 'I do not need a pot!', 'chip say', { max: 30, show: false });
  // money
  const silver = mk(q => { for (let k = 0; k < 6; k++) q.box((k % 3 - 1) * 0.22, Math.floor(k / 3) * 0.09, 0, 0.2, 0.08, 0.14, '#d9dde0', k); }, 75), barley = mk(q => sack(q, 0, 0, 0, 1.1, C.grain), 76);
  const coin = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.62, 0.1, 24), MAT.gold); coin.rotation.x = Math.PI / 2; coin.castShadow = true; g.add(coin);
  const coinLion = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.42, 0.13, 6), MAT.gold); coinLion.rotation.x = Math.PI / 2; coin.add(coinLion); coinLion.rotation.x = 0;
  const shells = mk(q => { q.cyl(0, 0, 0, 0.5, 0.3, '#b99558', 10, 1.25); for (let k = 0; k < 9; k++) q.ball(Math.sin(k * 2.4) * 0.28, 0.33, Math.cos(k * 2.4) * 0.28, 0.1, '#f4ecdd', 0.6); }, 77); shells.position.set(P.x - 3.2, y, P.z + 2.4);
  const moneyLabels = [ctx.labels.add(V(P.x - 1.7, y + 3.3, P.z), 'Weighed silver', 'chip', { max: 26, show: false }), ctx.labels.add(V(P.x + 1.7, y + 3.3, P.z), 'Barley', 'chip', { max: 26, show: false }), ctx.labels.add(V(P.x, y + 5.9, P.z), 'Stamped coin from Lydia, about 600 BCE', 'chip', { max: 30, show: false }), ctx.labels.add(V(P.x - 3.2, y + 1.3, P.z + 2.4), 'Cowrie shells', 'chip', { max: 22, show: false })];
  // taxes
  const tax = new THREE.Group(); g.add(tax); const tb = new Batch(78);
  tb.box(tx, y + 0.75, tz, 2.0, 0.08, 0.9, C.wood, 0.5); for (const [lx, lz] of [[-0.8, -0.3], [0.8, -0.3], [-0.8, 0.3], [0.8, 0.3]]) tb.cyl(tx + lx, y, tz + lz, 0.05, 0.75, C.woodDark, 5); tb.box(tx, y + 0.83, tz, 0.6, 0.05, 0.4, '#c69a68', 0.7);
  for (let k = 0; k < 3; k++) { tb.cyl(tx + 3.2 + k * 0.2, y, tz - 1 + k * 1.5, 0.75, 1.5, C.mudLight, 10, 0.8); }
  tax.add(tb.mesh());
  const fills = [0, 1, 2].map(k => { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.56, 0.56, 0.1, 10), new THREE.MeshLambertMaterial({ color: C.grain })); m.position.set(tx + 3.2 + k * 0.2, y + 0.4, tz - 1 + k * 1.5); tax.add(m); return m; });
  const official = ctx.people.add({ x: tx - 0.9, z: tz - 0.7, ry: 0.5, color: C.white, hat: C.red, scale: 1.1, show: 0, shown: 0 }), scribe = ctx.people.add({ x: tx + 0.6, z: tz - 0.9, ry: 0.5, color: C.lapis, show: 0, shown: 0 });
  const queue = [0, 1, 2, 3].map(k => ctx.people.add({ x: tx - 1.2 - k * 1.15, z: tz + 1.4 + k * 0.75, ry: 2.1, color: '#d2bd8a', hat: C.straw, show: 0, shown: 0 }));
  const taxSack = mk(q => sack(q, 0, 0, 0, 0.9, C.grain), 79);
  const taxLabel = ctx.labels.add(V(tx + 1, y + 3.1, tz), 'Part of the harvest goes to the government', 'chip', { max: 30, show: false });
  // shoppers
  for (let k = 0; k < 9; k++) { const a0 = r() * 6.28, rad = 5.4 + r() * 2.2, dir = r() < 0.5 ? 1 : -1, path = Array.from({ length: 10 }, (_, i) => { const a = a0 + dir * i / 10 * 6.283; return [P.x + Math.sin(a) * rad, P.z + Math.cos(a) * rad * 0.95]; }); ctx.people.add({ path, speed: 0.25 + r() * 0.2, color: [C.linen, C.terra, '#d8c79a', C.turq, '#b98a5a', C.purple][k % 6], hat: k % 3 ? null : C.linen, y: y }); }
  let mode = 'barter', tilt = 0;
  return {
    apply(v) {
      mode = v.pay; const B = mode === 'barter', M = mode === 'money', T = mode === 'taxes';
      pA.show = pB.show = B ? 1 : 0; potM.visible = breadM.visible = B; sayA.show = B; sayB.show = B;
      silver.visible = barley.visible = coin.visible = shells.visible = M; moneyLabels.forEach(l => l.show = M);
      tax.visible = taxSack.visible = T; taxLabel.show = T; official.show = scribe.show = T ? 1 : 0; queue.forEach(q => q.show = T ? 1 : 0);
    },
    update(t, dt) {
      const still = ctx.reduced(), tt = still ? 0.3 : t;
      if (mode === 'barter') { const u = (tt * 0.35) % 1, go = u < 0.45 ? smooth(0, 0.45, u) : u < 0.6 ? 1 : 1 - smooth(0.6, 0.95, u); potM.position.set(P.x - 2.0 + go * 3.3, y + 1.0 + Math.sin(go * Math.PI) * 0.5, P.z + 3.4); breadM.position.set(P.x + 2.1, y + 0.95, P.z + 3.4); sayB.el.style.visibility = u > 0.42 ? 'visible' : 'hidden'; tilt = ease(ctx, tilt, 0.22, dt, 3); }
      if (mode === 'money') { tilt = ease(ctx, tilt, still ? 0 : Math.sin(t * 1.3) * 0.05 * Math.exp(-((t % 9) * 0.4)), dt, 3); coin.position.set(P.x, y + 5.0 + Math.sin(tt * 1.5) * 0.12, P.z); coin.rotation.z = still ? 0.6 : t * 1.2; }
      if (mode === 'taxes') { tilt = ease(ctx, tilt, 0, dt, 3); const u = (tt * 0.3) % 1; taxSack.position.set(lerp(tx - 1.1, tx + 3.2, smooth(0, 1, u)), y + 0.9 + Math.sin(u * Math.PI) * 1.1, lerp(tz + 1.3, tz - 1, smooth(0, 1, u))); fills.forEach((m, k) => m.position.y = y + 0.4 + ((tt * 0.05 + k * 0.3) % 1) * 1.0); }
      beam.rotation.z = tilt;
      silver.position.set(P.x - 1.7 * Math.cos(tilt), y + 2.4 - Math.sin(tilt) * 1.7, P.z); barley.position.set(P.x + 1.7 * Math.cos(tilt), y + 2.4 + Math.sin(tilt) * 1.7, P.z);
    }
  };
}

// 8. The Caravan Yard ----------------------------------------------------------------------------
function animal(kind) {
  const b = new Batch(kind === 'camel' ? 81 : 82), c = kind === 'camel' ? '#c79b62' : '#7a5236', d = kind === 'camel' ? '#b0844f' : '#5f3f2a';
  if (kind === 'camel') { b.box(0, 1.25, 0, 0.75, 0.8, 1.9, c); b.ball(0, 2.2, 0.05, 0.5, c, 0.9); b.box(0, 1.7, 1.15, 0.34, 1.3, 0.36, c, 0, 0.5); b.box(0, 2.75, 1.75, 0.34, 0.36, 0.7, c); for (const [lx, lz] of [[-0.26, -0.7], [0.26, -0.7], [-0.26, 0.7], [0.26, 0.7]]) b.box(lx, 0, lz, 0.17, 1.3, 0.17, d); b.box(0, 1.5, -1.05, 0.08, 0.6, 0.08, d); }
  else { b.box(0, 1.0, 0, 0.6, 0.7, 1.7, c); b.box(0, 1.45, 0.95, 0.3, 0.95, 0.34, c, 0, 0.7); b.box(0, 2.15, 1.42, 0.28, 0.32, 0.66, c); for (const [lx, lz] of [[-0.2, -0.65], [0.2, -0.65], [-0.2, 0.65], [0.2, 0.65]]) b.box(lx, 0, lz, 0.14, 1.05, 0.14, d); b.box(0, 1.0, -1.0, 0.1, 0.7, 0.1, '#2e2018', 0, -0.4); b.box(0, 1.7, 0.75, 0.08, 0.6, 0.5, '#2e2018', 0, 0.7); }
  return b.mesh();
}
export function caravan(ctx, stop) {
  const P = PAD.caravan, y = P.h, g = new THREE.Group(); ctx.scene.add(g); const b = new Batch(83), r = rng(808);
  // caravanserai walls on three sides, a trough, bales
  for (let k = 0; k < 9; k++) { const a = -0.5 + k / 8 * 3.9, x = P.x + Math.sin(a) * 12.2, z = P.z + Math.cos(a) * 12.2 * -1; b.box(x, H(x, z) - 0.3, z, 4.6, 2.9, 0.9, C.mudLight, -a); b.box(x, H(x, z) + 2.6, z, 4.8, 0.2, 1.1, C.mudDark, -a); }
  b.box(P.x + 6.4, y, P.z - 6.5, 3.4, 0.5, 1.0, C.stone); b.box(P.x + 6.4, y + 0.42, P.z - 6.5, 3.1, 0.1, 0.7, C.water);
  for (let k = 0; k < 6; k++) sack(b, P.x - 7 + (k % 3) * 0.75, y + Math.floor(k / 3) * 0.5, P.z - 7.4, 1.1, ['#c9b58a', C.terra, C.turq][k % 3]);
  palm(b, P.x + 9, y, P.z + 3, 6.5, 0.15, 81); palm(b, P.x - 9.5, y, P.z - 3, 5.5, 0.2, 82);
  // route table
  b.box(P.x, y, P.z, 3.6, 0.9, 2.2, C.limeDark); b.box(P.x, y + 0.9, P.z, 3.9, 0.12, 2.5, C.lime); colliders.push({ x: P.x, z: P.z, r: 2.2 });
  g.add(b.mesh());
  const routes = {
    silk: { a: 'China', z: 'Mediterranean', km: 'about 6,400 km', col: '#b9583a', cargo: [C.red, C.lapis, C.purple] },
    royal: { a: 'Sardis', z: 'Susa', km: 'about 2,500 km', col: '#2c5aa0', cargo: [C.linen, C.linen, C.linen] },
    sahara: { a: 'West Africa', z: 'North Africa', km: 'gold north, salt south', col: '#b98a3a', cargo: [C.white, C.gold, C.white] }
  };
  const mapTex = id => { const o = routes[id], c = document.createElement('canvas'); c.width = 768; c.height = 480; const q = c.getContext('2d'); q.fillStyle = '#efe4c8'; q.fillRect(0, 0, 768, 480); q.strokeStyle = '#cdbb92'; q.lineWidth = 3; for (let i = 0; i < 9; i++) { q.beginPath(); q.arc(120 + i * 70, 500 + (i % 3) * 30, 170 + (i % 4) * 30, Math.PI * 1.1, Math.PI * 1.9); q.stroke(); }
    q.strokeStyle = o.col; q.lineWidth = 10; q.setLineDash([22, 14]); q.beginPath(); q.moveTo(96, 250); q.bezierCurveTo(260, 130, 480, 360, 672, 240); q.stroke(); q.setLineDash([]);
    q.fillStyle = o.col; for (const [x, yy] of [[96, 250], [672, 240]]) { q.beginPath(); q.arc(x, yy, 20, 0, 7); q.fill(); }
    q.fillStyle = '#3b2c1c'; q.font = '700 44px "DM Sans",Arial'; q.textAlign = 'left'; q.fillText(o.a, 40, 330); q.textAlign = 'right'; q.fillText(o.z, 730, 190); q.textAlign = 'center'; q.font = '700 50px "DM Sans",Arial'; q.fillText(stop.controls[0].options.find(x => x.id === id).label, 384, 66); q.font = '600 38px "DM Sans",Arial'; q.fillText(o.km, 384, 440);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
  const maps = { silk: mapTex('silk'), royal: mapTex('royal'), sahara: mapTex('sahara') };
  const mapMat = new THREE.MeshLambertMaterial({ map: maps.silk }), table = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 2.25), mapMat); table.rotation.x = -Math.PI / 2; table.position.set(P.x, y + 1.03, P.z); g.add(table);
  const dotA = new THREE.Mesh(new THREE.SphereGeometry(0.11, 10, 8), MAT.gold), dotB = new THREE.Mesh(new THREE.SphereGeometry(0.1, 10, 8), new THREE.MeshLambertMaterial({ color: '#2c5aa0' })); g.add(dotA, dotB);
  const curve = u => { const p0 = [96, 250], p1 = [260, 130], p2 = [480, 360], p3 = [672, 240], m = 1 - u, x = m * m * m * p0[0] + 3 * m * m * u * p1[0] + 3 * m * u * u * p2[0] + u * u * u * p3[0], yy = m * m * m * p0[1] + 3 * m * m * u * p1[1] + 3 * m * u * u * p2[1] + u * u * u * p3[1]; return [P.x + (x / 768 - 0.5) * 3.6, P.z + (yy / 480 - 0.5) * 2.25]; };
  const lab1 = ctx.labels.add(V(P.x, y + 1.9, P.z), '', 'chip', { max: 22 }), lab2 = ctx.labels.add(V(P.x, y + 2.5, P.z), '', 'chip cool', { max: 22, show: false });
  // the caravan itself walks a loop around the yard and out along the road
  const loop = Array.from({ length: 28 }, (_, i) => { const a = i / 28 * 6.283; return [P.x + Math.sin(a) * 8.3, P.z + Math.cos(a) * 7.6]; });
  const beasts = Array.from({ length: 6 }, (_, i) => { const grp = new THREE.Group(), camel = animal('camel'), horse = animal('horse'); grp.add(camel, horse); const cb = new Batch(840 + i); cb.box(0, 2.0, -0.2, 1.3, 0.5, 0.9, '#c9b58a'); cb.box(-0.72, 1.5, -0.2, 0.3, 0.75, 0.85, '#ffffff'); cb.box(0.72, 1.5, -0.2, 0.3, 0.75, 0.85, '#ffffff'); const cargo = cb.mesh(new THREE.MeshLambertMaterial({ color: '#ffffff' })); grp.add(cargo); g.add(grp); return { grp, camel, horse, cargo, u: i * 4.6, rider: ctx.people.add({ x: 0, z: 0, y: 0, color: C.lapis, hat: C.gold, show: 0, shown: 0, scale: 0.9 }) }; });
  const walkers = Array.from({ length: 4 }, (_, i) => ctx.people.add({ path: loop, speed: 0.6, u: i * 2.2 + 12, color: ['#d8c79a', C.terra, C.linen, '#b98a5a'][i], hat: C.linen, y: y }));
  let id = 'silk';
  return {
    apply(v) { id = v.route; mapMat.map = maps[id]; mapMat.needsUpdate = true; const R = id === 'royal'; beasts.forEach((q, i) => { q.camel.visible = !R; q.horse.visible = R; q.grp.visible = R ? i < 2 : true; q.cargo.visible = !R; q.cargo.material.color.set(routes[id].cargo[i % 3]); q.rider.show = R && i < 2 ? 1 : 0; }); walkers.forEach(w => w.show = R ? 1 : 0); dotB.visible = R; lab2.show = R; lab1.el.textContent = R ? 'Messenger on fresh horses: about a week' : id === 'silk' ? 'Silk, spices and ideas' : 'Gold going north, salt going south'; lab2.el.textContent = 'On foot: about 90 days'; },
    update(t, dt) {
      const still = ctx.reduced(), R = id === 'royal', sp = R ? 5.2 : 1.1;
      beasts.forEach((q, i) => { if (!still) q.u += dt * sp; const n = loop.length, u = ((q.u % n) + n) % n, k = Math.floor(u), f = u - k, a = loop[k], c = loop[(k + 1) % n]; q.grp.position.set(lerp(a[0], c[0], f), y + (still ? 0 : Math.abs(Math.sin(t * (R ? 9 : 4) + i)) * (R ? 0.16 : 0.06)), lerp(a[1], c[1], f)); q.grp.rotation.y = Math.atan2(c[0] - a[0], c[1] - a[1]); q.rider.x = q.grp.position.x; q.rider.z = q.grp.position.z; q.rider.y = q.grp.position.y + 1.45; q.rider.ry = q.grp.rotation.y; });
      // on the map table: a messenger takes about 7 days, a walker about 90 (13 times longer)
      const cyc = still ? 0.5 : (t % 26) / 26, [ax, az] = curve(R ? Math.min(1, cyc * 90 / 7) : cyc), [bx, bz] = curve(cyc); dotA.position.set(ax, y + 1.14, az); dotB.position.set(bx, y + 1.13, bz);
    }
  };
}

// 9. The Palace Steps ----------------------------------------------------------------------------
export function palace(ctx, stop) {
  const P = PAD.palace, y = P.h, g = new THREE.Group(); ctx.scene.add(g); const b = new Batch(91), cz = P.z - 3;
  for (let k = 0; k < 4; k++) b.box(P.x, y - 0.3 + k * 0.42, cz - k * 0.55, 17 - k * 1.2, 0.45 + (k === 3 ? 0.2 : 0), 12.5 - k * 1.3, k % 2 ? C.lime : C.limeDark);
  const top = y + 1.6;
  b.box(P.x, top, cz - 5.2, 15, 7.2, 1.1, '#e3d3b0'); b.box(P.x, top + 7.2, cz - 5.2, 15.6, 0.5, 1.5, C.lapis); b.box(P.x, top + 7.7, cz - 5.2, 16, 0.25, 1.8, C.gold);
  for (let k = -3; k <= 3; k++) if (k) { b.box(P.x + k * 2.1, top + 0.5, cz - 4.62, 1.1, 3.2, 0.06, k % 2 ? C.terra : C.lapis); }
  for (const s of [-1, 1]) for (let k = 0; k < 3; k++) { const x = P.x + s * 5.9, z = cz - 3.2 + k * 2.9; column(b, x, top, z, 5.6, 0.42, k % 2 ? '#e7d9b8' : C.lime); b.cyl(x, top + 1.1, z, 0.44, 0.35, C.lapis, 10); b.cyl(x, top + 4.4, z, 0.38, 0.3, C.terra, 10); }
  for (const s of [-1, 1]) b.box(P.x + s * 5.9, top + 5.6, cz - 0.3, 1.2, 0.5, 7.4, C.limeDark);
  // dais and throne
  b.box(P.x, top, cz - 3.2, 4.6, 0.5, 2.6, C.terra); b.box(P.x, top + 0.5, cz - 3.4, 1.5, 0.6, 1.2, C.gold); b.box(P.x, top + 1.1, cz - 3.9, 1.5, 2.2, 0.25, C.gold); for (const s of [-1, 1]) b.box(P.x + s * 0.85, top + 0.5, cz - 3.4, 0.22, 1.2, 1.2, C.lapis);
  for (const s of [-1, 1]) { b.cyl(P.x + s * 7.6, y, cz + 4.6, 0.6, 0.5, C.stone, 8); b.cyl(P.x + s * 7.6, y + 0.5, cz + 4.6, 0.16, 1.6, C.woodDark, 6); }
  g.add(b.mesh()); colliders.push({ x: P.x, z: cz - 2.5, r: 8.6 });
  const torch = [-1, 1].map(s => { const f = glowSprite('#ffb040', 2.2); f.position.set(P.x + s * 7.6, y + 2.5, cz + 4.6); g.add(f); return f; });
  const ruler = ctx.people.add({ x: P.x, z: cz - 3.0, y: top + 0.62, ry: 0, color: C.white, hat: C.gold, scale: 1.25 });
  // gods: a sun disc with slow rays
  const sun = new THREE.Group(); sun.position.set(P.x, top + 5.1, cz - 4.55); g.add(sun); const disc = new THREE.Mesh(new THREE.CylinderGeometry(1.25, 1.25, 0.16, 28), MAT.gold.clone()); disc.rotation.x = Math.PI / 2; sun.add(disc);
  const rays = new THREE.Group(); sun.add(rays); for (let k = 0; k < 14; k++) { const m = new THREE.Mesh(new THREE.BoxGeometry(0.12, 1.5, 0.05), MAT.gold); const a = k / 14 * 6.283; m.position.set(Math.sin(a) * 2.2, Math.cos(a) * 2.2, 0); m.rotation.z = -a; rays.add(m); }
  const halo = glowSprite('#ffd26a', 9); halo.position.z = 0.3; sun.add(halo);
  // family: a line of ancestors
  const fam = new THREE.Group(); g.add(fam); const fb = new Batch(92);
  for (let k = 0; k < 4; k++) for (const s of [-1, 1]) { const x = P.x + s * (2.9 + k * 0.0), z = cz - 2.4 + k * 1.75; if (s > 0 && k === 3) continue; fb.box(x, top, z, 0.8, 1.0 - k * 0.1, 0.8, C.limeDark); fb.cyl(x, top + 1.0 - k * 0.1, z, 0.26, 0.75, '#e9dcc0', 7, 0.7); fb.ball(x, top + 1.95 - k * 0.1, z, 0.25, '#e9dcc0'); fb.cyl(x, top + 2.12 - k * 0.1, z, 0.2, 0.2, C.gold, 7, 1.25); }
  fam.add(fb.mesh());
  const famLabel = ctx.labels.add(V(P.x + 2.9, top + 3.0, cz + 0.2), 'A dynasty: parent, child, grandchild', 'chip', { max: 30, show: false });
  // force: soldiers on the steps
  const soldiers = Array.from({ length: 8 }, (_, k) => ctx.people.add({ x: P.x + (k < 4 ? -1 : 1) * (2.2 + (k % 4) * 1.35), z: cz + 1.9 + (k % 4) * 0.5, y: y + 0.55 + (3 - (k % 4)) * 0.3, color: C.red, hat: '#b98a3a', ry: 0, show: 0, shown: 0, sway: 0.2 }));
  const spears = new THREE.Group(); g.add(spears); const sb = new Batch(93); soldiers.forEach(s => { sb.cyl(s.x + 0.32, s.y, s.z + 0.1, 0.03, 2.5, C.wood, 5); sb.cone(s.x + 0.32, s.y + 2.5, s.z + 0.1, 0.08, 0.34, '#b98a3a', 4); sb.cyl(s.x - 0.25, s.y + 0.5, s.z + 0.3, 0.4, 0.07, C.red, 10, 1, 0, Math.PI / 2); }); spears.add(sb.mesh());
  // the people below
  const crowd = Array.from({ length: 12 }, (_, k) => ctx.people.add({ x: P.x - 4.4 + (k % 6) * 1.75 + (k > 5 ? 0.8 : 0), z: cz + 7.4 + (k > 5 ? 1.5 : 0), y: null, ry: Math.PI, color: ['#d2bd8a', C.terra, '#d8c79a', '#b98a5a', C.linen, '#8f9a6a'][k % 6], hat: k % 4 === 0 ? C.straw : null }));
  const guards = [[-6.2, 8], [6.2, 8], [-6.2, 10.4], [6.2, 10.4]].map(([dx, dz]) => ctx.people.add({ x: P.x + dx, z: cz + dz, ry: dx < 0 ? Math.PI / 2 : -Math.PI / 2, color: C.red, hat: '#b98a3a', show: 0, shown: 0 }));
  const store = new THREE.Group(); g.add(store); const stb = new Batch(94); for (let k = 0; k < 5; k++) { pot(stb, P.x + 8.2 + (k % 3) * 0.9, y, cz + 8 + Math.floor(k / 3) * 0.9, 1.5, C.clay); } for (let k = 0; k < 4; k++) sack(stb, P.x + 8.4 + k * 0.7, y, cz + 10.2, 1.2, C.grain); store.add(stb.mesh());
  const say = ctx.labels.add(V(P.x, y + 2.7, cz + 8.2), '', 'chip say', { max: 34 });
  let c = { gods: 0, family: 0, force: 0 }, tg = { gods: 1, family: 0, force: 0 }, follow = 'tradition';
  return {
    apply(v) { for (const k in tg) tg[k] = v.claim === k ? 1 : 0; follow = v.follow; soldiers.forEach(s => s.show = tg.force); famLabel.show = !!tg.family; guards.forEach(s => s.show = follow === 'fear' ? 1 : 0); store.visible = follow === 'stability'; say.el.textContent = { tradition: '"It has always been this way."', stability: '"The ruler keeps order and stores food."', fear: '"The soldiers are watching."' }[follow]; },
    update(t, dt) {
      for (const k in c) c[k] = ease(ctx, c[k], tg[k], dt, 3.5); const still = ctx.reduced();
      sun.visible = c.gods > 0.02; sun.scale.setScalar(Math.max(0.01, c.gods)); if (!still) rays.rotation.z = t * 0.25; halo.material.opacity = c.gods * (0.7 + Math.sin(t * 2) * 0.12); disc.material.emissive.set('#ff9a1e'); disc.material.emissiveIntensity = 0.5 * c.gods;
      fam.visible = c.family > 0.02; fam.scale.y = Math.max(0.01, c.family); fam.position.y = (1 - c.family) * top * 0;
      spears.visible = c.force > 0.5;
      const bow = follow === 'tradition' ? (still ? 0.5 : 0.35 + Math.sin(t * 1.2) * 0.35) : follow === 'fear' ? 0.9 : 0.05; crowd.forEach((p, k) => p.bow = ease(ctx, p.bow, Math.max(0, bow + (still ? 0 : Math.sin(t * 1.2 + k * 0.4) * 0.08)), dt, 4));
      torch.forEach((f, k) => f.scale.setScalar(2 + Math.sin(t * 8 + k * 2) * 0.3));
    }
  };
}

// 10. The Pyramid of People ----------------------------------------------------------------------
export function classes(ctx, stop) {
  const P = PAD.classes, y = P.h, g = new THREE.Group(); ctx.scene.add(g); const N = 7, th = 1.45, cz = P.z - 3;
  const counts = [1, 3, 4, 6, 8, 12, 16], cols = [[C.white, C.gold], [C.white, C.lapis], [C.linen, null], [C.red, '#b98a3a'], [C.terra, null], ['#d2bd8a', C.straw], ['#b9a98a', null]];
  const tiers = []; const r = rng(1010);
  for (let i = 0; i < N; i++) {
    const lvl = N - 1 - i, w = 3.4 + i * 3.3, d = 3.0 + i * 2.2, ty = y - 0.2 + lvl * th, b = new Batch(110 + i);
    b.box(0, 0, 0, w, th, d, i % 2 ? '#e3d3b0' : C.lime); b.box(0, th - 0.16, d / 2 + 0.01, w, 0.16, 0.06, i === 0 ? C.gold : i % 2 ? C.lapis : C.terra);
    b.box(0, 0, d / 2 + 0.55, 1.7, th * 0.5, 1.1, C.limeDark); b.box(0, th * 0.5, d / 2 + 0.28, 1.7, th * 0.5, 0.56, C.limeDark);
    const mat = new THREE.MeshLambertMaterial({ vertexColors: true, emissive: '#ffb21e', emissiveIntensity: 0 }), m = b.mesh(mat); m.position.set(P.x, ty, cz - (N - 1 - i) * 0 - i * 0 + (i - 6) * 0); g.add(m);
    // people stand on the front ledge of each tier (the ledge is the part not covered by the tier above)
    const ledgeZ = cz + d / 2 - 0.6, ppl = [];
    for (let k = 0; k < counts[i]; k++) { const u = counts[i] === 1 ? 0 : (k / (counts[i] - 1) - 0.5), x = P.x + u * (w - 1.6); if (Math.abs(x - P.x) < 1.0 && i > 0) { ppl.push(ctx.people.add({ x: x + (u < 0 ? -1.1 : 1.1), z: ledgeZ - 0.1, y: ty + th, ry: 0, color: cols[i][0], hat: cols[i][1], scale: i === 0 ? 1.25 : 0.95 })); continue; } ppl.push(ctx.people.add({ x, z: ledgeZ - (k % 2) * 0.35, y: ty + th, ry: 0, color: cols[i][0], hat: cols[i][1], scale: i === 0 ? 1.25 : 0.95 })); }
    const label = ctx.labels.add(V(P.x, ty + th + 2.2, ledgeZ), CLASSES[i][0], 'chip big', { max: 44, show: false });
    hitBox(ctx, g, P.x, ty, cz + d / 2 - 0.9, w, th + 1.6, 1.9, { stop, control: 'level', option: String(i) });
    tiers.push({ m, mat, label, e: 0, ppl });
  }
  colliders.push({ x: P.x, z: cz, r: 11.2 }); colliders.push({ x: P.x - 8, z: cz + 3, r: 5 }); colliders.push({ x: P.x + 8, z: cz + 3, r: 5 });
  ctx.labels.add(V(P.x + 4.5, y + N * th + 1.4, cz), 'Most power, fewest people', 'chip warm', { max: 40 });
  ctx.labels.add(V(P.x + 13.5, y + 0.9, cz + 9), 'Most people, least power', 'chip cool', { max: 40 });
  let sel = 0;
  return {
    apply(v) { sel = +v.level; tiers.forEach((q, i) => q.label.show = i === sel); },
    update(t, dt) { tiers.forEach((q, i) => { q.e = ease(ctx, q.e, i === sel ? 1 : 0, dt, 6); q.mat.emissiveIntensity = q.e * (0.42 + (ctx.reduced() ? 0 : Math.sin(t * 3) * 0.1)); q.ppl.forEach((p, k) => p.sway = i === sel ? 3 : 0.5); }); }
  };
}

// 11. The Great Wall and Gate --------------------------------------------------------------------
export function wall(ctx, stop) {
  const W = WALLS[1], g = new THREE.Group(); ctx.scene.add(g); const y = H(0, W.z) - 0.5, r = rng(1111);
  // stone blocks: an instanced wall that can lose blocks as the empire declines
  const bw = 2.0, bh = 1.1, rows = 6, x0 = -25, x1 = 25, blocks = [];
  for (let row = 0; row < rows; row++) for (let x = x0 + (row % 2) * bw / 2; x < x1; x += bw) { if (Math.abs(x + bw / 2) < W.gap + 0.2 && row < 5) continue; const breach = Math.exp(-(((x + 13) / 5) ** 2)) + Math.exp(-(((x - 15) / 4) ** 2)) * 0.8; blocks.push({ x: x + bw / 2, y: y + row * bh, order: clamp(1 - (row / rows) * 0.55 - breach * 0.5 - r() * 0.22, 0.02, 1), s: 1 }); }
  const blockMat = new THREE.MeshLambertMaterial({ color: '#e4d6b4', flatShading: true }), inst = new THREE.InstancedMesh(new THREE.BoxGeometry(bw - 0.05, bh - 0.04, 2.3).translate(0, bh / 2, 0), blockMat, blocks.length); inst.castShadow = true; inst.receiveShadow = true; g.add(inst);
  const col3 = new THREE.Color(); blocks.forEach((q, i) => { const k = 0.9 + r() * 0.2; inst.setColorAt(i, col3.setRGB(k, k, k)); });
  const rubble = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.55, 0), new THREE.MeshLambertMaterial({ color: '#cbbd9c', flatShading: true }), 60); rubble.castShadow = true; g.add(rubble);
  const rub = Array.from({ length: 60 }, (_, i) => ({ x: (i < 34 ? -13 : 15) + (r() - 0.5) * 9, z: W.z + 1.6 + r() * 3.4, s: 0.5 + r() * 0.9, at: 0.2 + r() * 0.7, ry: r() * 6 }));
  const b = new Batch(112);
  for (const s of [-1, 1]) { const x = s * (W.gap + 2.5); b.box(x, y, W.z, 4.8, 10.5, 4.8, '#dccba6'); b.box(x, y + 10.5, W.z, 5.4, 0.4, 5.4, C.limeDark); for (const [dx, dz] of [[-1, -1], [1, -1], [-1, 1], [1, 1], [0, 1], [0, -1]]) b.box(x + dx * 2.3, y + 10.9, W.z + dz * 2.3, 0.9, 0.9, 0.9, '#dccba6'); b.box(x, y + 6, W.z + 2.43, 0.6, 1.3, 0.08, '#3a2b1e'); b.box(x, y + 2, W.z + 2.43, 2.6, 3.4, 0.06, s < 0 ? C.lapis : C.terra); }
  b.box(0, y + 6.6, W.z, W.gap * 2 + 0.4, 1.4, 2.6, '#dccba6'); b.arch(0, y + 3.3, W.z + 1.3, W.gap - 0.1, C.gold, 0, 1.4);
  for (const x of [-25.5, 25.5]) { b.box(x, y, W.z, 1.6, 7.6, 3, C.mud); }
  // granary jars and a treasury chest inside the wall
  const jx = -9.5, jz = W.z + 7; for (let k = 0; k < 3; k++) { b.cyl(jx + k * 2.1, y + 0.4, jz, 0.9, 2.2, C.mudLight, 10, 0.72); } b.box(8.5, y + 0.4, jz, 2.2, 0.9, 1.3, C.woodDark); b.box(8.5, y + 1.3, jz, 2.3, 0.14, 1.4, '#b98a3a');
  g.add(b.mesh()); colliders.push({ x: jx + 2.1, z: jz, r: 3.2 }, { x: 8.5, z: jz, r: 1.7 });
  const grain = [0, 1, 2].map(k => { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.6, 0.6, 0.12, 10), new THREE.MeshLambertMaterial({ color: C.grain })); m.position.set(jx + k * 2.1, y + 2.5, jz); g.add(m); return m; });
  const gold = new THREE.Mesh(new THREE.ConeGeometry(0.9, 1.1, 8).translate(0, 0.55, 0), MAT.gold); gold.position.set(8.5, y + 1.42, jz); g.add(gold);
  const gl1 = ctx.labels.add(V(jx + 2.1, y + 4.0, jz), 'Grain stores', 'chip', { max: 28 }), gl2 = ctx.labels.add(V(8.5, y + 3.3, jz), 'Treasury', 'chip', { max: 28 });
  // doors, flags, guards, cracks, invaders
  const doors = [-1, 1].map(s => { const piv = new THREE.Group(); piv.position.set(s * W.gap, y + 0.5, W.z + 0.9); const db = new Batch(113); db.box(-s * W.gap / 2, 0, 0, W.gap - 0.05, 5.3, 0.22, C.wood); for (let k = 0; k < 3; k++) db.box(-s * W.gap / 2, 0.8 + k * 1.7, 0.12, W.gap - 0.05, 0.22, 0.06, '#b98a3a'); piv.add(db.mesh()); g.add(piv); return { piv, s }; });
  const flags = Array.from({ length: 6 }, (_, k) => { const x = [-23, -14, -6.1, 6.1, 14, 23][k], top = k === 2 || k === 3 ? y + 11.3 : y + rows * bh, fg = new THREE.Group(); fg.position.set(x, top, W.z); const fb = new Batch(114); fb.cyl(0, 0, 0, 0.05, 3.2, C.woodDark, 5); fg.add(fb.mesh()); const cloth = new THREE.Mesh(new THREE.PlaneGeometry(1.7, 0.95).translate(0.85, 0, 0), new THREE.MeshLambertMaterial({ color: k % 2 ? C.red : C.lapis, side: THREE.DoubleSide })); cloth.position.y = 2.7; fg.add(cloth); g.add(fg); return { fg, cloth, s: 1 }; });
  const guards = Array.from({ length: 8 }, (_, k) => ctx.people.add({ x: -21 + k * 6, z: W.z + 0.3, y: y + rows * bh, ry: 0, color: C.red, hat: '#b98a3a', sway: 0.3 }));
  const crackMat = new THREE.MeshBasicMaterial({ color: '#3a2e24', transparent: true, opacity: 0 }), cb = new Batch(115); for (let k = 0; k < 16; k++) { let cx = -22 + r() * 44, cy = y + 5.6; if (Math.abs(cx) < 7) cx += 9; for (let j = 0; j < 6; j++) { cb.box(cx, cy - 0.8, W.z + 1.17, 0.09, 0.9, 0.03, '#3a2e24', 0, 0, (r() - 0.5) * 1.2); cx += (r() - 0.5) * 0.7; cy -= 0.75; } } const cracks = cb.mesh(crackMat, false); g.add(cracks);
  const invaders = Array.from({ length: 9 }, (_, k) => ctx.people.add({ x: -5 + (k % 5) * 2.5, z: W.z - 6 - Math.floor(k / 5) * 2.2, ry: 0, color: '#3b4a6b', hat: '#2a2622', show: 0, shown: 0 }));
  const phase = ctx.labels.add(V(0, y + 10.4, W.z + 1.4), 'Rising', 'chip big', { max: 40 });
  let v = 0, tv = 0, e = empireAt(0), s = e.strength; const m4 = new THREE.Matrix4();
  return {
    apply(val) { tv = val.time; e = empireAt(tv); phase.el.textContent = e.phase; invaders.forEach(p => p.show = tv > 86 ? 1 : 0); guards.forEach((p, k) => p.show = k < Math.round(e.strength * 8) ? 1 : 0); },
    update(t, dt) {
      s = ease(ctx, s, e.strength, dt, 3); const decay = tv > 55 ? clamp((1 - s) / 0.85, 0, 1) : 0, still = ctx.reduced();
      // while rising, the wall is still being built from the bottom up
      const built = tv <= 45 ? 0.45 + 0.55 * clamp((s - 0.35) / 0.65, 0, 1) : 1;
      blocks.forEach((q, i) => { const row = (q.y - y) / bh, on = (tv > 55 ? q.order > decay * 0.72 : row / rows < built + 0.01) ? 1 : 0; q.s = ease(ctx, q.s, on, dt, 5); m4.makeScale(1, Math.max(0.0001, q.s), 1).setPosition(q.x, q.y, W.z); inst.setMatrixAt(i, m4); }); inst.instanceMatrix.needsUpdate = true;
      rub.forEach((q, i) => { const on = decay > q.at ? 1 : 0; m4.makeRotationY(q.ry).scale(new THREE.Vector3(q.s * on, q.s * 0.6 * on, q.s * on)).setPosition(q.x, H(q.x, q.z) + 0.15, q.z); rubble.setMatrixAt(i, m4); }); rubble.instanceMatrix.needsUpdate = true;
      blockMat.color.set('#e9dcba').lerp(new THREE.Color('#a79d8a'), decay * 0.8); crackMat.opacity = smooth(0.1, 0.6, decay); cracks.visible = decay > 0.08;
      grain.forEach(m => m.position.y = y + 0.6 + s * 1.9); gold.scale.setScalar(0.15 + s * 0.95);
      doors.forEach(q => { q.piv.rotation.y = ease(ctx, q.piv.rotation.y, -q.s * (tv > 86 ? 1.25 : 0.0), dt, 2); });
      flags.forEach((q, k) => { const on = s > (k * 0.37 % 1) * 0.8 + 0.12 ? 1 : 0; q.s = ease(ctx, q.s, on, dt, 4); q.fg.scale.setScalar(Math.max(0.001, q.s)); q.cloth.rotation.y = still ? 0.2 : Math.sin(t * 2.2 + k) * 0.35; });
    }
  };
}

// 12. The Hall of Ideas --------------------------------------------------------------------------
export function library(ctx, stop) {
  const P = PAD.library, y = P.h, g = new THREE.Group(); ctx.scene.add(g); const b = new Batch(121), cz = P.z - 4.5;
  for (let k = 0; k < 3; k++) b.box(P.x, y - 0.3 + k * 0.36, cz, 17 - k * 0.9, 0.4, 9.4 - k * 0.9, k % 2 ? C.limeDark : C.lime);
  const top = y + 0.82;
  for (let k = 0; k < 6; k++) { column(b, P.x - 6.75 + k * 2.7, top, cz + 3.4, 5.4, 0.42); column(b, P.x - 6.75 + k * 2.7, top, cz - 3.4, 5.4, 0.42); }
  for (const s of [-1, 1]) for (let k = 1; k < 3; k++) column(b, P.x + s * 6.75, top, cz - 3.4 + k * 2.27, 5.4, 0.42);
  b.box(P.x, top, cz - 0.6, 10.5, 5.2, 4.2, '#e7dcc0'); b.box(P.x, top, cz + 1.52, 1.6, 3.4, 0.1, '#3a2b1e');
  b.box(P.x, top + 5.4, cz, 15.4, 0.7, 8.4, C.lime); b.box(P.x, top + 5.62, cz + 4.22, 15.2, 0.3, 0.06, C.lapis); b.prism(P.x, top + 6.1, cz, 8.4, 2.3, 15.4, '#e7dcc0', Math.PI / 2); b.box(P.x, top + 6.1, cz, 15.8, 0.14, 8.8, C.terra);
  for (const s of [-1, 1]) { cypress(b, P.x + s * 10.5, H(P.x + s * 10.5, cz + 4), cz + 4, 1.3); cypress(b, P.x + s * 10.8, H(P.x + s * 10.8, cz - 2), cz - 2, 1.1); }
  colliders.push({ x: P.x - 4.5, z: cz, r: 5 }, { x: P.x + 4.5, z: cz, r: 5 }, { x: P.x, z: cz - 1, r: 5 });
  const ideas = stop.controls[0].options.map(o => o.id), then = { writing: 'Phoenician letters → our alphabet', numbers: 'Counting in 60s → 60-minute hours', calendar: '365 days → our calendar', laws: 'Written laws → laws for everyone to see', democracy: 'Citizens voting → elections', arches: 'Roman arches → bridges today' };
  const stands = ideas.map((id, i) => {
    const a = (i - 2.5) * 0.44, x = P.x + Math.sin(a) * 7.6, z = P.z + 7.8 - Math.cos(a) * 3.2 - 1.2, sy = H(x, z) - 0.05;
    b.cyl(x, sy, z, 0.62, 0.22, C.limeDark, 8); b.cyl(x, sy + 0.22, z, 0.42, 0.95, C.lime, 8, 0.85); b.cyl(x, sy + 1.17, z, 0.6, 0.14, C.limeDark, 8); colliders.push({ x, z, r: 0.8 });
    const it = new THREE.Group(); it.position.set(x, sy + 1.31, z); g.add(it); const q = new Batch(130 + i);
    if (id === 'writing') { q.box(0, 0.05, 0, 0.62, 0.8, 0.12, '#c69a68', 0, -0.2); const s = sign('A B C', 0.56, 0.3, { bg: '#c69a68', fg: '#4a3220', size: 120, w: 256, h: 140, double: true }); s.position.set(0, 0.5, 0.11); s.rotation.x = -0.2; it.add(s); }
    if (id === 'numbers') { q.cyl(0, 0.42, 0, 0.42, 0.08, '#e9dcc0', 20, 1, 0, Math.PI / 2); for (let k = 0; k < 12; k++) { const aa = k / 12 * 6.283; q.box(Math.sin(aa) * 0.34, 0.42 + Math.cos(aa) * 0.34 - 0.03, 0.06, 0.03, 0.07, 0.02, C.black, 0, 0, -aa); } q.box(0, 0.42, 0.07, 0.03, 0.26, 0.02, C.red); q.box(0.08, 0.4, 0.07, 0.2, 0.03, 0.02, C.red); q.box(0, 0, 0, 0.3, 0.1, 0.2, C.limeDark); }
    if (id === 'calendar') { q.cyl(0, 0.02, 0, 0.46, 0.1, '#d9c9a2', 12); for (let k = 0; k < 12; k++) { const aa = k / 12 * 6.283; q.box(Math.sin(aa) * 0.33, 0.12, Math.cos(aa) * 0.33, 0.1, 0.03, 0.16, k % 3 === 0 ? C.terra : C.lapis, aa); } q.cone(0, 0.12, 0, 0.07, 0.4, C.gold, 4); }
    if (id === 'laws') { q.box(0, 0, 0, 0.42, 0.95, 0.2, '#2b2a2c'); q.dome(0, 0.95, 0, 0.21, 0.2, '#2b2a2c'); for (let k = 0; k < 7; k++) q.box(0, 0.12 + k * 0.1, 0.105, 0.3, 0.025, 0.01, '#8d8a86'); }
    if (id === 'democracy') { pot(q, 0, 0, 0, 1.05, '#b5633c'); for (let k = 0; k < 5; k++) q.ball(0.34 + (k % 2) * 0.13, 0.06, -0.2 + k * 0.11, 0.055, k % 2 ? '#f2eee2' : '#2a2622'); }
    if (id === 'arches') { for (const s of [-1, 1]) q.box(s * 0.36, 0, 0, 0.16, 0.42, 0.3, C.lime); q.arch(0, 0.42, 0, 0.36, C.lime, 0, 1.9); q.box(0, 0.72, 0, 0.14, 0.16, 0.34, C.gold); }
    it.add(q.mesh());
    const glow = glowSprite('#ffe09a', 2.6); glow.position.y = 0.5; it.add(glow);
    hitBox(ctx, g, x, sy, z, 1.5, 2.6, 1.5, { stop, control: 'idea', option: id });
    const label = ctx.labels.add(V(x, sy + 2.75, z), then[id], 'chip', { max: 30, show: false });
    return { it, glow, label, e: 0, y: sy + 1.31 };
  });
  g.add(b.mesh());
  const title = sign('HALL OF IDEAS', 6.4, 0.62, { bg: '#2c5aa0', fg: '#fff4d6', size: 64, w: 1024, h: 100 }); title.position.set(P.x, top + 5.72, cz + 4.26); g.add(title);
  let sel = 0;
  return {
    apply(v) { sel = ideas.indexOf(v.idea); stands.forEach((s, i) => s.label.show = i === sel); },
    update(t, dt) { stands.forEach((s, i) => { s.e = ease(ctx, s.e, i === sel ? 1 : 0, dt, 5); s.it.position.y = s.y + s.e * 0.28; if (!ctx.reduced()) s.it.rotation.y = i === sel ? t * 0.7 : s.it.rotation.y * 0.94; s.glow.material.opacity = s.e * 0.85; s.it.scale.setScalar(1 + s.e * 0.35); }); }
  };
}

// The twelve people to meet, as small statues along the road ---------------------------------------
export function statues(ctx) {
  const g = new THREE.Group(); ctx.scene.add(g); const b = new Batch(141);
  const robe = [C.lapis, C.terra, C.gold, C.turq, C.red, '#d98a2b', C.white, C.terra, C.purple, C.lapis, C.gold, '#d9a441'];
  PEOPLE.forEach((p, i) => {
    const y = H(p.x, p.z) - 0.1, ry = p.x < 0 ? Math.PI / 2 - 0.5 : -Math.PI / 2 + 0.5;
    b.box(p.x, y, p.z, 1.15, 0.25, 1.15, C.limeDark, ry); b.box(p.x, y + 0.25, p.z, 0.9, 0.95, 0.9, C.lime, ry); b.box(p.x, y + 1.2, p.z, 1.05, 0.12, 1.05, C.limeDark, ry);
    b.cyl(p.x, y + 1.32, p.z, 0.34, 1.0, robe[i], 8, 0.6); b.ball(p.x, y + 2.52, p.z, 0.26, '#d8c3a0'); b.cyl(p.x, y + 2.7, p.z, 0.2, 0.2, i % 3 === 0 ? C.gold : robe[(i + 3) % 12], 8, 1.2);
    const plate = sign(p.name.replace('The Bead-maker of ', 'Bead-maker of\n'), 0.84, 0.42, { bg: '#2c5aa0', fg: '#fff4d6', size: 60, w: 512, h: 256 }); plate.position.set(p.x + Math.sin(ry) * 0.46, y + 0.74, p.z + Math.cos(ry) * 0.46); plate.rotation.y = ry; g.add(plate);
    hitBox(ctx, g, p.x, y, p.z, 1.5, 3.1, 1.5, { person: p }); colliders.push({ x: p.x, z: p.z, r: 0.85 });
    p.label = ctx.labels.add(V(p.x, y + 3.25, p.z), 'Meet ' + p.name, 'chip meet', { max: 17, button: true }); p.y = y;
  });
  g.add(b.mesh());
}

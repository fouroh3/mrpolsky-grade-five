// Decimal Avenue: the street, the lamp posts, the houses and the landmarks. Everything is placed from numbers.
// World x = (value - c) * unit(z). The player stays at x = 0, so zooming stretches the whole street around you.
import { THREE, skyDome, clamp, lerp } from '../shared/walk.js';
import { mergeGeos, tint, softTexture, sstep } from '../shared/kit.js';
import { unit, spacingOf, prominence, ticksIn, COLOURS, LANDMARKS, roundTo, fmt, BLOCK } from './model.js';

const HALF = 175;                 // how far along the street (in world units) we draw
const STREET = 7;                 // half-width of the road + pavement the player can walk on
const CAP = 90;                   // most posts or houses we draw for one tier

function postGeo() {
  const g = [tint(new THREE.CylinderGeometry(0.09, 0.13, 4.2, 8).translate(0, 2.1, 0), '#4a5262'), tint(new THREE.BoxGeometry(0.09, 0.09, 1.0).translate(0, 4.2, 0.5), '#4a5262'), tint(new THREE.CylinderGeometry(0.2, 0.2, 0.12, 12).translate(0, 4.22, 1.0), '#4a5262')];
  return mergeGeos(g);
}
function houseGeo() {
  const body = tint(new THREE.BoxGeometry(1, 1, 1).translate(0, 0.5, 0), '#f3ead9');
  const roof = new THREE.ConeGeometry(0.78, 0.5, 4).rotateY(Math.PI / 4).translate(0, 1.25, 0); tint(roof, '#c8553d');
  const door = tint(new THREE.BoxGeometry(0.22, 0.4, 0.06).translate(0, 0.2, 0.5), '#5b4636');
  return mergeGeos([body, roof, door]);
}

export function buildCity(ctx, st) {
  const { scene, quality } = ctx;
  scene.background = new THREE.Color('#bfe0f7'); scene.fog = new THREE.Fog('#cfe6f6', 90, 330);
  const sun = new THREE.Vector3(0.35, 0.8, 0.55).normalize();
  const sky = skyDome({ top: '#4a8be0', mid: '#a9d3f3', bottom: '#e7f2fb', sun }); scene.add(sky);
  scene.add(new THREE.HemisphereLight('#d6e9ff', '#9a9a80', 1.25));
  const dl = new THREE.DirectionalLight('#fff3dc', 2.2); dl.position.copy(sun).multiplyScalar(80); dl.target.position.set(0, 0, 0); scene.add(dl, dl.target);

  // road, pavements and ground
  const road = new THREE.Mesh(new THREE.PlaneGeometry(HALF * 2.6, 9).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: '#3b3f48', roughness: 0.92 })); road.position.set(0, 0.01, 0); scene.add(road);
  for (const s of [-1, 1]) { const p = new THREE.Mesh(new THREE.BoxGeometry(HALF * 2.6, 0.14, 2.6), new THREE.MeshStandardMaterial({ color: '#c9c3b5', roughness: 0.95 })); p.position.set(0, 0.07, s * 5.8); scene.add(p); }
  const grass = new THREE.Mesh(new THREE.PlaneGeometry(HALF * 2.6, 400).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: '#8fb36a', roughness: 1 })); grass.position.set(0, -0.02, 0); scene.add(grass);
  const lane = (() => { const c = document.createElement('canvas'); c.width = 128; c.height = 8; const g = c.getContext('2d'); g.fillStyle = '#e9e4cf'; g.fillRect(0, 0, 64, 8); const t = new THREE.CanvasTexture(c); t.wrapS = THREE.RepeatWrapping; t.wrapT = THREE.ClampToEdgeWrapping; t.repeat.set(HALF * 2.6 / 8, 1); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const dash = new THREE.Mesh(new THREE.PlaneGeometry(HALF * 2.6, 0.22).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: lane, transparent: true, alphaTest: 0.5 })); dash.position.set(0, 0.03, 0); scene.add(dash);
  // the painted number line: wide ticks across the road at every tier
  const tickGeo = new THREE.BoxGeometry(1, 0.05, 1), tickM = []; const tierTicks = [];
  for (let t = 0; t < 4; t++) { const m = new THREE.InstancedMesh(tickGeo, new THREE.MeshStandardMaterial({ color: COLOURS[t], roughness: 0.5, emissive: COLOURS[t], emissiveIntensity: 0.18 }), CAP * 2); m.frustumCulled = false; m.position.y = 0.05 + t * 0.003; scene.add(m); tierTicks.push(m); }
  // lamp posts (one set per tier), houses (one set per tier)
  const pg = postGeo(), hg = houseGeo(), posts = [], houses = [];
  for (let t = 0; t < 4; t++) {
    const pm = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.5, emissive: COLOURS[t], emissiveIntensity: 0.0 }); const mesh = new THREE.InstancedMesh(pg, pm, CAP); mesh.frustumCulled = false; scene.add(mesh); posts.push(mesh);
    const hm = new THREE.InstancedMesh(hg, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.8 }), CAP); hm.frustumCulled = false; scene.add(hm); houses.push(hm);
    const lantern = new THREE.Color(COLOURS[t]); mesh.userData.colour = lantern;
  }
  // lanterns glow in the place colour: separate spheres so we can colour them
  const lanterns = [];
  for (let t = 0; t < 4; t++) { const m = new THREE.InstancedMesh(new THREE.SphereGeometry(0.42, 14, 10), new THREE.MeshBasicMaterial({ color: COLOURS[t] }), CAP); m.frustumCulled = false; scene.add(m); lanterns.push(m); }
  const glowTex = softTexture('dot', 64), glows = [];
  for (let t = 0; t < 4; t++) { const sp = []; for (let i = 0; i < 14; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: COLOURS[t], transparent: true, opacity: 0.55, depthWrite: false, blending: THREE.AdditiveBlending })); s.visible = false; scene.add(s); sp.push(s); } glows.push(sp); }

  // far city skyline (does not move: it is far away)
  { let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647; const sk = new THREE.Group();
    for (let i = 0; i < 70; i++) { const w = 6 + rnd() * 14, h = 10 + rnd() * 50, b = new THREE.Mesh(new THREE.BoxGeometry(w, h, w), new THREE.MeshStandardMaterial({ color: new THREE.Color().setHSL(0.58, 0.18, 0.62 + rnd() * 0.18), roughness: 1 })); b.position.set((rnd() - 0.5) * 620, h / 2, (rnd() < 0.5 ? -1 : 1) * (95 + rnd() * 110)); sk.add(b); } scene.add(sk); }

  // landmarks: a pool of little buildings, reused for whichever are in view
  const lm = []; const POOL = 16;
  for (let i = 0; i < POOL; i++) {
    const g = new THREE.Group(), body = new THREE.Mesh(new THREE.BoxGeometry(6, 4.6, 5.2), new THREE.MeshStandardMaterial({ color: '#e4572e', roughness: 0.7 })), awn = new THREE.Mesh(new THREE.BoxGeometry(7.4, 0.25, 2.2), new THREE.MeshStandardMaterial({ color: '#fff8ea', roughness: 0.6 })), roof = new THREE.Mesh(new THREE.BoxGeometry(7.4, 0.4, 6.4), new THREE.MeshStandardMaterial({ color: '#3a4150', roughness: 0.8 })), door = new THREE.Mesh(new THREE.BoxGeometry(1.3, 2.3, 0.12), new THREE.MeshStandardMaterial({ color: '#4a3a2c' }));
    body.position.y = 2.7; awn.position.set(0, 3.2, 3.9); roof.position.y = 5.6; door.position.set(0, 1.15, 3.04); g.add(body, awn, roof, door); g.visible = false; scene.add(g);
    // the whole building is tappable
    const hit = new THREE.Mesh(new THREE.BoxGeometry(8, 7, 7), new THREE.MeshBasicMaterial({ visible: false })); hit.position.y = 3.5; g.add(hit); ctx.pick(hit, () => st.onLandmark && st.onLandmark(g.userData)); lm.push({ g, body, hit });
  }
  // flags the student drops, and the delivery beacon
  const flagG = new THREE.Group(); const mast = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 3.2, 6).translate(0, 1.6, 0), new THREE.MeshStandardMaterial({ color: '#e7e7e7' })), cloth = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 0.9).translate(0.7, 2.75, 0), new THREE.MeshStandardMaterial({ color: '#ef476f', side: THREE.DoubleSide })); flagG.add(mast, cloth);
  const flags = []; for (let i = 0; i < 3; i++) { const f = flagG.clone(); f.visible = false; scene.add(f); flags.push(f); }
  const beacon = new THREE.Mesh(new THREE.CylinderGeometry(0.7, 0.7, 40, 16, 1, true).translate(0, 20, 0), new THREE.MeshBasicMaterial({ color: '#ffd166', transparent: true, opacity: 0.35, side: THREE.DoubleSide, depthWrite: false, blending: THREE.AdditiveBlending })); beacon.visible = false; scene.add(beacon);
  const parcel = new THREE.Mesh(new THREE.BoxGeometry(1.1, 0.9, 1.1), new THREE.MeshStandardMaterial({ color: '#c78a4b', roughness: 0.7 })); parcel.visible = false; scene.add(parcel);

  // tap the road: where did the student tap, as a number?
  ctx.pick(road, (o, hit) => st.onRoadTap && st.onRoadTap(st.c + hit.point.x / unit(st.zf)));

  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), vS = new THREE.Vector3(), vP = new THREE.Vector3(), upc = new THREE.Color(), one = new THREE.Vector3(1, 1, 1);
  const labelData = [];   // {x, y, z, text, cls} gathered each frame for the chips

  function update(dt, t, P) {
    const z = st.zf, u = unit(z), c = st.c; labelData.length = 0;
    lane.offset.x = -((c * u) / 8) % 1;
    for (let tier = 0; tier < 4; tier++) {
      const sp = spacingOf(z, tier), pr = prominence(z, tier), ticks = pr > 0.02 ? ticksIn(c, z, tier, HALF) : [];
      const n = Math.min(ticks.length, CAP), pm = posts[tier], hm = houses[tier], lt = lanterns[tier], tk = tierTicks[tier];
      const tall = sstep(8, 30, sp);                         // big lamp posts only when the ticks are well spaced
      for (let i = 0; i < n; i++) {
        const v = ticks[i].v, x = (v - c) * u, side = tier === 0 || (ticks[i].k % 2 === 0) ? -1 : 1, zp = side * (STREET - 0.6);
        // painted tick across the road
        const tl = lerp(1.6, 8.8, 1 - tier * 0.22) * clamp(pr * 1.6, 0.2, 1) * (tier === 0 ? 1 : 0.8), tw = (0.16 + 0.34 * tall) * (tier === 0 ? 1.6 : 1) * clamp(pr * 1.4, 0.15, 1);
        vP.set(x, 0, 0); vS.set(tw, 1, tl); m4.compose(vP, q.identity(), vS); tk.setMatrixAt(i, m4);
        // lamp post at the kerb, growing with prominence
        const ph = clamp(pr, 0, 1) * (0.55 + 0.45 * tall); vP.set(x, 0, zp); q.setFromAxisAngle(new THREE.Vector3(0, 1, 0), side < 0 ? Math.PI : 0); vS.set(ph, ph, ph); m4.compose(vP, q, vS); pm.setMatrixAt(i, m4);
        vP.set(x, 4.15 * ph, zp + (side < 0 ? -1.0 : 1.0)); vS.set(ph, ph, ph); q.identity(); m4.compose(vP, q, vS); lt.setMatrixAt(i, m4);
        if (pr > 0.45 && (sp >= 12 || (Math.abs(x) < 18 && tier === Math.round(z) + 1)) && labelData.length < 24 && Math.abs(x) < HALF * 0.8) labelData.push({ x, y: 4.2 * ph + 1.2, z: zp, text: fmt(v, tier), tier, v });
      }
      for (const m of [pm, lt, tk]) { m.count = n; m.instanceMatrix.needsUpdate = true; }
      // houses sit behind the posts, one per tick, small ones that grow as the street stretches
      const hn = pr > 0.3 && tier > 0 ? Math.min(ticks.length, CAP) : 0, hs = clamp(sp * 0.85, 0, 11) * sstep(2.2, 7, sp) * (1 - sstep(70, 220, sp));
      for (let i = 0; i < hn; i++) { const x = (ticks[i].v - c) * u, side = ticks[i].k % 2 === 0 ? 1 : -1, hh = hs * (0.8 + ((ticks[i].k * 37) % 5) * 0.12); vP.set(x, 0, side * (STREET + 3.2 + hs * 0.3)); q.identity(); vS.set(Math.max(hs, 0.001), Math.max(hh, 0.001), Math.max(hs, 0.001)); m4.compose(vP, q.setFromAxisAngle(new THREE.Vector3(0, 1, 0), side > 0 ? Math.PI : 0), vS); hm.setMatrixAt(i, m4); upc.setHSL(0.08 + (tier * 0.17) % 1, 0.35, 0.82 - (ticks[i].k % 3) * 0.04); hm.setColorAt(i, upc); }
      hm.count = hs > 0.02 ? hn : 0; hm.instanceMatrix.needsUpdate = true; if (hm.instanceColor) hm.instanceColor.needsUpdate = true;
      // glows for the biggest posts
      const gs = glows[tier]; for (let i = 0; i < gs.length; i++) { const g = gs[i]; if (i < n && i < gs.length && pr > 0.4) { const x = (ticks[i].v - c) * u; if (Math.abs(x) > 90) { g.visible = false; continue; } const side = tier === 0 || (ticks[i].k % 2 === 0) ? -1 : 1, ph = clamp(pr, 0, 1) * (0.55 + 0.45 * tall); g.visible = true; g.position.set(x, 4.15 * ph, side * (STREET - 0.6) + (side < 0 ? -1.0 : 1.0)); g.scale.setScalar(2.2 * ph + 0.5); } else g.visible = false; }
    }
    // landmarks
    const cands = [];
    for (let n = Math.floor(c - HALF / u) - 1; n <= Math.ceil(c + HALF / u); n++) { if (n < 0 || n > 9) continue; for (const L of LANDMARKS) { const v = roundTo(n + L.f, 3), x = (v - c) * u; if (Math.abs(x) < HALF && z >= L.minZ - 0.35) cands.push({ L, v, x, a: sstep(L.minZ - 0.35, L.minZ, z) }); } }
    cands.sort((a, b) => Math.abs(a.x) - Math.abs(b.x));
    for (let i = 0; i < POOL; i++) { const o = lm[i], cd = cands[i]; if (!cd) { o.g.visible = false; continue; } o.g.visible = true; o.g.position.set(cd.x, 0, -(STREET + 8.2)); o.g.scale.setScalar(Math.max(0.001, cd.a)); o.g.rotation.y = Math.PI; o.body.material.color.set(cd.L.colour); o.g.userData = { name: cd.L.name, v: cd.v }; if (Math.abs(cd.x) < 40 && cd.a > 0.7) labelData.push({ x: cd.x, y: 7.6, z: -(STREET + 8.2), text: cd.L.name, tier: -1, v: cd.v }); }
    // flags
    for (let i = 0; i < flags.length; i++) { const f = flags[i], fl = st.flags[i]; if (!fl) { f.visible = false; continue; } const x = (fl.v - c) * u; f.visible = Math.abs(x) < HALF; f.position.set(x, 0, fl.z || 0); f.rotation.y = Math.sin(t * 2 + i) * 0.08; if (f.visible && Math.abs(x) < 120) labelData.push({ x, y: 3.9, z: fl.z || 0, text: '🚩 ' + fmt(fl.v, fl.d), tier: -2, v: fl.v }); }
    // delivery beacon
    if (st.mission) { const x = (st.mission.to - c) * u, vis = Math.abs(x) < HALF; beacon.visible = vis; parcel.visible = vis; beacon.position.set(x, 0, -(STREET + 3)); parcel.position.set(x, 0.6 + Math.sin(t * 2.4) * 0.15, -(STREET - 0.8)); parcel.rotation.y = t; beacon.scale.set(clamp(spacingOf(z, Math.round(z) + 1) * 0.12, 0.5, 6), 1, clamp(spacingOf(z, Math.round(z) + 1) * 0.12, 0.5, 6)); if (vis && Math.abs(x) < 120) labelData.push({ x, y: 4.8, z: -(STREET - 0.8), text: '📦 ' + fmt(st.mission.to, st.mission.d), tier: -3, v: st.mission.to }); }
    else { beacon.visible = parcel.visible = false; }
    sky.position.set(0, 0, 0);
  }
  return { update, labelData };
}

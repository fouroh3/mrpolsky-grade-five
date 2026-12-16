// The Water Cycle Walk: everything you see. Landscape, sea, river, trees, clouds, vapour, rain and snow.
import { THREE, skyDome, clamp, lerp, smooth } from '../shared/walk.js';
import { sstep, fbm, mergeGeos, tint, softTexture } from '../shared/kit.js';
import { GRID, height, groundAt, riverZ, riverY, riverHalf, RIVER_X0, RIVER_X1, cloudBase, snowLine, CLOUD_THICK, LAPSE_U } from './model.js';

export const SUN_DIR = new THREE.Vector3(-0.55, 0.52, 0.4).normalize();
const FOG = '#cfe2f4';

// ---- water: one shader for the sea and the river ----------------------------------------------------------
function waterMaterial({ river = false }) {
  return new THREE.ShaderMaterial({
    transparent: false,
    uniforms: { t: { value: 0 }, sunDir: { value: SUN_DIR.clone() }, deep: { value: new THREE.Color(river ? '#2a739c' : '#0f4f86') }, shallow: { value: new THREE.Color(river ? '#6db2c6' : '#4fb7c9') }, sky: { value: new THREE.Color('#9fd0f5') }, fog: { value: new THREE.Color(FOG) }, amp: { value: river ? 0.05 : 0.2 }, spark: { value: 1 }, flow: { value: 1 }, river: { value: river ? 1 : 0 } },
    vertexShader: `uniform float t; uniform float amp; uniform float river; varying vec3 vW; varying vec2 vUv; varying float vH;
      float wave(vec2 p){ return sin(p.x*0.33+t*1.2)*0.5 + sin(p.y*0.27+t*0.9)*0.5 + sin((p.x+p.y)*0.62+t*1.9)*0.3 + sin((p.x-p.y)*0.9-t*2.3)*0.15; }
      void main(){ vec3 p = position; vec4 w = modelMatrix*vec4(p,1.0); float h = wave(w.xz)*amp; if(river>0.5) h = sin(w.x*0.8-t*2.5+w.z*0.5)*amp; w.y += h; vW = w.xyz; vUv = uv; vH = h; gl_Position = projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `uniform float t; uniform vec3 sunDir; uniform vec3 deep; uniform vec3 shallow; uniform vec3 sky; uniform vec3 fog; uniform float amp; uniform float spark; uniform float flow; uniform float river; varying vec3 vW; varying vec2 vUv; varying float vH;
      void main(){
        vec2 p = vW.xz; float e = 0.25;
        float a = sin(p.x*0.33+t*1.2)*0.5 + sin((p.x+p.y)*0.62+t*1.9)*0.3, b = sin(p.y*0.27+t*0.9)*0.5 + sin((p.x+p.y)*0.62+t*1.9)*0.3;
        vec3 n = normalize(vec3(-a*amp*1.6 - sin(p.x*1.7+t*3.0)*0.04, 1.0, -b*amp*1.6 - sin(p.y*1.9-t*2.6)*0.04));
        if(river>0.5){ n = normalize(vec3(sin(p.x*1.3-t*3.0*flow)*0.10, 1.0, sin(p.y*1.1+p.x*0.5-t*2.2*flow)*0.10)); }
        vec3 V = normalize(cameraPosition - vW); float d = length(cameraPosition - vW);
        float f = pow(1.0 - max(dot(n,V),0.0), 3.5);
        float shore = river>0.5 ? 0.55 : smoothstep(-96.0,-50.0,vW.x);
        vec3 base = mix(deep, shallow, shore);
        vec3 col = mix(base, sky, clamp(f*0.9+0.08,0.0,1.0));
        vec3 R = reflect(-sunDir, n); float s = pow(max(dot(R,V),0.0), 160.0) * spark;
        col += vec3(1.0,0.93,0.75) * s * 1.6;
        if(river>0.5){ float st = sin(vUv.y*26.0 - t*4.0*flow + sin(vUv.x*9.0)*2.0); col += vec3(0.9,0.97,1.0)*smoothstep(0.86,1.0,st)*0.28*(1.0-smoothstep(25.0,90.0,d)); float edge = smoothstep(0.78,1.0,abs(vUv.x*2.0-1.0)); col = mix(col, vec3(0.93,0.98,1.0), edge*0.5); }
        else { float foam = smoothstep(-52.0,-47.0,vW.x) * (0.5+0.5*sin(vW.x*1.6 - t*1.6 + sin(vW.z*0.4)*2.0)); col = mix(col, vec3(0.96,0.99,1.0), foam*0.55*step(vW.x,-44.0)); }
        float k = smoothstep(70.0, 330.0, d); gl_FragColor = vec4(mix(col, fog, k), 1.0);
      }`,
  });
}

// ---- trees --------------------------------------------------------------------------------------------------
function pineGeo() {
  const parts = [tint(new THREE.CylinderGeometry(0.16, 0.24, 1.4, 6).translate(0, 0.7, 0), '#6b4a2b')];
  [[1.55, 2.6, 1.3], [1.2, 2.3, 2.7], [0.8, 2.0, 4.1]].forEach(([r, h, y], i) => parts.push(tint(new THREE.ConeGeometry(r, h, 7).translate(0, y + h * 0.35, 0), i ? '#2f6b3d' : '#2a5f37')));
  return mergeGeos(parts);
}
function broadGeo() {
  const parts = [tint(new THREE.CylinderGeometry(0.15, 0.22, 1.8, 6).translate(0, 0.9, 0), '#6f4e2e')];
  [[0, 3.0, 0, 1.6, '#5f9a3e'], [0.7, 2.6, 0.3, 1.2, '#6aa846'], [-0.6, 2.7, -0.3, 1.2, '#548c38'], [0.1, 3.7, -0.2, 1.0, '#76b34e']].forEach(([x, y, z, r, c]) => parts.push(tint(new THREE.IcosahedronGeometry(r, 1).translate(x, y, z), c)));
  return mergeGeos(parts);
}

export function buildScene(ctx, weather, keepClear = []) {
  const { scene, renderer, quality } = ctx;
  scene.fog = new THREE.Fog(FOG, 70, 330); scene.background = new THREE.Color(FOG);
  const sky = skyDome({ top: '#3b78d8', mid: '#a6d2f6', bottom: '#d6e8f7', sun: SUN_DIR }); scene.add(sky);
  const hemi = new THREE.HemisphereLight('#bcd8ff', '#7d7a55', 0.85); scene.add(hemi);
  const sunL = new THREE.DirectionalLight('#fff1d6', 2.4); sunL.castShadow = true; scene.add(sunL, sunL.target);
  const sh = quality.low ? 1024 : 2048; sunL.shadow.mapSize.set(sh, sh); const sc = sunL.shadow.camera; sc.left = sc.bottom = -48; sc.right = sc.top = 48; sc.near = 1; sc.far = 220; sunL.shadow.bias = -0.0004; sunL.shadow.normalBias = 0.5;
  renderer.shadowMap.autoUpdate = false;

  // terrain: a detailed middle and a coarse far field
  function terrainMesh(x0, x1, z0, z1, step, drop) {
    const nx = Math.round((x1 - x0) / step), nz = Math.round((z1 - z0) / step), g = new THREE.PlaneGeometry(x1 - x0, z1 - z0, nx, nz); g.rotateX(-Math.PI / 2); g.translate((x0 + x1) / 2, 0, (z0 + z1) / 2);
    const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i); let y = height(x, z); if (drop) y -= 0.45; p.setY(i, y); }
    g.computeVertexNormals(); g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(p.count * 3), 3));
    const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.96, metalness: 0, polygonOffset: !drop, polygonOffsetFactor: -1, polygonOffsetUnits: -1 })); m.receiveShadow = !drop; return m;
  }
  const near = terrainMesh(-96, 176, -84, 84, 1.6, false), far = terrainMesh(-420, 420, -420, 420, 7, true);
  scene.add(far, near);
  const cSand = new THREE.Color('#dccb98'), cGrass = new THREE.Color('#5c9a3c'), cGrass2 = new THREE.Color('#86b04e'), cMead = new THREE.Color('#a4ae63'), cRock = new THREE.Color('#857f74'), cRock2 = new THREE.Color('#6d685f'), cSnow = new THREE.Color('#f4f8ff'), cMud = new THREE.Color('#8b7b58'), c = new THREE.Color();
  function recolor(line) {
    for (const mesh of [near, far]) {
      const g = mesh.geometry, p = g.attributes.position, nrm = g.attributes.normal, col = g.attributes.color;
      for (let i = 0; i < p.count; i++) {
        const x = p.getX(i), y = p.getY(i) + (mesh === far ? 0.45 : 0), z = p.getZ(i), ny = nrm.getY(i), n1 = fbm(x * 0.08, z * 0.08, 3), n2 = fbm(x * 0.5 + 7, z * 0.5, 2);
        c.copy(cGrass).lerp(cGrass2, sstep(-0.2, 0.3, n1)).lerp(cMead, sstep(10, 26, y + n1 * 5));
        c.lerp(cSand, (1 - sstep(0.5, 1.3 + n1 * 0.4, y)) * (1 - sstep(-48, -34, x)));
        const rockAmt = Math.max(sstep(0.86, 0.66, ny), sstep(24, 38, y + n1 * 7)); c.lerp(n2 > 0 ? cRock : cRock2, rockAmt);
        if (x > RIVER_X0 - 6 && x < RIVER_X1) { const t = Math.abs(z - riverZ(x)) / riverHalf(x); if (t < 1.7) c.lerp(cMud, 1 - sstep(1.1, 1.7, t)); }
        const sn = sstep(line - 3.5, line + 1.5, y + n2 * 2.2) * sstep(0.55, 0.8, ny + 0.25); if (sn > 0) c.lerp(cSnow, sn);
        const k = 0.94 + n2 * 0.08; col.setXYZ(i, c.r * k, c.g * k, c.b * k);
      }
      col.needsUpdate = true;
    }
  }
  recolor(snowLine(weather.temp));

  // sea and river
  const seaMat = waterMaterial({}), sea = new THREE.Mesh(new THREE.PlaneGeometry(700, 700, 180, 180).rotateX(-Math.PI / 2).translate(-380, 0, 0), seaMat); scene.add(sea);
  const riverMat = waterMaterial({ river: true });
  const rv = [], idx = [], uv = []; let len = 0;
  for (let x = RIVER_X1, i = 0; x >= RIVER_X0; x -= 1, i++) {
    const z = riverZ(x), dz = riverZ(x - 0.5) - riverZ(x + 0.5), L = Math.hypot(1, dz), hw = riverHalf(x) * 1.04, y = riverY(x) + 0.03;
    rv.push(x - dz * hw / L, y, z - hw / L, x + dz * hw / L, y, z + hw / L); uv.push(0, len, 1, len); len += 1;
    if (i > 0) { const a = (i - 1) * 2; idx.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); }
  }
  const rg = new THREE.BufferGeometry(); rg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(rv), 3)); rg.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(uv), 2)); rg.setIndex(idx);
  const river = new THREE.Mesh(rg, riverMat); river.frustumCulled = false; scene.add(river);

  // trees: a dense forest for stop 2 and scattered ones elsewhere
  const pine = new THREE.InstancedMesh(pineGeo(), new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9 }), 260), broad = new THREE.InstancedMesh(broadGeo(), new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9 }), 260);
  pine.castShadow = broad.castShadow = true; const trees = []; let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  function tryTree(x, z, forest) { if (keepClear.some(a => Math.hypot(a[0] - x, a[1] - z) < 8)) return false; const h = GRID.at(x, z); if (h == null || h < 1 || h > 30) return false; const e = 1.2, sl = Math.hypot(GRID.at(x + e, z) - GRID.at(x - e, z), GRID.at(x, z + e) - GRID.at(x, z - e)) / (2 * e); if (sl > 0.7) return false; if (x > RIVER_X0 && x < RIVER_X1 && Math.abs(z - riverZ(x)) < riverHalf(x) * 2.6) return false; trees.push({ x, z, y: h - 0.1, forest, kind: h > 13 || rnd() < 0.3 ? 0 : 1, s: 0.5 + rnd() * 0.55, r: rnd() * 6.28 }); return true; }
  for (let n = 0, k = 0; k < 150 && n < 3000; n++) if (tryTree(-44 + rnd() * 50, 6 + rnd() * 46, true)) k++;
  for (let n = 0, k = 0; k < 190 && n < 4000; n++) { const x = -40 + rnd() * 150, z = -78 + rnd() * 156; if (x > -44 && x < 6 && z > 4 && z < 54) continue; if (fbm(x * 0.03 + 5, z * 0.03, 2) < -0.05) continue; if (tryTree(x, z, false)) k++; }
  const dummy = new THREE.Object3D(), tc = new THREE.Color();
  function layoutTrees(forestOn) { let ip = 0, ib = 0; for (const t of trees) { const on = !t.forest || forestOn; dummy.position.set(t.x, t.y, t.z); dummy.rotation.set(0, t.r, 0); dummy.scale.setScalar(on ? t.s : 0.0001); dummy.updateMatrix(); const m = t.kind === 0 ? pine : broad, i = t.kind === 0 ? ip++ : ib++; m.setMatrixAt(i, dummy.matrix); tc.setHSL(0.27 + rnd() * 0.05, 0.5, 0.85 + rnd() * 0.25); m.setColorAt(i, tc); } pine.count = ip; broad.count = ib; pine.instanceMatrix.needsUpdate = broad.instanceMatrix.needsUpdate = true; if (pine.instanceColor) pine.instanceColor.needsUpdate = broad.instanceColor.needsUpdate = true; }
  layoutTrees(true); scene.add(pine, broad);

  // clouds: soft sprites that sit at the cloud base and thicken with humidity
  const puffTex = softTexture('puff', 160), dotTex = softTexture('dot', 64), clouds = [];
  const cluster = (cx, cz, rx, rz, n, wgt) => { for (let i = 0; i < n; i++) { const m = new THREE.SpriteMaterial({ map: puffTex, transparent: true, depthWrite: false, opacity: 0 }); const s = new THREE.Sprite(m); const sc = 22 + rnd() * 26; s.scale.set(sc * 1.7, sc * 0.85, 1); const o = { s, m, x: cx + (rnd() * 2 - 1) * rx, z: cz + (rnd() * 2 - 1) * rz, yo: rnd(), w: wgt * (0.6 + rnd() * 0.4), sc }; s.position.set(o.x, 30, o.z); scene.add(s); clouds.push(o); } };
  cluster(100, -20, 60, 60, 38, 1); cluster(-110, 0, 60, 80, 16, 0.85); cluster(10, -10, 60, 70, 14, 0.7); cluster(150, 50, 40, 30, 8, 0.8);

  // vapour: tiny glowing motes that rise from the sea and the forest
  const NV = 1500, vpos = new Float32Array(NV * 3), vcol = new Float32Array(NV * 3), vstate = [];
  for (let i = 0; i < NV; i++) vstate.push({ k: i % 5 === 0 ? 1 : 0, u: rnd(), vy: 2 + rnd() * 2.6, ph: rnd(), alt: rnd() });
  const vg = new THREE.BufferGeometry(); vg.setAttribute('position', new THREE.BufferAttribute(vpos, 3)); vg.setAttribute('color', new THREE.BufferAttribute(vcol, 3));
  const vapour = new THREE.Points(vg, new THREE.PointsMaterial({ size: 0.9, map: dotTex, vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, sizeAttenuation: true })); vapour.frustumCulled = false; scene.add(vapour);
  const forestTrees = trees.filter(t => t.forest);
  function spawnVapour(i) { const v = vstate[i]; if (v.k === 0) { vpos[i * 3] = -125 + rnd() * 70; vpos[i * 3 + 1] = 0.4; vpos[i * 3 + 2] = -50 + rnd() * 100; } else { const t = forestTrees[(rnd() * forestTrees.length) | 0]; vpos[i * 3] = t.x + (rnd() - 0.5) * 2; vpos[i * 3 + 1] = t.y + 3.4 * t.s; vpos[i * 3 + 2] = t.z + (rnd() - 0.5) * 2; } }
  for (let i = 0; i < NV; i++) { spawnVapour(i); vpos[i * 3 + 1] += rnd() * 20; }

  // rain and snow: they fall from the cloud layer over the mountain and change at the snow line
  const NP = 2600, ppos = new Float32Array(NP * 3), rainPos = new Float32Array(NP * 6), snowPos = new Float32Array(NP * 3), pst = [];
  for (let i = 0; i < NP; i++) { pst.push({ vy: 0.7 + rnd() * 0.6, dr: (rnd() - 0.5) * 0.8 }); ppos[i * 3] = 40 + rnd() * 140; ppos[i * 3 + 1] = 20 + rnd() * 20; ppos[i * 3 + 2] = -70 + rnd() * 120; }
  const rg2 = new THREE.BufferGeometry(); rg2.setAttribute('position', new THREE.BufferAttribute(rainPos, 3)); const rain = new THREE.LineSegments(rg2, new THREE.LineBasicMaterial({ color: '#b8dcff', transparent: true, opacity: 0.6, depthWrite: false })); rain.frustumCulled = false; scene.add(rain);
  const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.BufferAttribute(snowPos, 3)); const snow = new THREE.Points(sg, new THREE.PointsMaterial({ size: 0.55, map: dotTex, color: '#ffffff', transparent: true, depthWrite: false, sizeAttenuation: true })); snow.frustumCulled = false; scene.add(snow);

  // the air parcel for stop 3, and a ring that marks the cloud base
  const parcel = new THREE.Group(); const glass = new THREE.Mesh(new THREE.SphereGeometry(3.4, 28, 20), new THREE.MeshStandardMaterial({ color: '#bfe3ff', transparent: true, opacity: 0.28, roughness: 0.1, metalness: 0, emissive: '#5aa8ff', emissiveIntensity: 0.35, depthWrite: false })); parcel.add(glass);
  const pcl = []; for (let i = 0; i < 7; i++) { const m = new THREE.SpriteMaterial({ map: puffTex, transparent: true, depthWrite: false, opacity: 0 }); const s = new THREE.Sprite(m); s.position.set((rnd() - 0.5) * 3.4, (rnd() - 0.5) * 2.2, (rnd() - 0.5) * 3.4); s.scale.set(5.5, 4, 1); parcel.add(s); pcl.push(m); }
  const pdrops = new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(new Float32Array(Array.from({ length: 90 }, () => (rnd() - 0.5) * 4.6)), 3)), new THREE.PointsMaterial({ size: 0.28, map: dotTex, color: '#ffffff', transparent: true, opacity: 0, depthWrite: false })); parcel.add(pdrops);
  parcel.position.set(36, 14, -42); scene.add(parcel);
  const ring = new THREE.Mesh(new THREE.RingGeometry(9, 9.6, 64).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0.55, side: THREE.DoubleSide, depthWrite: false })); ring.position.set(36, 21, -42); scene.add(ring);
  const ring2 = new THREE.Mesh(new THREE.CircleGeometry(9, 64).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#dff0ff', transparent: true, opacity: 0.12, side: THREE.DoubleSide, depthWrite: false })); ring.add(ring2);

  // floating leaves on the river
  const leafGeo = new THREE.SphereGeometry(0.5, 10, 6).scale(1.5, 0.12, 0.8), leafMat = new THREE.MeshStandardMaterial({ color: '#d9822b', roughness: 0.6 }), leaves = [];
  const along = x => ({ x, y: riverY(x) + 0.18, z: riverZ(x) });

  const env = { sunAmt: 0.8 };
  function applySun(s) {
    env.sunAmt = s; sunL.intensity = lerp(0.3, 2.6, s); hemi.intensity = lerp(0.55, 0.9, s); renderer.toneMappingExposure = lerp(0.8, 1.04, s);
    const u = sky.material.uniforms; u.top.value.set(s < 0.15 ? '#6a7f9c' : '#3b78d8').lerp(new THREE.Color('#3b78d8'), clamp(s * 1.3, 0, 1)); u.sunOn.value = clamp(s * 1.3, 0, 1);
    seaMat.uniforms.spark.value = s; sunL.shadow.needsUpdate = true;
  }
  applySun(weather.sun);

  let vt = 0, shadowT = 0, lastSx = 1e9, lastSz = 1e9, cloudBaseNow = cloudBase(weather.humidity), snowNow = snowLine(weather.temp);
  const col = new THREE.Color(), grey = new THREE.Color('#8f9aa8'), white = new THREE.Color('#ffffff');
  const flowOf = w => 0.4 + w.precip * 1.1;

  function update(dt, t, P, w, view) {
    seaMat.uniforms.t.value = t; riverMat.uniforms.t.value = t; riverMat.uniforms.flow.value = flowOf(w);
    cloudBaseNow += (cloudBase(w.humidity) - cloudBaseNow) * Math.min(1, dt * 1.5);
    const line = snowLine(w.temp); if (Math.abs(line - snowNow) > 0.25) { snowNow = line; recolor(line); }
    // clouds
    const amt = w.cloud, thick = CLOUD_THICK * (0.6 + w.humidity * 0.5);
    const dark = clamp(w.precip * 1.4, 0, 1);
    for (const o of clouds) {
      o.s.position.y = cloudBaseNow + o.yo * thick * 0.8 + o.sc * 0.2; o.s.position.x = o.x + Math.sin(t * 0.02 + o.z) * 3; o.s.position.z = o.z;
      const d = Math.hypot(o.s.position.x - P.x, o.s.position.y - P.y, o.s.position.z - P.z);
      o.m.opacity = clamp(amt * o.w * (0.55 + (1 - o.yo) * 0.35), 0, 0.92) * sstep(14, 40, d); col.copy(white).lerp(grey, dark * (1 - o.yo * 0.6)); o.m.color.copy(col);
    }
    // vapour
    const seaFrac = clamp(w.evap * 1.25, 0, 1), forFrac = clamp(w.evap * 1.25 * view.forest, 0, 1);
    for (let i = 0; i < NV; i++) {
      const v = vstate[i], on = v.u < (v.k === 0 ? seaFrac : forFrac);
      if (!on) { vcol[i * 3] = vcol[i * 3 + 1] = vcol[i * 3 + 2] = 0; continue; }
      vpos[i * 3 + 1] += v.vy * dt * (v.k ? 0.8 : 1); vpos[i * 3] += 1.1 * dt; vpos[i * 3 + 2] += Math.sin(t * 0.7 + v.ph * 9) * 0.3 * dt;
      const y = vpos[i * 3 + 1], base = cloudBaseNow; if (y > base + 1) { spawnVapour(i); continue; }
      const f = Math.min(1, y / 2.5) * (1 - sstep(base - 5, base, y)) * 0.55; vcol[i * 3] = f * 0.8; vcol[i * 3 + 1] = f * 0.92; vcol[i * 3 + 2] = f;
    }
    vg.attributes.position.needsUpdate = vg.attributes.color.needsUpdate = true;
    // precipitation
    const active = Math.floor(NP * w.precip), thickP = CLOUD_THICK;
    for (let i = 0; i < NP; i++) {
      let x = ppos[i * 3], y = ppos[i * 3 + 1], z = ppos[i * 3 + 2];
      if (i >= active) { rainPos[i * 6] = rainPos[i * 6 + 3] = 0; rainPos[i * 6 + 1] = rainPos[i * 6 + 4] = -999; rainPos[i * 6 + 2] = rainPos[i * 6 + 5] = 0; snowPos[i * 3 + 1] = -999; continue; }
      const sn = y > line, vy = (sn ? 3.4 : 17) * pst[i].vy;
      y -= vy * dt; x += (sn ? pst[i].dr * 1.2 : 2.2) * dt + 0.5 * dt; const g = GRID.at(x, z);
      if (g == null || y < g + 0.05 || y < 0.1) { x = 30 + Math.random() * 150; z = -70 + Math.random() * 125; y = cloudBaseNow + Math.random() * thickP; }
      ppos[i * 3] = x; ppos[i * 3 + 1] = y; ppos[i * 3 + 2] = z;
      {
        if (sn) { snowPos[i * 3] = x; snowPos[i * 3 + 1] = y; snowPos[i * 3 + 2] = z; rainPos[i * 6 + 1] = rainPos[i * 6 + 4] = -999; }
        else { rainPos[i * 6] = x; rainPos[i * 6 + 1] = y; rainPos[i * 6 + 2] = z; rainPos[i * 6 + 3] = x - 0.12; rainPos[i * 6 + 4] = y + 1.15; rainPos[i * 6 + 5] = z; snowPos[i * 3 + 1] = -999; }
      }
    }
    rg2.attributes.position.needsUpdate = sg.attributes.position.needsUpdate = true;
    // parcel and ring
    ring.position.y = cloudBaseNow; ring.material.opacity = 0.4 + 0.15 * Math.sin(t * 2);
    // leaves
    for (let i = leaves.length - 1; i >= 0; i--) { const L = leaves[i]; L.x -= (2.6 + 5.5 * flowOf(w)) * dt; if (L.x < RIVER_X0 + 2) { scene.remove(L.m); leaves.splice(i, 1); L.done && L.done(); continue; } const p = along(L.x); L.m.position.set(p.x, p.y, p.z + Math.sin(t * 1.3 + i) * riverHalf(p.x) * 0.25); L.m.rotation.y = t * 0.6 + i; L.t += dt; }
    // shadow follows the player, refreshed when they have moved or every so often
    shadowT += dt; if (Math.hypot(P.x - lastSx, P.z - lastSz) > 4 || shadowT > 1.5) { shadowT = 0; lastSx = P.x; lastSz = P.z; sunL.target.position.set(P.x, P.ground, P.z); sunL.position.copy(sunL.target.position).addScaledVector(SUN_DIR, 110); sunL.target.updateMatrixWorld(); sunL.shadow.needsUpdate = true; }
    sky.position.set(P.x, 0, P.z);
  }
  return { update, applySun, layoutTrees, parcel, glass, pcl, pdrops, ring, leaves, leafGeo, leafMat, along, cloudBaseNow: () => cloudBaseNow, flowOf, env, sunL, trees, recolor, shadowDirty: () => { sunL.shadow.needsUpdate = true; } };
}

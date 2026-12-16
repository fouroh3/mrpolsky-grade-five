// The landscape of the Crossroads: terrain, river, sky, light, and all the scenery that never changes.
import { THREE, Batch, C, palm, tree, cypress, rock, house, softTexture, TERRAIN_TEX, PHOTO } from './kit.js';
import { WORLD, heightAt, riverZ, roadDist, PADS, VOLCANO, WALLS, BRIDGES, DIG_PIT, PAD, colliders, fbm, noise, rng, smooth, lerp, clamp, DEG } from './terrain.js';

const col = (hex) => new THREE.Color(hex);
const mix = (a, b, t) => a.clone().lerp(b, clamp(t, 0, 1));

export { PHOTO };
export function buildTerrain(scene, env) {
  const step = 2, nx = Math.round((WORLD.maxX - WORLD.minX) / step), nz = Math.round((WORLD.maxZ - WORLD.minZ) / step);
  const g = new THREE.PlaneGeometry(WORLD.maxX - WORLD.minX, WORLD.maxZ - WORLD.minZ, nx, nz); g.rotateX(-Math.PI / 2);
  g.translate((WORLD.maxX + WORLD.minX) / 2, 0, (WORLD.maxZ + WORLD.minZ) / 2);
  const p = g.attributes.position, colors = new Float32Array(p.count * 3);
  const cDry = col('#cbb26c'), cLush = col('#86a94f'), cDeep = col('#6f9a45'), cSand = col('#dcc891'), cBed = col('#77704c'), cRock = col('#a8997f'), cHigh = col('#c2b396'), cPeak = col('#ded3bd'),
    cBasalt = col('#40362f'), cCrater = col('#241a1a'), cRoad = col('#d8c08e'), cPave = col('#cdb98f'), cPad = col('#cfb486');
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), z = p.getZ(i), h = heightAt(x, z); p.setY(i, h);
    const d = Math.abs(z - riverZ(x)), n = fbm(x * 0.11 + 5, z * 0.11 + 9);
    const sl = Math.hypot(heightAt(x + 1.2, z) - h, heightAt(x, z + 1.2) - h) / 1.2;
    let c = mix(cDry, cLush, smooth(44, 8, d) * 0.9 + (n - 0.5) * 0.5);
    c = mix(c, cDeep, smooth(16, 5, d) * 0.5);
    if (z > -30) c = mix(c, col('#b9a862'), smooth(-30, -8, z) * 0.55);
    c = mix(c, cSand, smooth(0.75, 0.2, h) * 0.9);
    c = mix(c, cBed, smooth(-0.2, -1.2, h));
    c = mix(c, cRock, smooth(0.45, 0.95, sl));
    c = mix(c, cHigh, smooth(11, 19, h)); c = mix(c, cPeak, smooth(22, 31, h) * 0.7);
    const dv = Math.hypot(x - VOLCANO.x, z - VOLCANO.z);
    if (dv < VOLCANO.r + 6) { c = mix(c, cBasalt, smooth(VOLCANO.r + 6, VOLCANO.r * 0.55, dv) * 0.92); c = mix(c, cCrater, smooth(8, 3, dv)); }
    if (z < WALLS[0].z && z > WALLS[1].z && Math.abs(x) < 64) c = mix(c, cPave, 0.72);
    for (const q of PADS) { const dq = Math.hypot(x - q.x, z - q.z); if (dq < q.r + 3) c = mix(c, cPad, smooth(q.r + 3, q.r - 2, dq) * 0.75); }
    const rd = roadDist(x, z); c = mix(c, cRoad, smooth(2.7, 1.3, rd) * 0.92);
    if (Math.abs(x - DIG_PIT.x) < DIG_PIT.half + 1 && Math.abs(z - DIG_PIT.z) < DIG_PIT.half + 1) c = mix(c, col('#b08a5a'), 0.8);
    const k = 0.9 + n * 0.16 + (noise(x * 1.7, z * 1.7) - 0.5) * 0.16;
    colors[i * 3] = c.r * k; colors[i * 3 + 1] = c.g * k; colors[i * 3 + 2] = c.b * k;
  }
  g.setAttribute('color', new THREE.BufferAttribute(colors, 3)); g.computeVertexNormals();
  const mat = new THREE.MeshLambertMaterial({ vertexColors: true });
  const U = env.uniforms = { uDry: { value: 0 }, uAsh: { value: 0 }, uAshC: { value: new THREE.Vector2(PAD.nature.x, PAD.nature.z) }, uGrid: { value: 0 }, uGridA: { value: 0 }, uOrigin: { value: new THREE.Vector2(PAD.survey.x, PAD.survey.z) }, uWet: { value: -5 }, uDetail: { value: 1 }, uSand: TERRAIN_TEX };
  mat.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, U);
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWP;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvWP=(modelMatrix*vec4(transformed,1.0)).xyz;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vWP;uniform float uDry,uAsh,uGrid,uGridA,uWet,uDetail;uniform sampler2D uSand;uniform vec2 uAshC,uOrigin;\nfloat tH(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}\nfloat tN(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(tH(i),tH(i+vec2(1.,0.)),f.x),mix(tH(i+vec2(0.,1.)),tH(i+1.),f.x),f.y);}\nfloat tF(vec2 p){return tN(p)*.5+tN(p*2.03+7.1)*.3+tN(p*4.1+3.7)*.2;}\nfloat tG=0.;')
      .replace('#include <color_fragment>', `#include <color_fragment>
      if(uDetail>.5){ vec2 q=vWP.xz; float near=smoothstep(38.,6.,distance(cameraPosition,vWP)), sandy=1.-smoothstep(0.,.12,diffuseColor.g-diffuseColor.r);
        float blot=tF(q*.045), mid=tF(q*.31+4.), fine=tN(q*5.2)*.6+tN(q*13.)*.4;
        float rip=sin((q.x*.8+q.y*.35)*4.2+tF(q*.5)*7.)*.5+.5;
        { vec3 st=texture2D(uSand,q/5.5).rgb; float sl=dot(st,vec3(.3,.6,.1))/.34; diffuseColor.rgb*=mix(1.,clamp(sl,.55,1.5),smoothstep(90.,8.,distance(cameraPosition,vWP))*sandy*.85+.1*smoothstep(90.,8.,distance(cameraPosition,vWP))); }
        diffuseColor.rgb*=(.8+.4*blot)*(.9+.2*mid)*mix(1.,.9+.2*fine,near);
        diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(1.05,1.01,.92),smoothstep(.55,.8,tF(q*.09+9.))*.7);
        diffuseColor.rgb*=1.-sandy*near*.07*smoothstep(.4,.9,rip);
        tG=(.5+.5*near)*(sandy*.05*rip+.06*mid); }
      float lum=dot(diffuseColor.rgb,vec3(.3,.6,.1));
      float green=smoothstep(0.0,0.10,diffuseColor.g-diffuseColor.r);
      diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.70,.42)*(0.42+lum*1.25),uDry*green);
      diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.50,.49,.48)*(0.55+lum),uAsh*smoothstep(95.,30.,distance(vWP.xz,uAshC))*.92);
      diffuseColor.rgb*=mix(1.0,0.62,smoothstep(uWet+.25,uWet-.05,vWP.y)*step(-200.,uWet));
      if(uGridA>0.01){
        float c=uGrid<1.5?(vWP.z-uOrigin.y)/${DEG.toFixed(1)}:(uGrid<2.5?(vWP.x-uOrigin.x)/${DEG.toFixed(1)}:vWP.y/2.0);
        float dist=abs(fract(c-0.5)-0.5);float wpx=max(fwidth(c),1e-5);float wd=uGrid<2.5?0.03:0.06;
        float line=1.0-smoothstep(max(wd,wpx*0.9),max(wd,wpx*0.9)+wpx*1.2,dist);line*=clamp(0.5/wpx*wd,0.7,1.0);
        vec3 lc=uGrid<1.5?vec3(.82,.16,.10):(uGrid<2.5?vec3(.10,.30,.82):vec3(.45,.20,.55));
        diffuseColor.rgb=mix(diffuseColor.rgb,lc,line*.9*uGridA);
      }`).replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
      { vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition),r1=cross(sy,normal),r2=cross(normal,sx);float det=dot(sx,r1);
        vec3 grad=sign(det)*(dFdx(tG)*r1+dFdy(tG)*r2);normal=normalize(abs(det)*normal-1.4*grad); }`);
  };
  const mesh = new THREE.Mesh(g, mat); mesh.receiveShadow = true; scene.add(mesh);
  return mesh;
}

export function buildSky(scene, env) {
  const mat = new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { top: { value: col('#3f7fd0') }, hor: { value: col('#f3dcae') }, sunDir: { value: new THREE.Vector3(0.5, 0.5, 0.4).normalize() }, sunCol: { value: col('#fff1c9') }, haze: { value: 0 } },
    vertexShader: 'varying vec3 vD;void main(){vD=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}',
    fragmentShader: `varying vec3 vD;uniform vec3 top,hor,sunDir,sunCol;uniform float haze;
      void main(){float h=clamp(vD.y,0.,1.);vec3 c=mix(hor,top,pow(h,.55));
      float s=max(dot(normalize(vD),sunDir),0.);c+=sunCol*(pow(s,340.)*1.6+pow(s,14.)*.22);
      c=mix(c,vec3(.42,.38,.36),haze*(1.-h*.5));gl_FragColor=vec4(c,1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      }`
  });
  const sky = new THREE.Mesh(new THREE.SphereGeometry(520, 24, 14), mat); sky.frustumCulled = false; scene.add(sky);
  env.sky = mat;
  // a few drifting clouds
  const b = new Batch(3), r = rng(5);
  for (let i = 0; i < 11; i++) { const x = (r() - 0.5) * 520, z = -120 + (r() - 0.5) * 560, y = 78 + r() * 34, s = 9 + r() * 10; for (let k = 0; k < 5; k++) b.ball(x + (k - 2) * s * 0.7, y + (k % 2) * s * 0.18, z + (r() - 0.5) * s, s * (0.55 + r() * 0.5), '#ffffff', 0.42); }
  const clouds = b.mesh(new THREE.MeshLambertMaterial({ vertexColors: true, emissive: '#b9b2a6', emissiveIntensity: 0.55, fog: false }), false); scene.add(clouds); env.clouds = clouds;
  return sky;
}

// A soft sky to light and reflect in the shaded materials.
export function buildEnvMap(renderer, scene) {
  const sc = new THREE.Scene(), m = new THREE.ShaderMaterial({ side: THREE.BackSide, vertexShader: 'varying vec3 vD;void main(){vD=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}', fragmentShader: 'varying vec3 vD;void main(){float h=vD.y;vec3 c=h>0.?mix(vec3(1.,.93,.78),vec3(.42,.62,.95),pow(h,.5)):mix(vec3(.82,.7,.5),vec3(.5,.4,.28),-h);float s=max(dot(normalize(vD),normalize(vec3(.6,.75,.45))),0.);c+=vec3(1.,.9,.7)*pow(s,24.)*2.;gl_FragColor=vec4(c,1.);}' });
  sc.add(new THREE.Mesh(new THREE.SphereGeometry(10, 24, 12), m)); const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(sc, 0.04).texture; pm.dispose();
}
export function buildLights(scene, env, quality) {
  const hemi = new THREE.HemisphereLight('#cfe2ff', '#b89a6a', 0.8); scene.add(hemi);
  const sun = new THREE.DirectionalLight('#ffe3b4', 2.7); sun.castShadow = quality.shadows;
  const size = quality.shadowSize; sun.shadow.mapSize.set(size, size);
  Object.assign(sun.shadow.camera, { left: -62, right: 62, top: 62, bottom: -62, near: 1, far: 260 }); sun.shadow.bias = -0.0012; sun.shadow.normalBias = 0.3;
  scene.add(sun, sun.target); env.sun = sun; env.hemi = hemi; env.sunOffset = new THREE.Vector3(70, 92, 58);
}

export function buildWater(scene, env) {
  const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); g.fillStyle = '#ffffff'; g.fillRect(0, 0, 128, 128);
  const r = rng(21); for (let i = 0; i < 90; i++) { g.strokeStyle = `rgba(${r() > 0.5 ? '255,255,255' : '40,90,120'},${0.10 + r() * 0.16})`; g.lineWidth = 1 + r() * 2; const x = r() * 128, y = r() * 128, w = 10 + r() * 26; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + w / 2, y + (r() - 0.5) * 5, x + w, y); g.stroke(); }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(26, 14); t.colorSpace = THREE.SRGBColorSpace;
  const mat = new THREE.MeshPhongMaterial({ color: '#3f93b8', map: t, transparent: true, opacity: 0.86, shininess: 90, specular: '#fff3d0' });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(WORLD.maxX - WORLD.minX, 104), mat); m.rotation.x = -Math.PI / 2; m.position.set(0, -0.8, -62); m.receiveShadow = true; scene.add(m);
  env.water = m; env.waterTex = t;
}

export function buildScenery(scene, env) {
  const b = new Batch(11), r = rng(77), H = heightAt;
  // bridge
  for (const B of BRIDGES) {
  const zc = (B.z0 + B.z1) / 2, len = B.z1 - B.z0;
  b.box(B.x, B.y - 0.22, zc, B.half * 2, 0.22, len, C.wood);
  for (let z = B.z0 + 0.4; z < B.z1; z += 0.9) b.box(B.x, B.y - 0.02, z, B.half * 2 + 0.1, 0.06, 0.7, z % 1.8 < 0.9 ? '#a8794a' : '#96693c');
  for (const s of [-1, 1]) {
    for (let z = B.z0; z <= B.z1 + 0.01; z += 3) { b.cyl(B.x + s * B.half, -2.6, z, 0.16, B.y + 3.5, C.woodDark, 6); }
    b.box(B.x + s * B.half, B.y + 0.75, zc, 0.1, 0.1, len, C.woodDark); b.box(B.x + s * B.half, B.y + 0.4, zc, 0.07, 0.07, len, C.wood);
  }
  for (const [za, zb] of [[B.z0 - 4, B.z0], [B.z1 + 4, B.z1]]) { const ya = H(B.x, za) - 0.15, L = Math.hypot(4, B.y - ya); b.box(B.x, (ya + B.y) / 2 - 0.3, (za + zb) / 2, B.half * 2, 0.24, L + 0.2, '#b48a56', 0, (za < zb ? -1 : 1) * Math.asin((B.y - ya) / L)); }
  }
  // palms and reeds along the river, trees on the hills
  for (let x = -160; x <= 160; x += 5.5) for (const s of [-1, 1]) {
    const px = x + (r() - 0.5) * 3, pz = riverZ(px) + s * (7.2 + r() * 5.5);
    if (BRIDGES.some(B => Math.abs(px - B.x) < 5) || roadDist(px, pz) < 3 || PADS.some(q => Math.hypot(px - q.x, pz - q.z) < q.r + 1)) continue;
    if (px > 6 && px < 44) { if (r() < 0.7) continue; }
    palm(b, px, H(px, pz) - 0.1, pz, 5 + r() * 3.2, 0.1 + r() * 0.2, Math.floor(r() * 1e4));
    if (r() < 0.6) for (let k = 0; k < 5; k++) { const rx = px + (r() - 0.5) * 3, rz = riverZ(rx) + s * (4.6 + r() * 1.2); b.cone(rx, H(rx, rz) - 0.1, rz, 0.09, 1.1 + r() * 0.7, C.reed, 4); }
  }
  let placed = 0;
  for (let i = 0; i < 2400 && placed < 330; i++) {
    const x = (r() - 0.5) * (WORLD.maxX - WORLD.minX - 16), z = WORLD.minZ + 12 + r() * (WORLD.maxZ - WORLD.minZ - 20), h = H(x, z), d = Math.abs(z - riverZ(x));
    if (d < 20 || roadDist(x, z) < 4 || h > 21 || PADS.some(q => Math.hypot(x - q.x, z - q.z) < q.r + 3)) continue;
    if (Math.hypot(x - VOLCANO.x, z - VOLCANO.z) < VOLCANO.r * 0.8) continue;
    if (z < WALLS[0].z + 2 && z > WALLS[1].z - 2 && Math.abs(x) < 66) continue;
    const t = r(); if (t < 0.35) rock(b, x, h, z, 0.5 + r() * 1.3, r() < 0.5 ? '#9b907c' : '#b3a68d'); else if (t < 0.7) tree(b, x, h - 0.1, z, 0.8 + r() * 0.7, ['#6c8a3c', '#7a9444', '#5d7d3a', '#8f9a4a'][Math.floor(r() * 4)]); else cypress(b, x, h - 0.1, z, 0.8 + r() * 0.5);
    placed++;
  }
  for (let i = 0; i < 40; i++) { const a = r() * 6.28, d = VOLCANO.r * (0.35 + r() * 0.6), x = VOLCANO.x + Math.cos(a) * d, z = VOLCANO.z + Math.sin(a) * d; rock(b, x, H(x, z), z, 0.6 + r() * 1.6, '#4b423c'); }
  // pyramids on the eastern skyline (far scenery, labelled as a composite on the page)
  for (const [x, z, s] of [[188, -62, 15], [192, -92, 11], [186, -22, 8]]) b.add(new THREE.ConeGeometry(1, 1, 4).toNonIndexed().translate(0, 0.5, 0), x, H(x, z) - 1, z, s, s * 1.25, s, '#e2cf9f', 0, Math.PI / 4, 0, 0.02);
  // city walls (the far wall's middle is built by the Rise and Fall stop)
  const wallRun = (x0, x1, z, skip) => {
    for (let x = x0; x < x1 - 0.01; x += 4) { const xa = x, xb = Math.min(x + 4, x1), xm = (xa + xb) / 2; if (skip && skip(xm)) continue; const y = Math.min(H(xa, z), H(xb, z)) - 0.6; b.box(xm, y, z, xb - xa + 0.05, 6.6, 2.4, C.mudLight); b.box(xm, y + 6.6, z, xb - xa + 0.05, 0.25, 2.8, C.mudDark); for (let k = 0; k < 2; k++) b.box(xa + 1 + k * 2, y + 6.85, z + 1.05, 1.1, 0.75, 0.5, C.mudLight); }
  };
  const tower = (x, z, w = 4.4, h = 9.4) => { const y = H(x, z) - 0.8; b.box(x, y, z, w, h, w, C.mud); b.box(x, y + h, z, w + 0.5, 0.35, w + 0.5, C.mudDark); for (const [dx, dz] of [[-1, -1], [1, -1], [-1, 1], [1, 1], [0, -1], [0, 1], [-1, 0], [1, 0]]) b.box(x + dx * (w / 2 + 0.0), y + h + 0.35, z + dz * (w / 2), 0.9, 0.8, 0.9, C.mudLight); b.box(x, y + h * 0.6, z + w / 2 + 0.02, 0.5, 1.1, 0.1, '#3a2b1e'); };
  for (const w of WALLS) {
    const far = w === WALLS[1];
    wallRun(w.minX, -w.gap - 2.2, w.z, far ? x => Math.abs(x) < 25 : null); wallRun(w.gap + 2.2, w.maxX, w.z, far ? x => Math.abs(x) < 25 : null);
    for (const x of [-64, -46, -28, 28, 46, 64]) tower(x, w.z);
    if (!far) {
      for (const s of [-1, 1]) tower(s * (w.gap + 2.3), w.z, 4.6, 11);
      const y = H(0, w.z); b.box(0, y + 5.6, w.z, w.gap * 2 + 0.2, 2.2, 2.6, C.mud); b.box(0, y + 7.8, w.z, w.gap * 2 + 0.6, 0.3, 3, C.mudDark);
      b.box(0, y + 6.1, w.z + 1.34, w.gap * 2 - 0.6, 1.1, 0.08, C.lapis); b.arch(0, y + 2.6, w.z + 1.3, w.gap - 0.2, C.gold, 0, 1.2);
      for (let k = -3; k <= 3; k++) b.box(k * 1.2, y + 8.1, w.z + 1.2, 0.7, 0.7, 0.5, C.mudLight);
    }
  }
  for (const x of [-64, 64]) for (let z = WALLS[1].z + 4; z < WALLS[0].z - 3; z += 4) { const y = H(x, z + 2) - 0.6; b.box(x, y, z + 2, 2.4, 6.6, 4.05, C.mudLight); b.box(x, y + 6.6, z + 2, 2.8, 0.25, 4.05, C.mudDark); }
  // city houses
  const cols = [C.mud, C.mudLight, '#d7c39a', '#c2935e', C.lime, '#cdaa74'], awn = [C.red, C.lapis, C.turq, C.gold, C.purple];
  const clear = (x, z, pad) => Math.abs(x) > 5.5 + pad && !PADS.some(q => Math.hypot(x - q.x, z - q.z) < q.r + 3 + pad);
  for (let gx = -56; gx <= 56; gx += 7.5) for (let gz = WALLS[1].z + 7; gz <= WALLS[0].z - 6; gz += 7.5) {
    const x = gx + (r() - 0.5) * 2.4, z = gz + (r() - 0.5) * 2.4; if (!clear(x, z, 2.5) || r() < 0.1) continue;
    const w = 3.6 + r() * 2.4, d = 3.4 + r() * 2.2, h = 2.6 + r() * 2.6, ry = (r() < 0.5 ? 0 : Math.PI / 2) + (r() - 0.5) * 0.2 + (x > 0 ? -Math.PI / 2 : Math.PI / 2) * (r() < 0.5 ? 1 : 0), y = H(x, z) - 0.25;
    house(b, x, y, z, w, h, d, ry, cols[Math.floor(r() * cols.length)], { awning: r() < 0.3 ? awn[Math.floor(r() * awn.length)] : null, beams: r() < 0.6, roofJars: r() < 0.4 });
    if (r() < 0.35) house(b, x - w * 0.18, y + h + 0.2, z - d * 0.15, w * 0.55, 2 + r(), d * 0.6, ry, cols[Math.floor(r() * cols.length)]);
    if (r() < 0.25) palm(b, x + w * 0.8, y, z + d * 0.7, 4.5 + r() * 2, 0.1, Math.floor(r() * 999));
    colliders.push({ x, z, r: Math.max(w, d) * 0.62 });
  }
  // a few farmsteads outside the walls
  for (const [x, z, ry] of [[-16, -112, 0.4], [-24, -122, -0.3], [16, -134, 0.2], [-14, -134, 0], [-46, -58, 0.6], [46, -78, -0.4], [-22, 8, 0.5], [20, 12, -0.4], [-48, -126, 0.2], [52, -104, -0.2]]) {
    const y = H(x, z) - 0.25; house(b, x, y, z, 4.2, 2.9, 3.8, ry, cols[Math.floor(r() * 4)], { beams: true, roofJars: true, awning: r() < 0.5 ? awn[Math.floor(r() * 5)] : null }); colliders.push({ x, z, r: 3 });
  }
  const mesh = b.mesh(); scene.add(mesh);
  // ground detail: grass tufts and pebbles (instanced)
  const tuftG = new THREE.ConeGeometry(0.07, 0.42, 3).translate(0, 0.21, 0), tufts = new THREE.InstancedMesh(tuftG, new THREE.MeshLambertMaterial({ flatShading: true }), 9000);
  const m4 = new THREE.Matrix4(), q4 = new THREE.Quaternion(), e4 = new THREE.Euler(), p4 = new THREE.Vector3(), s4 = new THREE.Vector3(), c4 = new THREE.Color(); let n = 0;
  const gcols = ['#7f9a44', '#8ea64a', '#a3a04e', '#6f8f3e', '#b5a758'];
  for (let i = 0; i < 40000 && n < 9000; i++) {
    const x = (r() - 0.5) * (WORLD.walk.maxX - WORLD.walk.minX + 10), z = WORLD.walk.minZ - 6 + r() * (WORLD.walk.maxZ - WORLD.walk.minZ + 12), h = H(x, z), d = Math.abs(z - riverZ(x));
    if (h < 1.25 || h > 16 || roadDist(x, z) < 2.3 || PADS.some(q => Math.hypot(x - q.x, z - q.z) < q.r - 1)) continue;
    if (z < WALLS[0].z && z > WALLS[1].z && Math.abs(x) < 64) continue;
    if (Math.hypot(x - VOLCANO.x, z - VOLCANO.z) < VOLCANO.r * 0.9) continue;
    if (r() > 0.25 + smooth(46, 6, d) * 0.75) continue;
    const sc = 0.6 + r() * 0.9; for (let k = 0; k < 5 && n < 9000; k++) { p4.set(x + (r() - 0.5) * 0.45, h - 0.05, z + (r() - 0.5) * 0.45); q4.setFromEuler(e4.set((r() - 0.5) * 0.5, r() * 6, (r() - 0.5) * 0.5)); s4.set(sc, sc * (0.7 + r() * 0.8), sc); m4.compose(p4, q4, s4); tufts.setMatrixAt(n, m4); tufts.setColorAt(n, c4.set(gcols[Math.floor(r() * gcols.length)])); n++; }
  }
  tufts.count = n; tufts.receiveShadow = true; scene.add(tufts); env.tufts = tufts;
  const pebG = new THREE.IcosahedronGeometry(0.22, 0), pebs = new THREE.InstancedMesh(pebG, new THREE.MeshLambertMaterial({ flatShading: true }), 1400); n = 0;
  for (let i = 0; i < 9000 && n < 1400; i++) { const x = (r() - 0.5) * (WORLD.walk.maxX - WORLD.walk.minX + 10), z = WORLD.walk.minZ - 6 + r() * (WORLD.walk.maxZ - WORLD.walk.minZ + 12), h = H(x, z); if (h < -1 || h > 20) continue; const rd = roadDist(x, z); if (rd > 4.5 && r() > 0.12) continue; if (rd < 1.4) continue; const sc = 0.5 + r() * 1.3; p4.set(x, h + 0.02, z); q4.setFromEuler(e4.set(r() * 3, r() * 3, 0)); s4.set(sc, sc * 0.6, sc); m4.compose(p4, q4, s4); pebs.setMatrixAt(n, m4); pebs.setColorAt(n, c4.set(['#b3a68d', '#9b907c', '#c9bb9c'][Math.floor(r() * 3)])); n++; }
  pebs.count = n; pebs.receiveShadow = true; scene.add(pebs);
  return mesh;
}

// Day and dusk palettes (dusk follows the site's dark theme).
export function applyMood(scene, env, night, haze = 0) {
  const sky = env.sky.uniforms, T = THREE.MathUtils.lerp;
  sky.top.value.set('#3f7fd0').lerp(col('#141c44'), night); sky.hor.value.set('#f6e2b6').lerp(col('#e08a52'), night * 0.9);
  sky.sunCol.value.set('#fff1c9').lerp(col('#ffb070'), night); sky.haze.value = haze;
  const fogC = col('#ecdcb6').lerp(col('#7a5a66'), night).lerp(col('#6b635e'), haze * 0.8);
  scene.fog.color.copy(fogC); scene.fog.near = T(70, 46, haze); scene.fog.far = T(330, 190, haze);
  env.hemi.intensity = T(0.8, 0.5, night) * T(1, 0.72, haze); env.hemi.color.set('#cfe2ff').lerp(col('#6f78c0'), night); env.hemi.groundColor.set('#c2a878').lerp(col('#5a3f3a'), night);
  env.sun.intensity = T(2.7, 1.5, night) * T(1, 0.45, haze); env.sun.color.set('#ffe3b4').lerp(col('#ff9a5a'), night);
  env.sunOffset.set(T(70, 96, night), T(92, 30, night), T(58, 30, night));
  sky.sunDir.value.copy(env.sunOffset).normalize();
  env.clouds.material.emissive.set('#b9b2a6').lerp(col('#7a4a52'), night);
}

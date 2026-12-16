// Real museum objects: open-licensed 3D scans (glTF with photographed colour), loaded after the world is ready.
// A small version (20,000 triangles) is shown on the stand; the larger one (150,000) loads the first time it is inspected.
import { THREE } from './kit.js';
import { GLTFLoader } from './vendor/GLTFLoader.js';
import { DRACOLoader } from './vendor/DRACOLoader.js';

let loader = null;
const get = () => { if (!loader) { const d = new DRACOLoader(); d.setDecoderPath(new URL('./vendor/draco/', import.meta.url).href); loader = new GLTFLoader(); loader.setDRACOLoader(d); } return loader; };
const url = f => new URL(`./scans/${f}.glb`, import.meta.url).href;

// spec: { parts: ['kylix'], size (largest width or height on the stand, in metres), turn }
export function scan(spec) {
  const g = new THREE.Group(); g.userData.scan = spec.id; let hi = false, gone = null;
  const fit = (group, ref) => { const box = new THREE.Box3().setFromObject(group), sz = box.getSize(new THREE.Vector3()), s = spec.size / Math.max(sz.x, sz.y, sz.z); const c = ref || { s, x: (box.min.x + box.max.x) / 2, z: (box.min.z + box.max.z) / 2, y: box.min.y }; group.position.set(-c.x * c.s, -c.y * c.s, -c.z * c.s); group.scale.setScalar(c.s); return c; };
  const load = (suffix, then) => Promise.all(spec.parts.map(p => get().loadAsync(url(p + suffix)))).then(gl => { const grp = new THREE.Group(); for (const x of gl) grp.add(x.scene); grp.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; if (o.material) { o.material.envMapIntensity = 0.9; o.material.needsUpdate = true; } } }); then(grp); });
  let ref = null;
  load('.thumb', grp => { ref = fit(grp); const w = new THREE.Group(); w.rotation.y = spec.turn || 0; w.add(grp); g.add(w); gone = w; }).catch(() => { /* the stand stays empty if the file cannot be read */ });
  g.userData.upgrade = () => { if (hi) return; hi = true; load('', grp => { if (!ref) return; fit(grp, ref); const w = new THREE.Group(); w.rotation.y = spec.turn || 0; w.add(grp); if (gone) g.remove(gone); g.add(w); gone = w; }).catch(() => { hi = false; }); };
  return g;
}

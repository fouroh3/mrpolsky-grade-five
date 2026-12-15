// Real museum objects: open-licensed 3D scans, made small by tools/make_world_scans.py and loaded when the world is ready.
import { THREE } from './kit.js';

const LOOK = {
  granite: { color: '#4a4b50', roughness: 0.42, metalness: 0.08, envMapIntensity: 0.9 },
  marble: { color: '#ece6d8', roughness: 0.5, metalness: 0, envMapIntensity: 0.7 },
  clay: { color: '#b5623a', roughness: 0.6, metalness: 0, envMapIntensity: 0.6 },
};

// spec: { id, h (height in metres on the stand), look, turn }. Returns a group at once; the scan appears when it has loaded.
export function scan(spec) {
  const g = new THREE.Group(); g.userData.scan = spec.id;
  fetch(new URL(`./scans/${spec.id}.bin`, import.meta.url)).then(r => { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); }).then(buf => {
    const dv = new DataView(buf); if (dv.getUint32(0, true) !== 0x31535243) throw new Error('not a scan file');
    const nv = dv.getUint32(4, true), nt = dv.getUint32(8, true), k = dv.getFloat32(12, true) / 32767, q = new Int16Array(buf, 16, nv * 3), pos = new Float32Array(nv * 3);
    for (let i = 0; i < pos.length; i++) pos[i] = q[i] * k;
    const off = 16 + nv * 6, idx = nv < 65536 ? new Uint16Array(buf.slice(off, off + nt * 6)) : new Uint32Array(buf.slice(off, off + nt * 12));
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setIndex(new THREE.BufferAttribute(idx, 1)); geo.computeVertexNormals(); geo.computeBoundingSphere();
    const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial(LOOK[spec.look] || LOOK.marble)); m.castShadow = true; m.receiveShadow = true; m.scale.setScalar(spec.h); m.rotation.y = spec.turn || 0; g.add(m);
  }).catch(() => { /* the stand stays empty if the file cannot be read */ });
  return g;
}

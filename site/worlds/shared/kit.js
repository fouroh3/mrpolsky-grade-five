// Small helpers shared by the step-inside worlds: noise, merged geometry, soft sprites, a bilinear height grid.
import { THREE } from './walk.js';
export * from './math.js';

// merge several BufferGeometry (position, normal, color, uv optional) into one, so one tree is one draw
export function mergeGeos(list) {
  const out = new THREE.BufferGeometry(); const n = list.reduce((s, g) => s + g.attributes.position.count, 0);
  const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), col = new Float32Array(n * 3); const idx = []; let o = 0;
  for (const g of list) {
    const c = g.attributes.position.count; pos.set(g.attributes.position.array, o * 3); nor.set(g.attributes.normal.array, o * 3);
    if (g.attributes.color) col.set(g.attributes.color.array, o * 3); else col.fill(1, o * 3, (o + c) * 3);
    if (g.index) for (const i of g.index.array) idx.push(i + o); else for (let i = 0; i < c; i++) idx.push(i + o);
    o += c;
  }
  out.setAttribute('position', new THREE.BufferAttribute(pos, 3)); out.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); out.setAttribute('color', new THREE.BufferAttribute(col, 3)); out.setIndex(idx); return out;
}
export function tint(geo, hex, shade = 0) { const c = new THREE.Color(hex), n = geo.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const k = 1 - shade * (geo.attributes.position.getY(i) < 0 ? 1 : 0); a[i * 3] = c.r * k; a[i * 3 + 1] = c.g * k; a[i * 3 + 2] = c.b * k; } geo.setAttribute('color', new THREE.BufferAttribute(a, 3)); return geo; }

// a soft round puff, drawn once, used for clouds, vapour and flakes
export function softTexture(kind = 'puff', size = 128) {
  const c = document.createElement('canvas'); c.width = c.height = size; const g = c.getContext('2d'), r = size / 2;
  if (kind === 'puff') {
    for (let i = 0; i < 11; i++) { const a = i * 2.4, d = i === 0 ? 0 : r * (0.28 + (i % 3) * 0.1), x = r + Math.cos(a) * d, y = r * 1.05 + Math.sin(a) * d * 0.5, rr = r * (i === 0 ? 0.56 : 0.34 + (i % 4) * 0.04); const gr = g.createRadialGradient(x, y, 0, x, y, rr); gr.addColorStop(0, 'rgba(255,255,255,.9)'); gr.addColorStop(0.6, 'rgba(255,255,255,.5)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, size, size); }
    g.globalCompositeOperation = 'source-atop'; const sh = g.createLinearGradient(0, r * 0.5, 0, r * 1.45); sh.addColorStop(0, 'rgba(120,140,170,0)'); sh.addColorStop(1, 'rgba(110,128,160,.55)'); g.fillStyle = sh; g.fillRect(0, 0, size, size);
  } else { const gr = g.createRadialGradient(r, r, 0, r, r, r); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.4, 'rgba(255,255,255,.55)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, size, size); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}


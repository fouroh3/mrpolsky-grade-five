// Pure helpers (no DOM, no three.js) so each world's model can be tested in Node.
export const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const sstep = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
export const smin = (a, b, k) => { const h = clamp(0.5 + 0.5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h); };

// value noise (deterministic) and fractal sum
const hash = (x, y) => { let n = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return n - Math.floor(n); };
export function noise(x, y) {
  const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi, u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
  return (hash(xi, yi) * (1 - u) + hash(xi + 1, yi) * u) * (1 - v) + (hash(xi, yi + 1) * (1 - u) + hash(xi + 1, yi + 1) * u) * v;
}
export function fbm(x, y, o = 4) { let s = 0, a = 0.5, f = 1; for (let i = 0; i < o; i++) { s += a * (noise(x * f, y * f) * 2 - 1); a *= 0.5; f *= 2.03; } return s; }

// bilinear lookup of a height function sampled on a grid (fast enough for thousands of particles per frame)
export class HeightGrid {
  constructor(fn, x0, x1, z0, z1, step) {
    this.x0 = x0; this.z0 = z0; this.step = step; this.nx = Math.round((x1 - x0) / step) + 1; this.nz = Math.round((z1 - z0) / step) + 1; this.h = new Float32Array(this.nx * this.nz);
    for (let j = 0; j < this.nz; j++) for (let i = 0; i < this.nx; i++) this.h[j * this.nx + i] = fn(x0 + i * step, z0 + j * step);
  }
  at(x, z) {
    const fx = (x - this.x0) / this.step, fz = (z - this.z0) / this.step; if (fx < 0 || fz < 0 || fx > this.nx - 1.001 || fz > this.nz - 1.001) return null;
    const i = Math.floor(fx), j = Math.floor(fz), u = fx - i, v = fz - j, h = this.h, n = this.nx, k = j * n + i;
    return (h[k] * (1 - u) + h[k + 1] * u) * (1 - v) + (h[k + n] * (1 - u) + h[k + n + 1] * u) * v;
  }
}

export const fmtInt = n => Math.round(n).toLocaleString('en-CA');

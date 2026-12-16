// The Water Cycle Walk: the pure model (terrain, river, weather). No DOM, so Node can test it.
// One model drives everything you see: the Sun, the air temperature and the humidity decide
// evaporation, the cloud base, where snow turns to rain, and how fast the river runs.
import { clamp, lerp, sstep, smin, fbm, HeightGrid } from '../shared/math.js';

export const UNIT_M = 50;            // 1 world unit = 50 m of height (the land is drawn to this height scale)
export const LAPSE = 6.5;            // air cools about 6.5 °C for every 1000 m you climb (rounded teaching value)
export const LAPSE_U = LAPSE * UNIT_M / 1000; // °C per world unit of height = 0.325
export const CLOUD_THICK = 14;       // a cloud layer is about 700 m thick

export const RIVER_X0 = -56, RIVER_X1 = 112;
export const riverZ = x => -20 + 9 * Math.sin(x / 24) + 5 * Math.sin(x / 9 + 1);
export const riverHalf = x => 1.1 + clamp((RIVER_X1 - x) / 168, 0, 1) * 3.4;

function h0(x, z) {
  let h = sstep(-75, -48, x) * 2.7 - 2.4;
  h += fbm(x * 0.018 + 3, z * 0.018 + 1, 3) * 3.4 * sstep(-50, -25, x);
  const mx = (x - 135) / 70, mz = (z + 4) / 64, m = Math.exp(-(mx * mx + mz * mz));
  h += 58 * m * (0.82 + 0.3 * fbm(x * 0.04, z * 0.04 + 9, 3)) + 16 * sstep(0.25, 0.95, m) * (1 - Math.abs(fbm(x * 0.07, z * 0.07 + 3, 4))) * m;
  h += 3 * sstep(20, 90, x) * (0.5 + fbm(x * 0.03 + 8, z * 0.03, 2));
  return h;
}
// the river's surface height, always falling downstream (it must run downhill to the sea)
const RY = (() => { const n = RIVER_X1 - RIVER_X0 + 1, a = new Float32Array(n); let prev = 1e9; for (let i = n - 1; i >= 0; i--) { const x = RIVER_X0 + i; const v = Math.max(0.12, Math.min(prev - 0.01, h0(x, riverZ(x)) - 0.35)); a[i] = v; prev = v; } return a; })();
export const riverY = x => { const f = clamp(x - RIVER_X0, 0, RIVER_X1 - RIVER_X0 - 0.001), i = Math.floor(f); return RY[i] + (RY[i + 1] - RY[i]) * (f - i); };

export function height(x, z) {
  let h = h0(x, z);
  if (x > RIVER_X0 - 8 && x < RIVER_X1 + 6) {
    const xc = clamp(x, RIVER_X0, RIVER_X1), hw = riverHalf(xc), t = Math.abs(z - riverZ(xc)) / hw;
    if (t < 2.9) { const bed = riverY(xc) - 0.55 + 0.55 * t * t, w = (1 - sstep(2.0, 2.9, t)) * sstep(RIVER_X1 + 4, RIVER_X1 - 6, x); h = h * (1 - w) + smin(h, bed, 0.9) * w; }
  }
  return h;
}
export const GRID = new HeightGrid(height, -96, 176, -84, 84, 1.0);
export const groundAt = (x, z) => { const h = GRID.at(x, z); return h == null || h < -0.55 ? null : h; };

// ---- weather -----------------------------------------------------------------------------------------
export const initialWeather = () => ({ sun: 0.8, temp: 9, humidity: 0.62, cloud: 0, precip: 0, evap: 0 });
export const evapRate = (sun, temp) => sun * (0.3 + 0.7 * clamp((temp + 5) / 30, 0, 1));          // 0..1
export const spread = h => 2 + 12 * (1 - h);                                                        // °C between air and dew point
export const cloudBase = h => spread(h) / LAPSE_U;                                                 // world units
export const snowLine = temp => Math.max(0, temp / LAPSE_U);                                       // where the air is 0 °C
export const tempAt = (temp, alt) => temp - LAPSE_U * alt;
export const precipOf = h => clamp((h - 0.45) / 0.4, 0, 1);
export function stepWeather(w, dt, forest = 1) {
  const e = evapRate(w.sun, w.temp) * (0.8 + 0.2 * forest);
  w.evap = e; w.precip = precipOf(w.humidity);
  w.humidity = clamp(w.humidity + (e * 0.35 - w.precip * 0.45 - 0.03) * dt * 0.08, 0, 1);
  w.cloud = sstep(0.2, 0.75, w.humidity);
  return w;
}
export const metres = u => Math.round(u * UNIT_M / 50) * 50;
export function fallKind(w) {
  const base = cloudBase(w.humidity), top = base + CLOUD_THICK, line = snowLine(w.temp);
  if (w.precip <= 0.02) return 'none';
  if (line <= base) return 'snow';
  if (line >= top) return 'rain';
  return 'melt';
}
export const leafSeconds = (flow) => 168 / (2.6 + 5.5 * flow);   // seconds for a leaf to float the river

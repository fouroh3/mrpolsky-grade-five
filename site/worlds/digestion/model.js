// The Food Journey: the pure model (route, organ sizes, times, chewing maths). No DOM, so Node can test it.
import { clamp, sstep, lerp } from '../shared/math.js';

// The route is drawn, not measured. Control points run mouth > food pipe > stomach > small intestine > large intestine.
export const ORGANS = [
  { id: 'mouth', name: 'Mouth', pts: [[0, 0, 0], [0, 0, -8], [0, -1, -16]], r: 2.4, time: [0, 60], timeText: 'seconds' },
  { id: 'pipe', name: 'Food pipe', pts: [[0.5, -5, -24], [1.5, -13, -30], [0, -23, -34], [-1, -32, -37], [0, -40, -41]], r: 0.62, time: [60, 70], timeText: 'about 10 seconds' },
  { id: 'stomach', name: 'Stomach', pts: [[3, -46, -44], [9, -52, -40], [14, -56, -33], [12, -58, -24], [5, -57, -19]], r: 3.9, time: [70, 3 * 3600], timeText: '2 to 4 hours' },
  { id: 'small', name: 'Small intestine', pts: [[-4, -59, -14], [10, -61, -8], [14, -63, -14], [4, -65, -20], [-10, -63, -16], [-14, -65, -8], [-4, -67, -4], [10, -69, -6], [12, -71, -14], [0, -71, -18], [-12, -69, -12], [-14, -72, -4]], r: 1.0, time: [3 * 3600, 7 * 3600], timeText: '3 to 5 hours' },
  { id: 'large', name: 'Large intestine', pts: [[-18, -70, -2], [-18, -61, -3], [-16, -53, -2], [-4, -50, 0], [8, -50, 0], [18, -52, -2], [18, -60, -4], [18, -68, -6], [14, -76, -8]], r: 1.75, time: [7 * 3600, 7 * 3600 + 1.5 * 86400], timeText: '1 to 2 days' },
];
export const controlPoints = () => ORGANS.flatMap(o => o.pts);
export const organStartIndex = () => { let i = 0; return ORGANS.map(o => { const s = i; i += o.pts.length; return s; }); };

// organ index and 0..1 progress inside it, from a fraction of the whole route and the organ boundaries (fractions)
export function organAt(u, bounds) {
  let k = 0; while (k < ORGANS.length - 1 && u >= bounds[k + 1]) k++;
  const a = bounds[k], b = k + 1 < ORGANS.length ? bounds[k + 1] : 1;
  return { k, p: clamp((u - a) / Math.max(1e-6, b - a), 0, 1) };
}
// the tube's radius at fraction u, blended smoothly between organs
export function radiusAt(u, bounds) {
  const { k, p } = organAt(u, bounds), here = ORGANS[k].r; let r = here;
  const lenU = 0.03;   // blend over ~3% of the route
  const a = bounds[k], b = k + 1 < ORGANS.length ? bounds[k + 1] : 1;
  if (k + 1 < ORGANS.length) r = lerp(r, ORGANS[k + 1].r, sstep(b - lenU, b + lenU * 0.4, u));
  if (k > 0) r = lerp(ORGANS[k - 1].r, r, sstep(a - lenU, a + lenU * 0.4, u));
  if (u < 0.06) r *= 0.42 + 0.58 * sstep(0, 0.04, u);   // the lips: the mouth opens up as you go in
  return r;
}
// time since the bite was swallowed, in seconds, at a place along the route (inside an organ: linear between its range)
export function secondsAt(u, bounds) { const { k, p } = organAt(u, bounds), t = ORGANS[k].time; return lerp(t[0], t[1], p); }
export function timeLabel(sec) {
  if (sec < 5) return 'just now';
  if (sec < 90) return `about ${Math.round(sec / 5) * 5} seconds`;
  if (sec < 5400) return `about ${Math.round(sec / 60)} minutes`;
  if (sec < 2 * 86400 * 0.99 && sec < 36 * 3600) return `about ${Math.round(sec / 3600)} hour${Math.round(sec / 3600) === 1 ? '' : 's'}`;
  return `about ${(sec / 86400).toFixed(1)} days`;
}

// Chewing: each chew splits every piece into 8 pieces with half the edge. Count x8, total surface x2.
export const chew = level => ({ pieces: Math.pow(8, level), edge: 1 / Math.pow(2, level), surface: Math.pow(2, level) });
// Stomach: how far the bite has turned into mush after h hours (0 to 4), 0..1
export const mush = h => sstep(0, 3.2, h);
// Small intestine: the share of nutrients still in the tube after x of its 6 m (a drawn picture, not a measurement)
export const nutrientsLeft = x => 1 - sstep(0, 6, x) * 0.97;
// Large intestine: the share of water still in the leftovers after the whole trip (0..1)
export const waterLeft = p => 1 - sstep(0, 1, p) * 0.85;

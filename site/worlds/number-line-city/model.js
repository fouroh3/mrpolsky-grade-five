// Decimal Avenue: the pure model. A street where position is a number, and zooming stretches it by ten.
// No DOM and no three.js, so Node can test it.
import { clamp, sstep } from '../shared/math.js';

export const BLOCK = 40;                              // world units for one block at zoom 0 (a block is one whole)
export const MAXZ = 3;                                // zoom 0 = wholes, 1 = tenths, 2 = hundredths, 3 = thousandths
export const unit = z => BLOCK * Math.pow(10, z);      // world units for one whole at zoom z
export const spacingOf = (z, t) => BLOCK * Math.pow(10, z - t);   // world units between ticks of tier t (tier 0 = wholes ... 3 = thousandths)
export const PLACES = ['ones', 'tenths', 'hundredths', 'thousandths'];
export const COLOURS = ['#3b82f6', '#f59e0b', '#16a34a', '#a855f7'];   // one colour for each place, used everywhere
export const C_MIN = 0, C_MAX = 9.9995;

// round without the usual floating point tails: round(2.3549999, 3) = 2.355
export const roundTo = (v, d) => Math.round(v * Math.pow(10, d) + 1e-9) / Math.pow(10, d);
export const fmt = (v, d) => roundTo(v, d).toFixed(d);
// how many decimal places a short decimal needs (0.37 needs 2, 2 needs 0)
export const decimalsOf = v => { for (let d = 0; d <= 4; d++) if (Math.abs(roundTo(v, d) - v) < 1e-9) return d; return 4; };

// the whole numbers k * 10^-t that fall inside the window [c - half, c + half] (in value units)
export function ticksIn(c, z, t, halfWorld) {
  const step = Math.pow(10, -t), half = halfWorld / unit(z), a = Math.ceil(roundTo((c - half) / step, 6)), b = Math.floor(roundTo((c + half) / step, 6)), out = [];
  for (let k = a; k <= b; k++) { const v = roundTo(k * step, t); if (v >= 0 && v <= 10) out.push({ k, v }); }
  return out;
}
// how strongly a tier shows (0..1), from how far apart its ticks are in the world
export const prominence = (z, t) => sstep(1.4, 7, spacingOf(z, t));
// a tier's tick is also "the block" when it is the biggest one that is still close enough to count
export const blockTier = z => Math.min(MAXZ, Math.max(0, Math.round(z)));

// digits of a value for the odometer: [{d, place}] to the finest place we show
export function digitsOf(v, places) {
  const s = fmt(v, places), [w, f = ''] = s.split('.'), out = [];
  [...w].forEach((ch, i) => out.push({ ch, p: 0 }));
  f.split('').forEach((ch, i) => out.push({ ch, p: i + 1, dot: i === 0 }));
  return out;
}
// the nested "zoom ladder": for each level, which interval of the street you are standing in
export function ladder(c, maxLevel) {
  const rows = [];
  for (let t = 0; t <= maxLevel; t++) { const step = Math.pow(10, -t), lo = roundTo(Math.floor(roundTo(c / step, 9)) * step, t), hi = roundTo(lo + step, t), f = clamp((c - lo) / step, 0, 1); rows.push({ t, lo, hi, f, label: `${fmt(lo, t)} to ${fmt(hi, t)}` }); }
  return rows;
}

// every decimal has a fraction partner
const gcd = (a, b) => b ? gcd(b, a % b) : a;
export function fractions(v) {
  const d = Math.max(1, decimalsOf(v)), den = Math.pow(10, d), num = Math.round(v * den), g = gcd(num, den), out = [`${num}/${den}`];
  if (g > 1) out.push(`${num / g}/${den / g}`);
  return { text: out, simple: g > 1 ? [num / g, den / g] : [num, den], num, den };
}

// buildings along the avenue, repeated in every whole-number block. minZ: the zoom where they come into view.
export const LANDMARKS = [
  { f: 0.5, name: 'Half Café', colour: '#e4572e', minZ: 0 },
  { f: 0.25, name: 'Quarter Tower', colour: '#2a9d8f', minZ: 0.4 },
  { f: 0.75, name: 'Three-Quarter Tower', colour: '#2a9d8f', minZ: 0.4 },
  { f: 0.2, name: 'Fifth Bakery', colour: '#e9a23b', minZ: 0.9 },
  { f: 0.4, name: 'Two-Fifths Bakery', colour: '#e9a23b', minZ: 0.9 },
  { f: 0.6, name: 'Three-Fifths Bakery', colour: '#e9a23b', minZ: 0.9 },
  { f: 0.8, name: 'Four-Fifths Bakery', colour: '#e9a23b', minZ: 0.9 },
  { f: 0.125, name: 'Eighth Hall', colour: '#8e6bbf', minZ: 1.7 },
  { f: 0.375, name: 'Three-Eighths Hall', colour: '#8e6bbf', minZ: 1.7 },
  { f: 0.625, name: 'Five-Eighths Hall', colour: '#8e6bbf', minZ: 1.7 },
  { f: 0.875, name: 'Seven-Eighths Hall', colour: '#8e6bbf', minZ: 1.7 },
];

// delivery jobs, using the lesson's own numbers (2.3 to 2.4, 2.35, 2.355, 0.375)
export const MISSIONS = [
  { to: 0.4, hint: 'Tenths are 10 jumps between 0 and 1. Zoom in once so each block is 0.1.' },
  { to: 2.3, hint: 'Go to the 2 and count tenths: 2.1, 2.2, 2.3.' },
  { to: 2.35, hint: '2.35 sits halfway between 2.3 and 2.4. You need hundredths.' },
  { to: 0.07, hint: '0.07 is 7 hundredths: seven little jumps from 0.' },
  { to: 2.355, hint: 'It sits halfway between 2.35 and 2.36. Zoom to thousandths.' },
  { to: 0.375, hint: 'Three-eighths! Zoom to thousandths. Which building is it?' },
];
// can the courier deliver here? The street has to be zoomed in far enough to show the number, and you must stand on it.
export function checkDelivery(c, z, to) {
  const d = decimalsOf(to), zi = Math.round(z);
  if (zi + 1 < d) return { ok: false, why: 'zoom', msg: `The street is too blurry to find ${fmt(to, d)}. Zoom in until the smallest ticks are ${PLACES[d]}.` };
  const here = roundTo(c, d);
  if (Math.abs(here - to) < 1e-9) return { ok: true, msg: `Delivered to ${fmt(to, d)}!` };
  const off = roundTo(Math.abs(here - to), d);
  return { ok: false, why: 'off', dir: here < to ? 1 : -1, msg: `You are at ${fmt(here, d)}. The address is ${fmt(to, d)}, which is ${fmt(off, d)} ${here < to ? 'further along' : 'back the other way'}.` };
}

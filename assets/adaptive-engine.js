/* Grade 5 adaptive practice: the question engine.
   Pure logic, no DOM. Every question is generated from (skill, level, seed), so a question can be rebuilt exactly,
   and every answer key is computed from the numbers on the page, never typed in by hand.
   Decimals are handled as whole numbers scaled by 10^places, so there is no floating-point rounding anywhere.
   Used by adaptive-practice.js (the page) and scripts/check-adaptive.cjs (the tests). */
(function (root) {
'use strict';

/* ---------- small helpers ---------- */
function rng(seed) { let n = seed >>> 0; return () => { n += 0x6D2B79F5; let t = n; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function Rn(seed) {
  const r = rng(seed);
  const o = { int: (a, b) => a + Math.floor(r() * (b - a + 1)), pick: a => a[Math.floor(r() * a.length)], chance: p => r() < p,
    shuf(a) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; } };
  o.digits = (count, first) => { const d = o.shuf([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]); if (d[0] === 0) { const k = d.findIndex(x => x !== 0); [d[0], d[k]] = [d[k], d[0]]; } return d.slice(0, count); };
  return o;
}
const NB = ' ';
const f = n => { const s = String(Math.abs(n)), g = s.length > 3 ? s.replace(/\B(?=(\d{3})+(?!\d))/g, NB) : s; return (n < 0 ? '−' : '') + g; };
const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);
const lcm = (a, b) => a / gcd(a, b) * b;
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
/* a decimal held as an integer scaled by 10^p -> text like "3.405" (keeps the zeros) */
function D(v, p) { const neg = v < 0; let s = String(Math.abs(v)); if (p > 0) { s = s.padStart(p + 1, '0'); s = s.slice(0, -p) + '.' + s.slice(-p); } return (neg ? '−' : '') + s; }
const trimD = s => (s.includes('.') ? s.replace(/0+$/, '').replace(/\.$/, '') : s);
const money = c => '$' + D(c, 2);

/* ---------- number words ---------- */
const ONES = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
const TENS = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
function below100(n) { return n < 20 ? ONES[n] : TENS[Math.floor(n / 10)] + (n % 10 ? '-' + ONES[n % 10] : ''); }
function below1000(n) { const h = Math.floor(n / 100), r = n % 100; return (h ? ONES[h] + ' hundred' + (r ? ' ' : '') : '') + (r ? below100(r) : ''); }
function words(n) {
  if (n === 0) return 'zero';
  const parts = [], groups = [[1e6, 'million'], [1e3, 'thousand'], [1, '']];
  for (const [size, name] of groups) { const chunk = Math.floor(n / size) % 1000; if (chunk) parts.push(below1000(chunk) + (name ? ' ' + name : '')); }
  return parts.join(', ');
}
const PLACES = { 1: 'tenths', 2: 'hundredths', 3: 'thousandths' };

/* ---------- answer parsing ---------- */
const SPACE = /[\s   ,]/g;
function canon(raw) {                      // typed number -> canonical string, or null
  let s = String(raw).replace(SPACE, '').replace(/^\$/, '').replace(/%$/, '').replace(/[−–]/g, '-');
  if (!/^-?(\d+\.?\d*|\.\d+)$/.test(s)) return null;
  let neg = false; if (s[0] === '-') { neg = true; s = s.slice(1); }
  let [i, d = ''] = s.split('.'); i = i.replace(/^0+(?=\d)/, '') || '0'; d = d.replace(/0+$/, '');
  const out = d ? i + '.' + d : i; return (neg && out !== '0' ? '-' : '') + out;
}
function parseFrac(raw) {                  // "3/4", "2 1/3", "5" -> {w,n,d}; null if not a fraction
  const s = String(raw).trim().replace(/[⁄∕]/g, '/').replace(/\s*\/\s*/g, '/').replace(/[  ]/g, ' ');
  let m = s.match(/^(\d+)\s+(\d+)\/(\d+)$/); if (m) return { w: +m[1], n: +m[2], d: +m[3] };
  m = s.match(/^(\d+)\/(\d+)$/); if (m) return { n: +m[1], d: +m[2] };
  m = s.match(/^(\d+)$/); if (m) return { n: +m[1], d: 1 };
  return null;
}
const fracVal = p => ({ n: (p.w || 0) * p.d + p.n, d: p.d });
const sameVal = (a, b) => { const x = fracVal(a), y = fracVal(b); return x.d !== 0 && y.d !== 0 && x.n * y.d === y.n * x.d; };
const fracText = a => (a.w ? a.w + ' ' : '') + (a.w && !a.n ? '' : a.n + '/' + a.d);
function parseRatio(raw) { const m = String(raw).replace(SPACE, '').match(/^(\d+):(\d+)$/); return m ? m[1] + ':' + m[2] : null; }
function parsePair(raw) { const m = String(raw).replace(/\s/g, '').match(/^\(?(\d+),(\d+)\)?$/); return m ? m[1] + ',' + m[2] : null; }
function parseQR(raw) { return raw; }

/* ---------- pictures (SVG strings; colours come from the page theme) ---------- */
const svg = (w, h, inner, alt) => `<svg class="ap-svg" viewBox="0 0 ${w} ${h}" role="img" aria-label="${esc(alt)}" preserveAspectRatio="xMidYMid meet">${inner}</svg>`;
const T = (x, y, s, o = {}) => `<text x="${x}" y="${y}" class="t${o.c ? ' ' + o.c : ''}" text-anchor="${o.a || 'middle'}"${o.sz ? ` style="font-size:${o.sz}px"` : ''}>${esc(s)}</text>`;
function fracBars(n, shaded, wholes = 0) {   // wholes fully shaded bars + one bar of n parts with `shaded` shaded
  const bars = [...Array(wholes).fill(n), shaded], cols = bars.length > 2 ? 2 : bars.length, rows = Math.ceil(bars.length / cols), bw = cols === 1 ? 300 : 150, bh = 40, gap = 14;
  let g = '';
  bars.forEach((k, bi) => {
    const x0 = 10 + (bi % cols) * (bw + 12), y0 = 10 + Math.floor(bi / cols) * (bh + gap), pw = bw / n;
    for (let i = 0; i < n; i++) g += `<rect x="${x0 + i * pw}" y="${y0}" width="${pw}" height="${bh}" class="${i < k ? 'f1' : 'f0'} sk" rx="2"/>`;
  });
  const W = cols === 1 ? 320 : 340, H = 20 + rows * (bh + gap) - gap + 10;
  return svg(W, H, g, `Bars cut into ${n} equal parts, ${wholes ? wholes + ' full and ' : ''}${shaded} ${shaded === 1 ? 'part' : 'parts'} shaded in the last bar${wholes ? '' : ''}.`);
}
function fracLine(n, at, lab = true) {       // 0 to 1 with n equal parts, arrow at `at`/n
  const x = i => 20 + i * (280 / n); let g = `<line x1="20" y1="60" x2="300" y2="60" class="sk"/>`;
  for (let i = 0; i <= n; i++) g += `<line x1="${x(i)}" y1="52" x2="${x(i)}" y2="68" class="sk"/>`;
  g += T(20, 90, '0') + T(300, 90, '1') + `<path d="M${x(at)} 50 l-7 -16 h14 z" class="f2"/>`;
  return svg(320, 100, g, `A number line from 0 to 1 cut into ${n} equal parts. An arrow points to part ${at}.`);
}
function numLine(lo, hi, step, p, arrowAt, labels) {  // decimal line in scaled ints: lo..hi, ticks every `step`, arrow at arrowAt (all scaled by 10^p)
  const span = hi - lo, x = v => 24 + (v - lo) / span * 272; let g = `<line x1="24" y1="62" x2="296" y2="62" class="sk"/>`;
  for (let v = lo; v <= hi; v += step) g += `<line x1="${x(v)}" y1="${v === lo || v === hi ? 52 : 56}" x2="${x(v)}" y2="68" class="sk"/>`;
  g += T(x(lo), 92, trimD(D(lo, p))) + T(x(hi), 92, trimD(D(hi, p)));
  if (labels) for (const v of labels) g += T(x(v), 92, trimD(D(v, p)));
  if (arrowAt != null) g += `<path d="M${x(arrowAt)} 50 l-7 -16 h14 z" class="f2"/>`;
  return svg(320, 104, g, `A number line from ${trimD(D(lo, p))} to ${trimD(D(hi, p))} with ${Math.round(span / step)} equal steps${arrowAt != null ? ' and an arrow on one of the marks' : ''}.`);
}
function rectPic(l, w, o = {}) {              // rectangle with side labels; o.grid draws unit squares
  const k = Math.min(250 / l, 130 / w), W = l * k, H = w * k, x0 = 40, y0 = 14; let g = '';
  if (o.grid) for (let i = 0; i < l; i++) for (let j = 0; j < w; j++) g += `<rect x="${x0 + i * k}" y="${y0 + j * k}" width="${k}" height="${k}" class="${(i + j) % 2 ? 'f1' : 'f3'} sk"/>`;
  else g += `<rect x="${x0}" y="${y0}" width="${W}" height="${H}" class="f1 sk" rx="3"/>`;
  g += T(x0 + W / 2, y0 + H + 22, (o.lt ?? l) + (o.unit ? ' ' + o.unit : '')) + T(x0 - 8, y0 + H / 2 + 5, (o.wt ?? w) + (o.unit ? ' ' + o.unit : ''), { a: 'end' });
  return svg(340, Math.round(H + 40), g, o.alt || `A rectangle ${l} long and ${w} wide.`);
}
function lShape(A, B, C, D2, unit) {          // L-shape: big rectangle A wide x B tall, notch removed at top right C wide x D2 tall
  const k = Math.min(220 / A, 150 / B), x0 = 50, y0 = 10, X = v => x0 + v * k, Y = v => y0 + v * k;
  const path = `M${X(0)} ${Y(0)} H${X(A - C)} V${Y(D2)} H${X(A)} V${Y(B)} H${X(0)} Z`;
  const g = `<path d="${path}" class="f1 sk"/>` + `<line x1="${X(A - C)}" y1="${Y(D2)}" x2="${X(0)}" y2="${Y(D2)}" class="sk dash"/>`
    + T(X(A / 2), Y(B) + 22, A + ' ' + unit) + T(X(0) - 8, Y(B / 2) + 5, B + ' ' + unit, { a: 'end' }) + T(X(A - C / 2), Y(D2) - 8, C + ' ' + unit) + T(X(A - C) - 8, Y(D2 / 2) + 5, D2 + ' ' + unit, { a: 'end' });
  return svg(340, Math.round(B * k + 40), g, `An L-shape. The whole base is ${A} ${unit} and the left side is ${B} ${unit}. The top-right corner is cut away: ${C} ${unit} across and ${D2} ${unit} down.`);
}
function prism(l, w, h) {
  const k = 16, dx = w * 9, dy = w * 6, W = l * k, H = h * k, x0 = 30, y0 = 20 + dy;
  const g = `<path d="M${x0} ${y0} h${W} v${H} h${-W} z" class="f1 sk"/><path d="M${x0} ${y0} l${dx} ${-dy} h${W} l${-dx} ${dy} z" class="f3 sk"/><path d="M${x0 + W} ${y0} l${dx} ${-dy} v${H} l${-dx} ${dy} z" class="f4 sk"/>`
    + T(x0 + W / 2, y0 + H + 20, l + ' cm') + T(x0 + W + dx + 8, y0 + H / 2 - dy / 2 + 5, h + ' cm', { a: 'start' }) + T(x0 + W + dx / 2 + 6, y0 - dy / 2 - 6, w + ' cm', { a: 'start' });
  return svg(Math.max(300, Math.round(x0 + W + dx + 60)), Math.round(y0 + H + 34), g, `A box (rectangular prism) ${l} cm long, ${w} cm wide and ${h} cm tall.`);
}
function triPic(a, b, c, lab, alt) {            // triangle drawn to scale: sides a (BC), b (CA), c (AB). lab = {sides:[a,b,c]} or {angles:[A,B,C]} as text
  const x = (b * b + c * c - a * a) / (2 * c), y = Math.sqrt(Math.max(1e-9, b * b - x * x)), x0 = Math.min(0, x), span = Math.max(c, x) - x0, k = Math.min(250 / span, 118 / y), X = v => 45 + (v - x0) * k, Y = v => 22 + (y - v) * k;
  const A = [X(0), Y(0)], B = [X(c), Y(0)], C = [X(x), Y(y)]; let g = `<path d="M${A} L${B} L${C} Z" class="f1 sk"/>`;
  if (lab.sides) g += T((A[0] + B[0]) / 2, A[1] + 20, lab.sides[2]) + T((A[0] + C[0]) / 2 - 12, (A[1] + C[1]) / 2, lab.sides[1], { a: 'end' }) + T((B[0] + C[0]) / 2 + 12, (B[1] + C[1]) / 2, lab.sides[0], { a: 'start' });
  if (lab.angles) g += T(A[0] + 26, A[1] - 6, lab.angles[0], { sz: 13 }) + T(B[0] - 26, B[1] - 6, lab.angles[1], { sz: 13 }) + T(C[0], C[1] + 24, lab.angles[2], { sz: 13 });
  return svg(Math.round(Math.max(B[0], C[0]) + 60), Math.round(A[1] + 34), g, alt);
}
function angleOnly(deg) {                      // an angle with a vertex at the left, arms drawn to scale
  const r = d => d * Math.PI / 180, L = 120, ox = 70, oy = 110, g = `<line x1="${ox}" y1="${oy}" x2="${ox + L}" y2="${oy}" class="sk bold"/><line x1="${ox}" y1="${oy}" x2="${ox + L * Math.cos(r(deg))}" y2="${oy - L * Math.sin(r(deg))}" class="sk bold"/><path d="M${ox + 30} ${oy} A30 30 0 0 0 ${ox + 30 * Math.cos(r(deg))} ${oy - 30 * Math.sin(r(deg))}" class="sk fill-none"/>`
    + (deg === 90 ? `<path d="M${ox} ${oy - 18} h18 v18" class="sk fill-none"/>` : '');
  return svg(260, 130, g, `An angle drawn to scale. Decide if it is acute, right, obtuse or straight.`);
}
function protractor(deg) {
  const r = d => d * Math.PI / 180, cx = 160, cy = 130, R = 120; let g = `<path d="M${cx - R} ${cy} A${R} ${R} 0 0 1 ${cx + R} ${cy} Z" class="f3 sk"/>`;
  for (let a = 0; a <= 180; a += 10) { const x1 = cx + R * Math.cos(r(a)), y1 = cy - R * Math.sin(r(a)), x2 = cx + (R - (a % 30 === 0 ? 14 : 8)) * Math.cos(r(a)), y2 = cy - (R - (a % 30 === 0 ? 14 : 8)) * Math.sin(r(a)); g += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" class="sk"/>`;
    if (a % 30 === 0) g += T(cx + (R - 26) * Math.cos(r(a)), cy - (R - 26) * Math.sin(r(a)) + 4, a, { sz: 11 }); }
  g += `<line x1="${cx - R - 10}" y1="${cy}" x2="${cx + R + 10}" y2="${cy}" class="sk"/><line x1="${cx}" y1="${cy}" x2="${cx + (R + 6) * Math.cos(r(deg))}" y2="${cy - (R + 6) * Math.sin(r(deg))}" class="bold2"/><circle cx="${cx}" cy="${cy}" r="4" class="f2"/>`;
  return svg(320, 146, g, `A protractor with the 0 mark on the right. A ray from the centre crosses the scale at one mark. The scale shows 0, 30, 60, 90, 120, 150 and 180, with a small tick every 10 degrees.`);
}
function grid(pts, size = 10, o = {}) {        // first-quadrant grid; pts = [[label,x,y]]
  const k = 26, x0 = 34, y0 = 10, X = v => x0 + v * k, Y = v => y0 + (size - v) * k; let g = '';
  for (let i = 0; i <= size; i++) g += `<line x1="${X(i)}" y1="${Y(0)}" x2="${X(i)}" y2="${Y(size)}" class="grid"/><line x1="${X(0)}" y1="${Y(i)}" x2="${X(size)}" y2="${Y(i)}" class="grid"/>` + T(X(i), Y(0) + 16, i, { sz: 11 }) + (i ? T(X(0) - 8, Y(i) + 4, i, { a: 'end', sz: 11 }) : '');
  g += `<line x1="${X(0)}" y1="${Y(0)}" x2="${X(size)}" y2="${Y(0)}" class="sk"/><line x1="${X(0)}" y1="${Y(0)}" x2="${X(0)}" y2="${Y(size)}" class="sk"/>`;
  for (const [lab, x, y, ghost] of pts) g += `<circle cx="${X(x)}" cy="${Y(y)}" r="6" class="${ghost ? 'f3 sk' : 'f2'}"/>` + (lab ? T(X(x) + 12, Y(y) - 8, lab, { c: 'b' }) : '');
  return svg(x0 + size * k + 16, y0 + size * k + 26, g, o.alt || `A grid from 0 to ${size} across and up, with points ${pts.map(p => p[0] ? p[0] : 'point').join(', ')}.`);
}
function bars(items, top, stepSize) {            // items [[label, value]]
  const W = 330, H = 190, x0 = 34, y0 = 12, ph = 130, bw = Math.min(46, 260 / items.length - 10); let g = '';
  for (let v = 0; v <= top; v += stepSize) { const y = y0 + ph - v / top * ph; g += `<line x1="${x0}" y1="${y}" x2="${W - 6}" y2="${y}" class="grid"/>` + T(x0 - 6, y + 4, v, { a: 'end', sz: 11 }); }
  items.forEach(([lab, v], i) => { const x = x0 + 14 + i * ((W - x0 - 20) / items.length), h = v / top * ph; g += `<rect x="${x}" y="${y0 + ph - h}" width="${bw}" height="${h}" class="f${1 + i % 4} sk" rx="3"/>` + T(x + bw / 2, y0 + ph + 18, lab, { sz: 12 }); });
  return svg(W, H, g, `A bar graph. ${items.map(i => i[0] + ' ' + i[1]).join(', ')}. The scale goes up by ${stepSize}.`);
}
function dotPlot(vals, lo, hi) {
  const x = v => 24 + (v - lo) * (272 / (hi - lo)); let g = `<line x1="14" y1="130" x2="306" y2="130" class="sk"/>`, count = {};
  for (let v = lo; v <= hi; v++) g += `<line x1="${x(v)}" y1="126" x2="${x(v)}" y2="134" class="sk"/>` + T(x(v), 150, v, { sz: 12 });
  vals.forEach(v => { count[v] = (count[v] || 0) + 1; g += `<circle cx="${x(v)}" cy="${120 - (count[v] - 1) * 16}" r="6.5" class="f2 sk"/>`; });
  return svg(320, 160, g, `A dot plot from ${lo} to ${hi}. Each dot is one value. ${Object.keys(count).map(k => count[k] + ' at ' + k).join(', ')}.`);
}
const MARBLE = ['#d94f4f', '#2f6fd1', '#e8b730', '#3aa66a', '#8b5cc7'];
function marbles(counts, names) {              // [[name,count]] drawn as a bag of dots
  let g = '', i = 0; const all = []; counts.forEach(([nm, c], ci) => { for (let k = 0; k < c; k++) all.push(ci); });
  const per = Math.min(10, all.length); all.forEach((ci, idx) => { const x = 28 + (idx % per) * 28, y = 28 + Math.floor(idx / per) * 28; g += `<circle cx="${x}" cy="${y}" r="11" fill="${MARBLE[ci]}" class="sk"/>`; });
  const rows = Math.ceil(all.length / per);
  return svg(320, rows * 28 + 22, g, `A bag with ${counts.map(([n, c]) => c + ' ' + n).join(', ')} marbles.`);
}
function spinner(colors, names) {
  const n = colors.length, R = 70, cx = 90, cy = 80; let g = '';
  for (let i = 0; i < n; i++) { const a0 = i / n * 2 * Math.PI - Math.PI / 2, a1 = (i + 1) / n * 2 * Math.PI - Math.PI / 2; g += `<path d="M${cx} ${cy} L${cx + R * Math.cos(a0)} ${cy + R * Math.sin(a0)} A${R} ${R} 0 ${n === 1 ? 1 : 0} 1 ${cx + R * Math.cos(a1)} ${cy + R * Math.sin(a1)} Z" fill="${MARBLE[colors[i]]}" class="sk"/>`; }
  g += `<circle cx="${cx}" cy="${cy}" r="5" class="f2"/><path d="M${cx} ${cy - 6} l-6 -14 h12 z" class="f2"/>`;
  return svg(180, 160, g, `A spinner with ${n} equal sections: ${colors.map(c => names[c]).join(', ')}.`);
}
function polygon(n) {
  const R = 62, cx = 90, cy = 74, pts = Array.from({ length: n }, (_, i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / n; return [cx + R * Math.cos(a), cy + R * Math.sin(a)]; });
  return svg(180, 150, `<polygon points="${pts.map(p => p.join(',')).join(' ')}" class="f1 sk"/>`, `A regular polygon drawn to scale.`);
}
function twoLines(kind) {
  const g = kind === 'parallel' ? `<line x1="30" y1="40" x2="230" y2="40" class="sk bold"/><line x1="30" y1="95" x2="230" y2="95" class="sk bold"/>`
    : kind === 'perpendicular' ? `<line x1="30" y1="80" x2="230" y2="80" class="sk bold"/><line x1="130" y1="14" x2="130" y2="130" class="sk bold"/><path d="M130 80 h14 v-14 h-14 z" class="sk fill-none"/>`
    : `<line x1="40" y1="20" x2="220" y2="120" class="sk bold"/><line x1="40" y1="110" x2="220" y2="30" class="sk bold"/>`;
  return svg(260, 140, g, `Two lines drawn on the page.`);
}
function areaModel(a, b, c, d, hide) {         // (a+b) wide x (c+d) tall; hide = index 0..3 of a partial product shown as ?
  const k = 1.1, w1 = Math.max(40, a * k * 1.6), w2 = Math.max(40, b * 6), h1 = Math.max(34, c * 1.6), h2 = Math.max(34, d * 6), x0 = 56, y0 = 30, cell = [[a * c], [b * c], [a * d], [b * d]];
  const W = [w1, w2, w1, w2], X = [x0, x0 + w1, x0, x0 + w1], Y = [y0, y0, y0 + h1, y0 + h1], H = [h1, h1, h2, h2];
  let g = '';
  for (let i = 0; i < 4; i++) g += `<rect x="${X[i]}" y="${Y[i]}" width="${W[i]}" height="${H[i]}" class="f${1 + i} sk"/>` + T(X[i] + W[i] / 2, Y[i] + H[i] / 2 + 5, hide === i ? '?' : f(cell[i][0]), { c: 'b' });
  g += T(x0 + w1 / 2, y0 - 8, a) + T(x0 + w1 + w2 / 2, y0 - 8, b) + T(x0 - 8, y0 + h1 / 2 + 5, c, { a: 'end' }) + T(x0 - 8, y0 + h1 + h2 / 2 + 5, d, { a: 'end' });
  return svg(x0 + w1 + w2 + 20, y0 + h1 + h2 + 14, g, `An area model for ${a + b} times ${c + d}, split into ${a}, ${b} across and ${c}, ${d} down.`);
}

/* ---------- question builders ---------- */
function num(prompt, ans, o = {}) { const a = canon(ans), tight = o.unit === '%' || o.unit === '\u00b0'; return Object.assign({ kind: 'num', prompt, answer: a, answerText: (o.pre || '') + (o.fmt ? f(+a) : a) + (o.unit ? (tight ? '' : ' ') + o.unit : ''), hints: [], steps: [], wrong: [] }, o); }
function choice(prompt, options, correct, o = {}) { const idx = o.keep ? correct : null; let order = options.map((_, i) => i); if (!o.keep && o.R) order = o.R.shuf(order); return Object.assign({ kind: 'choice', prompt, choices: order.map(i => options[i]), answer: String(order.indexOf(correct)), answerText: options[correct], hints: [], steps: [], wrong: [] }, o, { R: undefined }); }
function frac(prompt, ans, form, o = {}) { return Object.assign({ kind: 'frac', prompt, ans, form, answer: fracText(ans), answerText: fracText(ans), hints: [], steps: [], wrong: [] }, o); }
const keyFrac = a => a.n + '/' + a.d;

/* ---------- the skills ---------- */
const SK = {};
const def = (id, label, gen) => { SK[id] = { id, label, gen }; };

/* PLACE VALUE */
def('pv-digit', 'Digit values', (L, R) => {
  const len = L === 1 ? 5 : L === 2 ? 6 : 7, ds = R.digits(len), nz = ds.map((d, k) => k).filter(k => ds[k] !== 0), i = R.pick(nz), num_ = +ds.join(''), place = len - 1 - i, val = ds[i] * 10 ** place, names = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands', 'millions'];
  return num(`In ${f(num_)}, what is the value of the digit ${ds[i]}?`, val, { fmt: true, hints: [`Find the ${ds[i]}. Count its place from the right: ones, tens, hundreds…`, `The ${ds[i]} is in the ${names[place]} place.`],
    steps: [`The ${ds[i]} is in the ${names[place]} place.`, `${ds[i]} × ${f(10 ** place)} = ${f(val)}.`], wrong: [[String(ds[i]), `That is the digit itself. Its value depends on its place.`], [String(ds[i] * 10 ** Math.max(0, place - 1)), 'Close. Count the places again from the right.'], [String(ds[i] * 10 ** (place + 1)), 'Close. Count the places again from the right.']], meta: { n: num_, digitIndex: i } });
});
def('pv-expanded', 'Expanded form', (L, R) => {
  const len = L === 1 ? 5 : L === 2 ? 6 : 7; let ds = R.digits(len); if (L > 1) { const z = R.int(1, len - 1); ds[z] = 0; if (L === 3) ds[R.int(1, len - 1)] = 0; }
  const n = +ds.join(''), parts = ds.map((d, i) => d * 10 ** (len - 1 - i)).filter(x => x);
  return num(`${parts.map(f).join(' + ')} = ?`, n, { fmt: true, hints: ['Add the parts. Each part keeps its place, so line the digits up.', 'A place with no part is a zero in the answer.'],
    steps: [`Put each part in its place: ${parts.map(f).join(', ')}.`, `Places with no part get a 0.`, `The number is ${f(n)}.`], wrong: [], meta: { parts } });
});
def('pv-words', 'Number words', (L, R) => {
  const len = L === 1 ? 4 + R.int(0, 1) : L === 2 ? 6 : 7; const ds = R.digits(len); if (L > 1) ds[R.int(1, len - 1)] = 0; if (L === 3) ds[R.int(1, len - 1)] = 0; const n = +ds.join('');
  return num(`Write this in standard form: ${words(n)}`, n, { fmt: true, hints: ['Say each group: millions, thousands, then the rest. Write each group as digits.', 'Any group or place you do not say is a 0.'],
    steps: [`The words give the groups: ${words(n)}.`, `Write each group, using 0 for places you did not say.`, `${f(n)}.`], meta: { n } });
});
def('pv-times10', 'Times and divide by 10', (L, R) => {
  const op = L === 1 ? 10 : R.pick(L === 2 ? [10, 100] : [100, 1000]), div = L > 1 && R.chance(.45), base = R.int(2, 99) * (div ? op : 1) * (div && L === 3 ? R.int(1, 9) : 1), ans = div ? base / op : base * op;
  const z = Math.log10(op);
  return num(`${f(base)} ${div ? '÷' : '×'} ${f(op)} = ?`, ans, { fmt: true, hints: [`${op} has ${z} zero${z > 1 ? 's' : ''}, so every digit moves ${z} place${z > 1 ? 's' : ''} ${div ? 'right (smaller)' : 'left (bigger)'}.`, div ? 'Dividing by 10 makes each digit worth 10 times less.' : 'Multiplying by 10 makes each digit worth 10 times more.'],
    steps: [`${f(op)} has ${z} zero${z > 1 ? 's' : ''}.`, `Each digit moves ${z} place${z > 1 ? 's' : ''} ${div ? 'to the right' : 'to the left'}.`, `${f(base)} ${div ? '÷' : '×'} ${f(op)} = ${f(ans)}.`],
    wrong: [[String(div ? base * op : base / op), `You went the wrong way. ${div ? 'Dividing makes the number smaller.' : 'Multiplying makes the number bigger.'}`]], meta: { base, op, div } });
});
def('pv-ten-times', 'Ten times the value', (L, R) => {
  const len = 6, gap = L, ds = R.digits(len), i = R.int(0, len - 1 - gap), j = i + gap; ds[j] = ds[i]; if (ds[0] === 0) ds[0] = ds[1] || 1;
  // keep exactly two copies of the repeated digit
  const rest = [...Array(10).keys()].filter(d => d !== ds[i]); ds.forEach((d, k) => { if (k !== i && k !== j && d === ds[i]) ds[k] = rest.find(x => !ds.includes(x) && !(k === 0 && x === 0)) ?? rest[0]; });
  const n = +ds.join(''), ans = 10 ** gap;
  return num(`In ${f(n)}, the left ${ds[i]} is worth how many times as much as the right ${ds[i]}?`, ans, { fmt: true, hints: ['Find the place of each digit. Each place is 10 times the place to its right.', `The two digits are ${gap} place${gap > 1 ? 's' : ''} apart.`],
    steps: [`The two ${ds[i]}s are ${gap} place${gap > 1 ? 's' : ''} apart.`, `Each step left makes the value 10 times greater.`, `${gap} steps: ${Array(gap).fill(10).join(' × ')} = ${f(ans)}.`], wrong: [[String(gap), `That is how many places apart they are. Now multiply by 10 that many times.`]], meta: { n, gap } });
});
def('dec-fraction', 'Decimals and fractions', (L, R) => {
  const p = L, last = R.int(1, 9), body = p > 1 ? R.int(0, 10 ** (p - 1) - 1) : 0, v = body * 10 + last, whole = L === 3 && R.chance(.4) ? R.int(1, 9) : 0;
  if (R.chance(.5) || whole) { const q = frac(`Write ${whole ? '' : ''}${D(v, p)} as a fraction${whole ? ' of the whole (leave out the whole number)' : ''}. Use ${10 ** p} as the bottom number.`, { n: v, d: 10 ** p }, 'exact', { hints: [`${D(v, p)} has ${p} digit${p > 1 ? 's' : ''} after the point, so the bottom number is ${10 ** p}.`, `The top number is the digits after the point: ${v}.`], steps: [`${p} digit${p > 1 ? 's' : ''} after the point means ${PLACES[p]}.`, `The fraction is ${v}/${10 ** p}.`], formHint: `Write it with ${10 ** p} on the bottom, like ${v}/${10 ** p}.` }); q.meta = { v, p }; return q; }
  const q = num(`Write ${v}/${10 ** p} as a decimal.`, D(v, p), { hints: [`${10 ** p} on the bottom means ${PLACES[p]}: ${p} digit${p > 1 ? 's' : ''} after the point.`, `Put ${v} in the ${PLACES[p]} place and fill empty places with 0.`], steps: [`${10 ** p} on the bottom means ${PLACES[p]}.`, `Write ${v} so its last digit is in the ${PLACES[p].replace(/s$/, '')} place.`, `${v}/${10 ** p} = ${D(v, p)}.`], meta: { v, p } }); return q;
});
def('dec-words', 'Read decimals', (L, R) => {
  const p = L, whole = R.int(1, L === 3 ? 99 : 20), last = R.int(1, 9), body = p > 1 ? R.int(0, 10 ** (p - 1) - 1) : 0, v = body * 10 + last;
  const fr = words(v) + ' ' + (v === 1 ? PLACES[p].replace(/s$/, '') : PLACES[p]);
  return num(`Write as a decimal: ${words(whole)} and ${fr}`, whole + '.' + String(v).padStart(p, '0'), { hints: [`"and" is the decimal point. The word at the end (${PLACES[p]}) tells how many digits come after it.`, `Put ${v} so it ends in the ${PLACES[p].replace(/s$/, '')} place. Fill gaps with 0.`], steps: [`The whole number part is ${whole}.`, `${fr} means ${p} digit${p > 1 ? 's' : ''} after the point: ${String(v).padStart(p, '0')}.`, `${whole}.${String(v).padStart(p, '0')}`], meta: { whole, v, p } });
});
def('dec-place', 'Decimal places', (L, R) => {
  const p = 3, ds = R.digits(4), n = ds[0] + '.' + ds.slice(1).join(''), i = R.int(1, 3), names = ['ones', 'tenths', 'hundredths', 'thousandths'];
  if (L < 3) return choice(`In ${n}, which place is the digit ${ds[i]} in?`, names, i, { R, hints: ['Count from the decimal point: tenths, hundredths, thousandths.', `The ${ds[i]} is the ${i === 1 ? 'first' : i === 2 ? 'second' : 'third'} digit after the point.`], steps: [`Count digits after the point: the ${ds[i]} is number ${i}.`, `That is the ${names[i]} place.`], meta: { n, i } });
  return num(`In ${n}, what is the value of the digit ${ds[i]}? (Write it as a decimal.)`, D(ds[i], i), { hints: ['First find the place of the digit, then say what that place is worth.', `The ${ds[i]} is in the ${names[i]} place.`], steps: [`The ${ds[i]} is in the ${names[i]} place.`, `${ds[i]} ${names[i]} = ${D(ds[i], i)}.`], meta: { n, i } });
});
def('dec-line', 'Decimals on a number line', (L, R) => {
  const p = L === 1 ? 1 : L === 2 ? 2 : 3, start = L === 1 ? 0 : R.int(1, 8) * 10 ** (p - 1), step = L === 1 ? 1 : 1, span = 10, lo = start, hi = lo + span * step, k = R.int(1, 9), v = lo + k * step;
  const sc = L === 1 ? 1 : 1; // endpoints differ by 10 steps of 0.1 / 0.01 / 0.001 (L1: 0 to 1 by tenths)
  return num('What decimal does the arrow point to?', trimD(D(v, p)), { visual: numLine(lo, hi, step, p, v), alt: '', hints: [`The line from ${trimD(D(lo, p))} to ${trimD(D(hi, p))} is cut into 10 equal steps. Each step is ${trimD(D(step, p))}.`, `Count ${k} steps from ${trimD(D(lo, p))}.`], steps: [`Each step is ${trimD(D(step, p))}.`, `The arrow is ${k} steps from ${trimD(D(lo, p))}.`, `${trimD(D(lo, p))} + ${k} × ${trimD(D(step, p))} = ${trimD(D(v, p))}.`], meta: { lo, hi, step, p, v } });
});
def('dec-between', 'Decimals between', (L, R) => {
  const p = L === 1 ? 1 : 2, a = R.int(1, 8) * (p === 1 ? 1 : 10), lo = a, hi = a + (p === 1 ? 1 : 10), mid = p === 1 ? lo * 10 + R.int(1, 9) : lo * 10 + R.int(1, 9), pp = p + 1;
  // decimals with one more place: lo/10^p < x < hi/10^p -> x scaled by 10^pp
  const lo2 = lo * 10, hi2 = hi * 10, ans = lo2 + R.int(1, 9);
  const wrongs = new Set(); while (wrongs.size < 3) { const w = R.pick([lo2 - R.int(1, 8), hi2 + R.int(1, 8), lo2, hi2, lo2 - 10 + R.int(1, 9)]); if (w > 0 && !(w > lo2 && w < hi2) && w !== ans) wrongs.add(w); }
  const opts = [ans, ...wrongs].map(v => D(v, pp));
  return choice(`Which decimal is between ${D(lo, p)} and ${D(hi, p)}?`, opts, 0, { R, hints: [`Write ${D(lo, p)} and ${D(hi, p)} with ${pp} decimal places so it is easier to compare: ${D(lo2, pp)} and ${D(hi2, pp)}.`, 'Pick the decimal that is bigger than the first and smaller than the second.'], steps: [`${D(lo, p)} = ${D(lo2, pp)} and ${D(hi, p)} = ${D(hi2, pp)}.`, `${D(ans, pp)} is bigger than ${D(lo2, pp)} and smaller than ${D(hi2, pp)}.`], meta: { lo, hi, p, ans: ans / 10 ** pp } });
});
def('cmp', 'Compare numbers', (L, R) => {
  let A, B;
  if (L === 1) { const a = R.int(1000, 99999), b = R.chance(.3) ? a : a + R.pick([-1, 1]) * R.int(1, 900); A = f(a); B = f(b); }
  else if (L === 2) { const a = R.int(100, 999), b = R.chance(.2) ? a : a + R.pick([-1, 1]) * R.int(1, 60); A = D(a, 2); B = D(b, 2); }
  else { const t = R.int(0, 3); if (t === 0) { const x = R.int(1, 9) * 10; A = D(x, 2); B = D(x / 10, 1); } else if (t === 1) { A = D(R.int(1, 99), 2); B = D(R.int(1, 9), 1); } else if (t === 2) { A = D(R.int(100, 999), 3); B = D(R.int(10, 99), 2); } else { const x = R.int(100, 900); A = D(x, 3); B = D(x + R.pick([-1, 1]) * R.int(1, 40), 3); } if (R.chance(.5)) [A, B] = [B, A]; }
  // compare the exact digits that are shown, so the key can never disagree with the question
  const sc = s => { const [i, d = ''] = s.split(NB).join('').split('.'); return BigInt(i + d.padEnd(6, '0')); };
  const x = sc(A), y = sc(B), ans = x < y ? '<' : x > y ? '>' : '=';
  return choice(`Which symbol makes this true?  ${A}  ◻  ${B}`, ['<', '>', '='], ['<', '>', '='].indexOf(ans), { keep: true, hints: ['Line up the digits by place value. Start from the biggest place.', 'For decimals, add zeros at the end so both numbers have the same number of places.'], steps: [`Compare place by place from the left.`, `${A} ${ans} ${B}.`], meta: { A, B } });
});
def('cmp-greatest', 'Greatest and least', (L, R) => {
  const vals = new Set(); while (vals.size < 4) vals.add(L === 1 ? R.int(1, 9) * 10 + R.int(1, 9) : R.int(11, 999)); let arr = [...vals];
  let strs = arr.map(v => L === 1 ? D(v, 1) : D(v, 2));
  if (L === 3) { arr = arr.map((v, i) => (i < 2 ? Math.floor(v / 10) * 10 : v)); if (new Set(arr).size < 4) return SK['cmp-greatest'].gen(L, R); strs = arr.map(v => (v % 10 === 0 ? D(v / 10, 1) : D(v, 2))); }
  const least = R.chance(.5), t = least ? Math.min(...arr) : Math.max(...arr);
  return choice(`Which is the ${least ? 'least' : 'greatest'} number?`, strs, arr.indexOf(t), { R, hints: ['Compare the whole numbers first. If they match, compare the tenths, then the hundredths.', 'Adding zeros at the end can help: 0.5 is the same as 0.50.'], steps: [`Compare ${strs.join(', ')} place by place.`, `The ${least ? 'least' : 'greatest'} is ${strs[arr.indexOf(t)]}.`], meta: { strs, least } });
});
def('round', 'Rounding', (L, R) => {
  if (L === 1 || (L === 2 && R.chance(.5))) {
    const place = R.pick(L === 1 ? [10, 100] : [100, 1000, 10000]), n = R.int(L === 1 ? 120 : 1200, L === 1 ? 9890 : 99890), q = Math.floor(n / place), rem = n % place, up = rem * 2 >= place, ans = (up ? q + 1 : q) * place, nm = { 10: 'ten', 100: 'hundred', 1000: 'thousand', 10000: 'ten thousand' }[place];
    return num(`Round ${f(n)} to the nearest ${nm}.`, ans, { fmt: true, hints: [`Look at the digit just to the right of the ${nm}s place.`, `If that digit is 5 or more, round up. If it is less than 5, keep the digit and make the rest 0.`], steps: [`The ${nm}s place keeps ${f(q * place)} (down) or ${f((q + 1) * place)} (up).`, `${f(n)} is ${up ? 'at least halfway' : 'less than halfway'}, so round ${up ? 'up' : 'down'}.`, `${f(ans)}.`], wrong: [[String(up ? q * place : (q + 1) * place), `Check the digit to the right: ${up ? 'it is 5 or more, so round UP' : 'it is less than 5, so round DOWN'}.`]], meta: { n, place } });
  }
  const p = 3, place = R.pick(L === 2 ? [1, 2] : [0, 1, 2]), v = R.int(1000, 99999), unit = 10 ** (p - place), q = Math.floor(v / unit), rem = v % unit, up = rem * 2 >= unit, ans = (up ? q + 1 : q) * unit, nm = ['whole number', 'tenth', 'hundredth'][place];
  return num(`Round ${D(v, p)} to the nearest ${nm}.`, D(ans, p), { hints: [`Find the ${nm} place. Look at the digit just to its right.`, '5 or more: round up. Less than 5: round down.'], steps: [`Keep the digits up to the ${nm} place.`, `The next digit is ${Math.floor(rem / (unit / 10))}, so round ${up ? 'up' : 'down'}.`, `${trimD(D(ans, p))}.`], meta: { v, p, place } });
});

/* WHOLE-NUMBER OPERATIONS */
def('wn-addsub', 'Add and subtract', (L, R) => {
  const hi = L === 1 ? 9999 : L === 2 ? 99999 : 999999, lo = L === 1 ? 1000 : 10000 , a = R.int(lo, hi), b = R.int(Math.floor(lo / 2), L === 3 ? hi : a - 1), sub = R.chance(.5);
  if (sub) { const big = Math.max(a, b), small = Math.min(a, b), ans = big - small; return num(`${f(big)} − ${f(small)} = ?`, ans, { fmt: true, hints: ['Line up the places. Start at the ones. If the top digit is smaller, trade (regroup) from the next place.', 'Check your answer by adding: your answer + the small number should equal the big number.'], steps: [`Subtract place by place from the right, regrouping when needed.`, `${f(big)} − ${f(small)} = ${f(ans)}.`, `Check: ${f(ans)} + ${f(small)} = ${f(big)}.`], meta: { op: '-', a: big, b: small } }); }
  const ans = a + b;
  return num(`${f(a)} + ${f(b)} = ?`, ans, { fmt: true, hints: ['Line up the places. Add the ones first, then regroup (carry) to the next place.', 'Estimate first: round both numbers and add. Your answer should be close.'], steps: [`Add place by place from the right, regrouping when a place is 10 or more.`, `${f(a)} + ${f(b)} = ${f(ans)}.`], meta: { op: '+', a, b } });
});
def('wn-story', 'Add and subtract stories', (L, R) => {
  const hi = L === 1 ? 9000 : L === 2 ? 60000 : 600000, a = R.int(hi / 3, hi), b = R.int(hi / 6, a - 1), t = R.pick([['A school library has', 'books. It adds', 'new books. How many books now?', 1], ['A town had', 'people. Then', 'people moved away. How many are left?', 0], ['A farm grew', 'kg of wheat last year and', 'kg this year. How many kg in all?', 1], ['A bike race is', 'm long. A rider has gone', 'm. How many metres are left?', 0]]), plus = t[3];
  return num(`${t[0]} ${f(a)} ${t[1]} ${f(b)} ${t[2]}`, plus ? a + b : a - b, { fmt: true, hints: [plus ? 'Putting amounts together? Add.' : 'Taking some away, or finding what is left? Subtract.', 'Estimate first by rounding, then work it out carefully.'], steps: [plus ? 'The question joins two amounts, so add.' : 'The question takes one amount from another, so subtract.', `${f(a)} ${plus ? '+' : '−'} ${f(b)} = ${f(plus ? a + b : a - b)}.`], meta: { a, b, plus } });
});
def('wn-estimate', 'Estimate by rounding', (L, R) => {
  const place = L === 1 ? 100 : 1000, a = R.int(1200, 9800), b = R.int(1200, 9800), r = x => Math.round(x / place) * place, sub = R.chance(.4), A = Math.max(a, b), B = Math.min(a, b), nm = place === 100 ? 'hundred' : 'thousand';
  const ans = sub ? r(A) - r(B) : r(a) + r(b);
  return num(`Estimate ${sub ? f(A) + ' − ' + f(B) : f(a) + ' + ' + f(b)} by rounding each number to the nearest ${nm}.`, ans, { fmt: true, hints: [`Round each number first: look at the digit to the right of the ${nm}s place.`, 'Then add or subtract the rounded numbers.'], steps: [`${f(sub ? A : a)} rounds to ${f(r(sub ? A : a))}.`, `${f(sub ? B : b)} rounds to ${f(r(sub ? B : b))}.`, `${f(sub ? r(A) : r(a))} ${sub ? '−' : '+'} ${f(sub ? r(B) : r(b))} = ${f(ans)}.`], meta: { a, b, place, sub } });
});
def('wn-area-model', 'Area model multiplying', (L, R) => {
  const a = R.int(1, 9) * 10, b = R.int(2, 9), c = R.int(1, 5) * 10, d = R.int(2, 9), n1 = a + b, n2 = c + d;
  if (L === 1) { const hide = R.int(0, 3), cells = [a * c, b * c, a * d, b * d], q = num(`The area model shows ${n1} × ${n2}. What goes in the box with the “?”`, cells[hide], { fmt: true, visual: areaModel(a, b, c, d, hide), hints: ['Each box is its two side numbers multiplied.', `Look at the numbers beside and above the “?” box.`], steps: [`The “?” box has sides ${[a, b, a, b][hide]} and ${[c, c, d, d][hide]}.`, `${[a, b, a, b][hide]} × ${[c, c, d, d][hide]} = ${f(cells[hide])}.`], meta: { a, b, c, d, hide } }); return q; }
  const tot = n1 * n2;
  return num(`Use an area model: ${n1} × ${n2} = ?`, tot, { fmt: true, visual: areaModel(a, b, c, d, -1), hints: ['Break each number into tens and ones. Multiply each pair to get four partial products.', 'Add the four partial products together.'], steps: [`${n1} = ${a} + ${b} and ${n2} = ${c} + ${d}.`, `Partial products: ${f(a * c)}, ${f(b * c)}, ${f(a * d)}, ${f(b * d)}.`, `${f(a * c)} + ${f(b * c)} + ${f(a * d)} + ${f(b * d)} = ${f(tot)}.`], meta: { a: n1, b: n2 } });
});
def('wn-multiply', 'Multiply', (L, R) => {
  const a = L === 1 ? R.int(12, 99) : L === 2 ? R.int(12, 99) : R.int(112, 999), b = L === 1 ? R.int(3, 9) : R.int(12, 99);
  return num(`${f(a)} × ${f(b)} = ?`, a * b, { fmt: true, hints: ['Break the bigger number into tens and ones (or hundreds, tens and ones). Multiply each part.', 'Estimate first by rounding both numbers.'], steps: [`Multiply each part and add the partial products.`, `${f(a)} × ${f(b)} = ${f(a * b)}.`], meta: { a, b } });
});
def('wn-divisible', 'Divisibility tests', (L, R) => {
  const d = R.pick(L === 1 ? [2, 5] : L === 2 ? [3, 2, 5] : [3, 3, 2, 5]), yes = R.chance(.5), n0 = R.int(120, 9990);
  let n = n0; const fix = () => { n = n0 - n0 % d + (yes ? 0 : R.int(1, d - 1)); if (n < 100) n += d * 20; }; if (d === 6) { n = 6 * R.int(25, 1600) + (yes ? 0 : R.pick([1, 2, 3, 4, 5])); } else fix();
  const hint = { 2: 'A number is divisible by 2 if its last digit is 0, 2, 4, 6 or 8.', 5: 'A number is divisible by 5 if its last digit is 0 or 5.', 10: 'A number is divisible by 10 if its last digit is 0.', 3: 'A number is divisible by 3 if the sum of its digits is divisible by 3.', 6: 'A number is divisible by 6 if it is divisible by both 2 and 3.' }[d];
  const ds = String(n).split('').map(Number).reduce((s, x) => s + x, 0), ok = n % d === 0;
  return choice(`Is ${f(n)} divisible by ${d}?`, ['Yes', 'No'], ok ? 0 : 1, { keep: true, hints: [hint, d === 3 ? `Add the digits of ${f(n)}: ${String(n).split('').join(' + ')} = ${ds}.` : `Look at the last digit of ${f(n)}.`], steps: [hint, d === 3 ? `${String(n).split('').join(' + ')} = ${ds}, and ${ds} ${ds % 3 ? 'is not' : 'is'} divisible by 3.` : d === 6 ? `${f(n)} is ${n % 2 ? 'odd, so not divisible by 2' : 'even'}; digit sum ${ds} ${ds % 3 ? 'is not' : 'is'} divisible by 3.` : `The last digit is ${n % 10}.`, `So ${f(n)} ${ok ? 'is' : 'is not'} divisible by ${d}.`], meta: { n, d } });
});
def('wn-factors', 'Factors', (L, R) => {
  const n = R.pick(L === 1 ? [12, 15, 16, 18, 20, 24] : L === 2 ? [28, 30, 36, 40, 42, 45, 48] : [54, 56, 60, 64, 72, 80, 84, 90, 96]), fs = []; for (let i = 1; i <= n; i++) if (n % i === 0) fs.push(i);
  if (R.chance(.5)) return num(`How many factors does ${n} have?`, fs.length, { hints: ['Factors come in pairs that multiply to the number. Start with 1 × the number.', `Test 2, 3, 4, 5… in order. Stop when the pairs start to repeat.`], steps: [`The factor pairs of ${n}: ${fs.filter(x => x * x <= n).map(x => x + '×' + n / x).join(', ')}.`, `The factors are ${fs.join(', ')}: ${fs.length} factors.`], meta: { n } });
  const non = []; for (let i = 2; i < n; i++) if (n % i) non.push(i); const bad = R.pick(non.filter(x => x > 2) .length ? non.filter(x => x > 2) : non), opts = R.shuf(fs.filter(x => x > 1 && x < n)).slice(0, 3).concat([bad]);
  return choice(`Which number is NOT a factor of ${n}?`, opts.map(String), opts.indexOf(bad), { R, hints: [`A factor divides ${n} with no remainder.`, 'Try dividing ' + n + ' by each choice.'], steps: [`${n} ÷ ${bad} = ${(n / bad).toFixed(2).replace(/\.?0+$/, '')}, which is not a whole number.`, `The other choices divide ${n} exactly.`], meta: { n, bad } });
});
def('wn-prime', 'Prime and composite', (L, R) => {
  const primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47], comps = [4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 22, 24, 25, 27, 28, 30, 33, 35, 39, 45, 49], n = R.pick(L === 1 ? [...primes.slice(0, 7), 4, 6, 8, 9, 10, 12] : L === 2 ? [...primes.slice(4), ...comps.slice(8)] : [...primes.slice(8), 21, 27, 33, 39, 49, 35, 51, 57, 91]);
  const fs = []; for (let i = 1; i <= n; i++) if (n % i === 0) fs.push(i); const isP = fs.length === 2;
  return choice(`Is ${n} a prime number or a composite number?`, ['Prime', 'Composite'], isP ? 0 : 1, { keep: true, hints: ['A prime number has exactly two factors: 1 and itself. A composite number has more than two.', `List the factors of ${n}.`], steps: [`The factors of ${n} are ${fs.join(', ')}.`, isP ? `${n} has exactly two factors, so it is prime.` : `${n} has ${fs.length} factors, more than two, so it is composite.`], meta: { n } });
});
def('wn-ooo', 'Order of operations', (L, R) => {
  let a, b, c, d, e2, s, ans;
  if (L === 1) { a = R.int(2, 20); b = R.int(2, 9); c = R.int(2, 9); if (R.chance(.5)) { s = `${a} + ${b} × ${c}`; ans = a + b * c; } else { s = `${a + b * c} − ${b} × ${c}`; ans = a; } }
  else if (L === 2) { a = R.int(2, 12); b = R.int(2, 9); c = R.int(2, 9); d = R.int(1, 15); const t = R.int(0, 2); if (t === 0) { s = `(${a} + ${b}) × ${c}`; ans = (a + b) * c; } else if (t === 1) { s = `${a + b * c + d} − (${b} × ${c}) + ${d}`; ans = a + b * c + d - b * c + d; ans = (a + b * c + d) - (b * c) + d; } else { s = `${b * c} ÷ ${c} + ${d} × ${a}`; ans = b + d * a; } }
  else { a = R.int(2, 9); b = R.int(2, 9); c = R.int(2, 9); d = R.int(2, 9); e2 = R.int(1, 20); const t = R.int(0, 2); if (t === 0) { s = `${e2} + (${a + b} × ${c}) − ${d}`; ans = e2 + (a + b) * c - d; } else if (t === 1) { s = `(${a * d} ÷ ${a}) × (${b} + ${c})`; ans = (a * d / a) * (b + c); } else { s = `${e2 + a * b} − ${a} × ${b} + ${c * d} ÷ ${d}`; ans = e2 + a * b - a * b + c; } }
  let ltr = null; if (!s.includes('(')) { const tk = s.split(' '); let acc = +tk[0]; for (let i = 1; i < tk.length; i += 2) { const v = +tk[i + 1]; acc = tk[i] === '+' ? acc + v : tk[i] === '−' ? acc - v : tk[i] === '×' ? acc * v : acc / v; } ltr = acc; }
  return num(`${s} = ?`, ans, { fmt: true, wrong: ltr != null && ltr !== ans ? [[String(ltr), 'It looks like you worked from left to right. Do multiplication and division first, then addition and subtraction.']] : [], hints: ['BEDMAS: Brackets first, then Division and Multiplication together (left to right), then Addition and Subtraction together (left to right). Grade 5 has no exponents.', 'Rewrite the expression after each step so you do not lose your place.'], steps: ['Brackets first, then × and ÷ from left to right, then + and − from left to right.', `${s} = ${f(ans)}.`], meta: { expr: s.replace(/×/g, '*').replace(/÷/g, '/') } });
});
def('wn-div1', 'Long division (1-digit)', (L, R) => {
  const d = R.int(2, 9), q = R.int(L === 1 ? 20 : 100, L === 1 ? 199 : 999), r = L === 1 ? 0 : R.int(0, d - 1), n = q * d + r;
  return Object.assign(num(`${f(n)} ÷ ${d} = ?`, q, { hints: ['Divide, Multiply, Subtract, Bring down. Repeat until no digits are left.', 'Estimate: about how many ' + d + 's fit in the first digits?'], steps: [`${d} goes into ${f(n)} ${f(q)} times.`, `${f(q)} × ${d} = ${f(q * d)}.`, `${f(n)} − ${f(q * d)} = ${r}, so the remainder is ${r}.`], meta: { n, d } }), { kind: 'qr', answerQ: String(q), answerR: String(r), answer: q + ' R' + r, answerText: r ? `${f(q)} R ${r}` : f(q), wrongR: [] });
});
def('wn-div2', 'Long division (2-digit)', (L, R) => {
  const d = R.int(12, L === 1 ? 29 : 79), q = R.int(L === 1 ? 20 : 30, L === 1 ? 99 : 199), r = L === 1 ? 0 : R.int(0, d - 1), n = q * d + r;
  return Object.assign(num(`${f(n)} ÷ ${d} = ?`, q, { hints: ['Estimate with a friendlier divisor (round ' + d + ' to a ten). Then check by multiplying.', 'Divide, Multiply, Subtract, Bring down.'], steps: [`${d} goes into ${f(n)} ${f(q)} times.`, `${f(q)} × ${d} = ${f(q * d)}.`, `${f(n)} − ${f(q * d)} = ${r}.`], meta: { n, d } }), { kind: 'qr', answerQ: String(q), answerR: String(r), answer: q + ' R' + r, answerText: r ? `${f(q)} R ${r}` : f(q) });
});
def('wn-danger', 'Spot the division slip', (L, R) => {
  const d = R.int(3, 9), q = R.pick([R.int(1, 9) * 100 + R.int(1, 9), R.int(1, 9) * 100 + R.int(1, 9) * 10, R.int(1, 9) * 1000 + R.int(1, 9)]), n = q * d, s = String(q), noZero = +s.replace(/0/g, '');
  const opts = new Set([q, noZero, q * 10, Math.max(1, Math.floor(q / 10)), q + d]); opts.delete(0); const arr = [q, ...[...opts].filter(x => x !== q)].slice(0, 4);
  return choice(`Which is the correct answer for ${f(n)} ÷ ${d}?`, arr.map(f), 0, { R, hints: ['Estimate first: round the dividend and see if the answer is about the right size.', `Check by multiplying: answer × ${d} should give ${f(n)}.`, 'A zero in the answer is easy to lose. Every digit you bring down needs a digit in the answer.'], steps: [`Check each choice by multiplying by ${d}.`, `${f(q)} × ${d} = ${f(n)}, so ${f(q)} is correct.`], meta: { n, d, q } });
});
def('wn-facts', 'Multiplication facts', (L, R) => {
  const a = R.int(L === 1 ? 2 : 3, L === 3 ? 12 : 9), b = R.int(L === 1 ? 2 : 3, L === 3 ? 12 : 9), t = R.int(0, L === 1 ? 1 : 2);
  if (t === 0) return num(`${a} × ${b} = ?`, a * b, { hints: [`Skip count by ${Math.min(a, b)}s, or use a nearby fact you know.`, `Try ${a} × ${b - 1} and add ${a}.`], steps: [`${a} × ${b} = ${a * b}.`], meta: { a, b } });
  if (t === 1) return num(`${a * b} ÷ ${a} = ?`, b, { hints: [`Think: ${a} × ? = ${a * b}.`, 'Division undoes multiplication.'], steps: [`${a} × ${b} = ${a * b}, so ${a * b} ÷ ${a} = ${b}.`], meta: { a, b } });
  return num(`? × ${a} = ${a * b}`, b, { hints: [`Think: ${a * b} ÷ ${a}.`, 'Use the fact family: if ? × ' + a + ' = ' + a * b + ', then ' + a * b + ' ÷ ' + a + ' = ?'], steps: [`${a * b} ÷ ${a} = ${b}.`], meta: { a, b } });
});

/* DECIMAL OPERATIONS */
def('dop-addsub', 'Add and subtract decimals', (L, R) => {
  const p = L === 1 ? 1 : L === 2 ? 2 : 3, a = R.int(10 ** p, 99 * 10 ** p), b = R.int(10 ** (p - 1), a - 1), sub = R.chance(.5), pa = L === 3 ? 3 : p, pb = L === 3 && R.chance(.5) ? 2 : p;
  const bb = pb === pa ? b : Math.floor(b / 10), bs = D(bb, pb), as = D(a, pa), sc = pa;
  const bScaled = bb * 10 ** (pa - pb), ans = sub ? a - bScaled : a + bScaled;
  return num(`${as} ${sub ? '−' : '+'} ${bs} = ?`, trimD(D(ans, sc)), { hints: ['Line up the decimal points. Add zeros so both numbers have the same number of decimal places.', 'Then add or subtract like whole numbers, and put the decimal point straight down.'], steps: [`Line up the decimal points: ${as} and ${D(bScaled, pa)}.`, `${sub ? 'Subtract' : 'Add'} like whole numbers.`, `${as} ${sub ? '−' : '+'} ${bs} = ${trimD(D(ans, sc))}.`], wrong: [], meta: { a, pa, b: bb, pb, sub } });
});
def('dop-shift', 'Multiply or divide by 10, 100, 1000', (L, R) => {
  const op = L === 1 ? 10 : R.pick(L === 2 ? [10, 100] : [100, 1000]), p = R.int(1, 3), v = R.int(11, 999), div = R.chance(.4), z = Math.log10(op), A = D(v, p);
  const ans = div ? D(v, p + z) : D(v * op, p), res = trimD(div ? ans : D(v * op, p));
  return num(`${A} ${div ? '÷' : '×'} ${f(op)} = ?`, res, { hints: [`${op} has ${z} zero${z > 1 ? 's' : ''}: the decimal point moves ${z} place${z > 1 ? 's' : ''} ${div ? 'left' : 'right'}.`, 'Add zeros as place holders if you run out of digits.'], steps: [`Move the decimal point ${z} place${z > 1 ? 's' : ''} ${div ? 'left' : 'right'}.`, `${A} ${div ? '÷' : '×'} ${f(op)} = ${res}.`], wrong: [[trimD(div ? D(v * op, p) : D(v, p + z)), 'Wrong direction. Multiplying makes the number bigger; dividing makes it smaller.']], meta: { v, p, op, div } });
});
def('dop-multiply', 'Multiply decimals', (L, R) => {
  const p = L === 1 ? 1 : 2, v = R.int(12, p === 1 ? 99 : 999), w = R.int(2, 9), A = D(v, p);
  return num(`${A} × ${w} = ?`, trimD(D(v * w, p)), { hints: [`Ignore the decimal point and multiply ${v} × ${w}.`, `Then put the decimal point back: ${p} digit${p > 1 ? 's' : ''} after the point, like the question.`, 'Estimate: round the decimal to a whole number and multiply.'], wrong: [[trimD(D(v * w, p + 1)), 'Check the decimal point. The answer has the same number of digits after the point as the number you started with.'], [trimD(D(v * w, p - 1)), 'Check the decimal point. The answer has the same number of digits after the point as the number you started with.']], steps: [`${v} × ${w} = ${v * w}.`, `${A} has ${p} digit${p > 1 ? 's' : ''} after the point, so the answer does too.`, `${A} × ${w} = ${trimD(D(v * w, p))}.`], meta: { v, p, w } });
});
def('dop-divide', 'Divide decimals', (L, R) => {
  const p = L === 1 ? 1 : 2, w = R.int(2, 9), q = R.int(11, p === 1 ? 99 : 399), n = q * w;
  return num(`${D(n, p)} ÷ ${w} = ?`, trimD(D(q, p)), { hints: ['Divide as if there were no decimal point, then put the point in the answer straight above the point in the number.', `Check: your answer × ${w} should give ${D(n, p)}.`], steps: [`${D(n, p)} ÷ ${w}: divide ${n} ÷ ${w} = ${q}.`, `Put the decimal point straight above the point in ${D(n, p)}.`, `Answer ${trimD(D(q, p))}. Check: ${trimD(D(q, p))} × ${w} = ${trimD(D(n, p))}.`], meta: { n, p, w } });
});
def('dop-money', 'Money problems', (L, R) => {
  const price = R.int(L === 1 ? 25 : 49, L === 1 ? 199 : 599) * (L === 3 ? 1 : 1), qn = R.int(2, 9), t = R.int(0, L === 1 ? 1 : 3), item = R.pick(['notebooks', 'pencils', 'muffins', 'stickers', 'apples', 'bus tickets']);
  if (t === 0) return num(`${item[0].toUpperCase() + item.slice(1)} cost ${money(price)} each. How much do ${qn} cost?`, trimD(D(price * qn, 2)), { pre: '$', answerText: money(price * qn), hints: ['Equal prices, more than one: multiply.', 'Ignore the decimal point, multiply, then put it back with 2 digits after it.'], steps: [`${qn} × ${money(price)}`, `${price} × ${qn} = ${price * qn}, so ${money(price * qn)}.`], meta: { price, qn } });
  if (t === 1 || t === 2) { const pay = Math.ceil(price * qn / 500) * 500 + (t === 2 ? 500 : 0), cost = price * qn; return num(`${qn} ${item} cost ${money(price)} each. You pay with ${money(pay)}. How much change do you get?`, trimD(D(pay - cost, 2)), { pre: '$', answerText: money(pay - cost), hints: ['First find the total cost. Then subtract it from what you paid.', 'Line up the decimal points when you subtract.'], steps: [`Total cost: ${qn} × ${money(price)} = ${money(cost)}.`, `Change: ${money(pay)} − ${money(cost)} = ${money(pay - cost)}.`], meta: { price, qn, pay } }); }
  const total = price * qn;
  return num(`${qn} friends share a bill of ${money(total)} equally. How much does each pay?`, trimD(D(price, 2)), { pre: '$', answerText: money(price), hints: ['Sharing equally: divide.', `Divide ${total} by ${qn}, then put the decimal point in.`], steps: [`${money(total)} ÷ ${qn}`, `${total} ÷ ${qn} = ${price}, so ${money(price)} each.`], meta: { total, qn } });
});

/* FRACTIONS */
def('fr-name', 'Name a fraction', (L, R) => {
  const n = R.int(L === 1 ? 3 : 4, L === 1 ? 8 : 12), k = R.int(1, n - 1);
  if (L < 3 || R.chance(.5)) { const useLine = L === 2; return frac(useLine ? 'What fraction does the arrow show?' : 'What fraction of the bar is shaded?', { n: k, d: n }, 'exact', { visual: useLine ? fracLine(n, k) : fracBars(n, k), hints: [`Count the equal parts in the whole: that is the bottom number.`, `Count the ${useLine ? 'steps from 0 to the arrow' : 'shaded parts'}: that is the top number.`], steps: [`The whole is cut into ${n} equal parts.`, `${k} ${useLine ? 'steps from 0' : 'parts are shaded'}.`, `The fraction is ${k}/${n}.`], formHint: `Write it with ${n} on the bottom.`, meta: { n, k } }); }
  const isProper = x => x.n < x.d, opts = [{ n: k, d: n }, { n: n + R.int(1, 3), d: n }, { n: n, d: n }, { n: n + k, d: n - 1 }].map(x => x.n + '/' + x.d);
  return choice('Which of these is a proper fraction?', opts, 0, { R, hints: ['A proper fraction is less than one whole: the top number is smaller than the bottom number.'], steps: ['Compare the top and the bottom numbers.', `${k}/${n} has a top number smaller than its bottom number, so it is proper.`], meta: { opts } });
});
def('fr-equiv', 'Equivalent fractions', (L, R) => {
  const d1 = R.pick(L === 1 ? [2, 3, 4, 5] : [3, 4, 5, 6, 8]), n1 = R.int(1, d1 - 1), m = R.int(2, L === 1 ? 4 : 9), d2 = d1 * m, askTop = R.chance(.7);
  return num(askTop ? `${n1}/${d1} = ?/${d2}` : `${n1}/${d1} = ${n1 * m}/?`, askTop ? n1 * m : d2, { hints: [`Look at the bottom numbers: ${d1} × ${m} = ${d2}.`, `Whatever you multiply the bottom by, multiply the top by the same number.`], wrong: [[String(askTop ? n1 + (d2 - d1) : d1 + (n1 * m - n1)), 'It looks like you added. To make an equivalent fraction, you multiply the top and bottom by the same number.']], steps: [`${d1} × ${m} = ${d2}, so the multiplier is ${m}.`, `${askTop ? n1 + ' × ' + m + ' = ' + n1 * m : d1 + ' × ' + m + ' = ' + d2}.`, `${n1}/${d1} = ${n1 * m}/${d2}.`], meta: { n1, d1, m, askTop } });
});
def('fr-simplify', 'Simplest form', (L, R) => {
  const g = R.int(2, L === 1 ? 4 : 8), d0 = R.pick([3, 4, 5, 7, 8, 9, 10, 11]), n0 = R.pick([1, 2, 3, 4, 5, 7].filter(x => x < d0 && gcd(x, d0) === 1)), n = n0 * g, d = d0 * g;
  return frac(`Write ${n}/${d} in simplest form.`, { n: n0, d: d0 }, 'simplest', { hints: [`Find the biggest number that divides both ${n} and ${d}.`, `Divide the top and bottom by that number.`], steps: [`The biggest number that divides both ${n} and ${d} is ${g}.`, `${n} ÷ ${g} = ${n0} and ${d} ÷ ${g} = ${d0}.`, `${n}/${d} = ${n0}/${d0}.`], meta: { n, d, g } });
});
def('fr-mixed-name', 'Mixed numbers', (L, R) => {
  const d = R.int(3, L === 1 ? 6 : 10), w = R.int(1, L === 3 ? 3 : 2), k = R.int(1, d - 1);
  return frac('What mixed number do the bars show? (Example: 2 1/3)', { w, n: k, d }, 'mixed', { visual: fracBars(d, k, w), hints: ['Count the full bars: that is the whole number.', 'Then write the fraction for the part of the last bar that is shaded.'], steps: [`${w} full bar${w > 1 ? 's' : ''}.`, `${k} out of ${d} parts shaded in the last bar.`, `${w} ${k}/${d}.`], formHint: 'Write a whole number, a space, then the fraction, like 2 1/3.', meta: { w, k, d } });
});
def('fr-improper', 'Improper and mixed', (L, R) => {
  const d = R.int(2, L === 1 ? 6 : 12), w = R.int(1, L === 3 ? 9 : 4), k = R.int(1, d - 1), toMixed = R.chance(.5);
  if (toMixed) return frac(`Write ${w * d + k}/${d} as a mixed number. (Example: 2 1/3)`, { w, n: k, d }, 'mixed', { hints: [`How many times does ${d} go into ${w * d + k}? That is the whole number part.`, 'The remainder is the top number of the fraction.'], steps: [`${w * d + k} ÷ ${d} = ${w} with remainder ${k}.`, `${w} whole${w > 1 ? 's' : ''} and ${k}/${d} left over.`, `${w * d + k}/${d} = ${w} ${k}/${d}.`], formHint: 'Write it as a mixed number, like 2 1/3.', meta: { w, k, d, toMixed } });
  return frac(`Write ${w} ${k}/${d} as an improper fraction.`, { n: w * d + k, d }, 'exact', { hints: [`Each whole is ${d}/${d}. How many ${d}ths in ${w} wholes?`, `Add the ${k} extra ${d}ths.`], steps: [`${w} × ${d} = ${w * d}.`, `${w * d} + ${k} = ${w * d + k}.`, `${w} ${k}/${d} = ${w * d + k}/${d}.`], formHint: `Write it as one fraction with ${d} on the bottom.`, meta: { w, k, d, toMixed } });
});
def('fr-compare', 'Compare fractions', (L, R) => {
  let a, b;
  if (L === 1) { const d = R.int(3, 12); a = { n: R.int(1, d - 1), d }; b = { n: R.int(1, d - 1), d }; if (R.chance(.4)) { const n = R.int(1, 8); a = { n, d: R.int(n + 1, 12) }; b = { n, d: R.int(n + 1, 12) }; } }
  else { const d = R.pick([2, 3, 4, 5, 6]), m = R.int(2, 4); a = { n: R.int(1, d - 1), d }; const d2 = d * m; b = { n: R.int(1, d2 - 1), d: d2 }; }
  const x = a.n * b.d, y = b.n * a.d, ans = x < y ? '<' : x > y ? '>' : '=';
  const bar = (fr, c) => '';
  return choice(`Which symbol makes this true?  ${a.n}/${a.d}  ◻  ${b.n}/${b.d}`, ['<', '>', '='], ['<', '>', '='].indexOf(ans), { keep: true, hints: a.d === b.d ? ['Same bottom number: the bigger top number is the bigger fraction.'] : a.n === b.n ? ['Same top number: the smaller bottom number means bigger pieces.'] : ['Make the bottom numbers the same, then compare the top numbers.', `Common bottom number: ${lcm(a.d, b.d)}.`], steps: [a.d === b.d ? 'The bottom numbers match, so compare the top numbers.' : `Common denominator ${lcm(a.d, b.d)}: ${a.n * (lcm(a.d, b.d) / a.d)}/${lcm(a.d, b.d)} and ${b.n * (lcm(a.d, b.d) / b.d)}/${lcm(a.d, b.d)}.`, `${a.n}/${a.d} ${ans} ${b.n}/${b.d}.`], meta: { a, b } });
});
def('fr-order', 'Order fractions', (L, R) => {
  const d = R.pick([2, 3, 4, 5]), m = R.pick([2, 3, 4]), set = new Set(); const ds = [d, d * m, d * 2]; const list = [];
  while (list.length < 3) { const dd = R.pick(ds), nn = R.int(1, dd - 1); if (!list.some(x => x.n * dd === nn * x.d)) list.push({ n: nn, d: dd }); }
  const val = x => x.n / x.d, sorted = list.slice().sort((p, q) => p.n * q.d - q.n * p.d), s = x => x.n + '/' + x.d, correct = sorted.map(s).join(', ');
  const alts = new Set([correct]); for (let t = 0; t < 30 && alts.size < 4; t++) alts.add(R.shuf(list).map(s).join(', '));
  return choice('Which list is in order from least to greatest?', [...alts], 0, { R, hints: ['Change all the fractions so they have the same bottom number. Then order the top numbers.', `A common bottom number for ${[...new Set(list.map(x => x.d))].join(', ')} is ${list.map(x => x.d).reduce(lcm)}.`], steps: [`Common bottom number: ${list.map(x => x.d).reduce(lcm)}.`, list.map(x => `${s(x)} = ${x.n * (list.map(y => y.d).reduce(lcm) / x.d)}/${list.map(y => y.d).reduce(lcm)}`).join(', ') + '.', `Least to greatest: ${correct}.`], meta: { list } });
});
def('fr-add', 'Add and subtract fractions', (L, R) => {
  const d = R.pick(L === 1 ? [4, 5, 6, 8, 10, 12] : [2, 3, 4, 5, 6]), m = L === 1 ? 1 : R.int(2, 4), d2 = d * m, sub = R.chance(.4), common = d2;
  let a = { n: R.int(1, d - 1), d }, b = { n: R.int(1, d2 - 1), d: d2 };
  if (sub) {
    let top = a.n * m, bot = b.n; let X = a, Y = b;                       // X and Y as shown; compare on the common denominator
    if (top < bot) { [X, Y] = [Y, X]; [top, bot] = [bot, top]; }
    if (top === bot) { if (Y === b) { Y = { n: Math.max(1, b.n - 1), d: d2 }; bot = Y.n; } else { Y = { n: Math.max(1, a.n - 1), d }; bot = Y.n * m; } if (top === bot) { X = { n: X.n + 1, d: X.d }; top = X.n * (X.d === d ? m : 1); } }
    const ans = { n: top - bot, d: common }, sm = simp(ans);
    return frac(`${X.n}/${X.d} − ${Y.n}/${Y.d} = ?  (simplest form)`, sm, 'simplest', { hints: ['Make the bottom numbers the same, then subtract the top numbers.', 'The bottom number stays the same.'], steps: [`Common bottom number: ${common}.`, `${top}/${common} − ${bot}/${common} = ${ans.n}/${common}.`, sm.n !== ans.n ? `Simplify: ${sm.n}/${sm.d}.` : 'It is already in simplest form.'], formHint: 'Write it in simplest form.', meta: { op: '-' } });
  }
  const A = a.n * m, ans = { n: A + b.n, d: common }, s2 = simp(ans);
  const addBottoms = [[`${a.n + b.n}/${a.d + b.d}`, 'You added the bottom numbers too. When you add fractions, the bottom number (the size of the pieces) does not get added.']];
  if (s2.n >= s2.d) { const w = Math.floor(s2.n / s2.d), r = s2.n % s2.d; return frac(`${a.n}/${a.d} + ${b.n}/${b.d} = ?  (Write a mixed number in simplest form.)`, r ? { w, n: r, d: s2.d } : { n: w, d: 1 }, r ? 'mixed' : 'simplest', { hints: ['Make the bottom numbers the same, then add the top numbers.', 'If the top is bigger than the bottom, change it to a mixed number.'], steps: [`Common bottom number: ${common}.`, `${A}/${common} + ${b.n}/${common} = ${ans.n}/${common}.`, `${ans.n}/${common} = ${r ? w + ' ' + r + '/' + s2.d : w}.`], formHint: 'Write it as a mixed number in simplest form, like 1 1/4.', wrong: addBottoms, meta: { op: '+' } }); }
  return frac(`${a.n}/${a.d} + ${b.n}/${b.d} = ?  (simplest form)`, s2, 'simplest', { hints: ['Make the bottom numbers the same, then add the top numbers.', 'The bottom number stays the same.'], steps: [`Common bottom number: ${common}.`, `${A}/${common} + ${b.n}/${common} = ${ans.n}/${common}.`, s2.n !== ans.n ? `Simplify: ${s2.n}/${s2.d}.` : 'It is already in simplest form.'], formHint: 'Write it in simplest form.', wrong: addBottoms, meta: { op: '+' } });
});
function simp(x) { const g = gcd(x.n, x.d); return { n: x.n / g, d: x.d / g }; }
def('rp-ratio', 'Ratios', (L, R) => {
  const names = R.pick([['red', 'blue'], ['girls', 'boys'], ['cats', 'dogs'], ['apples', 'pears']]), a = R.int(2, 9), b = R.int(2, 9), t = R.int(0, L === 1 ? 0 : 1);
  if (a === b) return SK['rp-ratio'].gen(L, R);
  const q = { kind: 'ratio', hints: [], steps: [], wrong: [] };
  if (t === 0) return Object.assign(q, { prompt: `A group has ${a} ${names[0]} and ${b} ${names[1]}. Write the ratio of ${names[0]} to ${names[1]}. (Example: 3:5)`, answer: a + ':' + b, answerText: a + ':' + b, hints: ['A ratio compares two amounts. Write the first amount, a colon, then the second.', 'Keep the order the question gives.'], steps: [`${names[0]} to ${names[1]} is ${a} to ${b}.`, `${a}:${b}`], wrong: [[b + ':' + a, 'Check the order. The ratio of ' + names[0] + ' to ' + names[1] + ' starts with ' + names[0] + '.']], visual: marbles([[names[0], a], [names[1], b]]), meta: { a, b } });
  return Object.assign(q, { prompt: `A group has ${a} ${names[0]} and ${b} ${names[1]}. Write the ratio of ${names[0]} to the whole group. (Example: 3:8)`, answer: a + ':' + (a + b), answerText: a + ':' + (a + b), hints: ['Part-to-whole compares one part to the total.', `First find the total: ${a} + ${b}.`], steps: [`Total: ${a} + ${b} = ${a + b}.`, `${names[0]} to the whole is ${a}:${a + b}.`], wrong: [[a + ':' + b, 'That compares part to part. For the whole, use the total.']], visual: marbles([[names[0], a], [names[1], b]]), meta: { a, b } });
});
def('rp-percent', 'Percents', (L, R) => {
  const opts = L === 1 ? [[1, 2, 50], [1, 4, 25], [3, 4, 75], [1, 10, 10], [7, 10, 70], [3, 10, 30], [1, 5, 20], [2, 5, 40]] : [[3, 5, 60], [4, 5, 80], [9, 10, 90], [1, 20, 5], [3, 20, 15], [7, 20, 35], [1, 25, 4], [3, 25, 12], [7, 50, 14], [9, 50, 18], [13, 20, 65], [17, 20, 85]];
  const [n, d, p] = R.pick(opts), t = R.int(0, L === 3 ? 2 : 1);
  if (t === 0) return num(`Write ${n}/${d} as a percent.`, p, { unit: '%', hints: ['A percent is a fraction out of 100.', `${d} × ? = 100. Multiply the top by the same number.`], steps: [`${d} × ${100 / d} = 100.`, `${n} × ${100 / d} = ${p}.`, `${n}/${d} = ${p}/100 = ${p}%.`], meta: { n, d, p } });
  if (t === 1) return num(`Write ${p}% as a decimal.`, D(p, 2), { hints: ['Percent means out of 100: 35% = 35/100.', 'Hundredths: two digits after the point.'], steps: [`${p}% = ${p}/100.`, `${p}/100 = ${D(p, 2)}.`], meta: { p } });
  return num(`Write ${D(p, 2)} as a percent.`, p, { unit: '%', hints: ['A decimal with 2 places is hundredths. Hundredths mean out of 100.'], steps: [`${D(p, 2)} = ${p}/100.`, `${p}/100 = ${p}%.`], meta: { p } });
});

/* PATTERNS AND ALGEBRA */
def('al-eval', 'Evaluate expressions', (L, R) => {
  const n = R.int(2, L === 1 ? 9 : 12), a = R.int(2, 9), b = R.int(1, 15), t = R.int(0, L === 1 ? 1 : 2);
  const ex = t === 0 ? [`n + ${b}`, n + b] : t === 1 ? [`${a}n`, a * n] : R.chance(.5) ? [`${a}n + ${b}`, a * n + b] : [`${a}n − ${Math.min(b, a * n - 1)}`, a * n - Math.min(b, a * n - 1)];
  return num(`If n = ${n}, what is ${ex[0]}?`, ex[1], { hints: [`Replace n with ${n}.`, `${a}n means ${a} × n.`], steps: [`Replace n with ${n}.`, `${ex[0].replace(/n/g, '(' + n + ')')}`, `= ${ex[1]}.`], meta: { expr: ex[0].replace(/(\d)n/g, '$1*n').replace(/−/g, '-'), n } });
});
def('al-solve', 'Solve equations', (L, R) => {
  const n = R.int(2, 15), a = R.int(2, 9), b = R.int(1, 20), t = R.int(0, L === 1 ? 1 : L === 2 ? 3 : 4);
  const eq = [[`n + ${b} = ${n + b}`, 'Subtract ' + b + ' from both sides.', `${n + b} − ${b} = ${n}`], [`${a}n = ${a * n}`, `Divide both sides by ${a}.`, `${a * n} ÷ ${a} = ${n}`], [`n − ${b} = ${n - b + 0}`.replace(/^n − (\d+) = (-?\d+)/, (m, x, y) => `n − ${b} = ${n}`), 'Add ' + b + ' to both sides.', `${n} + ${b}`], [`n ÷ ${a} = ${n}`, `Multiply both sides by ${a}.`, `${n} × ${a}`], [`${a}n + ${b} = ${a * n + b}`, `Undo the + ${b} first, then the × ${a}.`, `(${a * n + b} − ${b}) ÷ ${a} = ${n}`]][t];
  let ans = n, eqs = eq[0];
  if (t === 2) { eqs = `n − ${b} = ${n}`; ans = n + b; eq[2] = `${n} + ${b} = ${n + b}`; } if (t === 3) { eqs = `n ÷ ${a} = ${n}`; ans = n * a; eq[2] = `${n} × ${a} = ${n * a}`; }
  const right = eqs.split('= ')[1], same = t === 0 ? +right + b : t === 1 ? +right * a : t === 2 ? n - b : n / a;
  return num(`Solve for n:   ${eqs}`, ans, { wrong: same !== ans && Number.isInteger(same) ? [[String(same), 'You used the same operation again. Use the opposite (inverse) operation to undo it.']] : [], hints: ['Use the opposite (inverse) operation to get n by itself.', eq[1], 'Check by putting your answer back in for n.'], steps: [eq[1], eq[2] + (t === 2 || t === 3 ? '.' : '.'), `Check: replace n with ${ans} in ${eqs}.`], meta: { eq: eqs, ans } });
});
def('al-write', 'Write expressions', (L, R) => {
  const b = R.int(2, 12), a = R.int(2, 9), cases = [[`${b} more than a number n`, `n + ${b}`, [`n − ${b}`, `${b}n`, `${b} − n`]], [`${a} times a number n`, `${a}n`, [`n + ${a}`, `n ÷ ${a}`, `${a} + n`]], [`${b} less than a number n`, `n − ${b}`, [`${b} − n`, `n + ${b}`, `${b}n`]], [`${a} times a number n, plus ${b}`, `${a}n + ${b}`, [`${a} + ${b}n`, `${a}(n + ${b})`, `${a}n − ${b}`]], [`a number n shared equally by ${a}`, `n ÷ ${a}`, [`${a} ÷ n`, `${a}n`, `n − ${a}`]]], c = R.pick(L === 1 ? cases.slice(0, 3) : cases);
  return choice(`Which expression means "${c[0]}"?`, [c[1], ...c[2]], 0, { R, hints: ['Underline the key words: more than = +, less than = −, times = ×, shared = ÷.', '"Less than" flips the order: 5 less than n is n − 5.'], steps: [`Key words in "${c[0]}" tell the operation.`, `The expression is ${c[1]}.`], meta: { c } });
});
def('seq-next', 'Patterns and sequences', (L, R) => {
  const dec = L === 3 && R.chance(.5), step = R.int(2, L === 1 ? 6 : 12), start = dec ? R.int(60, 150) : R.int(1, 30), s = dec ? -step : step, len = 4 + (L === 1 ? 0 : 1), t = R.int(0, L === 1 ? 0 : 2);
  const terms = Array.from({ length: len }, (_, i) => start + s * i);
  if (t === 0) return num(`Look at the pattern: ${terms.join(', ')}, ?  What comes next?`, start + s * len, { hints: ['Subtract neighbouring terms to find the rule.', `The difference between terms is ${s > 0 ? '+' : '−'}${Math.abs(s)}.`], steps: [`The rule is ${s > 0 ? 'add' : 'subtract'} ${Math.abs(s)} each time.`, `${terms[len - 1]} ${s > 0 ? '+' : '−'} ${Math.abs(s)} = ${start + s * len}.`], meta: { start, s, len } });
  if (t === 1) { const miss = R.int(1, len - 2), shown = terms.map((x, i) => i === miss ? '?' : x).join(', '); return num(`Look at the pattern: ${shown}.  What is the missing number?`, terms[miss], { hints: ['Find the rule from the numbers you can see.', 'Use the rule to fill the gap.'], steps: [`The rule is ${s > 0 ? 'add' : 'subtract'} ${Math.abs(s)}.`, `${terms[miss - 1]} ${s > 0 ? '+' : '−'} ${Math.abs(s)} = ${terms[miss]}.`], meta: { start, s, miss } }); }
  const nth = R.int(8, 15); return num(`A pattern starts at ${start} and ${s > 0 ? 'adds' : 'subtracts'} ${Math.abs(s)} each time. What is the ${nth}th term?`, start + s * (nth - 1), { hints: [`The 1st term is ${start}. How many jumps to get to the ${nth}th term?`, `${nth - 1} jumps of ${s > 0 ? '+' : '−'}${Math.abs(s)}.`], steps: [`There are ${nth - 1} jumps from term 1 to term ${nth}.`, `${start} ${s > 0 ? '+' : '−'} ${nth - 1} × ${Math.abs(s)} = ${start + s * (nth - 1)}.`], meta: { start, s, nth } });
});

/* GEOMETRY AND MEASUREMENT */
def('geo-polygon', 'Polygons and lines', (L, R) => {
  const names = { 3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 7: 'heptagon', 8: 'octagon', 9: 'nonagon', 10: 'decagon' }, t = R.int(0, 2);
  if (t === 0) { const n = R.int(L === 1 ? 3 : 5, L === 1 ? 6 : 10), opts = R.shuf(Object.keys(names).filter(k => +k !== n)).slice(0, 3).map(k => names[k]).concat(names[n]); return choice('What is this polygon called?', opts, 3, { R, visual: polygon(n), hints: ['Count the sides. The name tells the number: tri = 3, quad = 4, penta = 5, hexa = 6, hepta = 7, octa = 8.'], steps: [`Count the sides: ${n}.`, `A polygon with ${n} sides is a ${names[n]}.`], meta: { n } }); }
  if (t === 1) { const n = R.int(3, 10); return num(`How many sides does a ${names[n]} have?`, n, { hints: ['The beginning of the word tells the number: tri = 3, quad = 4, penta = 5, hexa = 6, hepta = 7, octa = 8, nona = 9, deca = 10.'], steps: [`A ${names[n]} has ${n} sides.`], meta: { n } }); }
  const k = R.pick(['parallel', 'perpendicular', 'intersecting']); return choice('How are these two lines related?', ['Parallel', 'Perpendicular', 'Intersecting (but not perpendicular)'], ['parallel', 'perpendicular', 'intersecting'].indexOf(k), { keep: true, visual: twoLines(k), hints: ['Parallel lines never meet. Perpendicular lines cross at a right angle (a square corner).', 'Intersecting lines cross at any angle.'], steps: [k === 'parallel' ? 'The lines stay the same distance apart and never meet: parallel.' : k === 'perpendicular' ? 'The lines cross to make square corners: perpendicular.' : 'The lines cross, but not at a right angle: intersecting.'], meta: { k } });
});
def('geo-triangle', 'Classify triangles', (L, R) => {
  if (L === 1 || R.chance(.5)) {
    const t = R.pick(['equilateral', 'isosceles', 'scalene']); let a, b, c; if (t === 'equilateral') { a = b = c = R.int(3, 9); } else if (t === 'isosceles') { a = b = R.int(4, 9); c = R.int(2, a * 2 - 1); if (c === a) c = a - 1; } else { do { a = R.int(3, 10); b = R.int(3, 10); c = R.int(3, 10); } while (a === b || b === c || a === c || a + b <= c || a + c <= b || b + c <= a); }
    return choice(`A triangle has sides ${a} cm, ${b} cm and ${c} cm. What type of triangle is it?`, ['Equilateral', 'Isosceles', 'Scalene'], ['equilateral', 'isosceles', 'scalene'].indexOf(t), { keep: true, visual: triPic(a, b, c, { sides: [a + ' cm', b + ' cm', c + ' cm'] }, `A triangle drawn to scale with sides ${a} cm, ${b} cm and ${c} cm.`), hints: ['Equilateral: all 3 sides equal. Isosceles: exactly 2 sides equal. Scalene: no sides equal.', 'Compare the three lengths.'], steps: [`Sides: ${a}, ${b}, ${c}.`, t === 'equilateral' ? 'All three are equal: equilateral.' : t === 'isosceles' ? 'Exactly two are equal: isosceles.' : 'None are equal: scalene.'], meta: { a, b, c } });
  }
  const k = R.pick(['acute', 'right', 'obtuse']); let A, B, C; if (k === 'right') { A = 90; B = R.int(20, 70); C = 90 - B; } else if (k === 'obtuse') { A = R.int(95, 140); B = R.int(10, 170 - A - 5); C = 180 - A - B; } else { do { A = R.int(40, 85); B = R.int(40, 85); C = 180 - A - B; } while (C >= 90 || C < 30); }
  return choice(`A triangle has angles ${A}°, ${B}° and ${C}°. What type of triangle is it?`, ['Acute (all angles less than 90°)', 'Right (one angle of 90°)', 'Obtuse (one angle more than 90°)'], ['acute', 'right', 'obtuse'].indexOf(k), { keep: true, visual: triPic(Math.sin(A * Math.PI / 180), Math.sin(B * Math.PI / 180), Math.sin(C * Math.PI / 180), { angles: [A + '°', B + '°', C + '°'] }, `A triangle drawn to scale with angles ${A}°, ${B}° and ${C}°.`), hints: ['Look at the biggest angle. Less than 90° → acute. Exactly 90° → right. More than 90° → obtuse.'], steps: [`The biggest angle is ${Math.max(A, B, C)}°.`, k === 'acute' ? 'All angles are less than 90°: acute.' : k === 'right' ? 'One angle is exactly 90°: right.' : 'One angle is more than 90°: obtuse.'], meta: { A, B, C } });
});
def('geo-angle', 'Angles', (L, R) => {
  const t = R.int(0, L === 1 ? 0 : 1);
  if (t === 0) { const deg = R.pick([30, 45, 60, 75, 90, 110, 120, 135, 150, 170, 180]), k = deg === 180 ? 'Straight' : deg === 90 ? 'Right' : deg < 90 ? 'Acute' : 'Obtuse'; return choice('What kind of angle is this?', ['Acute (less than 90°)', 'Right (exactly 90°)', 'Obtuse (between 90° and 180°)', 'Straight (180°)'], ['Acute', 'Right', 'Obtuse', 'Straight'].indexOf(k), { keep: true, visual: deg === 180 ? svg(260, 130, '<line x1="30" y1="100" x2="230" y2="100" class="sk bold"/>', 'A straight line made of two arms pointing in opposite directions.') : angleOnly(deg), hints: ['Compare it to a square corner (90°).', 'Smaller than a square corner → acute. Bigger → obtuse.'], steps: [k === 'Acute' ? 'It is smaller than a square corner: acute.' : k === 'Right' ? 'It makes a square corner: right.' : k === 'Obtuse' ? 'It is bigger than a square corner but less than a straight line: obtuse.' : 'It is a straight line: 180°.'], meta: { deg } }); }
  const deg = R.pick(L === 2 ? [20, 40, 50, 70, 110, 130, 140, 160] : [15, 25, 35, 55, 65, 85, 105, 115, 125, 145, 155]);
  return num('What angle does the protractor show? (The 0° mark is on the right.)', deg, { unit: '°', visual: protractor(deg), hints: ['Find where the ray crosses the scale. Start at 0° on the right and count up.', 'Use the bigger numbers, 30, 60, 90 and so on, to check your answer is close.'], steps: ['The base arm lines up with 0° on the right.', `The ray crosses the scale at ${deg}°.`], meta: { deg } });
});
const SOLIDS = [['cube', 6, 12, 8, '6 squares'], ['rectangular prism', 6, 12, 8, '6 rectangles'], ['triangular prism', 5, 9, 6, '2 triangles and 3 rectangles'], ['square pyramid', 5, 8, 5, '1 square and 4 triangles'], ['triangular pyramid', 4, 6, 4, '4 triangles'], ['pentagonal prism', 7, 15, 10, '2 pentagons and 5 rectangles'], ['hexagonal prism', 8, 18, 12, '2 hexagons and 6 rectangles'], ['pentagonal pyramid', 6, 10, 6, '1 pentagon and 5 triangles']];
def('geo-solids', '3-D objects', (L, R) => {
  const s = R.pick(L === 1 ? SOLIDS.slice(0, 5) : SOLIDS), t = R.int(0, 2), what = [['faces', 1], ['edges', 2], ['vertices', 3]][t];
  if (R.chance(.35) && L > 1) { const pool = SOLIDS.filter(x => x[0] !== 'cube' && x[0] !== 'rectangular prism'), q = R.pick(pool), others = R.shuf(pool.filter(x => x !== q)).slice(0, 3).map(x => x[0]).concat(q[0]); return choice(`Which 3-D object has ${q[4]} as its faces?`, others, 3, { R, hints: ['Picture each object. Count and name its faces.'], steps: [`A ${q[0]} has ${q[4]}.`], meta: { q: q[0] } }); }
  return num(`How many ${what[0]} does a ${s[0]} have?`, s[what[1]], { hints: ['Picture the object (or a net of it) and count carefully. Mark each one as you count.', what[0] === 'faces' ? 'A face is a flat side.' : what[0] === 'edges' ? 'An edge is where two faces meet.' : 'A vertex is a corner where edges meet.'], steps: [`A ${s[0]} has ${s[1]} faces, ${s[2]} edges and ${s[3]} vertices.`, `${what[0]}: ${s[what[1]]}.`], meta: { s: s[0], what: what[0] } });
});
def('geo-perimeter', 'Perimeter', (L, R) => {
  const l = R.int(4, 20), w = R.int(2, l - 1), t = R.int(0, L === 1 ? 0 : 1);
  if (t === 0) return num(`What is the perimeter of this rectangle?`, 2 * (l + w), { unit: 'cm', visual: rectPic(l, w, { unit: 'cm' }), hints: ['Perimeter is the distance all the way around.', 'A rectangle has 2 lengths and 2 widths.'], steps: [`${l} + ${w} + ${l} + ${w} = ${2 * (l + w)}, or 2 × (${l} + ${w}).`], meta: { l, w } });
  return num(`A rectangle has a perimeter of ${2 * (l + w)} cm and a length of ${l} cm. What is its width?`, w, { unit: 'cm', hints: [`Half the perimeter is length + width: ${l + w}.`, `Subtract the length ${l}.`], steps: [`${2 * (l + w)} ÷ 2 = ${l + w}.`, `${l + w} − ${l} = ${w}.`], meta: { l, w } });
});
def('geo-area', 'Area', (L, R) => {
  const l = R.int(3, L === 1 ? 9 : 14), w = R.int(2, l - 1), t = R.int(0, L === 1 ? 0 : L === 2 ? 1 : 2);
  if (t === 0) return num(`What is the area of this rectangle? (Each square is 1 square unit.)`, l * w, { unit: 'square units', visual: rectPic(l, w, { grid: true, lt: l, wt: w }), hints: ['Area is how many squares cover the shape.', 'Multiply the length by the width.'], steps: [`${l} × ${w} = ${l * w}.`], meta: { l, w } });
  if (t === 1) return num(`What is the area of a rectangle ${l} m long and ${w} m wide?`, l * w, { unit: 'm²', hints: ['Area of a rectangle = length × width.', 'Square metres (m²) measure area.'], steps: [`${l} × ${w} = ${l * w} m².`], meta: { l, w } });
  const A = R.int(8, 12), B = R.int(7, 10), C = R.int(3, A - 3), D2 = R.int(2, B - 3); const area = A * B - C * D2;
  return num('What is the area of this L-shape?', area, { unit: 'cm²', visual: lShape(A, B, C, D2, 'cm'), hints: ['Find the area of the big rectangle, then subtract the corner that is missing.', 'Or split the shape into two rectangles and add.'], steps: [`Big rectangle: ${A} × ${B} = ${A * B}.`, `Missing corner: ${C} × ${D2} = ${C * D2}.`, `${A * B} − ${C * D2} = ${area} cm².`], meta: { A, B, C, D2 } });
});
def('geo-volume', 'Volume', (L, R) => {
  const l = R.int(2, L === 1 ? 6 : 10), w = R.int(2, L === 1 ? 5 : 8), h = R.int(2, L === 1 ? 5 : 9), t = R.int(0, L === 3 ? 1 : 0);
  if (t === 0) return num('What is the volume of this box?', l * w * h, { unit: 'cm³', visual: prism(l, w, h), hints: ['Volume is how many 1 cm cubes fit inside.', 'Multiply length × width × height.'], steps: [`${l} × ${w} = ${l * w} cubes in one layer.`, `${h} layers: ${l * w} × ${h} = ${l * w * h} cm³.`], meta: { l, w, h } });
  return num(`A box has a base of ${l * w} cm² and a height of ${h} cm. What is its volume?`, l * w * h, { unit: 'cm³', hints: ['Base area is the number of cubes in one layer.', 'Multiply by the number of layers (the height).'], steps: [`${l * w} × ${h} = ${l * w * h} cm³.`], meta: { base: l * w, h } });
});
def('geo-capacity', 'Capacity', (L, R) => {
  const t = R.int(0, L === 1 ? 1 : 3);
  if (t === 0) { const v = R.int(2, 9); return num(`${v} L = ? mL`, v * 1000, { fmt: true, hints: ['1 L = 1 000 mL. Multiply by 1 000 to change litres to millilitres.'], steps: [`${v} × 1 000 = ${f(v * 1000)} mL.`], meta: { v } }); }
  if (t === 1) { const v = R.int(2, 9) * 1000 + R.pick([0, 500, 0]); return num(`${f(v)} mL = ? L`, String(v / 1000), { hints: ['1 000 mL = 1 L. Divide by 1 000 to change millilitres to litres.'], steps: [`${f(v)} ÷ 1 000 = ${v / 1000} L.`], meta: { v } }); }
  if (t === 2) { const l = R.int(4, 12), w = R.int(3, 10), h = R.int(2, 9); return num(`A tank is ${l} cm long, ${w} cm wide and ${h} cm tall. How many millilitres of water can it hold? (1 cm³ holds 1 mL.)`, l * w * h, { fmt: true, unit: 'mL', hints: ['Volume in cm³ equals capacity in mL.', 'Volume = length × width × height.'], steps: [`${l} × ${w} × ${h} = ${l * w * h} cm³.`, `${l * w * h} cm³ = ${l * w * h} mL.`], meta: { l, w, h } }); }
  const cups = R.pick([250, 200, 500]), v = cups * R.int(3, 12); return num(`A jug holds ${f(v)} mL. How many ${cups} mL cups can be filled from it?`, v / cups, { hints: ['Division finds how many equal groups fit.', `${f(v)} ÷ ${cups}`], steps: [`${f(v)} ÷ ${cups} = ${v / cups}.`], meta: { v, cups } });
});
def('geo-pairs', 'Ordered pairs', (L, R) => {
  const t = R.int(0, L === 1 ? 0 : 1), pts = []; const labels = ['A', 'B', 'C', 'D']; while (pts.length < 4) { const x = R.int(1, 9), y = R.int(1, 9); if (!pts.some(p => p[1] === x || p[2] === y)) pts.push([labels[pts.length], x, y]); }
  if (t === 0) { const p = pts[R.int(0, 3)]; return Object.assign(num(`What are the coordinates of point ${p[0]}? (Write it like 3, 5)`, '0', { visual: grid(pts), hints: ['Go across first (x), then up (y).', 'Start at 0. Count across to find the point, then count up.'], steps: [`Across: ${p[1]}.`, `Up: ${p[2]}.`, `Point ${p[0]} is (${p[1]}, ${p[2]}).`], meta: { p } }), { kind: 'pair', answer: p[1] + ',' + p[2], answerText: `(${p[1]}, ${p[2]})`, wrongSwap: p[2] + ',' + p[1] }); }
  const p = pts[R.int(0, 3)], opts = pts.map(x => x[0]); return choice(`Which point is at (${p[1]}, ${p[2]})?`, opts, opts.indexOf(p[0]), { keep: true, visual: grid(pts), hints: ['The first number tells how far across. The second tells how far up.', `Start at 0, go ${p[1]} across, then ${p[2]} up.`], steps: [`Across ${p[1]}, up ${p[2]}.`, `That is point ${p[0]}.`], meta: { p } });
});
def('geo-symmetry', 'Symmetry', (L, R) => {
  const shapes = [['equilateral triangle', 3, 3], ['square', 4, 4], ['rectangle (not a square)', 2, 2], ['regular pentagon', 5, 5], ['regular hexagon', 6, 6], ['rhombus (not a square)', 2, 2], ['parallelogram (not a rectangle)', 0, 2], ['isosceles trapezoid', 1, 1], ['regular octagon', 8, 8]], s = R.pick(L === 1 ? shapes.slice(0, 5) : shapes), lines = R.chance(.5);
  return num(lines ? `How many lines of symmetry does ${/^[aeiou]/.test(s[0]) ? 'an' : 'a'} ${s[0]} have?` : `What is the order of rotational symmetry of ${/^[aeiou]/.test(s[0]) ? 'an' : 'a'} ${s[0]}? (How many times does it match itself in one full turn?)`, lines ? s[1] : s[2], { hints: lines ? ['A line of symmetry folds the shape into two matching halves.', 'Picture folding it in different ways.'] : ['Turn the shape a full circle. Count how many times it looks exactly the same.', 'A regular polygon with n sides matches itself n times.'], steps: [lines ? `A ${s[0]} has ${s[1]} line${s[1] === 1 ? '' : 's'} of symmetry.` : `A ${s[0]} fits onto itself ${s[2]} time${s[2] === 1 ? '' : 's'} in one full turn.`], meta: { s: s[0], lines } });
});
def('geo-transform', 'Slides, flips and turns', (L, R) => {
  const t = R.int(0, L === 1 ? 0 : 1);
  if (t === 0) { const k = R.pick([['slides 4 units right and 2 units up, with no turning or flipping', 'Translation (slide)'], ['is the mirror image across a line', 'Reflection (flip)'], ['turns 90° around a point', 'Rotation (turn)'], ['turns around a point and ends up facing a new way', 'Rotation (turn)'], ['flips over a line like a page in a book', 'Reflection (flip)'], ['moves along a straight path without turning', 'Translation (slide)']]); return choice(`A shape ${k[0]}. Which transformation is this?`, ['Translation (slide)', 'Reflection (flip)', 'Rotation (turn)'], ['Translation (slide)', 'Reflection (flip)', 'Rotation (turn)'].indexOf(k[1]), { keep: true, hints: ['Slide = translation. Flip = reflection. Turn = rotation.'], steps: [`${k[1]}.`], meta: { k } }); }
  const x = R.int(1, 5), y = R.int(1, 5), dx = R.int(1, 4), dy = R.int(1, 4), x2 = x + dx, y2 = y + dy;
  return Object.assign(num(`Point A is at (${x}, ${y}). It slides ${dx} right and ${dy} up. Where does it land? (Write it like 3, 5)`, '0', { visual: grid([['A', x, y]], 10), hints: ['Right changes the first number (x). Up changes the second number (y).', `${x} + ${dx} = ?   and   ${y} + ${dy} = ?`], steps: [`x: ${x} + ${dx} = ${x2}.`, `y: ${y} + ${dy} = ${y2}.`, `It lands at (${x2}, ${y2}).`], meta: { x, y, dx, dy } }), { kind: 'pair', answer: x2 + ',' + y2, answerText: `(${x2}, ${y2})` });
});

/* DATA AND PROBABILITY */
const LIKE = ['impossible', 'unlikely', 'equally likely', 'likely', 'certain'];
def('pr-words', 'How likely?', (L, R) => {
  const total = R.int(4, 10), red = R.pick([0, total, 1, total - 1, total / 2 | 0]), blue = total - red; let k;
  const p = red / total; k = red === 0 ? 0 : red === total ? 4 : p < .5 ? 1 : p > .5 ? 3 : 2; if (red * 2 === total) k = 2;
  return choice(`A bag has ${red} red and ${blue} blue marbles. You pick one without looking. How likely is it to be red?`, ['Impossible', 'Unlikely', 'Equally likely', 'Likely', 'Certain'], k, { keep: true, visual: marbles([['red', red], ['blue', blue]].filter(x => x[1] > 0)), hints: ['Compare the red marbles to all the marbles.', 'None → impossible. All → certain. Fewer than half → unlikely. More than half → likely. Exactly half → equally likely.'], steps: [`${red} of ${total} marbles are red.`, `That is ${LIKE[k]}.`], meta: { red, total } });
});
def('pr-theory', 'Theoretical probability', (L, R) => {
  const t = R.int(0, 2);
  if (t === 0) { const nm = ['red', 'blue', 'yellow', 'green'], parts = R.int(4, 8), counts = Array(4).fill(0); for (let i = 0; i < parts; i++) counts[R.int(0, 3)]++; const idx = R.pick([0, 1, 2, 3].filter(i => counts[i] > 0)); return frac(`A spinner has ${parts} equal sections. ${counts[idx]} ${counts[idx] === 1 ? 'is' : 'are'} ${nm[idx]}. What is the probability of landing on ${nm[idx]}? (as a fraction)`, { n: counts[idx], d: parts }, 'value', { visual: spinner([].concat(...counts.map((c, i) => Array(c).fill(i))), nm), hints: ['Probability = favourable outcomes ÷ all possible outcomes.', 'Count the sections that are the colour you want, then all the sections.'], steps: [`Favourable: ${counts[idx]}. All sections: ${parts}.`, `P(${nm[idx]}) = ${counts[idx]}/${parts}.`], formHint: 'Write it as a fraction like 3/8.', meta: { n: counts[idx], d: parts } }); }
  if (t === 1) { const k = R.int(1, 5), kind = R.pick(['greater than', 'less than', 'an even number', 'an odd number']), faces = [1, 2, 3, 4, 5, 6]; const fav = kind === 'greater than' ? faces.filter(x => x > k).length : kind === 'less than' ? faces.filter(x => x < k + 1 && x < k).length : kind === 'an even number' ? 3 : 3; const label = kind === 'greater than' || kind === 'less than' ? `${kind} ${k}` : kind; const favN = kind === 'less than' ? faces.filter(x => x < k).length : fav; if (favN === 0) return SK['pr-theory'].gen(L, R); return frac(`You roll a fair 6-sided die. What is the probability of rolling ${label}? (as a fraction)`, { n: favN, d: 6 }, 'value', { hints: ['A die has 6 equally likely outcomes: 1, 2, 3, 4, 5, 6.', 'List the favourable outcomes, then count them.'], steps: [`Favourable: ${faces.filter(x => kind === 'greater than' ? x > k : kind === 'less than' ? x < k : kind === 'an even number' ? x % 2 === 0 : x % 2 === 1).join(', ')}.`, `P = ${favN}/6.`], formHint: 'Write it as a fraction like 3/6.', meta: { favN } }); }
  const red = R.int(1, 6), blue = R.int(1, 6), green = R.int(0, 4), total = red + blue + green; return frac(`A bag has ${red} red, ${blue} blue${green ? ' and ' + green + ' green' : ''} marbles. What is the probability of picking blue? (as a fraction)`, { n: blue, d: total }, 'value', { visual: marbles([['red', red], ['blue', blue], ['green', green]].filter(x => x[1] > 0)), hints: ['First find the total number of marbles.', 'Then write blue marbles over the total.'], steps: [`Total: ${total} marbles.`, `P(blue) = ${blue}/${total}.`], formHint: 'Write it as a fraction like 3/8.', meta: { blue, total } });
});
def('pr-exp', 'Experimental probability', (L, R) => {
  const trials = R.pick([10, 20, 25, 40, 50]), hit = R.int(1, trials - 1), what = R.pick(['heads', 'blue', 'a six', 'red']);
  const t = R.chance(.7); if (t) return frac(`Sam ran an experiment ${trials} times and got ${what} ${hit} times. What is the experimental probability of ${what}? (as a fraction)`, { n: hit, d: trials }, 'value', { hints: ['Experimental probability = times it happened ÷ total trials.', 'Use what really happened, not what should happen.'], steps: [`It happened ${hit} times in ${trials} trials.`, `${hit}/${trials}.`], formHint: 'Write it as a fraction like 7/20.', meta: { hit, trials } });
  const p = R.pick([[1, 2, 'heads', 'a coin'], [1, 4, 'red', 'a spinner with 4 equal sections (1 red)'], [1, 6, 'a six', 'a die']]), exp = R.int(Math.floor(p[1] / 2), p[1]) ;
  return choice(`The theoretical probability of ${p[2]} on ${p[3]} is ${p[0]}/${p[1]}. In an experiment of ${trials} tries, you got ${p[2]} ${hit} times. Which statement is true?`, ['Experimental and theoretical probability can be different.', 'Experimental probability must always equal theoretical.', 'The experiment must be wrong.'], 0, { R, hints: ['Experiments have chance in them. The results are close to, but not always exactly, what we predict.'], steps: ['Theoretical probability is what should happen.', 'Experimental probability is what did happen. They can differ, and get closer with more trials.'], meta: {} });
});
def('dat-bar', 'Read a bar graph', (L, R) => {
  const names = R.shuf(['Soccer', 'Hockey', 'Swim', 'Dance', 'Chess', 'Art']).slice(0, 4), step = L === 1 ? 2 : L === 2 ? 5 : 10, top = step * 6, vals = names.map(() => step * R.int(1, 5) + (L === 3 ? 0 : 0));
  const items = names.map((n, i) => [n, vals[i]]), t = R.int(0, L === 1 ? 0 : 2), i = R.int(0, 3), j = (i + R.int(1, 3)) % 4;
  if (t === 0) return num(`How many students chose ${names[i]}?`, vals[i], { visual: bars(items, top, step), hints: ['Find the top of the bar. Look across to the scale.', `The scale counts by ${step}s.`], steps: [`The ${names[i]} bar reaches ${vals[i]}.`], meta: { items } });
  if (t === 1) { if (vals[i] === vals[j]) vals[j] += step; items[j][1] = vals[j]; const hi = Math.max(vals[i], vals[j]), lo = Math.min(vals[i], vals[j]); return num(`How many more students chose the more popular of ${names[i]} and ${names[j]}?`, hi - lo, { visual: bars(items, Math.max(top, hi + step), step), hints: ['Read both bars. Subtract the smaller from the larger.'], steps: [`${names[i]}: ${vals[i]}. ${names[j]}: ${vals[j]}.`, `${hi} − ${lo} = ${hi - lo}.`], meta: { items } }); }
  return num('How many students answered in all?', vals.reduce((a, b) => a + b, 0), { visual: bars(items, top, step), hints: ['Read every bar, then add them up.'], steps: [`${vals.join(' + ')} = ${vals.reduce((a, b) => a + b, 0)}.`], meta: { items } });
});
def('dat-mode', 'Mode and frequency', (L, R) => {
  const t = R.int(0, 2), size = L === 1 ? 9 : 13, mode = R.int(2, 9); let vals = []; const modeCount = R.int(3, 4); for (let i = 0; i < modeCount; i++) vals.push(mode);
  while (vals.length < size) { const v = R.int(1, 9); if (v !== mode && vals.filter(x => x === v).length < modeCount - 1) vals.push(v); }
  vals = R.shuf(vals); const count = v => vals.filter(x => x === v).length;
  if (t === 0) return num(`Find the mode:  ${vals.join(', ')}`, mode, { hints: ['The mode is the number that appears most often.', 'Tally how many times each number appears.'], steps: [`${mode} appears ${count(mode)} times, more than any other number.`, `The mode is ${mode}.`], meta: { vals } });
  if (t === 1) { const v = R.pick([...new Set(vals)]); return num(`How many times does the number ${v} appear?  ${vals.join(', ')}`, count(v), { hints: ['Go through the list and tick each one you find.'], steps: [`${v} appears ${count(v)} time${count(v) === 1 ? '' : 's'}.`], meta: { vals, v } }); }
  return num('This dot plot shows quiz scores. What is the mode (the score with the most dots)?', mode, { visual: dotPlot(vals, 1, 9), hints: ['The tallest stack of dots is the mode.', 'Read the number under the tallest stack.'], steps: [`The tallest stack is at ${mode}.`, `The mode is ${mode}.`], meta: { vals } });
});

/* ---------- generating a question ---------- */
function generate(skill, level = 1, seed = 1) {
  const s = SK[skill]; if (!s) throw Error('Unknown skill ' + skill);
  const R = Rn(seed >>> 0), q = s.gen(Math.max(1, Math.min(3, level)), R);
  q.skill = skill; q.level = level; q.seed = seed; q.label = s.label; q.alt = q.alt || ''; return q;
}

/* ---------- checking an answer ---------- */
function check(q, raw) {
  const wrongText = k => { const w = (q.wrong || []).find(x => String(x[0]) === String(k)); return w ? w[1] : null; };
  if (q.kind === 'choice') return String(raw) === q.answer ? { ok: true } : { ok: false, text: wrongText(raw) || q.hints[0] || 'Not quite. Look at the choices again.' };
  if (q.kind === 'num') {
    const c = canon(raw); if (c === null) return { ok: false, invalid: true, text: 'Type just a number, like 345 or 2.5.' };
    if (c === q.answer) return { ok: true };
    return { ok: false, text: wrongText(c) || (q.answer.includes('.') !== c.includes('.') && !wrongText(c) && q.answer.includes('.') ? 'Check the decimal point: your answer should have digits after the point.' : q.hints[0]) };
  }
  if (q.kind === 'frac') {
    const p = parseFrac(raw); if (!p || p.d === 0) return { ok: false, invalid: true, text: 'Write a fraction like 3/4' + (q.form === 'mixed' ? ' or a mixed number like 2 1/3.' : '.') };
    const e = q.ans, v = sameVal(p, e);
    if (q.form === 'value') return v ? { ok: true } : { ok: false, text: wrongText(keyFrac(p)) || q.hints[0] };
    if (q.form === 'mixed') { const exact = !!e.w === !!p.w && (p.w || 0) === (e.w || 0) && p.n === e.n && p.d === e.d; if (exact) return { ok: true }; return { ok: false, text: v ? q.formHint : (wrongText(fracText(p)) || q.hints[0]) }; }
    const exact = !p.w && p.n === e.n && p.d === e.d; if (exact) return { ok: true };
    return { ok: false, text: v ? (q.formHint || 'That is worth the same. Write it the way the question asks.') : (wrongText(keyFrac(p)) || q.hints[0]) };
  }
  if (q.kind === 'qr') {
    const a = String(raw && raw.q), b = String(raw && raw.r), cq = canon(a), cr = canon(b === '' ? '0' : b);
    if (cq === null || cr === null) return { ok: false, invalid: true, text: 'Type a whole number in each box. Use 0 if there is no remainder.' };
    if (cq === q.answerQ && cr === q.answerR) return { ok: true };
    if (cq === q.answerQ) return { ok: false, text: 'The quotient is right. Check the remainder: subtract (quotient × divisor) from the number you started with.' };
    return { ok: false, text: q.hints[0] };
  }
  if (q.kind === 'ratio') { const r = parseRatio(raw); if (!r) return { ok: false, invalid: true, text: 'Write a ratio with a colon, like 3:5.' }; return r === q.answer ? { ok: true } : { ok: false, text: wrongText(r) || q.hints[0] }; }
  if (q.kind === 'pair') { const r = parsePair(raw); if (!r) return { ok: false, invalid: true, text: 'Write the pair like 3, 5 (across first, then up).' }; return r === q.answer ? { ok: true } : { ok: false, text: r === q.wrongSwap ? 'You have the numbers the right way round? Across (x) comes first, then up (y).' : q.hints[0] }; }
  return { ok: false };
}

/* ---------- mastery: records per skill ---------- */
const blank = () => ({ seen: 0, independent: 0, supported: 0, revealed: 0, level: 1, streak: 0, miss: 0, recent: [] });
function record(rec, outcome) {                 // outcome: independent | supported | revealed. Returns {levelUp, levelDown}
  rec.seen++; rec[outcome]++; rec.recent = rec.recent.concat(outcome).slice(-5); let up = false, down = false;
  if (outcome === 'independent') { rec.streak++; rec.miss = 0; if (rec.streak >= 3 && rec.level < 3) { rec.level++; rec.streak = 0; up = true; } }
  else { rec.streak = 0; rec.miss++; if (rec.miss >= 2 && rec.level > 1) { rec.level--; rec.miss = 0; down = true; } }
  return { levelUp: up, levelDown: down };
}
function mastery(rec) {                         // 0 new, 1 started, 2 growing, 3 mastered
  if (!rec || !rec.seen) return 0; const r = rec.recent || [], ind = r.filter(x => x === 'independent').length;
  if (rec.seen >= 5 && r.length >= 5 && ind >= 4 && rec.level >= 3) return 3; if (ind >= 3 || rec.level >= 2) return 2; return 1;
}
function rate(rec) { return rec && rec.seen ? (rec.recent || []).filter(x => x === 'independent').length / Math.max(1, (rec.recent || []).length) : -1; }
function nextSkill(skills, records, index, last) {   // cycle through the skills, but every third question aims at the weakest one
  if (skills.length === 1) return skills[0];
  const unseen = skills.filter(s => !records[s] || !records[s].seen);
  if (unseen.length && index < skills.length * 2 && index % 2 === 0) return unseen.find(s => s !== last) || unseen[0];
  if (index % 3 === 2) { const w = skills.filter(s => records[s] && records[s].seen >= 1).sort((a, b) => rate(records[a]) - rate(records[b]))[0]; if (w && w !== last && rate(records[w]) < 1) return w; }
  return skills[index % skills.length] === last ? skills[(index + 1) % skills.length] : skills[index % skills.length];
}
function weakest(skills, records) { const s = skills.filter(x => records[x] && records[x].seen >= 2).sort((a, b) => rate(records[a]) - rate(records[b]))[0]; return s && rate(records[s]) < .8 ? s : null; }

const api = { SK, generate, check, canon, parseFrac, record, mastery, nextSkill, weakest, blank, rate, f, D, words, gcd, lcm, rng };
root.AdaptiveEngine = api; if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window === 'undefined' ? globalThis : window);

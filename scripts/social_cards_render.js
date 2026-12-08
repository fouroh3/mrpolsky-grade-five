// Renders share cards from a JSON list made by scripts/social_cards.py (see that file). Needs the `playwright` package.
const { chromium } = require('playwright');
const fs = require('fs');
const [,, listFile, outDir] = process.argv;
const cards = JSON.parse(fs.readFileSync(listFile, 'utf8'));
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const uri = f => 'data:image/svg+xml;base64,' + fs.readFileSync(f).toString('base64');

const logo = 'data:image/svg+xml;base64,' + fs.readFileSync(__dirname + '/../site/assets/favicon.svg').toString('base64');

function html(c, v) {
  const W = v ? 800 : 1200, H = v ? 1200 : 630;
  const arts = c.arts.map(uri);
  const art = arts.length === 1
    ? `<div class="art" style="background-image:url(${arts[0]})"></div>`
    : `<div class="art fan">${arts.map(a => `<div style="background-image:url(${a})"></div>`).join('')}</div>`;
  const fs0 = c.title.length > 60 ? (v ? 56 : 44) : c.title.length > 35 ? (v ? 66 : 52) : (v ? 80 : 64);
  const pad = v ? 60 : 64;
  return `<!doctype html><meta charset=utf-8><style>
  *{box-sizing:border-box;margin:0}
  body{width:${W}px;height:${H}px;font-family:"DejaVu Sans","Liberation Sans",Arial,sans-serif;background:${c.dark};color:#fff;overflow:hidden;position:relative}
  .art{position:absolute;inset:0;background-size:cover;background-position:${v ? 'center top' : 'right center'}${v ? ';background-size:auto 70%;background-repeat:no-repeat' : ''}}
  .art.fan{display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:0;background:none}.art.fan div{background-size:cover;background-position:center}
  .shade{position:absolute;inset:0;background:${v ? `linear-gradient(180deg,${c.dark}66 0%,${c.dark}00 18%,${c.dark}00 34%,${c.dark}cc 56%,${c.dark}f5 100%)` : `linear-gradient(90deg,${c.dark}f2 0%,${c.dark}e6 36%,${c.dark}59 62%,${c.dark}00 100%)`}}
  .rim{position:absolute;inset:0;border-top:6px solid ${c.accent}}
  .brand{position:absolute;left:${pad}px;top:${v ? 56 : 46}px;display:flex;align-items:center;gap:14px;font-weight:800;letter-spacing:.1em;font-size:${v ? 24 : 20}px}
  .brand img{width:${v ? 56 : 46}px;height:${v ? 56 : 46}px;border-radius:12px}
  .text{position:absolute;left:${pad}px;${v ? `bottom:150px;width:${W - 2 * pad}px` : `top:150px;width:640px`}}
  .k{font-size:${v ? 24 : 20}px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:${c.accent2};margin-bottom:${v ? 22 : 18}px}
  h1{font-size:${fs0}px;line-height:1.1;font-weight:800;letter-spacing:-.01em}
  p{margin-top:${v ? 28 : 22}px;font-size:${v ? 29 : 23}px;line-height:1.4;color:#ffffffeb;display:-webkit-box;-webkit-line-clamp:${v ? 4 : 2};-webkit-box-orient:vertical;overflow:hidden;font-weight:600;max-width:${v ? 680 : 600}px}
  .btn{position:absolute;left:${pad}px;bottom:${v ? 62 : 46}px;background:${c.accent2};color:${c.dark};font-weight:800;letter-spacing:.07em;font-size:${v ? 21 : 18}px;padding:${v ? 15 : 12}px ${v ? 30 : 26}px;border-radius:999px;text-transform:uppercase}
  .url{position:absolute;right:${pad}px;${v ? 'top:68px' : 'bottom:54px'};font-size:${v ? 24 : 20}px;font-weight:700;color:#fffffff0}
  </style>${art}<div class=shade></div><div class=rim></div>
  <div class=brand><img src="${logo}">MR. POLSKY</div>
  <div class=text><div class=k>${esc(c.kicker)}</div><h1>${esc(c.title)}</h1>${c.desc ? `<p>${esc(c.desc)}</p>` : ''}</div>
  <div class=btn>Explore the ideas \u2192</div><div class=url>gradefive.mrpolsky.com</div>`;
}

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  let n = 0;
  for (const c of cards) {
    for (const v of c.vertical ? [false, true] : [false]) {
      await page.setViewportSize(v ? { width: 800, height: 1200 } : { width: 1200, height: 630 });
      await page.setContent(html(c, v));
      await page.screenshot({ path: `${outDir}/${c.slug}${v ? '-pin' : ''}.jpg`, type: 'jpeg', quality: 70 });
      n++;
    }
  }
  await browser.close();
  console.log(`${n} cards`);
})();

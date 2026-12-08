// Renders share cards from a JSON list made by scripts/social_cards.py (see that file). Needs the `playwright` package.
const { chromium } = require('playwright');
const fs = require('fs');
const [,, listFile, outDir] = process.argv;
const cards = JSON.parse(fs.readFileSync(listFile, 'utf8'));
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const uri = f => 'data:image/svg+xml;base64,' + fs.readFileSync(f).toString('base64');

function html(c, v) {
  const W = v ? 800 : 1200, H = v ? 1200 : 630;
  const arts = c.arts.map(uri);
  const art = arts.length === 1
    ? `<div class="art" style="background-image:url(${arts[0]})"></div>`
    : `<div class="art fan">${arts.map(a => `<div style="background-image:url(${a})"></div>`).join('')}</div>`;
  const fs0 = c.title.length > 60 ? (v ? 54 : 42) : c.title.length > 35 ? (v ? 64 : 50) : (v ? 76 : 60);
  return `<!doctype html><meta charset=utf-8><style>
  *{box-sizing:border-box;margin:0}
  body{width:${W}px;height:${H}px;font-family:"DejaVu Sans","Liberation Sans",Arial,sans-serif;background:${c.dark};color:#fff;overflow:hidden;position:relative}
  .art{position:absolute;background-size:cover;background-position:right center;${v ? `left:0;top:0;width:${W}px;height:560px` : `right:0;top:0;width:640px;height:${H - 84}px`}}
  .art.fan{display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:4px;background:none}.art.fan div{background-size:cover;background-position:center}
  .shade{position:absolute;${v ? `left:0;top:0;width:${W}px;height:560px;background:linear-gradient(180deg,#0000 55%,${c.dark} 100%)` : `left:0;top:0;width:${W}px;height:${H - 84}px;background:linear-gradient(90deg,${c.dark} 0%,${c.dark} 50%,#0000 68%)`}}
  .stripe{position:absolute;left:0;top:0;bottom:84px;width:14px;background:${c.accent}}
  .text{position:absolute;left:${v ? 56 : 62}px;${v ? `top:540px;width:${W - 112}px` : `top:0;bottom:84px;width:570px`};display:flex;flex-direction:column;justify-content:${v ? 'flex-start' : 'center'}}
  .k{font-size:${v ? 26 : 24}px;font-weight:800;letter-spacing:.09em;text-transform:uppercase;color:${c.accent2};margin-bottom:${v ? 18 : 16}px}
  h1{font-size:${fs0}px;line-height:1.1;font-weight:800;letter-spacing:-.01em}
  p{margin-top:${v ? 26 : 20}px;font-size:${v ? 30 : 26}px;line-height:1.35;color:#ffffffd9;display:-webkit-box;-webkit-line-clamp:${v ? 4 : 2};-webkit-box-orient:vertical;overflow:hidden}
  .f{position:absolute;left:0;right:0;bottom:0;height:84px;background:${c.band};display:flex;align-items:center;justify-content:space-between;padding:0 ${v ? 56 : 62}px}
  .f b{font-size:28px}.f span{font-size:24px;color:#ffffffcc}
  </style>${art}<div class=shade></div><div class=stripe></div>
  <div class=text><div class=k>${esc(c.kicker)}</div><h1>${esc(c.title)}</h1>${c.desc && v ? `<p>${esc(c.desc)}</p>` : ''}</div>
  <div class=f><b>Free Grade 5 lessons</b><span>gradefive.mrpolsky.com</span></div>`;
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

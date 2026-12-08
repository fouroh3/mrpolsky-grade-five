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
  // Picture area: right 58% on the wide card, top 56% on the pin. The picture is never dimmed or covered by text.
  const area = v ? `left:0;top:0;width:${W}px;height:540px` : arts.length > 1 ? `right:0;top:0;width:640px;height:${H}px` : `left:0;top:0;width:${W}px;height:${H}px`;
  const art = arts.length === 1
    ? `<div class="art" style="${area};background-image:url(${arts[0]});${c.fit ? `background-size:${c.fit[0]};background-position:${c.fit[1]};background-repeat:no-repeat;background-color:#0d1a2f` : ''}"></div>`
    : `<div class="art fan" style="${area}">${arts.map(a => `<div style="background-image:url(${a})"></div>`).join('')}</div>`;
  const n = c.title.length;
  const fs0 = c.chips ? (v ? 120 : 104) : v ? (n > 60 ? 52 : n > 38 ? 60 : 70) : (n > 60 ? 40 : n > 38 ? 46 : n > 24 ? 54 : 62);
  const pad = v ? 60 : 64;
  return `<!doctype html><meta charset=utf-8><style>
  *{box-sizing:border-box;margin:0}
  body{width:${W}px;height:${H}px;font-family:"DejaVu Sans","Liberation Sans",Arial,sans-serif;background:${c.dark};color:#fff;overflow:hidden;position:relative}
  .art{position:absolute;background-size:cover;background-position:${v ? 'right center' : 'right center'}}
  .art.fan{display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:6px;background:${c.dark}}.art.fan div{background-size:cover;background-position:right center}
  .edge{position:absolute;${v ? `left:0;top:540px;width:${W}px;height:6px;background:${c.accent}` : `inset:0;background:linear-gradient(90deg,${c.dark}f2 0%,${c.dark}e0 34%,${c.dark}c2 50%,${c.dark}59 68%,${c.dark}00 88%)`}}
  .rim{position:absolute;left:0;top:0;${v ? `width:${W}px;height:8px` : `width:12px;height:${H}px`};background:${c.accent}}
  .brand{position:absolute;left:${pad}px;top:${v ? 52 : 46}px;display:flex;align-items:center;gap:14px;font-weight:800;letter-spacing:.1em;font-size:${v ? 24 : 20}px;${v ? 'text-shadow:0 2px 8px #000a' : ''}}
  .brand img{width:${v ? 56 : 46}px;height:${v ? 56 : 46}px;border-radius:12px;box-shadow:0 2px 10px #0008}
  .text{position:absolute;left:${pad}px;${v ? `top:572px;width:${W - 2 * pad}px` : `top:128px;width:${470}px`}}
  .text,.btn,.url,.brand{text-shadow:0 2px 14px ${c.dark}cc,0 1px 3px #0009}
  .btn{text-shadow:none}
  .k{font-size:${v ? 24 : 19}px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:${c.accent2}}
  .u{font-size:${v ? 24 : 18}px;font-weight:700;color:#ffffffbb;margin-top:6px}
  h1{margin-top:${c.kicker ? (v ? 22 : 18) : 0}px;font-size:${fs0}px;line-height:1.1;font-weight:800;letter-spacing:-.01em}
  p{display:-webkit-box;-webkit-box-orient:vertical;overflow:hidden;-webkit-line-clamp:${v ? 3 : 2};margin-top:${v ? 22 : 18}px;font-size:${v ? 28 : 22}px;line-height:1.4;color:#ffffffe6;font-weight:500}
  .chips{display:flex;flex-wrap:wrap;gap:${v ? 10 : 7}px;margin-top:${v ? 26 : 20}px}.chips span{color:#0b1f3a;font-weight:800;font-size:${v ? 21 : 15}px;padding:${v ? 9 : 7}px ${v ? 18 : 12}px;white-space:nowrap;border-radius:999px;text-shadow:none}
  .btn{position:absolute;left:${pad}px;bottom:${v ? 66 : 62}px;background:${c.accent2};color:${c.dark};font-weight:800;letter-spacing:.07em;font-size:${v ? 21 : 17}px;padding:${v ? 15 : 12}px ${v ? 30 : 26}px;border-radius:999px;text-transform:uppercase}
  .url{position:absolute;${v ? `left:${pad}px;bottom:24px;font-size:20px` : `left:${pad}px;bottom:30px;font-size:16px`};letter-spacing:.04em;font-weight:700;color:#ffffffd9}
  </style>${art}<div class=edge></div><div class=rim></div>
  <div class=brand><img src="${logo}">MR. POLSKY</div>
  <div class=text>${c.kicker ? `<div class=k>${esc(c.kicker)}</div>` : ''}${c.unit ? `<div class=u>${esc(c.unit)}</div>` : ''}<h1>${esc(c.title)}</h1>${c.chips ? `<div class=chips>${c.chips.map(([n, col]) => `<span style="background:${col}">${esc(n)}</span>`).join('')}</div>` : ''}${(v ? c.desc : c.desc_wide) ? `<p>${esc(v ? c.desc : c.desc_wide)}</p>` : ''}</div>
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

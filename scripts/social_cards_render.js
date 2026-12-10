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
  body{width:${W}px;height:${H}px;font-family:"Inter","DejaVu Sans","Liberation Sans",Arial,sans-serif;background:${c.dark};color:#fff;overflow:hidden;position:relative}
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


// The tall 2:3 Pinterest pin: a picture on top that fades into a dark panel, a subject pill, a big title, a short summary and a
// row of what is inside. Rendered at 1.25x so the file is 1000x1500 (Pinterest's recommended pin size).
function pinHtml(c) {
  const W = 800, H = 1200, pad = 60;
  const arts = c.arts.map(uri);
  const photoUri = c.photo ? `data:image/${/\.png$/i.test(c.photo.file) ? 'png' : 'jpeg'};base64,` + fs.readFileSync(c.photo.file).toString('base64') : null;
  const artStyle = photoUri ? `background-image:url(${photoUri});background-position:${c.photo.pos}`
    : arts.length === 1
    ? `background-image:url(${arts[0]});${c.fit ? `background-size:${c.fit[0]};background-position:${c.fit[1]};background-repeat:no-repeat;background-color:#0d1a2f` : ''}`
    : '';
  const art = photoUri || arts.length === 1
    ? `<div class="art" style="${artStyle}"></div>`
    : `<div class="art fan">${arts.map(a => `<div style="background-image:url(${a})"></div>`).join('')}</div>`;
  const PAL = ['#9cc1ff', '#7ee8d8', '#ffc08a', '#ffd27a', '#c8b6ff'];
  const tiles = c.terms ? c.terms.map((t, i) => {
    const fsz = t.length <= 8 ? 62 : t.length <= 12 ? 54 : t.length <= 16 ? 46 : 40;
    return `<span style="background:${PAL[(i + c.title.length) % PAL.length]};font-size:${fsz}px;transform:rotate(${[-3, 2.5, -2, 3][i]}deg)">${esc(t)}</span>`;
  }).join('') : '';
  const termArt = c.terms ? `<div class="backdrop" style="${artStyle}"></div><div class="veil"></div><div class="terms"><div class="tk">Key words in this lesson</div><div class="tt">${tiles}</div></div>` : '';
  const n = c.title.length;
  const size = c.chips ? 130 : n > 64 ? 56 : n > 44 ? 66 : n > 26 ? 76 : 88;
  const kindWord = { Lesson: 'Free lesson', Unit: 'Free unit', Subject: 'Free lessons' }[c.kind] || 'Free';
  const inside = c.kind === 'Lesson' ? ['Video', 'Practice', 'Activities'] : ['Lessons', 'Videos', 'Practice'];
  const artHtml = c.terms ? termArt : art;
  return `<!doctype html><meta charset=utf-8><style>
  *{box-sizing:border-box;margin:0}
  body{width:${W}px;height:${H}px;font-family:"Inter","Liberation Sans",Arial,sans-serif;background:${c.dark};color:#fff;overflow:hidden;position:relative;-webkit-font-smoothing:antialiased}
  .art{position:absolute;left:0;top:0;width:${W}px;height:560px;background-size:cover;background-position:right center}
  .art.fan{display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:6px;background:${c.dark}}.art.fan div{background-size:cover;background-position:right center}
  .fade{position:absolute;left:0;top:390px;width:${W}px;height:172px;background:linear-gradient(180deg,${c.dark}00 0%,${c.dark}8c 55%,${c.dark} 100%)}
  .top{position:absolute;left:0;top:0;width:${W}px;height:150px;background:linear-gradient(180deg,#050b17b3,#050b1700)}
  .rim{position:absolute;left:0;top:0;width:${W}px;height:8px;background:${c.accent}}
  .brand{position:absolute;left:${pad - 14}px;top:38px;display:flex;align-items:center;gap:14px;padding:9px 26px 9px 10px;border-radius:999px;background:#07101fcc;border:1.5px solid #ffffff26;font-weight:800;letter-spacing:.12em;font-size:21px}
  .brand img{width:46px;height:46px;border-radius:12px}
  .badge{position:absolute;right:${pad - 14}px;top:44px;background:${c.accent2};color:${c.dark};font-weight:800;letter-spacing:.1em;font-size:19px;padding:13px 24px;border-radius:999px;text-transform:uppercase;box-shadow:0 4px 18px #0006}
  .text{position:absolute;left:${pad}px;top:556px;width:${W - 2 * pad}px}
  .k{display:flex;align-items:center;gap:14px;font-size:21px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:${c.accent2}}
  .k:before{content:"";width:34px;height:4px;border-radius:2px;background:${c.accent2}}
  .u{font-size:27px;font-weight:700;color:#fffffff0;margin-top:12px}
  h1{margin-top:${c.kicker ? 20 : 0}px;font-family:"Inter Display","Inter",sans-serif;font-size:${size}px;line-height:1.06;font-weight:800;letter-spacing:-.02em}
  .chips{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}.chips span{color:#0b1f3a;font-weight:800;font-size:25px;padding:11px 22px;border-radius:999px;white-space:nowrap}
  p{display:-webkit-box;-webkit-box-orient:vertical;overflow:hidden;-webkit-line-clamp:4;margin-top:22px;font-size:28px;line-height:1.42;color:#ffffffdb;font-weight:500}
  .foot{position:absolute;left:${pad}px;right:${pad}px;bottom:30px;border-top:2px solid #ffffff22;padding-top:22px;display:flex;justify-content:space-between;align-items:center}
  .inside{display:flex;gap:10px;font-size:20px;font-weight:700;color:#fffffff0}.inside span{padding:8px 18px;border-radius:999px;background:#ffffff1c;border:1.5px solid #ffffff2e;white-space:nowrap}
  .credit{position:absolute;right:26px;top:520px;font-size:15px;font-weight:600;color:#ffffffe0;text-shadow:0 1px 6px #000c,0 0 2px #000a;letter-spacing:.01em}
  .url{font-size:21px;font-weight:800;letter-spacing:.03em;color:${c.accent2}}
    .backdrop{position:absolute;left:0;top:0;width:${W}px;height:560px;background-size:cover;background-position:right center;opacity:.55;filter:saturate(.9)}
  .veil{position:absolute;left:0;top:0;width:${W}px;height:560px;background:radial-gradient(ellipse at 50% 55%,${c.dark}b8 0%,${c.dark}d9 60%,${c.dark}f2 100%)}
  .terms{position:absolute;left:0;top:0;width:${W}px;height:560px;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:150px 50px 90px;overflow:hidden}
  .tk{font-size:19px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:${c.accent2};margin-bottom:26px}
  .tt{display:flex;flex-wrap:wrap;justify-content:center;gap:14px 14px}
  .tt span{color:#0b1f3a;font-family:"Inter Display",Inter,sans-serif;font-weight:800;letter-spacing:-.02em;padding:10px 26px 12px;border-radius:22px;box-shadow:0 10px 28px #0007;white-space:nowrap}
  </style>${artHtml}<div class=fade></div><div class=top></div><div class=rim></div>
  <div class=brand><img src="${logo}">MR. POLSKY</div>${c.photo ? `<div class=credit>${esc(c.photo.credit)}</div>` : ''}<div class=badge>${esc(kindWord)}</div>
  <div class=text>${c.kicker ? `<div class=k>${esc(c.kicker)}</div>` : ''}${c.unit ? `<div class=u>${esc(c.unit)}</div>` : ''}<h1>${esc(c.title)}</h1>${c.chips ? `<div class=chips>${c.chips.map(([m, col]) => `<span style="background:${col}">${esc(m)}</span>`).join('')}</div>` : ''}${c.desc ? `<p>${esc(c.desc)}</p>` : ''}</div>
  <div class=foot><div class=inside>${inside.map(t => `<span>${t}</span>`).join('')}</div><div class=url>gradefive.mrpolsky.com</div></div>`;
}

(async () => {
  const browser = await chromium.launch();
  const wide = await (await browser.newContext({ deviceScaleFactor: 1 })).newPage();
  const tall = await (await browser.newContext({ deviceScaleFactor: 1.25 })).newPage();
  const only = process.env.ONLY ? process.env.ONLY.split(',') : null;
  let n = 0;
  for (const c of cards) {
    if (only && !only.includes(c.slug)) continue;
    for (const v of c.vertical ? [false, true] : [false]) {
      const page = v ? tall : wide;
      await page.setViewportSize(v ? { width: 800, height: 1200 } : { width: 1200, height: 630 });
      await page.setContent(v ? pinHtml(c) : html(c, false));
      await page.screenshot({ path: `${outDir}/${c.slug}${v ? '-pin' : ''}.jpg`, type: 'jpeg', quality: v ? 84 : 70 });
      n++;
    }
  }
  await browser.close();
  console.log(`${n} cards`);
})();

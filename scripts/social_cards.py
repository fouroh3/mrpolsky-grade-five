#!/usr/bin/env python3
"""Make the share images (Facebook/X/Google Discover 1200x630, Pinterest 1000x1500) for every published page.

    python3 scripts/build.py --production --launch     # writes dist/search-index.json
    python3 scripts/social_cards.py                    # needs Pillow; writes site/assets/social/<slug>.png and <slug>-pin.png
    python3 scripts/build.py ...                       # pages now point at the cards

Cards are committed so the GitHub build needs no extra tools. Re-run after titles change; only missing/changed cards are redrawn.
"""
import json, re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'site/assets/social'
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
REG = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
COL = {'Math': ('#1d4ed8', '#0b1f5c'), 'Social Studies': ('#c2410c', '#5a1d06'), 'Science': ('#0f766e', '#053b37'),
       'Language Arts': ('#b45309', '#4a2503')}
DEFAULT = ('#2563c5', '#102640')

def slug(path):
    return re.sub(r'[^a-z0-9]+', '-', path.lower().replace('.html', '')).strip('-') or 'home'

def font(p, s):
    return ImageFont.truetype(p, s)

def wrap(d, text, f, width):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    return lines + [cur] if cur else lines

def gradient(size, a, b):
    w, h = size
    img = Image.new('RGB', size, a)
    top, bot = Image.new('RGB', (1, 2)), None
    px = img.load()
    ca, cb = [int(a[i:i + 2], 16) for i in (1, 3, 5)], [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    for y in range(h):
        t = y / (h - 1)
        c = tuple(round(ca[i] + (cb[i] - ca[i]) * t) for i in range(3))
        for x in range(w):
            px[x, y] = c
    return img

def draw(entry, vertical):
    size = (1000, 1500) if vertical else (1200, 630)
    a, b = COL.get(entry.get('subject'), DEFAULT)
    img = Image.new('RGB', size, a)
    d = ImageDraw.Draw(img, 'RGBA')
    W, H = size
    bh = 120 if vertical else 96
    pad = 70 if vertical else 64
    # soft decorative circles
    d.ellipse((W - 380, -140, W + 140, 380), fill=(255, 255, 255, 24))
    d.ellipse((-160, H - 300, 280, H + 140), fill=(255, 255, 255, 18))
    kicker = ' · '.join(x for x in (entry.get('subject'), entry.get('unit')) if x) or 'Grade 5'
    kf, ktext = font(BOLD, 34 if vertical else 28), kicker.upper()
    while d.textlength(ktext, font=kf) > W - 2 * pad and len(ktext) > 8:   # never run off the edge: trim with an ellipsis
        ktext = ktext[:-2].rstrip(' ,·-') + '…' if not ktext.endswith('…') else ktext[:-2].rstrip(' ,·-') + '…'
    d.text((pad, pad), ktext, font=kf, fill=(255, 255, 255, 215))
    title = re.sub(r'\s*\|\s*Mr\. Polsky$', '', entry['title'])
    fs = 96 if vertical else 78
    while True:
        f = font(BOLD, fs)
        lines = wrap(d, title, f, W - 2 * pad)
        if len(lines) <= (6 if vertical else 4) or fs <= 44:
            break
        fs -= 4
    y = pad + 110 if vertical else pad + 80
    if vertical:
        y = 330
    for ln in lines:
        d.text((pad, y), ln, font=f, fill='white'); y += int(fs * 1.2)
    desc = entry.get('description', '')
    if vertical and desc:
        df = font(REG, 38)
        y += 30
        for ln in wrap(d, desc, df, W - 2 * pad)[:5]:
            if y + 54 > H - bh - 30:
                break
            d.text((pad, y), ln, font=df, fill=(255, 255, 255, 225)); y += 54
    # footer band
    d.rectangle((0, H - bh, W, H), fill=tuple(int(b[i:i + 2], 16) for i in (1, 3, 5)))
    d.text((pad, H - bh + (28 if vertical else 18)), 'Free Grade 5 lessons', font=font(BOLD, 40 if vertical else 32), fill='white')
    d.text((pad, H - bh + (74 if vertical else 56)), 'gradefive.mrpolsky.com', font=font(REG, 30 if vertical else 26), fill=(255, 255, 255, 220))
    return img

def main():
    idx = json.loads((ROOT / 'dist/search-index.json').read_text())
    home = {'path': 'index.html', 'title': 'Grade 5 Math, Science, Social Studies and Language Arts', 'description': 'Free lessons, videos, games and practice for Grade 5 students.'}
    OUT.mkdir(parents=True, exist_ok=True)
    keep = set()
    for ent in [home] + idx:
        if ent['path'] in ('404.html',):
            continue
        s = slug(ent['path'])
        vertical_ok = ent.get('kind') in ('Lesson', 'Unit', 'Subject') or ent['path'] == 'index.html'
        for name, vert in ((f'{s}.png', False), (f'{s}-pin.png', True)):
            if vert and not vertical_ok:
                continue
            keep.add(name)
            draw(ent, vert).quantize(48, dither=Image.Dither.NONE).save(OUT / name, optimize=True)
    for f in OUT.glob('*.*'):
        if f.name not in keep:
            f.unlink()
    print(f'{len(keep)} cards in {OUT}')

if __name__ == '__main__':
    main()

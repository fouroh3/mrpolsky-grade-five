"""Hero art and lesson cards for the Body & Plant Systems unit. Drawn in code (no text, no digits).

Run: python3 tools/make_body_art.py
"""
import math, random, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from art import _frame

OUT = ROOT / 'site/assets/units/body-systems'
OUT.mkdir(parents=True, exist_ok=True)

DEFS = ('<defs>'
        '<radialGradient id="sun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff7c2"/><stop offset=".45" stop-color="#fbbf24"/><stop offset="1" stop-color="#f59e0b" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="hg" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#fb7185"/><stop offset="1" stop-color="#be123c"/></radialGradient>'
        '<linearGradient id="lf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#86efac"/><stop offset="1" stop-color="#15803d"/></linearGradient>'
        '</defs>')


def write(name, svg):
    (OUT / name).write_text(svg)


def dots(n, x0, x1, y0, y1, seed, c='#fff'):
    rnd = random.Random(seed)
    return ''.join(f'<circle cx="{rnd.uniform(x0, x1):.1f}" cy="{rnd.uniform(y0, y1):.1f}" r="{rnd.uniform(.6, 1.8):.2f}" fill="{c}" fill-opacity="{rnd.uniform(.2, .6):.2f}"/>' for _ in range(n))


def heart(x, y, s, fill='url(#hg)'):
    return f'<path d="M{x} {y + 26 * s:.1f}C{x - 46 * s:.1f} {y - 4 * s:.1f} {x - 30 * s:.1f} {y - 40 * s:.1f} {x} {y - 14 * s:.1f}C{x + 30 * s:.1f} {y - 40 * s:.1f} {x + 46 * s:.1f} {y - 4 * s:.1f} {x} {y + 26 * s:.1f}Z" fill="{fill}" stroke="#fecdd3" stroke-width="{2 * s:.1f}" stroke-linejoin="round"/>'


def leaf(x, y, s, rot=0, fill='url(#lf)'):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 40C-50 10 -40 -50 0 -60C40 -50 50 10 0 40Z" fill="{fill}" stroke="#bbf7d0" stroke-width="2"/>'
            '<path d="M0 40V-52M0 -10L-20 -26M0 6L22 -12M0 -26L16 -38" stroke="#bbf7d0" stroke-width="2.5" fill="none" stroke-linecap="round"/></g>')


def lungs(x, y, s):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-6 -50V-10M6 -50V-10M-6 -10Q-26 0 -34 16M6 -10Q26 0 34 16" stroke="#fda4af" stroke-width="6" fill="none" stroke-linecap="round"/>'
            '<path d="M-10 -20C-50 -26 -66 10 -62 44C-60 58 -42 60 -30 56C-14 50 -10 20 -10 -20Z" fill="#fb7185" fill-opacity=".9"/>'
            '<path d="M10 -20C50 -26 66 10 62 44C60 58 42 60 30 56C14 50 10 20 10 -20Z" fill="#fb7185" fill-opacity=".9"/></g>')


def bone(x, y, L, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-L / 2}" y="-9" width="{L}" height="18" rx="6" fill="#fef3c7" stroke="#fcd34d" stroke-width="2"/>'
            f'<circle cx="{-L / 2}" cy="-9" r="11" fill="#fef3c7" stroke="#fcd34d" stroke-width="2"/><circle cx="{-L / 2}" cy="9" r="11" fill="#fef3c7" stroke="#fcd34d" stroke-width="2"/>'
            f'<circle cx="{L / 2}" cy="-9" r="11" fill="#fef3c7" stroke="#fcd34d" stroke-width="2"/><circle cx="{L / 2}" cy="9" r="11" fill="#fef3c7" stroke="#fcd34d" stroke-width="2"/></g>')


def pulse(x0, x1, y, c='#fda4af', w=4):
    pts = [(x0, y)]
    n = int((x1 - x0) / 90)
    for i in range(n):
        b = x0 + 20 + i * 90
        pts += [(b, y), (b + 12, y - 8), (b + 22, y + 6), (b + 32, y - 46), (b + 44, y + 34), (b + 56, y), (b + 90, y)]
    return '<polyline points="' + ' '.join(f'{a:.0f},{b:.0f}' for a, b in pts) + f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" stroke-opacity=".8"/>'


def hero():
    p = [DEFS, dots(80, 700, 1600, 60, 470, 4)]
    p.append(pulse(700, 1600, 330, '#fda4af', 4))
    p.append(heart(1000, 240, 3.0))
    p.append(lungs(1230, 225, 1.5))
    p.append(leaf(1440, 190, 1.9, 20))
    p.append(leaf(1330, 360, 1.2, -50))
    p.append(bone(800, 140, 120, -25))
    p.append('<circle cx="1500" cy="420" r="60" fill="url(#sun)"/>')
    write('hero.svg', _frame(''.join(p), glow='#f43f5e'))


def card(name, inner, glow='#f43f5e', sky=('#1a0b1e', '#4a1d3f')):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice">'
           f'{DEFS}<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient>'
           f'<radialGradient id="g" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="{glow}" stop-opacity=".35"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient></defs>'
           f'<rect width="480" height="220" fill="url(#s)"/><rect width="480" height="220" fill="url(#g)"/>{dots(30, 0, 480, 0, 220, hash(name) % 99)}{inner}</svg>')
    write(name, svg)


def cards():
    # 1 body systems: friendly body outline with heart, lungs, skeleton line, nerves
    body = ('<circle cx="240" cy="44" r="24" fill="#fde68a"/><path d="M200 82Q240 70 280 82L290 150L268 150L262 200H250V160H230V200H218L212 150L190 150Z" fill="#fde68a" fill-opacity=".25" stroke="#fde68a" stroke-width="3" stroke-linejoin="round"/>')
    inner = body + lungs(240, 112, .55) + heart(246, 118, .55) + '<path d="M240 70V160" stroke="#fef3c7" stroke-width="3" stroke-dasharray="3 5"/>' + ''.join(f'<path d="M240 {90 + i * 14}l{-22 if i % 2 else 22} 8" stroke="#facc15" stroke-width="2.5" stroke-linecap="round"/>' for i in range(4))
    inner += bone(100, 110, 80, -30) + leaf(390, 110, .9, 15)
    card('lesson-1.svg', inner, '#f43f5e')
    # 2 heart + pulse + lungs
    inner = pulse(20, 460, 168, '#fda4af', 3) + heart(150, 100, 1.6) + lungs(330, 100, 1.0)
    inner += '<path d="M200 90Q240 60 280 90" stroke="#60a5fa" stroke-width="4" fill="none" stroke-dasharray="3 6"/><path d="M200 110Q240 140 280 110" stroke="#f87171" stroke-width="4" fill="none" stroke-dasharray="3 6"/>'
    card('lesson-2.svg', inner, '#ef4444')
    # 3 digestive: S-shaped tract
    tract = ('<path d="M120 40q60 -10 90 20q20 30 -20 50q-50 24 -10 52" stroke="#fb923c" stroke-width="20" fill="none" stroke-linecap="round"/>'
             '<path d="M200 150q40 10 80 -10q30 -20 70 0q10 36 -30 44q-40 6 -80 -10" stroke="#fdba74" stroke-width="16" fill="none" stroke-linecap="round"/>'
             '<path d="M360 60V150" stroke="#fb923c" stroke-width="22" fill="none" stroke-linecap="round"/>')
    food = '<circle cx="118" cy="44" r="14" fill="#fde047"/><circle cx="118" cy="44" r="6" fill="#a16207"/>'
    nut = ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#a7f3d0"/>' for x, y in ((250, 150), (290, 138), (320, 150), (270, 170)))
    card('lesson-3.svg', tract + food + nut, '#f97316', ('#1c0f08', '#4a2511'))
    # 4 arm: bones, biceps, triceps
    inner = bone(190, 110, 130, -8) + bone(330, 150, 130, 30)
    inner += '<path d="M150 90Q230 60 300 120Q240 90 150 100Z" fill="#e11d48"/><path d="M150 130Q230 150 300 130Q240 120 150 120Z" fill="#9f1239"/>'
    inner += '<circle cx="268" cy="130" r="14" fill="#fef3c7" stroke="#fcd34d" stroke-width="2"/><path d="M60 180q80 -30 120 -50" stroke="#facc15" stroke-width="3" stroke-dasharray="3 5" fill="none"/>'
    card('lesson-4.svg', inner, '#e11d48')
    # 5 plant: roots, stem, flower
    inner = '<rect x="0" y="130" width="480" height="90" fill="#451a03"/><path d="M0 130H480" stroke="#166534" stroke-width="6"/>'
    inner += ''.join(f'<path d="M240 130Q{240 + dx * .4:.0f} {170 + abs(dx) * .1:.0f} {240 + dx} {200 + abs(dx) * .15:.0f}" stroke="#fcd34d" stroke-width="4" fill="none" stroke-linecap="round" stroke-opacity=".85"/>' for dx in (-90, -50, -20, 20, 50, 90))
    inner += '<path d="M240 130V50" stroke="#22c55e" stroke-width="8" stroke-linecap="round"/>' + leaf(205, 90, .45, -60) + leaf(275, 80, .45, 60)
    inner += ''.join(f'<ellipse cx="{240 + math.cos(a) * 20:.0f}" cy="{44 + math.sin(a) * 20:.0f}" rx="12" ry="8" fill="#f9a8d4" transform="rotate({math.degrees(a):.0f} {240 + math.cos(a) * 20:.0f} {44 + math.sin(a) * 20:.0f})"/>' for a in [k * math.pi / 3 for k in range(6)]) + '<circle cx="240" cy="44" r="9" fill="#fde047"/>'
    inner += ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#38bdf8"/>' for x, y in ((236, 110), (244, 90), (238, 70)))
    card('lesson-5.svg', inner, '#22c55e', ('#0b2a55', '#3b82c4'))
    # 6 photosynthesis: sun, big leaf, bubbles
    inner = '<circle cx="80" cy="60" r="60" fill="url(#sun)"/><circle cx="80" cy="60" r="24" fill="#fde68a"/>'
    inner += ''.join(f'<path d="M{110 + i * 5} {70 + i * 22}L{200} {100 + i * 12}" stroke="#fde047" stroke-width="3" stroke-opacity=".7" stroke-linecap="round"/>' for i in range(4))
    inner += leaf(290, 110, 2.0, 30)
    inner += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e0f2fe" fill-opacity=".8"/>' for x, y, r in ((400, 60, 8), (420, 40, 5), (385, 30, 6), (410, 85, 4)))
    inner += ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#9ca3af"/>' for x, y in ((190, 180), (220, 190), (250, 184)))
    card('lesson-6.svg', inner, '#22c55e', ('#0b2a55', '#1d6b4a'))


hero()
cards()
print('wrote', sorted(p.name for p in OUT.iterdir()))

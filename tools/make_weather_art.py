"""Hero art and lesson cards for the Weather & Climate unit. Drawn in code (no text, no digits).

Run: python3 tools/make_weather_art.py
"""
import math, random, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from art import _frame

OUT = ROOT / 'site/assets/units/weather-climate'
OUT.mkdir(parents=True, exist_ok=True)

DEFS = ('<defs>'
        '<radialGradient id="sun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff7c2"/><stop offset=".45" stop-color="#fbbf24"/><stop offset="1" stop-color="#f59e0b" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="cl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cbd5e1"/></linearGradient>'
        '<linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#64748b"/><stop offset="1" stop-color="#334155"/></linearGradient>'
        '<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#38bdf8"/><stop offset="1" stop-color="#0369a1"/></linearGradient>'
        '</defs>')


def cloud(x, y, s=1.0, fill='url(#cl)', op=1):
    """Puffy cloud centred at x,y; width about 170*s."""
    b = [(-55, 8, 34), (-18, -8, 42), (24, -2, 38), (58, 10, 30), (0, 14, 44)]
    c = ''.join(f'<circle cx="{x + dx * s:.1f}" cy="{y + dy * s:.1f}" r="{r * s:.1f}"/>' for dx, dy, r in b)
    return f'<g fill="{fill}" fill-opacity="{op}">{c}<rect x="{x - 80 * s:.1f}" y="{y + 12 * s:.1f}" width="{160 * s:.1f}" height="{26 * s:.1f}" rx="{13 * s:.1f}"/></g>'


def sun(x, y, r):
    rays = ''.join(f'<path d="M{x + math.cos(a) * r * 1.3:.1f} {y + math.sin(a) * r * 1.3:.1f}L{x + math.cos(a) * r * 1.75:.1f} {y + math.sin(a) * r * 1.75:.1f}" stroke="#fbbf24" stroke-width="{max(3, r / 8):.1f}" stroke-linecap="round"/>' for a in [k * math.pi / 6 for k in range(12)])
    return f'<circle cx="{x}" cy="{y}" r="{r * 2.4:.0f}" fill="url(#sun)"/>{rays}<circle cx="{x}" cy="{y}" r="{r}" fill="#fde68a"/>'


def rain(x0, x1, y0, y1, n, seed, c='#7dd3fc'):
    rnd = random.Random(seed)
    return ''.join(f'<path d="M{(x := rnd.uniform(x0, x1)):.1f} {(y := rnd.uniform(y0, y1)):.1f}l-6 16" stroke="{c}" stroke-width="2.5" stroke-linecap="round" stroke-opacity=".85"/>' for _ in range(n))


def bolt(x, y, s=1.0):
    return f'<path d="M{x} {y}l{-16 * s:.0f} {34 * s:.0f}h{13 * s:.0f}l{-10 * s:.0f} {32 * s:.0f}l{34 * s:.0f} {-44 * s:.0f}h{-16 * s:.0f}l{14 * s:.0f} {-22 * s:.0f}z" fill="#fde047" stroke="#f59e0b" stroke-width="2" stroke-linejoin="round"/>'


def stars(n, x0, x1, y0, y1, seed):
    rnd = random.Random(seed)
    return ''.join(f'<circle cx="{rnd.uniform(x0, x1):.1f}" cy="{rnd.uniform(y0, y1):.1f}" r="{rnd.uniform(.5, 1.6):.2f}" fill="#fff" fill-opacity="{rnd.uniform(.3, .9):.2f}"/>' for _ in range(n))


def write(name, svg):
    (OUT / name).write_text(svg)


def hero():
    p = [DEFS, stars(60, 700, 1600, 90, 250, 3)]
    p.append(sun(1500, 170, 52))
    # big thunder cloud, rain, bolt
    p.append(cloud(1060, 205, 2.0, 'url(#dk)'))
    p.append(cloud(900, 250, 1.3, 'url(#dk)', .9))
    p.append(cloud(1230, 245, 1.25, 'url(#dk)', .9))
    p.append(rain(900, 1230, 300, 420, 42, 4))
    p.append(bolt(1070, 290, 1.5))
    # a bright cumulus drifting by with wind lines
    p.append(cloud(1400, 330, 1.0))
    for i, y in enumerate((395, 415, 435)):
        p.append(f'<path d="M{1250 + i * 30} {y}q40 -14 80 0t80 0" stroke="#bae6fd" stroke-opacity=".6" stroke-width="3" fill="none" stroke-linecap="round"/>')
    # rainbow
    for i, c in enumerate(['#ef4444', '#f59e0b', '#facc15', '#22c55e', '#38bdf8', '#6366f1']):
        r = 150 - i * 9
        p.append(f'<path d="M{1330 - r} 430A{r} {r} 0 0 1 {1330 + r} 430" stroke="{c}" stroke-opacity=".5" stroke-width="9" fill="none"/>')
    write('hero.svg', _frame(''.join(p), glow='#38bdf8'))


def card(name, inner, glow='#38bdf8', sky=('#0b2a55', '#3b82c4')):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice">'
           f'{DEFS}<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient>'
           f'<radialGradient id="g" cx=".6" cy=".45" r=".65"><stop offset="0" stop-color="{glow}" stop-opacity=".35"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient></defs>'
           f'<rect width="480" height="220" fill="url(#s)"/><rect width="480" height="220" fill="url(#g)"/>{inner}</svg>')
    write(name, svg)


def thermometer(x, y, h, level):
    return (f'<rect x="{x - 9}" y="{y}" width="18" height="{h}" rx="9" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>'
            f'<circle cx="{x}" cy="{y + h + 8}" r="16" fill="#ef4444" stroke="#94a3b8" stroke-width="2"/>'
            f'<rect x="{x - 4}" y="{y + h * (1 - level)}" width="8" height="{h * level + 8}" rx="4" fill="#ef4444"/>')


def anemometer(x, y, r):
    s = f'<path d="M{x} {y}V{y + r * 2.2}" stroke="#e2e8f0" stroke-width="5" stroke-linecap="round"/>'
    for k in range(3):
        a = math.radians(k * 120 + 20)
        ex, ey = x + math.cos(a) * r, y + math.sin(a) * r * .5
        s += f'<path d="M{x} {y}L{ex:.1f} {ey:.1f}" stroke="#e2e8f0" stroke-width="4"/><path d="M{ex - 9:.1f} {ey:.1f}a9 9 0 0 0 18 0z" fill="#f43f5e"/>'
    return s + f'<circle cx="{x}" cy="{y}" r="6" fill="#e2e8f0"/>'


def cards():
    # 1 weather station: thermometer, anemometer, rain gauge
    gauge = '<path d="M395 90h38l-4 98a6 6 0 0 1 -6 6h-18a6 6 0 0 1 -6 -6z" fill="#e0f2fe" fill-opacity=".9" stroke="#bae6fd" stroke-width="2"/><path d="M397 150h34l-2 38a6 6 0 0 1 -6 6h-18a6 6 0 0 1 -6 -6z" fill="#38bdf8"/>'
    card('lesson-1.svg', sun(70, 60, 24) + cloud(130, 78, .5) + thermometer(100, 70, 92, .7) + anemometer(250, 70, 38) + gauge
         + '<path d="M0 205Q120 188 240 202T480 198V220H0Z" fill="#166534"/>', '#f59e0b')
    # 2 water cycle
    inner = '<path d="M0 170Q80 160 150 172T300 170V220H0Z" fill="url(#sea)"/><path d="M300 170L360 90L400 120L440 60L480 150V220H300Z" fill="#475569"/><path d="M425 72l15 -12l12 20l-14 -3z" fill="#f8fafc"/>'
    inner += sun(60, 50, 22)
    inner += ''.join(f'<path d="M{x} 160c-8 -20 8 -30 0 -50" stroke="#e0f2fe" stroke-width="3" fill="none" stroke-linecap="round" stroke-opacity=".8"/>' for x in (80, 120, 160))
    inner += cloud(250, 62, .8) + rain(215, 285, 90, 140, 9, 8) + '<path d="M370 140q-60 20 -110 30" stroke="#7dd3fc" stroke-width="3" fill="none" stroke-dasharray="3 6"/>'
    card('lesson-2.svg', inner, '#38bdf8')
    # 3 clouds: layers
    inner = cloud(380, 36, .55, 'url(#cl)', .55) + ''.join(f'<path d="M{150 + i * 40} {30 + (i % 2) * 8}q20 -10 40 0" stroke="#fff" stroke-opacity=".8" stroke-width="3" fill="none" stroke-linecap="round"/>' for i in range(5))
    inner += cloud(120, 100, .55) + cloud(240, 108, .5) + cloud(340, 96, .4) + '<rect x="0" y="150" width="480" height="38" fill="#94a3b8" fill-opacity=".8"/><rect x="40" y="144" width="190" height="14" rx="7" fill="#94a3b8"/>'
    inner += '<path d="M0 200Q120 180 240 196T480 190V220H0Z" fill="#166534"/>'
    card('lesson-3.svg', inner, '#7dd3fc', ('#1d4ed8', '#93c5fd'))
    # 4 fronts: H and L, wind, cold front line
    inner = '<circle cx="120" cy="110" r="70" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="2"/><circle cx="120" cy="110" r="42" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="2"/>'
    inner += '<circle cx="370" cy="110" r="70" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="2"/><circle cx="370" cy="110" r="42" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="2"/>'
    inner += '<path d="M230 30Q250 110 230 190" stroke="#2563eb" stroke-width="4" fill="none"/>' + ''.join(f'<path d="M{236 - (0 if 1 < i < 3 else 2)} {52 + i * 36}l16 -6l-6 16z" fill="#2563eb"/>' for i in range(4))
    inner += '<path d="M110 90a30 30 0 0 1 40 12" stroke="#fde68a" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M146 96l8 10l-14 2z" fill="#fde68a"/>'
    inner += '<path d="M380 130a30 30 0 0 1 -44 -22" stroke="#fde68a" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M340 122l-8 -12l15 0z" fill="#fde68a"/>'
    inner += cloud(375, 60, .45, 'url(#dk)') + rain(345, 405, 90, 130, 6, 5)
    card('lesson-4.svg', inner, '#3b82f6', ('#0f2a5a', '#334155'))
    # 5 climate: city chart curves
    inner = '<path d="M30 180H450M30 30V180" stroke="#e2e8f0" stroke-width="2"/>'
    for c, ph in (('#f87171', 0), ('#38bdf8', 2), ('#a3e635', 1)):
        pts = ' '.join(f'{30 + i * 36:.0f},{100 - (50 - ph * 18) * math.sin((i - 3) / 12 * 2 * math.pi) * (1 - ph * .25) - ph * 6:.0f}' for i in range(12))
        inner += f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    rnd = random.Random(2)
    inner += ''.join(f'<circle cx="{30 + i * 36}" cy="{100 - 50 * math.sin((i - 3) / 12 * 2 * math.pi) + rnd.uniform(-14, 14):.0f}" r="3.5" fill="#fca5a5" fill-opacity=".8"/>' for i in range(12) for _ in range(2))
    inner += sun(420, 52, 18)
    card('lesson-5.svg', inner, '#22c55e', ('#0b1f3d', '#1e3a8a'))


hero()
cards()
print('wrote', sorted(p.name for p in OUT.iterdir()))

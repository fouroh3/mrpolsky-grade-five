"""Hero art and lesson cards for the Sun, Moon & Sky unit. Drawn in code (no text, no digits).

Run: python3 tools/make_sky_art.py
"""
import math, random, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from art import _frame

OUT = ROOT / 'site/assets/units/sun-moon-sky'
OUT.mkdir(parents=True, exist_ok=True)

DEFS = ('<defs>'
        '<radialGradient id="sun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff7c2"/><stop offset=".45" stop-color="#fbbf24"/><stop offset="1" stop-color="#f59e0b" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="ear" cx=".35" cy=".35" r=".8"><stop offset="0" stop-color="#7dd3fc"/><stop offset=".5" stop-color="#2563eb"/><stop offset="1" stop-color="#1e3a8a"/></radialGradient>'
        '<radialGradient id="moo" cx=".35" cy=".35" r=".8"><stop offset="0" stop-color="#f8fafc"/><stop offset="1" stop-color="#94a3b8"/></radialGradient>'
        '</defs>')


def stars(n, x0, x1, y0, y1, seed, rmax=1.8):
    rnd = random.Random(seed)
    return ''.join(f'<circle cx="{rnd.uniform(x0, x1):.1f}" cy="{rnd.uniform(y0, y1):.1f}" r="{rnd.uniform(.5, rmax):.2f}" fill="#fff" fill-opacity="{rnd.uniform(.3, .95):.2f}"/>' for _ in range(n))


def sun(x, y, r):
    return f'<circle cx="{x}" cy="{y}" r="{r * 2.2:.0f}" fill="url(#sun)"/><circle cx="{x}" cy="{y}" r="{r}" fill="#fde68a"/>'


def earth(x, y, r, lit=0, tilt=0):
    """Earth disc; `lit` is the direction (degrees, 0 = right, 90 = down) the Sun is in, so the night side is opposite."""
    lit = {'right': 0, 'left': 180}.get(lit, lit)
    g = f'<g transform="rotate({tilt} {x} {y})"><circle cx="{x}" cy="{y}" r="{r}" fill="url(#ear)"/>'
    g += f'<path d="M{x - r * .55:.1f} {y - r * .3:.1f}q{r * .3:.1f} {-r * .3:.1f} {r * .6:.1f} {-r * .05:.1f}t{r * .2:.1f} {r * .5:.1f}q{-r * .4:.1f} {r * .3:.1f} {-r * .7:.1f} {r * .05:.1f}z" fill="#4ade80" fill-opacity=".8"/></g>'
    g += (f'<g transform="rotate({lit} {x} {y})"><path d="M{x} {y - r}A{r} {r} 0 0 0 {x} {y + r}A{r * .15:.1f} {r} 0 0 0 {x} {y - r}Z" fill="#020617" fill-opacity=".72"/></g>')
    return g


def moon_phase(cx, cy, r, p, dark='#1e293b'):
    """Moon at phase p in [0,1): 0 new, .25 first quarter, .5 full, .75 last quarter (waxing = lit on the right)."""
    waning = p > .5
    q = 1 - p if waning else p
    k = math.cos(2 * math.pi * q)
    rx = r * abs(k)
    s = f'<g transform="translate({cx} {cy}){" scale(-1 1)" if waning else ""}">'
    s += f'<circle r="{r}" fill="{dark}" stroke="#475569" stroke-width="1.5"/>'
    s += f'<path d="M0 {-r}A{r} {r} 0 0 1 0 {r}A{rx:.2f} {r} 0 0 {0 if k > 0 else 1} 0 {-r}Z" fill="url(#moo)"/></g>'
    return s


def write(name, svg):
    (OUT / name).write_text(svg)


def hero():
    p = [DEFS, stars(110, 700, 1600, 60, 470, 1)]
    # the Sun's glow far right, Earth and Moon in a line with orbit arc
    p.append(sun(1500, 150, 60))
    p.append('<path d="M760 430Q1050 520 1330 420" stroke="#38bdf8" stroke-opacity=".35" stroke-width="3" stroke-dasharray="3 9" fill="none"/>')
    p.append(earth(1010, 330, 105, -20, 23.4))
    # the Moon through its phases along an arc
    for i, ph in enumerate([.05, .15, .25, .38, .5]):
        a = math.radians(205 - i * 27)
        p.append(moon_phase(1010 + 255 * math.cos(a), 330 - 215 * math.sin(a), 30, ph))
    # shooting trail of stars (constellation)
    pts = [(1320, 330), (1380, 300), (1440, 310), (1490, 270), (1540, 250), (1550, 330), (1470, 360)]
    p.append('<path d="M' + 'L'.join(f'{x} {y}' for x, y in pts[:5]) + '" stroke="#bae6fd" stroke-opacity=".5" stroke-width="2" fill="none"/>')
    p.append(''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/><circle cx="{x}" cy="{y}" r="11" fill="#bae6fd" fill-opacity=".25"/>' for x, y in pts[:5]))
    write('hero.svg', _frame(''.join(p), glow='#7c3aed'))


def card(name, inner, glow='#7c3aed'):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice">'
           f'{DEFS}<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050b1c"/><stop offset="1" stop-color="#16244d"/></linearGradient>'
           f'<radialGradient id="g" cx=".6" cy=".45" r=".65"><stop offset="0" stop-color="{glow}" stop-opacity=".4"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient></defs>'
           f'<rect width="480" height="220" fill="url(#s)"/><rect width="480" height="220" fill="url(#g)"/>{stars(40, 0, 480, 0, 220, hash(name) % 99, 1.4)}{inner}</svg>')
    write(name, svg)


def cards():
    # 1 day and night: Sun left, Earth with night side and a spin arrow
    card('lesson-1.svg', sun(40, 110, 38) + earth(300, 110, 78, 'left')
         + '<path d="M300 22a88 88 0 0 1 80 50" stroke="#fbbf24" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M382 66l6 14l-15 -2z" fill="#fbbf24"/>'
         + '<circle cx="268" cy="96" r="6" fill="#f43f5e"/>', '#f59e0b')
    # 2 seasons: tilted Earth at 4 points of an orbit around the Sun
    inner = sun(240, 112, 26) + '<ellipse cx="240" cy="112" rx="190" ry="76" fill="none" stroke="#7dd3fc" stroke-opacity=".5" stroke-width="2" stroke-dasharray="3 7"/>'
    for x, y, ang in [(240, 36, 90), (430, 112, 180), (240, 188, -90), (50, 112, 0)]:
        inner += earth(x, y, 20, ang, 23.4) + f'<path d="M{x - 6:.0f} {y - 34}L{x + 6:.0f} {y + 34}" stroke="#fde68a" stroke-width="2" stroke-opacity=".0"/>'
    card('lesson-2.svg', inner, '#22c55e')
    # 3 phases: row of moons
    inner = ''.join(moon_phase(52 + i * 53, 110, 21, p) for i, p in enumerate([.0, .125, .25, .375, .5, .625, .75, .875]))
    card('lesson-3.svg', inner, '#a78bfa')
    # 4 eclipse: sun, moon, earth aligned with shadow cone
    inner = sun(40, 110, 36) + '<path d="M236 94L430 128L430 92Z" fill="#000" fill-opacity=".0"/>'
    inner += '<path d="M236 98L440 106L236 122Z" fill="#000" fill-opacity=".55"/><circle cx="224" cy="110" r="15" fill="url(#moo)"/>'
    inner += earth(410, 110, 30, 'left')
    card('lesson-4.svg', inner, '#ef4444')
    # 5 stars: Big Dipper and Polaris
    bd = [(70, 150), (120, 140), (165, 150), (210, 128), (222, 84), (290, 78), (300, 128)]
    inner = '<path d="M' + 'L'.join(f'{x} {y}' for x, y in bd) + 'L210 128" stroke="#bae6fd" stroke-opacity=".55" stroke-width="2" fill="none"/>'
    inner += '<path d="M290 78L350 48L392 30" stroke="#fbbf24" stroke-opacity=".6" stroke-width="2" stroke-dasharray="4 5" fill="none"/>'
    inner += ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/><circle cx="{x}" cy="{y}" r="12" fill="#bae6fd" fill-opacity=".22"/>' for x, y in bd)
    inner += '<circle cx="392" cy="30" r="6" fill="#fde68a"/><circle cx="392" cy="30" r="15" fill="#fbbf24" fill-opacity=".3"/>'
    card('lesson-5.svg', inner, '#6366f1')


hero()
cards()
print('wrote', sorted(p.name for p in OUT.iterdir()))

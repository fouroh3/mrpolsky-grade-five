"""Draw the Place Value lesson card pictures: one clear picture per lesson, no text or digits.

Run: python3 tools/make_place_value_cards.py
Writes site/assets/units/place-value/card-*.svg (760 x 340), matching the unit hero's dark palette.
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'site/assets/units/place-value'
W, H = 760, 340
C, S = math.cos(math.pi / 6), 0.5
VIOLET = ('#ddd6fe', '#8b5cf6', '#6d28d9')
GREEN = ('#bbf7d0', '#22c55e', '#15803d')
BLUE = ('#bfdbfe', '#3b82f6', '#1d4ed8')
AMBER = ('#fde68a', '#f59e0b', '#c2410c')
PINK = ('#fbcfe8', '#ec4899', '#be185d')


def frame(inner, glow='#3b82f6', label=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">'
            '<defs><linearGradient id="bg" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#0b1a2e"/><stop offset="1" stop-color="#16325a"/></linearGradient>'
            f'<radialGradient id="gl" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="{glow}" stop-opacity=".42"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#gl)"/>{inner}</svg>')


def box(ox, oy, u, w, d, h, hue, grid=True):
    P = lambda x, y, z: (ox + (x - y) * C * u, oy + (x + y) * S * u - z * u)
    top, left, right = hue
    f = lambda pts, fill: '<path d="M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in pts) + f'z" fill="{fill}"/>'
    out = [f([P(0, 0, h), P(w, 0, h), P(w, d, h), P(0, d, h)], top),
           f([P(0, d, h), P(w, d, h), P(w, d, 0), P(0, d, 0)], left),
           f([P(w, 0, h), P(w, d, h), P(w, d, 0), P(w, 0, 0)], right)]
    if grid:
        ln = []
        L = lambda a, b: ln.append(f'M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}')
        for i in range(1, int(round(w))):
            L(P(i, 0, h), P(i, d, h)); L(P(i, d, h), P(i, d, 0))
        for j in range(1, int(round(d))):
            L(P(0, j, h), P(w, j, h)); L(P(w, j, h), P(w, j, 0))
        for k in range(1, int(round(h))):
            L(P(0, d, k), P(w, d, k)); L(P(w, 0, k), P(w, d, k))
        if ln:
            out.append(f'<path d="{" ".join(ln)}" stroke="#0b1a2e" stroke-opacity=".3" stroke-width="1" fill="none"/>')
    return ''.join(out)


def tile(x, y, w, h, fill, r=12, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{extra}/>'


def periods():
    """Nine digit tiles in three groups of three (millions, thousands, ones) with clear gaps."""
    cols = [('#8b5cf6', '#c4b5fd'), ('#22c55e', '#86efac'), ('#3b82f6', '#93c5fd')]
    s = ''
    tw, gap, ggap = 62, 10, 34
    total = 9 * tw + 6 * gap + 2 * ggap
    x = (W - total) / 2
    for g, (c, lt) in enumerate(cols):
        gx = x
        for i in range(3):
            s += tile(x, 120, tw, 100, c) + tile(x + 8, 128, tw - 16, 10, lt, r=5, extra=' opacity=".55"')
            x += tw + (gap if i < 2 else 0)
        s += f'<path d="M{gx},248 h{3 * tw + 2 * gap}" stroke="{lt}" stroke-width="6" stroke-linecap="round"/>'
        x += ggap
    return frame(s, '#8b5cf6', 'Digit tiles in three groups of three')


def ten_times():
    """One, ten, hundred, thousand: each block ten times the one before, joined by growing arcs."""
    u = 11
    s = box(62, 250, u, 1, 1, 1, GREEN)
    s += box(130, 215, u, 10, 1, 1, AMBER)
    s += box(340, 170, u, 10, 10, 1, BLUE)
    s += box(590, 200, u, 10, 10, 10, VIOLET)
    arc = '<path d="M{0},{1} Q{2},{3} {4},{5}" stroke="#fde68a" stroke-width="4" fill="none" stroke-linecap="round" marker-end="url(#ah)"/>'
    marks = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
             '<path d="M0,0 L10,5 L0,10z" fill="#fde68a"/></marker></defs>')
    s += marks + arc.format(64, 222, 80, 170, 112, 190) + arc.format(200, 178, 245, 110, 290, 140) + arc.format(420, 140, 470, 50, 515, 90)
    return frame(s, '#f59e0b', 'Base-ten blocks growing ten times each step')


def zoom_parts():
    """A whole split into tenths, one tenth split into hundredths, one hundredth split into thousandths."""
    s = ''
    x0, y0, side = 70, 70, 200
    s += tile(x0, y0, side, side, '#1e3a8a', r=6)
    for i in range(10):
        s += f'<rect x="{x0 + i * 20 + 1.5}" y="{y0 + 1.5}" width="17" height="{side - 3}" rx="2" fill="{"#60a5fa" if i == 9 else "#2b4c8f"}"/>'
    # lens lines from the last tenth to the next panel
    s += f'<path d="M{x0 + 200},{y0} L330,70 M{x0 + 200},{y0 + side} L330,270" stroke="#93c5fd" stroke-opacity=".45" stroke-width="2" stroke-dasharray="5 6"/>'
    # one tenth, drawn wide: 10 hundredths
    s += tile(330, 70, 160, 200, '#14532d', r=6)
    for i in range(10):
        s += f'<rect x="333" y="{73 + i * 19.4}" width="154" height="16.5" rx="2" fill="{"#4ade80" if i == 9 else "#1f6b3e"}"/>'
    s += '<path d="M490,253 L560,70 M490,270 L560,270" stroke="#86efac" stroke-opacity=".45" stroke-width="2" stroke-dasharray="5 6"/>'
    # one hundredth, drawn wide: 10 thousandths
    s += tile(560, 70, 130, 200, '#831843', r=6)
    for i in range(10):
        s += f'<rect x="{563 + i * 12.4}" y="73" width="10.4" height="194" rx="2" fill="{"#f472b6" if i == 9 else "#9d2763"}"/>'
    return frame(s, '#22c55e', 'One whole split into tenths, hundredths and thousandths')


def mirror():
    """A place value chart folded around the ones place: matching colours on each side, joined by arcs."""
    s = ''
    cols = ['#8b5cf6', '#22c55e', '#3b82f6', '#fbbf24', '#3b82f6', '#22c55e', '#8b5cf6']
    tw, gap = 74, 14
    x = (W - (7 * tw + 6 * gap)) / 2
    xs = []
    for i, c in enumerate(cols):
        hi = i == 3
        s += tile(x, 150 - (14 if hi else 0), tw, 110 + (28 if hi else 0), c, extra='' if hi else ' opacity=".85"')
        xs.append(x + tw / 2)
        x += tw + gap
    # decimal point after the ones tile
    s += f'<circle cx="{xs[3] + tw / 2 + gap / 2}" cy="272" r="6" fill="#fff"/>'
    for a, b, hgt in ((2, 4, 70), (1, 5, 105), (0, 6, 140)):
        mx = (xs[a] + xs[b]) / 2
        s += f'<path d="M{xs[a]},138 Q{mx},{138 - hgt} {xs[b]},138" stroke="#fde68a" stroke-opacity=".8" stroke-width="3.5" fill="none"/>'
    return frame(s, '#fbbf24', 'Place value chart that mirrors around the ones place')


def zoom_line():
    """A number line with one gap magnified onto a second line with ten smaller gaps."""
    s = '<path d="M60,110 H700" stroke="#e2e8f0" stroke-width="4" stroke-linecap="round"/>'
    for i in range(11):
        x = 60 + i * 64
        s += f'<path d="M{x},96 V124" stroke="#e2e8f0" stroke-width="3"/>'
    s += '<rect x="316" y="90" width="64" height="40" rx="6" fill="#fbbf24" fill-opacity=".25" stroke="#fbbf24" stroke-width="2"/>'
    s += '<path d="M316,130 L60,230 M380,130 L700,230" stroke="#fbbf24" stroke-opacity=".55" stroke-width="2" stroke-dasharray="6 6"/>'
    s += '<path d="M60,250 H700" stroke="#fde68a" stroke-width="4" stroke-linecap="round"/>'
    for i in range(11):
        x = 60 + i * 64
        s += f'<path d="M{x},{236 if i in (0, 10) else 240} V{264 if i in (0, 10) else 260}" stroke="#fde68a" stroke-width="3"/>'
    s += '<circle cx="380" cy="250" r="11" fill="#f472b6" stroke="#fff" stroke-width="3"/>'
    return frame(s, '#fbbf24', 'A number line with one gap zoomed in to show ten smaller gaps')


def balance():
    """A balance scale tipped toward the heavier side, each pan holding base-ten blocks."""
    s = '<path d="M380,290 L350,320 H410z" fill="#64748b"/><rect x="374" y="120" width="12" height="172" rx="4" fill="#94a3b8"/>'
    ang = math.radians(9)
    L = 250
    lx, ly = 380 - L * math.cos(ang), 128 + L * math.sin(ang)
    rx, ry = 380 + L * math.cos(ang), 128 - L * math.sin(ang)
    s += f'<path d="M{lx:.1f},{ly:.1f} L{rx:.1f},{ry:.1f}" stroke="#cbd5e1" stroke-width="10" stroke-linecap="round"/><circle cx="380" cy="128" r="11" fill="#e2e8f0"/>'
    for (px, py) in ((lx, ly), (rx, ry)):
        s += f'<path d="M{px:.1f},{py:.1f} L{px - 60:.1f},{py + 70:.1f} M{px:.1f},{py:.1f} L{px + 60:.1f},{py + 70:.1f}" stroke="#94a3b8" stroke-width="2.5"/>'
        s += f'<path d="M{px - 75:.1f},{py + 70:.1f} h150 q-8,22 -75,22 q-67,0 -75,-22z" fill="#cbd5e1"/>'
    # heavier pan (left, lower): a flat and a rod; lighter pan: three rods
    s += box(lx - 12, ly + 20, 7, 10, 10, 1, BLUE)
    s += box(lx + 44, ly + 30, 7, 1, 10, 1, AMBER)
    for k in range(3):
        s += box(rx - 30 + k * 22, ry + 30, 7, 1, 10, 1, AMBER, grid=True)
    return frame(s, '#3b82f6', 'A balance scale comparing two amounts of base-ten blocks')


def rounding_hill():
    """A hill between two flags: a ball just past the top rolls down to the nearer flag."""
    s = '<path d="M60,280 H700" stroke="#e2e8f0" stroke-width="4" stroke-linecap="round"/>'
    s += '<path d="M110,280 C230,280 270,90 380,90 C490,90 530,280 650,280" fill="#1d4ed8" fill-opacity=".35" stroke="#60a5fa" stroke-width="4"/>'
    for x, c in ((110, '#34d399'), (650, '#f472b6')):
        s += f'<path d="M{x},280 V170" stroke="#e2e8f0" stroke-width="4"/><path d="M{x},170 l46,16 l-46,16z" fill="{c}"/>'
    s += '<path d="M380,280 V96" stroke="#fde68a" stroke-width="2.5" stroke-dasharray="6 7"/>'
    s += '<circle cx="452" cy="112" r="18" fill="#fbbf24" stroke="#fff" stroke-width="3"/>'
    s += '<path d="M478,122 q40,30 70,90" stroke="#fde68a" stroke-width="4" fill="none" stroke-linecap="round" stroke-dasharray="2 10"/>'
    return frame(s, '#f472b6', 'A ball rolling down a hill toward the nearer flag')


CARDS = {'card-big-numbers': periods, 'card-ten-times': ten_times, 'card-decimal-parts': zoom_parts,
         'card-decimal-mirror': mirror, 'card-number-line': zoom_line, 'card-compare': balance, 'card-rounding': rounding_hill}

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in CARDS.items():
        (OUT / f'{name}.svg').write_text(fn())
        print('wrote', name)

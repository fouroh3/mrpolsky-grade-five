"""Hero art and lesson cards for the Flight & Floating unit.

Drawn in code (no text, no digits). Force arrows use the unit colours:
thrust orange, drag purple, lift green, weight red, buoyant force blue.
Run: python3 tools/make_flight_art.py
"""
import math, random, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from art import _frame

OUT = ROOT / 'site/assets/units/flight-floating'
OUT.mkdir(parents=True, exist_ok=True)
random.seed(7)
THRUST, DRAG, LIFT, WEIGHT, BUOY = '#f97316', '#8b5cf6', '#22c55e', '#ef4444', '#38bdf8'


def arrow(x, y, dx, dy, c, w=7):
    """Arrow from (x, y) by (dx, dy) with a solid head."""
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    hx, hy = x + dx, y + dy
    h = w * 2.6
    bx, by = hx - ux * h, hy - uy * h
    px, py = -uy * h * .6, ux * h * .6
    return (f'<path d="M{x:.1f} {y:.1f}L{bx:.1f} {by:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{hx:.1f} {hy:.1f}L{bx + px:.1f} {by + py:.1f}L{bx - px:.1f} {by - py:.1f}Z" fill="{c}"/>')


def plane(cx, cy, s=1.0, body='#e2e8f0', trim='#38bdf8'):
    """Side view of a small propeller plane, nose to the right."""
    def P(pts):
        return ' '.join(f'{cx + x * s:.1f},{cy + y * s:.1f}' for x, y in pts)
    return (f'<polygon points="{P([(-95, -6), (-60, -14), (40, -16), (78, -8), (92, 0), (78, 8), (40, 12), (-60, 8), (-95, 2)])}" fill="{body}"/>'
            f'<polygon points="{P([(-95, -6), (-108, -44), (-88, -44), (-70, -12)])}" fill="{trim}"/>'
            f'<polygon points="{P([(-20, 2), (30, 2), (6, 30), (-28, 30)])}" fill="#94a3b8"/>'
            f'<polygon points="{P([(20, -14), (52, -12), (62, -6), (24, -6)])}" fill="#0b1a2e" fill-opacity=".75"/>'
            f'<rect x="{cx + 92 * s:.1f}" y="{cy - 26 * s:.1f}" width="{5 * s:.1f}" height="{52 * s:.1f}" rx="{2 * s:.1f}" fill="#cbd5e1" fill-opacity=".7"/>'
            f'<path d="M{cx - 60 * s:.1f} {cy:.1f}H{cx + 40 * s:.1f}" stroke="{trim}" stroke-width="{3 * s:.1f}"/>')


def cloud(x, y, s, o=.16):
    return ''.join(f'<ellipse cx="{x + dx * s:.1f}" cy="{y + dy * s:.1f}" rx="{r * s:.1f}" ry="{r * s * .7:.1f}" fill="#fff" fill-opacity="{o}"/>'
                   for dx, dy, r in [(-40, 6, 34), (0, -8, 42), (44, 4, 32), (10, 14, 46)])


def water(y, w, h, x=0, id_='wa'):
    return (f'<defs><linearGradient id="{id_}" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#0ea5e9" stop-opacity=".75"/>'
            f'<stop offset="1" stop-color="#0c4a6e" stop-opacity=".95"/></linearGradient></defs>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{id_})"/>'
            + ''.join(f'<path d="M{x + i:.0f} {y + 1}q12 -6 24 0t24 0" stroke="#bae6fd" stroke-opacity=".6" stroke-width="2" fill="none"/>' for i in range(0, w, 48)))


def boat(cx, wl, wid, depth, wall, cargo=6):
    """Open box hull floating with its bottom `depth` below the waterline wl."""
    top = wl + depth - wall
    hull = (f'<path d="M{cx - wid / 2:.1f} {top:.1f}L{cx - wid / 2 + 8:.1f} {wl + depth:.1f}H{cx + wid / 2 - 8:.1f}L{cx + wid / 2:.1f} {top:.1f}Z" '
            'fill="#cbd5e1" stroke="#f8fafc" stroke-width="2.5" stroke-linejoin="round"/>')
    coins = ''.join(f'<ellipse cx="{cx - wid / 2 + 20 + (i % 6) * (wid - 40) / 5:.1f}" cy="{wl + depth - 9 - (i // 6) * 6:.1f}" rx="9" ry="3.5" fill="#d97706" stroke="#fbbf24"/>'
                    for i in range(cargo))
    # the part of the hull below the waterline is seen through the water
    under = f'<rect x="{cx - wid / 2 - 2:.1f}" y="{wl + 2}" width="{wid + 4:.1f}" height="{depth}" fill="#0ea5e9" fill-opacity=".38"/>'
    return hull + coins + under


def hero():
    # keep the drawing between y 95 and 430: short hero banners crop the top and bottom
    p = [cloud(900, 150, 1.2), cloud(1450, 130, .9), cloud(1230, 330, .7, .1)]
    cx, cy = 1150, 225
    p.append(plane(cx, cy, 1.2))
    p += [arrow(cx + 120, cy, 140, 0, THRUST, 9), arrow(cx - 130, cy, -140, 0, DRAG, 9),
          arrow(cx + 8, cy - 26, 0, -95, LIFT, 9), arrow(cx + 8, cy + 42, 0, 95, WEIGHT, 9)]
    p.append(water(398, 1600, 122, id_='hw'))
    p.append(boat(1440, 398, 140, 24, 46, 8))
    p += [arrow(1440, 450, 0, -56, BUOY, 7), arrow(1478, 364, 0, 30, WEIGHT, 6)]
    (OUT / 'hero.svg').write_text(_frame(''.join(p), glow='#14b8a6'))


def dart(x, y, ang, s=1.0):
    """Feathered arrow with its tip at (x, y), pointing along angle (degrees, downward positive)."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang}) scale({s})">'
    g += ('<path d="M0 0L-14 -6L-14 6Z" fill="#e2e8f0"/><path d="M-14 0H-120" stroke="#d6a76a" stroke-width="4" stroke-linecap="round"/>'
          '<path d="M-100 0L-122 -12L-128 -12L-112 0Z" fill="#f87171"/><path d="M-100 0L-122 12L-128 12L-112 0Z" fill="#fca5a5"/></g>')
    return g


def card(name, inner, glow='#14b8a6'):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice">'
           '<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1a2e"/><stop offset="1" stop-color="#16324f"/></linearGradient>'
           f'<radialGradient id="g" cx=".6" cy=".4" r=".65"><stop offset="0" stop-color="{glow}" stop-opacity=".45"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient></defs>'
           f'<rect width="480" height="220" fill="url(#s)"/><rect width="480" height="220" fill="url(#g)"/>{inner}</svg>')
    (OUT / name).write_text(svg)


def cards():
    # 1 four forces
    card('lesson-1.svg', cloud(90, 60, .6) + cloud(400, 170, .5) + plane(240, 110, .85)
         + arrow(330, 110, 90, 0, THRUST, 6) + arrow(150, 110, -90, 0, DRAG, 6)
         + arrow(246, 88, 0, -70, LIFT, 6) + arrow(246, 138, 0, 70, WEIGHT, 6))
    # 2 thrust and drag: parachute
    canopy = ('<path d="M170 70Q240 -4 310 70Q292 62 275 70Q258 60 240 70Q222 60 205 70Q188 62 170 70Z" fill="#f97316" stroke="#fed7aa" stroke-width="2"/>'
              '<path d="M205 70Q205 30 240 18M275 70Q275 30 240 18" stroke="#fed7aa" stroke-opacity=".6" stroke-width="2" fill="none"/>'
              '<path d="M172 70L232 140M308 70L248 140M205 70L236 140M275 70L244 140" stroke="#e2e8f0" stroke-opacity=".8" stroke-width="1.5"/>'
              '<rect x="224" y="140" width="32" height="26" rx="4" fill="#facc15" stroke="#fef08a"/>')
    air = ''.join(f'<path d="M{x} {y}v-22" stroke="#bae6fd" stroke-opacity=".35" stroke-width="3" stroke-linecap="round"/>'
                  for x, y in [(150, 110), (330, 120), (120, 170), (360, 180), (190, 200), (290, 205)])
    card('lesson-2.svg', air + canopy + arrow(240, 64, 0, -52, DRAG, 6) + arrow(240, 168, 0, 46, WEIGHT, 6), glow='#8b5cf6')
    # 3 lift: wing turning air downward
    lines = ''
    for i, y0 in enumerate([40, 62, 84, 140, 162, 184]):
        d = 22 if y0 < 110 else 14
        lines += f'<path d="M0 {y0}C140 {y0} 190 {y0 - 6} 250 {y0 + 2}S360 {y0 + d} 480 {y0 + d + 18}" stroke="#7dd3fc" stroke-opacity=".55" stroke-width="2.5" fill="none"/>'
    wing = '<path d="M150 112C190 92 270 92 340 120C280 116 200 118 150 112Z" fill="#e2e8f0" stroke="#fff" stroke-width="1.5"/>'
    card('lesson-3.svg', lines + wing + arrow(250, 98, 0, -78, LIFT, 7) + arrow(420, 150, 30, 26, '#7dd3fc', 4), glow='#22c55e')
    # 4 traditional technologies: dart arcing over prairie hills
    hills = ('<path d="M0 170Q80 140 170 162T340 150T480 160V220H0Z" fill="#14532d" fill-opacity=".85"/>'
             '<path d="M0 190Q120 170 240 186T480 182V220H0Z" fill="#166534"/>')
    arc = '<path d="M40 168Q200 10 400 150" stroke="#fde68a" stroke-opacity=".55" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round" fill="none"/>'
    card('lesson-4.svg', hills + arc + dart(300, 82, 22, .8) + arrow(250, 70, -60, -6, DRAG, 5) + arrow(258, 82, 0, 56, WEIGHT, 5), glow='#f59e0b')
    # 5 buoyant force: foil boat floats, foil ball sinks
    card('lesson-5.svg', water(110, 480, 110, id_='w5') + boat(190, 110, 150, 24, 44, 8)
         + arrow(190, 162, 0, -62, BUOY, 6) + arrow(232, 76, 0, 30, WEIGHT, 5)
         + '<circle cx="370" cy="196" r="13" fill="#cbd5e1" stroke="#f8fafc" stroke-width="2"/>'
         + '<path d="M362 190l6 3l5 -6l4 7" stroke="#94a3b8" stroke-width="1.5" fill="none"/>', glow='#0ea5e9')


hero()
cards()
print('wrote', sorted(p.name for p in OUT.iterdir()))

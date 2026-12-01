"""Hero artwork drawn in code: accurate shapes, no text, no digits.

Each image is wide and dark on the left so the page title (real HTML text)
stays readable on top of it at every screen size.
"""

W, H = 1600, 520

def _frame(inner, glow='#2563c5'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMaxYMid slice">'
            '<defs><linearGradient id="bg" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#0b1a2e"/><stop offset="1" stop-color="#132d4d"/></linearGradient>'
            f'<radialGradient id="glow" cx=".78" cy=".45" r=".55"><stop offset="0" stop-color="{glow}" stop-opacity=".45"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="fade" x1="0" x2="1"><stop offset=".25" stop-color="#0b1a2e"/><stop offset=".6" stop-color="#0b1a2e" stop-opacity="0"/></linearGradient></defs>'
            f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#glow)"/>{inner}'
            f'<rect width="{W}" height="{H}" fill="url(#fade)"/></svg>')

REGION_COLOURS = {'cordillera': '#f97316', 'plains': '#facc15', 'shield': '#f43f5e',
                  'arctic': '#38bdf8', 'greatlakes': '#4ade80', 'atlantic': '#a78bfa'}

def canada(m):
    s = 520 / m['height']
    x0 = W - m['width'] * s - 40
    paths = ''.join(f'<path d="{d}" fill="{REGION_COLOURS[r]}" fill-opacity=".82" fill-rule="evenodd"/>' for r, d in m['regions'].items())
    lines = f'<path d="{m["borders"]}" fill="none" stroke="#0b1a2e" stroke-opacity=".55" stroke-width="1.2"/>'
    return _frame(f'<g transform="translate({x0:.0f} 8) scale({s:.4f})">{paths}{lines}</g>', glow='#f97316')

def place_value():
    """A glowing field of glass base-ten blocks with real depth: a big thousand cube, a hundred flat,
    ten rods, ones, and drifting tiny cubes. Left side stays dark for the page title. No text, no digits."""
    import math, random
    random.seed(7)
    C, S = math.cos(math.pi / 6), 0.5

    def glass(ox, oy, u, w, d, h, hue, gl=1.0, grid=True):
        """One block as translucent glass: lit top, darker sides, a bright grid of cube edges."""
        P = lambda x, y, z: (ox + (x - y) * C * u, oy + (x + y) * S * u - z * u)
        f = lambda pts, fill, op: '<path d="M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in pts) + f'z" fill="{fill}" fill-opacity="{op}"/>'
        top, left, right, edge = hue
        out = [f([P(0, d, h), P(w, d, h), P(w, d, 0), P(0, d, 0)], left, .55 * gl),
               f([P(w, 0, h), P(w, d, h), P(w, d, 0), P(w, 0, 0)], right, .7 * gl),
               f([P(0, 0, h), P(w, 0, h), P(w, d, h), P(0, d, h)], top, .55 * gl)]
        ln = []
        L = lambda a, b: ln.append(f'M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}')
        if grid:
            for i in range(0, int(round(w)) + 1):
                L(P(i, 0, h), P(i, d, h)); L(P(i, d, h), P(i, d, 0))
            for j in range(0, int(round(d)) + 1):
                L(P(0, j, h), P(w, j, h)); L(P(w, j, h), P(w, j, 0))
            for k in range(0, int(round(h)) + 1):
                L(P(0, d, k), P(w, d, k)); L(P(w, 0, k), P(w, d, k))
        else:
            for a, b in (((0,0,h),(w,0,h)),((w,0,h),(w,d,h)),((w,d,h),(0,d,h)),((0,d,h),(0,0,h)),((0,d,h),(0,d,0)),((w,d,h),(w,d,0)),((w,0,h),(w,0,0)),((0,d,0),(w,d,0)),((w,d,0),(w,0,0))):
                L(P(*a), P(*b))
        out.append(f'<path d="{" ".join(ln)}" stroke="{edge}" stroke-opacity=".75" stroke-width="1.1" fill="none" filter="url(#bloom)"/>')
        return ''.join(out)

    teal = ('#5eead4', '#0f766e', '#14b8a6', '#99f6e4')
    blue = ('#7dd3fc', '#1d4ed8', '#38bdf8', '#bae6fd')
    amber = ('#fde68a', '#b45309', '#f59e0b', '#fef3c7')
    violet = ('#c4b5fd', '#5b21b6', '#8b5cf6', '#ddd6fe')
    pink = ('#f9a8d4', '#9d174d', '#ec4899', '#fbcfe8')
    parts = []
    # soft floor: a perspective grid fading away to the left
    for i in range(-6, 22):
        parts.append(f'<path d="M{760 + i * 60},520 L{1020 + i * 22},300" stroke="#38bdf8" stroke-opacity=".07" stroke-width="1"/>')
    for k in range(7):
        y = 300 + k * k * 6 + k * 18
        parts.append(f'<path d="M520,{y} H1600" stroke="#38bdf8" stroke-opacity="{.05 + k * .012:.3f}" stroke-width="1"/>')
    # drifting tiny cubes (ones, tenths, hundredths) for depth
    for _ in range(46):
        x, y = random.uniform(700, 1590), random.uniform(20, 500)
        sz = random.choice([1.8, 2.4, 3.2, 4.5]) ; hue = random.choice([teal, blue, amber, pink, violet])
        parts.append(f'<g opacity="{random.uniform(.25, .8):.2f}">{glass(x, y, sz, 1, 1, 1, hue, gl=1.1, grid=False)}</g>')
    parts.append(glass(1170, 255, 13, 10, 10, 10, teal, gl=.62))          # one thousand: the glass cube
    parts.append(glass(780, 380, 12, 10, 10, 1, blue, gl=.8))             # one hundred flat
    for r in range(4):
        parts.append(glass(1252 + r * 52, 360 + r * 24, 11, 1, 10, 1, amber, gl=.95))  # tens rods
    for k in range(3):
        parts.append(glass(1470 + k * 26, 372 + k * 15, 11, 1, 1, 1, pink, gl=1.0))   # ones
    parts.append(glass(1250, 465, 14, 1, 1, 1, violet, gl=1.0))
    defs = ('<defs><filter id="bloom" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.4" result="b"/>'
            '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
            '<radialGradient id="core" cx=".78" cy=".4" r=".5"><stop offset="0" stop-color="#14b8a6" stop-opacity=".35"/><stop offset=".6" stop-color="#0ea5e9" stop-opacity=".12"/><stop offset="1" stop-color="#0b1a2e" stop-opacity="0"/></radialGradient></defs>')
    return _frame(defs + '<rect width="1600" height="520" fill="url(#core)"/>' + ''.join(parts), glow='#0ea5e9')

def write_all(dest, regions_map):
    (dest / 'canada-regions.svg').write_text(canada(regions_map))
    (dest / 'place-value.svg').write_text(place_value())

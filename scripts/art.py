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
    """Base-ten blocks in isometric style, shrinking by ten each step:
    thousand cube, hundred flat, ten rod, one, then a tenth slice, a hundredth stick and a thousandth
    speck inside a lens. Every block is drawn to scale with its neighbour (each is 1/10 of the last)."""
    import math
    C, S = math.cos(math.pi / 6), 0.5

    def box(ox, oy, u, w, d, h, hue, grid=True):
        # x runs right-down, y runs left-down, z up. (ox, oy) is the top-back corner on screen.
        P = lambda x, y, z: (ox + (x - y) * C * u, oy + (x + y) * S * u - z * u)
        top, left, right = hue
        def face(pts, fill):
            return '<path d="M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in pts) + f'z" fill="{fill}"/>'
        out = [face([P(0, 0, h), P(w, 0, h), P(w, d, h), P(0, d, h)], top),
               face([P(0, d, h), P(w, d, h), P(w, d, 0), P(0, d, 0)], left),
               face([P(w, 0, h), P(w, d, h), P(w, d, 0), P(w, 0, 0)], right)]
        if grid:
            ln = []
            line = lambda a, b: ln.append(f'M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}')
            for i in range(1, int(round(w))):
                line(P(i, 0, h), P(i, d, h)); line(P(i, d, h), P(i, d, 0))
            for j in range(1, int(round(d))):
                line(P(0, j, h), P(w, j, h)); line(P(w, j, h), P(w, j, 0))
            for k in range(1, int(round(h))):
                line(P(0, d, k), P(w, d, k)); line(P(w, 0, k), P(w, d, k))
            if ln:
                out.append(f'<path d="{" ".join(ln)}" stroke="#0b1a2e" stroke-opacity=".28" stroke-width="1" fill="none"/>')
        edges = [P(0, 0, h), P(w, 0, h), P(w, d, h), P(0, d, h)]
        out.append('<path d="M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in edges) + 'z" fill="none" stroke="#ffffff" stroke-opacity=".35" stroke-width="1"/>')
        return ''.join(out)

    blue = ('#bfdbfe', '#3b82f6', '#1d4ed8')
    violet = ('#ddd6fe', '#8b5cf6', '#6d28d9')
    amber = ('#fde68a', '#f59e0b', '#c2410c')
    green = ('#bbf7d0', '#22c55e', '#15803d')
    pink = ('#fbcfe8', '#ec4899', '#be185d')
    u = 10
    parts = [
        # soft floor shadow line that the blocks sit along
        '<path d="M760,420 C1050,405 1300,400 1600,392" stroke="#60a5fa" stroke-opacity=".18" stroke-width="2" fill="none"/>',
        box(1085, 272, u, 10, 10, 10, violet),          # one thousand
        box(1265, 285, u, 10, 10, 1, blue),            # one hundred
        box(1378, 330, u, 10, 1, 1, amber),            # ten
        box(1482, 362, u, 1, 1, 1, green),             # one
        box(1511, 372, u, 1, 1, 0.1, pink, grid=False),  # one tenth
        box(1535, 375, u, 1, 0.1, 0.1, pink, grid=False),  # one hundredth
    ]
    # thousandth: a speck under a lens, drawn larger inside the lens so it can be seen
    parts.append('<circle cx="1566" cy="368" r="24" fill="#0b1a2e" fill-opacity=".55" stroke="#e0f2fe" stroke-opacity=".8" stroke-width="3"/>'
                 '<path d="M1583,385 L1596,398" stroke="#e0f2fe" stroke-opacity=".8" stroke-width="7" stroke-linecap="round"/>')
    parts.append(box(1566, 357, 10, 1, 1, 1, pink, grid=False))
    parts.append('<circle cx="1566" cy="368" r="1.1" fill="#f9a8d4"/>')
    return _frame(''.join(parts), glow='#7c3aed')

def write_all(dest, regions_map):
    (dest / 'canada-regions.svg').write_text(canada(regions_map))
    (dest / 'place-value.svg').write_text(place_value())

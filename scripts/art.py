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
    """Base-ten blocks: a flat (100), rods (10) and units (1), drawn in isometric style."""
    def cube(x, y, size, top='#93c5fd', left='#2563eb', right='#1d4ed8'):
        h = size * 0.5
        return (f'<path d="M{x},{y} l{size},{-h} l{size},{h} l{-size},{h}z" fill="{top}"/>'
                f'<path d="M{x},{y} l{size},{h} v{size} l{-size},{-h}z" fill="{left}"/>'
                f'<path d="M{x + size},{y + h} l{size},{-h} v{size} l{-size},{h}z" fill="{right}"/>')
    parts = []
    c = 22
    # flat: 10 x 10 cubes
    for i in range(9, -1, -1):
        for j in range(10):
            parts.append(cube(880 + (j - i) * c, 140 + (i + j) * c * 0.5, c, '#bfdbfe', '#3b82f6', '#2563eb'))
    # three rods: 10 cubes stacked
    for r in range(3):
        for k in range(10):
            parts.append(cube(1290 + r * 54, 380 - k * c, c, '#fde68a', '#f59e0b', '#d97706'))
    # four units
    for u in range(4):
        parts.append(cube(1480 + (u % 2) * 46, 400 + (u // 2) * 40, c, '#bbf7d0', '#22c55e', '#16a34a'))
    return _frame(''.join(parts), glow='#3b82f6')

def write_all(dest, regions_map):
    (dest / 'canada-regions.svg').write_text(canada(regions_map))
    (dest / 'place-value.svg').write_text(place_value())

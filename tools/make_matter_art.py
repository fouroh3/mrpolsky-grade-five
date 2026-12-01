"""Hero art for the Matter & Particles unit: the same particles as a solid, a liquid and a gas.

Drawn in code (no text, no digits) on the shared hero frame, so the HTML title stays readable.
Run: python3 tools/make_matter_art.py
"""
import random, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from art import _frame

random.seed(5)
R = 15

def ball(x, y, c1, c2):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R}" fill="url(#{c1})" stroke="{c2}" stroke-opacity=".35"/>'

parts = ['<defs>'
         '<radialGradient id="pa" cx=".35" cy=".35" r=".7"><stop offset="0" stop-color="#fff"/><stop offset=".4" stop-color="#7dd3fc"/><stop offset="1" stop-color="#1d4ed8"/></radialGradient>'
         '<radialGradient id="pb" cx=".35" cy=".35" r=".7"><stop offset="0" stop-color="#fff"/><stop offset=".4" stop-color="#60a5fa"/><stop offset="1" stop-color="#1e40af"/></radialGradient>'
         '<radialGradient id="pc" cx=".35" cy=".35" r=".7"><stop offset="0" stop-color="#fff"/><stop offset=".4" stop-color="#c4b5fd"/><stop offset="1" stop-color="#4f46e5"/></radialGradient>'
         '</defs>']
# three boxes: solid (packed lattice), liquid (close, jumbled, pooled), gas (spread out)
boxes = [(760, 'pa'), (1040, 'pb'), (1320, 'pc')]
for bx, grad in boxes:
    parts.append(f'<rect x="{bx}" y="110" width="250" height="300" rx="14" fill="#0b1a2e" fill-opacity=".55" stroke="#4a6a95" stroke-width="3"/>')
# solid: hexagonal packing at the bottom
for r in range(6):
    for c in range(7):
        x = 760 + 30 + c * 31 + (r % 2) * 15.5
        y = 410 - 22 - r * 27
        if x < 760 + 235:
            parts.append(ball(x + random.uniform(-1.5, 1.5), y + random.uniform(-1.5, 1.5), 'pa', '#1d4ed8'))
# liquid: close together but jumbled, pooled at the bottom
pts = []
for _ in range(4000):
    if len(pts) >= 22: break
    x, y = random.uniform(1040 + 20, 1040 + 230), random.uniform(230, 392)
    if all((x - a) ** 2 + (y - b) ** 2 > (2 * R + 1) ** 2 for a, b in pts):
        pts.append((x, y))
parts += [ball(x, y, 'pb', '#1e40af') for x, y in pts]
# gas: few particles far apart with motion streaks
pts = []
for _ in range(4000):
    if len(pts) >= 12: break
    x, y = random.uniform(1320 + 25, 1320 + 225), random.uniform(135, 385)
    if all((x - a) ** 2 + (y - b) ** 2 > 52 ** 2 for a, b in pts):
        pts.append((x, y))
for x, y in pts:
    dx, dy = random.choice([-1, 1]) * random.uniform(14, 26), random.uniform(-14, 14)
    parts.append(f'<path d="M{x:.1f} {y:.1f}l{-dx:.1f} {-dy:.1f}" stroke="#c4b5fd" stroke-opacity=".55" stroke-width="5" stroke-linecap="round"/>')
    parts.append(ball(x, y, 'pc', '#4f46e5'))
# arrows between boxes: adding heat
for ax in (1018, 1298):
    parts.append(f'<path d="M{ax} 260h14l-7-9m7 9l-7 9" stroke="#f59e0b" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

out = ROOT / 'site/assets/units/matter/hero.svg'
out.write_text(_frame(''.join(parts), glow='#6366f1'))
print('wrote', out)

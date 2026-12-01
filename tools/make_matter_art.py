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


# ---------------------------------------------------------------- lesson cards (480 x 220, no text)
def card(name, inner, glow='#6366f1'):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice">'
           '<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1a2e"/><stop offset="1" stop-color="#16324f"/></linearGradient>'
           f'<radialGradient id="g" cx=".6" cy=".4" r=".65"><stop offset="0" stop-color="{glow}" stop-opacity=".45"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient>'
           '<radialGradient id="pa" cx=".35" cy=".35" r=".7"><stop offset="0" stop-color="#fff"/><stop offset=".4" stop-color="#7dd3fc"/><stop offset="1" stop-color="#1d4ed8"/></radialGradient>'
           '<radialGradient id="pr" cx=".35" cy=".35" r=".7"><stop offset="0" stop-color="#fff"/><stop offset=".4" stop-color="#f9a8d4"/><stop offset="1" stop-color="#be185d"/></radialGradient></defs>'
           f'<rect width="480" height="220" fill="url(#s)"/><rect width="480" height="220" fill="url(#g)"/>{inner}</svg>')
    (ROOT / 'site/assets/units/matter' / name).write_text(svg)


def spread(n, x0, x1, y0, y1, gap, seed):
    rnd = random.Random(seed)
    pts = []
    for _ in range(6000):
        if len(pts) >= n:
            break
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if all((x - a) ** 2 + (y - b) ** 2 > gap ** 2 for a, b in pts):
            pts.append((x, y))
    return pts


def b(x, y, r=8, g='pa'):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="url(#{g})"/>'


def glass(x, y, w, h):
    return f'<path d="M{x} {y}V{y + h}H{x + w}V{y}" stroke="#94a3b8" stroke-width="3" fill="#0ea5e9" fill-opacity=".08"/>'


# 1 particles spreading: dye particles mixing among water particles
inner = glass(140, 40, 200, 160)
inner += ''.join(b(x, y) for x, y in spread(34, 152, 328, 52, 188, 22, 1))
inner += ''.join(b(x, y, 8, 'pr') + f'<path d="M{x:.0f} {y:.0f}l{-12 + i % 3 * 10} {-8 + i % 2 * 14}" stroke="#f9a8d4" stroke-opacity=".5" stroke-width="3" stroke-linecap="round"/>'
                 for i, (x, y) in enumerate(spread(9, 170, 300, 60, 120, 30, 2)))
card('lesson-1.svg', inner)
# 2 three states side by side
inner = ''
for i, bx in enumerate((40, 180, 320)):
    inner += f'<rect x="{bx}" y="40" width="120" height="140" rx="10" fill="#0b1a2e" fill-opacity=".6" stroke="#4a6a95" stroke-width="2"/>'
for r in range(5):
    for c in range(6):
        inner += b(56 + c * 18 + (r % 2) * 9, 166 - r * 16, 8)
inner += ''.join(b(x, y) for x, y in spread(16, 192, 288, 120, 170, 17.5, 3))
inner += ''.join(b(x, y) for x, y in spread(6, 334, 426, 54, 166, 40, 4))
card('lesson-2.svg', inner)
# 3 balance and graduated cylinder
inner = ('<path d="M150 180h120M210 180V80" stroke="#cbd5e1" stroke-width="6" stroke-linecap="round"/>'
         '<g transform="rotate(-8 210 80)"><path d="M120 80h180" stroke="#e2e8f0" stroke-width="6" stroke-linecap="round"/>'
         '<path d="M130 80l-16 40h52zM290 80l-16 40h52z" fill="none" stroke="#94a3b8" stroke-width="2"/>'
         '<rect x="128" y="104" width="22" height="16" rx="3" fill="#f59e0b"/><rect x="275" y="110" width="26" height="10" rx="2" fill="#a78bfa"/></g>'
         '<circle cx="210" cy="80" r="7" fill="#fbbf24"/>')
inner += ('<rect x="350" y="40" width="44" height="150" rx="6" fill="none" stroke="#cbd5e1" stroke-width="3"/>'
          '<path d="M353 110q19 10 38 0V187H353Z" fill="#38bdf8" fill-opacity=".7"/>'
          + ''.join(f'<path d="M352 {60 + k * 16}h12" stroke="#cbd5e1" stroke-width="2"/>' for k in range(8)))
card('lesson-3.svg', inner, '#f59e0b')
# 4 density tank: layers with floating and sinking blocks
inner = '<rect x="120" y="30" width="240" height="170" rx="8" fill="none" stroke="#cbd5e1" stroke-width="3"/>'
for y, h, c in [(70, 40, '#fde68a'), (110, 45, '#38bdf8'), (155, 42, '#b45309')]:
    inner += f'<rect x="123" y="{y}" width="234" height="{h}" fill="{c}" fill-opacity=".55"/>'
inner += ('<rect x="150" y="56" width="30" height="24" rx="3" fill="#d6a76a"/>'
          '<rect x="220" y="96" width="30" height="24" rx="3" fill="#e5e7eb"/>'
          '<rect x="290" y="172" width="30" height="24" rx="3" fill="#64748b"/>')
card('lesson-4.svg', inner, '#0ea5e9')
# 5 syringe squeezing gas particles
inner = ('<rect x="80" y="80" width="240" height="70" rx="8" fill="#0ea5e9" fill-opacity=".08" stroke="#cbd5e1" stroke-width="3"/>'
         '<rect x="200" y="84" width="10" height="62" fill="#94a3b8"/><path d="M210 115H390M390 90v50" stroke="#94a3b8" stroke-width="8" stroke-linecap="round"/>'
         '<path d="M80 115H50" stroke="#cbd5e1" stroke-width="6"/>'
         '<path d="M430 115h-26m0 0l10 -9m-10 9l10 9" stroke="#f59e0b" stroke-width="4" fill="none" stroke-linecap="round"/>')
inner += ''.join(b(x, y, 7) for x, y in spread(11, 92, 190, 92, 140, 18, 5))
card('lesson-5.svg', inner, '#22c55e')
# 6 mixture: sand, pebbles and iron filings jumping to a magnet
inner = glass(70, 70, 190, 130)
rnd = random.Random(9)
inner += ''.join(f'<circle cx="{rnd.uniform(80, 250):.1f}" cy="{rnd.uniform(160, 196):.1f}" r="2.2" fill="#e9c46a"/>' for _ in range(160))
inner += ''.join(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="11" ry="8" fill="#94a3b8" stroke="#cbd5e1"/>' for x, y in spread(6, 90, 240, 150, 188, 26, 6))
inner += '<path d="M330 40h60v60a30 30 0 0 1 -60 0z" fill="none" stroke="#ef4444" stroke-width="18"/><path d="M330 40h18M372 40h18" stroke="#e2e8f0" stroke-width="18"/>'
inner += ''.join(f'<path d="M{x:.1f} {y:.1f}l5 -3" stroke="#cbd5e1" stroke-width="2.5" stroke-linecap="round"/>' for x, y in spread(24, 290, 380, 110, 160, 7, 7))
card('lesson-6.svg', inner, '#ef4444')
print('wrote matter lesson cards')

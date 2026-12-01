"""Hero and cards for Geometry & Measurement (no text/digits). Run: python3 tools/make_geometry_art.py"""
import sys, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from art import _frame
OUT = ROOT / 'site/assets/units/geometry-measurement'; (OUT / 'cards').mkdir(parents=True, exist_ok=True)
C = ['#a78bfa', '#14b8a6', '#fbbf24', '#f97316', '#1464ed']
def poly(pts, c, op=.9): return f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="{c}" fill-opacity="{op}" stroke="#0f172a" stroke-width="4" stroke-linejoin="round"/>'
def reg(cx, cy, r, n, rot=-90): return [(cx + r * math.cos(math.radians(rot + 360 * i / n)), cy + r * math.sin(math.radians(rot + 360 * i / n))) for i in range(n)]
def cube(x, y, s, c):
    d = s * .5
    return (poly([(x, y), (x + s, y), (x + s + d, y - d), (x + d, y - d)], c, .6) + poly([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], c, .95) + poly([(x + s, y), (x + s + d, y - d), (x + s + d, y + s - d), (x + s, y + s)], c, .75))
def hero():
    p = [poly(reg(990, 150, 90, 6, 0), C[0]), poly(reg(1250, 140, 85, 5), C[1]), poly([(920, 470), (1080, 470), (1000, 330)], C[2]), poly([(1150, 470), (1370, 470), (1330, 360), (1190, 360)], C[3])]
    p += [cube(1080, 400, 40, C[4]), cube(1120, 400, 40, C[4])]
    (OUT / 'hero.svg').write_text(_frame(''.join(p), glow='#a78bfa'))
def card(n, inner, sky=('#241a46', '#4c1d95')):
    (OUT / 'cards' / n).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="480" height="220" fill="url(#s)"/>{inner}</svg>')
def cards():
    card('polygons-and-lines.svg', poly(reg(130, 110, 70, 5), C[1]) + poly(reg(350, 110, 70, 6, 0), C[3]) + '<path d="M215 40l50 140M245 40l50 140" stroke="#fff" stroke-width="6" stroke-linecap="round"/>')
    card('exploring-triangles.svg', poly([(40, 180), (170, 180), (105, 50)], C[2]) + poly([(190, 180), (310, 180), (190, 70)], C[1]) + poly([(330, 180), (450, 180), (390, 90)], C[3]), sky=('#0f2a44', '#0f766e'))
    card('perimeter.svg', '<rect x="130" y="60" width="220" height="100" rx="6" fill="#1464ed" fill-opacity=".3"/><path d="M130 60h220v100h-220z" stroke="#f97316" stroke-width="10" fill="none" stroke-linejoin="round"/>', sky=('#14315c', '#1464ed'))
    card('area.svg', ''.join(f'<rect x="{110+i*52}" y="{50+j*52}" width="48" height="48" rx="4" fill="{C[(i+j)%5]}"/>' for i in range(5) for j in range(3)), sky=('#3b1d1d', '#c2410c'))
    card('volume.svg', ''.join(cube(120 + i * 62, 140 - j * 62, 56, C[(i + j) % 5]) for i in range(3) for j in range(2)), sky=('#0f2a44', '#0e7490'))
    card('transformations.svg', poly([(60, 150), (140, 150), (140, 120), (90, 120), (90, 60), (60, 60)], C[4], .9) + '<path d="M240 40v150" stroke="#fff" stroke-width="5" stroke-dasharray="10 8"/>' + poly([(420, 150), (340, 150), (340, 120), (390, 120), (390, 60), (420, 60)], C[3], .9))
    card('angles.svg', '<path d="M60 170h360" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M130 170L350 70" stroke="#fbbf24" stroke-width="7" stroke-linecap="round"/><path d="M200 170a70 70 0 0 0 -22 -50" stroke="#14b8a6" stroke-width="7" fill="none" stroke-linecap="round"/>', sky=('#241a46', '#4c1d95'))
    card('nets-of-3d-objects.svg', ''.join(f'<rect x="{60+x*58}" y="{30+y*58}" width="54" height="54" rx="4" fill="{C[(x+y)%5]}" stroke="#0f172a" stroke-width="4"/>' for x, y in [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)]), sky=('#0f2a44', '#0f766e'))
    card('capacity.svg', '<rect x="150" y="30" width="110" height="150" rx="10" fill="#f8fafc" fill-opacity=".15" stroke="#fff" stroke-width="6"/><rect x="153" y="95" width="104" height="82" rx="8" fill="#1464ed" fill-opacity=".8"/><rect x="290" y="80" width="60" height="100" rx="10" fill="#f8fafc" fill-opacity=".15" stroke="#fff" stroke-width="5"/><rect x="293" y="130" width="54" height="47" rx="7" fill="#14b8a6" fill-opacity=".85"/>', sky=('#14315c', '#1464ed'))
hero(); cards(); print('ok')

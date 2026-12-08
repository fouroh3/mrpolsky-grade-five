"""Scenes for Patterns and Algebra (800x450, code-drawn, no text or digits)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'math3'))
from artlib import *
S = {}
def sc(name, *parts): S[name] = scene_(*parts)
def balance(cx, y, w, lw, rw, tilt=0, col='#d4a017'):
    """Balance scale: pans hung from a beam; lw/rw are content strings drawn above the pans."""
    return (f'<rect x="{cx-50}" y="{y+200}" width="100" height="12" rx="6" fill="#7c4a1d"/><rect x="{cx-7}" y="{y}" width="14" height="206" fill="#b8860b"/>'
            f'<g transform="rotate({tilt} {cx} {y})"><rect x="{cx-w/2}" y="{y-6}" width="{w}" height="12" rx="6" fill="{col}" stroke="#8a6508" stroke-width="2"/>'
            f'<path d="M{cx-w/2+16} {y} l-30 90 M{cx-w/2+16} {y} l30 90 M{cx+w/2-16} {y} l-30 90 M{cx+w/2-16} {y} l30 90" stroke="#8a6508" stroke-width="3"/>'
            f'<path d="M{cx-w/2-14} {y+90} h92 a46 16 0 0 1 -92 0z" fill="#f4c542" stroke="#8a6508" stroke-width="3"/><path d="M{cx+w/2-78} {y+90} h92 a46 16 0 0 1 -92 0z" fill="#f4c542" stroke="#8a6508" stroke-width="3"/>'
            f'<g transform="translate({cx-w/2+32} {y+90})">{lw}</g><g transform="translate({cx+w/2-32} {y+90})">{rw}</g></g>'
            f'<circle cx="{cx}" cy="{y}" r="12" fill="#f4c542" stroke="#8a6508" stroke-width="3"/>')
def weight(x, y, s, col): return f'<g transform="translate({x} {y})"><path d="M{-s} 0 l{s*.25} {-s*1.1} h{s*1.5} l{s*.25} {s*1.1}z" fill="{col}" stroke="#1f2937" stroke-width="3"/><circle cx="{s*.5}" cy="{-s*1.2}" r="{s*.3}" fill="none" stroke="#1f2937" stroke-width="3"/></g>'
def mystery(x, y, s): return f'<g transform="translate({x} {y})"><rect x="{-s}" y="{-s*1.6}" width="{s*2}" height="{s*1.6}" rx="5" fill="#7c3aed" stroke="#4c1d95" stroke-width="3"/><rect x="{-s*.18}" y="{-s*1.6}" width="{s*.36}" height="{s*1.6}" fill="#fbbf24"/><path d="M{-s*.5} {-s*1.6} q{s*.5} {-s*.9} {s*.5} 0 q{s*.5} {-s*.9} {s*.5} 0" fill="none" stroke="#fbbf24" stroke-width="5"/></g>'
# 1 House of Wisdom: scholar, balance with a mystery box on one pan and weights on the other
arch = ''.join(f'<path d="M{x} 300 v-130 a45 45 0 0 1 90 0 v130z" fill="#fde9b8" fill-opacity=".85" stroke="#7c4a1d" stroke-width="5"/>' for x in (40, 160))
sc('algebra-1', sky('#2a3a5c', '#e8b86a', '#f6d79a'), '<rect x="0" y="300" width="800" height="150" fill="#6b4a2a"/><rect x="0" y="300" width="800" height="14" fill="#8a6038"/>', arch,
   '<circle cx="300" cy="90" r="26" fill="#fff3c4" fill-opacity=".9"/>', person(330, 400, 190, '#1e3a8a', robe=True, hat='cap'),
   balance(560, 110, 280, mystery(0, 0, 24), weight(-14, 0, 14, '#64748b') + weight(30, 0, 14, '#64748b'), 0), lantern(740, 120, 1))
# 2 the equals sign: two parallel bars on an open book
sc('algebra-2', sky('#3a2a1c', '#5b4026', '#7a5a38'), '<rect x="0" y="340" width="800" height="110" fill="#4a3220"/>',
   '<path d="M130 330 L400 300 L400 150 L130 170z" fill="#f3e6c4" stroke="#6b4220" stroke-width="5"/><path d="M670 330 L400 300 L400 150 L670 170z" fill="#efe0b8" stroke="#6b4220" stroke-width="5"/>'
   + ''.join(f'<path d="M{160+i*0} {195+i*20} L{370} {182+i*20}" stroke="#a89260" stroke-width="3"/>' for i in range(5))
   + ''.join(f'<path d="M{430} {182+i*20} L{640} {195+i*20}" stroke="#a89260" stroke-width="3"/>' for i in range(5)),
   '<rect x="320" y="60" width="160" height="26" rx="13" fill="#fbbf24" stroke="#92400e" stroke-width="4"/><rect x="320" y="104" width="160" height="26" rx="13" fill="#fbbf24" stroke="#92400e" stroke-width="4"/>',
   '<path d="M110 400 q290 -60 580 0" stroke="#6b4220" stroke-width="12" fill="none"/>', lantern(700, 190, 1.2),
   '<path d="M705 330 l60 -40 l8 14 l-60 40z" fill="#e5e7eb"/><path d="M768 290 q10 -14 20 -22" stroke="#e5e7eb" stroke-width="4" fill="none"/>')
# 3 mystery boxes standing for unknowns
sc('algebra-3', sky('#dbeafe', '#eff6ff', '#ffffff'), '<rect x="0" y="360" width="800" height="90" fill="#cbd5e1"/>',
   balance(400, 90, 420, mystery(0, 0, 24) + mystery(48, 0, 24), weight(-30, 0, 14, '#ef4444') + weight(6, 0, 14, '#ef4444') + weight(42, 0, 14, '#ef4444'), 0),
   mystery(120, 400, 40), mystery(680, 400, 40))
# 4 Gauss legend: two staircases of squares make a rectangle
def stairs(x0, y0, n, u, col, flip=False):
    o = ''
    for i in range(n):
        h = (n - i if flip else i + 1)
        for j in range(h): o += f'<rect x="{x0 + i * u}" y="{y0 - (j + 1) * u + (0 if not flip else 0)}" width="{u - 3}" height="{u - 3}" rx="3" fill="{col}"/>'
    return o
sc('pattern-1', '<rect width="800" height="450" fill="#2f3b34"/><rect x="0" y="0" width="800" height="450" fill="#3a4a40"/><rect x="40" y="40" width="720" height="320" rx="10" fill="#2a3a30" stroke="#8a6038" stroke-width="12"/>',
   stairs(230, 330, 8, 36, '#38bdf8') + ''.join(f'<rect x="{230 + i * 36}" y="{330 - 8 * 36}" width="33" height="{(8 - i - 1) * 36 + 0}" fill="none"/>' for i in range(8))
   + ''.join(f'<rect x="{230 + i * 36}" y="{330 - 8 * 36 + j * 36}" width="33" height="33" rx="3" fill="#fbbf24"/>' for i in range(8) for j in range(8 - i - 1)),
   '<rect x="0" y="400" width="800" height="50" fill="#6b4a2a"/>', '<rect x="620" y="360" width="90" height="34" rx="4" fill="#e5e7eb"/><rect x="100" y="372" width="140" height="16" rx="8" fill="#f8fafc"/>')
# 5 Rhind papyrus: five men, loaves in growing stacks
men = ''.join(person(120 + i * 135, 400, 120, c, robe=True) for i, c in enumerate(('#7f1d1d', '#1e40af', '#166534', '#92400e', '#5b21b6')))
stack = ''.join(''.join(loaf(120 + i * 135, 310 - j * 20, .9) for j in range(i + 1)) for i in range(5))
sc('pattern-2', sky('#e9b565', '#f7d79b', '#fbe9c4'), '<rect x="0" y="390" width="800" height="60" fill="#c9954a"/>', '<path d="M0 390 l140 -90 l140 90z M520 390 l160 -110 l160 110z" fill="#d9a35a" fill-opacity=".5"/>',
   papyrus(400, 130, 360, 120, -2), men, stack)
# 6 Pebble triangles
def tri(cx, base, n, r, col):
    o = ''
    for row in range(n):
        for k in range(row + 1): o += f'<circle cx="{cx + (k - row / 2) * (2 * r + 6)}" cy="{base - (n - 1 - row) * (2 * r + 4) - 0}" r="{r}" fill="{col}" stroke="#78350f" stroke-width="2"/>'
    return o
sc('pattern-3', sky('#fbd38d', '#f6e0b0', '#fdf3d8'), '<rect x="0" y="300" width="800" height="150" fill="#d9b779"/>',
   tri(110, 150, 1, 14, '#f8fafc') + tri(270, 190, 2, 14, '#f8fafc') + tri(450, 230, 3, 14, '#f8fafc') + tri(660, 280, 4, 14, '#f8fafc'),
   '<path d="M0 340q200 -30 400 0t400 0" stroke="#c49a55" stroke-width="3" fill="none"/>')

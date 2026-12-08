import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'math3'))
from artlib import *
S = {}
def sc(name, *parts): S[name] = scene_(*parts)
def calc_(x, y, w, h, body, screen, key):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{body}" stroke="#111827" stroke-width="4"/><rect x="{x + 16}" y="{y + 16}" width="{w - 32}" height="{h * .2}" rx="8" fill="{screen}"/>'
    kw = (w - 32 - 3 * 10) / 4
    for r in range(4):
        for c in range(4):
            out += f'<rect x="{x + 16 + c * (kw + 10)}" y="{y + h * .3 + r * ((h * .62) / 4)}" width="{kw}" height="{(h * .62) / 4 - 10}" rx="6" fill="{key if c < 3 else "#f59e0b"}"/>'
    return out
# 1 old study, scribe at a desk
shelf = ''.join(f'<rect x="{40 + i * 28}" y="{70 + (i % 3) * 6}" width="22" height="{110 - (i % 3) * 6}" rx="3" fill="{c}"/>' for i, c in enumerate(('#8b3a2f', '#2f5d8b', '#c9a227', '#3b7a57', '#6b4a8b', '#a35d2a', '#2f6b6b') * 2))
sc('operations-1', sky('#3a2a1c', '#5b4026', '#7a5a38'), '<rect x="0" y="330" width="800" height="120" fill="#4a3220"/>', f'<g>{shelf}</g>',
   '<rect x="250" y="270" width="380" height="26" rx="6" fill="#8a5a2d"/><rect x="270" y="296" width="20" height="90" fill="#6b4220"/><rect x="590" y="296" width="20" height="90" fill="#6b4220"/>',
   papyrus(440, 262, 200, 90, -2), lantern(640, 170, 1.1), person(330, 272, 100, '#2f4a7a', robe=True, hat='cap'),
   '<path d="M560 255q30-70 60-120" stroke="#e5e7eb" stroke-width="3" fill="none"/><path d="M620 135q-8 10-14 24l8-6z" fill="#e5e7eb"/>')
# 2 brackets around groups
def blocks(x, y, n, col): return ''.join(f'<rect x="{x + (i % 3) * 38}" y="{y + (i // 3) * 38}" width="34" height="34" rx="6" fill="{col}"/>' for i in range(n))
sc('operations-2', sky('#e8f1fa', '#f3f8fd', '#ffffff'),
   '<path d="M170 80q-70 130 0 270" stroke="#7c3aed" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M360 80q70 130 0 270" stroke="#7c3aed" stroke-width="14" fill="none" stroke-linecap="round"/>',
   blocks(205, 140, 3, '#3b82f6'), blocks(205, 180, 3, '#3b82f6'), '<path d="M270 120v200M250 220h40" stroke="#334155" stroke-width="10" stroke-linecap="round" opacity="0"/>',
   '<path d="M385 215h50M410 190v50" stroke="#334155" stroke-width="10" stroke-linecap="round"/>', blocks(470, 140, 6, '#f59e0b'), blocks(600, 170, 3, '#ef4444'),
   '<path d="M575 215l34 0" stroke="#334155" stroke-width="0"/>')
# 3 two calculators, different answers
sc('operations-3', sky('#cfd6df', '#b5bfcc', '#9aa6b6'), '<rect x="0" y="380" width="800" height="70" fill="#7f8b9c"/>',
   calc_(90, 70, 250, 300, '#3b414c', '#f0b9b0', '#4b5563'), calc_(460, 70, 250, 300, '#3b414c', '#bfe6b7', '#4b5563'),
   '<path d="M355 220h90" stroke="#ef4444" stroke-width="10" stroke-linecap="round"/><path d="M445 220l-22-18v36z" fill="#ef4444"/><path d="M445 160h-90" stroke="#16a34a" stroke-width="10" stroke-linecap="round"/><path d="M355 160l22-18v36z" fill="#16a34a"/>')

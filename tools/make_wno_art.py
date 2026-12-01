"""Hero and cards for Whole-Number Operations (no text/digits). Run: python3 tools/make_wno_art.py"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from art import _frame
OUT = ROOT / 'site/assets/units/whole-number-operations'; (OUT / 'cards').mkdir(parents=True, exist_ok=True)
C = ['#1464ed', '#f97316', '#14b8a6', '#a78bfa']
def cubes(x, y, n, s, c):
    return ''.join(f'<rect x="{x + (i%5)*(s+4)}" y="{y + (i//5)*(s+4)}" width="{s}" height="{s}" rx="4" fill="{c}" fill-opacity=".9"/>' for i in range(n))
def hero():
    p = []
    for i, (n, c) in enumerate([(25, C[0]), (15, C[1]), (20, C[2]), (10, C[3])]):
        p.append(cubes(880 + (i % 2) * 330, 90 + (i // 2) * 190, n, 28, c))
    p.append('<path d="M1000 470h500M1000 470v-10" stroke="#e0f2fe" stroke-width="6"/><path d="M1060 440c80 -60 160 -60 240 0" stroke="#fbbf24" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M1310 440l-26 -4l8 24z" fill="#fbbf24"/>')
    (OUT / 'hero.svg').write_text(_frame(''.join(p), glow='#f97316'))
def card(n, inner, sky=('#14315c', '#1464ed')):
    (OUT / 'cards' / n).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="480" height="220" fill="url(#s)"/>{inner}</svg>')
def cards():
    card('add-and-subtract.svg', cubes(70, 50, 10, 30, C[0]) + cubes(280, 50, 15, 30, C[1]) + '<path d="M215 100h50M240 75v50" stroke="#fff" stroke-width="12" stroke-linecap="round"/>')
    card('multiply.svg', ''.join(f'<rect x="{110 + c}" y="{40 + r}" width="{w}" height="{h}" rx="6" fill="{col}"/>' for c, w, col in [(0, 160, C[0]), (164, 90, C[1])] for r, h in [(0, 90)]) + ''.join(f'<rect x="{110 + c}" y="134" width="{w}" height="{50}" rx="6" fill="{col}" fill-opacity=".85"/>' for c, w, col in [(0, 160, C[2]), (164, 90, C[3])]))
    card('long-division-dmsb.svg', '<path d="M150 70h200M150 70v110" stroke="#fff" stroke-width="10" stroke-linecap="round"/>' + ''.join(f'<rect x="{180 + i*52}" y="92" width="40" height="40" rx="8" fill="{C[i%4]}"/>' for i in range(4)) + '<rect x="180" y="146" width="150" height="14" rx="7" fill="#fff" fill-opacity=".6"/>', sky=('#241a46', '#4c1d95'))
    card('long-division-2-digit.svg', '<path d="M120 60h260M120 60v120" stroke="#fff" stroke-width="10" stroke-linecap="round"/>' + ''.join(f'<circle cx="{170 + i*40}" cy="100" r="16" fill="{C[i%4]}"/>' for i in range(6)) + ''.join(f'<circle cx="{190 + i*40}" cy="150" r="16" fill="{C[(i+2)%4]}"/>' for i in range(5)), sky=('#0f2a44', '#0f766e'))
    card('division-danger-zones.svg', '<path d="M240 30l90 150h-180z" fill="#fbbf24" stroke="#92400e" stroke-width="8" stroke-linejoin="round"/><rect x="233" y="76" width="14" height="52" rx="7" fill="#92400e"/><circle cx="240" cy="148" r="9" fill="#92400e"/>', sky=('#3b1d1d', '#be123c'))
    card('fact-fluency.svg', '<path d="M290 30l-60 90h50l-30 70l90 -100h-52z" fill="#fde047" stroke="#f59e0b" stroke-width="6" stroke-linejoin="round"/>' + cubes(70, 70, 9, 22, C[0]) , sky=('#14315c', '#f97316'))
hero(); cards(); print('ok')

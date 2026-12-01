"""Hero and cards for Decimal Operations (no text/digits). Run: python3 tools/make_decimal_art.py"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from art import _frame
OUT = ROOT / 'site/assets/units/decimal-operations'; (OUT / 'cards').mkdir(parents=True, exist_ok=True)
C = ['#fbbf24', '#14b8a6', '#1464ed', '#f97316', '#a78bfa']
def grid(x, y, s, n, c, per=10):
    return ''.join(f'<rect x="{x+(i%per)*(s+2)}" y="{y+(i//per)*(s+2)}" width="{s}" height="{s}" rx="2" fill="{c if i<n else "#f8fafc"}" fill-opacity="{1 if i<n else .85}"/>' for i in range(per*per if per*per<=100 else n))
def coin(cx, cy, r, c): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" stroke="#0f172a" stroke-width="4"/><circle cx="{cx}" cy="{cy}" r="{r*.62:.0f}" fill="none" stroke="#0f172a" stroke-opacity=".35" stroke-width="3"/>'
def dot(x, y, r=12): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fde047"/>'
def hero():
    p = [grid(880, 70, 21, 37, C[1]), grid(1180, 70, 21, 64, C[3]), coin(950, 400, 60, C[0]), coin(1080, 430, 60, C[0]), coin(1210, 400, 60, C[0]), dot(1340, 470, 16)]
    (OUT / 'hero.svg').write_text(_frame(''.join(p), glow='#fbbf24'))
def card(n, inner, sky=('#0f2a44', '#0f766e')):
    (OUT / 'cards' / n).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="480" height="220" fill="url(#s)"/>{inner}</svg>')
def cards():
    card('add-subtract-decimals.svg', ''.join(f'<rect x="{80+i*70}" y="60" width="56" height="{56+(i%2)*40}" rx="8" fill="{C[i%5]}"/>' for i in range(5)) + dot(240, 180, 10))
    card('multiply-divide-by-10.svg', ''.join(f'<rect x="{50+i*60}" y="80" width="46" height="60" rx="8" fill="{C[(i+1)%5]}"/>' for i in range(6)) + '<path d="M60 175h300l-24 -16M360 175l-24 16" stroke="#fde047" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + dot(230, 54, 11), sky=('#241a46', '#4c1d95'))
    card('multiply-decimals.svg', grid(70, 40, 15, 36, C[3], 10).replace('</rect>', '') [:0] + ''.join(f'<rect x="{80+(i%4)*84}" y="{40+(i//4)*80}" width="78" height="72" rx="8" fill="{C[(i*2)%5]}"/>' for i in range(8)), sky=('#3b1d1d', '#c2410c'))
    card('divide-decimals.svg', ''.join(f'<circle cx="{110+(i%4)*85}" cy="{70+(i//4)*80}" r="30" fill="{C[(i//4)%5+1]}"/>' for i in range(8)) + dot(240, 195, 9), sky=('#0f2a44', '#0e7490'))
    card('decimals-and-money.svg', coin(160, 110, 56, C[0]) + coin(260, 130, 56, C[0]) + coin(360, 100, 56, C[0]) + dot(430, 190, 10), sky=('#14315c', '#1464ed'))
hero(); cards(); print('ok')

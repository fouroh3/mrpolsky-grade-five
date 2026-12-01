"""Hero and cards for Fractions (no text/digits). Run: python3 tools/make_fractions_art.py"""
import sys, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from art import _frame
OUT = ROOT / 'site/assets/units/fractions'; (OUT / 'cards').mkdir(parents=True, exist_ok=True)
C = ['#14b8a6', '#f97316', '#1464ed', '#a78bfa', '#fbbf24']
def fbar(x, y, w, h, n, d, c):
    s = w / d
    return ''.join(f'<rect x="{x+i*s:.1f}" y="{y}" width="{s:.1f}" height="{h}" fill="{c if i<n else "#f8fafc"}" fill-opacity="{1 if i<n else .9}" stroke="#0f172a" stroke-width="3"/>' for i in range(d))
def pie(cx, cy, r, n, d, c):
    out = []
    for i in range(d):
        a0, a1 = -90 + 360 * i / d, -90 + 360 * (i + 1) / d
        x0, y0, x1, y1 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0)), cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        out.append(f'<path d="M{cx} {cy}L{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}z" fill="{c if i<n else "#f8fafc"}" stroke="#0f172a" stroke-width="3"/>')
    return ''.join(out)
def hero():
    p = [pie(1000, 170, 90, 3, 8, C[0]), pie(1250, 170, 90, 2, 3, C[1]), fbar(900, 340, 480, 40, 3, 4, C[2]), fbar(900, 400, 480, 40, 6, 8, C[3]), fbar(900, 460, 480, 40, 9, 12, C[4])]
    (OUT / 'hero.svg').write_text(_frame(''.join(p), glow='#14b8a6'))
def card(n, inner, sky=('#0f2a44', '#0f766e')):
    (OUT / 'cards' / n).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="480" height="220" fill="url(#s)"/>{inner}</svg>')
def cards():
    card('proper-fractions.svg', pie(240, 110, 85, 3, 8, C[0]))
    card('equivalent-fractions.svg', fbar(60, 50, 360, 44, 1, 2, C[1]) + fbar(60, 110, 360, 44, 2, 4, C[1]) + fbar(60, 170, 360, 30, 4, 8, C[1]), sky=('#3b1d1d', '#c2410c'))
    card('mixed-numbers.svg', fbar(40, 80, 130, 50, 4, 4, C[2]) + fbar(180, 80, 130, 50, 4, 4, C[2]) + fbar(320, 80, 130, 50, 3, 4, C[0]), sky=('#14315c', '#1464ed'))
    card('improper-fractions.svg', ''.join(fbar(40 + (i % 3) * 145, 40 + (i // 3) * 70, 130, 50, 4 if i < 5 else 2, 4, C[3]) for i in range(6)), sky=('#241a46', '#4c1d95'))
    card('compare-and-order.svg', '<path d="M60 150h360" stroke="#fff" stroke-width="6" stroke-linecap="round"/>' + ''.join(f'<circle cx="{x}" cy="150" r="14" fill="{c}" stroke="#fff" stroke-width="4"/>' for x, c in [(110, C[0]), (200, C[1]), (290, C[4]), (370, C[3])]) + '<path d="M170 80l60 30l-60 30" stroke="#fde047" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>', sky=('#0f2a44', '#0e7490'))
    card('add-subtract-fractions.svg', fbar(60, 40, 360, 40, 3, 8, C[0]) + '<path d="M225 100v28M211 114h28" stroke="#fff" stroke-width="8" stroke-linecap="round"/>' + fbar(60, 140, 360, 40, 2, 8, C[1]), sky=('#14315c', '#0f766e'))
hero(); cards(); print('ok')

"""Hero and cards for Data & Probability (no text/digits). Run: python3 tools/make_dp_art.py"""
import sys, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from art import _frame
OUT = ROOT / 'site/assets/units/data-probability'; (OUT / 'cards').mkdir(parents=True, exist_ok=True)
C = ['#14b8a6', '#f97316', '#1464ed', '#a78bfa', '#fbbf24']
def die(x, y, s, n):
    pos = {1: [(.5, .5)], 2: [(.25, .25), (.75, .75)], 3: [(.25, .25), (.5, .5), (.75, .75)], 4: [(.25, .25), (.75, .25), (.25, .75), (.75, .75)], 5: [(.25, .25), (.75, .25), (.5, .5), (.25, .75), (.75, .75)], 6: [(.25, .2), (.75, .2), (.25, .5), (.75, .5), (.25, .8), (.75, .8)]}[n]
    return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s*.18}" fill="#f8fafc"/>' + ''.join(f'<circle cx="{x+a*s}" cy="{y+b*s}" r="{s*.08}" fill="#0f172a"/>' for a, b in pos)
def pie(cx, cy, r, parts):
    out, a0 = [], -90
    tot = sum(w for w, _ in parts)
    for w, c in parts:
        a1 = a0 + 360 * w / tot
        x0, y0, x1, y1 = [cx + r * math.cos(math.radians(a)) if i % 2 == 0 else cy + r * math.sin(math.radians(a)) for i, a in enumerate([a0, a0, a1, a1])]
        out.append(f'<path d="M{cx} {cy}L{x0:.1f} {y0:.1f}A{r} {r} 0 {1 if a1-a0>180 else 0} 1 {x1:.1f} {y1:.1f}z" fill="{c}" stroke="#0f172a" stroke-width="3"/>')
        a0 = a1
    return ''.join(out)
def bars(x, y, vals, w, c, base):
    return ''.join(f'<rect x="{x+i*(w+8)}" y="{base-v}" width="{w}" height="{v}" rx="4" fill="{c[i%len(c)]}"/>' for i, v in enumerate(vals)) + f'<path d="M{x-10} {base}h{len(vals)*(w+8)+10}" stroke="#e0f2fe" stroke-width="4"/>'
def hero():
    p = [die(930, 80, 120, 5), die(1100, 150, 120, 3), pie(1300, 190, 100, [(3, C[0]), (2, C[1]), (1, C[2]), (2, C[3])]), bars(950, 0, [60, 120, 90, 160, 110], 44, C, 470)]
    (OUT / 'hero.svg').write_text(_frame(''.join(p), glow='#14b8a6'))
def card(n, inner, sky=('#0f2a44', '#0f766e')):
    (OUT / 'cards' / n).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="480" height="220" fill="url(#s)"/>{inner}</svg>')
def cards():
    card('probability-intro.svg', '<rect x="60" y="100" width="360" height="18" rx="9" fill="#e0f2fe" fill-opacity=".5"/>' + ''.join(f'<circle cx="{60+i*90}" cy="109" r="14" fill="{C[i]}" stroke="#fff" stroke-width="4"/>' for i in range(5)))
    card('theoretical-probability.svg', pie(240, 110, 78, [(3, C[0]), (2, C[1]), (1, C[2])]) + '<path d="M240 110V28" stroke="#fff" stroke-width="6"/>')
    card('experimental-probability.svg', die(90, 60, 100, 4) + die(210, 100, 100, 6) + '<circle cx="390" cy="110" r="46" fill="#fbbf24" stroke="#b45309" stroke-width="6"/>', sky=('#241a46', '#4c1d95'))
    card('graphs-and-data.svg', bars(120, 0, [40, 90, 65, 120, 80], 44, C, 190), sky=('#14315c', '#1464ed'))
    card('march-madness.svg', '<path d="M60 40h60v40h60M60 90h60M60 140h60v-40h60M180 80v40h60M60 190h60v-30" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M240 100h110" stroke="#fbbf24" stroke-width="8" stroke-linecap="round"/><circle cx="395" cy="100" r="40" fill="#f97316" stroke="#7c2d12" stroke-width="5"/><path d="M355 100h80M395 60v80" stroke="#7c2d12" stroke-width="4"/>', sky=('#3b1d1d', '#c2410c'))
hero(); cards(); print('ok')

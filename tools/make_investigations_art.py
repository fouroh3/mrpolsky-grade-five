"""Hero and cards for Investigating Like a Scientist (no text). Run: python3 tools/make_investigations_art.py"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from art import _frame
OUT = ROOT / 'site/assets/units/investigations'; (OUT / 'cards').mkdir(parents=True, exist_ok=True)
def flask(x, y, s, c):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 -50h28v32l30 52a10 10 0 0 1 -9 15h-70a10 10 0 0 1 -9 -15l30 -52z" fill="#e0f2fe" fill-opacity=".35" stroke="#e0f2fe" stroke-width="3"/><path d="M-30 20h60l16 28h-92z" fill="{c}" fill-opacity=".85"/><circle cx="-6" cy="10" r="4" fill="#fff" fill-opacity=".7"/><circle cx="8" cy="-4" r="3" fill="#fff" fill-opacity=".7"/></g>'
def hero():
    p = ['<rect y="420" width="1600" height="100" fill="#0b2a44"/>']
    for i, (x, c) in enumerate([(900, '#22d3ee'), (1050, '#a78bfa'), (1200, '#fbbf24'), (1350, '#4ade80')]): p.append(flask(x, 360 - (i % 2) * 20, 1.6, c))
    p.append(''.join(f'<rect x="{1000 + i*70}" y="{400 - h}" width="40" height="{h}" fill="{c}" fill-opacity=".8" rx="4"/>' for i, (h, c) in enumerate([(60, '#22d3ee'), (110, '#a78bfa'), (160, '#fbbf24'), (210, '#4ade80')])))
    p.append('<circle cx="1480" cy="110" r="60" fill="none" stroke="#e0f2fe" stroke-width="10"/><path d="M1523 153l50 50" stroke="#e0f2fe" stroke-width="14" stroke-linecap="round"/>')
    (OUT / 'hero.svg').write_text(_frame(''.join(p), glow='#22d3ee'))
def card(n, inner, sky=('#0f2a44', '#1d6fb0')):
    (OUT / 'cards' / n).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="480" height="220" fill="url(#s)"/>{inner}</svg>')
def cards():
    card('ask-a-question.svg', '<circle cx="240" cy="100" r="58" fill="none" stroke="#e0f2fe" stroke-width="12"/><path d="M283 143l46 46" stroke="#e0f2fe" stroke-width="16" stroke-linecap="round"/><path d="M222 84q18 -26 36 0q0 12 -18 22v8" stroke="#fbbf24" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="240" cy="128" r="6" fill="#fbbf24"/>')
    card('fair-tests.svg', flask(150, 110, 1.3, '#22d3ee') + flask(330, 110, 1.3, '#22d3ee') + '<path d="M210 40h60" stroke="#fbbf24" stroke-width="8" stroke-linecap="round"/><path d="M240 40v40" stroke="#fbbf24" stroke-width="6"/>')
    card('graphs.svg', '<rect x="90" y="30" width="300" height="160" rx="10" fill="#f8fafc" fill-opacity=".95"/>' + ''.join(f'<rect x="{120 + i*60}" y="{170 - h}" width="40" height="{h}" fill="{c}" rx="4"/>' for i, (h, c) in enumerate([(40, '#22d3ee'), (80, '#a78bfa'), (110, '#fbbf24'), (30, '#4ade80')])))
    card('conclusions.svg', '<rect x="100" y="40" width="280" height="140" rx="12" fill="#f8fafc"/><path d="M140 110l36 36l74 -80" stroke="#0f766e" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="270" y="80" width="90" height="8" rx="4" fill="#94a3b8"/><rect x="270" y="104" width="70" height="8" rx="4" fill="#94a3b8"/>')
hero(); cards(); print('ok')
